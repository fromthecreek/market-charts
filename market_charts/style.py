"""Clean matplotlib house style for market charts.

Every chart gets the same frame:
  title (bold navy)  ->  navy+red rule  ->  subtitle (gray)  ->  optional callout pills
  plot area (light grid, no box)  ->  footer: source (left), credit (right)

The default credit is "market-charts". Pass credit="" to hide the right-side footer.

Usage
-----
    import market_charts as mc

    fig, ax = mc.figure(
        "Title",
        "Subtitle",
        callouts=[("teal", "..."), ("red", "...")],
        source="Source: Federal Reserve Bank of New York, Effective Federal Funds Rate (EFFR).",
    )
    mc.column(ax, ["A", "B"], [1.2, 3.4], colors=[mc.TEAL, mc.NAVY])
    mc.save(fig, "Title", date="2026-12-06")
"""
from __future__ import annotations

import datetime as _dt
import logging
import os
import re

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle
from matplotlib.lines import Line2D
from matplotlib.ticker import FuncFormatter

# --- Palette ----------------------------------------------------------------
MINT = "#9AEFDF"
TEAL = "#44C1C1"
NAVY = "#0F2A36"
GRAY = "#999999"
RED = "#F8130E"

# Tints used only for pill backgrounds (never for data marks)
TINT = {"teal": "#E3F6F5", "mint": "#EBFBF8", "red": "#FDE3E2", "gray": "#F0F0F0", "navy": NAVY}
DOT = {"teal": TEAL, "mint": MINT, "red": RED, "gray": GRAY, "navy": NAVY}

# Text tokens
INK = NAVY            # titles, category labels, values
INK_2 = "#5C6970"     # subtitle
INK_3 = GRAY          # axis ticks, source line
GRID = "#E6E9EA"

# Fixed series order for multi-series charts. RED is reserved for the
# negative / "this is the story" highlight and is never series #5.
SERIES = [NAVY, TEAL, MINT, GRAY]

# --- Type scale (pt) --------------------------------------------------------
FS_TITLE, FS_SUB, FS_CALLOUT, FS_TICK, FS_CAT, FS_VALUE, FS_FOOT = 20, 11.5, 11, 10, 11, 11, 9

SIZES = {                       # width x height, inches (rendered at 200 dpi)
    "standard": (8.0, 5.6),     # docs / memos  (1600 x 1120 px)
    "wide": (10.0, 5.6),        # wide doc figure
    "slide": (13.333, 7.5),     # full 16:9 slide
}

logging.getLogger("matplotlib.font_manager").setLevel(logging.ERROR)  # quiet Arial fallback on Linux

plt.rcParams.update({
    "font.family": ["Arial", "Liberation Sans", "DejaVu Sans"],  # Liberation Sans = Arial metrics
    "font.size": 10,
    "text.parse_math": False,          # so "$" in labels prints literally
    "svg.fonttype": "none",            # keep text as editable Arial text in SVG
    "pdf.fonttype": 42,
    "axes.unicode_minus": True,
    "figure.facecolor": "white",
    "axes.facecolor": "white",
})

# --- Layout constants (inches) ----------------------------------------------
PAD_X = 0.22
TITLE_TOP = 0.22
RULE_GAP = 0.10
SUB_GAP = 0.16
PILL_H = 0.34
PILL_GAP = 0.08
FOOT_H = 0.42


def _fy(fig, inches_from_top):
    return 1 - inches_from_top / fig.get_figheight()


def _fx(fig, inches_from_left):
    return inches_from_left / fig.get_figwidth()


def _text_height_in(fig, t):
    fig.canvas.draw()
    bb = t.get_window_extent(fig.canvas.get_renderer())
    return bb.height / fig.dpi


def _pill(fig, x_in, y_in, text, kind):
    """Rounded pill with a colored dot, anchored at top-left (inches)."""
    h = PILL_H
    pad_in = 0.55 * FS_CALLOUT / 72
    t = fig.text(_fx(fig, x_in + pad_in), _fy(fig, y_in + h / 2), "\u2003\u2002" + text, fontsize=FS_CALLOUT,
                 color=INK, va="center", ha="left",
                 bbox=dict(boxstyle="round,pad=0.55,rounding_size=0.95", facecolor=TINT[kind], edgecolor="none"))
    fig.canvas.draw()
    bb = t.get_window_extent(fig.canvas.get_renderer())
    fig.add_artist(Line2D([_fx(fig, x_in + pad_in + 0.1)], [_fy(fig, y_in + h / 2)], marker="o",
                          markersize=7, color=DOT[kind], transform=fig.transFigure, linestyle="", zorder=5))
    return bb.width / fig.dpi


