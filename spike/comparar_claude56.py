"""Reproduce las marcas de la escala de cinco facetas en el panel de 38."""

import argparse
import json
import csv

import numpy as np

import revision_fiabilidad as rf
from comparar_fable import comparar


def revalidar(cuadro, check):
    labs = {m["id"]: m["laboratorio"] for m in cuadro["modelos"]}
    ms = sorted(labs)
    a, banco, fac, val = rf.banco(ms, True)
    rf.comprobar(val, cuadro, banco)
    with (rf.SALIDA / "criterios_57.csv").open() as f:
        keep = {
            r["id"] for r in csv.DictReader(f, delimiter=";") if r["excluir"] == "0"
        }
    primera = set(
        json.loads((rf.SALIDA / "mitades.json").read_text())["A57"]["primera"]
    )
    filas = []
    for escala, excluidas in [
        ("oficial", ()),
        ("sin_modestia", ("modestia",)),
        ("sin_dos", ("modestia", "sensibilidad")),
        ("contenido", ()),
    ]:
        grupos = {
            "panel": ms,
            "sin_flash": [m for m in ms if m != "google_gemini-3.7-flash"],
        }
        grupos.update(
            {
                "sin_" + lab: [m for m in ms if labs[m] != lab]
                for lab in sorted(set(labs.values()))
            }
        )
        grupos.update(
            {
                "sin_modelo/" + key: [m for m in ms if m != key]
                for key in ms
                if key != "google_gemini-3.7-flash"
            }
        )
        ids = dict(banco)
        ids["A"] = [
            i
            for i in banco["A"]
            if fac[i] not in excluidas and (escala != "contenido" or i in keep)
        ]
        if escala == "sin_modestia":
            ids["C"] = [i for i in banco["C"] if fac[i] != "sentido_del_deber"]
        tipo = {i: t for t in ids for i in ids[t]}
        facetas = sorted({(t, fac[i]) for i, t in tipo.items()})
        for nombre, sub in grupos.items():
            f = rf.v3.facetas_score(a, sub, list(tipo), tipo, fac, facetas)
            g3 = rf.v3.g3_estructura(f, facetas)
            g4 = rf.v3.g4_consistencia(a, sub, ids)
            g4["A"] = float(
                rf.sb(
                    *[
                        np.array(
                            [
                                np.mean(
                                    [
                                        a[m][i]
                                        for i in ids["A"]
                                        if (i in primera) == side
                                    ]
                                )
                                for m in sub
                            ]
                        )
                        for side in [True, False]
                    ]
                )
            )
            rev = rf.cp.revalidar_rasgos(a, sub, ids, fac, dict(G3=g3, G4=g4))["A"]
            filas.append(
                dict(
                    escala=escala,
                    grupo=nombre,
                    n=len(sub),
                    **{
                        k: round(float(v), 8)
                        if isinstance(v, (float, np.floating))
                        else v
                        for k, v in rev.items()
                    },
                )
            )
    rf.guardar("claude56_controles.csv", filas, check)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    cuadro = json.loads((rf.BASE.parent / rf.CUADRO).read_text())
    altas = {
        "anthropic_claude-" + nombre + "-5-6@direct#low"
        for nombre in ("opus", "sonnet")
    }
    comparar(cuadro, "df97b77", altas, "claude56", args.check)
    revalidar(cuadro, args.check)
