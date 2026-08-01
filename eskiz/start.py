#!/usr/bin/env python3
"""ESKIZ web ilovasini ishga tushirish: http://localhost:8400"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 42)
    print("  ESKIZ — Dars jadvali")
    print("  Web: http://localhost:8400")
    print("  Demo sinf kodi: 7AESKZ")
    print("=" * 42)
    uvicorn.run("eskiz.server.main:app", host="0.0.0.0", port=8400, reload=False)


if __name__ == "__main__":
    main()
