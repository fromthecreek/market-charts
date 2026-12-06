"""Two crypto assets rebased to 100 on the same day."""
from __future__ import annotations

from datetime import date

from _common import OUT, fmt_date, read_series, year_ticks

import market_charts as mc

BASE = date(2022, 1, 3)


def main():
    bx, by = read_series("btc_usd_daily.csv", "close_usd", start=BASE)
    ex, ey = read_series("eth_usd_daily.csv", "close_usd", start=BASE)
    b_by, e_by = dict(zip(bx, by)), dict(zip(ex, ey))
    xs = sorted(set(bx) & set(ex))
    btc = [b_by[d] / b_by[xs[0]] * 100 for d in xs]
    eth = [e_by[d] / e_by[xs[0]] * 100 for d in xs]
    fig, ax = mc.figure(
        "Ether has lagged bitcoin since 2022",
        f"Daily closes rebased to 100 on {fmt_date(xs[0])}.",
        callouts=[("teal", f"{fmt_date(xs[-1])}: BTC {btc[-1]:.0f}, ETH {eth[-1]:.0f}")],
        legend=[(mc.NAVY, "BTC-USD"), (mc.TEAL, "ETH-USD")],
        source="Source: Coinbase Exchange, BTC-USD and ETH-USD daily closes. Rebased by the author.",
        size="wide",
        plot_right=1.0,
    )
    mc.line(ax, xs, {"BTC": btc, "ETH": eth}, colors=[mc.NAVY, mc.TEAL],
            end_labels={"BTC": f"{btc[-1]:.0f}", "ETH": f"{eth[-1]:.0f}"}, yfmt=mc.fmt("num", 0))
    year_ticks(ax, 2022, 2026)
    mc.fit_left(ax)
    paths = mc.save(fig, "ETH vs BTC Rebased", date=xs[-1], outdir=str(OUT))
    print("wrote", *paths)


if __name__ == "__main__":
    main()
