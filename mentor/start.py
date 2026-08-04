#!/usr/bin/env python3
"""MENTOR web ilovasini ishga tushirish: http://localhost:15700"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  MENTOR — Maktab mentorlik dasturi")
    print("  Web: http://localhost:15700")
    print("  Demo dastur kodi: 7AMENT")
    print("=" * 46)
    uvicorn.run(
        "mentor.server.main:app",
        host="0.0.0.0",
        port=15700,
        reload=False,
    )


if __name__ == "__main__":
    main()
