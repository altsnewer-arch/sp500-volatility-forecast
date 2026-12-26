"""Two checks on stage 1. Run from the repository folder: python checks/rebuild_inputs.py

1. REBUILD: work out the targets and inputs again for 60 random days, with plain loops that share
   no code with the notebook, and compare.
2. SCRAMBLE: for 8 random days t, shuffle every raw value that day t is not allowed to see, run the
   notebook's own code again, and confirm that the inputs for day t do not change.
"""
import io, json, math, random, statistics as st, warnings, zipfile
from bisect import bisect_right
from datetime import date, timedelta as td
import numpy as np
import pandas as pd

RAW = "data/raw/"
warnings.filterwarnings("ignore", "invalid value encountered in log")     # shuffled prices are not real prices
code = [("".join(c["source"])) for c in json.load(open("volatility_forecast.ipynb", encoding="utf8"))["cells"] if c["cell_type"] == "code"]

def run(change=None, change_ads=None):
    """Run the notebook's code. `change` alters each raw table as it is loaded. Its own asserts are switched off."""
    space = {"__name__": "check", "print": lambda *a, **k: None}
    for n, src in enumerate(code):
        if "used[name].dropna()" in src: break                    # inputs are complete here
        if change_ads and "ads = load_ads()" in src: src = src.replace("ads = load_ads()", "ads = change_ads(load_ads())")
        exec(compile(src, f"cell {n}", "exec", optimize=1), space)
        if n == 0 and change:
            plain = space["cut"]
            space["cut"] = lambda x: change(plain(x))
            space["change_ads"] = change_ads
    return space

base = run()
inputs, days = base["inputs"], base["days"]
random.seed(7)
pool = [d for d in days if pd.Timestamp("2004-03-01") <= d <= pd.Timestamp("2018-11-30")]

# ---------------------------------------------------------------- 1. rebuild
def table(d, col): return {k.date(): float(v) for k, v in zip(d.index, d[col]) if v == v}
END = base["CUT"]
px = pd.read_csv(RAW + f"spy_to_{END.year}.csv", parse_dates=["Date"]).set_index("Date")
cal = [d.date() for d in px.index]
O, H, L, C = ([float(x) for x in px[k]] for k in ["Open", "High", "Low", "Close"])
e = pd.read_csv(RAW + "epu.csv").dropna()
epu = {date(int(y), int(m), int(d)): float(v) for d, m, y, v in e[["day", "month", "year", "daily_policy_index"]].values}
gpr = table(pd.read_excel(RAW + "gpr.xls").set_index("date"), "GPRD")
tone = table(pd.read_excel(RAW + "sentiment.xlsx", sheet_name="Data").dropna().set_index("date"), "News Sentiment")
fed = pd.read_excel(RAW + "fed.xlsx", sheet_name="Statements")
fed = {pd.Timestamp(d).date(): abs(float(s)) for d, u, s in fed[["Date", "Unscheduled", "UST2Y"]].values if u == 0}
ust = pd.concat([pd.read_csv(RAW + f"ust_{y}.csv") for y in range(1999, END.year + 1)])
ust = {date(int(d[6:]), int(d[:2]), int(d[3:5])): (a, b, c) for d, a, b, c in ust[["Date", "3 Mo", "2 Yr", "10 Yr"]].values}
ofr = pd.read_csv(RAW + "ofr.csv", parse_dates=["Date"]).set_index("Date")
credit, funding = table(ofr, "Credit"), table(ofr, "Funding")
emv = pd.read_excel(RAW + "emv.xlsx"); emv = emv[emv["Month"].notna()]
emv = {(int(r["Year"]), int(r["Month"])): r for _, r in emv.iterrows()}
from python_calamine import CalamineWorkbook
with zipfile.ZipFile(RAW + "ads_vintages.zip") as z:
    ads = CalamineWorkbook.from_filelike(io.BytesIO(z.read(z.namelist()[0]))).get_sheet_by_index(0).to_python()
ads_versions = [date(2000 + int(k[-2:]), int(k[-6:-4]), int(k[-4:-2])) for k in ads[0][1:]]
ads_row = {date(*map(int, r[0].split(":"))): r for r in ads[1:]}

def mean_of(s, end, n): return st.fmean(s[end - td(days=j)] for j in range(n))
def back(s, d):
    """Newest key on or before d."""
    while d not in s: d -= td(days=1)
    return d
def fill(s, d): return s[back(s, d)]
def variance(i):
    a, b, u, w = math.log(O[i] / C[i - 1]), math.log(H[i] / L[i]), math.log(C[i] / O[i]), 2 * math.log(2) - 1
    return a * a + 0.5 * b * b - w * u * u

