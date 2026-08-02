#!/usr/bin/env python3
"""SHIFO web ilovasini ishga tushirish: http://localhost:9700"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  SHIFO — Maktab tibbiy punkti")
    print("  Web: http://localhost:9700")
    print("  Demo idora kodi: 7ASHFO")
    print("=" * 46)
    uvicorn.run(
        "shifo.server.main:app",
        host="0.0.0.0",
        port=9700,
        reload=False,
    )


if __name__ == "__main__":
    main()
