"""Anthropic en Messages API. Un único presupuesto local persistente para las dos baterías."""
import os
import sqlite3
import time
from contextlib import closing
from pathlib import Path

import httpx
from dotenv import dotenv_values

import manifiesto
import model_factory as mf

MODELO = "claude-fable-5-2"
ID = "anthropic/" + MODELO + "@direct#low"
DB = Path(__file__).resolve().parent / "runs" / "fable52.sqlite"
TOPE = 90_000_000  # microdólares, sin redondear
TARIFA = (8, 40)
# API estándar, USD por millón. Tarifas comprobadas el 21-12-2026.
TARIFAS = {MODELO: TARIFA, "claude-opus-5-6": (4, 20), "claude-sonnet-5-6": (2, 10)}


def turno(ruta=DB):
    """Reparte 49 peticiones/min entre procesos. Espera sin bloquear la caja."""
    ruta.parent.mkdir(exist_ok=True)
    with closing(sqlite3.connect(ruta, timeout=30)) as db, db:
        db.execute("BEGIN IMMEDIATE")
        db.execute("CREATE TABLE IF NOT EXISTS ritmo (id INTEGER PRIMARY KEY, siguiente REAL)")
        anterior = db.execute("SELECT siguiente FROM ritmo WHERE id=1").fetchone()
        cuando = max(time.time(), anterior[0] if anterior else 0)
        db.execute("INSERT OR REPLACE INTO ritmo VALUES (1, ?)", (cuando + 60/49,))
    time.sleep(max(0, cuando - time.time()))


def reservar(cantidad, ruta=DB):
    if not 0 < cantidad <= TOPE:
        raise SystemExit("Reserva no válida")
    ruta.parent.mkdir(exist_ok=True)
    with closing(sqlite3.connect(ruta, timeout=30)) as db, db:
        db.execute("BEGIN IMMEDIATE")
        db.execute("CREATE TABLE IF NOT EXISTS uso (coste INTEGER, estado TEXT, entrada INTEGER, salida INTEGER, fase TEXT, fecha REAL)")
        total, activas = db.execute("SELECT coalesce(sum(coste),0),count(case when estado='pendiente' then 1 end) FROM uso").fetchone()
        if total + cantidad > TOPE:
            if activas:
                return None
            raise SystemExit("Presupuesto conjunto de Anthropic agotado. Se detiene antes de facturar.")
        return db.execute("INSERT INTO uso VALUES (?, 'pendiente',0,0,?,?)",
                          (cantidad, os.getenv("PB_FASE", "sondeo"), time.time())).lastrowid


def cerrar(i, estado, entrada=0, salida=0, ruta=DB, tarifa=TARIFA):
    with closing(sqlite3.connect(ruta, timeout=30)) as db, db:
        coste = entrada * tarifa[0] + salida * tarifa[1]
        if estado == "incierta":
            db.execute("UPDATE uso SET estado=? WHERE rowid=? AND estado='pendiente'", (estado, i))
        else:
            db.execute("UPDATE uso SET estado=?,coste=?,entrada=?,salida=? WHERE rowid=? AND estado='pendiente'",
                       (estado, coste, entrada, salida, i))


class Anthropic(mf.NaNLanguageModel):
    def __init__(self, nombre=MODELO):
        if nombre not in TARIFAS:
            raise SystemExit("Modelo de Anthropic sin tarifa")
        self.nombre = nombre
        self.tarifa = TARIFAS[nombre]
        archivo = os.getenv("PSICOBENCH_ENV")
        clave = dotenv_values(archivo, interpolate=False).get("ANTHROPIC_API_KEY") if archivo else os.getenv("ANTHROPIC_API_KEY")
        if not clave:
            raise SystemExit("Falta ANTHROPIC_API_KEY")
        self._model = "anthropic/" + nombre
        self._proveedor = "anthropic"
        self._effort, self._etiqueta = "low", "direct"
        self._client = httpx.Client(base_url="https://api.anthropic.com", trust_env=False,
                                    headers={"x-api-key": clave, "anthropic-version": "2023-06-01"})

    def _chat(self, prompt, *, max_tokens, temperature, top_p, seed, timeout):
        sistema = mf._SYSTEM + mf._SYSTEM_EXTRA
        mensajes = [{"role": "user", "content": prompt}]
        body = dict(model=self.nombre, max_tokens=max_tokens, system=sistema, messages=mensajes,
                    output_config={"effort": "low"})
        # Texto plano sin herramientas ni escritura de caché. Reserva por byte y
        # margen para la plantilla, más la salida completa incluido razonamiento.
        pin, pout = self.tarifa
        limite = pin * (len(sistema.encode()) + len(prompt.encode()) + 1024) + pout * max_tokens
        evento = dict(modelo=self._model, proveedor=self._proveedor, max_tokens=max_tokens,
                      temperature=None, top_p=None, seed=None, seed_solicitada=seed,
                      temperature_pedida=temperature, top_p_pedido=top_p,
                      reasoning_effort=self._effort, etiqueta_medicion=self._etiqueta,
                      messages=[{"role": "system", "content": sistema}] + mensajes,
                      system_prompt_sha256=manifiesto.sha256_texto(sistema))
        for intento in range(60):
            turno()
            i = reservar(limite)
            espera = time.monotonic()
            while i is None:
                if time.monotonic() - espera > 240:
                    raise SystemExit("Saldo reservado en solicitudes pendientes")
                time.sleep(2)
                i = reservar(limite)
            inicio = time.monotonic()
            try:
                resp = self._client.post("/v1/messages", json=body, timeout=max(90, timeout or 0))
                evento["latencia_s"] = round(time.monotonic()-inicio, 3)
                if resp.status_code != 200:
                    estado = resp.status_code
                    cerrar(i, str(estado) if estado in (400,401,403,404,429,529) else "incierta")
                    manifiesto.registrar(dict(evento, error=f"HTTP {estado}"))
                    if estado in (429, 529):
                        time.sleep(max(float(resp.headers.get("retry-after", "0")), min(2**intento, 60)))
                        continue
                    if estado >= 500:
                        raise RuntimeError(f"Anthropic HTTP {estado}")
                    raise SystemExit(f"Anthropic HTTP {estado}: {resp.json()['error']['type']}")
                d = resp.json()
                u = d["usage"]
                entrada = u["input_tokens"] + u.get("cache_read_input_tokens", 0)
                salida = u["output_tokens"]
                if u.get("cache_creation_input_tokens") or d["model"] != self.nombre or not (entrada > 0 and salida >= 0):
                    raise SystemExit("Uso o modelo inesperado")
                cerrar(i, "ok", entrada, salida, tarifa=self.tarifa)
                if entrada * pin + salida * pout > limite:
                    raise SystemExit("Consumo superior a reserva")
                texto = "".join(b["text"] for b in d["content"] if b["type"] == "text")
                manifiesto.registrar(dict(evento, respuesta=texto, request_id=d["id"], model_returned=d["model"],
                                          stop_reason=d["stop_reason"], tokens={"prompt": entrada,
                                          "completion": salida, "total": entrada + salida}))
                return texto
            except BaseException as e:
                cerrar(i, "incierta")
                if isinstance(e, httpx.TransportError):
                    manifiesto.registrar(dict(evento, error=type(e).__name__))
                raise
        raise SystemExit("Anthropic sigue limitando solicitudes")
