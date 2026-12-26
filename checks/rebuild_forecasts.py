"""Two checks on the past-price forecasts. Run from the repository folder: python checks/rebuild_forecasts.py

1. REBUILD: work out every forecast and score again with separate code and a different regression library.
2. SCRAMBLE: shuffle all prices after day t, run the notebook's own code again, and confirm that no
   forecast made on or before day t changes.
"""
import json, math, random, warnings
import numpy as np
import pandas as pd
import statsmodels.api as sm

warnings.filterwarnings("ignore")
code = ["".join(c["source"]) for c in json.load(open("volatility_forecast.ipynb", encoding="utf8"))["cells"] if c["cell_type"] == "code"]
need = ["CUT = ", "def load_spy", "month_ahead(v)", "def forecast_tomorrow", "def qlike"]      # only the cells that use prices

def run(change=None):
    space = {"__name__": "check", "print": lambda *a, **k: None}
    for src in (c for c in code if any(k in c for k in need)):
        exec(compile(src, "cell", "exec", optimize=1), space)
        if change and "CUT = " in src:
            plain = space["cut"]; space["cut"] = lambda x: change(plain(x))
    return space

base = run()

# 1. rebuild
px = pd.read_csv(f"data/raw/spy_to_{base['CUT'].year}.csv", parse_dates=["Date"]); px = px[px["Date"] <= base["BUILD_END"]].reset_index(drop=True)
O, H, L, C = (px[k].tolist() for k in ["Open", "High", "Low", "Close"]); D = px["Date"].tolist(); n = len(D)
var = [math.nan] + [math.log(O[i] / C[i-1])**2 + 0.5 * math.log(H[i] / L[i])**2 - (2 * math.log(2) - 1) * math.log(C[i] / O[i])**2 for i in range(1, n)]
avg = lambda a, b: sum(var[a:b]) / (b - a)                      # average variance over positions a to b-1
def row(t):
    sd, sd_week = math.sqrt(avg(t - 22, t)), math.sqrt(avg(t - 26, t - 4))
    r, r5 = math.log(C[t] / C[t-1]), math.log(C[t] / C[t-5])
    return [math.log(var[t]), math.log(avg(t - 4, t + 1)), math.log(avg(t - 21, t + 1)),
            max(-r / sd, 0), max(-r5 / (sd_week * math.sqrt(5)), 0), float(abs(r) > 3 * sd)]
X = {t: row(t) for t in range(40, n)}
start = next(i for i, d in enumerate(D) if d >= pd.Timestamp("2004-03-01")) - 1
for name, k in [("1 HAR", 3), ("2 Past prices", 6)]:
    mine = []
    for t in range(start, n - 1):
        if (t - start) % 21 == 0:
            fit = sm.OLS([math.log(var[s + 1]) for s in range(t - 1000, t)], sm.add_constant(np.array([X[s][:k] for s in range(t - 1000, t)]), has_constant="add")).fit()
            fix = np.mean(np.exp(fit.resid))
        mine.append(math.exp(fit.params[0] + float(np.dot(fit.params[1:], X[t][:k]))) * fix)
    gap = np.abs(np.array(mine) / base["tomorrow"][name].values - 1).max()
    act = np.array(var[start + 1:]); q = np.mean(act / mine - np.log(act / mine) - 1)
    assert gap < 1e-6 and abs(q - base["loss"][name].mean()) < 1e-8, (name, gap)
    print(f"REBUILD passed: {name}, {len(mine):,} forecasts, QLIKE {q:.4f}, largest relative difference {gap:.0e}")
e = var[1]; ew = []
for i in range(2, n + 1):
    ew.append(e)
    if i < n: e = 0.94 * e + 0.06 * var[i]
assert np.allclose(ew[start - 1:start - 1 + len(base["tomorrow"])], base["tomorrow"]["0 EWMA"].values, rtol=1e-9); print("REBUILD passed: 0 EWMA")

# 2. scramble
random.seed(3); days = base["days"]
for t in sorted(random.sample(list(days[(days > "2004-03-01") & (days < "2018-06-01")]), 6)) + [pd.Timestamp("2008-09-12")]:
    rng = np.random.default_rng(5)
    def change(x):
        x = x.copy(); late = x.index > t
        x[late] = x[late].values[rng.permutation(late.sum())]; return x
    new = run(change)["tomorrow"]; k = days.get_loc(t) + 1
    pd.testing.assert_frame_equal(new[:days[k]], base["tomorrow"][:days[k]], check_exact=True)
    assert (new[days[k + 5]:] != base["tomorrow"][days[k + 5]:]).any().all()
print("SCRAMBLE passed: 7 days, including the Friday before Lehman failed")
