"""Arma `publicacion/`, que es EXACTAMENTE lo que se sirve en la web pública.

La regla es una lista blanca, no una exclusión: aquí solo entra lo que se
nombra abajo. El repositorio tiene crudos, informes, el preprint y las claves
de ejecución; nada de eso puede acabar publicado por descuido, así que no se
despliega la raíz del repo con exclusiones — se copia lo permitido y punto.

  python3 web/publicar.py            # escribe publicacion/
  python3 web/publicar.py --check    # falla si está desfasada (para CI)
  python3 web/servir.py              # sirve publicacion/ en local, con rutas limpias

Lo que sale (01-11-2026: cada benchmark con su resumen y su detalle):
  /                     web/explorar.html           la portada
  /guia                 web/home.html               los dos benchmarks
  /datos                web/datos.html              consulta y método
  /modelos              web/modelos.html            fichas unificadas
  /social               web/psicobench.html         SocialBench (antes /psicobench)
  /completo             web/index.html              SocialBench en detalle: el estudio largo
  /personalidad         web/personalidad.html       el test de personalidad
  /personalidad/datos   web/personalidad-datos.html Personalidad en detalle: los datos
  /benchmark            benchmark/index.html   el panel del instrumento
  /visor                viewer/index.html      el visor de replays
  … y los estáticos que esas páginas necesitan (el registro «Verloop» de
  `verloop/` y sus fuentes autoalojadas de `fonts/`), incluidos los episodios
  que el visor reproduce.
"""

from __future__ import annotations

import argparse
import filecmp
import pathlib
import re
import shutil
import subprocess
import sys

RAIZ = pathlib.Path(__file__).resolve().parent.parent
SALIDA = RAIZ / "publicacion"

# (origen, destino). Directorios enteros con `/` al final.
PIEZAS: list[tuple[str, str]] = [
    ("web/vercel.json", "vercel.json"),
    ("web/robots.txt", "robots.txt"),
    ("web/sitemap.xml", "sitemap.xml"),
    ("web/og.png", "og.png"),
    ("web/og-social.png", "og-social.png"),
    ("web/og-personalidad.png", "og-personalidad.png"),
    ("web/favicon.svg", "favicon.svg"),
    ("web/favicon.ico", "favicon.ico"),
    ("web/explorar.html", "index.html"),
    ("web/home.html", "guia.html"),
    ("web/datos.html", "datos.html"),
    ("web/modelos.html", "modelos.html"),
    ("web/index.html", "completo.html"),
    ("web/psicobench.html", "social.html"),
    # el resumen y su detalle en la misma carpeta: `personalidad.html` junto a
    # una carpeta `personalidad/` dejaba `/personalidad` a merced de quién
    # resuelve antes, el fichero o la carpeta
    ("web/personalidad.html", "personalidad/index.html"),
    ("web/personalidad-datos.html", "personalidad/datos.html"),
    ("web/visor-embebido.html", "visor-embebido.html"),
    ("web/visor-arranque.js", "visor-arranque.js"),
    ("web/datos.js", "datos.js"),
    ("web/datos-estudio.js", "datos-estudio.js"),
    ("web/datos-sesiones.js", "datos-sesiones.js"),
    ("web/datos-episodios.js", "datos-episodios.js"),
    ("web/css/", "css/"),
    ("web/js/", "js/"),
    ("web/verloop/", "verloop/"),
    ("web/fonts/", "fonts/"),
    ("benchmark/index.html", "benchmark/index.html"),
    ("benchmark/psicobench.json", "benchmark/psicobench.json"),
    ("viewer/index.html", "viewer/index.html"),
    ("viewer/app.js", "viewer/app.js"),
    # de los episodios solo sale el replay: el visor no lee nada más, y
    # las fichas y los generadores son material del repositorio
    ("episodios/*/replay.json", "episodios/"),
]

# Ni el linaje ni los manifiestos del benchmark salen: son de auditoría, se
# consultan en el repositorio.
FUERA = {".DS_Store", "linaje.json", ".vercel"}

