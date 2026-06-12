from __future__ import annotations

from pathlib import Path
import re
from typing import Iterable

import yaml

from .models import Note


FRONTMATTER_RE = re.compile(r"^---\n(.*?)\n---\n?", re.DOTALL)
HEADING_RE = re.compile(r"^#{1,6}\s+(.*)$", re.MULTILINE)


def load_notes(vault_root: Path) -> list[Note]:
    notes: list[Note] = []
    for path in sorted(vault_root.rglob("*.md")):
        notes.append(parse_note(path, vault_root))
    return notes


def parse_note(path: Path, vault_root: Path) -> Note:
    text = path.read_text(encoding="utf-8")
    frontmatter, body = split_frontmatter(text)
    rel_path = path.relative_to(vault_root).as_posix()
    headings = HEADING_RE.findall(body)
    title = frontmatter.get("title") or headings[0] if headings else path.stem
    kind = detect_kind(path)
    priority_hint = infer_priority_hint(rel_path, body)
    return Note(
        id=path.stem,
        path=rel_path,
        title=str(title),
        unit=frontmatter.get("unidad"),
        topic=frontmatter.get("tema"),
        source=frontmatter.get("fuente"),
        status=frontmatter.get("estado"),
        priority_hint=priority_hint,
        kind=kind,
        headings=headings,
        body=body.strip(),
    )


def split_frontmatter(text: str) -> tuple[dict, str]:
    match = FRONTMATTER_RE.match(text)
    if not match:
        return {}, text
    raw = match.group(1)
    parsed = yaml.safe_load(raw) or {}
    if not isinstance(parsed, dict):
        parsed = {}
    return parsed, text[match.end() :]


def detect_kind(path: Path) -> str:
    name = path.name.lower()
    if name.endswith("_machete.md"):
        return "machete"
    if name == "01_que_entra_y_que_no.md":
        return "priority_map"
    if name == "02_ruta_de_estudio.md":
        return "study_route"
    if name == "05_indice_machetes.md":
        return "index"
    return "source"


def infer_priority_hint(rel_path: str, body: str) -> str | None:
    lower = (rel_path + "\n" + body[:3000]).lower()
    if any(token in lower for token in ("seguro entra", "prioridad: muy alta", "prioridad: alta")):
        return "alta"
    if "probablemente entra" in lower:
        return "media"
    if any(token in lower for token in ("probablemente no entra", "no entra")):
        return "baja"
    return None


def build_note_map(notes: Iterable[Note]) -> dict[str, Note]:
    return {note.id: note for note in notes}
