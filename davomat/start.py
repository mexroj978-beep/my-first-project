#!/usr/bin/env python3
"""DAVOMAT web ilovasini ishga tushirish: http://localhost:18700"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  DAVOMAT — Elektron davomat")
    print("  Web: http://localhost:18700")
    print("  Demo jurnal kodi: 7ADVMT")
    print("=" * 46)
    uvicorn.run(
        "davomat.server.main:app",
        host="0.0.0.0",
        port=18700,
        reload=False,
    )


if __name__ == "__main__":
    main()
