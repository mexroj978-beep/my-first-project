#!/usr/bin/env python3
"""EKRAN web ilovasini ishga tushirish: http://localhost:25600"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  EKRAN — Maktab axborot ekrani paneli")
    print("  Web: http://localhost:25600")
    print("  Demo panel kodi: 7AEKR")
    print("=" * 46)
    uvicorn.run(
        "ekran.server.main:app",
        host="0.0.0.0",
        port=25600,
        reload=False,
    )


if __name__ == "__main__":
    main()
