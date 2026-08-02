#!/usr/bin/env python3
"""MASLAHAT web ilovasini ishga tushirish: http://localhost:10200"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  MASLAHAT — Maktab psixolog maslahatlari")
    print("  Web: http://localhost:10200")
    print("  Demo idora kodi: 7AMSLT")
    print("=" * 46)
    uvicorn.run(
        "maslahat.server.main:app",
        host="0.0.0.0",
        port=10200,
        reload=False,
    )


if __name__ == "__main__":
    main()
