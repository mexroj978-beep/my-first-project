#!/usr/bin/env python3
"""MISSIYA web ilovasini ishga tushirish: http://localhost:34600"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 50)
    print("  MISSIYA — Maktab kosmik missiya mashg‘uloti jurnali")
    print("  Web: http://localhost:34600")
    print("  Demo panel kodi: 7AMIS")
    print("=" * 50)
    uvicorn.run(
        "missiya.server.main:app",
        host="0.0.0.0",
        port=34600,
        reload=False,
    )


if __name__ == "__main__":
    main()
