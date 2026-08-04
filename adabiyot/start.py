#!/usr/bin/env python3
"""ADABIYOT web ilovasini ishga tushirish: http://localhost:13900"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  ADABIYOT — Maktab adabiyoti")
    print("  Web: http://localhost:13900")
    print("  Demo idora kodi: 7AADAB")
    print("=" * 46)
    uvicorn.run(
        "adabiyot.server.main:app",
        host="0.0.0.0",
        port=13900,
        reload=False,
    )


if __name__ == "__main__":
    main()
