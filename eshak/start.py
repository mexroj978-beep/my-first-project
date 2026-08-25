#!/usr/bin/env python3
"""ESHAK web ilovasini ishga tushirish: http://localhost:28900"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  ESHAK — Maktab eshak/yuk kuzatuvi jurnali")
    print("  Web: http://localhost:28900")
    print("  Demo panel kodi: 7AESH")
    print("=" * 46)
    uvicorn.run(
        "eshak.server.main:app",
        host="0.0.0.0",
        port=28900,
        reload=False,
    )


if __name__ == "__main__":
    main()
