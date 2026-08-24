#!/usr/bin/env python3
"""BORI web ilovasini ishga tushirish: http://localhost:28000"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  BORI — Maktab bo‘ri kuzatuvi jurnali")
    print("  Web: http://localhost:28000")
    print("  Demo panel kodi: 7ABOR")
    print("=" * 46)
    uvicorn.run(
        "bori.server.main:app",
        host="0.0.0.0",
        port=28000,
        reload=False,
    )


if __name__ == "__main__":
    main()
