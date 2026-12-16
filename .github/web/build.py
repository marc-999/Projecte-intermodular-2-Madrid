"""Genera la web del proyecto a partir de lo que haya en el repositorio.

Uso:  python .github/web/build.py _site

No hay que tocar nada al añadir contenido. El script recorre el repositorio y:
  - convierte cada archivo .md en una página
  - crea una sección por cada carpeta FASE_N
  - saca las prácticas del README y de los documentos de cada fase
  - saca las semanas y las personas de la carpeta Bitacora
  - ofrece para descargar los PDF y demás archivos
"""

import json
import os
import re
import shutil
import subprocess
import sys
import unicodedata
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass, field
from datetime import date
from html import escape
from pathlib import Path
from urllib.parse import quote, unquote, urlsplit

from bs4 import BeautifulSoup, NavigableString, Tag
from markdown_it import MarkdownIt
from mdit_py_plugins.footnote import footnote_plugin
from mdit_py_plugins.tasklists import tasklists_plugin
from PIL import Image, ImageOps

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent.parent
SALIDA = Path(sys.argv[1] if len(sys.argv) > 1 else "_site").resolve()

REPO = os.environ.get("GITHUB_REPOSITORY", "marc-999/Projecte-intermodular-2-Madrid")
GITHUB = f"https://github.com/{REPO}"
RAMA = "main"

FOTOS = {".png", ".jpg", ".jpeg", ".bmp", ".tif", ".tiff", ".webp"}
GRAFICOS = {".svg", ".gif", ".ico"}
DESCARGAS = {
    ".pdf", ".doc", ".docx", ".odt", ".xls", ".xlsx", ".ods", ".ppt", ".pptx", ".odp",
    ".zip", ".7z", ".rar", ".gz", ".pkt", ".drawio", ".mp4", ".webm", ".mp3",
}
IGNORADOS = {"desktop.ini", "thumbs.db", "license", "license.md"}
MESES = ("enero febrero marzo abril mayo junio julio agosto septiembre "
         "octubre noviembre diciembre").split()

# Estrellas de la bandera de Madrid, con las mismas posiciones que assets/banner.svg
ESTRELLAS = [(810, 126), (873, 98), (936, 115), (995, 140), (1017, 222), (1150, 226), (1180, 151)]


# ---------------------------------------------------------------- utilidades

def aviso(texto):
    """Aparece como aviso en la pestaña Actions, sin parar la publicación."""
    print(f"::warning::{texto}" if os.environ.get("GITHUB_ACTIONS") else f"AVISO: {texto}")


def git(*args):
    r = subprocess.run(["git", "-c", "core.quotepath=off", *args], cwd=RAIZ,
                       capture_output=True, text=True)
    return r.stdout.strip() if r.returncode == 0 else ""


def fecha_larga(iso, con_anyo=True):
    try:
        f = date.fromisoformat(iso[:10])
    except ValueError:
        return iso
    return f"{f.day} de {MESES[f.month - 1]}" + (f" de {f.year}" if con_anyo else "")


def slug(texto):
    """Mismo formato de anclas que usa GitHub, para que sigan valiendo los enlaces."""
    return re.sub(r"[^\w\- ]", "", texto.strip().lower()).replace(" ", "-")


def normal(texto):
    """Sin acentos ni mayúsculas, para comparar nombres."""
    sin = unicodedata.normalize("NFD", texto)
    return "".join(c for c in sin if not unicodedata.combining(c)).lower()


def legible(nombre):
    return re.sub(r"[_\-]+", " ", nombre).strip()


def tamano(ruta):
    b = ruta.stat().st_size
    return f"{b / 1048576:.1f} MB".replace(".", ",") if b >= 1048576 else f"{max(1, b // 1024)} KB"


def url(ruta):
    return quote(str(ruta).replace(os.sep, "/"), safe="/")


# ---------------------------------------------------------------- inventario

def inventario():
    rutas = git("ls-files", "-z").split("\0")
    if rutas == [""]:
        rutas = [str(p.relative_to(RAIZ)) for p in RAIZ.rglob("*") if p.is_file()]
    buenas = []
    for r in sorted(rutas):
        p = Path(r)
        completa = RAIZ / p
        if any(x.startswith((".", "_site")) for x in p.parts) or p.name.lower() in IGNORADOS:
            continue
        if not completa.is_file() or completa.is_symlink():
            continue
        # Los archivos vacíos solo sirven para crear carpetas en GitHub
        if completa.stat().st_size < 64 and not completa.read_bytes().strip():
            continue
        buenas.append(p)
    return buenas


ARCHIVOS = inventario()
POR_NOMBRE = {normal(str(p)): p for p in ARCHIVOS}
CARPETAS = {p for a in git("ls-files", "-z").split("\0") if a for p in Path(a).parents}
README = next((p for p in ARCHIVOS if str(p).lower() == "readme.md"), None)


def buscar(ruta):
    """Encuentra un archivo aunque el enlace falle en mayúsculas o acentos."""
    return POR_NOMBRE.get(normal(os.path.normpath(str(ruta))))


# ---------------------------------------------------------------- imágenes

IMAGENES = {}


