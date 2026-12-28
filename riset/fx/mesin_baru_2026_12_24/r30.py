"""R30 arus tick: hitungan tick naik/turun & kepadatan per jendela -> trade masuk & keluar hari yang sama. Aturan: PRADAFTAR_R30.md. python r30.py [cek|--uji]"""
import sys; ARG = sys.argv[1:]; sys.argv = sys.argv[:1]; from alat import *; from r11 import pf
def tick(p, sumber="tick", a=2005, b=2027):
    L = [np.load(f) for f in sorted(glob.glob(f"{FXD}/{sumber}/{p}_*.npz")) if a <= int(f[-10:-6]) <= b]
    q = pd.DataFrame({k: np.concatenate([z[k] for z in L]) for k in ("t", "n", "up", "dn", "c")}); return q.groupby("t").agg(n=("n", "sum"), up=("up", "sum"), dn=("dn", "sum"), c=("c", "last"))
def fitur(p, S, sumber="tick"):
    """per hari: I, ret/atr0, K, zA, zB. Semua normalisasi memakai 60 hari SEBELUM hari itu."""
    q = tick(p, sumber); d = q.index.values // HARI; h = q.index.values % HARI; A = (0 if S == 7 else 7) * 3600; m = (h >= A) & (h < S * 3600) & ((d + 3) % 7 < 5); g = q[m].groupby(d[m])
    D = pd.DataFrame(dict(n=g.n.sum(), up=g.up.sum(), dn=g.dn.sum(), c0=g.c.first(), c1=g.c.last())); D["atr"] = P(p).D.atr0.reindex(D.index)
    D["K"] = D.n / D.n.shift().rolling(60, min_periods=40).median(); D = D[(D.K.isna() | (D.K >= .2)) & (D.up + D.dn > 0) & D.atr.notna()]
    D["I"] = (D.up - D.dn) / (D.up + D.dn); D["ret"] = (D.c1 - D.c0) / D.atr; r = lambda s: s.shift().rolling(60, min_periods=40)
    mi, mr = r(D.I).mean(), r(D.ret).mean(); si, vr = r(D.I).std(ddof=0), r(D.ret).var(ddof=0); cv = r(D.I * D.ret).mean() - mi * mr; be = cv / vr
    D["dI"] = D.I - mi; D["zA"] = D.dI / si; D["zB"] = (D.dI - be * (D.ret - mr)) / np.sqrt(np.maximum(si ** 2 - be * cv, 1e-12)); return D
_F = {}
def F(p, S):
    if (p, S) not in _F: _F[p, S] = fitur(p, S)
    return _F[p, S]
def arah(D, k, amb):
    if k in "AB": z = D["z" + k]; return np.sign(z).where(z.abs() >= amb, 0).fillna(0)
    return np.sign(D.ret).where((D.K >= amb) & (D.ret.abs() >= .25) & (np.sign(D.dI) == np.sign(D.ret)), 0).fillna(0)
VAR = {f"{k} S{S:02d} {a}": (k, S, a) for k, L in (("A", (1., 1.5)), ("B", (1., 1.5)), ("C", (1.25, 1.75))) for S in (7, 12) for a in L}
def dagang(k, S, amb, a, b):
    T = []
    for p in MAYOR:
        x = P(p); s = arah(F(p, S), k, amb)
        for g, d in s[s != 0].items():
            ts = int(g) * HARI + S * 3600
            if a <= ts < b:
                y = trade(x, ts, int(d), x.D.atr0.get(g, np.nan), int(g) * HARI + 16 * 3600)
                if y: T.append(dict(y, s="R30"))
    return sorted(T, key=lambda y: y["t0"])
def cek():
    """jam UTC benar? korelasi perubahan mid M5 tick lawan candle M5 pada geseran -60/0/+60 menit, dan jumlah hari/tick per tahun"""
    for p in MAYOR:
        q = tick(p); x = pd.Series(P(p).c, P(p).t); O = []
        for lo, hi in ((2006, 2009), (2010, 2016)):
            s = q.c[(q.index >= TS(f"{lo}-01-01")) & (q.index < TS(f"{hi + 1}-01-01"))].diff(); O.append([round(s.corr(x.diff().rename(lambda t: t + w)), 2) for w in (-3600, 0, 3600)])
        y = pd.to_datetime(q.index, unit="s").year; n = (q.n.groupby(y).sum() / 1e6).round(1); print(p, O, "juta tick/thn", list(n), "hari", [len(set(q.index[y == v] // HARI)) for v in (2006, 2011, 2016)], f"baris tanpa candle {np.mean(~np.isin(q.index, P(p).t)):.3f}", flush=True)
if __name__ == "__main__":
    if "cek" in ARG: cek(); sys.exit()
    u = "--uji" in ARG; a, b = UJI if u else PILIH
    for nm, v in VAR.items():
        if u and nm != ARG[-1]: continue
        T = dagang(*v, a, b); lapor(nm, T, u); print(f"    PF {pf(T):.3f} stres {pf(T, 'rs'):.3f} avg stres {np.mean([y['rs'] for y in T]):+.3f} kotor {np.mean([y['r'] + y['b'] for y in T]):+.3f} · {len(T) / ((b - a) / 31557600):.0f}/thn")
