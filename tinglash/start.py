#!/usr/bin/env python3
"""TINGLASH web ilovasini ishga tushirish: http://localhost:21700"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  TINGLASH — Tinglash ko‘nikmalari paneli")
    print("  Web: http://localhost:21700")
    print("  Demo panel kodi: 7ATING")
    print("=" * 46)
    uvicorn.run(
        "tinglash.server.main:app",
        host="0.0.0.0",
        port=21700,
        reload=False,
    )


if __name__ == "__main__":
    main()
