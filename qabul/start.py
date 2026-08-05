#!/usr/bin/env python3
"""QABUL web ilovasini ishga tushirish: http://localhost:16600"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  QABUL — Maktab qabulxonasi")
    print("  Web: http://localhost:16600")
    print("  Demo punkt kodi: 7AQABL")
    print("=" * 46)
    uvicorn.run(
        "qabul.server.main:app",
        host="0.0.0.0",
        port=16600,
        reload=False,
    )


if __name__ == "__main__":
    main()
