#!/usr/bin/env python3
"""JURNALISTIKA web ilovasini ishga tushirish: http://localhost:15400"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  JURNALISTIKA — Maktab jurnalistika klubi")
    print("  Web: http://localhost:15400")
    print("  Demo redaksiya kodi: 7AJURN")
    print("=" * 46)
    uvicorn.run(
        "jurnalistika.server.main:app",
        host="0.0.0.0",
        port=15400,
        reload=False,
    )


if __name__ == "__main__":
    main()
