#!/usr/bin/env python3
"""GAZETA web ilovasini ishga tushirish: http://localhost:12700"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  GAZETA — Maktab gazetasi")
    print("  Web: http://localhost:12700")
    print("  Demo idora kodi: 7AGZTA")
    print("=" * 46)
    uvicorn.run(
        "gazeta.server.main:app",
        host="0.0.0.0",
        port=12700,
        reload=False,
    )


if __name__ == "__main__":
    main()
