#!/usr/bin/env python3
"""SUPERNOVA web ilovasini ishga tushirish: http://localhost:32900"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  SUPERNOVA — Maktab supernova kuzatuvi jurnali")
    print("  Web: http://localhost:32900")
    print("  Demo panel kodi: 7ASUP")
    print("=" * 46)
    uvicorn.run(
        "supernova.server.main:app",
        host="0.0.0.0",
        port=32900,
        reload=False,
    )


if __name__ == "__main__":
    main()
