from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
import os


@dataclass(frozen=True)
class Settings:
    repo_root: Path
    vault_root: Path
    api_token: str
    max_results: int = 5


def get_settings() -> Settings:
    api_dir = Path(__file__).resolve().parent
    repo_root = api_dir.parent
    vault_env = os.getenv("VAULT_PATH")
    vault_root = Path(vault_env).resolve() if vault_env else repo_root / "AGA_Algebra_Vault"
    api_token = os.getenv("API_TOKEN", "").strip()
    return Settings(repo_root=repo_root, vault_root=vault_root, api_token=api_token)
