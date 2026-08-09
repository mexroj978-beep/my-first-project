#!/usr/bin/env python3
"""ORGIMCHAK web ilovasini ishga tushirish: http://localhost:27400"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  ORGIMCHAK — Maktab o‘rgimchak kuzatuvi jurnali")
    print("  Web: http://localhost:27400")
    print("  Demo panel kodi: 7AORG")
    print("=" * 46)
    uvicorn.run(
        "orgimchak.server.main:app",
        host="0.0.0.0",
        port=27400,
        reload=False,
    )


if __name__ == "__main__":
    main()