def preparar_imagen(p):
    """Pasa las capturas a WebP: pesan mucho menos y se siguen leyendo bien."""
    origen, destino = RAIZ / p, SALIDA / p
    destino.parent.mkdir(parents=True, exist_ok=True)
    if p.suffix.lower() in FOTOS:
        try:
            with Image.open(origen) as im:
                im = ImageOps.exif_transpose(im)
                im = im.convert("RGBA" if "A" in im.getbands() or "transparency" in im.info else "RGB")
                im.thumbnail((2000, 2000))
                grande = Path(f"{p}.webp")
                im.save(SALIDA / grande, quality=84, method=4)
                ancho, alto = im.size
                chica = grande
                if ancho > 1000:
                    chica = Path(f"{p}.s.webp")
                    im.thumbnail((1000, 2000))
                    im.save(SALIDA / chica, quality=80, method=4)
            return p, (grande, chica, ancho, alto)
        except Exception as e:  # una imagen rota no debe parar la web
            aviso(f"No se ha podido convertir {p}: {e}")
    shutil.copyfile(origen, destino)
    return p, (p, p, None, None)


# ---------------------------------------------------------------- Markdown

MD = (MarkdownIt("commonmark", {"html": True, "linkify": True})
      .enable(["table", "strikethrough", "linkify"])
      .use(footnote_plugin).use(tasklists_plugin))

ALERTAS = {"NOTE": "Nota", "TIP": "Consejo", "IMPORTANT": "Importante",
           "WARNING": "Aviso", "CAUTION": "Cuidado"}


@dataclass
class Pagina:
    origen: Path
    titulo: str = ""
    subtitulo: str = ""
    cuerpo: BeautifulSoup = None
    indice: list = field(default_factory=list)   # (nivel, ancla, texto)
    fecha: str = ""
    extra: str = ""
    activo: str = ""
    mermaid: bool = False

    @property
    def destino(self):
        if self.origen.name.lower() == "readme.md":
            return self.origen.with_name("leeme.html")
        return self.origen.with_suffix(".html")


def leer(p):
    return (RAIZ / p).read_text(encoding="utf-8", errors="replace").lstrip("﻿")


def a_html(texto):
    texto = re.sub(r"\A---\n.*?\n---\n", "", texto, flags=re.S)
    return BeautifulSoup(MD.render(texto), "html.parser")


def relativa(destino, desde):
    return url(os.path.relpath(destino, Path(desde).parent))


def resolver(href, pagina, descargas):
    """Traduce un enlace del repositorio a su sitio en la web."""
    partes = urlsplit(href)
    if partes.scheme or partes.netloc or not partes.path:
        propio = re.match(re.escape(GITHUB) + r"/(?:blob|raw|tree)/[^/]+/(.+)", href, re.I)
        if not propio:
            return href
        partes = urlsplit("/" + propio.group(1))
    ruta = unquote(partes.path)
    base = Path(ruta.lstrip("/")) if ruta.startswith("/") else pagina.origen.parent / ruta
    ancla = f"#{partes.fragment}" if partes.fragment else ""
    p = buscar(base)
    if p is None:
        carpeta = Path(os.path.normpath(base))
        if carpeta in CARPETAS:
            return f"{GITHUB}/tree/{RAMA}/{url(carpeta)}"
        aviso(f"{pagina.origen}: el enlace a «{ruta}» no lleva a ningún archivo")
        return f"{GITHUB}/blob/{RAMA}/{url(base)}"
    if p == README:
        return relativa("index.html", pagina.destino) + ancla
    if p.suffix.lower() == ".md":
        return relativa(Pagina(p).destino, pagina.destino) + ancla
    if p in IMAGENES:
        return relativa(IMAGENES[p][0], pagina.destino)
    if p.suffix.lower() in DESCARGAS:
        descargas.add(p)
        return relativa(p, pagina.destino)
    return f"{GITHUB}/blob/{RAMA}/{url(p)}"


DESCARGADOS = set()


def arreglar_imagen(img, pagina, sopa):
    src = img.get("src", "")
    if "img.shields.io" in src:                       # insignias: se dejan como texto
        chapa = sopa.new_tag("span", attrs={"class": "chapa"})
        chapa.string = img.get("alt") or "insignia"
        img.replace_with(chapa)
        return
    partes = urlsplit(src)
    if partes.scheme or partes.netloc:
        img["loading"] = "lazy"
        return
    ruta = unquote(partes.path)
    p = buscar(Path(ruta.lstrip("/")) if ruta.startswith("/") else pagina.origen.parent / ruta)
    if p is None or p not in IMAGENES:
        aviso(f"{pagina.origen}: falta la imagen «{ruta}»")
        img.decompose()
        return
    if p.parts[0] == "assets" and re.match(r"(banner|divider|footer)", p.name):
        img.decompose()                               # la web ya tiene su cabecera
        return
    grande, chica, ancho, alto = IMAGENES[p]
    pedido = re.match(r"\d+", str(img.get("width", "")))
    en_porcentaje = str(img.get("width", "")).endswith("%")
    img["src"] = relativa(chica, pagina.destino)
    if ancho:
        img["width"], img["height"] = ancho, alto
        img["loading"], img["decoding"] = "lazy", "async"
        if img.find_parent("a") is None:
            boton = sopa.new_tag("a", href=relativa(grande, pagina.destino), attrs={"class": "ampliar"})
            img.wrap(boton)
    if pedido and not en_porcentaje:
        img["style"] = f"width:{pedido.group()}px"


def a_figuras(sopa):
    """<p align=center><img><br><sub>Figura N…</sub></p>  ->  <figure>"""
    for p in sopa.select("p[align=center]"):
        fotos, pie = p.find_all("img"), p.find("sub")
        if not fotos or not pie:
            continue
        for br in p.find_all("br"):
            br.decompose()
        texto = sopa.new_tag("figcaption")
        texto.extend(list((pie.find("em") or pie).contents))
        pie.decompose()
        p.name = "figure"
        del p["align"]
        p.append(texto)