def figure(title, subtitle=None, callouts=None, source="",
           credit="market-charts", size="standard", legend=None,
           plot_left=0.62, plot_right=0.28, plot_bottom=0.85):
    """Create a figure with the house-style frame and return (fig, ax).

    callouts: list of (kind, text) pills under the subtitle; kind in teal|red|mint|gray|navy.
    legend:   list of (color, label) for multi-series charts, drawn as a dot row above the plot.
    source:   left footer text. Pass a full citation, for example "Source: ...".
    credit:   right footer text. Defaults to "market-charts". Pass "" to hide it.
    """
    w, h = SIZES[size] if isinstance(size, str) else size
    fig = plt.figure(figsize=(w, h), dpi=200)

    y = TITLE_TOP
    t = fig.text(_fx(fig, PAD_X), _fy(fig, y), title, fontsize=FS_TITLE, fontweight="bold",
                 color=INK, va="top", ha="left")
    y += _text_height_in(fig, t) + RULE_GAP
    # Signature rule: short navy bar + red tip
    fig.add_artist(Line2D([_fx(fig, PAD_X), _fx(fig, PAD_X + 0.42)], [_fy(fig, y)] * 2,
                          color=NAVY, linewidth=2.2, solid_capstyle="butt"))
    fig.add_artist(Line2D([_fx(fig, PAD_X + 0.42), _fx(fig, PAD_X + 0.56)], [_fy(fig, y)] * 2,
                          color=RED, linewidth=2.2, solid_capstyle="butt"))
    y += SUB_GAP
    if subtitle:
        s = fig.text(_fx(fig, PAD_X), _fy(fig, y), subtitle, fontsize=FS_SUB, color=INK_2,
                     va="top", ha="left")
        y += _text_height_in(fig, s) + 0.16
    for kind, txt in (callouts or []):
        _pill(fig, PAD_X, y, txt, kind)
        y += PILL_H + PILL_GAP
    if legend:
        x = PAD_X
        y += 0.06
        for color, label in legend:
            fig.add_artist(Line2D([_fx(fig, x + 0.06)], [_fy(fig, y + 0.1)], marker="o", markersize=7,
                                  color=color, transform=fig.transFigure, linestyle=""))
            lt = fig.text(_fx(fig, x + 0.18), _fy(fig, y + 0.1), label, fontsize=FS_CALLOUT,
                          color=INK, va="center")
            fig.canvas.draw()
            x += 0.18 + lt.get_window_extent(fig.canvas.get_renderer()).width / fig.dpi + 0.3
        y += 0.2
    top = y + 0.30

    # Footer
    fig.text(_fx(fig, PAD_X), FOOT_H / 2 / h, source, fontsize=FS_FOOT, color=INK_3, va="center")
    if credit:
        fig.text(1 - _fx(fig, PAD_X), FOOT_H / 2 / h, credit, fontsize=FS_FOOT + 0.5,
                 color=INK, va="center", ha="right")

    ax = fig.add_axes([_fx(fig, plot_left), (plot_bottom) / h,
                       1 - _fx(fig, plot_left + plot_right), 1 - (top + plot_bottom) / h])
    style_axes(ax)
    return fig, ax


def style_axes(ax, grid_axis="y"):
    for s in ("top", "right", "left", "bottom"):
        ax.spines[s].set_visible(False)
    ax.grid(False)
    ax.grid(axis=grid_axis, color=GRID, linewidth=0.9)
    ax.set_axisbelow(True)
    ax.tick_params(length=0, colors=INK_3, labelsize=FS_TICK, pad=8)
    ax.tick_params(axis="x" if grid_axis == "y" else "y", colors=INK_2, labelsize=FS_CAT, pad=10)
    for lbl in (ax.get_xticklabels() if grid_axis == "y" else ax.get_yticklabels()):
        lbl.set_color(INK_2)


def baseline(ax, value=0, axis="y"):
    (ax.axhline if axis == "y" else ax.axvline)(value, color="#C9CFD1", linewidth=1, zorder=1)


