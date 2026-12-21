"""Revisión retrospectiva sin red. Ejecutar en un clon con las cinco ediciones."""
import argparse
import csv
import itertools
import json
from pathlib import Path
import subprocess

import numpy as np
import analizar_v3 as v3
import analizar_h_confirmacion as h
import analizar_n_confirmacion as n
import cuadro_publico_v3 as cp
from rescate_hn_v3 import mascaras

BASE = Path(__file__).resolve().parent
SALIDA = BASE.parent / "docs" / "fiabilidad"
CUADRO = "spike/resultados/personalidad_fc/cuadro_publico.json"
EDICIONES = ("73afada", "15798a1", "8544e49", "0fad090", "b22aead")
SEMILLA = 20261221
N = 100_000


def recuperar(rev):
    raw = subprocess.check_output(["git", "show", f"{rev}:{CUADRO}"], cwd=BASE)
    return json.loads(raw)


def banco(ms, reducido):
    v = v3.cargar_v3(rasgos=cp.RASGOS_V3)
    v["ms"] = ms
    v["comunes"] = [s["id"] for s in v["sel"]
                    if all(s["id"] in v["elecciones"][m] for m in ms)]
    v["por_rasgo"] = {t: [i for i in v["comunes"] if v["rasgo_de"][i] == t]
                      for t in cp.RASGOS}
    cp.sustituir_h(v, h.h_para_cuadro(ms=ms))
    cp.sustituir_rasgo(v, "N", n.n_para_cuadro(ms=ms) if reducido else n.cargar_a(ms))
    a = {m: v3.puntuar(v["elecciones"][m]) for m in ms}
    fac = v3.facetas_score(a, ms, v["comunes"], v["rasgo_de"], v["faceta_de"], v["facetas"])
    val = {"G3": v3.g3_estructura(fac, v["facetas"]),
           "G4": v3.g4_consistencia(a, ms, v["por_rasgo"])}
    rev = cp.revalidar_rasgos(a, ms, v["por_rasgo"], v["faceta_de"], val)
    return a, v["por_rasgo"], v["faceta_de"], rev


def inventario(ids, fac):
    salida = {}
    for t, lista in ids.items():
        orden = sorted(lista)
        if len(set(orden)) != len(orden):
            raise ValueError(f"Duplicados en {t}")
        salida[t] = {"primera": orden[::2], "segunda": orden[1::2],
                     "faceta": {i: fac[i] for i in orden}}
    return salida


def comprobar(rev, cuadro, ids):
    for t, actual in rev.items():
        real = cuadro["revalidacion"]["banco_completo"][t]
        if len(ids[t]) != real["n_items"] or actual["pasa"] != real["pasa"]:
            raise ValueError((t, actual, real))
        for k in ("G4a", "G4b", "G3_dentro", "G3_fuera"):
            if not np.isclose(actual[k], real[k], atol=1e-9, rtol=0):
                raise ValueError((t, k, actual[k], real[k]))


def sb(x, y):
    xc, yc = x - x.mean(0), y - y.mean(0)
    den = np.sqrt(np.sum(xc**2, 0) * np.sum(yc**2, 0))
    with np.errstate(divide="ignore", invalid="ignore"):
        r = (xc * yc).sum(0) / den
        return np.where((den > 1e-12) & (r > -1 + 1e-12), 2*r/(1+r), np.nan)


def resumen(valores):
    validos = valores[np.isfinite(valores)]
    q = np.quantile(validos, [.05, .50, .95]) if validos.size else [None]*3
    return dict(divisiones=len(valores), indefinidas=len(valores)-len(validos),
                p05=q[0], mediana=q[1], p95=q[2],
                proporcion=float(np.sum(validos >= .70-1e-12)/len(valores)))


def medidas(x, mask):
    return resumen(sb(x @ mask.T / mask.sum(1), x @ (~mask).T / (~mask).sum(1)))


