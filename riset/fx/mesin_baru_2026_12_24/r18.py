"""R18 arus modal mingguan investor Jepang (MOF). Aturan: PRADAFTAR_R18.md. python r18.py [cek | --uji VARIAN]"""
import sys, os, re, csv, io, subprocess, datetime as dt, jpholiday; from alat import *; from r11 import pf
F = f"{FXD}/sumber/mof_week.csv"; PAS = ("USDJPY", "EURJPY", "AUDJPY")
def mof():
    if not os.path.exists(F): subprocess.run(["curl", "-sL", "-m", "180", "--retry", "3", "-A", "Mozilla/5.0", "https://www.mof.go.jp/policy/international_policy/reference/itn_transactions_in_securities/week.csv", "-o", F])
    L = []
    for r in csv.reader(io.StringIO(open(F, encoding="cp932").read())):
        m = re.match(r"\s*(20\d\d)．\s*(\d+)．\s*(\d+)\s*～", r[0])
        if m: g = lambda k: float(r[k].replace(",", "").strip() or "nan"); L.append((dt.date(*map(int, m.groups())), g(3), g(6), g(7), g(14), g(17), g(18)))
    return pd.DataFrame(L, columns=["mulai", "a_saham", "a_obl", "a_sub", "k_saham", "k_obl", "k_sub"]).set_index("mulai").sort_index()
def libur(d): return d.weekday() > 4 or jpholiday.is_holiday(d) or (d.month, d.day) in ((12, 31), (1, 1), (1, 2), (1, 3))
def masuk(mulai):
    """hari kerja Tokyo ke-4 sesudah Sabtu akhir minggu laporan, 07:00 UTC"""
    d = mulai + dt.timedelta(days=6); n = 0
    while n < 4: d += dt.timedelta(days=1); n += not libur(d)
    return TS(str(d)) + 25200
def dagang(kel, K, u, H, a, b, telat=0, rinci=False):
    q = mof(); x = dict(A=q.a_sub, B=q.a_sub - q.k_sub, C=q.a_saham)[kel].rolling(K).sum(); z = ((x - x.rolling(52, min_periods=40).mean()) / x.rolling(52, min_periods=40).std()).values
    t = np.array([masuk(m) for m in q.index]); k = np.r_[t[1:] > t[:-1], True]; t, z = t[k] + telat * HARI, z[k]; T = []   # dua laporan jatuh di hari yang sama (libur panjang) -> pakai yang terakhir
    bebas = dict.fromkeys(PAS, 0)
    for i in range(len(t) - H):
        if not a <= t[i] < b or not np.isfinite(z[i]) or abs(z[i]) < u: continue
        for p in PAS:
            if t[i] < bebas[p]: continue
            X = P(p); y = trade(X, t[i], int(np.sign(z[i])), 2 * X.D.atr0.get(t[i] // HARI, np.nan), t[i + H])
            if y: T.append(dict(y, s="R18", i=i)); bebas[p] = t[i + H]
    return T
VAR = {f"{k} {n}": (k, *v) for k in "ABC" for n, v in {"utama": (4, .5, 1), "H2": (4, .5, 2), "K8": (8, .5, 1), "ambang1": (4, 1., 1)}.items()}
if __name__ == "__main__":
    if "cek" in sys.argv:
        q = mof(); s = pd.Series([masuk(m) for m in q.index]); w = pd.to_datetime(s, unit="s")
        print(len(q), q.index[0], q.index[-1], "NaN", int(q.isna().sum().sum()), "selisih mulai", pd.Series(q.index).diff().dropna().map(lambda x: x.days).value_counts().to_dict(), "hari masuk", w.dt.day_name().value_counts().to_dict(), "hari kembar", int((s.diff() == 0).sum()), "mundur", int((s.diff() < 0).sum()))
        print("cek jumlah a_sub", float((q.a_saham + q.a_obl - q.a_sub).abs().max()), "k_sub", float((q.k_saham + q.k_obl - q.k_sub).abs().max())); sys.exit()
    if "--uji" in sys.argv: v = sys.argv[sys.argv.index("--uji") + 1]; T = dagang(*VAR[v], *UJI); lapor(v, T, True); print("PF", round(pf(T), 3), round(pf(T, "rs"), 3)); sys.exit()
    for nm, v in VAR.items(): T = dagang(*v, *PILIH); lapor(nm, T); L = dagang(*v, *PILIH, telat=1); print(f"    PF {pf(T):.3f} stres {pf(T, 'rs'):.3f} avg stres {np.mean([y['rs'] for y in T]):+.3f} · {len(T) / 11:.0f}/thn · telat 1 hari avg {np.mean([y['r'] for y in L]):+.3f}")
