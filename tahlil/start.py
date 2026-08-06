#!/usr/bin/env python3
"""TAHLIL web ilovasini ishga tushirish: http://localhost:19800"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  TAHLIL — Maktab dars tahlili")
    print("  Web: http://localhost:19800")
    print("  Demo panel kodi: 7ATAHL")
    print("=" * 46)
    uvicorn.run(
        "tahlil.server.main:app",
        host="0.0.0.0",
        port=19800,
        reload=False,
    )


if __name__ == "__main__":
    main()
