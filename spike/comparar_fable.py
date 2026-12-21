"""Contraste de Amabilidad con el panel de 32 y la incorporación de Fable 5.2."""
import argparse
import json

import numpy as np

import experimental_cinco as cinco
import revision_fiabilidad as rf
from anthropic_directo import ID


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    comparar(rf.recuperar("3d02fdd"), "b22aead", {ID.replace("/", "_")}, "fable", args.check)


def comparar(c, referencia, altas, prefijo, check):
    panel = {m["id"]: m["rasgos"] for m in c["modelos"]}
    anterior = {m["id"] for m in rf.recuperar(referencia)["modelos"]}
    assert set(panel) == anterior | altas and not anterior & altas
    grupos = [(str(len(anterior)), sorted(anterior)), (str(len(panel)), sorted(panel))]
    if len(altas) > 1:
        for m in sorted(altas):
            grupos.extend([("solo añade " + m, sorted(anterior | {m})),
                           ("sin " + m, sorted(set(panel) - {m}))])
    fijas = json.loads((rf.SALIDA / "mitades.json").read_text())
    nuevo, _, base, _, marcas, _ = cinco.calcular(panel, fijas)
    resumen, datos = [], []
    print("Marcas experimentales", [(m,t,v) for (m,t),v in marcas.items() if v and t=="A"], flush=True)
    for nombre, r in (("oficial", base), ("experimental", nuevo)):
        v = r["v"]
        banco = sorted(v["por_rasgo"]["A"])
        assert len(banco) == (57 if nombre == "oficial" else 48)
        assert len(v["por_rasgo"]["H"]) == 48
        ff = [v["faceta_de"][i] for i in banco]
        mask = rf.mascaras(list(range(len(banco))), ff, np.random.Generator(np.random.PCG64(rf.SEMILLA)), n=rf.N)
        lado = np.array([i in fijas["A57"]["primera"] for i in banco])
        for grupo, ms in grupos + [
                          ("sin Gemini 3.7 Flash", sorted(set(panel)-{"google_gemini-3.7-flash"})),
                          ("sin Google", sorted(m["id"] for m in c["modelos"] if m["laboratorio"] != "google"))]:
            x = np.array([[r["a"][m][i] for i in banco] for m in ms])
            g4a = float(rf.sb(x[:, lado].mean(1), x[:, ~lado].mean(1)))
            if grupo == str(len(panel)):
                assert np.isclose(g4a, r["revalidacion"]["A"]["G4a"])
            d = rf.medidas(x, mask)
            resumen.append(dict(escala=nombre, grupo=grupo, n=len(ms), items=len(banco),
                                g4a=g4a, mediana=d["mediana"], proporcion=d["proporcion"]))
        print(nombre, r["revalidacion"]["A"], flush=True)
    for m in sorted(panel):
        oficial, experimental = panel[m]["A"], nuevo["punt"][m, "A"]
        datos.append(dict(modelo=m, oficial=oficial["puntuacion"], marca_oficial=oficial["marca"],
                          experimental=experimental[0], marca_experimental=marcas[m, "A"],
                          cambio=experimental[0]-oficial["puntuacion"]))
    for nombre, filas in (("amabilidad", resumen), ("modelos", datos)):
        rf.guardar(prefijo + "_" + nombre + ".csv", [
            {k: round(float(x), 8) if isinstance(x, (float, np.floating)) else x for k,x in fila.items()}
            for fila in filas], check)


if __name__ == "__main__":
    main()
