#!/usr/bin/env python3
"""IJOD web ilovasini ishga tushirish: http://localhost:24100"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  IJOD — Maktab ijod studiyasi")
    print("  Web: http://localhost:24100")
    print("  Demo panel kodi: 7AIJOD")
    print("=" * 46)
    uvicorn.run(
        "ijod.server.main:app",
        host="0.0.0.0",
        port=24100,
        reload=False,
    )


if __name__ == "__main__":
    main()
