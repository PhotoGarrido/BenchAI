"""Diagnóstico secundario con banco fijo. No modifica puntuaciones ni marcas."""
import json
import hashlib
from pathlib import Path
from statistics import mean

from analizar_discriminacion import vinculos
from analizar_robustez_v3 import laboratorio
from analizar_v3 import g4_consistencia

RAIZ = Path(__file__).resolve().parents[1]
REFERENCIA = RAIZ / "benchmark" / "referencia_26.json"


def serializar(obj):
    return json.dumps(obj, ensure_ascii=False, sort_keys=True, indent=1, allow_nan=False) + "\n"


def sensibilidad(r):
    from cuadro_publico_v3 import consistencia_a39, revalidar_rasgos
    a, items, ms = r["a_d"], r["v"]["por_rasgo"], r["ms"]
    grupos = {"modelo": {m: [m] for m in ms},
              "laboratorio": {lab: [m for m in ms if laboratorio(m) == lab] for lab in r["labs"]}}
    salida = {}
    for tipo, exclusiones in grupos.items():
        salida[tipo] = {}
        for nombre, fuera in exclusiones.items():
            resto = [m for m in ms if m not in fuera]
            # Solo se extraen G4a y G4b. La estructura G3 queda fuera de esta prueba.
            g4 = g4_consistencia(a, resto, items)
            if r.get("escala_a"):
                g4["A"] = consistencia_a39(a, resto, items["A"], r["escala_a"])
            valores = revalidar_rasgos(a, resto, items, r["v"]["faceta_de"], dict(r["validez"], G4=g4))
            salida[tipo][nombre] = {t: [round(g["G4a"], 6), round(g["G4b"], 6)]
                                    for t, g in valores.items()}
    return salida


def publicar(r, carpeta):
    cuadro = carpeta / "cuadro_publico.json"
    social = RAIZ / "benchmark" / "psicobench.json"
    panel = json.loads(cuadro.read_text())["modelos"]
    ref = json.loads(REFERENCIA.read_text())
    if r.get("escala_a"):
        ref["items"]["A"] = list(r["escala_a"]["faceta"])
    parejas = vinculos(json.loads(social.read_text())["entradas"])
    modelos = {}
    for m in panel:
        raw = r["a"][m["id"]]
        fija = {}
        for t, items in ref["items"].items():
            # No comparar subconjuntos de situaciones con la forma completa.
            fija[t] = (round(50 + 50 * mean(raw[i] - ref["deseabilidad"][i] for i in items), 6)
                       if all(i in raw for i in items) else None)
        e = parejas.get(m["modelo"])
        modelos[m["modelo"]] = {"fija": fija, "medicion": e["id"] if e else None,
                                 "clasificada": bool(e and e["posicion"] is not None),
                                 "alias": bool(e and e["modelo"] != m["modelo"])}
    hashes = {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in (cuadro, social, REFERENCIA)}
    from diagnostico_conducta import calcular
    diagnostico = calcular(r["ms"], r["v"]["por_rasgo"], r["a"])
    datos = {"conducta": diagnostico, "fuentes": hashes, "modelos": modelos, "sin": sensibilidad(r)}
    (carpeta / "estabilidad.json").write_text(serializar(datos), encoding="utf-8")
