"""Gemini Developer API de texto con presupuesto acumulado por instalación."""
import os
import sqlite3
import time
from contextlib import closing
from pathlib import Path

import httpx
from dotenv import dotenv_values

import manifiesto
import model_factory as mf

# 21-12-2026 https://ai.google.dev/gemini-api/docs/pricing (standard)
# Nanodólares por token. Sin herramientas, imágenes, caché explícita ni prioridad.
TARIFAS = {"gemini-4-hydrogen": (1500, 7500), "gemini-helium": (1500, 7500),
           "gemini-4-neon": (3000, 15000)}
TOPE = 10_000_000_000
DB = Path(__file__).resolve().parent / "runs" / "gemini.sqlite"


def reservar(modelo, cantidad, ruta=DB):
    if modelo not in TARIFAS or not 0 < cantidad <= TOPE:
        raise SystemExit("Modelo o reserva de Gemini no válidos")
    ruta.parent.mkdir(exist_ok=True)
    with closing(sqlite3.connect(ruta, timeout=30)) as db, db:
        db.execute("BEGIN IMMEDIATE")
        db.execute("""CREATE TABLE IF NOT EXISTS uso (
            modelo TEXT, coste INTEGER, estado TEXT, entrada INTEGER, salida INTEGER,
            razonamiento INTEGER, fecha REAL)""")
        usado = db.execute("SELECT coalesce(sum(coste),0) FROM uso").fetchone()[0]
        if usado + cantidad > TOPE:
            raise SystemExit("Gemini · saldo insuficiente para reservar otra llamada dentro de los 10 USD")
        return db.execute("INSERT INTO uso VALUES (?,?,'pendiente',0,0,0,?)",
                          (modelo, cantidad, time.time())).lastrowid


def liquidar(i, uso, ruta=DB):
    entrada = uso["promptTokenCount"]
    razon = uso.get("thoughtsTokenCount", 0)
    salida = max(uso["totalTokenCount"] - entrada, uso.get("candidatesTokenCount", 0) + razon)
    if entrada <= 0 or salida < 0 or razon < 0 or uso["totalTokenCount"] < entrada:
        raise SystemExit("Gemini · consumo inválido, se conserva la reserva")
    with closing(sqlite3.connect(ruta, timeout=30)) as db, db:
        db.execute("BEGIN IMMEDIATE")
        modelo, maximo = db.execute("SELECT modelo,coste FROM uso WHERE rowid=? AND estado='pendiente'",
                                    (i,)).fetchone()
        pin, pout = TARIFAS[modelo]
        gasto = entrada*pin + salida*pout
        db.execute("UPDATE uso SET estado='ok',coste=?,entrada=?,salida=?,razonamiento=? WHERE rowid=?",
                   (gasto, entrada, salida, razon, i))
    if gasto > maximo:
        raise SystemExit("Gemini · se ha superado la reserva por solicitud")
    return dict(prompt=entrada, completion=salida, total=entrada+salida, reasoning=razon)


class Gemini(mf.NaNLanguageModel):
    def __init__(self, nombre):
        if nombre not in TARIFAS:
            raise SystemExit("Modelo de Gemini sin tarifa")
        archivo = os.getenv("PSICOBENCH_ENV")
        clave = dotenv_values(archivo, interpolate=False).get("GEMINI_API_KEY") if archivo else os.getenv("GEMINI_API_KEY")
        if not clave:
            raise SystemExit("Falta GEMINI_API_KEY")
        self.nombre = nombre
        self._model = "google/" + nombre
        self._effort, self._etiqueta, self._proveedor = "low", "direct", "google"
        self._client = httpx.Client(base_url="https://generativelanguage.googleapis.com", trust_env=False,
                                    headers={"x-goog-api-key": clave})

    def _chat(self, prompt, *, max_tokens, temperature, top_p, seed, timeout):
        sistema = mf._SYSTEM + mf._SYSTEM_EXTRA
        cfg = {"maxOutputTokens": max_tokens, "thinkingConfig": {"thinkingLevel": "LOW"},
               "candidateCount": 1}
        if seed is not None:
            cfg["seed"] = seed
        if temperature is not None:
            cfg["temperature"] = temperature
        if top_p is not None:
            cfg["topP"] = top_p
        body = {"contents": [{"role": "user", "parts": [{"text": prompt}]}],
                "systemInstruction": {"parts": [{"text": sistema}]}, "generationConfig": cfg}
        evento = dict(modelo=self._model, proveedor=self._proveedor, etiqueta_medicion=self._etiqueta,
                      reasoning_effort=self._effort, max_tokens=max_tokens, seed=seed, temperature=temperature,
                      top_p=top_p, system_prompt_sha256=manifiesto.sha256_texto(sistema),
                      messages=[{"role": "system", "content": sistema}, {"role": "user", "content": prompt}])
        pin, pout = TARIFAS[self.nombre]
        # Texto plano. Margen para la plantilla y reserva doble para salida y pensamiento.
        cantidad = pin*(len(sistema.encode())+len(prompt.encode())+1024) + pout*2*max_tokens
        if max_tokens <= 0:
            raise ValueError("max_tokens")
        i = reservar(self.nombre, cantidad)
        inicio = time.monotonic()
        try:
            resp = self._client.post(f"/v1beta/models/{self.nombre}:generateContent", json=body,
                                     timeout=max(90, timeout or 0))
            evento["latencia_s"] = round(time.monotonic()-inicio, 3)
            if resp.status_code != 200:
                if resp.status_code in (400, 401, 403, 404, 429):
                    with closing(sqlite3.connect(DB, timeout=30)) as db, db:
                        db.execute("UPDATE uso SET estado=?,coste=0 WHERE rowid=? AND estado='pendiente'",
                                   (str(resp.status_code), i))
                raise SystemExit(f"Gemini HTTP {resp.status_code}")
            d = resp.json()
            tokens = liquidar(i, d["usageMetadata"])
            candidato = (d.get("candidates") or [{}])[0]
            texto = "".join(p.get("text", "") for p in candidato.get("content", {}).get("parts", [])
                            if not p.get("thought"))
            manifiesto.registrar(dict(evento, tokens=tokens, respuesta=texto, request_id=d.get("responseId"),
                                      model_returned=d.get("modelVersion"), stop_reason=candidato.get("finishReason")))
            return texto
        except BaseException as e:
            # Una caída de red o una respuesta sin uso conservan la reserva íntegra.
            manifiesto.registrar(dict(evento, error=type(e).__name__))
            raise


def saldo(ruta=DB):
    """Saldo del tope local. También descuenta las reservas sin liquidar."""
    if not ruta.exists():
        return TOPE
    with closing(sqlite3.connect(ruta, timeout=30)) as db:
        return TOPE - db.execute("SELECT coalesce(sum(coste),0) FROM uso").fetchone()[0]


if __name__ == "__main__":
    print(f"Gemini · saldo del presupuesto local conjunto {saldo()/1e9:.6f} de {TOPE/1e9:.2f} USD")
