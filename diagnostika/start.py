#!/usr/bin/env python3
"""DIAGNOSTIKA web ilovasini ishga tushirish: http://localhost:18300"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  DIAGNOSTIKA — Pedagogik diagnostika")
    print("  Web: http://localhost:18300")
    print("  Demo jurnal kodi: 7ADIAG")
    print("=" * 46)
    uvicorn.run(
        "diagnostika.server.main:app",
        host="0.0.0.0",
        port=18300,
        reload=False,
    )


if __name__ == "__main__":
    main()
