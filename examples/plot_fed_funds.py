"""Line chart of the New York Fed effective federal funds rate."""
from __future__ import annotations

import csv
import sys
from datetime import date, datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import market_charts as mc

DATA = ROOT / "data" / "effr_daily.csv"
OUT = ROOT / "docs"
AS_OF = date(2026, 12, 3)


def load_series(path: Path):
    xs, ys = [], []
    with path.open(newline="") as f:
        for row in csv.DictReader(f):
            xs.append(datetime.fromisoformat(row["date"]).date())
            ys.append(float(row["effr_pct"]))
    return xs, ys


def main():
    xs, ys = load_series(DATA)
    last = ys[-1]
    fig, ax = mc.figure(
        "Effective federal funds rate",
        "Daily rate, Jan 2, 2015 to Dec 3, 2026.",
        callouts=[("teal", f"Latest: {last:.2f}% on Dec 3, 2026")],
        source="Source: Federal Reserve Bank of New York, Effective Federal Funds Rate (EFFR).",
    )
    mc.line(
        ax,
        xs,
        {"EFFR": ys},
        colors=[mc.NAVY],
        end_labels={"EFFR": f"{last:.2f}%"},
        yfmt=mc.fmt("pct", 1),
        area=True,
    )
    # Year ticks only, so a 12-year daily series stays readable
    years = [date(y, 1, 1) for y in range(2015, 2027, 2)]
    ax.set_xticks(years)
    ax.set_xticklabels([str(d.year) for d in years])
    mc.fit_left(ax)
    paths = mc.save(fig, "Effective Federal Funds Rate", date=AS_OF, outdir=str(OUT))
    print("wrote", *paths)


if __name__ == "__main__":
    main()
