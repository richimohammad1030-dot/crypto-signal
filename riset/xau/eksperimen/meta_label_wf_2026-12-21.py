"""#144 (21 Des 2026 dini hari, sesi direktur). META-LABELING WF untuk juara XAU [lit] Lopez de Prado 2018 "Advances in Financial
Machine Learning" (meta-labeling): model kedua menilai peluang menang tiap sinyal juara; sinyal berpeluang rendah dilewati.
Belum pernah diuji di XAU (ML hanya di crypto, riset/ml_walkforward.py).
Pra-registrasi (ditetapkan sebelum dijalankan):
 fitur saat sinyal (bar ip): RSI2 searah (d*(50-RSI2)/50), ATR relatif (A/rata 480 bar - 1), tren searah (d*tanda(C-EMA200 H1)),
 gerak 24 jam searah (d*(C-C[-24])/A), jarak SL relatif (r0/A), biaya per R (0,40/r0), one-hot strategi (MR, K6, KOMBO, SUS).
 label = r setelah biaya > 0. Model = regresi logistik L2 (numpy, lambda 1,0), distandarkan per data latih.
 WF tahunan 2015-2026: latih trade yang tutup sebelum 1 Jan Y (mulai 2004), nilai trade dibuka di Y.
 Aturan: p < tertil bawah prediksi data latih -> trade dilewati (w=0); lainnya tetap.
 Klaim: WF 2015+ normal & stres -0,03R + P_rasio vs juara. Tanpa varian lain."""
import sys, os, numpy as np
REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path[:0] = [f"{REPO}/riset", f"{REPO}/riset/massal"]
import xau as B, inti, signifikansi as S
D, A, F = B.muat(None); T, O, H, L, C = D
M = B.Mesin(D, A, F); raw = [x for x in M.trades() if x["w"] > 0]; j = B.ke_inti(raw)
d = np.diff(C, prepend=C[0]); up = np.maximum(d, 0); dn = np.maximum(-d, 0)
def ema(x, n):
    a = 2 / (n + 1); o = np.empty_like(x); o[0] = x[0]
    for i in range(1, len(x)): o[i] = a * x[i] + (1 - a) * o[i - 1]
    return o
ru, rd = ema(up, 3), ema(dn, 3); rsi = 100 - 100 / (1 + ru / np.maximum(rd, 1e-12)); e200 = ema(C, 200)
cA = np.cumsum(np.concatenate([[0], A]))
ST = ("MR", "K6", "KOMBO", "SUS")
def fitur(x):
    i, s = int(x["ip"]), x["d"]; ar = A[i] / max((cA[i] - cA[max(0, i - 480)]) / max(1, i - max(0, i - 480)), 1e-9) - 1
    return [s * (50 - rsi[i]) / 50, ar, s * np.sign(C[i] - e200[i]), s * (C[i] - C[max(0, i - 24)]) / A[i], x["r0"] / A[i],
            B.BIAYA / x["r0"]] + [1.0 if x.get("strat") == k else 0.0 for k in ST]
X = np.array([fitur(x) for x in raw]); y = np.array([1.0 if q["r"] > 0 else 0.0 for q in j])
t0 = np.array([q["t0"] for q in j]); t1 = np.array([q["t1"] for q in j])
def logit(Xt, yt, lam=1.0, it=400, lr=0.1):
    w = np.zeros(Xt.shape[1] + 1); Xb = np.hstack([Xt, np.ones((len(Xt), 1))])
    for _ in range(it):
        p = 1 / (1 + np.exp(-Xb @ w)); g = Xb.T @ (p - yt) / len(yt); g[:-1] += lam * w[:-1] / len(yt); w -= lr * g * 10
    return w
keep = np.ones(len(j)); yr = lambda t: int(inti.ts and __import__("datetime").datetime.utcfromtimestamp(t).year)
for Y in range(2015, 2027):
    a = inti.ts(f"{Y}-01-01"); b = inti.ts(f"{Y+1}-01-01")
    tr_, te = t1 < a, (t0 >= a) & (t0 < b)
    mu, sd = X[tr_].mean(0), X[tr_].std(0) + 1e-9; sd[-4:] = 1; mu[-4:] = 0
    w = logit((X[tr_] - mu) / sd, y[tr_])
    pr = lambda Z: 1 / (1 + np.exp(-(np.hstack([(Z - mu) / sd, np.ones((len(Z), 1))]) @ w)))
    q1 = np.quantile(pr(X[tr_]), 1 / 3); pt = pr(X[te]); keep[te] = (pt >= q1).astype(float)
    print(Y, f"latih {tr_.sum()} uji {te.sum()} dilewati {int((pt < q1).sum())} WR dilewati {y[te][pt<q1].mean():.2f} dipakai {y[te][pt>=q1].mean():.2f}")
jm = [dict(q, r=q["r"] * k, w=q["w"] * k) for q, k in zip(j, keep) if k > 0]
pj = lambda tr: [(int(x["t1"]), float(x["r"])) for x in tr]
a15 = int(inti.ts("2015-01-01")); f = lambda s: (f"minus {s['minus']} PF {s['pf']:.2f} WR {s['wr']:.0%} {s['persen']:+.1f}%/thn DD {s['dd']:.1f}% runtun {s['beruntun']} mgg {s['mgg']:.1f} lolos {s['n_lolos']}/7")
for lab, J, Jm in (("normal", j, jm), ("stres", [dict(q, r=q["r"] - 0.03) for q in j], [dict(q, r=q["r"] - 0.03) for q in jm])):
    sj = inti.nilai(J, 0.5, "2015-01-01", None, 3, 2015); sm = inti.nilai(Jm, 0.5, "2015-01-01", None, 3, 2015)
    P = S.banding(pj([q for q in J if q["t0"] >= a15]), pj(Jm), a15, sims=3000)["P_rasio_lebih_baik"]
    print(f"{lab}: juara", f(sj)); print(f"{lab}: #144 ", f(sm), f"| P {P:.3f}"); print("   thn", {k: round(float(v), 1) for k, v in sm["thn"].items()})
