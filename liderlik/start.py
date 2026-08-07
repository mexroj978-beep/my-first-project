#!/usr/bin/env python3
"""LIDERLIK web ilovasini ishga tushirish: http://localhost:23300"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  LIDERLIK — O‘quvchi liderlik paneli")
    print("  Web: http://localhost:23300")
    print("  Demo panel kodi: 7ALIDR")
    print("=" * 46)
    uvicorn.run(
        "liderlik.server.main:app",
        host="0.0.0.0",
        port=23300,
        reload=False,
    )


if __name__ == "__main__":
    main()
