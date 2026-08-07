#!/usr/bin/env python3
"""MALUMOT web ilovasini ishga tushirish: http://localhost:22400"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  MALUMOT — Ma'lumot savodxonligi paneli")
    print("  Web: http://localhost:22400")
    print("  Demo panel kodi: 7AMALU")
    print("=" * 46)
    uvicorn.run(
        "malumot.server.main:app",
        host="0.0.0.0",
        port=22400,
        reload=False,
    )


if __name__ == "__main__":
    main()
