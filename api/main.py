from __future__ import annotations

from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException, Query
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from fastapi import Depends

from .config import get_settings
from .models import ExplainContextResponse, Note, SearchResult
from .search import search_notes
from .vault_loader import build_note_map, load_notes


settings = get_settings()
STATE: dict[str, object] = {}
bearer_scheme = HTTPBearer(auto_error=False)


def require_bearer_token(credentials: HTTPAuthorizationCredentials | None = Depends(bearer_scheme)) -> None:
    if not settings.api_token:
        raise HTTPException(status_code=503, detail="API token is not configured")
    if credentials is None or credentials.scheme.lower() != "bearer" or credentials.credentials != settings.api_token:
        raise HTTPException(status_code=401, detail="Unauthorized")


@asynccontextmanager
async def lifespan(app: FastAPI):
    notes = load_notes(settings.vault_root)
    STATE["notes"] = notes
    STATE["note_map"] = build_note_map(notes)
    yield


app = FastAPI(
    title="AGA Obsidian Vault API",
    version="0.1.0",
    description="API local para consultar el vault de Algebra/AGA desde un GPT.",
    lifespan=lifespan,
)


@app.get("/health")
def health() -> dict[str, object]:
    notes = get_notes()
    return {
        "ok": True,
        "vault_path": str(settings.vault_root),
        "notes": len(notes),
        "auth_configured": bool(settings.api_token),
    }


@app.get("/search", response_model=list[SearchResult])
def search(
    q: str = Query(..., min_length=2),
    limit: int = Query(default=5, ge=1, le=20),
    _: None = Depends(require_bearer_token),
) -> list[SearchResult]:
    return search_notes(get_notes(), q, min(limit, settings.max_results if limit > settings.max_results else limit))


@app.get("/explain-context", response_model=ExplainContextResponse)
def explain_context(
    q: str = Query(..., min_length=2),
    limit: int = Query(default=5, ge=1, le=20),
    _: None = Depends(require_bearer_token),
) -> ExplainContextResponse:
    results = search_notes(get_notes(), q, min(limit, settings.max_results if limit > settings.max_results else limit))
    return ExplainContextResponse(query=q, results=results)


@app.get("/note/{note_id}", response_model=Note)
def get_note(note_id: str, _: None = Depends(require_bearer_token)) -> Note:
    note = get_note_map().get(note_id)
    if not note:
        raise HTTPException(status_code=404, detail="Note not found")
    return note


@app.get("/reload")
def reload_notes(_: None = Depends(require_bearer_token)) -> dict[str, object]:
    notes = load_notes(settings.vault_root)
    STATE["notes"] = notes
    STATE["note_map"] = build_note_map(notes)
    return {"ok": True, "notes": len(notes)}


def get_notes() -> list[Note]:
    return STATE.get("notes", [])  # type: ignore[return-value]


def get_note_map() -> dict[str, Note]:
    return STATE.get("note_map", {})  # type: ignore[return-value]
