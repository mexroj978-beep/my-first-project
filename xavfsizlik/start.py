#!/usr/bin/env python3
"""XAVFSIZLIK web ilovasini ishga tushirish: http://localhost:16000"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  XAVFSIZLIK — Maktab xavfsizlik punkti")
    print("  Web: http://localhost:16000")
    print("  Demo punkt kodi: 7AXAVF")
    print("=" * 46)
    uvicorn.run(
        "xavfsizlik.server.main:app",
        host="0.0.0.0",
        port=16000,
        reload=False,
    )


if __name__ == "__main__":
    main()
