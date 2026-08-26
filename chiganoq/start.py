#!/usr/bin/env python3
"""CHIGANOQ web ilovasini ishga tushirish: http://localhost:31000"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  CHIGANOQ — Maktab chig‘anoq / qobiq jurnali")
    print("  Web: http://localhost:31000")
    print("  Demo panel kodi: 7ACHI")
    print("=" * 46)
    uvicorn.run(
        "chiganoq.server.main:app",
        host="0.0.0.0",
        port=31000,
        reload=False,
    )


if __name__ == "__main__":
    main()
