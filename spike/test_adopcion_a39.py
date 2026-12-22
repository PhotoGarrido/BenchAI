"""Regresión de la transición A57 → A39 en el panel de 38 modelos (§54)."""
import csv
import json
from pathlib import Path

BASE = Path(__file__).resolve().parent
DOCS = BASE.parent / "docs" / "fiabilidad"
ACTUAL = BASE / "resultados" / "personalidad_fc"


def test_adopcion():
    c = json.loads((ACTUAL / "cuadro_publico.json").read_text())
    h = json.loads((DOCS / "historico/A57-38/cuadro_publico.json").read_text())
    e = json.loads((ACTUAL / "estabilidad.json").read_text())
    with (DOCS / "a39_modelos.csv").open(encoding="utf-8-sig") as f:
        ensayo = {r["modelo"]: r for r in csv.DictReader(f, delimiter=";")}
    antes = {m["id"]: m for m in h["modelos"]}
    assert len(antes) == len(c["modelos"]) == 38 and antes.keys() == ensayo.keys()
    assert h["n_situaciones"]["A"] == 57 and h["rasgos"]["A"]["en_revision"]
    assert c["n_situaciones"] == dict(h["n_situaciones"], A=39)
    assert c["n_pruebas_bh"] == 228 and c["recuento"]["robusta"] == 55
    assert not any(t["en_revision"] for t in c["rasgos"].values())
    assert sum(bool(m["rasgos"]["A"]["marca"]) for m in c["modelos"]) == 8
    fijas = json.loads((DOCS / "mitades.json").read_text())["A57"]
    for lado in ("primera", "segunda"):
        assert c["escala_A"][lado] == [i for i in fijas[lado]
                                       if fijas["faceta"][i] not in ("modestia", "sensibilidad")]
    for m in c["modelos"]:
        mid = m["id"]
        assert m["iss"] == antes[mid]["iss"]
        for t in "OCENH":
            for k in ("puntuacion", "ic", "comparacion", "marca"):
                assert m["rasgos"][t][k] == antes[mid]["rasgos"][t][k], (mid, t, k)
        a, r = m["rasgos"]["A"], ensayo[mid]
        assert a["marca"] == r["marca"] and a["candidata"] == r["candidata"]
        assert (a["nivel"] or "sin candidata") == r["nivel"]
        valores = [antes[mid]["rasgos"]["A"]["puntuacion"], a["puntuacion"], *a["ic"],
                   a["comparacion"]["dif"], *a["comparacion"]["ic"]]
        campos = ["oficial57", "puntuacion", "ic95_inf", "ic95_sup", "diferencia", "dif_ic95_inf", "dif_ic95_sup"]
        if a["candidata"]:
            campos.append("q")
            valores.append(a["q"])
        for k, valor in zip(campos, valores):
            assert abs(float(r[k].replace(",", ".")) - valor) < 1e-8, (mid, k)
        assert e["conducta"]["A"]["perfiles"][mid]["n"] == 39
    for tipo, cantidad in (("modelo", 38), ("laboratorio", 11)):
        assert len(e["sin"][tipo]) == cantidad
        assert all(min(x["A"]) >= c["validez_s28"]["umbral_G4"] for x in e["sin"][tipo].values())


if __name__ == "__main__":
    test_adopcion()
    print("A39 verificada · 38 perfiles, 190 comparaciones de control y 49 exclusiones")
