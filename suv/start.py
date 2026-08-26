#!/usr/bin/env python3
"""SUV web ilovasini ishga tushirish: http://localhost:32000"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  SUV — Maktab suv sifati jurnali")
    print("  Web: http://localhost:32000")
    print("  Demo panel kodi: 7ASUV")
    print("=" * 46)
    uvicorn.run(
        "suv.server.main:app",
        host="0.0.0.0",
        port=32000,
        reload=False,
    )


if __name__ == "__main__":
    main()
