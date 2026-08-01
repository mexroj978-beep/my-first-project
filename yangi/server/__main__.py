"""python -m yangi.server — YAGI web ilovasini ishga tushirish."""

import uvicorn


def main() -> None:
    uvicorn.run("yangi.server.main:app", host="0.0.0.0", port=8100, reload=False)


if __name__ == "__main__":
    main()
