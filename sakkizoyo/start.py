#!/usr/bin/env python3
"""SAKKIZOYO web ilovasini ishga tushirish: http://localhost:30500"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  SAKKIZOYO — Maktab sakkizoyo / okean aql jurnali")
    print("  Web: http://localhost:30500")
    print("  Demo panel kodi: 7ASAK")
    print("=" * 46)
    uvicorn.run(
        "sakkizoyo.server.main:app",
        host="0.0.0.0",
        port=30500,
        reload=False,
    )


if __name__ == "__main__":
    main()
