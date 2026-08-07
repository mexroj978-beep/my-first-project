#!/usr/bin/env python3
"""ETIKA web ilovasini ishga tushirish: http://localhost:22100"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  ETIKA — Raqamli etika paneli")
    print("  Web: http://localhost:22100")
    print("  Demo panel kodi: 7AETIK")
    print("=" * 46)
    uvicorn.run(
        "etika.server.main:app",
        host="0.0.0.0",
        port=22100,
        reload=False,
    )


if __name__ == "__main__":
    main()
