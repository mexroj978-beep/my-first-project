#!/usr/bin/env python3
"""XABAR web ilovasini ishga tushirish: http://localhost:8600"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 42)
    print("  XABAR — Maktab e'lonlari")
    print("  Web: http://localhost:8600")
    print("  Demo doska kodi: 7AXABR")
    print("=" * 42)
    uvicorn.run("xabar.server.main:app", host="0.0.0.0", port=8600, reload=False)


if __name__ == "__main__":
    main()
