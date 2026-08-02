#!/usr/bin/env python3
"""SPORT web ilovasini ishga tushirish: http://localhost:10300"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  SPORT — Maktab sport jamoalari")
    print("  Web: http://localhost:10300")
    print("  Demo idora kodi: 7ASPRT")
    print("=" * 46)
    uvicorn.run(
        "sport.server.main:app",
        host="0.0.0.0",
        port=10300,
        reload=False,
    )


if __name__ == "__main__":
    main()
