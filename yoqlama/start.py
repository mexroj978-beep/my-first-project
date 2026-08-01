#!/usr/bin/env python3
"""YOQLAMA web ilovasini ishga tushirish: http://localhost:8500"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 42)
    print("  YOQLAMA — Maktab davomati")
    print("  Web: http://localhost:8500")
    print("  Demo sinf kodi: 7AYQMA")
    print("=" * 42)
    uvicorn.run("yoqlama.server.main:app", host="0.0.0.0", port=8500, reload=False)


if __name__ == "__main__":
    main()
