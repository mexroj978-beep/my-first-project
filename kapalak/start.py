#!/usr/bin/env python3
"""KAPALAK web ilovasini ishga tushirish: http://localhost:27200"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  KAPALAK — Maktab kapalak kuzatuvi jurnali")
    print("  Web: http://localhost:27200")
    print("  Demo panel kodi: 7AKAP")
    print("=" * 46)
    uvicorn.run(
        "kapalak.server.main:app",
        host="0.0.0.0",
        port=27200,
        reload=False,
    )


if __name__ == "__main__":
    main()
