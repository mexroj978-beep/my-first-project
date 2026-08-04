#!/usr/bin/env python3
"""LABORATORIYA web ilovasini ishga tushirish: http://localhost:15600"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  LABORATORIYA — Maktab laboratoriyasi")
    print("  Web: http://localhost:15600")
    print("  Demo laboratoriya kodi: 7ALABR")
    print("=" * 46)
    uvicorn.run(
        "laboratoriya.server.main:app",
        host="0.0.0.0",
        port=15600,
        reload=False,
    )


if __name__ == "__main__":
    main()
