from __future__ import annotations

import re
import unicodedata
from dataclasses import dataclass
from pathlib import Path


VAULT = Path("AGA_Algebra_Vault")
CLASSIFICATION = VAULT / "01_Que_Entra_Y_Que_No.md"
INDEX = VAULT / "05_Indice_Machetes.md"
EXTRACTION_DATE = "2026-05-09"


@dataclass
class TopicRow:
    section: str
    unit: str
    topic: str
    source_cell: str
    reason: str
    priority: str
    sources: list[str]
    state: str
    machete_path: str | None = None


def strip_accents(value: str) -> str:
    normalized = unicodedata.normalize("NFKD", value)
    return "".join(ch for ch in normalized if not unicodedata.combining(ch))


def slugify(value: str) -> str:
    value = strip_accents(value)
    value = re.sub(r"[^A-Za-z0-9]+", "_", value)
    return value.strip("_")


def split_md_row(line: str) -> list[str]:
    placeholder = "\uE000"
    protected = line.strip().strip("|").replace(r"\|", placeholder)
    return [cell.strip().replace(placeholder, "|") for cell in protected.split("|")]


def section_block(text: str, heading: str) -> str:
    start = text.index(f"## {heading}")
    end = text.find("\n## ", start + 1)
    return text[start : end if end != -1 else len(text)]


def parse_table_section(text: str, heading: str, state: str) -> list[TopicRow]:
    block = section_block(text, heading)
    rows: list[TopicRow] = []
    for line in block.splitlines():
        if not line.startswith("|") or line.startswith("| Unidad |") or line.startswith("|---"):
            continue
        cells = split_md_row(line)
        if len(cells) < 5:
            continue
        unit, topic, source_cell, reason, priority = cells[:5]
        sources = re.findall(r"\[\[([^|\]]+)", source_cell)
        rows.append(TopicRow(heading, unit, topic, source_cell, reason, priority, sources, state))
    return rows


def parse_no_entra(text: str) -> list[TopicRow]:
    block = section_block(text, "No entra según indicación del profesor")
    rows: list[TopicRow] = []
    for line in block.splitlines():
        if not line.startswith("- "):
            continue
        topic = line[2:].rstrip(".")
        rows.append(
            TopicRow(
                section="No entra según indicación del profesor",
                unit="Unidad 1",
                topic=topic,
                source_cell="[[10_Unidad_1_Vectores_Recta_Plano/09_Distancias_y_proyecciones.md|Distancias y proyecciones]]",
                reason="Indicación del profesor",
                priority="Baja",
                sources=["10_Unidad_1_Vectores_Recta_Plano/09_Distancias_y_proyecciones.md"],
                state="omitido",
            )
        )
    return rows


def parse_dudas(text: str) -> list[TopicRow]:
    block = section_block(text, "Dudas para consultar")
    rows: list[TopicRow] = []
    for line in block.splitlines():
        if not line.startswith("|") or line.startswith("| Tema |") or line.startswith("|---"):
            continue
        cells = split_md_row(line)
        if len(cells) < 4:
            continue
        topic, unit, doubt, question = cells[:4]
        rows.append(
            TopicRow(
                section="Dudas para consultar",
                unit=unit,
                topic=topic,
                source_cell="",
                reason=f"{doubt}. {question}",
                priority="Duda",
                sources=[],
                state="duda",
            )
        )
    return rows


def clean_markdown(text: str) -> str:
    text = re.sub(r"^---\n.*?\n---\n", "", text, flags=re.S)
    text = re.sub(r"!\[[^\]]*\]\([^)]+\)", "", text)
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    text = re.sub(r"\[\[([^|\]]+)\|([^\]]+)\]\]", r"\2", text)
    text = re.sub(r"\[\[([^\]]+)\]\]", r"\1", text)
    text = re.sub(r"<[^>]+>", "", text)
    return text


def keywords(topic: str) -> list[str]:
    base = strip_accents(topic).casefold()
    words = re.findall(r"[a-zA-Z0-9]{4,}", base)
    stop = {"unidad", "basica", "basicos", "forma", "lineales", "matriz", "matrices"}
    return [w for w in words if w not in stop]


def source_text(paths: list[str]) -> str:
    parts = []
    for rel in paths:
        path = VAULT / rel
        if path.exists():
            parts.append(path.read_text(encoding="utf-8"))
    return "\n\n".join(parts)


def relevant_headings(markdown: str, topic: str) -> list[str]:
    keys = keywords(topic)
    headings = []
    for heading in re.findall(r"^#{1,5}\s+(.+)$", clean_markdown(markdown), flags=re.M):
        normalized = strip_accents(heading).casefold()
        if any(key in normalized for key in keys):
            headings.append(heading.strip())
    return list(dict.fromkeys(headings))[:5]


