"""Column chart of calendar-year average effective federal funds rate."""
from __future__ import annotations

import csv
import sys
from collections import defaultdict
from datetime import date, datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import market_charts as mc

DATA = ROOT / "data" / "effr_daily.csv"
OUT = ROOT / "docs"
AS_OF = date(2026, 12, 3)


def yearly_averages(path: Path):
    buckets = defaultdict(list)
    with path.open(newline="") as f:
        for row in csv.DictReader(f):
            d = datetime.fromisoformat(row["date"]).date()
            buckets[d.year].append(float(row["effr_pct"]))
    years = sorted(buckets)
    avgs = [sum(buckets[y]) / len(buckets[y]) for y in years]
    return years, avgs


def main():
    years, avgs = yearly_averages(DATA)
    cats = [str(y) for y in years]
    labels = [f"{v:.2f}%" for v in avgs]
    colors = [mc.NAVY] * (len(avgs) - 1) + [mc.TEAL]
    fig, ax = mc.figure(
        "Average federal funds rate by year",
        "Calendar-year average of the daily effective rate. 2026 is a partial year through Dec 3.",
        callouts=[("teal", f"2026 partial-year average: {avgs[-1]:.2f}%")],
        source="Source: Author calculation from Federal Reserve Bank of New York EFFR, Jan 2, 2015 to Dec 3, 2026.",
        size="wide",
    )
    mc.column(
        ax,
        cats,
        avgs,
        colors=colors,
        labels=labels,
        yfmt=mc.fmt("pct", 0),
        width=0.62,
    )
    mc.fit_left(ax)
    paths = mc.save(fig, "Average Federal Funds Rate by Year", date=AS_OF, outdir=str(OUT))
    print("wrote", *paths)


if __name__ == "__main__":
    main()
