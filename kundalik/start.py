#!/usr/bin/env python3
"""KUNDALIK web ilovasini ishga tushirish: http://localhost:10700"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  KUNDALIK — Maktab elektron kundaligi")
    print("  Web: http://localhost:10700")
    print("  Demo idora kodi: 7AKNDL")
    print("=" * 46)
    uvicorn.run(
        "kundalik.server.main:app",
        host="0.0.0.0",
        port=10700,
        reload=False,
    )


if __name__ == "__main__":
    main()
