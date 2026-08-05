#!/usr/bin/env python3
"""OSHXONA web ilovasini ishga tushirish: http://localhost:16300"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  OSHXONA — Maktab oshxonasi menyusi")
    print("  Web: http://localhost:16300")
    print("  Demo oshxona kodi: 7AOSHX")
    print("=" * 46)
    uvicorn.run(
        "oshxona.server.main:app",
        host="0.0.0.0",
        port=16300,
        reload=False,
    )


if __name__ == "__main__":
    main()
