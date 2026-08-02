#!/usr/bin/env python3
"""TAKVIM web ilovasini ishga tushirish: http://localhost:11100"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  TAKVIM — Maktab o‘quv taqvimi")
    print("  Web: http://localhost:11100")
    print("  Demo idora kodi: 7ATKVM")
    print("=" * 46)
    uvicorn.run(
        "takvim.server.main:app",
        host="0.0.0.0",
        port=11100,
        reload=False,
    )


if __name__ == "__main__":
    main()
