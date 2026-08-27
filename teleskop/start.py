#!/usr/bin/env python3
"""TELESKOP web ilovasini ishga tushirish: http://localhost:33500"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  TELESKOP — Maktab teleskop kuzatuvi jurnali")
    print("  Web: http://localhost:33500")
    print("  Demo panel kodi: 7ATEL")
    print("=" * 46)
    uvicorn.run(
        "teleskop.server.main:app",
        host="0.0.0.0",
        port=33500,
        reload=False,
    )


if __name__ == "__main__":
    main()
