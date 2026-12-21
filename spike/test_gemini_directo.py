"""Verificación local sin usar credenciales ni red."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import tempfile
import sqlite3
from unittest.mock import patch

import httpx

import gemini_directo as g
import coste_run
from alta_personalidad import Vigilante


def probar():
    with tempfile.TemporaryDirectory() as td:
        db = Path(td)/"test.sqlite"
        def intentar(j):
            try:
                return g.reservar(list(g.TARIFAS)[j % 3], g.TOPE//4, db)
            except SystemExit:
                return None
        with ThreadPoolExecutor(12) as pool:
            reservas = [i for i in pool.map(intentar, range(16)) if i]
        assert len(reservas) == 4 and intentar(0) is None
        with sqlite3.connect(db) as con:
            modelo = con.execute("SELECT modelo FROM uso WHERE rowid=?", (reservas[0],)).fetchone()[0]
        u = dict(promptTokenCount=100, candidatesTokenCount=4, thoughtsTokenCount=16, totalTokenCount=120)
        assert g.liquidar(reservas[0], u, db)["completion"] == 20
        a,b = g.TARIFAS[modelo]
        g.reservar(modelo, g.TOPE//4 - 100*a - 20*b, db)
        assert g.saldo(db) == 0
        try:
            g.reservar(modelo, 1, db)
        except SystemExit:
            pass
        else:
            raise AssertionError("El límite debe persistir hasta el último nanodólar")
        for m,(a,b) in g.TARIFAS.items():
            assert coste_run.precio("google/"+m+"@direct#low") == (a/1000,b/1000)
            vig = Vigilante(10, 1, None)
            vig.sumar({"modelo": "google/"+m, "etiqueta_medicion": "direct",
                       "tokens": {"prompt": 100, "completion": 20}})
            assert abs(vig.gasto - (100*a + 20*b)/1e9) < 1e-12
        # Cada error de transporte preserva el máximo, incluso sin respuesta.
        with patch.dict(g.os.environ, {"GEMINI_API_KEY": "prueba", "PSICOBENCH_ENV": ""}):
            llm = g.Gemini("gemini-helium")
            fallo = Path(td)/"fallo.sqlite"
            reservar = g.reservar
            with patch.object(g, "reservar", lambda m, n: reservar(m, n, fallo)), \
                    patch.object(llm._client, "post", side_effect=httpx.ReadTimeout("sin respuesta")):
                try:
                    llm._chat("prueba", max_tokens=1024, temperature=.7, top_p=.95, seed=7, timeout=30)
                except httpx.ReadTimeout:
                    pass
                else:
                    raise AssertionError()
            assert g.saldo(fallo) < g.TOPE - 1024*7500
            llm._client.close()
    print("Gemini · tope, concurrencia, persistencia, precios y razonamiento OK")


if __name__ == "__main__":
    probar()
