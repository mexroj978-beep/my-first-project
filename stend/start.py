#!/usr/bin/env python3
"""STEND web ilovasini ishga tushirish: http://localhost:25900"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  STEND — Maktab stend / ko‘rgazma paneli")
    print("  Web: http://localhost:25900")
    print("  Demo panel kodi: 7ASTE")
    print("=" * 46)
    uvicorn.run(
        "stend.server.main:app",
        host="0.0.0.0",
        port=25900,
        reload=False,
    )


if __name__ == "__main__":
    main()
