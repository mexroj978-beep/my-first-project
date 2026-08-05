#!/usr/bin/env python3
"""BITIRUV web ilovasini ishga tushirish: http://localhost:16800"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  BITIRUV — Bitiruv marosimlari")
    print("  Web: http://localhost:16800")
    print("  Demo idora kodi: 7ABITR")
    print("=" * 46)
    uvicorn.run(
        "bitiruv.server.main:app",
        host="0.0.0.0",
        port=16800,
        reload=False,
    )


if __name__ == "__main__":
    main()
