#!/usr/bin/env python3
"""IMTIHON web ilovasini ishga tushirish: http://localhost:8900"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 42)
    print("  IMTIHON — Maktab imtihon jadvali")
    print("  Web: http://localhost:8900")
    print("  Demo doska kodi: 7AIMTN")
    print("=" * 42)
    uvicorn.run("imtihon.server.main:app", host="0.0.0.0", port=8900, reload=False)


if __name__ == "__main__":
    main()
