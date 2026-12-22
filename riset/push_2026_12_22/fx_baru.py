"""P4.2: bot FX baru = P3-M5 (WF) + PORT; vol sama (diukur IS 2015-2018), risiko total ex-ante DD stres IS -> 15%. Harian; stres: P3 -0,05R/trade,
PORT memakai versi DENGAN swap. Pembanding P_rasio = mesin LIVE FX di M5 yang sama."""
import sys, os, pickle, numpy as np, pandas as pd
R = os.path.abspath(os.path.join(os.path.dirname(__file__), "..")); sys.path[:0] = [R, f"{R}/massal"]
import signifikansi as S
E = "/home/claude/ext/"; d = pickle.load(open(E + "p3m5.pkl", "rb")); hari = pd.bdate_range("2015-06-01", "2026-11-12")
def hr(tr, s=0): x = pd.Series([a["r"] - s for a in tr], pd.to_datetime([int(a["t1"]) // 86400 * 86400 for a in tr], unit="s")).groupby(level=0).sum(); return x.reindex(hari).fillna(0)
P3 = {s: hr(d["is0"] + d["uji"], s) for s in (0, .05)}; J = {s: hr([x for x in d["base"] if x["t0"] < 1794528000], s) for s in (0, .05)}
PT = {0: pd.read_pickle(E + "port_tan.pkl"), .05: pd.read_pickle(E + "port_dgn.pkl")}; PT = {k: v.reindex(hari).fillna(0) for k, v in PT.items()}
ii = hari < "2019-01-01"; k = P3[0][ii].std() / PT[0][ii].std()
dd = lambda x: float((x.cumsum().cummax().clip(lower=0) - x.cumsum()).max())
sh = lambda x: x.mean() / x.std() * 252 ** .5
for nm, w in (("P3 saja", 0), ("P3 + PORT vol sama", 1)):
    G = {s: P3[s] + w * k * PT[s] for s in (0, .05)}; risk = 15 / dd(G[.05][ii]); print(f"\n== {nm} · risiko per R {risk:.2f}% (DD stres IS {dd(G[.05][ii]):.1f}R)")
    risk = min(risk, 1.0)
    for s in (0, .05):
        x = G[s][~ii]; print(f" {'stres' if s else 'normal'} OOS 2019+: {x.sum() / (len(x) / 261) * risk:+.1f}%/thn DD {dd(x) * risk:.1f}% Sharpe {sh(x):.2f} | thn", {int(y): round(float(v) * risk, 1) for y, v in (G[s]).groupby(hari.year).sum().items()})
        q = lambda a, b, t: S.banding([(int(i.timestamp()), float(v)) for i, v in a.items()], [(int(i.timestamp()), float(v)) for i, v in b.items()], int(pd.Timestamp(t).timestamp()), sims=4000)["P_rasio_lebih_baik"]
        print("   P_rasio vs live 2019+", q(J[s], G[s], "2019-01-01"), "2023+", q(J[s], G[s], "2023-01-01"))
print("korelasi P3-PORT", round(P3[0].corr(PT[0]), 3), "Sharpe P3 OOS", round(sh(P3[0][~ii]), 2), "live", round(sh(J[0][~ii]), 2))
