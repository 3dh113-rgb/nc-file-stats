#!/usr/bin/env python3
"""Summarize a generic NC / G-code text file (text stats only, not cycle time)."""

from __future__ import annotations

import argparse
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path
from typing import List, Set


# Word patterns: case-insensitive. Treat G0/G00 and G1/G01 as rapid/linear motion.
COMMENT_PAREN = re.compile(r"\([^)]*\)")
COMMENT_SEMI = re.compile(r";.*$")
T_WORD = re.compile(r"\bT0*(\d+)\b", re.IGNORECASE)
G0_WORD = re.compile(r"\bG0*0\b", re.IGNORECASE)
G1_WORD = re.compile(r"\bG0*1\b", re.IGNORECASE)


@dataclass
class NcStats:
    path: str
    line_count: int = 0
    non_empty_lines: int = 0
    comment_lines: int = 0
    tool_numbers: Set[int] = field(default_factory=set)
    g0_count: int = 0
    g1_count: int = 0


def strip_comments(line: str) -> str:
    """Remove (...) and ;... comments; return remaining code text."""
    no_paren = COMMENT_PAREN.sub(" ", line)
    no_semi = COMMENT_SEMI.sub(" ", no_paren)
    return no_semi


def is_comment_only_line(line: str) -> bool:
    stripped = line.strip()
    if not stripped:
        return False
    # Entire line is a ; comment
    if stripped.startswith(";"):
        return True
    # Entire line is one or more (...) comments (and whitespace)
    without = COMMENT_PAREN.sub("", stripped).strip()
    return without == "" and "(" in stripped


def analyze_text(text: str, path_label: str = "<stdin>") -> NcStats:
    stats = NcStats(path=path_label)
    for raw in text.splitlines():
        stats.line_count += 1
        if raw.strip():
            stats.non_empty_lines += 1
        if is_comment_only_line(raw):
            stats.comment_lines += 1
        code = strip_comments(raw)
        for m in T_WORD.finditer(code):
            stats.tool_numbers.add(int(m.group(1)))
        stats.g0_count += len(G0_WORD.findall(code))
        stats.g1_count += len(G1_WORD.findall(code))
    return stats


def analyze_file(path: Path) -> NcStats:
    text = path.read_text(encoding="utf-8", errors="replace")
    return analyze_text(text, str(path))


def format_report(stats: NcStats) -> str:
    tools = sorted(stats.tool_numbers)
    tool_str = ", ".join(str(t) for t in tools) if tools else "(none)"
    lines = [
        f"file: {stats.path}",
        f"line_count: {stats.line_count}",
        f"non_empty_lines: {stats.non_empty_lines}",
        f"comment_lines: {stats.comment_lines}",
        f"unique_T_tools: {len(tools)} -> {tool_str}",
        f"G0_or_G00_count: {stats.g0_count}",
        f"G1_or_G01_count: {stats.g1_count}",
        "note: text summary only — not a cycle-time or machining-time estimate",
    ]
    return "\n".join(lines)


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog="nc-file-stats",
        description=(
            "Summarize NC/G-code text: lines, comments, T-words, G0/G1 counts. "
            "Not a cycle-time estimator."
        ),
    )
    p.add_argument(
        "path",
        nargs="?",
        help="Path to NC/G-code file (omit to read stdin)",
    )
    return p


def main(argv: List[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    try:
        if args.path:
            path = Path(args.path)
            if not path.is_file():
                print(f"error: not a file: {path}", file=sys.stderr)
                return 1
            stats = analyze_file(path)
        else:
            text = sys.stdin.read()
            stats = analyze_text(text, "<stdin>")
        print(format_report(stats))
    except OSError as e:
        print(f"error: {e}", file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