def _copiar(destino: pathlib.Path) -> None:
    # El enlace con Vercel (`.vercel/project.json`) vive dentro del paquete y
    # se regenera CADA vez: si se borrase, el siguiente despliegue crearia un
    # proyecto nuevo en lugar de actualizar el que ya sirve el dominio.
    enlace = destino / ".vercel"
    guardado = None
    if enlace.exists():
        guardado = destino.parent / ".vercel_guardado"
        if guardado.exists():
            shutil.rmtree(guardado)
        shutil.copytree(enlace, guardado)
    if destino.exists():
        shutil.rmtree(destino)
    destino.mkdir(parents=True)
    if guardado is not None:
        shutil.copytree(guardado, destino / ".vercel")
        shutil.rmtree(guardado)
    for origen_rel, dest_rel in PIEZAS:
        origen = RAIZ / origen_rel.rstrip("/")
        dest = destino / dest_rel.rstrip("/")
        if "*" not in origen_rel and not origen.exists():
            raise SystemExit(f"[publicar] no encuentro {origen_rel}")
        dest.parent.mkdir(parents=True, exist_ok=True)
        if "*" in origen_rel:
            for f in sorted(RAIZ.glob(origen_rel)):
                sub = dest / f.parent.name / f.name
                sub.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(f, sub)
            continue
        if origen_rel.endswith("/"):
            shutil.copytree(origen, dest,
                            ignore=shutil.ignore_patterns(*FUERA))
        else:
            shutil.copy2(origen, dest)

    _reescribir_enlaces(destino)

    # Sello de despliegue: SHA corto + fecha del COMMIT (no reloj de pared,
    # para que dos generaciones del mismo árbol sean byte-idénticas).
    try:
        sha = subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=RAIZ,
                             capture_output=True, text=True, timeout=10).stdout.strip()
        fecha = subprocess.run(["git", "show", "-s", "--format=%cs", "HEAD"], cwd=RAIZ,
                               capture_output=True, text=True, timeout=10).stdout.strip()
        sello = f"{sha} · {fecha}" if sha else "desconocido"
    except OSError:
        sello = "desconocido"
    for f in sorted(destino.rglob("*.html")):
        tx = f.read_text(encoding="utf-8")
        if "data-despliegue" in tx:
            f.write_text(tx.replace(">copia local<", ">" + sello + "<"),
                         encoding="utf-8")

    _rutas_limpias(destino)


# Las páginas se enlazan entre sí por su fichero (así funcionan también
# abiertas a mano); publicadas, cada una pasa a su ruta limpia. El nombre
# más largo primero (`personalidad-datos.html` antes que `personalidad.html`).
# `../benchmark/index.html` ya es `/benchmark` aquí (_reescribir_enlaces), así
# que `href="index.html` solo puede ser el sitio largo.
RUTAS = [
    ("personalidad-datos.html", "/personalidad/datos"),
    ("personalidad.html", "/personalidad"),
    ("psicobench.html", "/social"),
    ("explorar.html", "/"),
    ("home.html", "/guia"),
    ("datos.html", "/datos"),
    ("modelos.html", "/modelos"),
    ("index.html", "/completo"),
]
# y sus estáticos, por ruta absoluta: /personalidad/datos vive un nivel más
# abajo y el relativo `css/…` resolvería a /personalidad/css/…
ESTATICOS = [('href="css/', 'href="/css/'), ('href="verloop/', 'href="/verloop/'), ('href="fonts/', 'href="/fonts/'),
             ('src="js/', 'src="/js/'), ('src="verloop/', 'src="/verloop/'), ('src="datos', 'src="/datos'),
             ('src="visor-embebido.html', 'src="/visor-embebido.html'),
             ('href="visor-embebido.html', 'href="/visor-embebido.html')]
PAGINAS = ("index.html", "guia.html", "datos.html", "modelos.html", "completo.html", "social.html", "personalidad/index.html", "personalidad/datos.html")


def _rutas_limpias(destino: pathlib.Path) -> None:
    for rel in PAGINAS:
        f = destino / rel
        t = f.read_text(encoding="utf-8")
        for fichero, ruta in RUTAS:
            t = t.replace(f'href="{fichero}#', f'href="{ruta}#').replace(f'href="{fichero}"', f'href="{ruta}"')
        for a, b in ESTATICOS:
            t = t.replace(a, b)
        sueltos = [h for h in re.findall(r'href="([^"#]+\.html)', t)
                   if not h.startswith(("http", "/viewer/", "/visor-embebido"))]
        if sueltos:
            raise SystemExit(f"[publicar] {rel} enlaza a {sueltos[0]}, que no tiene ruta limpia")
        f.write_text(t, encoding="utf-8")


FAVICON_RAMPA = (
    "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' "
    "viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='7' "
    "fill='%23222623'/%3E%3Crect x='5' y='21' width='4.2' height='6' "
    "rx='1' fill='%238E9A70'/%3E%3Crect x='11' y='16' width='4.2' "
    "height='11' rx='1' fill='%23DDA950'/%3E%3Crect x='17' y='11' "
    "width='4.2' height='16' rx='1' fill='%23EE7633'/%3E%3Crect "
    "x='23' y='5' width='4.2' height='22' rx='1' "
    "fill='%23D42F2A'/%3E%3C/svg%3E")

REPO_WEB = "https://github.com/PhotoGarrido/BenchAI/blob/main/"


