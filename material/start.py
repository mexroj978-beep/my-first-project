#!/usr/bin/env python3
"""MATERIAL web ilovasini ishga tushirish: http://localhost:20100"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  MATERIAL — Dars materiallari banki")
    print("  Web: http://localhost:20100")
    print("  Demo bank kodi: 7AMTRL")
    print("=" * 46)
    uvicorn.run(
        "material.server.main:app",
        host="0.0.0.0",
        port=20100,
        reload=False,
    )


if __name__ == "__main__":
    main()
