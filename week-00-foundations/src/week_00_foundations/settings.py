from __future__ import annotations

from dataclasses import dataclass
import os

from dotenv import load_dotenv


@dataclass(frozen=True)
class Settings:
    github_token: str | None
    http_timeout: float


def load_settings() -> Settings:
    load_dotenv()

    # Token: chuỗi rỗng hoặc chỉ có khoảng trắng nghĩa là "không có token".
    raw_token = os.getenv("GITHUB_TOKEN", "").strip()
    token = raw_token if raw_token else None

    # Timeout: os.getenv luôn trả về chuỗi, phải tự đổi sang số.
    raw_timeout = os.getenv("GITHUB_API_TIMEOUT", "10")
    try:
        timeout = float(raw_timeout)
    except ValueError:
        raise ValueError(
            f"GITHUB_API_TIMEOUT phải là số dương, đang là {raw_timeout!r}"
        ) from None
    if timeout <= 0:
        raise ValueError(
            f"GITHUB_API_TIMEOUT phải là số dương, đang là {raw_timeout!r}"
        )

    return Settings(github_token=token, http_timeout=timeout)
