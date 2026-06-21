#!/usr/bin/env python3
"""Validate local viral microgame factory outputs."""

from __future__ import annotations

import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
GAMES = ROOT / "games"
NETWORK_PATTERNS = [
    re.compile(r"https?://", re.I),
    re.compile(r"//cdn\\.", re.I),
    re.compile(r"src=[\"']\\s*//", re.I),
    re.compile(r"href=[\"']\\s*//", re.I),
]


def contains_any(text: str, words: list[str]) -> bool:
    lower = text.lower()
    return any(word in lower for word in words)


def validate_game(game_dir: Path) -> list[str]:
    errors: list[str] = []
    index = game_dir / "index.html"
    readme = game_dir / "README.md"
    if not index.exists():
        errors.append(f"{game_dir.name}: missing index.html")
        return errors
    if not readme.exists():
        errors.append(f"{game_dir.name}: missing README.md")
    else:
        readme_text = readme.read_text(encoding="utf-8").lower()
        if "controls" not in readme_text:
            errors.append(f"{game_dir.name}: README missing controls section")
        if "design rationale" not in readme_text:
            errors.append(f"{game_dir.name}: README missing design rationale")

    html = index.read_text(encoding="utf-8")
    lower = html.lower()
    if "<html" not in lower or "<body" not in lower:
        errors.append(f"{game_dir.name}: index.html does not look like HTML")
    if "<style" not in lower:
        errors.append(f"{game_dir.name}: missing inline CSS")
    if "<script" not in lower:
        errors.append(f"{game_dir.name}: missing inline JS")
    if "<button" not in lower:
        errors.append(f"{game_dir.name}: missing interactive button")
    if "addeventlistener" not in lower:
        errors.append(f"{game_dir.name}: missing event listener")
    if not contains_any(html, ["instruction", "how to", "rule", "click", "tap", "controls"]):
        errors.append(f"{game_dir.name}: missing visible instructions")
    if not contains_any(html, ["score", "progress", "round", "streak", "lives", "shield", "timer", "time"]):
        errors.append(f"{game_dir.name}: missing score/progress language")
    if not contains_any(html, ["restart", "start", "again", "game over", "complete", "ended"]):
        errors.append(f"{game_dir.name}: missing start/restart or end-state language")
    for pattern in NETWORK_PATTERNS:
        if pattern.search(html):
            errors.append(f"{game_dir.name}: external network reference detected")
            break
    return errors


def main() -> int:
    errors: list[str] = []
    if not GAMES.exists():
        errors.append("missing games/ directory")
    game_dirs = sorted(path for path in GAMES.iterdir() if path.is_dir()) if GAMES.exists() else []
    if len(game_dirs) < 3:
        errors.append(f"expected at least 3 game folders, found {len(game_dirs)}")
    for game_dir in game_dirs:
        errors.extend(validate_game(game_dir))

    if errors:
        print("VALIDATION FAILED")
        for error in errors:
            print(f"- {error}")
        return 1
    print(f"VALIDATION PASSED: {len(game_dirs)} games checked")
    return 0


if __name__ == "__main__":
    sys.exit(main())
