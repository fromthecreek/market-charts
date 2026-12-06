"""Two daily overnight rates on one chart: SOFR and the effective federal funds rate."""
from __future__ import annotations

from _common import OUT, fmt_date, read_series, year_ticks

import market_charts as mc


def main():
    sx, sy = read_series("sofr_daily.csv", "sofr_pct")
    ex, ey = read_series("effr_daily.csv", "effr_pct", start=sx[0])
    # Align on the dates both series share so the two lines have the same x values.
    common = sorted(set(sx) & set(ex))
    s_by, e_by = dict(zip(sx, sy)), dict(zip(ex, ey))
    xs = common
    s = [s_by[d] for d in xs]
    e = [e_by[d] for d in xs]
    gap_bp = round((s[-1] - e[-1]) * 100)
    fig, ax = mc.figure(
        "SOFR and the federal funds rate move together",
        f"Daily rates, {fmt_date(xs[0])} to {fmt_date(xs[-1])}.",
        callouts=[("teal", f"{fmt_date(xs[-1])}: SOFR {s[-1]:.2f}%, EFFR {e[-1]:.2f}%, gap {gap_bp} bp")],
        legend=[(mc.NAVY, "SOFR"), (mc.TEAL, "EFFR")],
        source="Source: Federal Reserve Bank of New York, SOFR and Effective Federal Funds Rate (EFFR).",
        size="wide",
    )
    mc.line(ax, xs, {"SOFR": s, "EFFR": e}, colors=[mc.NAVY, mc.TEAL], yfmt=mc.fmt("pct", 0))
    year_ticks(ax, 2019, 2026)
    mc.fit_left(ax)
    paths = mc.save(fig, "SOFR vs EFFR", date=xs[-1], outdir=str(OUT))
    print("wrote", *paths)


if __name__ == "__main__":
    main()
