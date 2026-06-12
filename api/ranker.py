from __future__ import annotations

from .models import Note


BASE_WEIGHTS = {
    "priority_map": 10.0,
    "machete": 9.0,
    "study_route": 8.0,
    "index": 6.0,
    "source": 5.0,
}

PENALTY_TERMS = (
    "proyeccion",
    "proyección",
    "forma de proyeccion",
    "forma de proyección",
    "distancia de proyeccion",
    "distancia de proyección",
)


def score_note(note: Note, query: str) -> float:
    score = BASE_WEIGHTS.get(note.kind, 1.0)
    query_terms = normalize_terms(query)
    haystack_title = normalize(note.title)
    haystack_path = normalize(note.path)
    haystack_headings = normalize(" ".join(note.headings))
    haystack_body = normalize(note.body[:5000])

    for term in query_terms:
        if term in haystack_title:
            score += 7.0
        if term in haystack_path:
            score += 5.0
        if term in haystack_headings:
            score += 3.0
        if term in haystack_body:
            score += 1.5

    if note.priority_hint == "alta":
        score += 2.0
    elif note.priority_hint == "media":
        score += 0.5
    elif note.priority_hint == "baja":
        score -= 4.0

    lower_blob = normalize(f"{note.title}\n{note.path}\n{note.body[:2000]}")
    if any(term in lower_blob for term in PENALTY_TERMS):
        score -= 6.0

    return score


def normalize_terms(text: str) -> list[str]:
    return [part for part in normalize(text).split() if part]


def normalize(text: str) -> str:
    return (
        text.lower()
        .replace("á", "a")
        .replace("é", "e")
        .replace("í", "i")
        .replace("ó", "o")
        .replace("ú", "u")
        .replace("_", " ")
    )
