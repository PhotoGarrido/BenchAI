"""Pruebas offline de Messages y del presupuesto compartido."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import tempfile
from unittest.mock import patch
import sqlite3

import httpx
import anthropic_directo as ad
import coste_run


def probar():
    with tempfile.TemporaryDirectory() as d:
        db = Path(d) / "limite.sqlite"
        def intentar(_):
            return ad.reservar(ad.TOPE // 4, db)
        with ThreadPoolExecutor(12) as pool:
            reservas = [i for i in pool.map(intentar, range(16)) if i is not None]
        assert len(reservas) == 4
        for i in reservas:
            ad.cerrar(i, "incierta", ruta=db)
        try:
            ad.reservar(1, db)
        except SystemExit:
            pass
        else:
            raise AssertionError("El gasto incierto sigue reservado")
        assert coste_run.precio(ad.ID) == ad.TARIFA
        for name, rates in ad.TARIFAS.items():
            assert coste_run.precio("anthropic/" + name + "@direct#low") == rates
            prueba = Path(d) / (name + ".sqlite")
            ad.cerrar(ad.reservar(5000, prueba), "ok", 100, 10, prueba, rates)
            with sqlite3.connect(prueba) as con:
                assert con.execute("SELECT coste FROM uso").fetchone()[0] == 100*rates[0]+10*rates[1]
        ruta = Path(d) / "falso.sqlite"
        reservar, cerrar = ad.reservar, ad.cerrar
        with patch.object(ad, "turno"), patch.object(ad, "reservar", lambda n: reservar(n, ruta)), \
                patch.object(ad, "cerrar", lambda *a, **kw: cerrar(*a, ruta=ruta, **kw)), \
                patch.object(ad.manifiesto, "registrar") as registrar, \
                patch.object(ad.time, "sleep"), patch.dict(ad.os.environ, {"ANTHROPIC_API_KEY": "prueba", "PSICOBENCH_ENV": ""}):
            modelo = ad.Anthropic()
            peticion = dict(prompt="prueba", max_tokens=1024, temperature=.7, top_p=.9, seed=13, timeout=90)
            with patch.object(modelo._client, "post", side_effect=[
                httpx.Response(429), httpx.Response(200, json=dict(model=ad.MODELO, id="falso",
                    content=[dict(type="thinking"), dict(type="text", text="B")], stop_reason="end_turn",
                    usage=dict(input_tokens=10, output_tokens=20))), httpx.ReadTimeout("sin respuesta")
            ]) as post:
                assert modelo._chat(**peticion) == "B"
                enviado = post.call_args.kwargs["json"]
                assert enviado["output_config"] == {"effort": "low"}
                assert not {"seed", "temperature", "top_p"} & enviado.keys()
                assert registrar.call_args.args[0]["tokens"]["total"] == 30
                try:
                    modelo._chat(**peticion)
                except httpx.ReadTimeout:
                    pass
                else:
                    raise AssertionError()
            with sqlite3.connect(ruta) as con:
                costes = dict(con.execute("select estado,coste from uso"))
                assert costes["429"] == 0 and costes["ok"] == 880 and costes["incierta"] >= 40960
            modelo._client.close()
    print("Anthropic directo, lectura, reintentos y reserva concurrente OK")


if __name__ == "__main__":
    probar()
