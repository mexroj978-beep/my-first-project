#!/usr/bin/env python3
"""TARBIYA web ilovasini ishga tushirish: http://localhost:20600"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  TARBIYA — Maktab tarbiya jurnali")
    print("  Web: http://localhost:20600")
    print("  Demo jurnal kodi: 7ATRBY")
    print("=" * 46)
    uvicorn.run(
        "tarbiya.server.main:app",
        host="0.0.0.0",
        port=20600,
        reload=False,
    )


if __name__ == "__main__":
    main()
