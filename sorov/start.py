#!/usr/bin/env python3
"""SOROV web ilovasini ishga tushirish: http://localhost:11500"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  SOROV — Maktab so‘rovnomalari")
    print("  Web: http://localhost:11500")
    print("  Demo idora kodi: 7ASORV")
    print("=" * 46)
    uvicorn.run(
        "sorov.server.main:app",
        host="0.0.0.0",
        port=11500,
        reload=False,
    )


if __name__ == "__main__":
    main()