def nearby_paragraph(markdown: str, topic: str) -> str | None:
    clean = clean_markdown(markdown)
    keys = keywords(topic)
    chunks = [chunk.strip() for chunk in re.split(r"\n\s*\n", clean) if chunk.strip()]
    for chunk in chunks:
        normalized = strip_accents(chunk).casefold()
        if any(key in normalized for key in keys) and not chunk.startswith("#"):
            chunk = re.sub(r"\s+", " ", chunk)
            if len(chunk) > 320:
                chunk = chunk[:317].rstrip() + "..."
            return chunk
    return None


def find_example(markdown: str, topic: str) -> str:
    clean = clean_markdown(markdown)
    chunks = [chunk.strip() for chunk in re.split(r"\n\s*\n", clean) if chunk.strip()]
    keys = keywords(topic)
    for i, chunk in enumerate(chunks):
        normalized = strip_accents(chunk).casefold()
        if "ejemplo" in normalized and (not keys or any(key in normalized for key in keys)):
            example = chunk
            if i + 1 < len(chunks):
                example += "\n" + chunks[i + 1]
            if len(example) > 420:
                example = example[:417].rstrip() + "..."
            return example
    for i, chunk in enumerate(chunks):
        if "ejemplo" in strip_accents(chunk).casefold():
            example = chunk
            if i + 1 < len(chunks):
                example += "\n" + chunks[i + 1]
            if len(example) > 420:
                example = example[:417].rstrip() + "..."
            return example
    return "No aparece explícitamente en la fuente original."


def formula_hint(markdown: str, topic: str) -> str:
    clean = clean_markdown(markdown)
    keys = keywords(topic)
    chunks = [chunk.strip() for chunk in re.split(r"\n\s*\n", clean) if chunk.strip()]
    for chunk in chunks:
        normalized = strip_accents(chunk).casefold()
        if any(token in chunk for token in (r"\(", r"\[", "$")) and (not keys or any(key in normalized for key in keys)):
            chunk = re.sub(r"\s+", " ", chunk)
            if len(chunk) > 220:
                chunk = chunk[:217].rstrip() + "..."
            return chunk
    return "No aparece explícitamente en la fuente original."


def create_machete(row: TopicRow) -> tuple[str, bool]:
    first_source = row.sources[0] if row.sources else ""
    folder = Path(first_source).parent if first_source else Path("99_Log_De_Procesamiento")
    filename = f"{slugify(row.topic)}_machete.md"
    rel_path = (folder / filename).as_posix()
    row.machete_path = rel_path

    markdown = source_text(row.sources)
    heads = relevant_headings(markdown, row.topic)
    definition = nearby_paragraph(markdown, row.topic) or "No aparece explícitamente en la fuente original."
    source_links = ", ".join(f"[[{source}]]" for source in row.sources) or "No aparece explícitamente en la fuente original."
    heading_line = ", ".join(heads) if heads else "No aparece explícitamente en la fuente original."
    example = find_example(markdown, row.topic)
    mini = formula_hint(markdown, row.topic)
    insufficient = any(
        value == "No aparece explícitamente en la fuente original."
        for value in (definition, heading_line, example, mini)
    )

    body = f"""---
title: "{row.topic} - machete"
unidad: "{row.unit}"
tema: "{row.topic}"
fuente: "{source_links}"
estado: machete_creado
ultima_revision: {EXTRACTION_DATE}
prioridad: "{row.priority}"
clasificacion: "{row.section}"
---

# {row.topic}

Fuente original: {source_links}  
Prioridad: {row.priority}  
Clasificación: {row.section}

## 1. Qué es

{definition}

## 2. Cómo reconocerlo

- Señal de prioridad: {row.reason}.
- Sección o concepto fuente: {heading_line}.
- Si el enunciado usa este vocabulario, ir primero a la nota fuente enlazada.

## 3. Árbol de decisión

¿El enunciado menciona este tema o una variante directa?
├─ Sí → ubicar la sección relacionada en la fuente.
└─ No → revisar si aparece como herramienta dentro de otro tema prioritario.

¿La fuente trae procedimiento o ejemplo explícito?
├─ Sí → seguir ese procedimiento.
└─ No → No aparece explícitamente en la fuente original.

## 4. Procedimiento típico

1. Leer el dato pedido en el enunciado.
2. Vincularlo con la sección fuente: {heading_line}.
3. Usar las fórmulas, propiedades o ejemplos de la nota original.
4. Si el procedimiento no está escrito en la fuente: No aparece explícitamente en la fuente original.

## 5. Trampas frecuentes

- Confundir prioridad de parcial con desarrollo teórico completo.
- Resolver por memoria de fórmula cuando la clasificación pide reconocer el bloque.
- Usar temas marcados como baja prioridad como si fueran centrales.

## 6. Ejemplo mínimo

{example}

## 7. Mini machete

{mini}
"""
    target = VAULT / rel_path
    target.write_text(body, encoding="utf-8", newline="\n")
    return rel_path, insufficient


