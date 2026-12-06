"""Line chart of the Coinbase BTC-USD daily close."""
from __future__ import annotations

import csv
import sys
from datetime import date, datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import market_charts as mc

DATA = ROOT / "data" / "btc_usd_daily.csv"
OUT = ROOT / "docs"
AS_OF = date(2026, 12, 5)


def load_series(path: Path):
    xs, ys = [], []
    with path.open(newline="") as f:
        for row in csv.DictReader(f):
            xs.append(datetime.fromisoformat(row["date"]).date())
            ys.append(float(row["close_usd"]))
    return xs, ys


def _usd(v: float) -> str:
    if v >= 1000:
        return f"${v:,.0f}"
    return f"${v:,.2f}"


def main():
    xs, ys = load_series(DATA)
    last = ys[-1]
    fig, ax = mc.figure(
        "Bitcoin price",
        "Coinbase BTC-USD daily close, Jan 1, 2017 to Dec 5, 2026.",
        callouts=[("teal", f"Latest close: {_usd(last)} on Dec 5, 2026")],
        source="Source: Coinbase Exchange, BTC-USD daily close.",
        size="wide",
        plot_right=1.15,
    )
    mc.line(
        ax,
        xs,
        {"BTC-USD": ys},
        colors=[mc.TEAL],
        end_labels={"BTC-USD": _usd(last)},
        yfmt=mc.fmt("usd", 0),
        area=True,
    )
    years = [date(y, 1, 1) for y in range(2017, 2027, 1)]
    ax.set_xticks(years)
    ax.set_xticklabels([str(d.year) for d in years])
    mc.fit_left(ax)
    paths = mc.save(fig, "Bitcoin Price", date=AS_OF, outdir=str(OUT))
    print("wrote", *paths)


if __name__ == "__main__":
    main()
