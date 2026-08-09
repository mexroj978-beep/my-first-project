#!/usr/bin/env python3
"""GERBARIY web ilovasini ishga tushirish: http://localhost:27000"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  GERBARIY — Maktab gerbariy jurnali")
    print("  Web: http://localhost:27000")
    print("  Demo panel kodi: 7AGER")
    print("=" * 46)
    uvicorn.run(
        "gerbariy.server.main:app",
        host="0.0.0.0",
        port=27000,
        reload=False,
    )


if __name__ == "__main__":
    main()
