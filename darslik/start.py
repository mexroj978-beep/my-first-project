#!/usr/bin/env python3
"""DARSLIK web ilovasini ishga tushirish: http://localhost:10900"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  DARSLIK — Maktab darsliklari")
    print("  Web: http://localhost:10900")
    print("  Demo idora kodi: 7ADRSK")
    print("=" * 46)
    uvicorn.run(
        "darslik.server.main:app",
        host="0.0.0.0",
        port=10900,
        reload=False,
    )


if __name__ == "__main__":
    main()
