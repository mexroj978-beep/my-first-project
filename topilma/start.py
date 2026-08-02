#!/usr/bin/env python3
"""TOPILMA web ilovasini ishga tushirish: http://localhost:9400"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  TOPILMA — Maktab topilmalar byurosi")
    print("  Web: http://localhost:9400")
    print("  Demo byuro kodi: 7ATOPL")
    print("=" * 46)
    uvicorn.run(
        "topilma.server.main:app",
        host="0.0.0.0",
        port=9400,
        reload=False,
    )


if __name__ == "__main__":
    main()
