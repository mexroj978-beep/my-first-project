#!/usr/bin/env python3
"""YAGI web ilovasini ishga tushirish: http://localhost:8100"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 40)
    print("  YAGI — Qon donorlari platformasi")
    print("  Web: http://localhost:8100")
    print("=" * 40)
    uvicorn.run("yangi.server.main:app", host="0.0.0.0", port=8100, reload=False)


if __name__ == "__main__":
    main()
