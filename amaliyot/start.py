#!/usr/bin/env python3
"""AMALIYOT web ilovasini ishga tushirish: http://localhost:24400"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  AMALIYOT — O‘quv amaliyoti paneli")
    print("  Web: http://localhost:24400")
    print("  Demo panel kodi: 7AAMAL")
    print("=" * 46)
    uvicorn.run(
        "amaliyot.server.main:app",
        host="0.0.0.0",
        port=24400,
        reload=False,
    )


if __name__ == "__main__":
    main()
