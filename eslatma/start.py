#!/usr/bin/env python3
"""ESLATMA web ilovasini ishga tushirish: http://localhost:11300"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  ESLATMA — Maktab eslatmalari")
    print("  Web: http://localhost:11300")
    print("  Demo idora kodi: 7AESLT")
    print("=" * 46)
    uvicorn.run(
        "eslatma.server.main:app",
        host="0.0.0.0",
        port=11300,
        reload=False,
    )


if __name__ == "__main__":
    main()
