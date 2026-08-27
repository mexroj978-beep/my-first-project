#!/usr/bin/env python3
"""METEORIT web ilovasini ishga tushirish: http://localhost:33400"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  METEORIT — Maktab meteorit o‘rganish jurnali")
    print("  Web: http://localhost:33400")
    print("  Demo panel kodi: 7AMET")
    print("=" * 46)
    uvicorn.run(
        "meteorit.server.main:app",
        host="0.0.0.0",
        port=33400,
        reload=False,
    )


if __name__ == "__main__":
    main()
