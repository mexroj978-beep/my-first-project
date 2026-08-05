#!/usr/bin/env python3
"""JADVAL web ilovasini ishga tushirish: http://localhost:17100"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  JADVAL — Maktab dars jadvali")
    print("  Web: http://localhost:17100")
    print("  Demo jadval kodi: 7AJDVL")
    print("=" * 46)
    uvicorn.run(
        "jadval.server.main:app",
        host="0.0.0.0",
        port=17100,
        reload=False,
    )


if __name__ == "__main__":
    main()
