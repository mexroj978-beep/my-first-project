#!/usr/bin/env python3
"""MUKOFOT web ilovasini ishga tushirish: http://localhost:10400"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  MUKOFOT — Maktab mukofotlari")
    print("  Web: http://localhost:10400")
    print("  Demo idora kodi: 7AMKFT")
    print("=" * 46)
    uvicorn.run(
        "mukofot.server.main:app",
        host="0.0.0.0",
        port=10400,
        reload=False,
    )


if __name__ == "__main__":
    main()
