#!/usr/bin/env python3
"""LAVHA web ilovasini ishga tushirish: http://localhost:25800"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  LAVHA — Maktab faxriy lavhasi paneli")
    print("  Web: http://localhost:25800")
    print("  Demo panel kodi: 7ALAV")
    print("=" * 46)
    uvicorn.run(
        "lavha.server.main:app",
        host="0.0.0.0",
        port=25800,
        reload=False,
    )


if __name__ == "__main__":
    main()
