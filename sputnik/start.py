#!/usr/bin/env python3
"""SPUTNIK web ilovasini ishga tushirish: http://localhost:33700"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 50)
    print("  SPUTNIK — Maktab sun'iy yo'ldosh kuzatuvi jurnali")
    print("  Web: http://localhost:33700")
    print("  Demo panel kodi: 7ASPU")
    print("=" * 50)
    uvicorn.run(
        "sputnik.server.main:app",
        host="0.0.0.0",
        port=33700,
        reload=False,
    )


if __name__ == "__main__":
    main()
