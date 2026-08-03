#!/usr/bin/env python3
"""REYTING web ilovasini ishga tushirish: http://localhost:12400"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  REYTING — Maktab o‘quv reytingi")
    print("  Web: http://localhost:12400")
    print("  Demo idora kodi: 7ARYTG")
    print("=" * 46)
    uvicorn.run(
        "reyting.server.main:app",
        host="0.0.0.0",
        port=12400,
        reload=False,
    )


if __name__ == "__main__":
    main()
