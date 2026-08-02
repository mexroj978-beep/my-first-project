#!/usr/bin/env python3
"""ARIZA web ilovasini ishga tushirish: http://localhost:10800"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  ARIZA — Maktab arizalari")
    print("  Web: http://localhost:10800")
    print("  Demo idora kodi: 7ARIZA")
    print("=" * 46)
    uvicorn.run(
        "ariza.server.main:app",
        host="0.0.0.0",
        port=10800,
        reload=False,
    )


if __name__ == "__main__":
    main()
