#!/usr/bin/env python3
"""DELFIN web ilovasini ishga tushirish: http://localhost:30100"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  DELFIN — Maktab delfin/okean kuzatuvi jurnali")
    print("  Web: http://localhost:30100")
    print("  Demo panel kodi: 7ADEL")
    print("=" * 46)
    uvicorn.run(
        "delfin.server.main:app",
        host="0.0.0.0",
        port=30100,
        reload=False,
    )


if __name__ == "__main__":
    main()
