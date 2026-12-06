"""Refresh the bundled CSV files in data/ from official public sources.

The examples read only the local CSV files. Run this script only when you want
newer data. It needs network access and, for the EIA workbook, the optional
`xlrd` package:

    pip install xlrd
    python scripts/fetch_data.py

Sources are listed in data/SOURCES.md.
"""
from __future__ import annotations

import csv
import io
import json
import time
import urllib.request
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "data"
UA = "market-charts-fetch/0.1 (public data)"
END = date.today()


def get(url: str, timeout: int = 60) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return resp.read()


def write_csv(name: str, header: list[str], rows: list[list]) -> None:
    with (DATA / name).open("w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)
    print(f"wrote data/{name}: {len(rows)} rows, {rows[0][0]} to {rows[-1][0]}")


def treasury_par_yields(first_year: int = 2022) -> None:
    keep = ["1 Mo", "2 Mo", "3 Mo", "6 Mo", "1 Yr", "2 Yr", "3 Yr", "5 Yr", "7 Yr", "10 Yr", "20 Yr", "30 Yr"]
    out = []
    for year in range(first_year, END.year + 1):
        url = (
            "https://home.treasury.gov/resource-center/data-chart-center/interest-rates/"
            f"daily-treasury-rates.csv/{year}/all?type=daily_treasury_yield_curve"
            f"&field_tdr_date_value={year}&page&_format=csv"
        )
        text = get(url).decode("utf-8-sig")
        for rec in csv.DictReader(io.StringIO(text)):
            d = datetime.strptime(rec["Date"], "%m/%d/%Y").date()
            vals = [rec.get(k, "") for k in keep]
            if all(v not in ("", None) for v in vals):
                out.append([d.isoformat()] + vals)
    out.sort()
    write_csv("treasury_par_yields_daily.csv", ["date"] + [k.replace(" ", "") for k in keep], out)


def nyfed_sofr(start: str = "2018-04-03") -> None:
    url = (
        f"https://markets.newyorkfed.org/read?startDt={start}&endDt={END.isoformat()}"
        "&eventCodes=520&productCode=50&sort=postDt:-1,eventCode:1&format=csv"
    )
    rows = []
    for rec in csv.DictReader(io.StringIO(get(url).decode("utf-8-sig"))):
        if rec.get("Rate Type") != "SOFR" or not rec.get("Rate (%)"):
            continue
        d = datetime.strptime(rec["Effective Date"], "%m/%d/%Y").date()
        rows.append([d.isoformat(), rec["Rate (%)"]])
    rows.sort()
    write_csv("sofr_daily.csv", ["date", "sofr_pct"], rows)


def nyfed_effr(start: str = "2015-01-01") -> None:
    url = (
        f"https://markets.newyorkfed.org/read?startDt={start}&endDt={END.isoformat()}"
        "&eventCodes=500&productCode=50&format=csv"
    )
    rows = []
    for rec in csv.DictReader(io.StringIO(get(url).decode("utf-8-sig"))):
        if rec.get("Rate Type") != "EFFR" or not rec.get("Rate (%)"):
            continue
        d = datetime.strptime(rec["Effective Date"], "%m/%d/%Y").date()
        rows.append([d.isoformat(), rec["Rate (%)"]])
    rows.sort()
    write_csv("effr_daily.csv", ["date", "effr_pct"], rows)


def bls_cpi(first_year: int = 2018) -> None:
    series = "CUUR0000SA0"  # CPI-U, U.S. city average, all items, not seasonally adjusted
    rows = []
    url = (
        f"https://api.bls.gov/publicAPI/v2/timeseries/data/{series}"
        f"?startyear={first_year}&endyear={END.year}"
    )
    payload = json.loads(get(url))
    for item in payload["Results"]["series"][0]["data"]:
        if item["period"].startswith("M") and item["period"] != "M13" and item["value"] not in ("-", ""):
            month = int(item["period"][1:])
            rows.append([f"{int(item['year']):04d}-{month:02d}", item["value"]])
    rows.sort()
    write_csv("cpi_u_index_monthly.csv", ["month", "cpi_u_index"], rows)


def eia_wti() -> None:
    import xlrd  # optional dependency, only for this fetch

    book = xlrd.open_workbook(file_contents=get("https://www.eia.gov/dnav/pet/hist_xls/RWTCd.xls", 120))
    sheet = book.sheet_by_name("Data 1")
    rows = []
    for r in range(3, sheet.nrows):
        d, v = sheet.cell_value(r, 0), sheet.cell_value(r, 1)
        if v in ("", None):
            continue
        day = xlrd.xldate.xldate_as_datetime(d, book.datemode).date()
        if day.year >= 2018:
            rows.append([day.isoformat(), f"{float(v):.2f}"])
    rows.sort()
    write_csv("wti_spot_daily.csv", ["date", "wti_usd_per_barrel"], rows)


def coinbase_daily(product: str, name: str, col: str, first: date) -> None:
    rows = {}
    cur = first
    while cur <= END:
        stop = min(cur + timedelta(days=299), END)
        start_s = datetime(cur.year, cur.month, cur.day, tzinfo=timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        end_s = datetime(stop.year, stop.month, stop.day, 23, 59, 59, tzinfo=timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        url = (
            f"https://api.exchange.coinbase.com/products/{product}/candles"
            f"?granularity=86400&start={start_s}&end={end_s}"
        )
        for ts, _low, _high, _open, close, _vol in json.loads(get(url)):
            day = datetime.fromtimestamp(int(ts), tz=timezone.utc).date()
            if day < datetime.now(timezone.utc).date():  # skip the still-open UTC day
                rows[day] = close
        cur = stop + timedelta(days=1)
        time.sleep(0.3)
    write_csv(name, ["date", col], [[d.isoformat(), f"{rows[d]:.2f}"] for d in sorted(rows)])


if __name__ == "__main__":
    treasury_par_yields()
    nyfed_effr()
    nyfed_sofr()
    bls_cpi()
    eia_wti()
    coinbase_daily("BTC-USD", "btc_usd_daily.csv", "close_usd", date(2017, 1, 1))
    coinbase_daily("ETH-USD", "eth_usd_daily.csv", "close_usd", date(2018, 1, 1))