def alertas(sopa):
    for cita in sopa.find_all("blockquote"):
        p = cita.find("p")
        primero = p and next(iter(p.contents), None)
        m = isinstance(primero, NavigableString) and re.match(r"\s*\[!(\w+)\]\s*", primero)
        if not m or m.group(1).upper() not in ALERTAS:
            continue
        tipo = m.group(1).upper()
        primero.replace_with(primero[m.end():])
        cita.name = "div"
        cita["class"] = f"nota nota-{tipo.lower()}"
        # Si el texto ya empieza por «Nota:», no se repite la etiqueta
        fuerte = p.find("strong")
        if not (fuerte and fuerte.get_text().strip().endswith(":") and p.get_text().strip().startswith(fuerte.get_text())):
            etiqueta = sopa.new_tag("strong")
            etiqueta.string = ALERTAS[tipo] + ": "
            p.insert(0, etiqueta)


def quitar_indice(sopa):
    """El índice escrito a mano sobra: la web lo genera y lo deja siempre a la vista."""
    for h in sopa.find_all(re.compile(r"^h[1-6]$")):
        if normal(h.get_text()).strip() in ("indice", "index", "tabla de contenidos", "contenido"):
            lista = h.find_next_sibling()
            if lista and lista.name in ("ul", "ol") and lista.select_one('a[href^="#"]'):
                lista.decompose()
                h.decompose()
    for a in sopa.select('a[href^="#"]'):
        if "volver al" in normal(a.get_text()):
            fila = a.find_parent("p") or a
            if fila.get_text(strip=True) == a.get_text(strip=True):
                fila.decompose()


def hacer_pagina(p, titulo="", subtitulo=""):
    pag = Pagina(p, titulo, subtitulo, fecha=git("log", "-1", "--format=%cI", "--", str(p)))
    sopa = a_html(leer(p))

    # Anclas primero, sobre el documento original, para que coincidan con las de GitHub
    vistas = {}
    for h in sopa.find_all(re.compile(r"^h[1-6]$")):
        base = slug(h.get_text())
        n = vistas.get(base, -1) + 1
        vistas[base] = n
        h["id"] = f"{base}-{n}" if n else base

    # Portada centrada del documento: la sustituye la cabecera de la página
    primero = next((x for x in sopa.contents if isinstance(x, Tag)), None)
    if primero is not None and primero.name == "div" and primero.get("align") == "center" and primero.find("h1"):
        pag.titulo = pag.titulo or primero.h1.get_text(strip=True)
        primero.decompose()
    quitar_indice(sopa)

    primero = next((x for x in sopa.contents if isinstance(x, Tag)), None)
    if primero is not None and primero.name == "h1" and len(sopa.find_all("h1")) == 1:
        pag.titulo = pag.titulo or primero.get_text(strip=True)
        primero.decompose()
    pag.titulo = pag.titulo or legible(p.stem)

    for code in sopa.select("pre > code.language-mermaid"):
        dibujo = sopa.new_tag("pre", attrs={"class": "mermaid"})
        dibujo.string = code.get_text()
        code.parent.replace_with(dibujo)
        pag.mermaid = True
    a_figuras(sopa)
    alertas(sopa)
    for img in sopa.find_all("img"):
        arreglar_imagen(img, pag, sopa)
    for a in sopa.find_all("a", href=True):
        if "ampliar" not in a.get("class", []):
            a["href"] = resolver(a["href"], pag, DESCARGADOS)
    for t in sopa.find_all("table"):
        t.wrap(sopa.new_tag("div", attrs={"class": "tabla", "tabindex": "0"}))
    for x in sopa.find_all(["p", "div"]):
        if not x.get_text(strip=True) and not x.find(["img", "svg", "video", "iframe", "input", "hr"]):
            x.decompose()

    # El título de la página es el único h1
    if sopa.find("h1"):
        for h in sopa.find_all("h1"):
            h.name = "h2"
            h["class"] = "parte"
    pag.cuerpo = sopa
    return pag


def indexar(pag):
    niveles = sorted({int(h.name[1]) for h in pag.cuerpo.find_all(re.compile(r"^h[2-4]$"))})[:2]
    for h in pag.cuerpo.find_all([f"h{n}" for n in niveles]):
        if h.get("id"):
            pag.indice.append((niveles.index(int(h.name[1])), h["id"], h.get_text(" ", strip=True)))


# ---------------------------------------------------------------- fases y prácticas

@dataclass
class Practica:
    numero: int
    titulo: str
    hecha: bool = False
    url: str = ""


@dataclass
class Fase:
    numero: int
    carpeta: Path
    titulo: str = ""
    paginas: list = field(default_factory=list)
    archivos: list = field(default_factory=list)
    practicas: dict = field(default_factory=dict)

    @property
    def nombre(self):
        return f"Fase {self.numero}"

    @property
    def portada(self):
        return self.carpeta / "index.html"

    @property
    def url(self):
        return self.paginas[0].destino if len(self.paginas) == 1 else self.portada


PRACTICA = re.compile(r"pr[àáa]ctica\s+(\d+)\s*[.:·)\-–]*\s*(.*)", re.I | re.S)


