#!/usr/bin/env python3
"""ORBITA web ilovasini ishga tushirish: http://localhost:34000"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 50)
    print("  ORBITA — Maktab orbital mexanika jurnali")
    print("  Web: http://localhost:34000")
    print("  Demo panel kodi: 7AORB")
    print("=" * 50)
    uvicorn.run(
        "orbita.server.main:app",
        host="0.0.0.0",
        port=34000,
        reload=False,
    )


if __name__ == "__main__":
    main()
