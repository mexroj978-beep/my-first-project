#!/usr/bin/env python3
"""PROTOKOL web ilovasini ishga tushirish: http://localhost:19700"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  PROTOKOL — Maktab yig‘ilish protokollari")
    print("  Web: http://localhost:19700")
    print("  Demo panel kodi: 7APRKL")
    print("=" * 46)
    uvicorn.run(
        "protokol.server.main:app",
        host="0.0.0.0",
        port=19700,
        reload=False,
    )


if __name__ == "__main__":
    main()