def leer_fases():
    fases = {}
    for c in sorted(CARPETAS):
        m = re.fullmatch(r"fase[ _-]*(\d+)", normal(c.name))
        if m:
            fases.setdefault(int(m.group(1)), Fase(int(m.group(1)), c))
    for f in fases.values():
        for p in ARCHIVOS:
            if f.carpeta not in p.parents:
                continue
            if p.suffix.lower() == ".md":
                for linea in re.findall(r"^#+\s+(.+)$", leer(p), re.M):
                    m = re.match(rf"fase\s*{f.numero}\s*[·:.\-–—]\s*(.+)", linea.strip(), re.I)
                    if m and not f.titulo:
                        f.titulo = m.group(1).strip()
                f.paginas.append(p)
            elif p not in IMAGENES:
                f.archivos.append(p)
    return dict(sorted(fases.items()))


def leer_estado(readme, fases):
    """Prácticas marcadas en el README:  - [x] **Práctica 2.** Proxmox VE…"""
    actual = None
    for el in readme.find_all(["img", "li", "h2", "h3", "h4", "strong", "p"]):
        if el.name == "li":
            m = PRACTICA.match(el.get_text(" ", strip=True))
            casilla = el.find("input")
            if m and casilla and actual in fases:
                n = int(m.group(1))
                fases[actual].practicas[n] = Practica(n, m.group(2).strip(), casilla.has_attr("checked"))
            continue
        pista = el.get("src", "") if el.name == "img" else el.get_text()
        m = re.search(r"fase[ _-]*(\d+)", pista, re.I)
        if m:
            actual = int(m.group(1))


def enlazar_practicas(fase):
    """Une cada práctica con su apartado dentro de los documentos de la fase."""
    for pag in fase.paginas:
        candidatos = [(h.get_text(" ", strip=True), h["id"]) for h in pag.cuerpo.find_all(["h2", "h3"]) if h.get("id")]
        for texto, ancla in [(pag.titulo, ""), *candidatos]:
            m = PRACTICA.match(texto)
            if not m:
                continue
            n = int(m.group(1))
            pr = fase.practicas.setdefault(n, Practica(n, m.group(2).strip(), True))
            pr.url = pr.url or url(pag.destino) + (f"#{ancla}" if ancla else "")
    fase.practicas = dict(sorted(fase.practicas.items()))


# ---------------------------------------------------------------- bitácoras

@dataclass
class Persona:
    nombre: str
    rol: str
    avatar: str
    pagina: Pagina
    semanas: dict = field(default_factory=dict)   # número -> (ancla, fecha)


def leer_personas(readme, paginas):
    personas = []
    pendientes = {p: pag for p, pag in paginas.items() if "personal" in normal(str(p.parent))}
    for td in readme.find_all("td"):
        enlace = next((a for a in td.find_all("a", href=True) if a["href"].lower().endswith(".md")), None)
        p = enlace and buscar(unquote(enlace["href"]))
        if p in pendientes:
            img, nombre, rol = td.find("img"), td.find(["b", "strong"]), td.find("sub")
            avatar = buscar(img["src"]) if img else None
            personas.append(Persona(nombre.get_text(strip=True) if nombre else legible(p.stem),
                                    rol.get_text(strip=True) if rol else "",
                                    url(avatar) if avatar else "", pendientes.pop(p)))
    for p, pag in pendientes.items():
        personas.append(Persona(legible(p.stem), "", "", pag))
    return personas


def ordenar_bitacora(persona):
    """«Bitácora Personal: Nombre (Semana 3)» pasa a «Semana 3» con su fecha debajo."""
    sopa = persona.pagina.cuerpo
    for h in sopa.find_all(["h2", "h3"]):
        m = re.search(r"semana\s+(\d+)", h.get_text(), re.I)
        if not m:
            continue
        h.string = f"Semana {m.group(1)}"
        fecha = ""
        p = h.find_next_sibling()
        f = p is not None and p.name == "p" and re.search(r"Fecha:?\s*\[?(\d{4}-\d{2}-\d{2})\]?\s*$", p.get_text())
        if f:
            fecha = f.group(1)
            p.string = fecha_larga(fecha)
            p["class"] = "fecha"
        persona.semanas[int(m.group(1))] = (h["id"], fecha)


def completar_semanal(pag, personas):
    """Añade a cada semana su fecha y enlaces a lo que escribió cada uno."""
    for h in pag.cuerpo.find_all("h2"):
        m = re.match(r"semana\s+(\d+)", h.get_text().strip(), re.I)
        if not m:
            continue
        n = int(m.group(1))
        quien = [(x, x.semanas[n]) for x in personas if n in x.semanas]
        if not quien:
            continue
        fecha = next((f for _, (_, f) in quien if f), "")
        enlaces = ", ".join(
            f'<a href="{relativa(x.pagina.destino, pag.destino)}#{escape(a)}">{escape(x.nombre.split()[0])}</a>'
            for x, (a, _) in quien)
        trozo = f'<p class="fecha">{fecha_larga(fecha)}. ' if fecha else '<p class="fecha">'
        h.insert_after(BeautifulSoup(trozo + f"Bitácoras de esa semana: {enlaces}</p>", "html.parser"))


