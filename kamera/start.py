#!/usr/bin/env python3
"""KAMERA web ilovasini ishga tushirish: http://localhost:16400"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  KAMERA — Maktab kuzatuv so‘rovlari")
    print("  Web: http://localhost:16400")
    print("  Demo punkt kodi: 7AKAMR")
    print("=" * 46)
    uvicorn.run(
        "kamera.server.main:app",
        host="0.0.0.0",
        port=16400,
        reload=False,
    )


if __name__ == "__main__":
    main()
