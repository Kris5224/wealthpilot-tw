#!/usr/bin/env python3
"""Fetch daily closing prices for all TWSE (上市) and TPEx (上櫃) stocks & ETFs.

Uses official zero-key Taiwan OpenAPI endpoints:
- TWSE: https://openapi.twse.com.tw/v1/exchangeReport/STOCK_DAY_ALL
- TPEx: https://www.tpex.org.tw/openapi/v1/tpex_mainboard_daily_close_quotes

Writes compact prices.json to repo root so the browser PWA can auto-update
user holdings locally without exposing private portfolio data in the repository.
"""

from datetime import datetime, timezone, timedelta
import json
from pathlib import Path
import ssl
import urllib.request

TWSE_URL = "https://openapi.twse.com.tw/v1/exchangeReport/STOCK_DAY_ALL"
TPEX_URL = "https://www.tpex.org.tw/openapi/v1/tpex_mainboard_daily_close_quotes"
OUTPUT_PATH = Path(__file__).resolve().parent.parent / "prices.json"


def fetch_json(url: str) -> list:
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": "WealthPilotTW/1.0 (+https://github.com)",
            "Accept": "application/json",
        },
    )
    ctx = ssl.create_default_context()
    with urllib.request.urlopen(req, timeout=30, context=ctx) as resp:
        raw = resp.read().decode("utf-8-sig")
    data = json.loads(raw)
    return data if isinstance(data, list) else []


def parse_price(raw_val) -> float | None:
    if raw_val is None:
        return None
    s = str(raw_val).strip().replace(",", "")
    if not s or s in ("--", "---", "-", "N/A"):
        return None
    try:
        val = float(s)
        return round(val, 2) if val > 0 else None
    except ValueError:
        return None


def main() -> None:
    prices: dict[str, float] = {}

    # Preserve existing prices if one exchange temporarily fails
    if OUTPUT_PATH.exists():
        try:
            old = json.loads(OUTPUT_PATH.read_text(encoding="utf-8"))
            if isinstance(old.get("prices"), dict):
                prices.update(old["prices"])
        except Exception:
            pass

    twse_ok = 0
    try:
        for row in fetch_json(TWSE_URL):
            code = str(row.get("Code", "")).strip().upper()
            close_p = parse_price(row.get("ClosingPrice"))
            if code and close_p is not None:
                prices[code] = close_p
                twse_ok += 1
    except Exception as exc:
        print(f"[WARN] TWSE fetch failed: {exc}")

    tpex_ok = 0
    try:
        for row in fetch_json(TPEX_URL):
            code = str(row.get("SecuritiesCompanyCode", "")).strip().upper()
            close_p = parse_price(row.get("Close"))
            if code and close_p is not None:
                prices[code] = close_p
                tpex_ok += 1
    except Exception as exc:
        print(f"[WARN] TPEx fetch failed: {exc}")

    if twse_ok == 0 and tpex_ok == 0:
        raise SystemExit("Both TWSE and TPEx fetches returned 0 rows; keeping previous prices.json.")

    tst = timezone(timedelta(hours=8))
    now_str = datetime.now(tst).strftime("%Y/%m/%d %H:%M TST")
    payload = {
        "updated_at": now_str,
        "source": f"TWSE ({twse_ok}) + TPEx ({tpex_ok})",
        "count": len(prices),
        "prices": dict(sorted(prices.items())),
    }
    OUTPUT_PATH.write_text(
        json.dumps(payload, ensure_ascii=False, separators=(",", ":")),
        encoding="utf-8",
    )
    print(f"Updated {OUTPUT_PATH} with {len(prices)} tickers at {now_str}")


if __name__ == "__main__":
    main()
