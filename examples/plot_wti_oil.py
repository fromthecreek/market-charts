"""Line chart of WTI crude oil spot prices, with the April 2020 negative price in red."""
from __future__ import annotations

from _common import OUT, fmt_date, read_series, year_ticks

import market_charts as mc


def main():
    xs, ys = read_series("wti_spot_daily.csv", "wti_usd_per_barrel")
    low_i = min(range(len(ys)), key=lambda i: ys[i])
    fig, ax = mc.figure(
        "WTI crude oil, spot price",
        f"Dollars per barrel, daily, {fmt_date(xs[0])} to {fmt_date(xs[-1])}.",
        callouts=[("teal", f"Latest: ${ys[-1]:.2f} on {fmt_date(xs[-1])}")],
        source="Source: U.S. Energy Information Administration, Cushing, OK WTI Spot Price FOB.",
        size="wide",
        plot_right=0.5,
    )
    mc.line(ax, xs, {"WTI": ys}, colors=[mc.NAVY], yfmt=mc.fmt("usd", 0), area=True)
    ax.set_ylim(-60, 160)
    mc.baseline(ax)
    ax.plot([xs[low_i]], [ys[low_i]], "o", ms=8, color=mc.RED, mec="white", mew=2, zorder=5)
    mc.value_pill(ax, xs[low_i], ys[low_i], f"\u2212${abs(ys[low_i]):.2f} on {fmt_date(xs[low_i])}",
                  "red", ha="left", offset_px=12)
    year_ticks(ax, 2018, 2026)
    mc.fit_left(ax)
    paths = mc.save(fig, "WTI Crude Oil Spot Price", date=xs[-1], outdir=str(OUT))
    print("wrote", *paths)


if __name__ == "__main__":
    main()
