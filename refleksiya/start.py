#!/usr/bin/env python3
"""REFLEKSIYA web ilovasini ishga tushirish: http://localhost:21300"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  REFLEKSIYA — Dars refleksiya paneli")
    print("  Web: http://localhost:21300")
    print("  Demo panel kodi: 7AREFL")
    print("=" * 46)
    uvicorn.run(
        "refleksiya.server.main:app",
        host="0.0.0.0",
        port=21300,
        reload=False,
    )


if __name__ == "__main__":
    main()
