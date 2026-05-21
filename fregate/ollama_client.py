from __future__ import annotations

from urllib.parse import urljoin

import asyncio


def build_url(base_url: str, path: str) -> str:
    return urljoin(f"{base_url.rstrip('/')}/", path.lstrip("/"))


def list_models(base_url: str) -> list[dict]:
    import requests

    response = requests.get(build_url(base_url, "/api/tags"), timeout=10)
    response.raise_for_status()
    payload = response.json()
    return payload.get("models", [])


def verify_server(base_url: str) -> bool:
    import requests

    response = requests.get(build_url(base_url, "/"), timeout=5)
    response.raise_for_status()
    return response.text.strip() == "Ollama is running"


def stream_chat(base_url: str, model: str, query: str) -> None:
    from ollama import AsyncClient

    async def chat() -> None:
        message = {"role": "user", "content": query}
        async for part in await AsyncClient(host=base_url).chat(
            model=model,
            messages=[message],
            stream=True,
        ):
            if part.get("done", False):
                print()
                return
            content = part.get("message", {}).get("content", "")
            if content:
                print(content, end="", flush=True)

    asyncio.run(chat())
