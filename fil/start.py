#!/usr/bin/env python3
"""FIL web ilovasini ishga tushirish: http://localhost:29400"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  FIL — Maktab fil/savanna kuzatuvi jurnali")
    print("  Web: http://localhost:29400")
    print("  Demo panel kodi: 7AFIL")
    print("=" * 46)
    uvicorn.run(
        "fil.server.main:app",
        host="0.0.0.0",
        port=29400,
        reload=False,
    )


if __name__ == "__main__":
    main()