def write_index(created: list[TopicRow], omitted: list[TopicRow], doubts: list[TopicRow]) -> None:
    lines = [
        "# Índice de Machetes",
        "",
        "Fuente de prioridad: [[01_Que_Entra_Y_Que_No.md]]",
        "",
    ]
    for unit in ["Unidad 1", "Unidad 2", "Unidad 2 / Unidad 4", "Unidad 3", "Unidad 4", "Unidad 2 / Unidad 3 / Unidad 4"]:
        unit_rows = [row for row in created if row.unit == unit]
        if not unit_rows:
            continue
        lines.append(f"## {unit}")
        lines.append("")
        lines.append("| Machete | Tema | Prioridad | Fuente original relacionada | Estado |")
        lines.append("|---|---|---|---|---|")
        for row in unit_rows:
            source = row.source_cell or ", ".join(f"[[{source}]]" for source in row.sources)
            lines.append(f"| [[{row.machete_path}|Machete]] | {row.topic} | {row.priority} | {source} | creado |")
        lines.append("")

    lines.append("## Omitidos")
    lines.append("")
    lines.append("| Tema | Prioridad | Fuente original relacionada | Estado |")
    lines.append("|---|---|---|---|")
    for row in omitted:
        source = row.source_cell or ", ".join(f"[[{source}]]" for source in row.sources)
        lines.append(f"| {row.topic} | {row.priority} | {source} | omitido |")
    lines.append("")

    lines.append("## Dudas")
    lines.append("")
    lines.append("| Tema | Prioridad | Fuente original relacionada | Estado |")
    lines.append("|---|---|---|---|")
    for row in doubts:
        lines.append(f"| {row.topic} | {row.priority} | {row.reason} | duda |")
    INDEX.write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8", newline="\n")


def detect_unclassified(created: list[TopicRow], omitted: list[TopicRow], doubts: list[TopicRow]) -> list[str]:
    classified = " ".join(row.topic for row in [*created, *omitted, *doubts])
    classified_norm = strip_accents(classified).casefold()
    unclassified = []
    map_path = VAULT / "00_Mapa_General.md"
    if not map_path.exists():
        return unclassified
    for line in map_path.read_text(encoding="utf-8").splitlines():
        if "Conceptos clave:" not in line:
            continue
        concepts = line.split("Conceptos clave:", 1)[1]
        for concept in [part.strip() for part in concepts.split(",") if part.strip()]:
            key = strip_accents(re.sub(r"\\\(.+?\\\)", "", concept)).casefold().strip()
            words = [w for w in re.findall(r"[a-z0-9]{5,}", key) if w not in {"propiedad", "definicion"}]
            if words and not any(word in classified_norm for word in words):
                unclassified.append(concept)
    return list(dict.fromkeys(unclassified))[:20]


def main() -> None:
    text = CLASSIFICATION.read_text(encoding="utf-8")
    seguro = parse_table_section(text, "Seguro entra", "creado")
    probable = parse_table_section(text, "Probablemente entra", "creado")
    probablemente_no = parse_table_section(text, "Probablemente no entra", "omitido")
    no_entra = parse_no_entra(text)
    dudas = parse_dudas(text)

    created = seguro + probable
    insufficient: list[str] = []
    for row in created:
        path, lacks_info = create_machete(row)
        if lacks_info:
            insufficient.append(f"{row.topic} -> {path}")

    omitted = probablemente_no + no_entra
    write_index(created, omitted, dudas)
    unclassified = detect_unclassified(created, omitted, dudas)

    print(f"machetes_creados={len(created)}")
    print("archivos_creados:")
    for row in created:
        print(f"- {row.machete_path}")
    print("temas_omitidos:")
    for row in omitted:
        print(f"- {row.topic} ({row.section})")
    print("sin_suficiente_informacion:")
    for item in insufficient:
        print(f"- {item}")
    print("dudas_detectadas:")
    for item in unclassified:
        print(f"- {item}")


if __name__ == "__main__":
    main()
