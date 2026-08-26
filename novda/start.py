#!/usr/bin/env python3
"""NOVDA web ilovasini ishga tushirish: http://localhost:31700"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  NOVDA — Maktab novda / o‘sish jurnali")
    print("  Web: http://localhost:31700")
    print("  Demo panel kodi: 7ANVD")
    print("=" * 46)
    uvicorn.run(
        "novda.server.main:app",
        host="0.0.0.0",
        port=31700,
        reload=False,
    )


if __name__ == "__main__":
    main()
