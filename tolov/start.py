#!/usr/bin/env python3
"""TOLOV web ilovasini ishga tushirish: http://localhost:11200"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  TOLOV — Maktab to‘lovlari")
    print("  Web: http://localhost:11200")
    print("  Demo idora kodi: 7ATLOV")
    print("=" * 46)
    uvicorn.run(
        "tolov.server.main:app",
        host="0.0.0.0",
        port=11200,
        reload=False,
    )


if __name__ == "__main__":
    main()
