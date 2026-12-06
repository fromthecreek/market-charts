# market-charts

A clean matplotlib house style for market charts. Shared frame, palette, and helpers for line, column, bar, and waterfall charts.

Built with Grok.

## Install

```bash
pip install -e .
```

Requires Python 3.10 or later and matplotlib 3.8 or later.

## Quick example

```python
import market_charts as mc

fig, ax = mc.figure(
    "Effective federal funds rate",
    "Daily rate, Jan 2, 2015 to Dec 3, 2026.",
    source="Source: Federal Reserve Bank of New York, Effective Federal Funds Rate (EFFR).",
)
# `x` and `y` are the dates and values you load from data/effr_daily.csv
mc.line(ax, x, {"EFFR": y}, colors=[mc.NAVY], yfmt=mc.fmt("pct", 1), area=True)
mc.save(fig, "Effective Federal Funds Rate", date="2026-12-03", outdir="docs")
```

`figure()` draws the title, the navy and red rule, the subtitle, optional callout pills, and the footer. Pass `source=` with a full citation. The right-side footer defaults to `market-charts`. Pass `credit=""` to hide it.

## Sample charts

These images are built from the bundled public CSV files in `data/`. See `data/SOURCES.md` for publishers, date ranges, and retrieval notes. Run the scripts after install:

```bash
python examples/plot_fed_funds.py
python examples/plot_btc.py
python examples/plot_fed_funds_annual.py
```

### Effective federal funds rate

Daily effective federal funds rate from the Federal Reserve Bank of New York, Jan 2, 2015 to Dec 3, 2026.

![Effective federal funds rate](docs/2026_12_03_Effective_Federal_Funds_Rate.png)

### Bitcoin price

Coinbase BTC-USD daily close, Jan 1, 2017 to Dec 6, 2026.

![Bitcoin price](docs/2026_12_06_Bitcoin_Price.png)

### Average federal funds rate by year

Calendar-year average of the daily effective rate. 2026 is a partial year through Dec 3.

![Average federal funds rate by year](docs/2026_12_03_Average_Federal_Funds_Rate_by_Year.png)

## Palette

Navy `#0F2A36`, teal `#44C1C1`, mint `#9AEFDF`, and gray `#999999` for series. Red `#F8130E` is reserved for a negative value or a highlight.

## License

MIT License. Copyright (c) 2026 Kevin Lutz.
