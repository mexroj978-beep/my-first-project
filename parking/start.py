#!/usr/bin/env python3
"""PARKING web ilovasini ishga tushirish: http://localhost:16500"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  PARKING — Maktab avtoturargoh")
    print("  Web: http://localhost:16500")
    print("  Demo punkt kodi: 7APARK")
    print("=" * 46)
    uvicorn.run(
        "parking.server.main:app",
        host="0.0.0.0",
        port=16500,
        reload=False,
    )


if __name__ == "__main__":
    main()
