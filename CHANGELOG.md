# Changelog

All notable changes to this project are listed here.

## v0.1.0 - 2026-12-06

First release.

### Added

- `market_charts` package: shared frame (title, navy and red rule, subtitle, callout pills, footer), palette, and helpers for line, column, horizontal bar, and waterfall charts.
- Configurable footer: `source=` for the left side and `credit=` for the right side (default `market-charts`).
- Ten example scripts in `examples/`, all built from public data: effective federal funds rate (daily and yearly average), SOFR vs EFFR, Treasury yield curve, 12-month yield changes, 2s10s spread, CPI year over year, WTI crude oil, bitcoin, and ether vs bitcoin.
- Bundled public CSV files in `data/`, with a source note for each file in `data/SOURCES.md`.
- `scripts/fetch_data.py` to refresh the CSV files.
- Sample charts in `docs/`.
- `pytest` smoke tests: every example renders, palette constants, footer credit, and data source notes.
- GitHub Actions workflow that runs the tests on Python 3.10, 3.11, and 3.12.
