#!/usr/bin/env python3
"""OVQAT web ilovasini ishga tushirish: http://localhost:8700"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 42)
    print("  OVQAT — Maktab oshxona menyusi")
    print("  Web: http://localhost:8700")
    print("  Demo oshxona kodi: 7AOVQT")
    print("=" * 42)
    uvicorn.run("ovqat.server.main:app", host="0.0.0.0", port=8700, reload=False)


if __name__ == "__main__":
    main()