def by_hand(t):
    i = cal.index(t); out = {}
    out["target_tomorrow"] = math.log(variance(i + 1))
    out["target_month"] = math.log(sum(variance(j) for j in range(i + 1, len(cal)) if cal[j] <= t + td(days=30)))
    for name, s, delay in [("policy", epu, 1), ("geo", gpr, 7)]:
        end = t - td(days=delay)
        out[name + "_level"] = math.log(mean_of(s, end, 7))
        out[name + "_change"] = out[name + "_level"] - math.log(mean_of(s, end - td(days=7), 60))
    end = t - td(days=7)
    out["tone_level"] = fill(tone, end)
    out["tone_change"] = out["tone_level"] - st.fmean(fill(tone, end - td(days=j)) for j in range(1, 61))
    nxt = cal[i + 1]
    out["fed_tomorrow"] = float(nxt in fed)
    recent = [d for d in cal[max(i - 4, 0): i + 1] if d in fed]            # a decision in the last 5 trading days, today included
    out["fed_surprise"] = fed[recent[-1]] if recent else 0.0
    out["fed_next30"] = float(sum(t < d <= t + td(days=30) for d in fed))
    if t < date(2020, 3, 15) and t + td(days=30) >= date(2020, 3, 18): out["fed_next30"] += 1      # planned, later cancelled
    published = sorted(d for d, v in ust.items() if v[1] == v[1] and d <= t - td(days=1))
    out["yield2_change"] = ust[published[-1]][1] - ust[published[-22]][1]
    d = t - td(days=1)
    while d not in ust or ust[d][0] != ust[d][0] or ust[d][2] != ust[d][2]: d -= td(days=1)
    out["slope"] = ust[d][2] - ust[d][0]
    k = max(bisect_right(ads_versions, t - td(days=1)) - 1, 0)
    d = t - td(days=7)
    while ads_row[d][k + 1] == "": d -= td(days=1)
    out["economy"] = ads_row[d][k + 1]
    out["stress_credit"], out["stress_funding"] = fill(credit, t - td(days=3)), fill(funding, t - td(days=3))
    back_months = 1 if t.day >= 15 else 2
    m = t.year * 12 + t.month - 1 - back_months
    r = emv[(m // 12, m % 12 + 1)]
    for name, col in base["TOPICS"].items():
        out["topic_" + name] = float(r[col if col in r else col + " "]) / float(r["Overall EMV Tracker"])
    return out

worst = 0.0
sample = random.sample(pool, 60) + [pd.Timestamp("2008-12-15"), pd.Timestamp("2008-12-16"), pd.Timestamp("2008-12-23")]
if END > base["BUILD_END"]:                                      # once the hidden years are open, check those too
    sample += random.sample([d for d in days if pd.Timestamp("2018-12-31") <= d <= END - pd.Timedelta(days=31)], 40) + [pd.Timestamp("2020-03-02")]
for t in sample:
    mine = by_hand(t.date())
    theirs = {**inputs.loc[t].to_dict(), "target_tomorrow": base["targets"].at[t, "tomorrow"], "target_month": base["targets"].at[t, "month"]}
    assert set(mine) == set(theirs), set(mine) ^ set(theirs)
    for k in mine:
        gap = abs(mine[k] - theirs[k]); worst = max(worst, gap)
        assert gap < 1e-8, (t.date(), k, mine[k], theirs[k])
print(f"REBUILD passed: {len(sample)} days, {len(mine)} numbers each. Largest difference {worst:.1e}")

# ---------------------------------------------------------------- 2. scramble
RULE = {"daily_policy_index": 1, "GPRD": 7, "News Sentiment": 7, "UST2Y": 0, "2 Yr": 1, "Credit": 3, "vix": 0, "Open": 0}

def scramble_for(t, rng):
    def mix(x, hidden):
        x = x.copy(); n = int(hidden.sum())
        noise = rng.uniform(0.2, 5, (n, x.shape[1]) if x.ndim == 2 else n)
        x[hidden] = (np.abs(x[hidden].values) + 0.1) * noise
        return x
    def change(x):
        names = list(x.columns) if x.ndim == 2 else [x.name]
        if "Overall EMV Tracker" in names: return mix(x, x.index + pd.DateOffset(months=1, days=14) > t)
        delay = next(v for k, v in RULE.items() if k in names)
        return mix(x, x.index > t - pd.Timedelta(days=delay))
    def change_ads(a):
        a = a.copy(); first = a["version"].min()
        hidden = ((a["version"] > t - pd.Timedelta(days=1)) & (a["version"] > first)) | (a["date"] > t - pd.Timedelta(days=7))
        a.loc[hidden, "ads"] = rng.uniform(5, 50, int(hidden.sum()))
        return a
    return change, change_ads

for t in sorted(random.sample(pool, 7)) + [pd.Timestamp("2008-12-15")]:
    new = run(*scramble_for(t, np.random.default_rng(1)))
    pd.testing.assert_series_equal(new["inputs"].loc[t], inputs.loc[t], check_exact=True)
    pd.testing.assert_series_equal(new["day_var"][:t], base["day_var"][:t], check_exact=True)
    later = new["inputs"][t + pd.Timedelta(days=70):].drop(columns=["fed_tomorrow", "fed_next30"], errors="ignore")
    if len(later): assert ((later - inputs.loc[later.index, later.columns]).abs().max() > 0).all()      # the scramble really did something
print("SCRAMBLE passed: 8 days. Inputs for day t did not change when everything it may not see was shuffled")
