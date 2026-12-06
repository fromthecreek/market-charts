# market-charts

![CI](https://github.com/fromthecreek/market-charts/actions/workflows/ci.yml/badge.svg)

A clean matplotlib house style for market charts. One shared frame, one palette, and helpers for line, column, bar, and waterfall charts. Ten examples built from official public data.

Built with Grok.

## Install

From GitHub:

```bash
pip install "git+https://github.com/fromthecreek/market-charts.git"
```

From a local clone, for development:

```bash
git clone https://github.com/fromthecreek/market-charts.git
cd market-charts
pip install -e ".[test]"
pytest
```

Requires Python 3.10 or later and matplotlib 3.8 or later.

## Quick example

Run this from the repo root. It reads a bundled CSV file.

```python
import csv
from datetime import datetime

import market_charts as mc

with open("data/effr_daily.csv", newline="") as f:
    rows = list(csv.DictReader(f))
x = [datetime.fromisoformat(r["date"]).date() for r in rows]
y = [float(r["effr_pct"]) for r in rows]

fig, ax = mc.figure(
    "Effective federal funds rate",
    "Daily rate, Jan 2, 2015 to Dec 3, 2026.",
    callouts=[("teal", f"Latest: {y[-1]:.2f}%")],
    source="Source: Federal Reserve Bank of New York, Effective Federal Funds Rate (EFFR).",
)
mc.line(ax, x, {"EFFR": y}, colors=[mc.NAVY], yfmt=mc.fmt("pct", 1), area=True)
mc.save(fig, "Effective Federal Funds Rate", date="2026-12-03", outdir="out")
```

## Gallery

Every chart below comes from a script in `examples/` and a CSV file in `data/`. Run any script after install, for example `python examples/plot_treasury_curve.py`. The PNG files are written to `docs/`.

| Chart | Script | Data |
| --- | --- | --- |
| Effective federal funds rate (line) | `plot_fed_funds.py` | NY Fed EFFR |
| Average federal funds rate by year (columns) | `plot_fed_funds_annual.py` | NY Fed EFFR |
| SOFR and EFFR (two series) | `plot_sofr_vs_effr.py` | NY Fed SOFR, EFFR |
| Treasury yield curve (two series) | `plot_treasury_curve.py` | U.S. Treasury |
| Treasury yield change by maturity (horizontal bars, red highlight) | `plot_yield_changes.py` | U.S. Treasury |
| Treasury 2s10s spread (red inversion shading, callout pills) | `plot_2s10s_spread.py` | U.S. Treasury |
| CPI inflation, year over year (columns, red peak) | `plot_cpi_yoy.py` | BLS CPI-U |
| WTI crude oil (line, red negative price) | `plot_wti_oil.py` | EIA |
| Bitcoin price (line) | `plot_btc.py` | Coinbase |
| Ether vs bitcoin, rebased (two series) | `plot_eth_vs_btc.py` | Coinbase |

![Effective federal funds rate](docs/2026_12_03_Effective_Federal_Funds_Rate.png)

![Average federal funds rate by year](docs/2026_12_03_Average_Federal_Funds_Rate_by_Year.png)

![SOFR and the federal funds rate](docs/2026_12_03_SOFR_vs_EFFR.png)

![Treasury yield curve](docs/2026_12_03_Treasury_Yield_Curve.png)

![Treasury yield change by maturity](docs/2026_12_03_Treasury_Yield_Change_by_Maturity.png)

![Treasury 2s10s spread](docs/2026_12_03_Treasury_2s10s_Spread.png)

![CPI inflation year over year](docs/2026_09_30_CPI_Inflation_Year_over_Year.png)

![WTI crude oil spot price](docs/2026_12_01_WTI_Crude_Oil_Spot_Price.png)

![Bitcoin price](docs/2026_12_05_Bitcoin_Price.png)

![Ether vs bitcoin, rebased](docs/2026_12_05_ETH_vs_BTC_Rebased.png)

## API reference

### `figure(title, subtitle=None, callouts=None, source="", credit="market-charts", size="standard", legend=None, plot_left=0.62, plot_right=0.28, plot_bottom=0.85)`

Draws the frame and returns `(fig, ax)`.

- `title`, `subtitle`: bold navy title, then a gray subtitle under a short navy and red rule.
- `callouts`: list of `(kind, text)` pills under the subtitle. `kind` is `teal`, `red`, `mint`, `gray`, or `navy`.
- `source`: left footer text. Pass a full citation, such as `"Source: ..."`.
- `credit`: right footer text. Default `market-charts`. Pass `""` to hide it.
- `size`: `"standard"` (8.0 x 5.6 in), `"wide"` (10.0 x 5.6 in), `"slide"` (13.333 x 7.5 in), or a `(width, height)` tuple. Charts render at 200 dpi.
- `legend`: list of `(color, label)` drawn as a dot row above the plot.
- `plot_left`, `plot_right`, `plot_bottom`: plot margins in inches. Raise `plot_right` when you add end-of-line labels.

### Chart helpers

- `line(ax, x, series, colors=None, end_labels=None, yfmt=None, ylim=None, area=False)`: one or more lines. `series` is a dict of name to values. `end_labels` is a dict of name to pill text at the last point.
- `column(ax, cats, vals, colors=None, labels=None, ylim=None, width=0.55, yfmt=None, pills=True)`: vertical bars with rounded tops and optional value pills.
- `hbar(ax, cats, vals, colors=None, labels=None, xlim=None, height=0.55, xfmt=None)`: horizontal bars, first category on top.
- `waterfall(ax, cats, steps, total_label, step_labels, colors=None, ylim=None, width=0.55, yfmt=None)`: steps and a total bar. Positive steps are teal, negative are red, the total is navy.
- `value_pill(ax, x, y, text, kind="teal", offset_px=10, ha="center", va="bottom")`: a pill-shaped label at a data point.

### Utilities

- `fmt(kind="pct", decimals=0)`: tick formatter. `kind` is `pct`, `usd`, `usd_b`, `usd_t`, `num`, or `x`. Negative numbers use a true minus sign.
- `fit_left(ax, min_in=0.62)`: moves the plot's left edge so y tick labels never clip.
- `baseline(ax, value=0, axis="y")`: draws a light reference line.
- `style_axes(ax, grid_axis="y")`: applies the grid and tick style.
- `save(fig, title, date=None, outdir="out", formats=("png",))`: saves as `YYYY_MM_DD_Title.png` and returns the paths.
- `filename(title, date=None)`: the file name stem that `save` uses.

### Palette

Series colors in order: navy `#0F2A36`, teal `#44C1C1`, mint `#9AEFDF`, gray `#999999`. Red `#F8130E` is reserved for a negative value or one story highlight. These are available as `mc.NAVY`, `mc.TEAL`, `mc.MINT`, `mc.GRAY`, `mc.RED`, and `mc.SERIES`.

## Data

All data is official and public. See [`data/SOURCES.md`](data/SOURCES.md) for the publisher, range, and retrieval note for each file. To refresh the files, run `python scripts/fetch_data.py` (needs network access and `pip install xlrd` for the EIA workbook).

## Tests

```bash
pip install -e ".[test]"
pytest
```

The tests check that every example renders, that the palette constants are correct, that the footer credit works, and that every CSV file has a source note. CI runs them on Python 3.10, 3.11, and 3.12.

## Changelog and contributing

See [CHANGELOG.md](CHANGELOG.md) and [CONTRIBUTING.md](CONTRIBUTING.md).

## License

MIT License. Copyright (c) 2026 Kevin Lutz.
