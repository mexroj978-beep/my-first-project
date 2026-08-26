#!/usr/bin/env python3
"""TUPROQ web ilovasini ishga tushirish: http://localhost:31900"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  TUPROQ — Maktab tuproq tahlili jurnali")
    print("  Web: http://localhost:31900")
    print("  Demo panel kodi: 7ATPR")
    print("=" * 46)
    uvicorn.run(
        "tuproq.server.main:app",
        host="0.0.0.0",
        port=31900,
        reload=False,
    )


if __name__ == "__main__":
    main()
