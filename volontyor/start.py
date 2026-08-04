#!/usr/bin/env python3
"""VOLONTYOR web ilovasini ishga tushirish: http://localhost:15300"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  VOLONTYOR — Maktab volontyor klubi")
    print("  Web: http://localhost:15300")
    print("  Demo idora kodi: 7AVOLN")
    print("=" * 46)
    uvicorn.run(
        "volontyor.server.main:app",
        host="0.0.0.0",
        port=15300,
        reload=False,
    )


if __name__ == "__main__":
    main()
