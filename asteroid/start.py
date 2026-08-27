#!/usr/bin/env python3
"""ASTEROID web ilovasini ishga tushirish: http://localhost:33300"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  ASTEROID — Maktab asteroid kuzatuvi jurnali")
    print("  Web: http://localhost:33300")
    print("  Demo panel kodi: 7AAST")
    print("=" * 46)
    uvicorn.run(
        "asteroid.server.main:app",
        host="0.0.0.0",
        port=33300,
        reload=False,
    )


if __name__ == "__main__":
    main()
