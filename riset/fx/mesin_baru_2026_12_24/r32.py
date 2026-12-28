"""R32 volume kontrak berjangka mata uang (CME, Yahoo). Aturan: PRADAFTAR_R32.md. python r32.py unduh | cek | (kosong = PILIH) | --uji VARIAN"""
import sys, subprocess; from alat import *; from r11 import pf
K = {"6E": "EURUSD", "6B": "GBPUSD", "6J": "USDJPY", "6A": "AUDUSD", "6C": "USDCAD", "6S": "USDCHF", "6N": "NZDUSD"}; BER = FXD + "/sumber/cme_vol.csv"
arah = lambda p: -1 if p.startswith("USD") else 1                                                      # +1 = harga naik berarti mata uang asing menguat
def unduh():
    D = {}
    for s, p in K.items():
        u = f"https://query1.finance.yahoo.com/v8/finance/chart/{s}=F?period1=1104537600&period2=1794614400&interval=1d"
        q = json.loads(subprocess.run(["curl", "-sL", "-m", "90", "--retry", "3", "-A", "Mozilla/5.0", u], capture_output=True, text=True).stdout)["chart"]["result"][0]
        D[p] = pd.Series(q["indicators"]["quote"][0]["volume"], np.array(q["timestamp"]) // HARI, dtype=float)
    pd.DataFrame(D).to_csv(BER); print(pd.DataFrame(D).notna().sum().to_dict())
def ganti():
    I = pd.date_range("2005-01-01", "2027-01-01", freq="WOM-3WED"); return {int(d.timestamp()) // HARI for m in I[I.month % 3 == 0] for d in pd.bdate_range(m - pd.offsets.BDay(5), m + pd.offsets.BDay(1))}
@functools.lru_cache(None)
def sinyal():
    """per pasangan: V, Vs (di luar volatilitas), G (gerak searah mata uang asing), indeks hari UTC; semuanya diketahui di akhir hari D"""
    F = pd.read_csv(BER, index_col=0); R = ganti(); O = {}
    for p in K.values():
        v = F[p]; v = v[(v > 0) & ~v.index.isin(R)]; m = v.rolling(20).median().shift(); V = np.log(v / m).where(m >= 1000)
        D = P(p).D; x = np.log((D.h - D.l) / D.atr0).reindex(V.index); x = x.where(np.isfinite(x)); ok = V.notna() & x.notna(); a, b_ = V[ok], x[ok]
        mx, mv = b_.rolling(250).mean().shift(), a.rolling(250).mean().shift(); b = ((a * b_).rolling(250).mean().shift() - mx * mv) / ((b_ ** 2).rolling(250).mean().shift() - mx ** 2)
        Vs = (a - mv) - b * (b_ - mx); O[p] = pd.DataFrame(dict(V=V, Vs=Vs.reindex(V.index), G=arah(p) * ((D.c - D.o) / D.atr0).where(D.n >= 200).reindex(V.index), x=x))
    return O
def buka(p, D, s, jam):
    """hari kerja sesudah D, 00:00 UTC; s = +1 beli mata uang asing"""
    w = (D + 3) % 7; h = D + (3 if w == 4 else 1); t = h * HARI; e = t + (16 if jam == 16 else 72 if (h + 3) % 7 == 4 else 24) * 3600
    return trade(P(p), t, s * arah(p), P(p).D.atr0.get(h, np.nan), e)
def dagang(kel, u, w, a, b, balik=False):
    O = sinyal(); T = []; hari = range(a // HARI, b // HARI)
    if kel == "A":
        V = pd.DataFrame({p: O[p][u] for p in O}); G = pd.DataFrame({p: O[p].G for p in O}); V = V.where(G.notna())
        for D, r in V.iterrows():
            r = r.dropna()
            if D not in hari or len(r) < 5: continue
            L = r.sort_values(ascending=not balik, kind="stable").index[:3]; g = G.loc[D, L].sort_values(kind="stable")
            T += [buka(g.index[0], D, 1, w), buka(g.index[-1], D, -1, w)]
    else:
        s = -1 if kel == "B" else 1; s = -s if balik else s
        for p, f in O.items():
            for D in f.index[(s * f.V >= u) & (f.G.abs() >= w)]:
                if D in hari: T.append(buka(p, D, -int(np.sign(f.G[D])), 16))
    return [t for t in T if t]
VAR = {"A V 16 utama": ("A", "V", 16), "A Vsisa 16": ("A", "Vs", 16), "A V 24j": ("A", "V", 24), "A Vsisa 24j": ("A", "Vs", 24)}
VAR |= {f"B -{u} g{g}": ("B", u, g) for u in (.15, .30) for g in (.25, .5)} | {f"C +{u} g{g}": ("C", u, g) for u in (.25, .5) for g in (.5, 1.)}
if __name__ == "__main__":
    if "unduh" in sys.argv: unduh(); sys.exit()
    if "cek" in sys.argv:
        for p, f in sinyal().items():
            f = f[f.index < PILIH[1] // HARI]; D = np.log((P(p).D.h - P(p).D.l) / P(p).D.atr0); D = D.where(np.isfinite(D))
            print(p, "korelasi V dgn rentang hari -1/0/+1:", [round(f.V.corr(D.reindex(f.index + k).set_axis(f.index)), 2) for k in (-1, 0, 1)], "| Vsisa 0:", round(f.Vs.corr(f.x), 2), "n", int(f.V.notna().sum()))
        sys.exit()
    if "--uji" in sys.argv: v = sys.argv[sys.argv.index("--uji") + 1]; T = dagang(*VAR[v], *UJI); lapor(v, T, True); print("PF", round(pf(T), 3), round(pf(T, "rs"), 3)); sys.exit()
    for nm, v in VAR.items():
        T = dagang(*v, *PILIH); lapor(nm, T); B = dagang(*v, *PILIH, balik=True); k = lambda T: np.mean([y["r"] + y["b"] for y in T])
        print(f"    PF {pf(T):.3f} stres {pf(T, 'rs'):.3f} · {len(T) / 11:.0f}/thn · sebelum biaya {k(T):+.3f}R · PEMBANDING volume lawan: n {len(B)} Sharpe {ring(B, *PILIH)['S']:+.2f} sebelum biaya {k(B):+.3f}R")
