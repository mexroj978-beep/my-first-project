#!/usr/bin/env python3
"""EKIPAJ web ilovasini ishga tushirish: http://localhost:34500"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 50)
    print("  EKIPAJ — Maktab kosmik ekipaj mashg‘uloti jurnali")
    print("  Web: http://localhost:34500")
    print("  Demo panel kodi: 7AEKP")
    print("=" * 50)
    uvicorn.run(
        "ekipaj.server.main:app",
        host="0.0.0.0",
        port=34500,
        reload=False,
    )


if __name__ == "__main__":
    main()
