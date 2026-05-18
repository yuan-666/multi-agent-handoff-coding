#!/usr/bin/env python3
"""Scan public-facing artifacts for common privacy and secret leaks."""

from __future__ import annotations

import argparse
import os
import re
import sys
from pathlib import Path


SKIP_DIRS = {
    ".git",
    ".hg",
    ".svn",
    "node_modules",
    "vendor",
    "dist",
    "build",
    ".next",
    ".nuxt",
    ".cache",
    "__pycache__",
}

SKIP_FILES = {
    "privacy_scan.py",
}

TEXT_EXTENSIONS = {
    "",
    ".md",
    ".txt",
    ".yaml",
    ".yml",
    ".json",
    ".toml",
    ".ini",
    ".env",
    ".example",
    ".js",
    ".ts",
    ".tsx",
    ".jsx",
    ".py",
    ".sh",
    ".css",
    ".html",
}

PATTERNS = [
    ("high", "macos-user-path", re.compile(r"/Users/[A-Za-z0-9._-]+")),
    ("medium", "linux-home-path", re.compile(r"/home/[A-Za-z0-9._-]+")),
    ("high", "windows-user-path", re.compile(r"[A-Za-z]:\\\\Users\\\\[^\\\\\s]+")),
    (
        "medium",
        "email-address",
        re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b"),
    ),
    ("high", "openai-style-key", re.compile(r"\bsk-[A-Za-z0-9_-]{20,}\b")),
    ("high", "github-token", re.compile(r"\bgh[pousr]_[A-Za-z0-9_]{20,}\b")),
    (
        "high",
        "secret-assignment",
        re.compile(
            r"(?i)\b(api[_-]?key|access[_-]?token|auth[_-]?token|secret|password)"
            r"\b\s*[:=]\s*['\"]?[^'\"\s<>]{8,}"
        ),
    ),
    ("high", "private-key-block", re.compile(r"BEGIN [A-Z ]*PRIVATE KEY")),
]

SEVERITY_RANK = {"low": 1, "medium": 2, "high": 3}


def iter_files(paths: list[Path]) -> list[Path]:
    files: list[Path] = []
    for path in paths:
        if not path.exists():
            continue
        if path.is_file():
            files.append(path)
            continue
        for root, dirs, names in os.walk(path):
            dirs[:] = [name for name in dirs if name not in SKIP_DIRS]
            for name in names:
                candidate = Path(root) / name
                if candidate.name in SKIP_FILES:
                    continue
                if candidate.suffix.lower() in TEXT_EXTENSIONS:
                    files.append(candidate)
    return files


def scan_file(path: Path) -> list[tuple[str, str, int, str]]:
    try:
        text = path.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        return []

    findings: list[tuple[str, str, int, str]] = []
    for line_no, line in enumerate(text.splitlines(), start=1):
        for severity, label, pattern in PATTERNS:
            if pattern.search(line):
                excerpt = line.strip()
                if len(excerpt) > 140:
                    excerpt = excerpt[:137] + "..."
                findings.append((severity, label, line_no, excerpt))
    return findings


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("paths", nargs="+", help="Files or directories to scan")
    parser.add_argument(
        "--fail-on",
        choices=["low", "medium", "high"],
        default="high",
        help="Return non-zero when findings at this severity or higher exist",
    )
    args = parser.parse_args()

    paths = [Path(item) for item in args.paths]
    findings: list[tuple[Path, str, str, int, str]] = []

    for path in iter_files(paths):
        for severity, label, line_no, excerpt in scan_file(path):
            findings.append((path, severity, label, line_no, excerpt))

    if not findings:
        print("No privacy findings detected.")
        return 0

    threshold = SEVERITY_RANK[args.fail_on]
    should_fail = False

    for path, severity, label, line_no, excerpt in findings:
        print(f"{severity.upper()} {path}:{line_no} [{label}] {excerpt}")
        if SEVERITY_RANK[severity] >= threshold:
            should_fail = True

    return 1 if should_fail else 0


if __name__ == "__main__":
    sys.exit(main())
