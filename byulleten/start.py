#!/usr/bin/env python3
"""BYULLETEN web ilovasini ishga tushirish: http://localhost:25400"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  BYULLETEN — Maktab byulleteni paneli")
    print("  Web: http://localhost:25400")
    print("  Demo panel kodi: 7ABYUL")
    print("=" * 46)
    uvicorn.run(
        "byulleten.server.main:app",
        host="0.0.0.0",
        port=25400,
        reload=False,
    )


if __name__ == "__main__":
    main()
