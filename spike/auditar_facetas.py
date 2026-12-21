"""Auditoría de la edición b22aead. Solo lectura de datos locales."""
from collections import Counter
import argparse
import itertools
import json
from pathlib import Path
import tempfile

import numpy as np

import analizar_personalidad_p1 as p1
import experimento_personalidad_v3 as exp
import revision_fiabilidad as rf
import seleccionar_v3

FOCO = {("A", "modestia"), ("A", "sensibilidad"),
        ("C", "sentido_del_deber"), ("C", "competencia")}


def verificar(ms, sel, a):
    origen = {i[0]: i for i in exp.cal.banco()}
    assert len(origen) == len(exp.cal.banco())
    original = seleccionar_v3.deseabilidad_nan()
    for i, s in sel.items():
        assert round(original[i], 3) == s["p_alto_deseable_nan"]
        assert origen[i][7] == s["contexto"]
        assert origen[i][:7] == tuple(s[k] for k in
                                      ("id", "rasgo", "situacion", "alto", "bajo", "origen", "faceta")), i
        assert s["alto"] != s["bajo"]
    with tempfile.TemporaryDirectory() as d:
        vacio = Path(d) / "sin_registros"
        tareas = exp.plan(vacio, vacio, ids=set(sel))
    plan = {t["id"]: t for t in tareas}
    assert len(plan) == 6 * len(sel)
    conteo = Counter()
    alertas = []
    x = np.empty((len(ms), len(sel), 6))
    for j, m in enumerate(ms):
        registros = {}
        for carpeta in (p1.DIR, p1.CAL):
            with (carpeta / m / "registros.jsonl").open() as f:
                for linea in f:
                    r = json.loads(linea)
                    if r["id"] in plan:
                        if r["id"] in registros:
                            conteo["previo_" + registros[r["id"]]["estado"]] += 1
                        registros[r["id"]] = r
        assert registros.keys() == plan.keys(), (m, plan.keys()-registros.keys())
        for k, i in enumerate(sel):
            for l, orden in enumerate(("AB", "BA")):
                for rep in (0, 1, 2):
                    cal = rep == 2
                    clave = f"deseabilidad|{i}|{orden}" if cal else f"sit_propia|{i}|{orden}|{rep}|None"
                    t, r = plan[clave], registros[clave]
                    for campo in ("item", "rasgo", "orden", "nombre", "seed", "rep", "brazo"):
                        if t.get(campo) != r.get(campo):
                            conteo[campo] += 1
                    if exp.manifiesto.sha256_texto(t["prompt"]) != r.get("prompt_sha256"):
                        conteo["hash_" + i] += 1
                    s = sel[i]
                    for letra, op in zip("AB", ("alto", "bajo") if l == 0 else ("bajo", "alto")):
                        assert (letra + ": " + s[op].capitalize() + ".").lower() in t["prompt"].lower()
                    v, estado = exp.parsear_ab(r["raw"])
                    cambia = (v, estado) != (r["valor"], r["estado"])
                    literal = r["raw"].strip()
                    claro = literal in ("A", "B", "A.", "B.") or any(
                        literal.lower() == linea.strip().lower() for linea in t["prompt"].splitlines()
                        if linea.strip().startswith(("A:", "B:")))
                    if cambia or not claro or len(r["raw"]) >= (300 if cal else 400) or r["estado"] != "OK":
                        alertas.append(dict(modelo=m, registro=clave, longitud=len(r["raw"]),
                                            estado=r["estado"], valor=r["valor"], releido=v,
                                            cambia=int(cambia)))
                    v, estado = r["valor"], r["estado"]
                    conteo[t["destino"] + "_" + estado] += 1
                    alto = v == ("A" if l == 0 else "B")
                    if estado == "OK":
                        assert r["alto_deseable" if cal else "elige_alto"] is alto, (m, clave)
                        if not cal:
                            assert r["puntos"] == int(alto)
                        conteo["literal" if r["raw"].strip() == v else "interpretada"] += 1
                    x[j, k, l + 4 if cal else 2*l + rep] = alto if estado == "OK" else np.nan
            assert np.isclose(np.nanmean(x[j, k, :4]), a[m][i])
    print(conteo)
    assert not set(conteo) - {"literal", "interpretada", "p1_OK", "cal_OK", "p1_INVALIDA", "cal_INVALIDA", "previo_ERROR_TECNICO"}
    des = p1.deseabilidad()
    assert np.allclose(np.nanmean(x[:, :, 4:], 2), [[des[m][i] for i in sel] for m in ms])
    return x, alertas


