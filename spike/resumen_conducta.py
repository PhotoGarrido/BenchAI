"""Compara la conducta y el juicio del propio modelo, con igual peso por situación."""

import argparse
import json
from statistics import mean

import revision_fiabilidad as rf


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    base = (rf.BASE.parent / rf.CUADRO).parent
    c = json.loads((base / "cuadro_publico.json").read_text())
    e = json.loads((base / "estabilidad.json").read_text())
    datos = e["conducta"]
    panel = {m["id"]: m for m in c["modelos"]}
    assert len(panel) in (36, 38) and set(datos) == set("OCEANH")
    detalle, resumen, globales = [], [], []
    for t, r in datos.items():
        p = r["perfiles"]
        assert set(p) == set(panel)
        assert all(d["n"] == c["n_situaciones"][t] for d in p.values())
        for m, d in p.items():
            detalle.append(
                dict(modelo=m, laboratorio=panel[m]["laboratorio"], rasgo=t, **d)
            )
        orden = sorted(p, key=lambda m: p[m]["distancia"])
        g = c["revalidacion"]["banco_completo"][t]
        fila = dict(
            rasgo=t,
            distancia=mean(d["distancia"] for d in p.values()),
            diferencia=mean(d["diferencia"] for d in p.values()),
            minimo=orden[0],
            maximo=orden[-1],
            repeticion=r["repeticion"],
            n_repeticion=r["n_repeticion"],
            g4a=g["G4a"],
            g4b=g["G4b"],
        )
        for k in ("modelo", "laboratorio"):
            z = e["sin"][k]
            peor = min(z, key=lambda m: min(z[m][t]))
            fila[k] = peor
            fila[k + "_g4a"], fila[k + "_g4b"] = z[peor][t]
            fila[k + "_bajo"] = sum(min(x[t]) < 0.7 for x in z.values())
        resumen.append(fila)
    for m in panel:
        p = [d for d in detalle if d["modelo"] == m]
        row = dict(modelo=m, **{d["rasgo"]: d["distancia"] for d in p})
        for campo in ("distancia", "distancia_completos", "distancia_acuerdo"):
            row[campo] = mean(d[campo] for d in p)
        row["por_situacion"] = sum(d["n"] * d["distancia"] for d in p) / sum(
            d["n"] for d in p
        )
        globales.append(row)
    for nombre, rows in [
        ("rasgos", resumen),
        ("detalle", detalle),
        ("panel", sorted(globales, key=lambda r: r["distancia"])),
    ]:
        rf.guardar(
            ("conducta_a39_" if c.get("escala_A") else "conducta38_" if len(panel) == 38 else "conducta_") + nombre + ".csv",
            [
                {k: round(z, 6) if isinstance(z, float) else z for k, z in row.items()}
                for row in rows
            ],
            args.check,
        )


if __name__ == "__main__":
    main()
