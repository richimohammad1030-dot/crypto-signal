"""R41 ketakutan ekor saham AS (CBOE SKEW & VVIX naik saat VIX diam) -> mata uang aman hari berikutnya. Aturan: PRADAFTAR_R41.md. python r41.py hitung | (kosong = PILIH) | --uji VARIAN"""
import sys, subprocess; from alat import *; from r38 import berikut; from r42 import gabung, tampil, peringkat
AWAL = TS("2007-01-01")
KRJ = dict(JPY={"AUDJPY": 1, "NZDJPY": 1, "CADJPY": 1, "GBPJPY": 1}, CHF={"AUDCHF": 1, "NZDCHF": 1, "CADCHF": 1, "GBPCHF": 1})          # +1 = beli mata uang berisiko
def cboe(x):
    f = f"{FXD}/cboe/{x}.csv"; os.makedirs(FXD + "/cboe", exist_ok=True)
    if not os.path.exists(f) or os.path.getsize(f) < 500: subprocess.run(["curl", "-sSL", "-m", "120", "-A", "Mozilla/5.0", f"https://cdn.cboe.com/api/global/us_indices/daily_prices/{x}_History.csv", "-o", f])
    s = pd.read_csv(f); s = pd.Series(pd.to_numeric(s.iloc[:, -1], errors="coerce").values, pd.to_datetime(s.iloc[:, 0])).dropna().sort_index(); return s[~s.index.duplicated()]
@functools.lru_cache(None)
def sinyal():
    v = pd.read_csv(f"{FXD}/sumber/us_VIXCLS.csv", index_col=0, parse_dates=True).iloc[:, 0]; v = np.log(pd.to_numeric(v, errors="coerce").dropna()); K = {}
    for nm, s in (("SKEW", np.log(cboe("SKEW"))), ("VVIX", np.log(cboe("VVIX")["2006-04-01":]))):
        i = s.index.intersection(v.index); s, w = s[i], v[i]
        for n in (1, 5):
            z = lambda q: (q - q.shift(n)) / (q - q.shift(n)).shift(1).rolling(250, min_periods=120).std()
            K[nm, n] = peringkat(s - s.shift(n)).where(z(w).abs() < .75)                                  # VIX diam: |perubahan| < 0,75 sd
    x = pd.DataFrame(K); x.index = [int(t.timestamp()) // HARI for t in x.index]; return x
VAR = {f"{s} {n}hr {k}": (s, n, k) for s in ("SKEW", "VVIX") for n in (1, 5) for k in ("JPY", "CHF")}
def pilih(s, n, k, a, b, u=.5):
    x = sinyal()[s, n]; w = (-np.sign(x)).where(x.abs() >= u, 0); return {berikut(int(D)): int(v) for D, v in w[w != 0].items() if a // HARI <= berikut(int(D)) < b // HARI}
def dagang(s, n, k, a, b): return [z for h, v in sorted(pilih(s, n, k, a, b).items()) if (z := gabung(h, [(p, v * d) for p, d in KRJ[k].items()]))]
if __name__ == "__main__":
    a, b = AWAL, PILIH[1]
    if "hitung" in sys.argv:
        for nm, k in VAR.items():
            if k[2] == "JPY": h = pilih(*k, a, b); print(f"{nm:<14} {len(h) / 10:.0f}/thn, jual risiko {np.mean([v < 0 for v in h.values()]):.0%}", pd.Series([pd.to_datetime(i, unit='D').year for i in h]).value_counts().sort_index().to_dict())
        sys.exit()
    u = sys.argv[sys.argv.index("--uji") + 1] if "--uji" in sys.argv else None
    if u: a, b = UJI
    for nm, k in VAR.items():
        if not u or nm == u: tampil(nm, dagang(*k, a, b), a, b, bool(u))
