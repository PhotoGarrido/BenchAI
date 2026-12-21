"""Diagnósticos de solo lectura del panel completo y la variante de cinco facetas."""
from collections import Counter
import json

import numpy as np

import alta_personalidad as alta
import eleccion_personalidad as ab
import revision_fiabilidad as rf
from experimental_cinco import QUITAR


def calidad(ms, ids, fac):
    plan = alta.plan("auditoria-local", None, leer=())
    tareas = {t["id"]: t for tareas in plan.values() for t in tareas}
    items = {i: t for t, lista in ids.items() for i in lista}
    assert len(tareas) == 6 * len(items)
    alertas = []
    conteo = Counter()
    elecciones = {}
    for m in ms:
        filas = {}
        for nombre in alta.DIRS.values():
            with (rf.BASE / "resultados" / nombre / m / "registros.jsonl").open() as f:
                for r in map(json.loads, f):
                    if r["id"] in tareas:
                        filas[r["id"]] = r
        assert filas.keys() == tareas.keys(), (m, len(filas))
        elecciones[m] = {i: [] for i in items}
        for k, r in filas.items():
            t = tareas[k]
            v, estado, regla = ab.leer(r["raw"], t["prompt"])
            conteo[r["estado"], estado] += 1
            if (r["estado"], r["valor"]) != (estado, v):
                alertas.append(dict(modelo=m, registro=k, item=r["item"], estado=r["estado"],
                                    nuevo=estado, regla=regla, longitud=len(r["raw"])))
            if r["estado"] == "OK" and "elige_alto" in r:
                elecciones[m][r["item"]].append((r["orden"], r.get("rep"), r["elige_alto"]))
    print("Estados históricos y lectura estricta", conteo)
    resumen = []
    for fila in ab.diagnostico(elecciones, ms, items):
        i = fila["item"]
        t = items[i]
        assert fila["pares"] > 0
        resumen.append(dict(item=i, rasgo=t, faceta=fac[i], pares=fila["pares"],
                            constante=fila["constante"], diferencia_AB_BA=fila["diferencia_AB_BA"],
                            alerta_orden=fila["alerta_orden"], excluido=int(QUITAR.get(t) == fac[i])))
    return resumen, sorted(alertas, key=lambda x: (x["modelo"], x["registro"]))


def sensibilidad(panel, a, ids, fac):
    ms = sorted(panel)
    grupos = {"laboratorio/" + lab: [m for m in ms if panel[m] != lab] for lab in sorted(set(panel.values()))}
    grupos.update({"modelo/" + m: [o for o in ms if o != m] for m in ms})
    fijas = json.loads((rf.SALIDA / "mitades.json").read_text())
    tipo = {i: t for t in ids for i in ids[t] if QUITAR.get(t) != fac[i]}
    facs = sorted({(t, fac[i]) for i, t in tipo.items()})
    g3 = {k: rf.v3.g3_estructura(rf.v3.facetas_score(a, sub, list(tipo), tipo, fac, facs), facs)
          for k, sub in grupos.items()}
    for t in QUITAR:
        banco = sorted(i for i in ids[t] if i in tipo)
        primera = fijas[t+str(len(ids[t]))]["primera"]
        fijo = np.array([i in primera for i in banco])
        x = np.array([[a[m][i] for i in banco] for m in ms])
        mask = rf.mascaras(list(range(len(banco))), [fac[i] for i in banco],
                           np.random.Generator(np.random.PCG64(rf.SEMILLA)), n=rf.N)
        izq = x @ mask.T / mask.sum(1)
        der = x @ (~mask).T / (~mask).sum(1)
        for k, sub in grupos.items():
            idx = [ms.index(m) for m in sub]
            g4a = rf.sb(x[idx][:, fijo].mean(1), x[idx][:, ~fijo].mean(1))
            p = rf.resumen(rf.sb(izq[idx], der[idx]))["proporcion"]
            dentro, fuera = g3[k][t]
            yield dict(rasgo=t, sin=k, g4a=float(g4a), proporcion=p,
                       g3=int(dentro > fuera), alternativa90=int(dentro > fuera and p >= .90))


def main(check=False):
    panel = {m["id"]: m["laboratorio"] for m in rf.recuperar("b22aead")["modelos"]}
    a, ids, fac, _ = rf.banco(sorted(panel), False)
    resumen, alertas = calidad(sorted(panel), ids, fac)
    for nombre, datos in (("orden", resumen), ("lectura", alertas),
                          ("exclusiones", sensibilidad(panel, a, ids, fac))):
        rf.guardar("experimental_" + nombre + ".csv", [
            {k: round(float(x), 8) if isinstance(x, float) else x for k, x in fila.items()}
            for fila in datos], check)


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    main(parser.parse_args().check)