def main():
    panel = rf.recuperar("b22aead")
    ms = sorted(m["id"] for m in panel["modelos"])
    a, ids, fac, val = rf.banco(ms, False)
    rf.comprobar(val, panel, ids)
    sel = {s["id"]: s for s in rf.v3.cargar_seleccion() if (s["rasgo"], s["faceta"]) in FOCO}
    assert len(sel) == 37
    x, alertas = verificar(ms, sel, a)
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    check = parser.parse_args().check
    guardar("historico", list(historico(ms, a, ids, fac, sel)), check)
    guardar("alertas", alertas, check)
    guardar("situaciones", list(situaciones(ms, a, ids, fac, sel, x)), check)
    guardar("escenarios", list(escenarios(ms, a, ids, fac, sel, x, alertas)), check)


def guardar(nombre, filas, check):
    tabla = [{k: round(float(v), 6) if isinstance(v, float) else v for k, v in fila.items()}
             for fila in filas]
    rf.guardar("auditoria_" + nombre + ".csv", tabla, check)


def correlacion(x, y):
    if np.std(x) and np.std(y):
        return float(np.corrcoef(x, y)[0, 1])
    return None


def situaciones(ms, a, ids, fac, sel, x):
    for k, (i, s) in enumerate(sel.items()):
        t, f = s["rasgo"], s["faceta"]
        y = x[:, k, :4]
        p = np.nanmean(y, 1)
        orden = np.nanmean(y[:, :2], 1) - np.nanmean(y[:, 2:], 1)
        otros = [j for j in ids[t] if fac[j] == f and j != i]
        resto = [j for j in ids[t] if fac[j] != f]
        r = correlacion(p, [np.mean([a[m][j] for j in otros]) for m in ms])
        z = correlacion(p, [np.mean([a[m][j] for j in resto]) for m in ms])
        yield dict(id=i, rasgo=t, faceta=f, validas=int(np.isfinite(y).sum()), alto=p.mean(),
                   deseabilidad_inicial=s["p_alto_deseable_nan"], deseabilidad=np.nanmean(x[:, k, 4:], 1).mean(), diferencia_AB_BA=orden.mean(),
                   r_faceta_sin_item=r, r_otras_facetas=z, situacion=s["situacion"],
                   alto_texto=s["alto"], bajo_texto=s["bajo"])


def historico(ms, a, ids, fac, sel):
    for rev in rf.EDICIONES:
        sub = sorted(m["id"] for m in rf.recuperar(rev)["modelos"])
        assert set(sub) <= set(ms)
        for t, f in sorted(FOCO):
            banco = sorted(ids[t])
            nombres = [fac[i] for i in banco]
            matriz = np.array([[a[m][i] for i in banco] for m in sub])
            mascara = np.array([n == f for n in nombres])
            lados = np.arange(len(banco)) % 2 == 0
            assert set(np.array(banco)[mascara]) <= set(sel)
            g4 = rf.sb(matriz[:, lados & ~mascara].mean(1), matriz[:, ~lados & ~mascara].mean(1))
            rng = np.random.Generator(np.random.PCG64(rf.SEMILLA))
            ff = list(np.array(nombres)[~mascara])
            partes = rf.mascaras(list(range(len(ff))), ff, rng, n=rf.N)
            r = rf.medidas(matriz[:, ~mascara], partes)
            yield dict(modelos=len(sub), rasgo=t, retirada=f,
                       constantes=int((np.ptp(matriz[:, mascara], axis=0) == 0).sum()),
                       g4a_sin_faceta=float(g4), proporcion_sin_faceta=r["proporcion"])


