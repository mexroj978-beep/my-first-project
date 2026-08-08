#!/usr/bin/env python3
"""PODKAST web ilovasini ishga tushirish: http://localhost:25100"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  PODKAST — Maktab podkast studiyasi")
    print("  Web: http://localhost:25100")
    print("  Demo panel kodi: 7APOD")
    print("=" * 46)
    uvicorn.run(
        "podkast.server.main:app",
        host="0.0.0.0",
        port=25100,
        reload=False,
    )


if __name__ == "__main__":
    main()
