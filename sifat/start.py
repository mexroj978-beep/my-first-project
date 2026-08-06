#!/usr/bin/env python3
"""SIFAT web ilovasini ishga tushirish: http://localhost:19100"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  SIFAT — Maktab xizmat sifati")
    print("  Web: http://localhost:19100")
    print("  Demo panel kodi: 7ASIFT")
    print("=" * 46)
    uvicorn.run(
        "sifat.server.main:app",
        host="0.0.0.0",
        port=19100,
        reload=False,
    )


if __name__ == "__main__":
    main()
