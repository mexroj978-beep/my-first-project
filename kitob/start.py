#!/usr/bin/env python3
"""KITOB web ilovasini ishga tushirish: http://localhost:8800"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 42)
    print("  KITOB — Maktab kutubxonasi")
    print("  Web: http://localhost:8800")
    print("  Demo kutubxona kodi: 7AKITB")
    print("=" * 42)
    uvicorn.run("kitob.server.main:app", host="0.0.0.0", port=8800, reload=False)


if __name__ == "__main__":
    main()