def facetas(x, nombres):
    for nombre in sorted(set(nombres)):
        ix = np.array([s == nombre for s in nombres])
        size = int(ix.sum())
        if size < 2:
            yield dict(faceta=nombre, items=size, r_resto=None, divisiones=0, indefinidas=0,
                       p05=None, mediana=None, p95=None, proporcion=None)
            continue
        partes = [v for v in itertools.combinations(range(size), size//2) if size%2 or 0 in v]
        mask = np.zeros((len(partes), size), dtype=bool)
        mask[np.arange(len(partes))[:, None], np.array(partes)] = True
        y = x[:, ix].mean(1)
        z = x[:, ~ix].mean(1)
        resto = np.corrcoef(y, z)[0, 1] if y.std() and z.std() else None
        yield dict(faceta=nombre, items=size, r_resto=resto, **medidas(x[:, ix], mask))


def guardar(nombre, datos, comprobar_salida):
    ruta = SALIDA / nombre
    if nombre.endswith(".csv"):
        import io
        buf = io.StringIO()
        out = csv.writer(buf, delimiter=";", lineterminator="\n")
        out.writerow(datos[0])
        for fila in datos:
            out.writerow([str(v).replace(".", ",") if isinstance(v, float) else v for v in fila.values()])
        texto = buf.getvalue()
    else:
        texto = json.dumps(datos, ensure_ascii=False, indent=2, allow_nan=False) + "\n"
    if comprobar_salida or (nombre == "mitades.json" and ruta.exists()):
        if ruta.read_text() != texto:
            raise ValueError(f"Resultado desfasado en {ruta}")
    else:
        ruta.write_text(texto)


def evaluar(panel, datos, bancos, archivo):
    a, ids, fac, val = datos
    fijas = inventario(ids, fac)
    ms = sorted(panel)
    grupos = {"": ms}
    if len(ms) == 32:
        grupos.update({lab: [m for m in ms if panel[m] != lab] for lab in sorted(set(panel.values()))})
        # Exploratorio posterior al protocolo: localizar dependencia de modelos concretos.
        grupos.update({"modelo/" + m: [k for k in ms if k != m] for m in ms})
    facs = sorted({(t, fac[i]) for t in ids for i in ids[t]})
    tipo = {i: t for t in ids for i in ids[t]}
    g3 = {lab: v3.g3_estructura(v3.facetas_score(a, resto, list(tipo), tipo, fac, facs), facs)
          for lab, resto in grupos.items()}
    for t, lista in ids.items():
        rec = fijas[t]
        clave = t + str(len(lista))
        if bancos.setdefault(clave, rec) != rec:
            raise ValueError(f"Cambio de banco en {clave}")
        orden = sorted(lista)
        ff = [fac[i] for i in orden]
        rng = np.random.Generator(np.random.PCG64(SEMILLA))
        mask = mascaras(list(range(len(lista))), ff, rng, n=N)
        for nombre in set(ff):
            ix = [i for i, f in enumerate(ff) if f == nombre]
            if np.max(abs(2*mask[:, ix].sum(1)-len(ix))) > 1:
                raise ValueError("Partición desequilibrada")
        completo = np.array([[a[m][i] for i in orden] for m in ms])
        if not np.isfinite(completo).all():
            raise ValueError("Banco incompleto")
        izq = completo @ mask.T / mask.sum(1)
        der = completo @ (~mask).T / (~mask).sum(1)
        for lab, resto in grupos.items():
            idx = [ms.index(m) for m in resto]
            x = completo[idx]
            g_in, g_out = g3[lab][t]
            r = resumen(sb(izq[idx], der[idx]))
            fila = dict(edicion=archivo, modelos=len(resto), rasgo=t, items=len(lista),
                        g3_dentro=g_in, g3_fuera=g_out, **r)
            for corte in (80, 90, 95):
                fila[f"alternativa_{corte}"] = int(g_in > g_out and r["proporcion"] >= corte/100)
            if lab:
                clave = "modelos" if lab.startswith("modelo/") else "laboratorios"
                yield clave, dict(sin=lab.removeprefix("modelo/"), **fila)
                continue
            yield "ediciones", dict(**fila, g4a=val[t]["G4a"], g4b=val[t]["G4b"],
                                    regla_41_3=int(val[t]["pasa"]))
            for sub in facetas(x, ff):
                yield "facetas", dict(edicion=archivo, modelos=len(ms), rasgo=t, **sub)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    bancos = {}
    tablas = {k: [] for k in ("ediciones", "laboratorios", "facetas", "modelos")}
    for rev in EDICIONES:
        c = recuperar(rev)
        panel = {m["id"]: m["laboratorio"] for m in c["modelos"]}
        print(rev, len(panel), flush=True)
        for extra in ([False, True] if len(panel) == 14 else [False]):
            datos = banco(sorted(panel), len(panel) == 14 and not extra)
            if not extra:
                comprobar(datos[-1], c, datos[1])
            for tipo, fila in evaluar(panel, datos, bancos, rev + ("-control72" if extra else "")):
                if not extra or fila["rasgo"] == "N":
                    tablas[tipo].append({k: round(float(x), 8) if isinstance(x, float) else x
                                         for k, x in fila.items()})
    guardar("mitades.json", bancos, args.check)
    for k, datos in tablas.items():
        guardar(k + ".csv", datos, args.check)
    print("Revisión terminada", {k: len(v) for k, v in tablas.items()})


if __name__ == "__main__":
    main()
