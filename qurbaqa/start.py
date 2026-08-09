#!/usr/bin/env python3
"""QURBAQA web ilovasini ishga tushirish: http://localhost:27500"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  QURBAQA — Maktab qurbaqa / amfibiya kuzatuvi jurnali")
    print("  Web: http://localhost:27500")
    print("  Demo panel kodi: 7AQBA")
    print("=" * 46)
    uvicorn.run(
        "qurbaqa.server.main:app",
        host="0.0.0.0",
        port=27500,
        reload=False,
    )


if __name__ == "__main__":
    main()
