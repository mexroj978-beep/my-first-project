#!/usr/bin/env python3
"""MEDUZA web ilovasini ishga tushirish: http://localhost:30400"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  MEDUZA — Maktab meduza / okean suzuvchi jurnali")
    print("  Web: http://localhost:30400")
    print("  Demo panel kodi: 7AMED")
    print("=" * 46)
    uvicorn.run(
        "meduza.server.main:app",
        host="0.0.0.0",
        port=30400,
        reload=False,
    )


if __name__ == "__main__":
    main()
