# Build log

A short written log, updated every Friday. Facts only: what shipped, what broke, what is next.

## Week of Dec 6, 2026

Shipped

- First public release candidate of `market-charts`: ten examples built from official public data, tests, and a CI workflow for Python 3.10 to 3.12.
- Data files for the Treasury yield curve, SOFR, CPI-U, WTI crude oil, and ether, each with a source note in `data/SOURCES.md`.
- `scripts/fetch_data.py` to refresh every data file.

Broke and fixed

- The bitcoin chart called a still-open Coinbase daily candle a "close". The fetch script now drops the open day, and the chart ends on the last full day.
- The BLS has no CPI value for Oct 2025. The CPI chart leaves out Oct 2025 and Oct 2026 and says so in the subtitle.
- Tick labels on the 2s10s chart rounded 0.75 to 0.8. The ticks are now fixed at whole and half points.

Next

- Tag `v0.1.0` by Dec 13.
- Share a sanitized 5am markets briefing bot template by Dec 31.
- Publish an open-source ETF options premium screener example by Jan 5. Research only, public data, no trading.
