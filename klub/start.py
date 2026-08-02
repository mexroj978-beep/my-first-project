#!/usr/bin/env python3
"""KLUB web ilovasini ishga tushirish: http://localhost:9200"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 42)
    print("  KLUB — Maktab to‘garaklari")
    print("  Web: http://localhost:9200")
    print("  Demo katalog kodi: 7AKLUB")
    print("=" * 42)
    uvicorn.run("klub.server.main:app", host="0.0.0.0", port=9200, reload=False)


if __name__ == "__main__":
    main()
