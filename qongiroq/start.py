#!/usr/bin/env python3
"""QONGIROQ web ilovasini ishga tushirish: http://localhost:10000"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  QONGIROQ — Maktab qo‘ng‘iroq jadvali")
    print("  Web: http://localhost:10000")
    print("  Demo idora kodi: 7AQNGR")
    print("=" * 46)
    uvicorn.run(
        "qongiroq.server.main:app",
        host="0.0.0.0",
        port=10000,
        reload=False,
    )


if __name__ == "__main__":
    main()
