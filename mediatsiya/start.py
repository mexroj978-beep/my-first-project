#!/usr/bin/env python3
"""MEDIATSIYA web ilovasini ishga tushirish: http://localhost:23200"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  MEDIATSIYA — Sinf mediatsiya paneli")
    print("  Web: http://localhost:23200")
    print("  Demo panel kodi: 7AMEDI")
    print("=" * 46)
    uvicorn.run(
        "mediatsiya.server.main:app",
        host="0.0.0.0",
        port=23200,
        reload=False,
    )


if __name__ == "__main__":
    main()
