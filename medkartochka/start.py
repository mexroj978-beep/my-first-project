#!/usr/bin/env python3
"""MEDKARTOCHKA web ilovasini ishga tushirish: http://localhost:20500"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  MEDKARTOCHKA — O‘quvchi tibbiy kartochkalari")
    print("  Web: http://localhost:20500")
    print("  Demo daftar kodi: 7AMEDK")
    print("=" * 46)
    uvicorn.run(
        "medkartochka.server.main:app",
        host="0.0.0.0",
        port=20500,
        reload=False,
    )


if __name__ == "__main__":
    main()
