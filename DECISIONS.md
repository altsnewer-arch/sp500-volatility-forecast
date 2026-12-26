# Choices and reasons

Sections 1 to 5 were written on 25 December 2026, before any result. Section 6 records every change and every open detail settled since then.

**How to read "From":** *Adrian* means he raised it. *Claude, agreed* means Claude suggested it and Adrian accepted it. *Claude* means Claude chose it and Adrian has not yet confirmed that he would defend it.

## 1. What we are doing, in plain words

- **We predict** how much the S&P 500 will swing, tomorrow and over the next 30 days.
- **We compare with** the VIX, which is the options market's own forecast of the same thing.
- **We ask** whether free public data adds anything to the VIX and past prices.
- **We do not** predict returns, pick investments, copy a hedge fund, or try to outperform one.

SPY is a fund that simply holds the S&P 500. It is only our source of S&P 500 prices. Forecasting volatility matters because it is used to price options, size positions and set risk limits.

## 2. The situation the choices were made in

**What we knew**
- Volatility is fairly predictable. Returns are very hard to predict.
- Forecasting volatility alone is standard, so it needs a serious opponent.
- Published studies find that the VIX with past prices is hard to beat over a month.

**What we did not know**
- Whether public data adds anything. This is the question.
- What professionals see before the public does. We cannot copy their speed or paid data.

**Limits**
- Time is short, so a finished simple method beats an unfinished clever one.
- Free data only, and nothing within the day.
- Adrian is strong in statistics and new to finance, so every part must be something he can explain.
- An AI assistant writes most of the code. So the checks, the choices and the reasons carry the value.

## 3. Principles behind the choices

1. **Use good public work.** If tested data already exists, building a worse version is pointless. (Adrian)
2. **Relevance before quantity.** Information matters only if it can reach the companies in the S&P 500. A remote event with no link should not count. (Adrian)
3. **Avoid what no competent person would do**, even if nothing here is brilliant. (Adrian)
4. **Do not claim more than was done.** Call it a careful practice project, not a discovery. (Adrian)
5. **Compare like with like.** The same period, the same units, and the same information on both sides. (A fellow student raised the period)
6. **Decide before looking at results,** and write it down. (Claude, agreed)

## 4. The choices

| Choice | From | Other options | Why this one | Weak point to admit |
|---|---|---|---|---|
| Forecast swings, not returns | Adrian | Predict up or down | "Markets rise over years" earns no credit, and returns are close to unpredictable | Says nothing about making money |
| Short horizons: a day and a month | Adrian | Yearly | Closer to real work. A month matches the VIX | Few separate months |
| **S&P 500, through SPY** | Adrian chose funds over single shares; Claude chose SPY | Single shares, oil, gold, UK shares | The VIX is a forecast of exactly this index. It has long free data, and there is no single company to justify | One market, so the result may not hold elsewhere |
| No UK market in the main project | Claude, after Adrian asked for UK data | FTSE 100 or 250 | No free, current UK version of the VIX was found, so there would be no opponent | A UK side test is optional and not done |
| Data scored from 2004 | Adrian wanted modern data; Claude set the date | From 1993, or from 2010 | Includes the 2008 crisis. Each forecast learns only from about the last four years | Fewer months than an earlier start |
| The VIX as opponent | Claude, after Adrian said that forecasting volatility alone is obvious | A simple average | Beating a weak forecast impresses nobody | The VIX includes a charge for risk, so it is corrected first |
| VIX plus past prices over a month | Claude, agreed | The VIX alone | Otherwise public data may look useful only because past prices were left out | Harder to beat |
| Compare the VIX with 30 calendar days | A fellow student | Compare it with tomorrow | It is a 30-day forecast | None |
| Published indices, not scored articles | Claude used two at first. Adrian made it a principle and asked for many more | A language model scoring news | Tested, public and repeatable. A language model already knows what happened next | Coverage counts measure attention, not surprise. Some values are revised later |
| Five groups of data | Adrian asked for more than politics; Claude found the sources | Two news indices only | Covers news, interest rates, the economy, financial stress and topics | Not complete: no company results or surprise in inflation and jobs figures |
| Size of each Fed surprise, not only the date | Adrian said dates were too weak. Claude found the data | Dates only | The date alone says little. Used only after the announcement, because nobody knew it before | Does not help forecast the day itself |
| Topics by coverage **and** exposure | Adrian: exposure. Claude: coverage | Coverage only, or all topics | Coverage alone would have dropped financial crises just before 2008 | Some hindsight is possible, so two other versions are reported |
| Test with and without the VIX | Claude, agreed | Only with it | Separates "useless" from "already known to traders" | More comparisons, so they are corrected for |
| Ridge regression for public data | Claude | Ordinary regression, or a complex model | Many inputs and few separate months. It shrinks weak inputs instead of trusting them | Harder to read single coefficients |
| Rolling 1,000-day window | Claude | All past data | Old behaviour drops out by itself, and the test for luck stays valid | The number is a judgement, so all past data is also tried |
| QLIKE score | Claude | Squared error | Punishes underestimating risk more | Less familiar, so squared error is also shown |
| 2019 to 2026 opened once | Claude, agreed | Stop in 2018, or keep adjusting | Adjusting after looking is like resitting an exam after seeing the paper | Everyone already roughly knows those years |

