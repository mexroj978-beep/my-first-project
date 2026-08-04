#!/usr/bin/env python3
"""BIOLOGIYA web ilovasini ishga tushirish: http://localhost:14400"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  BIOLOGIYA — Maktab biologiya to‘garagi")
    print("  Web: http://localhost:14400")
    print("  Demo idora kodi: 7ABIOL")
    print("=" * 46)
    uvicorn.run(
        "biologiya.server.main:app",
        host="0.0.0.0",
        port=14400,
        reload=False,
    )


if __name__ == "__main__":
    main()
