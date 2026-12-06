"""Horizontal bars: 12-month change in Treasury yields by maturity, in basis points."""
from __future__ import annotations

from _common import MATURITY_LABELS, OUT, fmt_date, on_or_before, read_treasury

import market_charts as mc


def main():
    rows = read_treasury()
    d_now, now = rows[-1]
    d_then, then = on_or_before(rows, d_now.replace(year=d_now.year - 1))
    changes = [round((a - b) * 100) for a, b in zip(now, then)]
    biggest = max(range(len(changes)), key=lambda i: changes[i])
    # RED marks the story: the maturity with the largest move. Other bars stay teal.
    colors = [mc.RED if i == biggest else mc.TEAL for i in range(len(changes))]
    labels = [f"{c:+d} bp".replace("-", "\u2212") for c in changes]
    fig, ax = mc.figure(
        "Treasury yields rose at every maturity" if min(changes) > 0 else "Treasury yield changes by maturity",
        f"Change in par yield, {fmt_date(d_then)} to {fmt_date(d_now)}, in basis points.",
        callouts=[("red", f"Largest move: {MATURITY_LABELS[biggest]}, {labels[biggest]}")],
        source="Source: U.S. Department of the Treasury, Daily Treasury Par Yield Curve Rates.",
        size="wide",
    )
    mc.hbar(ax, MATURITY_LABELS, changes, colors=colors, labels=labels, xfmt=mc.fmt("num", 0))
    paths = mc.save(fig, "Treasury Yield Change by Maturity", date=d_now, outdir=str(OUT))
    print("wrote", *paths)


if __name__ == "__main__":
    main()
