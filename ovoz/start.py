#!/usr/bin/env python3
"""OVOZ web ilovasini ishga tushirish: http://localhost:12200"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  OVOZ — Maktab ovoz berish")
    print("  Web: http://localhost:12200")
    print("  Demo idora kodi: 7AOVOZ")
    print("=" * 46)
    uvicorn.run(
        "ovoz.server.main:app",
        host="0.0.0.0",
        port=12200,
        reload=False,
    )


if __name__ == "__main__":
    main()
