#!/usr/bin/env python3
"""SHAXMAT web ilovasini ishga tushirish: http://localhost:13500"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  SHAXMAT — Maktab shaxmati")
    print("  Web: http://localhost:13500")
    print("  Demo idora kodi: 7ASHXM")
    print("=" * 46)
    uvicorn.run(
        "shaxmat.server.main:app",
        host="0.0.0.0",
        port=13500,
        reload=False,
    )


if __name__ == "__main__":
    main()
