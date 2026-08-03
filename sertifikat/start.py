#!/usr/bin/env python3
"""SERTIFIKAT web ilovasini ishga tushirish: http://localhost:11900"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  SERTIFIKAT — Maktab guvohnomalari")
    print("  Web: http://localhost:11900")
    print("  Demo idora kodi: 7ASRTF")
    print("=" * 46)
    uvicorn.run(
        "sertifikat.server.main:app",
        host="0.0.0.0",
        port=11900,
        reload=False,
    )


if __name__ == "__main__":
    main()
