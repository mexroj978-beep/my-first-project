#!/usr/bin/env python3
"""DEBAT web ilovasini ishga tushirish: http://localhost:15000"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  DEBAT — Maktab debat to‘garagi")
    print("  Web: http://localhost:15000")
    print("  Demo idora kodi: 7ADEBT")
    print("=" * 46)
    uvicorn.run(
        "debat.server.main:app",
        host="0.0.0.0",
        port=15000,
        reload=False,
    )


if __name__ == "__main__":
    main()
