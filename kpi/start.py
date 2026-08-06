#!/usr/bin/env python3
"""KPI web ilovasini ishga tushirish: http://localhost:19400"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    import uvicorn

    print("=" * 46)
    print("  KPI — Maktab xizmat KPI paneli")
    print("  Web: http://localhost:19400")
    print("  Demo panel kodi: 7AKPI")
    print("=" * 46)
    uvicorn.run(
        "kpi.server.main:app",
        host="0.0.0.0",
        port=19400,
        reload=False,
    )


if __name__ == "__main__":
    main()
