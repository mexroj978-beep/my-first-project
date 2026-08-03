#!/usr/bin/env python3
"""KINO web ilovasini ishga tushirish: http://localhost:13100"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  KINO — Maktab kinoteatri")
    print("  Web: http://localhost:13100")
    print("  Demo idora kodi: 7AKINO")
    print("=" * 46)
    uvicorn.run(
        "kino.server.main:app",
        host="0.0.0.0",
        port=13100,
        reload=False,
    )


if __name__ == "__main__":
    main()
