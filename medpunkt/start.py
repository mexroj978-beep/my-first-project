#!/usr/bin/env python3
"""MEDPUNKT web ilovasini ishga tushirish: http://localhost:16100"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  MEDPUNKT — Maktab tibbiy punkti")
    print("  Web: http://localhost:16100")
    print("  Demo punkt kodi: 7AMEDP")
    print("=" * 46)
    uvicorn.run(
        "medpunkt.server.main:app",
        host="0.0.0.0",
        port=16100,
        reload=False,
    )


if __name__ == "__main__":
    main()
