#!/usr/bin/env python3
"""PARLAMENT web ilovasini ishga tushirish: http://localhost:24200"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  PARLAMENT — O‘quvchi parlamenti")
    print("  Web: http://localhost:24200")
    print("  Demo panel kodi: 7APARL")
    print("=" * 46)
    uvicorn.run(
        "parlament.server.main:app",
        host="0.0.0.0",
        port=24200,
        reload=False,
    )


if __name__ == "__main__":
    main()
