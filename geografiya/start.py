#!/usr/bin/env python3
"""GEOGRAFIYA web ilovasini ishga tushirish: http://localhost:14300"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  GEOGRAFIYA — Maktab geografiya to‘garagi")
    print("  Web: http://localhost:14300")
    print("  Demo idora kodi: 7AGEOG")
    print("=" * 46)
    uvicorn.run(
        "geografiya.server.main:app",
        host="0.0.0.0",
        port=14300,
        reload=False,
    )


if __name__ == "__main__":
    main()
