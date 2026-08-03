#!/usr/bin/env python3
"""VIKTORINA web ilovasini ishga tushirish: http://localhost:12300"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  VIKTORINA — Maktab viktorinalari")
    print("  Web: http://localhost:12300")
    print("  Demo idora kodi: 7AVIKT")
    print("=" * 46)
    uvicorn.run(
        "viktorina.server.main:app",
        host="0.0.0.0",
        port=12300,
        reload=False,
    )


if __name__ == "__main__":
    main()
