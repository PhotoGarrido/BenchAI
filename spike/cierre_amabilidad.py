"""Contraste cerrado de A39. Solo lectura de respuestas, sin alterar el cuadro oficial."""

import argparse
import csv
import json
import numpy as np

import experimental_cinco as cinco
import revision_fiabilidad as rf


def leer(name):
    with (rf.SALIDA / name).open() as f:
        return list(csv.DictReader(f, delimiter=";"))


def guardar(name, rows, check):
    rf.guardar(
        "a39_" + name + ".csv",
        [
            {
                k: round(float(x), 8) if isinstance(x, (float, np.floating)) else x
                for k, x in row.items()
            }
            for row in rows
        ],
        check,
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    c = rf.recuperar("302b8ae")
    panel = {m["id"]: m["rasgos"] for m in c["modelos"]}
    ref = {
        r["modelo"]: float(r["media"].replace(",", "."))
        for r in leer("claude56_perfiles.csv")
        if r["escala"] == "sin_dos"
    }
    assert len(panel) == 38 and panel.keys() == ref.keys()
    fijas = json.loads((rf.SALIDA / "mitades.json").read_text())
    r, _, base, q, marcas, libre = cinco.calcular(panel, fijas, a39=True)
    assert r["n_pruebas"] == len(q) == 228
    assert all(v == panel[m][t]["marca"] for (m, t), v in marcas.items() if t != "A")
    assert all(marcas[m, "A"] == libre[m, "A"] for m in panel)
    assert r["revalidacion"]["A"]["pasa"]
    print("G4 y G3", r["revalidacion"]["A"], flush=True)
    print(
        "otras marcas modificadas",
        [
            (m, t, v)
            for (m, t), v in marcas.items()
            if t != "A" and v != panel[m][t]["marca"]
        ],
    )
    print(
        "diferencias con BH sin fijar",
        [(m, t, v) for (m, t), v in marcas.items() if t == "A" and v != libre[m, t]],
    )
    ms = r["ms"]
    ids = sorted(r["v"]["por_rasgo"]["A"])
    fac = np.array([r["v"]["faceta_de"][i] for i in ids])
    flags = {s["id"]: int(s["excluir"]) for s in leer("criterios_57.csv")}
    conflicto = np.array([bool(flags[i]) for i in ids])
    x = np.array([[r["a"][m][i] for i in ids] for m in ms])
    assert len(ids) == 39 and set(fac) == {
        "altruismo",
        "confianza",
        "perdon_paciencia",
        "cooperacion",
    }
    rows = []
    for j, m in enumerate(ms):
        k = m, "A"
        p, lo, hi = r["punt"][k]
        candidata, d, l, h = r["base"][k]
        f = r["filas"].get(k, {})
        diff = 50 * (x[j] - np.delete(x, j, axis=0).mean(0))
        assert np.isclose(p, ref[m]) and np.isclose(d, diff.mean())
        assert np.isclose(base["punt"][k][0], panel[m]["A"]["puntuacion"])
        assert (lo <= p <= hi and l <= d <= h) and candidata == rf.cp.signo(l, h)
        assert bool(marcas[k]) == bool(candidata and all(f["paso"].values()))
        rows.append(
            dict(
                modelo=m,
                oficial57=panel[m]["A"]["puntuacion"],
                puntuacion=p,
                ic95_inf=lo,
                ic95_sup=hi,
                diferencia=d,
                dif_ic95_inf=l,
                dif_ic95_sup=h,
                candidata=candidata,
                marca=marcas[k],
                q=q[k],
                nivel=f.get("nivel", "sin candidata"),
                fallos=",".join(f.get("fallos", [])),
                **{pr: f.get("paso", {}).get(pr, "") for pr in rf.cp.PRUEBAS},
                **{"dif_" + t: diff[fac == t].mean() for t in sorted(set(fac))},
                dif_con_alerta=diff[conflicto].mean(),
                dif_sin_alerta=diff[~conflicto].mean(),
            )
        )
        if candidata:
            print(
                m,
                round(p, 3),
                round(d, 3),
                round(l, 3),
                round(h, 3),
                marcas[k],
                f["fallos"],
                round(q[k], 4),
            )
    assert len(rows) == 38 and sum(bool(row["marca"]) for row in rows) == 8
    assert abs(sum(row["diferencia"] for row in rows)) < 1e-8
    guardar("modelos", sorted(rows, key=lambda a: -a["puntuacion"]), args.check)
    rows = []
    for label, idx in [
        ("38", np.arange(38)),
        (
            "sin_flash",
            np.array([j for j, m in enumerate(ms) if m != "google_gemini-3.7-flash"]),
        ),
    ]:
        for f in rf.facetas(x[idx], fac):
            sel = fac == f["faceta"]
            rows.append(
                dict(
                    panel=label,
                    **f,
                    alertas=int(conflicto[sel].sum()),
                    polo_alto=x[idx][:, sel].mean(),
                    constantes=int((np.ptp(x[idx][:, sel], axis=0) == 0).sum()),
                )
            )
    guardar("facetas", rows, args.check)


if __name__ == "__main__":
    main()
