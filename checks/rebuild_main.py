"""Rebuild the three main comparisons another way. Run from the repository folder: python checks/rebuild_main.py

1. REBUILD: ridge is worked out by first removing past prices and the VIX from the public data (Frisch-Waugh)
   and then using scikit-learn. The notebook instead solves everything in one step.
2. SCRAMBLE: shuffle every input and outcome that day t may not use, and confirm that its forecast stays the same.
"""
import json, warnings
import numpy as np
import pandas as pd
from sklearn.linear_model import Ridge

warnings.filterwarnings("ignore")
code = ["".join(c["source"]) for c in json.load(open("volatility_forecast.ipynb", encoding="utf8"))["cells"] if c["cell_type"] == "code"]
sp = {"__name__": "check", "print": lambda *a, **k: None}
for src in code:
    if "for _ in range(100):" in src: src = src[:src.index("live = n_days")]      # skip the slow fake data test
    if "table = {" in src or "plt" in src: continue           # charts and one-off checks are not needed
    exec(src, sp)
    if "OPEN = " in src: break
inputs, days, market, prices = sp["inputs"], sp["days"], sp["market"], sp["prices"]
W, STEP, P = 1000, 21, np.logspace(-3, 3, 13)

def forecast(X, Z, y, horizon, times):
    A = np.column_stack([np.ones(len(X)), X]); out = []
    def done(t):                                                   # newest row whose outcome is finished on the evening of t
        if horizon == "day": return t - 1
        return max(s for s in range(t - 40, t) if days[s] + pd.Timedelta(days=30) <= days[t])
    def fit(rows, p):
        mu, sd = Z[rows].mean(0), Z[rows].std(0); sd[sd == 0] = np.inf
        z = (Z[rows] - mu) / sd
        qa, _ = np.linalg.qr(A[rows]); clean = lambda v: v - qa @ (qa.T @ v)
        g = Ridge(alpha=p * len(rows), fit_intercept=False, solver="cholesky").fit(clean(z), clean(y[rows])).coef_
        b = np.linalg.lstsq(A[rows], y[rows] - z @ g, rcond=None)[0]
        return lambda r: A[r] @ b + ((Z[r] - mu) / sd) @ g
    for a in range(0, len(times), STEP):
        t = times[a]; e = done(t); rows = np.arange(e - W + 1, e + 1); gap = t - e; miss = np.zeros(len(P))
        for f in range(5):
            block = rows[f * W // 5:(f + 1) * W // 5]
            rest = np.array([r for r in rows if r < block[0] - gap or r > block[-1] + gap])
            miss += [((y[block] - fit(rest, p)(block)) ** 2).mean() for p in P]
        f = fit(rows, P[miss.argmin()])
        out += list(np.exp(f(np.array(times[a:a + STEP]))) * np.exp(y[rows] - f(rows)).mean())
    return np.array(out)

cases = [("tomorrow, no VIX", prices, sp["DAILY"], sp["y_day"], "day", sp["T_DAY"], sp["day_models"]["3 Past + public"]),
         ("tomorrow, with VIX", market, sp["DAILY"], sp["y_day"], "day", sp["T_DAY"], sp["day_models"]["5 Past + VIX + public"]),
         ("one month, with VIX", market, sp["MONTHLY"], sp["y_month"], "month", sp["T_MONTH"], sp["month_models"]["VIX + past + public"])]
for name, X, cols, y, h, times, theirs in cases:
    mine = forecast(X.values, inputs[cols].values.astype(float), np.asarray(y), h, times)
    gap = np.abs(mine / theirs.values - 1).max(); assert gap < 1e-6, (name, gap)
    print(f"REBUILD passed: {name}, {len(mine):,} forecasts, largest relative difference {gap:.0e}")

if sp["OPEN"]:                                                     # once the hidden years are open, rebuild all years
    D, M = sp["D"], sp["M"]
    for name, X, cols, y, h, times, theirs in [
            ("tomorrow, no VIX", prices, sp["DAILY"], sp["y_day"], "day", sp["T_DAY_ALL"], D["3 Past + public"]),
            ("tomorrow, with VIX", market, sp["DAILY"], sp["y_day"], "day", sp["T_DAY_ALL"], D["5 Past + VIX + public"]),
            ("one month, with VIX", market, sp["MONTHLY"], sp["y_month"], "month", sp["T_MONTH_ALL"], M["VIX + past + public"])]:
        mine = forecast(X.values, inputs[cols].values.astype(float), np.asarray(y), h, times)
        gap = np.abs(mine / theirs.values - 1).max(); assert gap < 1e-6, (name, gap)
        print(f"REBUILD passed: {name}, all years, {len(mine):,} forecasts, largest relative difference {gap:.0e}")

rng = np.random.default_rng(4)
for name, X, cols, y, h, times, theirs in cases:
    for k in rng.choice(len(times) - 50, 6, replace=False):
        t = times[k]; X2, Z2, y2 = X.copy(), inputs[cols].copy(), np.array(y, float)
        X2.iloc[t + 1:] = rng.normal(0, 5, X2.iloc[t + 1:].shape); Z2.iloc[t + 1:] = rng.normal(0, 5, Z2.iloc[t + 1:].shape)
        unfinished = t if h == "day" else next(s for s in range(t - 40, t + 1) if days[s] + pd.Timedelta(days=30) > days[t])
        y2[unfinished:] = rng.normal(0, 5, len(y2) - unfinished)
        new = sp["rolling_forecast"](X2, y2, sp["END_DAY"] if h == "day" else sp["END_MONTH"], times[:k + 1], Z2)
        assert np.allclose(new, theirs.values[:k + 1], rtol=1e-12, atol=0), (name, days[t])      # allows only rounding in the last digits
print("SCRAMBLE passed: 18 forecasts did not change when everything they may not use was replaced with noise")