**What coverage and exposure mean**
- **Coverage:** how often newspapers write about the topic. A topic in almost no articles is mostly zeros, so there is nothing to learn from.
- **Exposure:** whether the topic can really affect companies in the S&P 500.
- General factors, such as geopolitics, interest rates and central banks, affect every company. Industry topics are added for the largest industries.

## 5. The main weaknesses

**How the meaning of events is handled.** (Adrian's argument.) The real reasons for big swings are events, which are words and not numbers. That would be a glaring weakness, and it is why he looked for published data that had already been quantified: the researchers who built each dataset turned events into numbers, and tested how well that worked. This removes most of the problem. The numbers do separate serious events from minor ones: geopolitical risk is normally about 92, reached 811 after 9/11, and only 110 around the 2019 coup in Sudan. Funding stress is normally near 0 and reached 9.58 after Lehman. A smaller part remains: the topic shares show what people worry about, not how serious it is. An AI-scored version of the geopolitical index is used as a check, and stage 4 explains the biggest misses in words.

**About 180 separate months.** This is a different problem, and good data does not remove it. It is about how many times each kind of event happened. Even a perfect measure of financial crises would see only a few of them in these years, so it is hard to be sure how the next one would behave. A forecast is made every day, but forecasts a day apart share almost the whole month, so they are not independent evidence. Small improvements may therefore be impossible to tell from luck.

What we do about it:
- Rely mainly on the next-day test, which has about 3,700 days.
- Before looking at the main comparisons, work out how large an improvement the one-month test could reliably detect.
- Report 2019 to 2026 by itself first, then together with the earlier years. That adds about 95 months and narrows the interval by roughly a fifth.
- Later, if there is time, repeat on oil and gold, which move differently from shares.

**Some data is revised later.** This slightly favours public data. So a "no improvement" result is safe. If there is an improvement, repeat it with longer delays, and with older versions of the files where they exist.

**An earlier project used the same prices.** The author's previous study used pre-2019 prices of SPY and other funds, so 2004 to 2018 was not completely unseen.

## 6. Changes and details settled after the plan was fixed

All of these were settled before any forecast was made or scored. *From: Claude* in every row unless it says otherwise.

| Date | What | Why |
|---|---|---|
| 26 Dec 2026 | **Fix.** The Fed meeting planned for 18 March 2020 is written into the code as expected until 15 March 2020, the day it was replaced by an emergency meeting | The data file leaves it out because it never took place. Without this, the count of coming meetings would drop weeks early and hint that something was about to happen. It has no effect before 2020 |
| 26 Dec 2026 | **Fed surprise column: `UST2Y`**, the move in the 2-year Treasury yield around the statement | It is never missing for scheduled meetings from 1999 to 2018. It still moved while the Fed's own rate was stuck near zero: from 2009 to 2015 its typical size was 0.016 points, against 0.004 for the column that tracks only the current rate (`MP1`). Chosen without looking at volatility |
| 26 Dec 2026 | **"The 60 days before"** means the 60 days before the 7-day week begins, not overlapping it | Otherwise the week would be compared partly with itself |
| 26 Dec 2026 | **"Change over the past month"** for the 2-year yield means 21 published trading days | The same length of month as the past-price model |
| 26 Dec 2026 | **Economy index before December 2008** comes from the oldest version kept (5 December 2008), not today's version | No earlier version exists. The oldest one contains nothing learned after 2008. The two have a correlation of 0.93 over 2000 to 2008. These early values are still revised ones, which slightly favours public data |
| 26 Dec 2026 | **SPY is downloaded only up to 31 December 2018** for now | The later prices are then not even on the computer. The other files arrive whole, so the loader cuts them |
| 26 Dec 2026 | **The last one-month forecast scored is made on 30 November 2018** | Its 30 days end on 30 December. Any later one would need prices from 2019 |
| 26 Dec 2026 | **"Recent falls"** in model 2 means two inputs: how far SPY fell today, and how far it fell over the last 5 days. Each is divided by normal volatility over the month before, and is zero if the price rose | Falls tend to be followed by more volatility than rises of the same size. Dividing by normal volatility means a 2% fall counts for more in a calm month. Not tuned |
| 26 Dec 2026 | **"A very large move"** means a day's move of more than 3 times normal daily volatility over the month before | A common cut-off. Set before any score was seen, and not tuned |
| 26 Dec 2026 | **Day, week and month** in the HAR model mean 1, 5 and 22 trading days | The lengths used in Corsi (2009) |
| 26 Dec 2026 | **How the VIX enters:** the log of its 30-day variance, the same form as the target | So that a VIX twice as high can mean variance twice as high in proportion |
| 26 Dec 2026 | **Ridge penalty:** 13 strengths from 0.001 to 1,000 per day of data. The one with the smallest squared log error on the last 200 days of the window is used, then the model is fitted again on the whole window | The strongest almost removes the public data, so the model is free to ignore it |
| 26 Dec 2026 | **The luck tests are two-sided,** with neighbouring days treated as related for 10 days (tomorrow) and 42 days (one month) | Stricter than testing only for an improvement, and it also shows if public data makes things worse |
| 26 Dec 2026 | **One-month forecasts are scored** when made from 1 March 2004 to 30 November 2018. The test ones start on 31 December 2018, so that all 30 days fall in 2019 or later | Keeps the two periods apart |
| 26 Dec 2026 | **Fake data test:** the real public data is slid along by a random number of years, 100 times, so that it keeps its own patterns but no longer matches the dates. As the opposite test, one input that really knows part of the answer is added | The first must be called useless and the second must be found |
| 26 Dec 2026 | **"Every topic that is not part of another"** is 20 topics. The infectious disease tracker is left out | It was created because of Covid, so including it would be hindsight |
| 26 Dec 2026 | **Fed meeting question:** the past-price model with and without the "meeting tomorrow" input, scored only on decision days | Isolates that one input |
| 26 Dec 2026 | **"Already unusually high" VIX** means above 90% of its values over the year before | Set before looking |
| 26 Dec 2026 | **Fix, found on fake data before any real comparison was seen.** The ridge penalty is now chosen by cross-validation over the whole learning window (5 blocks, with a gap of one outcome on each side of the block being tested), not on the last 200 days | 200 days hold only about 9 separate months, so the choice was close to random. In 12 trials, useless data made the one-month forecasts 4% to 47% worse, typically about 15%, so "public data does not help" would have meant nothing. With cross-validation the typical cost was about 3%. Every day used is still in the past when the forecast is made. The only trace of real data seen before this change was one test that mixed the real public data with a planted hint, where the method missed the hint |
| 26 Dec 2026 | **The method was chosen from two candidates on fake data:** plain cross-validation, and a more cautious version of it | Both removed most of the harm. The plain one found real hints more often |
| 26 Dec 2026 | **The method is final.** Commit `74c2016` marks it. The test-years code was written and rehearsed on 2017 and 2018 before 2019 onwards was opened | After this, only the line that opens the data changes |
| 26 Dec 2026 | **The test years were opened,** once, by changing the line `CUT`. The method was not changed afterwards | Three main results from 2004 to 2018 were repeated, with the same answer. The hint test in section 9 changed slightly on this run (5 of 20 strong one-month hints found, against 11 before), because the longer data shifts its random draws. Both say that the one-month test can miss real effects |
| 26 Dec 2026 | **Wording only:** the "hidden years" are now called the "test years" (Adrian) | "Hidden" sounded as if something were being concealed. They were only held back until the method was final. No number changed |
