# Forecasting S&P 500 volatility with free public data

**Volatility** is how much a price swings, whichever way it goes. This project forecasts how much the S&P 500 will swing tomorrow and over the next 30 days, using past prices and a broad set of free public data on news, interest rates, the economy and financial stress. It then checks whether that public data adds anything to the **VIX**, which is worked out from option prices and shows how much traders expect the S&P 500 to swing over the next 30 days.

It is a practice project that aims to be careful. It does not forecast returns, claim a trading profit, or present a new discovery.

## Result
**Free public data did not measurably improve on the VIX and past prices.** The answer was the same in 2004 to 2018, where the method was built, and in 2019 to 2026, which stayed closed until the method was final.

![Change in forecast score from adding public data](figures/main_result.png)

| What public data adds | 2004 to 2018 | 2019 to 2026 (test years) |
|---|---|---|
| Tomorrow, without the VIX | +0.5% (-1.0% to +2.0%) | 0.0% (-1.2% to +1.1%) |
| Tomorrow, with the VIX | +0.1% (-0.9% to +1.0%) | -0.6% (-2.9% to +1.6%) |
| Next 30 days, with the VIX | -5.7% (-14.1% to +0.6%) | -2.2% (-6.6% to +0.8%) |

The numbers are improvements in the forecast score (QLIKE), with 95% ranges. None of them can be told apart from luck.

**Other findings**
- **Against HAR, a standard volatility model, the error for tomorrow was 11% lower** on the test years (QLIKE 0.378 against 0.426). No 95% range was computed for this comparison.
- **Past prices with the VIX beat a standard benchmark clearly.** On the test years, the error for tomorrow was 27% lower than with EWMA, a moving average often used for daily volatility (95% range 20% to 36%).
- **The VIX does help.** Adding it to past prices improved the forecast for tomorrow by 10% in 2004 to 2018 and 6% in 2019 to 2026. The second figure depends on the score: on the test years, measured by the plain average miss in volatility points, adding the VIX was slightly worse (5.8 against 5.6).
- **Financial stress data helped by itself** (+1.4% for tomorrow in 2004 to 2018), but not once the VIX was included (+0.1%). This was one of many side comparisons, so it is only suggestive.
- **Extreme days are where the errors are.** The worst 5% of days caused about a third of the error for tomorrow.
- **The VIX was usually already high before the wildest days** (17 of 20, then 18 of 20), but the worst misses were days when things looked calm. On 24 February 2020, as Covid spread, the forecast was 14% and the outcome was 65%.

## How sure is this?
- **Tomorrow: fairly sure.** The 2004 to 2018 test would reliably have found an improvement of about 2%.
- **One month: less sure.** There are only about 180 separate months in 2004 to 2018, so an improvement below about 11% could be missed.
- The result did not depend on the main choices: ten one-off changes, such as other news windows, other topics and an AI-scored risk index, did not produce a meaningful improvement. The closest was learning from all past data and not only the last 1,000 days, where public data helped tomorrow's forecast by 0.7% without the VIX and 0.3% with it. The luck test is less reliable for that version.
- Some of the public data is revised after it is published, which favours it slightly. It still did not help.
- **Most of the public indices did not exist in the early years.** Researchers built them later and filled in the past, so a forecaster in 2004 could not have used them. This also favours the public data. The 27% result does not depend on them, because it uses only prices and the VIX.
- **The 27% result was checked for unfair advantages** (`checks/audit_headline.py`). It holds with the previous day's VIX (27%), against a refitted benchmark (28%), without 2020 (25%), and in every single year. In plain volatility points the average miss is 14% smaller. This comparison was added after the test years were opened.
- The study was designed in 2026, by people and an AI that already knew roughly what happened in these years.

## Conclusion
Free public data on news, interest rates, the economy and financial stress did not improve on what past prices and the VIX already say about tomorrow's or next month's volatility. The likely reason is that traders read the same news and act on it quickly, so by the end of the day its effect is already in option prices. This does not mean public information is useless, only that free daily indices arrive too late or too coarsely to add anything. What did work was combining past prices with the VIX, which cut forecast error by 27% against a moving average and 11% against HAR on years kept back until the method was fixed. The biggest misses came on days that looked calm, such as 24 February 2020, so the hard problem is spotting when calm is about to break, not measuring how tense things already are. With more time, I would test faster data, such as news timed within the day, and check whether the result holds in other markets.

## Files
| File | What it is |
|---|---|
| `volatility_forecast.ipynb` | The whole study. This is always the current version, and Git holds the older ones |
| `PLAN.md` | The data, method and checks, fixed before any result |
| `DECISIONS.md` | Why each choice was made, its weak point, and every change since |
| `SOURCES.md` | Where each dataset comes from and how late it is used |
| `checks/` | Separate scripts that rebuild the numbers another way and test for future information |
| `figures/` | The charts used here |

The data is not uploaded. The notebook downloads it on the first run and keeps it in `data/`.

To run it: `pip install -r requirements.txt`, then open the notebook and run all cells. The first run downloads about 180 MB.

## Test years
The method was built and scored on 2004 to 2018, with the data cut at 31 December 2018. It was fixed at commit `74c2016`, before the years from 2019 were opened. They were then opened once, and nothing in the method was changed afterwards. Holding them back is what makes them a fair test, because the method could not be adjusted to suit them. All of the data and results are now open. An earlier project by the same author used the same pre-2019 prices.

## Who did what
An AI assistant (Claude) wrote most of the code and found most of the sources. Adrian Chau made the main design decisions, which `DECISIONS.md` lists by name. The forecasts are checked by date checks, by a test that scrambles the future, and by rebuilding key numbers separately.
