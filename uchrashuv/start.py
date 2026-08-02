#!/usr/bin/env python3
"""UCHRASHUV web ilovasini ishga tushirish: http://localhost:9300"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  UCHRASHUV — Ota-ona uchrashuvlari")
    print("  Web: http://localhost:9300")
    print("  Demo jadval kodi: 7AUCHR")
    print("=" * 46)
    uvicorn.run(
        "uchrashuv.server.main:app",
        host="0.0.0.0",
        port=9300,
        reload=False,
    )


if __name__ == "__main__":
    main()
