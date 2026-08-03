#!/usr/bin/env python3
"""LOYIHA web ilovasini ishga tushirish: http://localhost:12600"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  LOYIHA — Maktab o‘quv loyihalari")
    print("  Web: http://localhost:12600")
    print("  Demo idora kodi: 7ALYHA")
    print("=" * 46)
    uvicorn.run(
        "loyiha.server.main:app",
        host="0.0.0.0",
        port=12600,
        reload=False,
    )


if __name__ == "__main__":
    main()
