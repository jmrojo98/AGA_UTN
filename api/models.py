from __future__ import annotations

from pydantic import BaseModel, Field


class Note(BaseModel):
    id: str
    path: str
    title: str
    unit: str | None = None
    topic: str | None = None
    source: str | None = None
    status: str | None = None
    priority_hint: str | None = None
    kind: str
    headings: list[str] = Field(default_factory=list)
    body: str


class SearchResult(BaseModel):
    id: str
    path: str
    title: str
    kind: str
    unit: str | None = None
    priority_hint: str | None = None
    score: float
    snippet: str


class ExplainContextResponse(BaseModel):
    query: str
    results: list[SearchResult]
