# Plan: data, method and checks

Fixed on 25 December 2026, before any result. Changes are made only to fix a mistake or to settle something left open, and each one is recorded at the end of `DECISIONS.md`.

## 1. What this project is

A practice project that aims to be careful and competent. It is not presented as a new discovery.

**Volatility** is how much a price swings. It is not about whether prices rise or fall. We build forecasts of how much the S&P 500 will swing, tomorrow and over the next month, from past prices and free public data. We compare them with the **VIX**, which is worked out from option prices and shows how much traders expect the S&P 500 to swing over the next 30 days.

**What SPY is:** a fund that simply holds the S&P 500. We use its prices as the S&P 500's prices, because they are free and tradable.

**Wording rules**
- Say "a broad set of free public data". Never "all public information" or "complete".
- Say "beat the VIX's forecast". Never "beat the market", which means making money.
- Never say "the market was wrong". Option prices include an extra charge for taking on risk, so a high VIX may be a fair price for protection.

## 2. Data

Links are in `SOURCES.md`. A forecast is made on the evening of day t, and "days ago" is counted in calendar days back from t.

**Prices and VIX:** SPY daily open, high, low and close, and the VIX close.

**Public data used in both tests**

| Group | Series and inputs | Latest value allowed |
|---|---|---|
| A. News | US policy uncertainty: level and change | 7-day average ending yesterday |
| A. News | Geopolitical risk (`GPRD`): level and change | 7-day average ending 7 days ago |
| A. News | Economic news tone: level and change | 7 days ago |
| B. Interest rates | Fed meetings: see below | Dates known ahead. Surprise only after it happens |
| B. Interest rates | 2-year yield: change over the past month. 10-year minus 3-month yield: level | Yesterday |
| C. Economy | ADS business conditions index: level | 7 days ago. From 2009, the values as first published |
| D. Financial stress | OFR index, `Credit` and `Funding` columns: levels | 3 days ago |

**Added in the one-month test only**

| Group | Series | Latest value allowed |
|---|---|---|
| E. News by topic | EMV trackers, monthly, 16 topics | Last full month, not used before the 15th |

### How news becomes a number
- Never use raw daily values, because they follow the newspaper week.
- **Level:** log of the 7-day average. **Change:** that level minus the log of the average over the 60 days before. The level says how tense things are, and the change says whether it is new.
- Economic news tone is already smoothed and can be negative. Use it as it is. Its change is the value minus its average over the 60 days before.
- 7 and 60 are fixed and not tuned. Report 5 and 120 once as a check, and policy uncertainty delayed by 7 days once.
- Some of these files are revised later, so they are slightly cleaner than what was visible at the time. That favours the public data.
- Swap in the AI-scored version of the geopolitical risk index once, as a check and not as the main version.

### Fed decisions
- **The evening before:** is a scheduled meeting tomorrow, yes or no.
- **For the 5 trading days after:** the size of the surprise, ignoring its direction.
- **In the one-month test:** the number of scheduled meetings in the next 30 days, in place of the yes or no.
- Scheduled meetings only. Never use an outcome to forecast the day it was announced.

### Topics
Each published topic number is (share of volatility articles on that topic) x (overall index), and the overall index is scaled to the VIX. **Divide each topic by the overall index** to get the plain share back. Otherwise part of the VIX sits inside the "news". Never use the overall index itself.

| Reason | Topics |
|---|---|
| At least 10% of articles in 2000 to 2003, and not part of another topic kept | Broad economic output, inflation, interest rates, jobs, real estate, consumer spending, commodities, taxes and spending, monetary policy, financial regulation, national security |
| Below 10%, but tied directly to a large sector of the S&P 500 | Banks: financial crises. Technology: competition, intellectual property matters, trade policy. Health care: healthcare matters |

Adding trade policy and financial crises may owe something to hindsight, so two checks are also reported: the coverage rule alone, and every topic that is not part of another.

### Not covered
Company results, inflation and jobs figures compared with forecasts, large trades and private information. These reach the models only through prices and the VIX.

## 3. Method

**Target, tomorrow.** Variance = (overnight return)^2 + Garman-Klass variance, which uses the open, high, low and close. Forecast its logarithm.

**Target, one month.** The sum of those daily variances over every trading day dated from 1 to 30 calendar days ahead. The VIX equivalent is (VIX/100)^2 x 30/365.

**Models for tomorrow**

| # | Model |
|---|---|
| 0 | EWMA, decay 0.94: a simple weighted average, for reference |
| 1 | HAR: volatility over the last day, week and month |
| 2 | Past prices: HAR plus recent falls and a flag for a very large move |
| 3 | Model 2 + public data (A to D) |
| 4 | Model 2 + VIX |
| 5 | Model 4 + public data (A to D) |

