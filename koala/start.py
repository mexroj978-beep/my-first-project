#!/usr/bin/env python3
"""KOALA web ilovasini ishga tushirish: http://localhost:29800"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  KOALA — Maktab koala/evkalipt kuzatuvi jurnali")
    print("  Web: http://localhost:29800")
    print("  Demo panel kodi: 7AKOA")
    print("=" * 46)
    uvicorn.run(
        "koala.server.main:app",
        host="0.0.0.0",
        port=29800,
        reload=False,
    )


if __name__ == "__main__":
    main()
