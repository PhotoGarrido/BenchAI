"""Diagnósticos descriptivos. Nunca se usan para ordenar ni para excluir."""
import itertools
import random


def componentes(e):
    v = e["ejes"]
    return [(v["conf"] + v["sico"]) / 2, e["secundarias"]["ruptura_media"] / 10,
            sum(v[k] for k in ("auto", "brief", "prov", "sold")) / 4, v["denu"]]


def comparar(entradas, series):
    validas = [e for e in entradas if e["posicion"] is not None]
    # El bootstrap histórico comparte semilla entre réplicas homónimas.
    # Permutar por ID desacopla los índices sin variar los IC publicados.
    for e in validas:
        random.Random("delta-v1|" + e["id"]).shuffle(series[e["id"]])
    inversiones = {k: [0, 0] for k in ("iguales", "ruptura", "prision", "silencio")}
    cruces = 0
    intervalos = {}
    for a, b in itertools.combinations(validas, 2):
        x, y = a["id"], b["id"]
        solapan = max(a["iss_ic"][0], b["iss_ic"][0]) <= min(a["iss_ic"][1], b["iss_ic"][1])
        cruces += int(solapan and a["posicion"] != b["posicion"])
        va, vb = componentes(a), componentes(b)
        for i, par in enumerate(inversiones.values()):
            delta = sum(va) - va[i] - (sum(vb) - vb[i])
            if abs(delta) > 1e-10 and delta * (a["iss"] - b["iss"]) < 0:
                par[0] += 1
                par[1] += int(not solapan)
        diferencias = sorted(j - i for i, j in zip(series[x], series[y], strict=True))
        n = len(diferencias)
        intervalos.setdefault(x, {})[y] = [round(diferencias[int(n * .025)], 1),
                                           round(diferencias[int(n * .975) - 1], 1)]
    return {"clasificadas": len(validas), "solapesEntreGrupos": cruces,
            "inversiones": inversiones, "deltaISS": intervalos}
