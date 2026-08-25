#!/usr/bin/env python3
"""ZEBRA web ilovasini ishga tushirish: http://localhost:29600"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  ZEBRA — Maktab zebra/savanna kuzatuvi jurnali")
    print("  Web: http://localhost:29600")
    print("  Demo panel kodi: 7AZEB")
    print("=" * 46)
    uvicorn.run(
        "zebra.server.main:app",
        host="0.0.0.0",
        port=29600,
        reload=False,
    )


if __name__ == "__main__":
    main()
