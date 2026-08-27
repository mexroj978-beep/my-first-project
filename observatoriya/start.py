#!/usr/bin/env python3
"""OBSERVATORIYA web ilovasini ishga tushirish: http://localhost:33600"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 50)
    print("  OBSERVATORIYA — Maktab observatoriya sessiya jurnali")
    print("  Web: http://localhost:33600")
    print("  Demo panel kodi: 7AOBS")
    print("=" * 50)
    uvicorn.run(
        "observatoriya.server.main:app",
        host="0.0.0.0",
        port=33600,
        reload=False,
    )


if __name__ == "__main__":
    main()