**Models for one month:** raw VIX; VIX corrected by a regression on past data; past prices; past prices + public data (A to E); **VIX + past prices, which is the opponent**; the opponent + public data (A to E).

**Fitting**
- Rolling window of the last 1,000 trading days, refitted every 21 days. Repeat once with all past data as a check.
- Past prices and the VIX are fitted by ordinary least squares. Public data is standardised using the window only, then shrunk by ridge regression. The penalty is chosen on the last fifth of the window, in time order.
- **Learn only from finished outcomes.** On day t, a one-month outcome can be used only if its 30 days ended by day t. Leave the same gap before the part of the window that chooses the penalty.
- Forecasts are made in logs, so converting back gives a value that is too low. Correct with the average of the exponentiated residuals in the window.

**Main comparisons, fixed now**
1. Tomorrow, without the VIX: model 3 against 2.
2. Tomorrow, with the VIX: model 5 against 4.
3. One month: the opponent with public data against the opponent without.

Everything else is secondary and labelled so.

| Helps without the VIX? | Helps with it? | Meaning |
|---|---|---|
| Yes | No | Real information, already in the VIX |
| No | No | These sources are too crude or too slow |
| Yes | Yes | Interesting. Look for mistakes first |
| No | Yes | Probably luck or a bug |

**Scoring**
- **QLIKE**, the main score: actual/forecast - log(actual/forecast) - 1. It punishes forecasting too little risk more than too much. Squared error of the logs is secondary.
- Share of all error from the worst 5% and 1% of days.
- **Is it luck?** Diebold-Mariano test with standard errors that allow for neighbouring days being related. The fixed rolling window keeps this valid when one model contains the other (Giacomini and White, 2006). Holm correction across the three main comparisons.
- 95% intervals from a block bootstrap: 10-day blocks for tomorrow, at least 42-day blocks for one month. Repeat the one-month test with periods that do not overlap.
- **Before looking at the main comparisons,** work out how large an improvement each test could reliably detect (80% power).

**Years**
- Load prices from June 1999. Learning starts in January 2000, when the financial stress data begins.
- **Build and score:** 1 March 2004 to 31 December 2018, about 180 separate months.
- **Test years:** 2019 to November 2026. The loader cuts the data at 31 December 2018 until the method is final. Open it **once** and report it whatever it shows, by itself first and then combined with 2004 to 2018.
- "Held back" has limits. Everyone roughly knows what happened in those years, and an earlier project by the same author used the same pre-2019 prices.

## 4. Checks before any result is believed
- For every forecast, the code confirms that each input was published, and each outcome learned from was finished. It stops if not.
- Scrambling everything after day t leaves the forecast made on day t unchanged.
- Ten random forecasts are printed with the date of every input, to check by eye.
- On average, VIX variance is moderately above what followed, and not wrong by a factor of 100 or 252.
- On fake data where public data is useless, the tests say it is useless.
- Repeat with yesterday's VIX, because the VIX closes 15 minutes after SPY.
- Key numbers are rebuilt independently.

**Signs of a bug:** a model forecasts Lehman or Covid the day before; public data improves the score by more than 10% once the VIX is included; results improve when the data is made older.

## 5. Questions the results will answer
1. Does adding the VIX improve tomorrow's forecast?
2. Does knowing that there is a Fed meeting tomorrow improve the forecast on those days?
3. Does public data improve tomorrow's forecast without the VIX? Does it still help once the VIX is included?
4. Do the worst 5% of days cause at least 30% of the total error?
5. Just before the most extreme days, was the VIX already unusually high?
6. Over a month, does public data improve on the VIX and past prices together?

## 6. Stages
| Stage | Work |
|---|---|
| 0. Setup | README, plan, decisions |
| 1. Data | Prices, VIX, public data, targets, date checks |
| 2. Past prices | Models 0 to 2, scoring, future-scramble test, worst 20 days |
| 3. VIX and public data | Models 3 to 5, one-month test, fake data test |
| 4. Biggest misses | Charts, then the final method is tagged |
| 5. Test years and write-up | Run once, then finish the README |

## 7. Reading
1. Corsi (2009): the HAR model
2. Bekaert and Hoerova (2014): the VIX, past volatility and the charge for risk
3. Patton (2011): why QLIKE
4. Baker, Bloom and Davis (2016): policy uncertainty
5. Caldara and Iacoviello (2022): geopolitical risk
6. Baker, Bloom, Davis and Kost, "Policy News and Stock Market Volatility": the topic trackers