def ultima_semana(pag, personas):
    """Última semana con contenido, con lo conseguido o, si aún no está escrito, el objetivo."""
    if not pag:
        return None
    semanas = [h for h in pag.cuerpo.find_all("h2") if re.match(r"semana\s+\d+", h.get_text().strip(), re.I)]
    for h in reversed(semanas):
        lista = h.find_next_sibling("ul")
        if lista is None:
            continue
        apartados = []
        for li in lista.find_all("li", recursive=False):
            nombre = li.find("strong")
            puntos = [x for x in li.select("ul > li") if x.get_text(strip=True)]
            if nombre and puntos and "pendiente de completar" not in normal(li.get_text()):
                apartados.append((normal(nombre.get_text()), puntos))
        conseguido = next((x for t, x in apartados if "podido conseguir" in t and " no " not in t), None)
        objetivo = next((x for t, x in apartados if "objetivo" in t), None)
        puntos = conseguido or objetivo
        if puntos:
            n = int(re.search(r"\d+", h.get_text()).group())
            fecha = next((x.semanas[n][1] for x in personas if n in x.semanas and x.semanas[n][1]), "")
            return dict(titulo=h.get_text(strip=True), fecha=fecha, hecho=bool(conseguido), total=len(puntos),
                        puntos=[x.decode_contents() for x in puntos[:4]], url=f"{url(pag.destino)}#{h['id']}")
    return None


# ---------------------------------------------------------------- plantillas

def estrella(x, y, r):
    import math
    pts = []
    for i in range(10):
        radio = r if i % 2 == 0 else r * .42
        a = math.radians(-90 + i * 36)
        pts.append(f"{x + radio * math.cos(a):.1f},{y + radio * math.sin(a):.1f}")
    return " ".join(pts)


def constelacion(practicas):
    """Una estrella por práctica. Si hay más de siete, se enseñan las siete últimas."""
    # Se separan un poco de las del banner para que quepan los nombres
    puntos = [((x - 795) * 1.62 + 40, (y - 80) * 1.9 + 50) for x, y in ESTRELLAS]
    visibles = practicas[-7:]
    n = len(visibles)
    out = ['<svg class="constelacion" viewBox="0 0 720 400" role="group" aria-label="Prácticas del proyecto">']
    tramos = [(i, i + 1) for i in range(6)] + [(6, 3)]
    for a, b in tramos:
        viva = max(a, b) < n
        (x1, y1), (x2, y2) = puntos[a], puntos[b]
        clase = "cable vivo" if viva else "cable"
        out.append(f'<line class="{clase}" x1="{x1:.0f}" y1="{y1:.0f}" x2="{x2:.0f}" y2="{y2:.0f}"/>')
    for i, (x, y) in enumerate(puntos):
        if i >= n:
            out.append(f'<polygon class="estrella libre" points="{estrella(x, y, 13)}"/>')
            continue
        fase, pr = visibles[i]
        clase = "estrella" if pr.hecha else "estrella libre"
        arriba = i in (1, 3, 6)                       # alternadas, para no pisar los cables
        tx, ty = x + (30 if i == 3 else 0), y + (-52 if arriba else 46)
        destino = pr.url or url(fase.url)
        out.append(
            f'<a href="{destino}" style="--i:{i}"><title>{escape(f"{fase.nombre}. Práctica {pr.numero}: {pr.titulo}")}</title>'
            f'<circle class="halo" cx="{x:.0f}" cy="{y:.0f}" r="32"/>'
            f'<polygon class="{clase}" points="{estrella(x, y, 19)}"/>'
            f'<text x="{tx:.0f}" y="{ty:.0f}">Práctica {pr.numero}<tspan x="{tx:.0f}" dy="1.2em">{fase.nombre}</tspan></text></a>')
    out.append("</svg>")
    return "".join(out)


LOGO = ('<svg class="logo" viewBox="0 0 40 28" aria-hidden="true"><path d="M3 9 11 4l8 3 8 4 2 11h-9M29 22h0M27 11l10 2-3 9-5 0"/>'
        '<g><circle cx="3" cy="9" r="2.4"/><circle cx="11" cy="4" r="2.4"/><circle cx="19" cy="7" r="2.4"/><circle cx="27" cy="11" r="2.4"/>'
        '<circle cx="29" cy="22" r="2.4"/><circle cx="37" cy="13" r="2.4"/></g></svg>')


