#!/usr/bin/env python3
"""NAVBAT web ilovasini ishga tushirish: http://localhost:9800"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  NAVBAT — Maktab navbatchiligi")
    print("  Web: http://localhost:9800")
    print("  Demo idora kodi: 7ANAVB")
    print("=" * 46)
    uvicorn.run(
        "navbat.server.main:app",
        host="0.0.0.0",
        port=9800,
        reload=False,
    )


if __name__ == "__main__":
    main()
