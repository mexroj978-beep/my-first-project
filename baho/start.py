#!/usr/bin/env python3
"""BAHO web ilovasini ishga tushirish: http://localhost:8300"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 42)
    print("  BAHO — Elektron jurnal")
    print("  Web: http://localhost:8300")
    print("  Demo o‘quvchi kodi: ALI7A")
    print("=" * 42)
    uvicorn.run("baho.server.main:app", host="0.0.0.0", port=8300, reload=False)


if __name__ == "__main__":
    main()