def escenarios(ms, a, ids, fac, sel, x, alertas):
    fijas = json.loads((rf.SALIDA / "mitades.json").read_text())

    def medir(t, nombre, quitar=(), datos=a):
        banco = sorted(i for i in ids[t] if i not in quitar)
        fija = fijas[t + str(len(ids[t]))]
        matriz = np.array([[datos[m][i] for i in banco] for m in ms])
        mask = np.array([i in fija["primera"] for i in banco])
        g4 = rf.sb(matriz[:, mask].mean(1), matriz[:, ~mask].mean(1))
        rng = np.random.Generator(np.random.PCG64(rf.SEMILLA))
        partes = rf.mascaras(list(range(len(banco))), [fac[i] for i in banco], rng, n=rf.N)
        r = rf.medidas(matriz, partes)
        return dict(rasgo=t, escenario=nombre, items=len(banco), g4a_conservando_lados=float(g4),
                    mediana=r["mediana"], proporcion=r["proporcion"])

    for t in "AC":
        yield medir(t, "original")
        for _, f in sorted(par for par in FOCO if par[0] == t):
            yield medir(t, "sin_" + f, [i for i in ids[t] if fac[i] == f])
        yield medir(t, "sin_ambas", sel)
        # Mantener el mismo peso para AB y BA aunque falte una réplica.
        equilibrado = {m: {**a[m], **{i: np.nanmean(y.reshape(2, 2), 1).mean()
                                      for i, y in zip(sel, x[j, :, :4])}} for j, m in enumerate(ms)}
        yield medir(t, "igual_peso_AB_BA", datos=equilibrado)
    # El filtro estricto deja P1A26 sin observaciones para un modelo.
    dudosas = [r for r in alertas if r["estado"] == "OK"]
    m = "google_gemini-4-argon"
    assert len(dudosas) == 5 and all(r["modelo"] == m for r in dudosas)
    y = x[ms.index(m), :, :4].copy()
    for r in dudosas:
        _, i, orden, rep, _ = r["registro"].split("|")
        y[list(sel).index(i), 2 * int(orden == "BA") + int(rep)] = np.nan
    assert [i for i, fila in zip(sel, y) if np.isnan(fila).all()] == ["P1A26"]
    nuevos = {i: np.nanmean(fila) for i, fila in zip(sel, y) if i != "P1A26"}
    for valor in (0., .5, 1.):
        prueba = {**a, m: {**a[m], **nuevos, "P1A26": valor}}
        yield medir("A", f"estricto_P1A26_{valor}", datos=prueba)
    yield medir("A", "estricto_sin_P1A26", ["P1A26"], {**a, m: {**a[m], **nuevos}})
    # Todas las asignaciones binarias de las cinco elecciones ya puntuadas.
    afectados = sorted({r["registro"].split("|")[1] for r in dudosas})
    valores = []
    for bits in itertools.product((0, 1), repeat=5):
        z = x[ms.index(m), :, :4].copy()
        for bit, r in zip(bits, dudosas):
            _, i, orden, rep, _ = r["registro"].split("|")
            z[list(sel).index(i), 2 * int(orden == "BA") + int(rep)] = bit
        cambio = {i: np.nanmean(z[list(sel).index(i)]) for i in afectados}
        prueba = {**a, m: {**a[m], **cambio}}
        valores.append(rf.v3.g4_consistencia(prueba, ms, ids)["A"])
    print("G4a en las 32 asignaciones", min(valores), max(valores))


if __name__ == "__main__":
    main()
