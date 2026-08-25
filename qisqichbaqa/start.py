#!/usr/bin/env python3
"""QISQICHBAQA web ilovasini ishga tushirish: http://localhost:30600"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  QISQICHBAQA — Maktab qisqichbaqa / qirg‘oq jurnali")
    print("  Web: http://localhost:30600")
    print("  Demo panel kodi: 7AQIS")
    print("=" * 46)
    uvicorn.run(
        "qisqichbaqa.server.main:app",
        host="0.0.0.0",
        port=30600,
        reload=False,
    )


if __name__ == "__main__":
    main()
