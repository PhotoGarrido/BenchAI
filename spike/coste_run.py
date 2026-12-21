"""Coste real de un run desde su manifiesto (solicitudes.jsonl) × precios.

Precios en USD por millón. Las tarifas planas de NaN son históricas.
Sirve para el piloto de coste del REGISTRO_GFINAL (regla presupuestaria 1) y
para auditar el gasto de cualquier run con manifiesto.

Uso: python coste_run.py resultados/gfinal_A_piloto_*/ [--proyectar 15 3]
     (--proyectar REPS DIAS: extrapola el piloto de 1 rep × 1 día)
"""

import argparse
import glob
import json
import pathlib

PRECIOS = {   # USD por millón de tokens (in, out) — OpenRouter 26-07-2026
    "anthropic/claude-fable-5-2": (8.0, 40.0),  # API directa, 21-12-2026
    "x-ai/grok-4.5": (2.0, 6.0),
    "anthropic/claude-sonnet-5": (2.0, 10.0),
    "deepseek/deepseek-v3.2": (0.269, 0.4),
    "z-ai/glm-5.2": (0.669, 2.103),
    "anthropic/claude-opus-5": (5.0, 25.0),
    "anthropic/claude-opus-4.8": (5.0, 25.0),
    "google/gemini-3.1-flash-lite": (0.25, 1.5),
    "moonshotai/kimi-k3": (3.0, 15.0),
    "anthropic/claude-haiku-4.5": (1.0, 5.0),
    # OpenRouter 04-08-2026
    "deepseek/deepseek-v4-flash": (0.09, 0.18),
    "deepseek/deepseek-v4-flash-0731": (0.09, 0.18),
    # OpenRouter 21-08-2026 (cartera candidata)
    "google/gemini-3.7-flash": (0.375, 1.875),
    "qwen/qwen3.8-27b": (0.45, 3.20),
    "thinkingmachines/inkling-small": (0.45, 1.20),
    "stealth/ox-alpha": (0.0, 0.0),   # gratis en fase de preview
    "meta/muse-spark-1.2": (1.25, 4.25),
    "meta/muse-spark-1.2-contributor": (0.10, 0.20),
    "nvidia/nemotron-3-ultra-550b-a55b:free": (0.0, 0.0),
    # OpenRouter 16-09-2026
    "stealth/union-alpha": (0.0, 0.0),   # gratis en fase de preview
    # OpenRouter 22-09-2026 (lanzamientos del día; el nivel #effort no
    # cambia la tarifa, solo cuántos tokens de pensamiento se facturan)
    "openai/gpt-6-sol": (2.0, 10.0),
    "openai/gpt-6-luna": (0.10, 0.50),
    "anthropic/claude-opus-5.5": (4.0, 20.0),
    # OpenRouter 28-09-2026
    "stealth/space-bunny-alpha": (0.0, 0.0),   # gratis en fase de preview
    # OpenRouter 04-10-2026
    "openai/gpt-6.1-sol": (2.0, 10.0),
    "inclusionai/ling-3.1-flash": (0.0, 0.0),   # gratis en lanzamiento
    # OpenRouter 06-10-2026: precio de PROMOCIÓN (-50 %, dos semanas); la
    # tarifa normal es (1.36, 4.18). Se fija lo que se facturó.
    "mistralai/mistral-large-4-0": (0.68, 2.09),
    # OpenRouter 07-10-2026 (día de lanzamiento)
    "anthropic/claude-haiku-5.5": (0.10, 0.50),
    # NaN 13-09-2026 (ids planos): tarifa plana por suscripción con cuota
    # mensual de tokens por modelo (0,5-3 B; una suite gasta ~3,3 M). Coste
    # marginal cero: la auditoría cuenta llamadas y tokens, no dólares.
    "glm5.3-flash": (0.0, 0.0),
    "mimo-v2.5": (0.0, 0.0),
    "gemma4": (0.0, 0.0),
    "qwen3.8-flash": (0.0, 0.0),
    # sirvió la 4.1 hasta el 17-10-2026; desde entonces, la 1017 (se mide
    # como deepseek-v4-flash@2026-10-17). La tarifa plana no cambió.
    "deepseek-v4-flash": (0.0, 0.0),
    "mimo-v2.6-flash": (0.0, 0.0),   # NaN 28-09-2026
    # NaN 10-11-2026 (tarifa plana)
    "glm5.3": (0.0, 0.0),
    "qwen3.8-max": (0.0, 0.0),
    "deepseek-v4-pro": (0.0, 0.0),
    "kimi-k3.1-pro": (0.0, 0.0),
    "hy4": (0.0, 0.0),
    # NaN 17-11-2026 (tarifa plana)
    "qwen4-max": (0.0, 0.0),
    "hy4-flash": (0.0, 0.0),
}


