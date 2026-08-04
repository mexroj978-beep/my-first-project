#!/usr/bin/env python3
"""PSIXOLOG web ilovasini ishga tushirish: http://localhost:15800"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  PSIXOLOG — Maktab psixolog kabineti")
    print("  Web: http://localhost:15800")
    print("  Demo kabinet kodi: 7APSIX")
    print("=" * 46)
    uvicorn.run(
        "psixolog.server.main:app",
        host="0.0.0.0",
        port=15800,
        reload=False,
    )


if __name__ == "__main__":
    main()
