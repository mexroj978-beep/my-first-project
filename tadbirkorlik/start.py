#!/usr/bin/env python3
"""TADBIRKORLIK web ilovasini ishga tushirish: http://localhost:22800"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  TADBIRKORLIK — Tadbirkorlik paneli")
    print("  Web: http://localhost:22800")
    print("  Demo panel kodi: 7ATADB")
    print("=" * 46)
    uvicorn.run(
        "tadbirkorlik.server.main:app",
        host="0.0.0.0",
        port=22800,
        reload=False,
    )


if __name__ == "__main__":
    main()
