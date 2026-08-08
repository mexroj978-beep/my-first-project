#!/usr/bin/env python3
"""VIDEO web ilovasini ishga tushirish: http://localhost:25200"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  VIDEO — Maktab video studiyasi")
    print("  Web: http://localhost:25200")
    print("  Demo panel kodi: 7AVID")
    print("=" * 46)
    uvicorn.run(
        "video.server.main:app",
        host="0.0.0.0",
        port=25200,
        reload=False,
    )


if __name__ == "__main__":
    main()