def fmt(kind="pct", decimals=0):
    """Tick formatter: 'pct' -> 3%, 'usd_b' -> $3B, 'usd_t' -> $3T, 'usd' -> $3, 'num' -> 3,000, 'x' -> 3x.
    Negatives get a true minus before the currency sign (\\u2212$20B)."""
    body = {
        "pct": lambda a: f"{a:,.{decimals}f}%",
        "usd_b": lambda a: f"${a:,.{decimals}f}B",
        "usd_t": lambda a: f"${a:,.{decimals}f}T",
        "usd": lambda a: f"${a:,.{decimals}f}",
        "num": lambda a: f"{a:,.{decimals}f}",
        "x": lambda a: f"{a:,.{decimals}f}x",
    }[kind]

    def f(v, _):
        if abs(v) < 1e-12:
            return "0" + ("%" if kind == "pct" else "")
        return ("\u2212" if v < 0 else "") + body(abs(v))
    return FuncFormatter(f)


def fit_left(ax, min_in=0.62):
    """Shift the plot's left edge so the y tick labels never clip."""
    fig = ax.figure
    fig.canvas.draw()
    r = fig.canvas.get_renderer()
    wmax = max((t.get_window_extent(r).width for t in ax.get_yticklabels() if t.get_text()), default=0) / fig.dpi
    left_in = max(min_in, PAD_X + wmax + 0.14)
    pos = ax.get_position()
    right = pos.x1
    ax.set_position([_fx(fig, left_in), pos.y0, right - _fx(fig, left_in), pos.height])


# --- Marks ------------------------------------------------------------------
def _px_to_data(ax, px):
    fig = ax.figure
    bb = ax.get_window_extent(fig.canvas.get_renderer())
    (x0, x1), (y0, y1) = ax.get_xlim(), ax.get_ylim()
    return px * (x1 - x0) / bb.width, px * (y1 - y0) / bb.height


def _rbar(ax, x, y0, w, h, color, r_px=7, square_base=True, horizontal=False, z=3):
    """Bar with rounded data-end. (x,y0) is the base; h may be negative. Call after limits are set."""
    ax.figure.canvas.draw()
    rx, ry = _px_to_data(ax, r_px * ax.figure.dpi / 100)
    if horizontal:   # swap roles: x is category center (y-axis), y0/h along x
        cx, cy, bw, bh = y0 + min(h, 0), x - w / 2, abs(h), w
        rs, asp = rx, ry / rx
    else:
        cx, cy, bw, bh = x - w / 2, y0 + min(h, 0), w, abs(h)
        rs, asp = rx, ry / rx
    rs = min(rs, (bw if not horizontal else bw) / 2)
    ax.add_patch(FancyBboxPatch((cx, cy), bw, bh, boxstyle=f"round,pad=0,rounding_size={rs}",
                                mutation_aspect=asp, facecolor=color, edgecolor="none", zorder=z))
    if square_base:  # cover the rounded corners at the baseline
        if horizontal:
            sx = cx if h >= 0 else cx + bw - min(bw / 2, rx * 2)
            ax.add_patch(Rectangle((sx, cy), min(bw / 2, rx * 2), bh, facecolor=color, edgecolor="none", zorder=z))
        else:
            sy = cy if h >= 0 else cy + bh - min(bh / 2, ry * 2)
            ax.add_patch(Rectangle((cx, sy), bw, min(bh / 2, ry * 2), facecolor=color, edgecolor="none", zorder=z))


def value_pill(ax, x, y, text, kind="teal", offset_px=10, ha="center", va="bottom"):
    """Pill-shaped value label. kind 'navy' = filled navy with white text (use for totals)."""
    filled = kind == "navy"
    return ax.annotate(
        text, (x, y), xytext=(0, offset_px if va == "bottom" else -offset_px) if ha == "center" else (offset_px, 0),
        textcoords="offset points", ha=ha, va=va if ha == "center" else "center",
        fontsize=FS_VALUE, fontweight="bold", color="white" if filled else INK, zorder=6,
        bbox=dict(boxstyle="round,pad=0.42,rounding_size=0.85", facecolor=TINT[kind], edgecolor="none"))


def _kind_for(color):
    return {TEAL: "teal", MINT: "mint", RED: "red", GRAY: "gray", NAVY: "navy"}.get(color, "gray")


def column(ax, cats, vals, colors=None, labels=None, ylim=None, width=0.55, yfmt=None, pills=True):
    colors = colors or [NAVY] * len(vals)
    lo = min(0, min(vals)); hi = max(0, max(vals))
    ax.set_xlim(-0.6, len(cats) - 0.4)
    ax.set_ylim(*(ylim or (lo * 1.25 if lo < 0 else 0, hi * 1.22)))
    for i, (v, c) in enumerate(zip(vals, colors)):
        _rbar(ax, i, 0, width, v, c)
        if pills and labels is not None and labels[i]:
            value_pill(ax, i, v, labels[i], _kind_for(c), va="bottom" if v >= 0 else "top")
    ax.set_xticks(range(len(cats)), cats)
    if yfmt: ax.yaxis.set_major_formatter(yfmt)
    if lo < 0: baseline(ax)
    style_axes(ax)


