#!/usr/bin/env python3
"""MUSOBAQA web ilovasini ishga tushirish: http://localhost:9900"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  MUSOBAQA — Maktab musobaqalari")
    print("  Web: http://localhost:9900")
    print("  Demo markaz kodi: 7AMSBQ")
    print("=" * 46)
    uvicorn.run(
        "musobaqa.server.main:app",
        host="0.0.0.0",
        port=9900,
        reload=False,
    )


if __name__ == "__main__":
    main()
