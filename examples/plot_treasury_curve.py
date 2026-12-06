"""Two Treasury yield curves on one chart: the latest curve and the curve one year earlier."""
from __future__ import annotations

from _common import MATURITY_LABELS, OUT, fmt_date, on_or_before, read_treasury

import market_charts as mc


def main():
    rows = read_treasury()
    d_now, now = rows[-1]
    d_then, then = on_or_before(rows, d_now.replace(year=d_now.year - 1))
    i2, i10 = 5, 9
    fig, ax = mc.figure(
        "Treasury yield curve",
        "Par yields by maturity, now and one year earlier.",
        callouts=[
            ("teal", f"10-year: {now[i10]:.2f}% now, {then[i10]:.2f}% a year earlier"),
            ("teal", f"2-year: {now[i2]:.2f}% now, {then[i2]:.2f}% a year earlier"),
        ],
        legend=[(mc.NAVY, fmt_date(d_now)), (mc.TEAL, fmt_date(d_then))],
        source="Source: U.S. Department of the Treasury, Daily Treasury Par Yield Curve Rates.",
        size="wide",
    )
    x = list(range(len(MATURITY_LABELS)))
    mc.line(ax, x, {"now": now, "then": then}, colors=[mc.NAVY, mc.TEAL], yfmt=mc.fmt("pct", 1))
    ax.set_xticks(x)
    ax.set_xticklabels(MATURITY_LABELS)
    ax.set_xlim(-0.4, len(x) - 0.6)
    ax.set_ylim(3.0, 6.0)
    mc.fit_left(ax)
    paths = mc.save(fig, "Treasury Yield Curve", date=d_now, outdir=str(OUT))
    print("wrote", *paths)


if __name__ == "__main__":
    main()
