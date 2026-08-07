#!/usr/bin/env python3
"""KOMPETENSIYA web ilovasini ishga tushirish: http://localhost:21500"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  KOMPETENSIYA — Soft-skills paneli")
    print("  Web: http://localhost:21500")
    print("  Demo panel kodi: 7AKOMP")
    print("=" * 46)
    uvicorn.run(
        "kompetensiya.server.main:app",
        host="0.0.0.0",
        port=21500,
        reload=False,
    )


if __name__ == "__main__":
    main()
