from __future__ import annotations

import re
import time
import urllib.parse
import warnings
from dataclasses import dataclass
from pathlib import Path

import requests
import yaml
from bs4 import BeautifulSoup, Comment
from markdownify import markdownify as md
from urllib3.exceptions import InsecureRequestWarning


EXTRACTION_DATE = "2026-05-09"
BASE_URL = "https://aga.frba.utn.edu.ar/"
VAULT_DIR = Path("AGA_Algebra_Vault")
SOURCE_NAME = "AGA FRBA UTN"


@dataclass(frozen=True)
class PageSpec:
    unit: str
    folder: str
    order: int
    title: str
    url: str

    @property
    def filename(self) -> str:
        return f"{self.order:02d}_{slugify(self.title)}.md"

    @property
    def rel_path(self) -> str:
        return f"{self.folder}/{self.filename}"


PAGES = [
    PageSpec("Unidad 1 - Vectores, recta y plano", "10_Unidad_1_Vectores_Recta_Plano", 1, "Introducción a vectores en R3", "https://aga.frba.utn.edu.ar/vectores-en-r3/"),
    PageSpec("Unidad 1 - Vectores, recta y plano", "10_Unidad_1_Vectores_Recta_Plano", 2, "Producto escalar en R3", "https://aga.frba.utn.edu.ar/producto-escalar-en-r3/"),
    PageSpec("Unidad 1 - Vectores, recta y plano", "10_Unidad_1_Vectores_Recta_Plano", 3, "Producto vectorial y mixto", "https://aga.frba.utn.edu.ar/producto-vectorial-y-mixto/"),
    PageSpec("Unidad 1 - Vectores, recta y plano", "10_Unidad_1_Vectores_Recta_Plano", 4, "Ecuaciones del plano", "https://aga.frba.utn.edu.ar/ecuaciones-del-plano/"),
    PageSpec("Unidad 1 - Vectores, recta y plano", "10_Unidad_1_Vectores_Recta_Plano", 5, "Ángulos y distancias", "https://aga.frba.utn.edu.ar/angulos-y-distancias/"),
    PageSpec("Unidad 1 - Vectores, recta y plano", "10_Unidad_1_Vectores_Recta_Plano", 6, "Haz de planos", "https://aga.frba.utn.edu.ar/haz-de-planos/"),
    PageSpec("Unidad 1 - Vectores, recta y plano", "10_Unidad_1_Vectores_Recta_Plano", 7, "Recta en R3", "https://aga.frba.utn.edu.ar/recta-en-r3/"),
    PageSpec("Unidad 1 - Vectores, recta y plano", "10_Unidad_1_Vectores_Recta_Plano", 8, "Recta y plano", "https://aga.frba.utn.edu.ar/recta-y-plano-intersecciones-y-angulos/"),
    PageSpec("Unidad 1 - Vectores, recta y plano", "10_Unidad_1_Vectores_Recta_Plano", 9, "Distancias y proyecciones", "https://aga.frba.utn.edu.ar/distancias-y-proyecciones/"),
    PageSpec("Unidad 2 - Matrices y determinantes", "20_Unidad_2_Matrices_Determinantes", 1, "Matrices", "https://aga.frba.utn.edu.ar/matrices/"),
    PageSpec("Unidad 2 - Matrices y determinantes", "20_Unidad_2_Matrices_Determinantes", 2, "Determinante de una matriz", "https://aga.frba.utn.edu.ar/determinante-matriz/"),
    PageSpec("Unidad 2 - Matrices y determinantes", "20_Unidad_2_Matrices_Determinantes", 3, "Matrices y sistemas de ecuaciones lineales", "https://aga.frba.utn.edu.ar/matrices-y-sistemas-de-ecuaciones-lineales/"),
    PageSpec("Unidad 3 - Espacios vectoriales", "30_Unidad_3_Espacios_Vectoriales", 1, "Espacios y subespacios vectoriales", "https://aga.frba.utn.edu.ar/espacios-y-subespacios-vectoriales/"),
    PageSpec("Unidad 3 - Espacios vectoriales", "30_Unidad_3_Espacios_Vectoriales", 2, "Conjunto generador, LI, LD, base y dimensión", "https://aga.frba.utn.edu.ar/conjunto-generador-li-y-ld-base-dimension/"),
    PageSpec("Unidad 3 - Espacios vectoriales", "30_Unidad_3_Espacios_Vectoriales", 3, "Operaciones con subespacios", "https://aga.frba.utn.edu.ar/operaciones-con-subespacios/"),
    PageSpec("Unidad 4 - Sistemas de ecuaciones", "40_Unidad_4_Sistemas", 1, "Rango y sistemas de ecuaciones lineales", "https://aga.frba.utn.edu.ar/rango-y-sistemas-de-ecuaciones-lineales/"),
    PageSpec("Unidad 4 - Sistemas de ecuaciones", "40_Unidad_4_Sistemas", 2, "Relaciones entre soluciones de AX=B y AX=0, variables libres", "https://aga.frba.utn.edu.ar/relaciones-entre-soluciones-de-axb-y-ax0-variables-libres/"),
]

