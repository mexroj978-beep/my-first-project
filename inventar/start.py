#!/usr/bin/env python3
"""INVENTAR web ilovasini ishga tushirish: http://localhost:15900"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  INVENTAR — Maktab jihozlari hisobi")
    print("  Web: http://localhost:15900")
    print("  Demo ombor kodi: 7AINVT")
    print("=" * 46)
    uvicorn.run(
        "inventar.server.main:app",
        host="0.0.0.0",
        port=15900,
        reload=False,
    )


if __name__ == "__main__":
    main()
