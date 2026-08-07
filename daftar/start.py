#!/usr/bin/env python3
"""DAFTAR web ilovasini ishga tushirish: http://localhost:21100"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  DAFTAR — Elektron sinf daftari")
    print("  Web: http://localhost:21100")
    print("  Demo daftar kodi: 7ADAFT")
    print("=" * 46)
    uvicorn.run(
        "daftar.server.main:app",
        host="0.0.0.0",
        port=21100,
        reload=False,
    )


if __name__ == "__main__":
    main()
