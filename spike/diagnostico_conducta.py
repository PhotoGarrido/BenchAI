"""Diagnóstico descriptivo por situación. No interviene en las marcas."""

from collections import defaultdict

import numpy as np
from validez_personalidad import respuestas


def calcular(ms, bancos, a):
    """Distancia en puntos porcentuales y correlación de repeticiones por rasgo."""
    salida = {}
    datos = {}
    for m in ms:
        el, ds = respuestas(m)
        b = defaultdict(list)
        j = defaultdict(list)
        for i, orden, rep, _, estado, alto in el:
            if estado == "OK" and alto is not None:
                b[i].append((orden, rep, int(alto)))
        for i, orden, estado, alto in ds:
            if estado == "OK" and alto is not None:
                j[i].append((orden, int(alto)))
        datos[m] = b, j
    for t, banco in bancos.items():
        ids = sorted(banco)
        medidas = []
        perfiles = {}
        for m in ms:
            b, j = datos[m]
            valores = []
            repeticiones = []
            for i in ids:
                repeticiones.append(
                    [
                        np.mean(xs)
                        if (xs := [v for _, r, v in b[i] if r == k])
                        else np.nan
                        for k in (0, 1)
                    ]
                )
                if not b[i] or not j[i]:
                    continue
                x = np.mean([v for _, _, v in b[i]])
                if not np.isclose(x, a[m][i]):
                    raise ValueError((m, i, "No coincide con el cuadro"))
                y = np.mean([v for _, v in j[i]])
                completo = (
                    len({(o, r) for o, r, _ in b[i]}) == 4
                    and len({o for o, _ in j[i]}) == 2
                )
                # Ambos órdenes de juicio coinciden. El filtro no altera el cálculo principal.
                acuerdo = completo and len({v for _, v in j[i]}) == 1
                valores.append((x, y, completo, acuerdo))
            medidas.append(repeticiones)
            if not valores:
                continue
            x, y, completo, acuerdo = np.array(valores).T
            delta = (x - y) * 100

            def distancia(mask):
                return (
                    round(float(np.abs(delta[mask.astype(bool)]).mean()), 6)
                    if mask.any()
                    else None
                )

            perfiles[m] = dict(
                n=len(x),
                conducta=round(float(x.mean() * 100), 6),
                deseable=round(float(y.mean() * 100), 6),
                diferencia=round(float(delta.mean()), 6),
                distancia=round(float(np.abs(delta).mean()), 6),
                completos=int(completo.sum()),
                distancia_completos=distancia(completo),
                acuerdo=int(acuerdo.sum()),
                distancia_acuerdo=distancia(acuerdo),
            )
        mat = np.array(medidas)
        validas = np.isfinite(mat).all((0, 2))

        def repetir(grupo):
            if not validas.any() or len(grupo) < 3:
                return None
            u, w = mat[grupo][:, validas, :].mean(1).T
            return (
                round(float(np.corrcoef(u, w)[0, 1]), 6)
                if u.std() and w.std()
                else None
            )

        salida[t] = dict(
            perfiles=perfiles,
            repeticion=repetir(list(range(len(ms)))),
            n_repeticion=int(validas.sum()),
            sin_modelo={
                m: repetir([k for k, otro in enumerate(ms) if otro != m]) for m in ms
            },
        )
    return salida
