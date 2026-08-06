#!/usr/bin/env python3
"""YUKLAMA web ilovasini ishga tushirish: http://localhost:19500"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  YUKLAMA — O‘qituvchi dars yuklamasi")
    print("  Web: http://localhost:19500")
    print("  Demo panel kodi: 7AYKLM")
    print("=" * 46)
    uvicorn.run(
        "yuklama.server.main:app",
        host="0.0.0.0",
        port=19500,
        reload=False,
    )


if __name__ == "__main__":
    main()
