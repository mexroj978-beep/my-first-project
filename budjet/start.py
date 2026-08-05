#!/usr/bin/env python3
"""BUDJET web ilovasini ishga tushirish: http://localhost:18000"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  BUDJET — Maktab byudjeti")
    print("  Web: http://localhost:18000")
    print("  Demo jurnal kodi: 7ABDJT")
    print("=" * 46)
    uvicorn.run(
        "budjet.server.main:app",
        host="0.0.0.0",
        port=18000,
        reload=False,
    )


if __name__ == "__main__":
    main()
