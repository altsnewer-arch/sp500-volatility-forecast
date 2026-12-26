# Sources

Every file was downloaded on 26 December 2026. Raw data is not uploaded.

"Delay" is how old the newest value may be when a forecast is made on the evening of day t, in calendar days.

| Data | Link | Starts | Delay |
|---|---|---|---|
| S&P 500, through SPY: open, high, low, close, adjusted for dividends | Yahoo Finance, through `yfinance` | June 1999 used | 0 |
| VIX close | https://cdn.cboe.com/api/global/us_indices/daily_prices/VIX_History.csv | 1990 | 0 |
| US policy uncertainty, daily | https://www.policyuncertainty.com/media/All_Daily_Policy_Data.csv | 1985 | 1 |
| Geopolitical risk, daily, column `GPRD` | https://www.matteoiacoviello.com/gpr_files/data_gpr_daily_recent.xls | 1985 | 7 |
| Economic news tone, daily | https://www.frbsf.org/wp-content/uploads/news_sentiment_data.xlsx | 1980 | 7 |
| Fed meetings and surprises, sheet `Statements` | https://www.frbsf.org/wp-content/uploads/USMPD.xlsx | February 1994 | Dates known ahead. Surprise from that evening |
| US Treasury yields, daily | https://home.treasury.gov, daily par yield curve rates, one CSV a year | 1999 used | 1 |
| ADS business conditions index, every published version | https://www.philadelphiafed.org/surveys-and-data/real-time-data-research/ads | 1960. Versions kept from 5 December 2008 | 7, and the version must be dated yesterday or earlier |
| OFR financial stress index, `Credit` and `Funding` | https://www.financialresearch.gov/financial-stress-index/data/fsi.csv | 3 January 2000 | 3 |
| EMV news topics, monthly | https://www.policyuncertainty.com/media/EMV_Data.xlsx | January 1985 | Last full month, not before the 15th |

**The OFR index also has a `Volatility` column, which contains the VIX.** It is never used, and neither is the overall index.

## Were the industry sectors behind the extra topics really large?
On 30 June 2026, information technology was 38.0% of the S&P 500, financials 11.8% and health care 8.9% ([Schwab Advisor Services](https://advisorservices.schwab.com/node/113786)).

**Still open:** sector weights for around 2003 from a source that can be checked. One article was found through search, but its table could not be opened, so its numbers are not used.