def hbar(ax, cats, vals, colors=None, labels=None, xlim=None, height=0.55, xfmt=None):
    """Horizontal bars, first category on top. Labels sit at the bar tip as pills."""
    colors = colors or [NAVY] * len(vals)
    n = len(cats)
    lo = min(0, min(vals)); hi = max(0, max(vals))
    ax.set_ylim(-0.6, n - 0.4)
    ax.set_xlim(*(xlim or (lo * 1.3 if lo < 0 else 0, hi * 1.25)))
    ax.set_yticks(range(n), cats[::-1])
    if xfmt: ax.xaxis.set_major_formatter(xfmt)
    style_axes(ax, grid_axis="x")
    fit_left(ax)                      # size the plot before drawing px-based corners
    if lo < 0: baseline(ax, axis="x")
    for i, (v, c) in enumerate(zip(vals, colors)):
        yi = n - 1 - i
        _rbar(ax, yi, 0, height, v, c, horizontal=True)
        if labels is not None and labels[i]:
            value_pill(ax, v, yi, labels[i], _kind_for(c), ha="left" if v >= 0 else "right",
                       offset_px=8 if v >= 0 else -8)


def waterfall(ax, cats, steps, total_label, step_labels, colors=None, ylim=None, width=0.55, yfmt=None):
    """Contribution waterfall: steps then a total bar. Positive steps teal, negative red, total navy."""
    total = sum(steps)
    colors = colors or [TEAL if s >= 0 else RED for s in steps] + [NAVY]
    run, tops = 0, []
    for s in steps:
        tops.append((run, run + s)); run += s
    hi = max(max(a, b) for a, b in tops + [(0, total)])
    ax.set_xlim(-0.6, len(cats) - 0.4)
    ax.set_ylim(*(ylim or (0, hi * 1.2)))
    for i, ((a, b), c) in enumerate(zip(tops, colors)):
        _rbar(ax, i, a, width, b - a, c, square_base=(a == 0))
        value_pill(ax, i, max(a, b), step_labels[i], _kind_for(c))
        ax.plot([i + width / 2, i + 1 - width / 2], [b, b], color="#B9C0C3", lw=1, ls=(0, (3, 3)), zorder=2)
    i = len(steps)
    _rbar(ax, i, 0, width, total, colors[-1])
    value_pill(ax, i, total, total_label, "navy")
    ax.set_xticks(range(len(cats)), cats)
    if yfmt: ax.yaxis.set_major_formatter(yfmt)
    style_axes(ax)


def line(ax, x, series, colors=None, end_labels=None, yfmt=None, ylim=None, area=False):
    """series: dict name -> values. end_labels: dict name -> pill text at the last point."""
    colors = colors or SERIES
    for (name, ys), c in zip(series.items(), colors):
        ax.plot(x, ys, color=c, lw=2.2, solid_capstyle="round", solid_joinstyle="round", zorder=3)
        if area:
            ax.fill_between(x, ys, color=c, alpha=0.10, lw=0, zorder=2)
        ax.plot([x[-1]], [ys[-1]], "o", ms=7, color=c, mec="white", mew=2, zorder=4)
        if end_labels and name in end_labels:
            value_pill(ax, x[-1], ys[-1], end_labels[name], _kind_for(c), ha="left", offset_px=9)
    if ylim: ax.set_ylim(*ylim)
    if yfmt: ax.yaxis.set_major_formatter(yfmt)
    style_axes(ax)


# --- Output -----------------------------------------------------------------
def filename(title, date=None):
    """Date-stamped file stem: YYYY_MM_DD_Title."""
    d = _dt.date.fromisoformat(date) if isinstance(date, str) else (date or _dt.date.today())
    clean = re.sub(r"[^A-Za-z0-9]+", "_", title.replace("&", "")).strip("_")
    return f"{d:%Y_%m_%d}_{clean}"


def save(fig, title, date=None, outdir="out", formats=("png",)):
    os.makedirs(outdir, exist_ok=True)
    paths = []
    for ext in formats:
        p = os.path.join(outdir, f"{filename(title, date)}.{ext}")
        fig.savefig(p, facecolor="white")
        paths.append(p)
    plt.close(fig)
    return paths
