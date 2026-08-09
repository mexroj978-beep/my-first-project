#!/usr/bin/env python3
"""QUSH web ilovasini ishga tushirish: http://localhost:27100"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  QUSH — Maktab qush kuzatuvi jurnali")
    print("  Web: http://localhost:27100")
    print("  Demo panel kodi: 7AQUSH")
    print("=" * 46)
    uvicorn.run(
        "qush.server.main:app",
        host="0.0.0.0",
        port=27100,
        reload=False,
    )


if __name__ == "__main__":
    main()
