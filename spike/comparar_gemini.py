"""Contraste de Amabilidad al añadir las tres mediciones directas de Gemini."""
import argparse
import json

import revision_fiabilidad as rf
from comparar_fable import comparar

ALTAS = {"google_" + m + "@direct#low" for m in
         ("gemini-4-hydrogen", "gemini-helium", "gemini-4-neon")}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    cuadro = json.loads((rf.BASE.parent / rf.CUADRO).read_text())
    comparar(cuadro, "3d02fdd", ALTAS, "gemini", args.check)
