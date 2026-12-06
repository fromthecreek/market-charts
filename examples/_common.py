"""Small helpers shared by the example scripts. Reads only the bundled CSV files."""
from __future__ import annotations

import csv
import sys
from datetime import date, datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

DATA = ROOT / "data"
OUT = ROOT / "docs"

MATURITIES = ["1Mo", "2Mo", "3Mo", "6Mo", "1Yr", "2Yr", "3Yr", "5Yr", "7Yr", "10Yr", "20Yr", "30Yr"]
MATURITY_LABELS = ["1 mo", "2 mo", "3 mo", "6 mo", "1 yr", "2 yr", "3 yr", "5 yr", "7 yr", "10 yr", "20 yr", "30 yr"]


def fmt_date(d: date) -> str:
    """Dec 3, 2026 (no zero padding, works on every platform)."""
    return f"{d:%b} {d.day}, {d.year}"


def read_series(name: str, value_col: str, date_col: str = "date", start: date | None = None):
    """Return (dates, values) from data/<name>, skipping blank values."""
    xs, ys = [], []
    with (DATA / name).open(newline="") as f:
        for row in csv.DictReader(f):
            if row[value_col] in ("", None):
                continue
            d = datetime.fromisoformat(row[date_col]).date()
            if start and d < start:
                continue
            xs.append(d)
            ys.append(float(row[value_col]))
    return xs, ys


def read_treasury():
    """Return a list of (date, [12 par yields in percent]) in maturity order."""
    out = []
    with (DATA / "treasury_par_yields_daily.csv").open(newline="") as f:
        for row in csv.DictReader(f):
            out.append((datetime.fromisoformat(row["date"]).date(), [float(row[m]) for m in MATURITIES]))
    return out


def on_or_before(rows, d: date):
    """Last (date, values) row on or before d."""
    best = None
    for r in rows:
        if r[0] <= d:
            best = r
    if best is None:
        raise ValueError(f"no data on or before {d}")
    return best


def year_ticks(ax, first_year: int, last_year: int, step: int = 1):
    years = [date(y, 1, 1) for y in range(first_year, last_year + 1, step)]
    ax.set_xticks(years)
    ax.set_xticklabels([str(d.year) for d in years])
