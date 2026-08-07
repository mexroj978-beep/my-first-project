#!/usr/bin/env python3
"""ISTEDOD web ilovasini ishga tushirish: http://localhost:21400"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  ISTEDOD — O‘quvchi istedod paneli")
    print("  Web: http://localhost:21400")
    print("  Demo panel kodi: 7AISTE")
    print("=" * 46)
    uvicorn.run(
        "istedod.server.main:app",
        host="0.0.0.0",
        port=21400,
        reload=False,
    )


if __name__ == "__main__":
    main()
