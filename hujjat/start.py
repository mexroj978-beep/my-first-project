#!/usr/bin/env python3
"""HUJJAT web ilovasini ishga tushirish: http://localhost:17500"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  HUJJAT — Hujjat aylanishi")
    print("  Web: http://localhost:17500")
    print("  Demo hujjat kodi: 7AHUJT")
    print("=" * 46)
    uvicorn.run(
        "hujjat.server.main:app",
        host="0.0.0.0",
        port=17500,
        reload=False,
    )


if __name__ == "__main__":
    main()
