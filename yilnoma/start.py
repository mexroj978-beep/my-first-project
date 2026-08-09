#!/usr/bin/env python3
"""YILNOMA web ilovasini ishga tushirish: http://localhost:26100"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  YILNOMA — Maktab yilnomasi")
    print("  Web: http://localhost:26100")
    print("  Demo panel kodi: 7AYIL")
    print("=" * 46)
    uvicorn.run(
        "yilnoma.server.main:app",
        host="0.0.0.0",
        port=26100,
        reload=False,
    )


if __name__ == "__main__":
    main()
