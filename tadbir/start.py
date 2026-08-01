#!/usr/bin/env python3
"""TADBIR web ilovasini ishga tushirish: http://localhost:9000"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 42)
    print("  TADBIR — Maktab tadbirlari")
    print("  Web: http://localhost:9000")
    print("  Demo taqvim kodi: 7ATDBR")
    print("=" * 42)
    uvicorn.run("tadbir.server.main:app", host="0.0.0.0", port=9000, reload=False)


if __name__ == "__main__":
    main()
