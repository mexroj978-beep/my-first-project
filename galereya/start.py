#!/usr/bin/env python3
"""GALEREYA web ilovasini ishga tushirish: http://localhost:26000"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  GALEREYA — Maktab o‘quvchi ishlari galereyasi")
    print("  Web: http://localhost:26000")
    print("  Demo panel kodi: 7AGAL")
    print("=" * 46)
    uvicorn.run(
        "galereya.server.main:app",
        host="0.0.0.0",
        port=26000,
        reload=False,
    )


if __name__ == "__main__":
    main()
