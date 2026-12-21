"""Contratos sin proveedor para identidad, cobertura y referencia congelada."""
import contextlib
import hashlib
import io
import json
import math
from pathlib import Path
import tempfile
from unittest.mock import patch

import numpy as np
import revision_fiabilidad as rf
import alta_personalidad
import catalogo_nan as nan
import coste_run
import cuadro_publico_v3 as cp
import generar_benchmark as social
from analizar_discriminacion import vinculos
from analizar_robustez_v3 import laboratorio
from estabilidad_panel import REFERENCIA


def equivalente(a, b):
    # Las distintas implementaciones de BLAS pueden variar en los últimos decimales.
    if isinstance(a, dict) and isinstance(b, dict):
        return a.keys() == b.keys() and all(equivalente(a[k], b[k]) for k in a)
    if isinstance(a, list) and isinstance(b, list):
        return len(a) == len(b) and all(equivalente(x, y) for x, y in zip(a, b))
    if isinstance(a, float) and isinstance(b, float):
        return math.isclose(a, b, rel_tol=1e-12, abs_tol=1e-12)
    return a == b


def verificar():
    raiz = REFERENCIA.parent.parent
    nombres = json.loads((raiz / "web/modelos.json").read_text())
    for m, org in (("gpt-6-astra", "openai"), ("gpt-6.1-terra", "openai"),
                   ("claude-sonnet-5-5", "anthropic"), ("minimax-h3", "minimax"),
                   ("glm5.4", "z-ai"), ("qwen4-35b-a3b", "qwen"), (nan.FLASH, "deepseek")):
        assert org == laboratorio(m) and social._lab(m) == social.LABS[org]
        assert m in nombres["modelos"] or m in nombres["ids"]
        assert coste_run.precio(m) == alta_personalidad.tarifa(m) == (None, None)
    assert social.ALIAS[nan.FLASH] == "deepseek-v4-flash-1214"
    assert nan.FLASH not in cp.REPLICAS_PROVEEDOR
    assert nan.VERSIONES["deepseek-v4-pro"]["desde"] is None
    assert coste_run.identidad({"modelo": "deepseek-v4-flash", "etiqueta_medicion": "2026-12-14"}) == nan.FLASH
    assert coste_run.precio(nan.FLASH, historico=True) == (None, None)
    assert coste_run.precio("deepseek-v4-flash@2026-10-17", historico=True) == (0, 0)
    assert not vinculos([{"modelo": "x", "iss": 3}, {"modelo": "x", "iss": 2}])
    with tempfile.TemporaryDirectory() as carpeta:
        ruta = Path(carpeta)
        anterior = "deepseek-v4-flash@2026-10-17"
        (ruta / "manifest.json").write_text(json.dumps({"modelos": [anterior]}))
        for m in ("deepseek-v4-flash", anterior, nan.FLASH):
            try:
                nan.validar_lote([m], ruta)
            except SystemExit:
                pass
            else:
                raise AssertionError("Reanudación incompatible")
        nan.validar_lote([nan.FLASH])
        assert alta_personalidad.ficheros(anterior, ruta) != alta_personalidad.ficheros(nan.FLASH, ruta)
        salida = cp.SALIDA
        with patch.object(cp, "SALIDA", ruta), contextlib.redirect_stdout(io.StringIO()):
            with patch.object(cp, "escribir", wraps=cp.escribir) as escritura:
                cp.main([])
        r = escritura.call_args.args[0]
        v = r["v"]
        archivo_fijo = (rf.SALIDA / "mitades.json").read_bytes()
        assert hashlib.sha256(archivo_fijo).hexdigest() == "512544728203c592795ce6cac4415980b06bb06af90596457d6cc11403df025f"
        fijas = json.loads(archivo_fijo)
        for t, ficha in rf.inventario(v["por_rasgo"], v["faceta_de"]).items():
            fija = fijas[t + str(len(ficha["faceta"]))]
            assert ficha == fija
            medias = [np.array([np.mean([r["a_d"][m][i] for i in fija[lado]]) for m in r["ms"]])
                      for lado in ("primera", "segunda")]
            assert math.isclose(rf.sb(*medias), r["revalidacion"][t]["G4a"], abs_tol=1e-9)
        ejemplo = np.array([[0, 0, 0, 0, 1], [1, 1, 1, 1, 0]], dtype=float)
        grande, pequena = rf.facetas(ejemplo, ["a"] * 4 + ["b"])
        assert grande["divisiones"] == 3 and grande["mediana"] == 1
        assert pequena["divisiones"] == 0 and pequena["mediana"] is None
        assert rf.resumen(np.array([.70, np.nan]))["proporcion"] == .5
        for archivo in ("cuadro_publico.json", "estabilidad.json"):
            a, b = [json.loads((d / archivo).read_text()) for d in (ruta, salida)]
            if archivo == "estabilidad.json":
                for obj, origen in ((a, ruta), (b, salida)):
                    huella = obj["fuentes"].pop("cuadro_publico.json")
                    assert huella == hashlib.sha256((origen / "cuadro_publico.json").read_bytes()).hexdigest()
            assert equivalente(a, b), archivo
    assert hashlib.sha256(REFERENCIA.read_bytes()).hexdigest() == "b4c57181c66c3d8bd15876ad551fe93834199965380697b1a5a02d071ef2cbba"
    ref = json.loads(REFERENCIA.read_text())
    assert len(ref["modelos"]) == 26 and sum(map(len, ref["items"].values())) == 349
    assert sum(bool(v[1]) for m in ref["modelos"].values() for v in m.values()) == 31
    print("Identidad, referencia fija y regeneración del panel OK")


if __name__ == "__main__":
    verificar()
