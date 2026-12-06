# Data sources

Bundled sample series used by the example scripts. Retrieved Dec 6, 2026 (America/Los_Angeles).
Every file is produced by `scripts/fetch_data.py`. The example scripts read only these local CSV files. They do not call any API at runtime.

## data/effr_daily.csv

- Series: Effective Federal Funds Rate (EFFR), daily, percent
- Columns: `date` (ISO 8601), `effr_pct`
- Range: Jan 2, 2015 to Dec 3, 2026
- Publisher: Federal Reserve Bank of New York, Markets Data API (product code 50, event code 500)
- Documentation: https://markets.newyorkfed.org/

## data/sofr_daily.csv

- Series: Secured Overnight Financing Rate (SOFR), daily, percent
- Columns: `date` (ISO 8601), `sofr_pct`
- Range: Apr 3, 2018 to Dec 3, 2026
- Publisher: Federal Reserve Bank of New York, Markets Data API (product code 50, event code 520)
- Documentation: https://markets.newyorkfed.org/

## data/treasury_par_yields_daily.csv

- Series: Daily Treasury Par Yield Curve Rates, percent, 12 maturities (1, 2, 3 and 6 months; 1, 2, 3, 5, 7, 10, 20 and 30 years)
- Columns: `date` (ISO 8601), then one column per maturity (`1Mo` to `30Yr`)
- Range: Jan 3, 2022 to Dec 3, 2026. Days with any missing maturity are left out.
- Publisher: U.S. Department of the Treasury
- Page: https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?type=daily_treasury_yield_curve

## data/cpi_u_index_monthly.csv

- Series: Consumer Price Index for All Urban Consumers (CPI-U), U.S. city average, all items, 1982-84 = 100, not seasonally adjusted (series CUUR0000SA0)
- Columns: `month` (YYYY-MM), `cpi_u_index`
- Range: Jan 2018 to Oct 2026. October 2025 has no published value and is left out.
- Publisher: U.S. Bureau of Labor Statistics, Public Data API v2 (unregistered access)
- Documentation: https://www.bls.gov/developers/
- Year over year change is calculated by the example script.

## data/wti_spot_daily.csv

- Series: Cushing, OK WTI Spot Price FOB (series RWTC), daily, dollars per barrel
- Columns: `date` (ISO 8601), `wti_usd_per_barrel`
- Range: Jan 2, 2018 to Dec 1, 2026
- Publisher: U.S. Energy Information Administration
- Page: https://www.eia.gov/dnav/pet/hist/RWTCD.htm

## data/btc_usd_daily.csv

- Series: Bitcoin (BTC) daily close versus the U.S. dollar
- Columns: `date` (ISO 8601, UTC daily candle date), `close_usd`
- Range: Jan 1, 2017 to Dec 5, 2026. The still-open UTC day at retrieval time is left out.
- Publisher: Coinbase Exchange, public candles endpoint for product BTC-USD, granularity 86400 seconds
- Documentation: https://docs.cdp.coinbase.com/exchange/reference/exchangerestapi_getproductcandles

## data/eth_usd_daily.csv

- Series: Ether (ETH) daily close versus the U.S. dollar
- Columns: `date` (ISO 8601, UTC daily candle date), `close_usd`
- Range: Jan 1, 2018 to Dec 5, 2026. The still-open UTC day at retrieval time is left out.
- Publisher: Coinbase Exchange, public candles endpoint for product ETH-USD, granularity 86400 seconds
- Documentation: https://docs.cdp.coinbase.com/exchange/reference/exchangerestapi_getproductcandles

## Citation lines used in the charts

| Chart footer text | File |
| --- | --- |
| Federal Reserve Bank of New York, Effective Federal Funds Rate (EFFR) | effr_daily.csv |
| Federal Reserve Bank of New York, SOFR and Effective Federal Funds Rate (EFFR) | sofr_daily.csv, effr_daily.csv |
| U.S. Department of the Treasury, Daily Treasury Par Yield Curve Rates | treasury_par_yields_daily.csv |
| U.S. Bureau of Labor Statistics, CPI-U, series CUUR0000SA0 | cpi_u_index_monthly.csv |
| U.S. Energy Information Administration, Cushing, OK WTI Spot Price FOB | wti_spot_daily.csv |
| Coinbase Exchange, BTC-USD and ETH-USD daily closes | btc_usd_daily.csv, eth_usd_daily.csv |
