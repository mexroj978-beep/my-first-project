#!/usr/bin/env python3
"""OMBOR web ilovasini ishga tushirish: http://localhost:12000"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  OMBOR — Maktab ombori")
    print("  Web: http://localhost:12000")
    print("  Demo idora kodi: 7AOMBR")
    print("=" * 46)
    uvicorn.run(
        "ombor.server.main:app",
        host="0.0.0.0",
        port=12000,
        reload=False,
    )


if __name__ == "__main__":
    main()
