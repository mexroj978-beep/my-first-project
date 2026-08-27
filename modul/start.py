#!/usr/bin/env python3
"""MODUL web ilovasini ishga tushirish: http://localhost:34400"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 50)
    print("  MODUL — Maktab kosmik modul mashg‘uloti jurnali")
    print("  Web: http://localhost:34400")
    print("  Demo panel kodi: 7AMOD")
    print("=" * 50)
    uvicorn.run(
        "modul.server.main:app",
        host="0.0.0.0",
        port=34400,
        reload=False,
    )


if __name__ == "__main__":
    main()
