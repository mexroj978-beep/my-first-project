#!/usr/bin/env python3
"""JIRAFA web ilovasini ishga tushirish: http://localhost:29500"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  JIRAFA — Maktab jirafa/savanna kuzatuvi jurnali")
    print("  Web: http://localhost:29500")
    print("  Demo panel kodi: 7AJIR")
    print("=" * 46)
    uvicorn.run(
        "jirafa.server.main:app",
        host="0.0.0.0",
        port=29500,
        reload=False,
    )


if __name__ == "__main__":
    main()
