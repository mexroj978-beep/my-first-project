#!/usr/bin/env python3
"""TIL web ilovasini ishga tushirish: http://localhost:14100"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  TIL — Maktab til to‘garagi")
    print("  Web: http://localhost:14100")
    print("  Demo idora kodi: 7ATILL")
    print("=" * 46)
    uvicorn.run(
        "til.server.main:app",
        host="0.0.0.0",
        port=14100,
        reload=False,
    )


if __name__ == "__main__":
    main()
