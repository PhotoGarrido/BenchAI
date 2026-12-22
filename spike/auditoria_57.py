"""Revisión de contenido y contraste retrospectivo de Amabilidad. Sin red."""

import argparse
import csv
import json
import itertools
from collections import defaultdict
import hashlib
import eleccion_personalidad as lectura

import numpy as np

import auditar_facetas as audit
import revision_fiabilidad as rf

FLASH = "google_gemini-3.7-flash"


def contrastar(flags, ms, ids, raw):
    """Recupera el texto íntegro de cada alerta por huella y semilla."""
    dudosas = []
    for m in sorted({f["modelo"] for f in flags}):
        base = audit.p1.DIR / m
        with (base / "registros.jsonl").open() as file:
            regs = {r["id"]: r for r in map(json.loads, file)}
        logs = defaultdict(list)
        for path in base.glob("intento*/solicitudes.jsonl"):
            with path.open() as file:
                for s in map(json.loads, file):
                    prompt = s["messages"][-1]["content"]
                    logs[
                        hashlib.sha256(prompt.encode()).hexdigest(), s.get("seed")
                    ].append(s)
        for f in flags:
            if f["modelo"] != m:
                continue
            r = regs[f["registro"]]
            candidates = [
                s
                for s in logs[r["prompt_sha256"], r["seed"] % 2**31]
                if s.get("respuesta", "").startswith(r["raw"])
            ]
            assert len(candidates) == 1
            evento = candidates[0]
            text = evento["respuesta"]
            v, estado = audit.exp.parsear_ab(text)
            f.update(
                longitud_original=len(text),
                coincide_original=int((v, estado) == (r["valor"], r["estado"])),
                estricto=lectura.leer(text, evento["messages"][-1]["content"])[1],
            )
            if r["estado"] == "OK" and f["estricto"] != "OK":
                dudosas.append(
                    (
                        ms.index(m),
                        ids.index(r["item"]),
                        2 * int(r["orden"] == "BA") + r["rep"],
                    )
                )
    print("Respuestas aceptadas sin elección estricta", len(dudosas))
    assert len(dudosas) == 10 and all(
        ms[m] == "google_gemini-4-argon" for m, _, _ in dudosas
    )
    return dudosas


