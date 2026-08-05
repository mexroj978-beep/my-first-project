#!/usr/bin/env python3
"""KENGASH web ilovasini ishga tushirish: http://localhost:16700"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  KENGASH — Maktab kengashi majlislari")
    print("  Web: http://localhost:16700")
    print("  Demo idora kodi: 7AKNGS")
    print("=" * 46)
    uvicorn.run(
        "kengash.server.main:app",
        host="0.0.0.0",
        port=16700,
        reload=False,
    )


if __name__ == "__main__":
    main()