class Web:
    def __init__(self):
        self.menu = []      # (texto, destino, clave)
        self.actualizada = git("log", "-1", "--format=%cI")
        self.buscador = []

    def plantilla(self, destino, titulo, cuerpo, activo="", mermaid=False, descripcion="", base=""):
        raiz = os.path.relpath(".", Path(destino).parent) + "/"
        raiz = "" if raiz == "./" else raiz
        menu = "".join(
            f'<a href="{relativa(d, destino)}"{" aria-current=page" if clave == activo else ""}>{escape(t)}</a>'
            for t, d, clave in self.menu)
        nombre = "Projecte Intermodular, grupo Madrid"
        pestana = nombre if titulo == "" else f"{titulo} | {nombre}"
        diagramas = f'<script type="module" src="{raiz}web/diagramas.js"></script>' if mermaid else ""
        return f"""<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">{base}
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(pestana)}</title>
<meta name="description" content="{escape(descripcion or pestana)}">
<meta name="color-scheme" content="light dark">
<link rel="icon" href="{raiz}web/icono.svg" type="image/svg+xml">
<link rel="preload" href="{raiz}web/archivo.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{raiz}web/estilos.css">
</head>
<body data-raiz="{raiz}">
<a class="saltar" href="#contenido">Ir al contenido</a>
<header class="barra">
<a class="marca" href="{raiz}index.html">{LOGO}<span>Grupo Madrid</span></a>
<nav aria-label="Secciones">{menu}</nav>
<button class="buscar" type="button" aria-haspopup="dialog">Buscar</button>
</header>
<main id="contenido">
{cuerpo}
</main>
<footer class="pie">
<p>Projecte Intermodular, 2º ASIX, IES Enric Soler i Godes</p>
<p>Actualizada el {fecha_larga(self.actualizada)}. <a href="{GITHUB}">Ver el repositorio en GitHub</a></p>
</footer>
<dialog class="buscador" aria-label="Buscar en la web">
<form method="dialog"><input type="search" placeholder="Busca un comando, una IP, una práctica…" aria-label="Texto que buscas" autocomplete="off"><button>Cerrar</button></form>
<div class="resultados" aria-live="polite"></div>
</dialog>
<dialog class="visor" aria-label="Imagen ampliada"><form method="dialog"><button>Cerrar</button></form><img alt=""><p></p></dialog>
<script src="{raiz}web/web.js" defer></script>{diagramas}
</body>
</html>
"""

    def escribir(self, destino, html):
        f = SALIDA / destino
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(html, encoding="utf-8")

    def documento(self, pag):
        filas = "".join(f'<li class="n{n}"><a href="#{escape(a)}">{escape(t)}</a></li>' for n, a, t in pag.indice)
        indice = (f'<details class="indice" open><summary>Índice</summary><ol>{filas}</ol></details>'
                  if len(pag.indice) > 1 else "")
        sub = f'<p class="entrada">{escape(pag.subtitulo)}</p>' if pag.subtitulo else ""
        fecha = f"Última modificación: {fecha_larga(pag.fecha)}. " if pag.fecha else ""
        ver = f'{GITHUB}/blob/{RAMA}/{url(pag.origen)}'
        cuerpo = (f'<div class="doc{"" if indice else " sin-indice"}"><header class="titular"><h1>{escape(pag.titulo)}</h1>{sub}{pag.extra}</header>'
                  f'{indice}<article class="texto">{pag.cuerpo}'
                  f'<p class="origen">{fecha}<a href="{ver}">Ver este documento en GitHub</a></p></article></div>')
        self.escribir(pag.destino, self.plantilla(pag.destino, pag.titulo, cuerpo, pag.activo, pag.mermaid))
        self.indexar_texto(pag)

    def indexar_texto(self, pag):
        """Un registro por apartado para el buscador."""
        actual = dict(p=pag.titulo, t="", u=url(pag.destino), x=[])
        for el in pag.cuerpo.descendants:
            if isinstance(el, Tag) and re.fullmatch(r"h[1-6]", el.name or "") and el.get("id"):
                self.buscador.append(actual)
                actual = dict(p=pag.titulo, t=el.get_text(" ", strip=True), u=f"{url(pag.destino)}#{el['id']}", x=[])
            elif isinstance(el, NavigableString) and el.strip() and not el.find_parent(["h1", "h2", "h3", "h4", "h5", "h6"]) \
                    and not el.find_parent("pre", class_="mermaid"):
                actual["x"].append(el.strip())
        self.buscador.append(actual)

    def guardar_buscador(self):
        datos = [{**r, "x": re.sub(r"\s+", " ", " ".join(r["x"]))} for r in self.buscador if r["x"] or r["t"]]
        self.escribir("web/buscador.json", json.dumps(datos, ensure_ascii=False, separators=(",", ":")))


def lista_archivos(archivos, desde):
    filas = []
    for p in archivos:
        tipo = p.suffix.lstrip(".").upper() or "Archivo"
        if p.suffix.lower() in DESCARGAS:
            DESCARGADOS.add(p)
            destino = relativa(p, desde)
        else:
            destino = f"{GITHUB}/blob/{RAMA}/{url(p)}"
        filas.append(f'<li><a href="{destino}">{escape(legible(p.stem))}</a> <small>{tipo}, {tamano(RAIZ / p)}</small></li>')
    return f'<ul class="archivos">{"".join(filas)}</ul>' if filas else ""


def lista_practicas(fase, desde):
    filas = []
    for pr in fase.practicas.values():
        nombre = f"<b>Práctica {pr.numero}</b> <span>{escape(pr.titulo)}</span>"
        if pr.url:
            ruta, _, ancla = pr.url.partition("#")
            nombre = f'<a href="{relativa(unquote(ruta), desde)}{"#" + ancla if ancla else ""}">{nombre}</a>'
        estado = "hecha" if pr.hecha else "pendiente"
        nota = "" if pr.url else "<small>Documento todavía sin subir</small>"
        filas.append(f'<li class="{estado}"><svg viewBox="0 0 24 24" role="img" aria-label="{estado.capitalize()}">'
                     f'<polygon points="{estrella(12, 12.6, 11)}"/></svg><div>{nombre}{nota}</div></li>')
    return f'<ol class="practicas">{"".join(filas)}</ol>' if filas else ""


# ---------------------------------------------------------------- portada

def secciones_readme(readme):
    """Divide el README por sus títulos ##."""
    partes, nombre = {}, ""
    for el in list(readme.contents):
        if isinstance(el, Tag) and el.name == "h2":
            nombre = el.get_text(strip=True)
            partes[nombre] = []
        elif nombre:
            partes[nombre].append(el)
    return partes


