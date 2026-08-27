#!/usr/bin/env python3
"""KOSMODROM web ilovasini ishga tushirish: http://localhost:33900"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 50)
    print("  KOSMODROM — Maktab start maydoni jurnali")
    print("  Web: http://localhost:33900")
    print("  Demo panel kodi: 7AKMD")
    print("=" * 50)
    uvicorn.run(
        "kosmodrom.server.main:app",
        host="0.0.0.0",
        port=33900,
        reload=False,
    )


if __name__ == "__main__":
    main()
