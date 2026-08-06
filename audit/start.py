#!/usr/bin/env python3
"""AUDIT web ilovasini ishga tushirish: http://localhost:19200"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  AUDIT — Maktab ichki auditi")
    print("  Web: http://localhost:19200")
    print("  Demo panel kodi: 7AUDIT")
    print("=" * 46)
    uvicorn.run(
        "audit.server.main:app",
        host="0.0.0.0",
        port=19200,
        reload=False,
    )


if __name__ == "__main__":
    main()
