#!/usr/bin/env python3
"""KUTUBXONA web ilovasini ishga tushirish: http://localhost:15500"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  KUTUBXONA — Maktab kutubxonasi katalogi")
    print("  Web: http://localhost:15500")
    print("  Demo kutubxona kodi: 7AKUTB")
    print("=" * 46)
    uvicorn.run(
        "kutubxona.server.main:app",
        host="0.0.0.0",
        port=15500,
        reload=False,
    )


if __name__ == "__main__":
    main()
