#!/usr/bin/env python3
"""DENGIZYULDUZ web ilovasini ishga tushirish: http://localhost:30900"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  DENGIZYULDUZ — Maktab dengiz yulduzi / qoyatosh jurnali")
    print("  Web: http://localhost:30900")
    print("  Demo panel kodi: 7ADYU")
    print("=" * 46)
    uvicorn.run(
        "dengizyulduz.server.main:app",
        host="0.0.0.0",
        port=30900,
        reload=False,
    )


if __name__ == "__main__":
    main()
