from __future__ import annotations

from typing import Any

import httpx

from week_00_foundations.settings import Settings

GITHUB_API_URL = "https://api.github.com"


def create_client(settings: Settings) -> httpx.Client:
    headers = {
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
    }
    if settings.github_token:
        headers["Authorization"] = f"Bearer {settings.github_token}"

    return httpx.Client(
        base_url=GITHUB_API_URL,
        headers=headers,
        timeout=settings.http_timeout,
    )


def get_user(client: httpx.Client, username: str) -> dict[str, Any]:
    response = client.get(f"/users/{username}")
    response.raise_for_status()
    return response.json()


def get_repos(client: httpx.Client, username: str) -> list[dict[str, Any]]:
    response = client.get(
        f"/users/{username}/repos",
        params={"per_page": 100, "sort": "updated"},
    )
    response.raise_for_status()
    return response.json()


def get_rate_limit_remaining(client: httpx.Client) -> int:
    # /rate_limit không bị tính vào quota, nên gọi thêm để xem không tốn lượt.
    response = client.get("/rate_limit")
    response.raise_for_status()
    return int(response.headers["x-ratelimit-remaining"])
