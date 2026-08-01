#!/usr/bin/env python3
"""VAZIFA web ilovasini ishga tushirish: http://localhost:8200"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 42)
    print("  VAZIFA — Maktab uy vazifalari")
    print("  Web: http://localhost:8200")
    print("  Demo sinf kodi: 7ADEMO")
    print("=" * 42)
    uvicorn.run("vazifa.server.main:app", host="0.0.0.0", port=8200, reload=False)


if __name__ == "__main__":
    main()
