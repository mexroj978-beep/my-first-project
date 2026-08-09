#!/usr/bin/env python3
"""ORINBOSAR web ilovasini ishga tushirish: http://localhost:26300"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  ORINBOSAR — Maktab dars o‘rinbosarligi")
    print("  Web: http://localhost:26300")
    print("  Demo panel kodi: 7AORI")
    print("=" * 46)
    uvicorn.run(
        "orinbosar.server.main:app",
        host="0.0.0.0",
        port=26300,
        reload=False,
    )


if __name__ == "__main__":
    main()
