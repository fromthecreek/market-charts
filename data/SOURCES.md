# Data sources

Bundled sample series used by the example scripts. Retrieved Dec 6, 2026 (America/Los_Angeles).

## data/effr_daily.csv

- Series: Effective Federal Funds Rate (EFFR), daily, percent
- Columns: `date` (ISO 8601), `effr_pct`
- Range: Jan 2, 2015 to Dec 3, 2026
- Publisher: Federal Reserve Bank of New York
- Retrieved from the New York Fed Markets Data API (`format=csv`, product code 50, event code 500, start date 2015-01-01, end date 2026-12-06)
- API documentation: https://markets.newyorkfed.org/
- Example scripts cite this as: "Source: Federal Reserve Bank of New York, Effective Federal Funds Rate (EFFR)."

## data/btc_usd_daily.csv

- Series: Bitcoin (BTC) daily close versus the U.S. dollar
- Columns: `date` (ISO 8601, UTC daily candle date), `close_usd`
- Range: Jan 1, 2017 to Dec 6, 2026
- Publisher: Coinbase Exchange
- Retrieved from the public Coinbase Exchange candles endpoint for product BTC-USD, granularity 86400 seconds (one calendar day)
- API documentation: https://docs.cdp.coinbase.com/exchange/reference/exchangerestapi_getproductcandles
- Example scripts cite this as: "Source: Coinbase Exchange, BTC-USD daily close."

The example scripts read only these local CSV files. They do not call the APIs at runtime.
