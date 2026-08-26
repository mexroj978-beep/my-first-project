#!/usr/bin/env python3
"""ILDIZ web ilovasini ishga tushirish: http://localhost:31800"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  ILDIZ — Maktab ildiz / ildiz tizimi jurnali")
    print("  Web: http://localhost:31800")
    print("  Demo panel kodi: 7AILD")
    print("=" * 46)
    uvicorn.run(
        "ildiz.server.main:app",
        host="0.0.0.0",
        port=31800,
        reload=False,
    )


if __name__ == "__main__":
    main()
