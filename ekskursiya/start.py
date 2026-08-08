#!/usr/bin/env python3
"""EKSKURSIYA web ilovasini ishga tushirish: http://localhost:24600"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  EKSKURSIYA — Maktab ekskursiyasi paneli")
    print("  Web: http://localhost:24600")
    print("  Demo panel kodi: 7AEKSK")
    print("=" * 46)
    uvicorn.run(
        "ekskursiya.server.main:app",
        host="0.0.0.0",
        port=24600,
        reload=False,
    )


if __name__ == "__main__":
    main()
