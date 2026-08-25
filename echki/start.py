#!/usr/bin/env python3
"""ECHKI web ilovasini ishga tushirish: http://localhost:28500"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  ECHKI — Maktab echki/tog‘ kuzatuvi jurnali")
    print("  Web: http://localhost:28500")
    print("  Demo panel kodi: 7AECH")
    print("=" * 46)
    uvicorn.run(
        "echki.server.main:app",
        host="0.0.0.0",
        port=28500,
        reload=False,
    )


if __name__ == "__main__":
    main()