def portada(web, pag, partes, fases, personas, semana, sueltos, sueltas):
    destino = "index.html"

    def seccion(nombre):
        html = next((x for t, x in partes.items() if normal(t) == normal(nombre)), [])
        return BeautifulSoup("".join(str(x) for x in html), "html.parser")

    sobre = seccion("Sobre el proyecto")
    parrafo = sobre.find("p")
    entrada = parrafo.decode_contents() if parrafo else ""
    practicas = [(f, pr) for f in fases.values() for pr in f.practicas.values()]
    hechas = sum(pr.hecha for _, pr in practicas)
    resumen = (f'<p class="cuenta">{hechas} de {len(practicas)} prácticas terminadas. Cada una enciende una estrella.</p>'
               if practicas else "")
    h = [f'<section class="heroe"><div class="dentro"><div><h1>Projecte Inter&shy;modular</h1><p>{entrada}</p>{resumen}</div>'
         f'{constelacion(practicas)}</div></section>']

    piezas = []
    for td in sobre.find_all("td"):
        fuerte = td.find(["b", "strong"])
        if fuerte:
            nombre = fuerte.get_text(strip=True).rstrip(":")
            fuerte.decompose()
            texto = td.get_text(" ", strip=True)
            piezas.append(f"<div><dt>{escape(nombre)}</dt><dd>{escape(texto[:1].upper() + texto[1:])}</dd></div>")
    if piezas:
        h.append(f'<section class="bloque"><h2>Qué hay montado</h2><dl class="piezas">{"".join(piezas)}</dl></section>')

    filas = []
    for f in fases.values():
        docs = "".join(f'<li><a href="{url(p.destino)}">{"Leer el documento" if len(f.paginas) == 1 else escape(p.titulo)}</a></li>' for p in f.paginas)
        docs = f'<ul class="docs">{docs}</ul>' if docs else ""
        titulo = f"<p>{escape(f.titulo)}</p>" if f.titulo else ""
        contenido = lista_practicas(f, destino) or "<p>Todavía no hay prácticas en esta fase.</p>"
        filas.append(f'<div class="fase"><div><h3><a href="{url(f.url)}">{f.nombre}</a></h3>{titulo}{docs}{lista_archivos(f.archivos, destino)}</div>{contenido}</div>')
    if filas:
        h.append(f'<section class="bloque" id="fases"><h2>Fases</h2>{"".join(filas)}</section>')

    if semana:
        que = "Lo que conseguimos" if semana["hecho"] else "Los objetivos"
        fecha = f", el {fecha_larga(semana['fecha'], False)}" if semana["fecha"] else ""
        mas = semana["total"] - len(semana["puntos"])
        enlace = f"Leer la semana completa, con {mas} puntos más" if mas > 1 else "Leer la semana completa"
        h.append(f'<section class="bloque semana"><div><h2>{escape(semana["titulo"])}</h2><p>{que} en la última sesión apuntada en la bitácora{fecha}.</p>'
                 f'<p><a href="{semana["url"]}">{enlace}</a></p></div>'
                 f'<ul>{"".join(f"<li>{x}</li>" for x in semana["puntos"])}</ul></section>')

    if personas:
        gente = "".join(
            f'<li>{f"""<img src="{x.avatar}" alt="" width="56" height="56">""" if x.avatar else ""}'
            f'<div><a href="{url(x.pagina.destino)}">{escape(x.nombre)}</a><span>{escape(x.rol)}</span></div></li>' for x in personas)
        h.append(f'<section class="bloque" id="equipo"><h2>Equipo</h2><p>Cada nombre lleva a su bitácora personal.</p><ul class="equipo">{gente}</ul></section>')

    # Documentos y archivos que no son de ninguna fase ni de la bitácora
    otros = "".join(f'<li><a href="{url(p.destino)}">{escape(p.titulo)}</a> <small>{escape(" / ".join(p.origen.parent.parts))}</small></li>' for p in sueltas)
    externos = "".join(f'<li>{a} <small>{escape(urlsplit(a["href"]).netloc)}</small></li>'
                       for nombre in ("Documentación", "Enlaces") for a in seccion(nombre).find_all("a", href=re.compile("^https?://"))
                       if not a["href"].lower().startswith(GITHUB.lower()))
    resto = lista_archivos(sueltos, destino)
    if otros or externos or resto:
        h.append('<section class="bloque"><h2>Más documentos</h2>'
                 + (f'<ul class="archivos">{otros}{externos}</ul>' if otros or externos else "") + resto + "</section>")

    # Cualquier otro apartado que se añada al README aparece tal cual
    usados = {normal(x) for x in ("Sobre el proyecto", "Documento general", "Documentación", "Enlaces", "Equipo", "Estado")}
    for nombre, contenido in partes.items():
        html = "".join(str(x) for x in contenido).strip()
        if normal(nombre) not in usados and html:
            h.append(f'<section class="bloque"><h2>{escape(nombre)}</h2><div class="texto">{html}</div></section>')
    web.escribir(destino, web.plantilla(destino, "", "\n".join(h), "inicio", pag.mermaid if pag else False,
                                        parrafo.get_text() if parrafo else ""))


# ---------------------------------------------------------------- programa

