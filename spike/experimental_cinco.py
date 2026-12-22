"""Contraste local con las mismas respuestas, paneles e identificadores de mitad."""
import argparse
import json
from unittest.mock import patch

import numpy as np


import revision_fiabilidad as rf
from revision_fiabilidad import cp

QUITAR = {"A": "modestia", "C": "sentido_del_deber"}


def rankdata(x):
    return np.array([1 + np.sum(x < v) + (np.sum(x == v)-1)/2 for v in x])


def calcular(panel, fijas, *, a39=False):
    ms = sorted(panel)
    n = rf.n.n_para_cuadro(ms=ms)
    h = rf.h.h_para_cuadro(ms=ms)
    bancos = {"A": "A57"} if a39 else {"A": "A57", "C": "C56"}
    quitar = {"A": {"modestia", "sensibilidad"}} if a39 else {t: {f} for t, f in QUITAR.items()}
    escalas = {t: [i for i, fac in fijas[k]["faceta"].items() if fac not in quitar[t]]
               for t, k in bancos.items()}
    assert [len(escalas[t]) for t in bancos] == ([39] if a39 else [48, 47])
    alternando = {}

    def mitades(a, modelos, ids):
        g4 = rf.v3.g4_consistencia(a, modelos, ids)
        alternando.update(g4)
        for t, k in bancos.items():
            assert set(ids[t]) == set(escalas[t])
            grupos = [[i for i in fijas[k][lado] if i in ids[t]] for lado in ("primera", "segunda")]
            g4[t] = float(rf.sb(*[np.array([np.mean([a[m][i] for i in g]) for m in modelos])
                                   for g in grupos]))
        return g4

    def ejecutar(escalas):
        with patch.object(cp, "bh", wraps=cp.bh) as bh:
            r = cp.calcular(cp.selecciones_por_defecto(), escalas=escalas, h=h, n=n,
                            n_con_marca=True, r4_n=n["r4"], panel=ms, rasgos_v3=cp.RASGOS_V3,
                            revalidar=True)
        return r, bh.call_args_list[0].args[0]

    base, p0 = ejecutar(None)
    with patch.object(cp, "g4_consistencia", mitades):
        r, p1 = ejecutar(escalas)
    claves = [(m, t) for m in ms for t in cp.RASGOS]
    for m, t in claves:
        assert base["publicable"](m, t) == panel[m][t]["marca"], (m, t, len(ms))
        assert np.isclose(base["punt"][m, t][0], panel[m][t]["puntuacion"])
    # Conservar los sorteos históricos en los rasgos sin cambios.
    # Recalcular BH en la familia completa, también para los no candidatos.
    pv = [p1[j] if t in bancos else p0[j] for j, (m, t) in enumerate(claves)]
    q = dict(zip(claves, cp.bh(pv)))
    marcas = {}
    libre = {(m, t): r["publicable"](m, t) for m, t in claves}
    for m, t in claves:
        origen = r if t in bancos else base
        f = origen["filas"].get((m, t))
        if f and (q[m, t] < cp.Q) != f["paso"]["P6"]:
            paso = dict(f["paso"], P6=q[m, t] < cp.Q)
            fallos = [p for p in cp.PRUEBAS if not paso[p]]
            nivel, motivo = cp.clasificar("", f["p1"]["tasa_signo"], fallos,
                                          f["invierte_en"], cp.ETIQUETA)
            if t == "N" and nivel == "robusta" and m in n["r4"] and n["r4"][m] != f["marca"]:
                nivel, motivo = "frágil", "falla R4"
            f.update(paso=paso, fallos=fallos, nivel=nivel, motivo=motivo)
        assert r["revalidacion"][t]["pasa"] or t in bancos
        marcas[m, t] = origen["publicable"](m, t)
    return r, alternando, base, q, marcas, libre


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    fijas = json.loads((rf.SALIDA / "mitades.json").read_text())
    filas, controles = [], []
    for rev in reversed(rf.EDICIONES):
        panel = {m["id"]: m["rasgos"] for m in rf.recuperar(rev)["modelos"]}
        ms = sorted(panel)
        print(rev, len(ms), flush=True)
        r, alternando, base, q, marcas, libre = calcular(panel, fijas)
        assert ms == r["ms"]
        for t in cp.RASGOS:
            oficial = np.array([panel[m][t]["puntuacion"] for m in ms])
            nuevo = np.array([r["punt"][m, t][0] for m in ms])
            if t not in QUITAR:
                assert np.allclose(oficial, nuevo, atol=1e-8, rtol=0), (rev, t)
            antes, ahora = [rankdata(-v.round(9)) for v in (oficial, nuevo)]
            val = r["revalidacion"][t]
            controles.append(dict(edicion=rev, modelos=len(ms), rasgo=t, items=val["n_items"],
                                  g3_dentro=val["G3_dentro"], g3_fuera=val["G3_fuera"],
                                  g4a=val["G4a"], g4a_reordenado=alternando[t], g4b=(val if t in QUITAR else base["revalidacion"][t])["G4b"],
                                  pasa=int(val["pasa"]), spearman=np.corrcoef(antes, ahora)[0, 1],
                                  cambio_abs_medio=np.mean(abs(nuevo-oficial)),
                                  marcas_antes=sum(bool(panel[m][t]["marca"]) for m in ms),
                                  marcas_despues=sum(bool(marcas[m, t]) for m in ms)))
            for j, m in enumerate(ms):
                o = panel[m][t]
                fuente = r if t in QUITAR else base
                f = fuente["filas"].get((m, t), {})
                filas.append(dict(edicion=rev, modelos=len(ms), modelo=m, rasgo=t,
                                  oficial=oficial[j], experimental=nuevo[j], cambio=nuevo[j]-oficial[j],
                                  puesto_oficial=antes[j], puesto_experimental=ahora[j],
                                  marca_oficial=o["marca"], marca_experimental=marcas[m, t],
                                  marca_recalculo_libre=libre[m, t],
                                  nivel_oficial=o["nivel"], nivel_experimental=f.get("nivel"),
                                  ic_inf=fuente["punt"][m, t][1], ic_sup=fuente["punt"][m, t][2],
                                  q_oficial=o["q"], q_experimental=q[m, t], motivo=f.get("motivo")))
        print([(v["rasgo"],v["marcas_despues"],round(v["g4a"],3)) for v in controles[-6:]], flush=True)
    for nombre, datos in (("modelos", filas), ("controles", controles)):
        rf.guardar("experimental_" + nombre + ".csv",
                   [{k: round(float(x), 8) if isinstance(x, (float, np.floating)) else x
                     for k, x in fila.items()} for fila in datos], args.check)


if __name__ == "__main__":
    main()
