# Forecasting S&P 500 volatility with free public data

**Status: in progress.** The data and the forecasts from past prices are built and checked. The VIX and the public data come next, so the main question is not answered yet.

**So far (2004 to 2018, forecasting tomorrow):** past prices alone explain about half of the day-to-day change in log volatility. The 20 worst misses were all days that turned out far wilder than forecast. The worst was 24 June 2016, after the Brexit vote.

**Volatility** is how much a price swings, whichever way it goes. This project forecasts how much the S&P 500 will swing tomorrow and over the next 30 days, using past prices and a broad set of free public data on news, interest rates, the economy and financial stress. It then checks whether that public data adds anything to the **VIX**, which is worked out from option prices and shows how much traders expect the S&P 500 to swing over the next 30 days.

It is a practice project that aims to be careful. It does not forecast returns, claim a trading profit, or present a new discovery.

## Files
| File | What it is |
|---|---|
| `volatility_forecast.ipynb` | The whole study. This is always the current version, and Git holds the older ones |
| `PLAN.md` | The data, method and checks, fixed before any result |
| `DECISIONS.md` | Why each choice was made, its weak point, and every change since |
| `SOURCES.md` | Where each dataset comes from and how late it is used |
| `checks/` | Separate scripts that rebuild key numbers another way |

The data is not uploaded. The notebook downloads it on the first run and keeps it in `data/`.

To run it: `pip install -r requirements.txt`, then open the notebook and run all cells. The first run downloads about 180 MB.

## Hidden years
Everything is built and scored on 2004 to 2018. The loader cuts the data at 31 December 2018. The years from 2019 will be opened once, after the method is final, and reported whatever they show.

## Who did what
An AI assistant (Claude) wrote most of the code and found most of the sources. Adrian Chau made the main design decisions, which `DECISIONS.md` lists by name. The forecasts are checked by date checks, by a test that scrambles the future, and by rebuilding key numbers separately.