def main():
    if SALIDA.exists():
        shutil.rmtree(SALIDA)
    SALIDA.mkdir(parents=True)

    imagenes = [p for p in ARCHIVOS if p.suffix.lower() in FOTOS | GRAFICOS]
    with ThreadPoolExecutor() as hilos:
        IMAGENES.update(hilos.map(preparar_imagen, imagenes))

    web = Web()
    fases = leer_fases()
    de_fase = {p: f for f in fases.values() for p in f.paginas}
    paginas = {}
    for p in ARCHIVOS:
        if p.suffix.lower() != ".md" or p == README:
            continue
        f = de_fase.get(p)
        unico = f and len(f.paginas) == 1
        pag = hacer_pagina(p, f.nombre if unico else "", f.titulo if unico else "")
        pag.activo = f.nombre if f else ""
        paginas[p] = pag

    crudo = a_html(leer(README)) if README else BeautifulSoup("", "html.parser")
    leer_estado(crudo, fases)
    for f in fases.values():
        f.paginas = [paginas[p] for p in f.paginas]
        enlazar_practicas(f)

    personas = leer_personas(crudo, paginas)
    for x in personas:
        ordenar_bitacora(x)
        x.pagina.titulo, x.pagina.subtitulo, x.pagina.activo = x.nombre, x.rol, "equipo"
    for x in personas:
        x.pagina.extra = '<nav class="companeros" aria-label="Bitácoras personales">' + "".join(
            f'<a href="{relativa(y.pagina.destino, x.pagina.destino)}"{" aria-current=page" if y is x else ""}>{escape(y.nombre.split()[0])}</a>'
            for y in personas) + "</nav>"
    semanal = next((pag for p, pag in paginas.items() if "semanal" in normal(str(p))), None)
    semana = ultima_semana(semanal, personas)
    if semanal:
        semanal.activo = "semanal"
        completar_semanal(semanal, personas)

    web.menu = [(f.nombre, f.url, f.nombre) for f in fases.values()]
    if semanal:
        web.menu.append(("Bitácora semanal", semanal.destino, "semanal"))
    if personas:
        web.menu.append(("Bitácoras personales", personas[0].pagina.destino, "equipo"))

    for f in fases.values():
        if len(f.paginas) == 1:
            f.paginas[0].extra = lista_archivos(f.archivos, f.paginas[0].destino)
            continue
        docs = "".join(f'<li><a href="{relativa(p.destino, f.portada)}">{escape(p.titulo)}</a></li>' for p in f.paginas)
        cuerpo = (lista_practicas(f, f.portada) + (f'<h2>Documentos</h2><ul class="archivos">{docs}</ul>' if docs else "")
                  + lista_archivos(f.archivos, f.portada))
        if not docs and not f.archivos:
            cuerpo += "<p>El documento de esta fase aparecerá aquí en cuanto se suba a su carpeta del repositorio.</p>"
        web.escribir(f.portada, web.plantilla(
            f.portada, f.nombre, f'<div class="doc sin-indice"><header class="titular"><h1>{f.nombre}</h1>'
            f'<p class="entrada">{escape(f.titulo)}</p></header><article class="texto">{cuerpo}</article></div>', f.nombre))

    for pag in paginas.values():
        indexar(pag)
        web.documento(pag)

    usadas = {id(pag) for f in fases.values() for pag in f.paginas} | {id(x.pagina) for x in personas} | {id(semanal)}
    sueltas = [pag for pag in paginas.values() if id(pag) not in usadas]
    en_fase = {p for f in fases.values() for p in f.archivos}
    sueltos = [p for p in ARCHIVOS if p.suffix.lower() != ".md" and p not in IMAGENES and p not in en_fase]
    inicio = hacer_pagina_inicio() if README else None
    portada(web, inicio, secciones_readme(inicio.cuerpo) if inicio else {}, fases, personas, semana, sueltos, sueltas)

    # 404: las rutas relativas no sirven porque puede salir en cualquier dirección
    base = f'\n<base href="/{REPO.split("/")[1]}/">'
    web.escribir("404.html", web.plantilla(
        "404.html", "Página no encontrada", '<div class="doc sin-indice"><header class="titular"><h1>Esta página no existe</h1>'
        '<p class="entrada">Puede que el documento haya cambiado de nombre o de carpeta. '
        '<a href="index.html">Vuelve al inicio</a> o usa el buscador.</p></header></div>', base=base))

    web.guardar_buscador()
    for p in DESCARGADOS:
        (SALIDA / p).parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(RAIZ / p, SALIDA / p)
    for f in ("estilos.css", "web.js", "diagramas.js", "icono.svg", "archivo.woff2"):
        shutil.copyfile(AQUI / f, SALIDA / "web" / f)
    (SALIDA / ".nojekyll").touch()
    peso = sum(f.stat().st_size for f in SALIDA.rglob("*") if f.is_file()) / 1048576
    print(f"Web generada: {len(paginas) + 1} páginas, {len(IMAGENES)} imágenes, {peso:.0f} MB")


def hacer_pagina_inicio():
    """El README se procesa como una página más, pero sale por index.html."""
    class Inicio(Pagina):
        destino = Path("index.html")
    sopa = a_html(leer(README))
    pag = Inicio(README)
    for code in sopa.select("pre > code.language-mermaid"):
        dibujo = sopa.new_tag("pre", attrs={"class": "mermaid"})
        dibujo.string = code.get_text()
        code.parent.replace_with(dibujo)
        pag.mermaid = True
    for final in sopa.find_all("div", align="center"):
        if final.find("img", src=re.compile("footer")):
            final.decompose()
    alertas(sopa)
    for img in sopa.find_all("img"):
        arreglar_imagen(img, pag, sopa)
    for a in sopa.find_all("a", href=True):
        if "ampliar" not in a.get("class", []):
            a["href"] = resolver(a["href"], pag, DESCARGADOS)
    for t in sopa.find_all("table"):
        t.wrap(sopa.new_tag("div", attrs={"class": "tabla"}))
    for x in sopa.find_all(["p", "br"]):
        if not x.get_text(strip=True) and not x.find("img") and x.find_parent("td") is None:
            x.decompose()
    pag.cuerpo = sopa
    return pag


if __name__ == "__main__":
    main()
