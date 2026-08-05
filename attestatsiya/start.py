#!/usr/bin/env python3
"""ATTESTATSIYA web ilovasini ishga tushirish: http://localhost:17400"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  ATTESTATSIYA — Yillik attestatsiya")
    print("  Web: http://localhost:17400")
    print("  Demo attestat kodi: 7AATST")
    print("=" * 46)
    uvicorn.run(
        "attestatsiya.server.main:app",
        host="0.0.0.0",
        port=17400,
        reload=False,
    )


if __name__ == "__main__":
    main()
