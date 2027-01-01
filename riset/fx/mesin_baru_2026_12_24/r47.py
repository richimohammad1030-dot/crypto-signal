"""R47 bursa Tiongkok tutup -> AUD/NZD sesi Eropa. Aturan: PRADAFTAR_R47.md. python r47.py unduh | nilai | --uji <varian>"""
import sys, urllib.request; ARG = sys.argv[1:]; sys.argv = sys.argv[:1]; from alat import *; from r11 import pf
KODE = {"S": ("000001.SS", 8, 7 * 3600 + 300), "H": ("%5EHSI", 8, 8 * 3600 + 900)}; ISI = {"US": ("AUDUSD", "NZDUSD"), "JP": ("AUDJPY", "NZDJPY")}
VAR = {f"{b} {z} {i}": (b, z, i) for b in "SH" for z in (1.0, .5) for i in ("US", "JP")}
def unduh():
    for k, (s, _, _) in KODE.items():
        u = f"https://query1.finance.yahoo.com/v8/finance/chart/{s}?period1=1104537600&period2={TS('2026-11-14')}&interval=1d"
        r = json.load(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=60))["chart"]["result"][0]
        json.dump(dict(t=r["timestamp"], c=r["indicators"]["quote"][0]["close"]), open(f"{FXD}/sumber/bursa_{k}.json", "w")); print(k, len(r["timestamp"]))
def sinyal(k):
    d = json.load(open(f"{FXD}/sumber/bursa_{k}.json")); h = [(int(t) + KODE[k][1] * 3600) // HARI for t in d["t"]]          # tanggal setempat (UTC+8)
    s = pd.Series(d["c"], h, dtype=float).dropna(); s = s[~s.index.duplicated(keep="first")]; r = s.pct_change(); return r / r.rolling(60, min_periods=40).std().shift()
def dagang(k, amb, isi, a, b):
    T = []
    for g, z in sinyal(k).items():
        ts = int(g) * HARI + KODE[k][2]
        if not (a <= ts < b) or not np.isfinite(z) or abs(z) < amb or (g + 3) % 7 > 4: continue
        L = [y for p in ISI[isi] if (y := trade(P(p), ts, int(np.sign(z)), P(p).D.atr0.get(g, np.nan), int(g) * HARI + 16 * 3600))]
        if L: T.append(dict(p="KRJ", t0=L[0]["t0"], t1=max(y["t1"] for y in L), d=0, s="R47", **{q: float(np.mean([y[q] for y in L])) for q in ("r", "rs", "b")}))
    return T
if __name__ == "__main__":
    if "unduh" in ARG: unduh(); sys.exit()
    u = "--uji" in ARG; a, b = UJI if u else PILIH
    for nm, v in VAR.items():
        if u and nm != " ".join(ARG[1:]): continue
        T = dagang(*v, a, b); s = lapor(nm, T, u); print(f"    PF {pf(T):.3f} stres {pf(T, 'rs'):.3f} avg stres {np.mean([y['rs'] for y in T]):+.3f} kotor {np.mean([y['r'] + y['b'] for y in T]):+.3f} · {len(T) / ((b - a) / 31557600):.0f}/thn")
