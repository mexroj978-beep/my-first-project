#!/usr/bin/env python3
"""ELON web ilovasini ishga tushirish: http://localhost:18900"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  ELON — Maktab e'lonlari")
    print("  Web: http://localhost:18900")
    print("  Demo taxta kodi: 7AELON")
    print("=" * 46)
    uvicorn.run(
        "elon.server.main:app",
        host="0.0.0.0",
        port=18900,
        reload=False,
    )


if __name__ == "__main__":
    main()
