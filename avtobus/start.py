#!/usr/bin/env python3
"""AVTOBUS web ilovasini ishga tushirish: http://localhost:9100"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 42)
    print("  AVTOBUS — Maktab avtobuslari")
    print("  Web: http://localhost:9100")
    print("  Demo marshrut kodi: 7AAVTO")
    print("=" * 42)
    uvicorn.run("avtobus.server.main:app", host="0.0.0.0", port=9100, reload=False)


if __name__ == "__main__":
    main()
