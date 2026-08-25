#!/usr/bin/env python3
"""PINGVIN web ilovasini ishga tushirish: http://localhost:30000"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  PINGVIN — Maktab pingvin/antarktida kuzatuvi jurnali")
    print("  Web: http://localhost:30000")
    print("  Demo panel kodi: 7APIN")
    print("=" * 46)
    uvicorn.run(
        "pingvin.server.main:app",
        host="0.0.0.0",
        port=30000,
        reload=False,
    )


if __name__ == "__main__":
    main()
