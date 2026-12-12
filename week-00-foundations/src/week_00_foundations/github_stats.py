from __future__ import annotations

from collections import Counter
from datetime import datetime
import sys
from typing import Any, NoReturn

import httpx

from week_00_foundations.console import use_utf8_output
from week_00_foundations.github_client import (
    create_client,
    get_rate_limit_remaining,
    get_repos,
    get_user,
)
from week_00_foundations.settings import load_settings

UNKNOWN_LANGUAGE = "(không rõ)"
USAGE = "Cách dùng: uv run python -m week_00_foundations.github_stats <username>"


def format_date(iso_text: str) -> str:
    # GitHub trả "2011-01-25T18:44:36Z" -> in "25/01/2011".
    return datetime.fromisoformat(iso_text).strftime("%d/%m/%Y")


def print_user(user: dict[str, Any]) -> None:
    print("=== THÔNG TIN TÀI KHOẢN ===")
    # Nhiều tài khoản không đặt tên hiển thị, lúc đó "name" là None.
    print(f"Tên        : {user['name'] or user['login']}")
    print(f"Repo public: {user['public_repos']:,}")
    print(f"Follower   : {user['followers']:,}")
    print(f"Ngày tạo   : {format_date(user['created_at'])}")


def print_repo_stats(repos: list[dict[str, Any]], public_repos: int) -> None:
    if len(repos) < public_repos:
        print(
            f"\nLưu ý: chỉ lấy được {len(repos)}/{public_repos} repo "
            "(GitHub trả tối đa 100 repo mỗi trang)."
        )

    total_stars = sum(repo["stargazers_count"] for repo in repos)
    print(f"\nTổng số sao: {total_stars:,}")

    top_repos = sorted(repos, key=lambda repo: repo["stargazers_count"], reverse=True)[:5]
    print("\n=== TOP 5 REPO NHIỀU SAO NHẤT ===")
    for rank, repo in enumerate(top_repos, start=1):
        language = repo["language"] or UNKNOWN_LANGUAGE
        print(f"  {rank}. {repo['name']}: {repo['stargazers_count']:,} sao - {language}")

    language_counts = Counter(repo["language"] or UNKNOWN_LANGUAGE for repo in repos)
    print("\n=== SỐ REPO THEO NGÔN NGỮ ===")
    for language, count in language_counts.most_common():
        print(f"  - {language}: {count}")


def explain_status_error(exc: httpx.HTTPStatusError, username: str) -> str:
    response = exc.response
    status = response.status_code

    # Hết quota: GitHub trả 403 hoặc 429, kèm x-ratelimit-remaining = 0.
    if status in (403, 429) and response.headers.get("x-ratelimit-remaining") == "0":
        reset = int(response.headers["x-ratelimit-reset"])
        reset_at = datetime.fromtimestamp(reset).strftime("%H:%M:%S %d/%m/%Y")
        return f"Đã hết lượt gọi GitHub API trong giờ này. Thử lại sau {reset_at}."
    if status == 401:
        return "GITHUB_TOKEN không hợp lệ hoặc đã hết hạn. Kiểm tra lại file .env."
    if status == 404:
        return f"Không tìm thấy user '{username}' trên GitHub."
    return f"GitHub trả lỗi {status} khi gọi {response.request.url.path}."


def fail(message: str) -> NoReturn:
    print(f"Lỗi: {message}", file=sys.stderr)
    sys.exit(1)


def main() -> None:
    use_utf8_output()

    if len(sys.argv) < 2:
        print("Lỗi: Thiếu username GitHub.", file=sys.stderr)
        print(USAGE, file=sys.stderr)
        sys.exit(1)
    username = sys.argv[1]

    try:
        settings = load_settings()
    except ValueError as exc:
        fail(str(exc))

    try:
        with create_client(settings) as client:
            user = get_user(client, username)
            repos = get_repos(client, username)
            remaining = get_rate_limit_remaining(client)
    except httpx.HTTPStatusError as exc:
        fail(explain_status_error(exc, username))
    except httpx.TimeoutException:
        fail(
            f"GitHub không phản hồi sau {settings.http_timeout:g} giây. "
            "Thử lại, hoặc tăng GITHUB_API_TIMEOUT trong .env."
        )
    except httpx.ConnectError:
        fail("Không kết nối được tới GitHub. Kiểm tra kết nối mạng.")
    except httpx.RequestError as exc:
        fail(f"Lỗi mạng khi gọi GitHub: {type(exc).__name__}.")

    print_user(user)
    print_repo_stats(repos, user["public_repos"])
    print(f"\nRequest còn lại trong giờ: {remaining:,}")


if __name__ == "__main__":
    main()
