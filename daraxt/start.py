#!/usr/bin/env python3
"""DARAXT web ilovasini ishga tushirish: http://localhost:31500"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  DARAXT — Maktab daraxt / daraxtlar jurnali")
    print("  Web: http://localhost:31500")
    print("  Demo panel kodi: 7ADRX")
    print("=" * 46)
    uvicorn.run(
        "daraxt.server.main:app",
        host="0.0.0.0",
        port=31500,
        reload=False,
    )


if __name__ == "__main__":
    main()
