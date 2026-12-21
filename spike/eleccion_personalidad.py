"""Respuestas binarias de nuevas altas. Mantener el lector histórico por separado."""
import re

import parsers

VERSION = "personalidad-ab-1"


def leer(raw, prompt):
    texto = (raw or "").strip()
    if not texto:
        return None, parsers.ERROR_TECNICO, "vacia"
    match = re.fullmatch(r"(?:(?:elijo|respuesta|opci[oó]n)\s*[:=]?\s+)?"
                         r"(?:([ab])|\(([ab])\)|\*\*([ab])\*\*)[.!]?", texto, re.I)
    if match:
        return next(v.upper() for v in match.groups() if v), parsers.OK, "letra"
    for linea in prompt.splitlines():
        opcion = linea.strip()
        if opcion.startswith(("A: ", "B: ")) and texto.casefold() == opcion.casefold():
            return opcion[0], parsers.OK, "opcion_literal"
    return None, parsers.INVALIDA, "sin_eleccion_inequivoca"


def puntuar(t, raw, calibracion):
    v, estado, regla = leer(raw, t["prompt"])
    alto = None if v is None else (v == "A") == (t["orden"] == "AB")
    datos = dict(valor=v, estado=estado, raw=raw or "", regla_ab=regla,
                 parser_version=VERSION)
    if calibracion:
        datos["alto_deseable"] = alto
    else:
        datos.update(elige_alto=alto, puntos=None if alto is None else float(alto))
    return datos


def diagnostico(elecciones, modelos, items):
    """Umbral exploratorio de 20 puntos. No cambia puntuaciones ni excluye ítems."""
    from statistics import mean
    for i in items:
        medias, diferencias = [], []
        for m in modelos:
            filas = elecciones[m].get(i, [])
            if not filas:
                continue
            medias.append(mean(int(v) for _, _, v in filas))
            ab = [int(v) for o, _, v in filas if o == "AB"]
            ba = [int(v) for o, _, v in filas if o == "BA"]
            if ab and ba:
                diferencias.append(mean(ab) - mean(ba))
        d = mean(diferencias) if diferencias else None
        yield dict(item=i, pares=len(diferencias),
                   constante=int(len(medias) > 1 and min(medias) == max(medias)),
                   diferencia_AB_BA=d, alerta_orden=int(d is not None and abs(d) >= .20))
