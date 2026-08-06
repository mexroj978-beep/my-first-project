#!/usr/bin/env python3
"""METODBIR web ilovasini ishga tushirish: http://localhost:20000"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  METODBIR — Maktab metodbirlashma")
    print("  Web: http://localhost:20000")
    print("  Demo panel kodi: 7AMETD")
    print("=" * 46)
    uvicorn.run(
        "metodbir.server.main:app",
        host="0.0.0.0",
        port=20000,
        reload=False,
    )


if __name__ == "__main__":
    main()
