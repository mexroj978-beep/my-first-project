#!/usr/bin/env python3
"""FORMA web ilovasini ishga tushirish: http://localhost:11800"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  FORMA — Maktab formasi buyurtmalari")
    print("  Web: http://localhost:11800")
    print("  Demo idora kodi: 7AFRMA")
    print("=" * 46)
    uvicorn.run(
        "forma.server.main:app",
        host="0.0.0.0",
        port=11800,
        reload=False,
    )


if __name__ == "__main__":
    main()
