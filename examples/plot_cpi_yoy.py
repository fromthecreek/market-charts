"""Column chart of consumer price inflation, year over year, with the peak month in red."""
from __future__ import annotations

import csv
from datetime import date

from _common import DATA, OUT

import market_charts as mc

MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]


def load_index():
    with (DATA / "cpi_u_index_monthly.csv").open(newline="") as f:
        return {r["month"]: float(r["cpi_u_index"]) for r in csv.DictReader(f)}


def yoy(idx):
    out = {}
    for m, v in idx.items():
        prior = f"{int(m[:4]) - 1}-{m[5:]}"
        if prior in idx:
            out[m] = (v / idx[prior] - 1) * 100
    return out


def main():
    rates = yoy(load_index())
    # Nov 2025 to Sep 2026: the longest recent run with no gap. Oct 2025 has no published value,
    # so Oct 2025 and Oct 2026 year over year cannot be calculated.
    months = [m for m in sorted(rates) if "2025-11" <= m <= "2026-09"]
    vals = [rates[m] for m in months]
    cats = [f"{MONTHS[int(m[5:]) - 1]}\n{m[:4]}" if (m[5:] == "01" or i == 0) else MONTHS[int(m[5:]) - 1]
            for i, m in enumerate(months)]
    peak = max(range(len(vals)), key=lambda i: vals[i])
    colors = [mc.RED if i == peak else mc.NAVY for i in range(len(vals))]
    labels = [f"{v:.2f}%" for v in vals]
    fig, ax = mc.figure(
        f"Inflation peaked in {MONTHS[int(months[peak][5:]) - 1]} {months[peak][:4]}",
        "U.S. CPI-U, all items, year over year. No Oct 2025 value exists, so Oct 2025 and Oct 2026 are left out.",
        callouts=[
            ("red", f"Peak: {vals[peak]:.2f}% in {MONTHS[int(months[peak][5:]) - 1]} {months[peak][:4]}"),
            ("teal", f"Latest available: {vals[-1]:.2f}% in Sep 2026"),
        ],
        source="Source: U.S. Bureau of Labor Statistics, CPI-U, series CUUR0000SA0, not seasonally adjusted. Year over year calculated by the author.",
        size="wide",
        plot_bottom=1.0,
    )
    mc.column(ax, cats, vals, colors=colors, labels=labels, yfmt=mc.fmt("pct", 0), width=0.62)
    mc.fit_left(ax)
    paths = mc.save(fig, "CPI Inflation Year over Year", date=date(2026, 9, 30), outdir=str(OUT))
    print("wrote", *paths)


if __name__ == "__main__":
    main()
