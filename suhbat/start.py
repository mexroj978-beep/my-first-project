#!/usr/bin/env python3
"""SUHBAT web ilovasini ishga tushirish: http://localhost:21000"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  SUHBAT — Ota-ona suhbatlari")
    print("  Web: http://localhost:21000")
    print("  Demo panel kodi: 7ASUHB")
    print("=" * 46)
    uvicorn.run(
        "suhbat.server.main:app",
        host="0.0.0.0",
        port=21000,
        reload=False,
    )


if __name__ == "__main__":
    main()
