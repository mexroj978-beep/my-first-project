#!/usr/bin/env python3
"""ALBOM web ilovasini ishga tushirish: http://localhost:12800"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  ALBOM — Maktab foto albomi")
    print("  Web: http://localhost:12800")
    print("  Demo idora kodi: 7AALBM")
    print("=" * 46)
    uvicorn.run(
        "albom.server.main:app",
        host="0.0.0.0",
        port=12800,
        reload=False,
    )


if __name__ == "__main__":
    main()
