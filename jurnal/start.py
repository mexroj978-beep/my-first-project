#!/usr/bin/env python3
"""JURNAL web ilovasini ishga tushirish: http://localhost:17200"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  JURNAL — Elektron sinf jurnali")
    print("  Web: http://localhost:17200")
    print("  Demo jurnal kodi: 7AJRNL")
    print("=" * 46)
    uvicorn.run(
        "jurnal.server.main:app",
        host="0.0.0.0",
        port=17200,
        reload=False,
    )


if __name__ == "__main__":
    main()
