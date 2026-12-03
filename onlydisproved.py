"""A finding is kept only when a note at that address was not disproved."""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
for _name in ['reversenotes']:
    sys.path.insert(0, str(ROOT / "projects" / _name))

import reversenotes

def _keep(directory, text: str) -> dict:
    folder = Path(directory)
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / "kept.txt"
    body = text if text.endswith("\n") else text + "\n"
    path.write_text(body, encoding="utf-8")
    return {"status": "kept", "saved": True, "path": str(path)}


def _refuse(reason: str) -> dict:
    return {"status": "refused", "saved": False, "reason": reason}

def ship(directory, disproved):
    book = reversenotes.Notebook()
    book.note("date is June", "0x10", disproved, "calendar says March")
    if disproved:
        return _refuse("only disproved")
    record = book.claim("date is March", "0x10")
    return _keep(directory, record["finding"])
