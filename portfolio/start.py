#!/usr/bin/env python3
"""PORTFOLIO web ilovasini ishga tushirish: http://localhost:18400"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  PORTFOLIO — O‘quvchi portfolio")
    print("  Web: http://localhost:18400")
    print("  Demo jurnal kodi: 7APORT")
    print("=" * 46)
    uvicorn.run(
        "portfolio.server.main:app",
        host="0.0.0.0",
        port=18400,
        reload=False,
    )


if __name__ == "__main__":
    main()