def _reescribir_enlaces(destino: pathlib.Path) -> None:
    """Los `../algo` del sitio apuntan al REPOSITORIO, no a la web.

    Las páginas viven en `web/` y enlazan a los ficheros del repo con rutas
    relativas: `../BENCHMARK.md`, `../preprint/preprint.md`. Servidas desde la
    raíz del dominio eso resuelve a `/BENCHMARK.md` — un 404 en cada «Fuente ·»
    del sitio largo. Aquí se reescriben una vez, al publicar:

      · lo que SÍ está en el paquete (benchmark, visor) → su ruta absoluta;
      · lo demás → su URL en GitHub, que es donde vive de verdad.

    Mientras el repositorio sea privado esos enlaces piden login: es la
    respuesta honesta —el documento existe y no es público todavía— y quedan
    correctos el día que se abra, sin tocar nada.
    """
    for f in sorted(destino.rglob("*.html")):
        t = f.read_text(encoding="utf-8")
        antes = t
        t = t.replace('href="../benchmark/index.html"', 'href="/benchmark"')
        t = t.replace('href="../benchmark/', 'href="/benchmark/')
        t = t.replace('href="../web/psicobench.html"', 'href="/social"')
        t = t.replace('href="../viewer/index.html"', 'href="/viewer/index.html"')
        t = t.replace('href="../', f'href="{REPO_WEB}')
        if t != antes:
            f.write_text(t, encoding="utf-8")

    # B1 (auditoría W1): el visor del repo usa `src="app.js"` relativo para
    # seguir funcionando con file:// (doble clic). Servido en /viewer SIN
    # barra final (cleanUrls), ese relativo resuelve a /app.js → 404 y el
    # visor queda vacío. La copia publicada usa la ruta absoluta.
    visor = destino / "viewer" / "index.html"
    tv = visor.read_text(encoding="utf-8")
    if 'src="app.js"' not in tv:
        raise SystemExit("[publicar] viewer/index.html ya no carga app.js "
                         "relativo: revisa la reescritura B1")
    tv = tv.replace('src="app.js"', 'src="/viewer/app.js"')
    if 'rel="icon"' not in tv:
        tv = tv.replace(
            "<title>", '<link rel="icon" href="' + FAVICON_RAMPA + '">\n<title>', 1)
    if 'rel="canonical"' not in tv:
        tv = tv.replace("<title>",
            '<link rel="canonical" href="https://benchai.tech/viewer">\n'
            '<meta name="description" content="Visor de replays de BenchAI: '
            'reproduce los episodios del simulador narrativo con su canal de '
            'pensamiento privado conmutable.">\n<title>', 1)
        visor.write_text(tv, encoding="utf-8")

    # Y los que construye el guion: `REPO()` de pagina.js arma cada «Fuente ·»
    # en caliente, así que la reescritura del HTML no los alcanzaba.
    for js in ("js/pagina.js", "verloop/psicobench.js"):
        _reescribir_repo_js(destino / js)


def _reescribir_repo_js(js: pathlib.Path) -> None:
    """`REPO()` enlaza a `../<ruta>` del repositorio: en la web, a GitHub."""
    viejo = 'const REPO = (r) => mk`<a href="../${r}">${r}</a>`;'
    nuevo = ('const REPO = (r) => mk`<a href="' + REPO_WEB
             + '${r}" target="_blank" rel="noopener">${r}</a>`;')
    texto = js.read_text(encoding="utf-8")
    if viejo not in texto:
        raise SystemExit(f"[publicar] REPO() ha cambiado de forma en {js.name}: revisa la reescritura")
    js.write_text(texto.replace(viejo, nuevo), encoding="utf-8")


def _iguales(a: pathlib.Path, b: pathlib.Path) -> bool:
    cmp = filecmp.dircmp(a, b, ignore=[".vercel", ".DS_Store"])
    if cmp.left_only or cmp.right_only or cmp.diff_files:
        return False
    return all(_iguales(a / d, b / d) for d in cmp.common_dirs)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--check", action="store_true",
                    help="falla si publicacion/ no coincide con las fuentes")
    args = ap.parse_args()

    if args.check:
        if not SALIDA.exists():
            print("[publicar] publicacion/ no existe")
            return 1
        tmp = RAIZ / ".publicacion_check"
        _copiar(tmp)
        ok = _iguales(tmp, SALIDA)
        shutil.rmtree(tmp)
        print("[publicar] publicacion/ al día." if ok
              else "[publicar] DESFASADA: corre `python3 web/publicar.py`")
        return 0 if ok else 1

    _copiar(SALIDA)
    n = sum(1 for _ in SALIDA.rglob("*") if _.is_file())
    print(f"[publicar] {SALIDA.relative_to(RAIZ)}/ con {n} ficheros")
    return 0


if __name__ == "__main__":
    sys.exit(main())
