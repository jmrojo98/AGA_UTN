from __future__ import annotations

from .models import Note, SearchResult
from .ranker import score_note


def search_notes(notes: list[Note], query: str, max_results: int) -> list[SearchResult]:
    scored: list[tuple[float, Note]] = []
    for note in notes:
        score = score_note(note, query)
        if score > 0:
            scored.append((score, note))
    scored.sort(key=lambda item: item[0], reverse=True)
    return [to_result(note, score, query) for score, note in scored[:max_results]]


def to_result(note: Note, score: float, query: str) -> SearchResult:
    return SearchResult(
        id=note.id,
        path=note.path,
        title=note.title,
        kind=note.kind,
        unit=note.unit,
        priority_hint=note.priority_hint,
        score=round(score, 2),
        snippet=make_snippet(note.body, query),
    )


def make_snippet(body: str, query: str, window: int = 280) -> str:
    body_one_line = " ".join(body.split())
    if not body_one_line:
        return ""
    lower_body = body_one_line.lower()
    lower_query = query.lower().strip()
    if lower_query:
        idx = lower_body.find(lower_query)
        if idx != -1:
            start = max(0, idx - 80)
            end = min(len(body_one_line), idx + len(query) + window)
            snippet = body_one_line[start:end]
            if start > 0:
                snippet = "..." + snippet
            if end < len(body_one_line):
                snippet += "..."
            return snippet
    return body_one_line[:window] + ("..." if len(body_one_line) > window else "")
