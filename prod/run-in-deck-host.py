#!/usr/bin/env python3
"""Eddy's Encoder -> Deck Host.

Starts this ROM's local server inside a Deck Host window (the window runtime
that ships with ROM DECK, rom-deck-surface) and stops the server when the
window closes.

Finding the Deck Host (first match wins):
  1. the EDDIE_DECK_HOST environment variable (full path to deck_host.py)
  2. this ROM dropped into ROM DECK's roms/ folder:  <ROM DECK>/shell/deck_host.py
  3. this ROM cloned next to ROM DECK:  ../rom-deck-surface/shell/deck_host.py

Without the Deck Host, run the standalone browser launcher instead:
  python run-standalone.py   then open http://127.0.0.1:43145/
"""

from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

sys.dont_write_bytecode = True

PROD = Path(__file__).resolve().parent
ROM = PROD.parent
BOX_SYS = PROD / "box_sys"

PORT = os.environ.get("EDDIE_PORT", "43145")
URL = f"http://127.0.0.1:{PORT}/"
HEALTH = f"http://127.0.0.1:{PORT}/api/health"


def _ancestors(path: Path, depth: int = 4) -> list[Path]:
    out = [path]
    for _ in range(depth):
        if out[-1].parent == out[-1]:
            break
        out.append(out[-1].parent)
    return out


def find_deck_host() -> Path | None:
    env = os.environ.get("EDDIE_DECK_HOST", "").strip()
    if env:
        p = Path(env).expanduser()
        return p if p.is_file() else None
    candidates: list[Path] = []
    for base in _ancestors(ROM):
        candidates.append(base / "shell" / "deck_host.py")
        for name in ("rom-deck-surface", "ROM_DECK"):
            candidates.append(base / name / "shell" / "deck_host.py")
    for c in candidates:
        if c.is_file():
            return c
    return None


def main() -> int:
    if not (BOX_SYS / "server.py").is_file():
        print("server missing", file=sys.stderr)
        return 1
    deck_host = find_deck_host()
    if deck_host is None:
        env = os.environ.get("EDDIE_DECK_HOST", "").strip()
        if env:
            print(f"Eddy's Encoder: EDDIE_DECK_HOST is set but deck_host.py was not found at: {env}", file=sys.stderr)
        else:
            print(
                "Eddy's Encoder could not find the Deck Host window runtime (shell/deck_host.py)\n"
                "from ROM DECK (rom-deck-surface).\n"
                "Put this folder inside ROM DECK's roms/ folder, or clone ROM DECK next to it,\n"
                "or set EDDIE_DECK_HOST to the full path of ROM DECK's shell/deck_host.py.\n"
                "To run without the Deck Host, use the standalone browser mode:\n"
                "  python run-standalone.py   then open http://127.0.0.1:43145/\n"
                "ROM DECK: https://github.com/meandgrok/rom-deck-surface",
                file=sys.stderr,
            )
        return 1

    # Toy size: companion-ish desk, not an office
    profile = os.environ.get("DECK_HOST_PROFILE", "desk").strip() or "desk"
    width = os.environ.get("EDDIE_WIDTH", "800")
    height = os.environ.get("EDDIE_HEIGHT", "600")
    cmd = [
        sys.executable,
        str(deck_host),
        "--title",
        "Eddy's Encoder",
        "--profile",
        profile,
        "--width",
        str(width),
        "--height",
        str(height),
        "--url",
        URL,
        "--health",
        HEALTH,
        "--health-timeout",
        "20",
        "--spawn",
        f'"{sys.executable}" server.py',
        "--spawn-cwd",
        str(BOX_SYS),
    ]
    env = dict(os.environ)
    env["PYTHONDONTWRITEBYTECODE"] = "1"
    print("Eddy's Encoder - CO.TOY-004-EEE - Deck Host")
    print(f"  url: {URL}  size: {width}x{height}  profile: {profile}")
    print(f"  host: {deck_host}")
    return subprocess.call(cmd, env=env)


if __name__ == "__main__":
    raise SystemExit(main())