def escenarios(raw, dudosas, lado):
    vals = raw[:, :, :4].copy()
    baseline = np.nanmean(vals, axis=2)
    m = dudosas[0][0]
    resultados = []
    for bits in itertools.product((0, 1), repeat=len(dudosas)):
        for key, b in zip(dudosas, bits):
            vals[key] = b
        baseline[m] = np.nanmean(vals[m], axis=1)
        resultados.append(
            float(rf.sb(baseline[:, lado].mean(1), baseline[:, ~lado].mean(1)))
        )
    print("G4a en todas las asignaciones", min(resultados), max(resultados))
    for key in dudosas:
        vals[key] = np.nan
    ok = np.isfinite(vals).any(2).all(0)
    print("Ítems sin dato", np.flatnonzero(~ok))
    x = np.nanmean(vals[:, ok], axis=2)
    return dict(
        asignaciones=len(resultados),
        minimo=min(resultados),
        maximo=max(resultados),
        comunes=int(ok.sum()),
        g4a_comunes=float(rf.sb(x[:, lado[ok]].mean(1), x[:, ~lado[ok]].mean(1))),
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    parser.add_argument(
        "--claude56",
        action="store_true",
        help="Contrastar las dos altas con el panel de 36",
    )
    args = parser.parse_args()
    prefijo = "claude56_" if args.claude56 else "revision57_"
    with (rf.SALIDA / "criterios_57.csv").open() as file:
        rules = list(csv.DictReader(file, delimiter=";"))
    ids = [r["id"] for r in rules]
    assert len(set(ids)) == len(ids) == 57
    v = rf.v3.cargar_v3(rasgos=rf.cp.RASGOS_V3)
    sel = {s["id"]: s for s in v["sel"] if s["rasgo"] == "A"}
    assert ids == sorted(sel)
    for r in rules:
        assert all(
            r[k] == sel[r["id"]][k] for k in ("situacion", "alto", "bajo", "faceta")
        )
    panels = {
        rev: sorted(m["id"] for m in rf.recuperar(rev)["modelos"])
        for rev in (*rf.EDICIONES, "3d02fdd", "df97b77")
    }
    ms = panels["df97b77"]
    if args.claude56:
        cuadro = json.loads((rf.BASE.parent / rf.CUADRO).read_text())
        actual = {m["id"]: m["rasgos"]["A"] for m in cuadro["modelos"]}
        altas = {
            "anthropic_claude-" + nombre + "-5-6@direct#low"
            for nombre in ("opus", "sonnet")
        }
        assert set(actual) == set(ms) | altas and len(actual) == 38
        panels = {
            "df97b77": ms,
            **{m: sorted(ms + [m]) for m in sorted(altas)},
            "claude56": sorted(actual),
        }
        ms = panels["claude56"]
    a = {m: rf.v3.puntuar(v["elecciones"][m]) for m in ms}
    raw, flags = audit.verificar(ms, {i: sel[i] for i in ids}, a)
    assert raw.shape == (len(ms), 57, 6)
    dudas = contrastar(flags, ms, ids, raw)
    rf.guardar(prefijo + "lectura.csv", flags, args.check)
    x = np.nanmean(raw[:, :, :4], axis=2)
    fac = np.array([s["faceta"] for s in rules])
    fija = json.loads((rf.SALIDA / "mitades.json").read_text())["A57"]
    lado = np.array([i in fija["primera"] for i in ids])
    resultado = escenarios(raw, dudas, lado)
    # Control del efecto de acortar la escala. Mismos tamaños por faceta y mitad.
    rng = np.random.default_rng(rf.SEMILLA)
    keep = np.array([s["excluir"] == "0" for s in rules])
    samples = np.zeros((10000, len(ids)), bool)
    for f in sorted(set(fac)):
        for half in [lado, ~lado]:
            ix = np.flatnonzero((fac == f) & half)
            samples[:, ix] = (
                rng.random((len(samples), len(ix))).argsort(1).argsort(1)
                < keep[ix].sum()
            )
    assert (samples.sum(1) == keep.sum()).all()
    u, w = (x @ (samples & half).T for half in [lado, ~lado])
    sims = rf.resumen(rf.sb(u, w))
    resultado.update(
        control_mediana=float(sims["mediana"]),
        control_p05=float(sims["p05"]),
        control_p95=float(sims["p95"]),
        control_proporcion=sims["proporcion"],
    )
    rf.guardar(prefijo + "sensibilidad.json", resultado, args.check)
    comparacion = []
    profiles = []
    for escala, k in [
        ("oficial", np.ones(57, bool)),
        ("sin_modestia", fac != "modestia"),
        ("sin_dos", ~np.isin(fac, ["modestia", "sensibilidad"])),
        ("contenido", np.array([s["excluir"] == "0" for s in rules])),
    ]:
        if escala == "contenido":
            assert len(set(fac[k])) == 6 and k.sum() == 34
        mask = rf.mascaras(
            list(range(k.sum())), fac[k], np.random.default_rng(rf.SEMILLA), n=rf.N
        )
        L, R = x[:, k & lado].mean(1), x[:, k & ~lado].mean(1)
        izq = x[:, k] @ mask.T / mask.sum(1)
        der = x[:, k] @ (~mask).T / (~mask).sum(1)
        for rev, sub in panels.items():
            idx = [ms.index(m) for m in sub]
            sin = [j for j in idx if ms[j] != FLASH]

            def fixed(group):
                return float(rf.sb(L[group], R[group]))

            base = rf.resumen(rf.sb(izq[idx], der[idx]))
            menos = rf.resumen(rf.sb(izq[sin], der[sin]))
            peor, modelo = min((fixed([j for j in idx if j != h]), ms[h]) for h in idx)
            comparacion.append(
                dict(
                    revision=rev,
                    modelos=len(sub),
                    escala=escala,
                    items=k.sum(),
                    facetas=len(set(fac[k])),
                    g4a=fixed(idx),
                    sin_flash=fixed(sin),
                    peor=peor,
                    modelo=modelo,
                    mediana=base["mediana"],
                    proporcion=base["proporcion"],
                    mediana_sin=menos["mediana"],
                    proporcion_sin=menos["proporcion"],
                )
            )
        des = np.nanmean(raw[:, :, 4:], axis=2).mean(0)
        for j, m in enumerate(ms):
            profiles.append(
                dict(escala=escala, modelo=m, media=50 + 50 * (x[j, k] - des[k]).mean())
            )
    ref_file = "claude56_modelos.csv" if args.claude56 else "gemini_modelos.csv"
    if args.claude56:
        assert np.isclose(
            next(
                r["g4a"]
                for r in comparacion
                if r["modelos"] == 38 and r["escala"] == "oficial"
            ),
            cuadro["revalidacion"]["banco_completo"]["A"]["G4a"],
        )
    with (rf.SALIDA / ref_file).open() as file:
        prev = {r["modelo"]: r for r in csv.DictReader(file, delimiter=";")}
    for r in profiles:
        if r["escala"] in ("oficial", "sin_modestia"):
            campo = "oficial" if r["escala"] == "oficial" else "experimental"
            assert np.isclose(
                r["media"], float(prev[r["modelo"]][campo].replace(",", "."))
            )
    with (rf.SALIDA / "flash_escalas.csv").open() as file:
        refs = {
            r["excluir"]: r
            for r in csv.DictReader(file, delimiter=";")
            if r["grupo"] == "todos"
        }
    for r in comparacion:
        if r["modelos"] == 36 and r["escala"] != "contenido":
            key = {
                "oficial": "ninguna",
                "sin_modestia": "modestia",
                "sin_dos": "modestia+sensibilidad",
            }[r["escala"]]
            assert np.isclose(r["g4a"], float(refs[key]["g4a"].replace(",", ".")))
    for name, rows in [("paneles", comparacion), ("perfiles", profiles)]:
        rf.guardar(
            prefijo + name + ".csv",
            [
                {
                    k: round(float(z), 8) if isinstance(z, (float, np.floating)) else z
                    for k, z in row.items()
                }
                for row in rows
            ],
            args.check,
        )


if __name__ == "__main__":
    main()
