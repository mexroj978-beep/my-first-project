#!/usr/bin/env python3
"""ADAPTATSIYA web ilovasini ishga tushirish: http://localhost:20900"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  ADAPTATSIYA — Yangi o‘quvchi moslashuvi")
    print("  Web: http://localhost:20900")
    print("  Demo panel kodi: 7AADPT")
    print("=" * 46)
    uvicorn.run(
        "adaptatsiya.server.main:app",
        host="0.0.0.0",
        port=20900,
        reload=False,
    )


if __name__ == "__main__":
    main()
