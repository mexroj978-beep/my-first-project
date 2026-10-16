#!/usr/bin/env python3
"""HAMKORLIK web ilovasini ishga tushirish: http://localhost:23600"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  HAMKORLIK — Maktab–oila hamkorligi")
    print("  Web: http://localhost:23600")
    print("  Demo panel kodi: 7AHAMK")
    print("=" * 46)
    uvicorn.run(
        "hamkorlik.server.main:app",
        host="0.0.0.0",
        port=23600,
        reload=False,
    )


if __name__ == "__main__":
    main()
