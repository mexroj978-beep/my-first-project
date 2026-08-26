#!/usr/bin/env python3
"""YULDUZ web ilovasini ishga tushirish: http://localhost:32400"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  YULDUZ — Maktab yulduz kuzatuvi jurnali")
    print("  Web: http://localhost:32400")
    print("  Demo panel kodi: 7AYUL")
    print("=" * 46)
    uvicorn.run(
        "yulduz.server.main:app",
        host="0.0.0.0",
        port=32400,
        reload=False,
    )


if __name__ == "__main__":
    main()
