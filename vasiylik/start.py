#!/usr/bin/env python3
"""VASIYLIK web ilovasini ishga tushirish: http://localhost:20400"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  VASIYLIK — Vasiylik va homiylik reestri")
    print("  Web: http://localhost:20400")
    print("  Demo daftar kodi: 7AVASY")
    print("=" * 46)
    uvicorn.run(
        "vasiylik.server.main:app",
        host="0.0.0.0",
        port=20400,
        reload=False,
    )


if __name__ == "__main__":
    main()
