#!/usr/bin/env python3
"""IQTISOD web ilovasini ishga tushirish: http://localhost:15100"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  IQTISOD — Maktab iqtisod to‘garagi")
    print("  Web: http://localhost:15100")
    print("  Demo idora kodi: 7AIQTD")
    print("=" * 46)
    uvicorn.run(
        "iqtisod.server.main:app",
        host="0.0.0.0",
        port=15100,
        reload=False,
    )


if __name__ == "__main__":
    main()
