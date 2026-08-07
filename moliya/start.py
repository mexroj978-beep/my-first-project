#!/usr/bin/env python3
"""MOLIYA web ilovasini ishga tushirish: http://localhost:22600"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  MOLIYA — Moliyaviy savodxonlik paneli")
    print("  Web: http://localhost:22600")
    print("  Demo panel kodi: 7AMOLI")
    print("=" * 46)
    uvicorn.run(
        "moliya.server.main:app",
        host="0.0.0.0",
        port=22600,
        reload=False,
    )


if __name__ == "__main__":
    main()
