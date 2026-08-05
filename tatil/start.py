#!/usr/bin/env python3
"""TATIL web ilovasini ishga tushirish: http://localhost:17700"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  TATIL — Ta’til va mehnat ta’tili")
    print("  Web: http://localhost:17700")
    print("  Demo ta’til kodi: 7ATATL")
    print("=" * 46)
    uvicorn.run(
        "tatil.server.main:app",
        host="0.0.0.0",
        port=17700,
        reload=False,
    )


if __name__ == "__main__":
    main()
