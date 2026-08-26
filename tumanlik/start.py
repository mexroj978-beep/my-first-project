#!/usr/bin/env python3
"""TUMANLIK web ilovasini ishga tushirish: http://localhost:32800"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  TUMANLIK — Maktab tumanlik (nebula) kuzatuvi jurnali")
    print("  Web: http://localhost:32800")
    print("  Demo panel kodi: 7ATUM")
    print("=" * 46)
    uvicorn.run(
        "tumanlik.server.main:app",
        host="0.0.0.0",
        port=32800,
        reload=False,
    )


if __name__ == "__main__":
    main()
