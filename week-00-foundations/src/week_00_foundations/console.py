from __future__ import annotations

import io
import sys


def use_utf8_output() -> None:
    # Khi output bị chuyển hướng (> file, pipe, CI), Python trên Windows ghi
    # bằng bảng mã cp1252, không có chữ tiếng Việt -> UnicodeEncodeError.
    for stream in (sys.stdout, sys.stderr):
        if isinstance(stream, io.TextIOWrapper):
            stream.reconfigure(encoding="utf-8")
