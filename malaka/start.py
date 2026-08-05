#!/usr/bin/env python3
"""MALAKA web ilovasini ishga tushirish: http://localhost:18200"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  MALAKA — O‘qituvchi malaka oshiruvi")
    print("  Web: http://localhost:18200")
    print("  Demo jurnal kodi: 7AMLKA")
    print("=" * 46)
    uvicorn.run(
        "malaka.server.main:app",
        host="0.0.0.0",
        port=18200,
        reload=False,
    )


if __name__ == "__main__":
    main()
