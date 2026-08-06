#!/usr/bin/env python3
"""RAHBAR web ilovasini ishga tushirish: http://localhost:20300"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  RAHBAR — Sinf rahbar daftari")
    print("  Web: http://localhost:20300")
    print("  Demo daftar kodi: 7ARHBR")
    print("=" * 46)
    uvicorn.run(
        "rahbar.server.main:app",
        host="0.0.0.0",
        port=20300,
        reload=False,
    )


if __name__ == "__main__":
    main()
