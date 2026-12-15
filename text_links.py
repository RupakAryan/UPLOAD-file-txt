"""Shared TXT link parsing contract for extractor/uploader bots.

Supported inputs:
  Lecture 01: https://example.org/lesson.mp4
  https://example.org/lesson.mp4
  Lecture 02 | https://example.org/notes.pdf
"""
from __future__ import annotations

import re
from urllib.parse import urlsplit

URL_RE = re.compile(r"https?://[^\\s<>\"']+", re.IGNORECASE)

def parse_links(content: str) -> list[tuple[str, str]]:
    entries: list[tuple[str, str]] = []
    for line_no, raw in enumerate(content.splitlines(), 1):
        line = raw.strip().lstrip("\\ufeff")
        if not line or line.startswith("#"):
            continue
        match = URL_RE.search(line)
        if not match:
            continue
        url = match.group(0).rstrip(".,;")
        parts = urlsplit(url)
        if parts.scheme not in ("http", "https") or not parts.hostname:
            continue
        title = line[:match.start()].strip(" :|\\t-")
        title = title or f"File {line_no:03d}"
        entries.append((title[:180], url))
    return entries