UNITS = [
    ("Unidad 1 - Vectores, recta y plano", "10_Unidad_1_Vectores_Recta_Plano"),
    ("Unidad 2 - Matrices y determinantes", "20_Unidad_2_Matrices_Determinantes"),
    ("Unidad 3 - Espacios vectoriales", "30_Unidad_3_Espacios_Vectoriales"),
    ("Unidad 4 - Sistemas de ecuaciones", "40_Unidad_4_Sistemas"),
]


def slugify(value: str) -> str:
    replacements = str.maketrans(
        "ÁÉÍÓÚÜÑáéíóúüñ",
        "AEIOUUNaeiouun",
    )
    value = value.translate(replacements)
    value = re.sub(r"[^A-Za-z0-9]+", "_", value)
    return value.strip("_")


def build_session() -> requests.Session:
    session = requests.Session()
    session.trust_env = False
    session.headers.update({"User-Agent": "Mozilla/5.0"})
    return session


def fetch_html(session: requests.Session, url: str) -> str:
    response = session.get(url, timeout=60, verify=False)
    response.raise_for_status()
    response.encoding = response.apparent_encoding or "utf-8"
    return response.text


def clean_content(soup: BeautifulSoup, page_url: str) -> BeautifulSoup:
    content = soup.select_one(".entry-content")
    if content is None:
        raise RuntimeError(f"No se encontro .entry-content en {page_url}")

    for node in content.find_all(string=lambda text: isinstance(text, Comment)):
        node.extract()
    for tag in content.select("script, style, noscript, form, svg"):
        tag.decompose()
    for tag in content.select(".sharedaddy, .sd-sharing-enabled, .jp-relatedposts, .post-navigation, .nav-links"):
        tag.decompose()

    for tag in content.find_all(["a", "img", "iframe", "source"]):
        attr = "href" if tag.name == "a" else "src"
        if tag.has_attr(attr):
            tag[attr] = urllib.parse.urljoin(page_url, tag[attr])
        if tag.name == "img":
            for lazy_attr in ("data-src", "data-lazy-src"):
                if not tag.get("src") and tag.get(lazy_attr):
                    tag["src"] = urllib.parse.urljoin(page_url, tag[lazy_attr])
            if not tag.get("alt"):
                tag["alt"] = "Imagen"

    return content


def html_to_markdown(content: BeautifulSoup) -> str:
    markdown = md(
        str(content),
        heading_style="ATX",
        bullets="-",
        strip=["span"],
    )
    markdown = markdown.replace("\r\n", "\n").replace("\r", "\n")
    markdown = re.sub(r"[ \t]+\n", "\n", markdown)
    markdown = re.sub(r"\n{3,}", "\n\n", markdown)
    markdown = strip_noise(markdown)
    return markdown.strip()


def strip_noise(markdown: str) -> str:
    blocked_prefixes = (
        "Compártelo:",
        "Me gusta esto:",
        "Relacionado",
        "Entrada anterior",
        "Siguiente entrada",
    )
    kept = []
    for line in markdown.splitlines():
        stripped = line.strip()
        if any(stripped.startswith(prefix) for prefix in blocked_prefixes):
            continue
        if stripped in {"Cargando...", "Me gusta"}:
            continue
        kept.append(line.rstrip())
    return re.sub(r"\n{3,}", "\n\n", "\n".join(kept))


