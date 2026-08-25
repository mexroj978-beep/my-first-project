#!/usr/bin/env python3
"""BURGUT web ilovasini ishga tushirish: http://localhost:29200"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  BURGUT — Maktab burgut/qoya kuzatuvi jurnali")
    print("  Web: http://localhost:29200")
    print("  Demo panel kodi: 7ABUR")
    print("=" * 46)
    uvicorn.run(
        "burgut.server.main:app",
        host="0.0.0.0",
        port=29200,
        reload=False,
    )


if __name__ == "__main__":
    main()