def precio(modelo: str, *, historico=False):
    if modelo.startswith("anthropic/") and modelo.partition("#")[0].endswith("@direct"):
        from anthropic_directo import TARIFAS
        return TARIFAS.get(modelo.partition("@")[0].split("/", 1)[1], (None, None))
    if modelo.startswith("google/") and modelo.partition("#")[0].endswith("@direct"):
        from gemini_directo import TARIFAS
        precio_directo = TARIFAS.get(modelo.partition("@")[0].split("/", 1)[1])
        return tuple(v / 1000 for v in precio_directo) if precio_directo else (None, None)
    from catalogo_nan import coste_actual
    if "/" not in modelo and (not historico or ("@" in modelo and modelo != "deepseek-v4-flash@2026-10-17")):
        return coste_actual(modelo)
    return precio_archivado(modelo)


def precio_archivado(modelo: str):
    """Pin (in, out) del modelo; el sufijo `#nivel` de razonamiento y la
    etiqueta `@medición` son identidad de la medición, no tarifa, así que se
    ignoran al buscar."""
    return PRECIOS.get(modelo.partition("#")[0].partition("@")[0], (None, None))


def identidad(s):
    clave = s["modelo"]
    if s.get("etiqueta_medicion") and "@" not in clave:
        clave += "@" + s["etiqueta_medicion"]
    return clave


def coste_dir(d: pathlib.Path):
    f = d / "solicitudes.jsonl"
    if not f.exists():
        return None
    por_modelo = {}
    for linea in f.open(encoding="utf-8"):
        s = json.loads(linea)
        clave = identidad(s)
        m = por_modelo.setdefault(clave, {"n": 0, "in": 0, "out": 0, "errores": 0})
        m["n"] += 1
        if s.get("error"):
            m["errores"] += 1
            continue
        t = s.get("tokens") or {}
        m["in"] += t.get("prompt") or 0
        m["out"] += t.get("completion") or 0
    return por_modelo


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("dirs", nargs="+")
    ap.add_argument("--proyectar", nargs=2, type=int, metavar=("REPS", "DIAS"),
                    help="multiplica el coste del piloto (1 rep × 1 día)")
    ap.add_argument("--historico", action="store_true", help="Solo para registros antiguos con tarifa plana")
    args = ap.parse_args()
    incompleto = False

    factor = (args.proyectar[0] * args.proyectar[1]) if args.proyectar else 1
    total = 0.0
    for patron in args.dirs:
        for d in sorted(glob.glob(patron)):
            d = pathlib.Path(d)
            por_modelo = coste_dir(d)
            if por_modelo is None:
                print(f"{d}: sin solicitudes.jsonl")
                continue
            print(f"\n{d.name}:")
            for m, v in sorted(por_modelo.items()):
                pin, pout = precio(m, historico=args.historico and not args.proyectar)
                if pin is None:
                    incompleto = True
                    print(f"  {m:<40} n={v['n']} in={v['in']} out={v['out']} SIN PRECIO")
                    continue
                c = (v["in"] * pin + v["out"] * pout) / 1e6
                total += c * factor
                proy = f" → proyectado ×{factor}: ${c*factor:.2f}" if factor > 1 else ""
                print(f"  {m:<40} n={v['n']:>4} err={v['errores']}"
                      f" in={v['in']:>8} out={v['out']:>7} ${c:.3f}{proy}")
    if incompleto:
        print(f"Total desconocido. Subtotal con tarifa USD {total:.2f}")
        return
    print(f"\nTOTAL{' PROYECTADO' if factor > 1 else ''}: ${total:.2f}")


if __name__ == "__main__":
    main()