def frontmatter(page: PageSpec) -> str:
    data = {
        "title": page.title,
        "unidad": page.unit,
        "tema": page.title,
        "fuente": SOURCE_NAME,
        "estado": "fuente_original_convertida",
        "ultima_revision": EXTRACTION_DATE,
        "url_original": page.url,
        "fecha_extraccion": EXTRACTION_DATE,
    }
    return "---\n" + yaml.safe_dump(data, allow_unicode=True, sort_keys=False).strip() + "\n---"


def convert_page(session: requests.Session, page: PageSpec) -> tuple[list[str], list[str]]:
    html = fetch_html(session, page.url)
    soup = BeautifulSoup(html, "lxml")
    content = clean_content(soup, page.url)
    concepts = extract_concepts(content, page.title)
    exercises = extract_exercises(content)
    markdown = html_to_markdown(content)
    target = VAULT_DIR / page.rel_path
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(f"{frontmatter(page)}\n\n# {page.title}\n\n{markdown}\n", encoding="utf-8", newline="\n")
    return concepts, exercises


def extract_concepts(content: BeautifulSoup, page_title: str) -> list[str]:
    concepts: list[str] = []
    for heading in content.select("h2, h3, h4"):
        text = normalize_inline(heading.get_text(" ", strip=True))
        if not text or text.casefold() == page_title.casefold():
            continue
        if re.search(r"\b(ejemplo|ejercicio|problema|actividad|soluci[oó]n)\b", text, flags=re.IGNORECASE):
            continue
        if text not in concepts:
            concepts.append(text)
        if len(concepts) >= 5:
            break
    return concepts or ["No identificado explícitamente"]


def extract_exercises(content: BeautifulSoup) -> list[str]:
    exercises: list[str] = []
    selectors = "h2, h3, h4, h5, strong, b"
    for node in content.select(selectors):
        text = normalize_inline(node.get_text(" ", strip=True))
        if re.search(r"\b(ejemplo|ejercicio|problema|actividad|aplicaci[oó]n)\b", text, flags=re.IGNORECASE):
            if text not in exercises:
                exercises.append(text)
        if len(exercises) >= 4:
            break
    return exercises


def normalize_inline(value: str) -> str:
    value = re.sub(r"\s+", " ", value)
    value = value.replace("|", "\\|")
    return value.strip()


def write_map(metadata: dict[str, tuple[list[str], list[str]]]) -> None:
    lines = ["# Mapa General AGA - Álgebra", ""]
    for unit_title, folder in UNITS:
        lines.append(f"## {unit_title}")
        for page in [page for page in PAGES if page.folder == folder]:
            concepts, exercises = metadata[page.rel_path]
            lines.append(f"- [[{page.rel_path}|{page.title}]]")
            lines.append(f"  - Archivo relacionado: `{page.rel_path}`")
            lines.append(f"  - Conceptos clave: {', '.join(concepts)}")
            if exercises:
                lines.append(f"  - Ejercicios típicos: {', '.join(exercises)}")
            else:
                lines.append("  - Ejercicios típicos: No identificados explícitamente")
        lines.append("")
    (VAULT_DIR / "00_Mapa_General.md").write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8", newline="\n")


def write_log() -> None:
    data = {
        "title": "Log De Procesamiento",
        "unidad": None,
        "tema": None,
        "fuente": SOURCE_NAME,
        "estado": "actualizado",
        "ultima_revision": EXTRACTION_DATE,
    }
    body = [
        "---",
        yaml.safe_dump(data, allow_unicode=True, sort_keys=False).strip(),
        "---",
        "",
        "# Log De Procesamiento",
        "",
        f"- {EXTRACTION_DATE}: procesada Parte 1 de {BASE_URL}.",
        f"- Páginas teóricas convertidas: {len(PAGES)}.",
        "- Medios externos: referenciados por URL original, no descargados.",
        "- Estado de notas generadas: fuente_original_convertida.",
    ]
    (VAULT_DIR / "99_Log_De_Procesamiento.md").write_text("\n".join(body) + "\n", encoding="utf-8", newline="\n")


def main() -> None:
    warnings.simplefilter("ignore", InsecureRequestWarning)
    session = build_session()
    metadata: dict[str, tuple[list[str], list[str]]] = {}
    for page in PAGES:
        print(f"Procesando: {page.title}")
        metadata[page.rel_path] = convert_page(session, page)
        time.sleep(0.2)
    write_map(metadata)
    write_log()
    print(f"Listo: {len(PAGES)} páginas convertidas")


if __name__ == "__main__":
    main()
