#!/usr/bin/env python3
"""RAQS web ilovasini ishga tushirish: http://localhost:13400"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  RAQS — Maktab raqsi")
    print("  Web: http://localhost:13400")
    print("  Demo idora kodi: 7ARAQS")
    print("=" * 46)
    uvicorn.run(
        "raqs.server.main:app",
        host="0.0.0.0",
        port=13400,
        reload=False,
    )


if __name__ == "__main__":
    main()
