#!/usr/bin/env python3
"""YIGILISH web ilovasini ishga tushirish: http://localhost:20200"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  YIGILISH — Ota-ona yig‘ilishi")
    print("  Web: http://localhost:20200")
    print("  Demo panel kodi: 7AYGLS")
    print("=" * 46)
    uvicorn.run(
        "yigilish.server.main:app",
        host="0.0.0.0",
        port=20200,
        reload=False,
    )


if __name__ == "__main__":
    main()
