#!/usr/bin/env python3
"""SHARTNOMA web ilovasini ishga tushirish: http://localhost:17900"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  SHARTNOMA — Maktab shartnomalari")
    print("  Web: http://localhost:17900")
    print("  Demo jurnal kodi: 7ASHRT")
    print("=" * 46)
    uvicorn.run(
        "shartnoma.server.main:app",
        host="0.0.0.0",
        port=17900,
        reload=False,
    )


if __name__ == "__main__":
    main()
