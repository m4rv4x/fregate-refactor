from __future__ import annotations

from dataclasses import dataclass
import json
from pathlib import Path
from typing import Mapping

DEFAULT_OLLAMA_URL = "http://localhost:11434"


@dataclass(frozen=True)
class Settings:
    base_url: str
    config_path: Path


def normalize_base_url(value: str | None) -> str:
    candidate = (value or "").strip()
    if not candidate:
        return DEFAULT_OLLAMA_URL
    if "://" not in candidate:
        candidate = f"http://{candidate}"
    return candidate.rstrip("/")


def _read_config_file(config_path: Path) -> dict[str, str]:
    if not config_path.exists():
        return {}
    with config_path.open("r", encoding="utf-8") as handle:
        data = json.load(handle)
    if not isinstance(data, dict):
        raise ValueError("config.json must contain a JSON object")
    return data


def load_settings(
    config_path: Path | None = None,
    env: Mapping[str, str] | None = None,
    cli_url: str | None = None,
) -> Settings:
    resolved_config_path = config_path or Path("config.json")
    environment = env or {}
    config = _read_config_file(resolved_config_path)

    raw_url = (
        cli_url
        or environment.get("OLLAMA_API_URL")
        or environment.get("API_URL")
        or config.get("OLLAMA_API_URL")
        or config.get("API_URL")
        or DEFAULT_OLLAMA_URL
    )

    return Settings(
        base_url=normalize_base_url(raw_url),
        config_path=resolved_config_path,
    )
