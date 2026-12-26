"""Tries to break the headline result (27% lower error than EWMA). Run from the repository folder: python checks/audit_headline.py

Added on 26 December 2026, after the test years were opened. It changes nothing in the method.
"""
import json,warnings,builtins; warnings.filterwarnings("ignore")
import numpy as np,pandas as pd, matplotlib; matplotlib.use("Agg")
code=["".join(c["source"]) for c in json.load(open("volatility_forecast.ipynb"))["cells"] if c["cell_type"]=="code"]
sp={"print":lambda *a,**k:None}
for s in code:
    if "for _ in range(100):" in s: s=s[:s.index("live = n_days")]
    if "table = {" in s or "plt" in s: continue
    exec(s,sp)
    if "OPEN = " in s: break
P=builtins.print; D,Dh,dv,days=sp["D"],sp["Dh"],sp["day_var"],sp["days"]; q,dm=sp["qlike"],sp["dm_test"]
market,prices=sp["market"],sp["prices"]; da=sp["day_all"]; B=sp["BUILD_END"]
D=D.copy()
def cmp(n,a,b,act=None,idx=None):
    act=dv if act is None else act
    for lab,m in (("2004-18",a.index<=B),("2019-26",a.index>B)):
        i=a.index[m]; i=i if idx is None else i[idx(i)]
        x,y=q(act[i],a[i]),q(act[i],b[i]); P(f"{n:58s}{lab}  {100*(1-y.mean()/x.mean()):+6.1f}%  t={dm(x-y,10):.1f}  n={len(i)}")
E0,M2,M4=D["0 EWMA"],D["2 Past prices"],D["4 Past + VIX"]
P("--- headline as reported"); cmp("EWMA -> past+VIX",E0,M4)
P("--- 1. VIX is stamped 16:15, prices 16:00")
old=market.assign(vix=market.vix.shift(1)); M4o=da(old); cmp("EWMA -> past + YESTERDAY's VIX",E0,M4o); cmp("past -> past + YESTERDAY's VIX",M2,M4o)
P("--- 2. fair benchmark: EWMA refitted/corrected in the same rolling way")
ew=dv.dropna().ewm(alpha=.06,adjust=False).mean().reindex(days); Ec=da(pd.DataFrame({"e":np.log(ew)})); cmp("raw EWMA -> refitted EWMA",E0,Ec); cmp("refitted EWMA -> past+VIX",Ec,M4)
lv=D["0 EWMA"]; P("mean actual/forecast 2019-26:",{k:round(float((dv[Dh.index]/D[k][Dh.index]).mean()),2) for k in("0 EWMA","1 HAR","2 Past prices","4 Past + VIX")})
P("--- 3. does one episode drive it?")
cmp("without 2020",E0,M4,idx=lambda i:i.year!=2020)
g=(q(dv[Dh.index],E0[Dh.index]),q(dv[Dh.index],M4[Dh.index])); P("by year:",{int(y):f"{100*(1-g[1][g[1].index.year==y].mean()/g[0][g[0].index.year==y].mean()):+.0f}%" for y in range(2019,2027)})
x=g[0]-g[1]; P("without the 20 days with largest gains:",f"{100*(1-g[1].drop(x.nlargest(20).index).mean()/g[0].drop(x.nlargest(20).index).mean()):+.1f}%")
P("--- 4. other error scores, test years")
i=Dh.index; a=dv[i]
for k,f in(("raw EWMA",E0[i]),("refitted EWMA",Ec[i]),("past",M2[i]),("past+VIX",M4[i])): P(f"{k:15s} mean sq log error {((np.log(a)-np.log(f))**2).mean():.3f}   mean abs error in yearly vol points {(100*np.sqrt(252)*(np.sqrt(a)-np.sqrt(f)).abs()).mean():.2f}")
P("--- 5. target proxy: daytime part only (starts at next open, so no 16:00-16:15 overlap)")
day=sp["daytime"]; y=np.log(day.shift(-1)).values
ok=(day.dropna()>0).all(); P("daytime>0 always:",bool(ok))
if ok:
    rf=sp["rolling_forecast"]; T=sp["T_DAY_ALL"]; f=lambda X:pd.Series(rf(X,y,sp["END_DAY"],T),index=days[T+1])
    e=f(pd.DataFrame({"e":np.log(ew)})); cmp("daytime: refitted EWMA -> past+VIX",e,f(market),act=day); cmp("daytime: past -> past+VIX",f(prices),f(market),act=day)
