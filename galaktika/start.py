#!/usr/bin/env python3
"""GALAKTIKA web ilovasini ishga tushirish: http://localhost:32700"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  GALAKTIKA — Maktab galaktika kuzatuvi jurnali")
    print("  Web: http://localhost:32700")
    print("  Demo panel kodi: 7AGAL")
    print("=" * 46)
    uvicorn.run(
        "galaktika.server.main:app",
        host="0.0.0.0",
        port=32700,
        reload=False,
    )


if __name__ == "__main__":
    main()
