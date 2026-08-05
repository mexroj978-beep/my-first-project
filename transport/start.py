#!/usr/bin/env python3
"""TRANSPORT web ilovasini ishga tushirish: http://localhost:17000"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  TRANSPORT — Maktab transporti")
    print("  Web: http://localhost:17000")
    print("  Demo park kodi: 7ATRSP")
    print("=" * 46)
    uvicorn.run(
        "transport.server.main:app",
        host="0.0.0.0",
        port=17000,
        reload=False,
    )


if __name__ == "__main__":
    main()
