"""Line chart of the 10-year minus 2-year Treasury spread, with inversion shaded in red."""
from __future__ import annotations

from _common import MATURITIES, OUT, fmt_date, read_treasury, year_ticks

import market_charts as mc


def main():
    rows = read_treasury()
    i2, i10 = MATURITIES.index("2Yr"), MATURITIES.index("10Yr")
    xs = [r[0] for r in rows]
    spread = [round(r[1][i10] - r[1][i2], 2) for r in rows]
    inverted = [i for i, v in enumerate(spread) if v < 0]
    first, last = xs[inverted[0]], xs[inverted[-1]]
    low_i = min(range(len(spread)), key=lambda i: spread[i])
    minus = "\u2212"
    fig, ax = mc.figure(
        f"The 2s10s curve was inverted for {len(inverted)} trading days",
        "10-year yield minus 2-year yield, daily, in percentage points.",
        callouts=[
            ("red", f"First inverted {fmt_date(first)}, last {fmt_date(last)}; low {minus}{abs(spread[low_i]):.2f} pp on {fmt_date(xs[low_i])}"),
            ("teal", f"Latest: {spread[-1]:+.2f} pp on {fmt_date(xs[-1])}"),
        ],
        source="Source: U.S. Department of the Treasury, Daily Treasury Par Yield Curve Rates. Spread calculated by the author.",
        size="wide",
    )
    mc.line(ax, xs, {"2s10s": spread}, colors=[mc.NAVY], yfmt=mc.fmt("num", 1))
    ax.fill_between(xs, spread, 0, where=[v < 0 for v in spread], color=mc.RED, alpha=0.28, lw=0,
                    interpolate=True, zorder=2)
    ax.set_yticks([-1.0, -0.5, 0.0, 0.5, 1.0])
    mc.baseline(ax)
    year_ticks(ax, 2022, 2026)
    mc.fit_left(ax)
    paths = mc.save(fig, "Treasury 2s10s Spread", date=xs[-1], outdir=str(OUT))
    print("wrote", *paths)


if __name__ == "__main__":
    main()
