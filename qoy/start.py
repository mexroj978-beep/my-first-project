#!/usr/bin/env python3
"""QOY web ilovasini ishga tushirish: http://localhost:28600"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  QOY — Maktab qo‘y/jun kuzatuvi jurnali")
    print("  Web: http://localhost:28600")
    print("  Demo panel kodi: 7AQOY")
    print("=" * 46)
    uvicorn.run(
        "qoy.server.main:app",
        host="0.0.0.0",
        port=28600,
        reload=False,
    )


if __name__ == "__main__":
    main()
