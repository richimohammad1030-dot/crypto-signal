"""R48 arus asing harian bursa Taiwan -> AUD/NZD. Aturan: PRADAFTAR_R48.md. python r48.py unduh | nilai | --uji <varian>"""
import sys, time, urllib.request; ARG = sys.argv[1:]; sys.argv = sys.argv[:1]; from alat import *; from r11 import pf
ISI = {"US": ("AUDUSD", "NZDUSD"), "JP": ("AUDJPY", "NZDJPY")}; MASUK = {"B": None, "S": 10 * 3600}
VAR = {f"{s} {m} {i}": (s, m, i) for s in "HL" for m in "BS" for i in ("US", "JP")}
def unduh():                                                             # FinMind (salinan TWSE BFI82U), per tahun karena batas permintaan anonim
    for y in range(2005, 2027):
        f = f"{FXD}/sumber/tw_{y}.json"
        while not (os.path.exists(f) and "data" in json.load(open(f))):
            u = f"https://api.finmindtrade.com/api/v4/data?dataset=TaiwanStockTotalInstitutionalInvestors&start_date={y}-01-01&end_date={y}-12-31"
            open(f, "wb").write(urllib.request.urlopen(u, timeout=60).read()); time.sleep(10)
@functools.lru_cache(None)
def sinyal(s):
    L = [r for y in range(2005, 2027) for r in json.load(open(f"{FXD}/sumber/tw_{y}.json"))["data"] if r["name"] == "Foreign_Investor"]
    d = pd.DataFrame(L); g = pd.to_datetime(d.date).values.astype("datetime64[D]").astype(np.int64)
    n = pd.Series((d.buy - d.sell).values, g, dtype=float); n = n[~n.index.duplicated()].sort_index(); n = n[(n.index + 3) % 7 < 5]   # buang hari bursa Sabtu
    if s == "L": n = n.rolling(5).sum()
    return n / n.rolling(60, min_periods=40).std().shift()
def hari_fx_berikut(g):
    g += 1
    while (g + 3) % 7 > 4: g += 1
    return g
def dagang(s, m, isi, a, b):
    T = []
    for g, z in sinyal(s).items():
        if not np.isfinite(z) or abs(z) < 1.0: continue
        h = hari_fx_berikut(int(g)) if m == "B" else int(g); ts = h * HARI + (300 if m == "B" else MASUK[m])
        if not (a <= ts < b): continue
        L = [y for p in ISI[isi] if (y := trade(P(p), ts, int(np.sign(z)), P(p).D.atr0.get(h, np.nan), h * HARI + 16 * 3600))]
        if L: T.append(dict(p="KRJ", t0=L[0]["t0"], t1=max(y["t1"] for y in L), d=0, s="R48", **{q: float(np.mean([y[q] for y in L])) for q in ("r", "rs", "b")}))
    return T
if __name__ == "__main__":
    if "unduh" in ARG: unduh(); sys.exit()
    u = "--uji" in ARG; a, b = UJI if u else PILIH
    for nm, v in VAR.items():
        if u and nm != " ".join(ARG[1:]): continue
        T = dagang(*v, a, b); s = lapor(nm, T, u); print(f"    PF {pf(T):.3f} stres {pf(T, 'rs'):.3f} avg stres {np.mean([y['rs'] for y in T]):+.3f} kotor {np.mean([y['r'] + y['b'] for y in T]):+.3f} · {len(T) / ((b - a) / 31557600):.0f}/thn")
