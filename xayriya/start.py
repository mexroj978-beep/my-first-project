#!/usr/bin/env python3
"""XAYRIYA web ilovasini ishga tushirish: http://localhost:26200"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  XAYRIYA — Maktab xayriya kampaniyalari")
    print("  Web: http://localhost:26200")
    print("  Demo panel kodi: 7AXAY")
    print("=" * 46)
    uvicorn.run(
        "xayriya.server.main:app",
        host="0.0.0.0",
        port=26200,
        reload=False,
    )


if __name__ == "__main__":
    main()
