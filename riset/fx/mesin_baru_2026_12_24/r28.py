"""R28 premi risiko varian saham AS (VIX kuadrat - varians nyata) -> EUR/GBP/CHF lawan USD, dan lawan JPY. Aturan: PRADAFTAR_R28.md. python r28.py unduh | hitung | (kosong = PILIH) | --uji VARIAN"""
import sys, subprocess; from alat import *; from r11 import pf
SPX = FXD + "/sumber/gspc.json"; KRJ = {"E": {"EURUSD": 1, "GBPUSD": 1, "USDCHF": -1}, "J": {"USDJPY": 1, "EURJPY": 1, "GBPJPY": 1}}
def unduh(): subprocess.run(["curl", "-sL", "-m", "90", "--retry", "3", "-A", "Mozilla/5.0", "https://query1.finance.yahoo.com/v8/finance/chart/%5EGSPC?period1=1072915200&period2=1798000000&interval=1d", "-o", SPX], check=True)
@functools.lru_cache(None)
def premi():
    """indeks = hari trade h (hari kerja sesudah D); q = peringkat premi hari D terhadap 250 hari bursa sebelumnya"""
    r = json.load(open(SPX))["chart"]["result"][0]; s = pd.Series(r["indicators"]["quote"][0]["close"], np.array(r["timestamp"]) // HARI, dtype=float).dropna()
    f = pd.read_csv(FXD + "/sumber/us_VIXCLS.csv", na_values="."); v = pd.Series(f.iloc[:, 1].values, pd.to_datetime(f.iloc[:, 0]).astype("datetime64[s]").astype("int64") // HARI, dtype=float).dropna()
    rv = (100 * np.log(s / s.shift())).pow(2).rolling(22).sum(); x = pd.DataFrame(dict(rv=rv, iv=v ** 2 / 12)).dropna(); x["vrp"] = x.iv - x.rv; a = x.vrp.values
    x["q"] = [np.nan if i < 250 else float(np.mean(a[i - 250:i] < a[i])) for i in range(len(a))]; x["h"] = [D + (3 if (D + 3) % 7 == 4 else 1) for D in x.index]; return x.dropna().set_index("h")
def hari(h, d, k):
    L = [y for y in (trade(P(p), h * HARI, d * s, P(p).D.atr0.get(h, np.nan), h * HARI + 16 * 3600) for p, s in KRJ[k].items()) if y]
    return dict(p=k, t0=L[0]["t0"], t1=max(y["t1"] for y in L), d=d, **{c: float(np.mean([y[c] for y in L])) for c in ("r", "rs", "b")}) if len(L) >= 2 else None
VAR = {f"{h} {int(u * 100)}% {k}": (h, u, k) for h in "BA" for u in (.33, .20) for k in "JE"}
def pilih(hrf, u, a, b):
    q = premi().q; q = q[(q.index >= a // HARI) & (q.index < b // HARI)]; return sorted([(int(h), 1) for h in q.index[q >= 1 - u]] + ([(int(h), -1) for h in q.index[q <= u]] if hrf == "B" else []))
if __name__ == "__main__":
    if "unduh" in sys.argv: unduh(); sys.exit()
    if "hitung" in sys.argv:
        x = premi(); print(len(x), pd.to_datetime([x.index[0], x.index[-1]], unit="D").date, "premi rata/tahun", x.vrp.groupby(pd.to_datetime(x.index, unit="D").year).mean().round(0).to_dict()); print({f"{h} {u}": round(len(pilih(h, u, *PILIH)) / 11) for h in "AB" for u in (.33, .2)}); sys.exit()
    u = sys.argv[sys.argv.index("--uji") + 1] if "--uji" in sys.argv else None; a, b = UJI if u else PILIH
    if not u:
        for k in "JE": lapor(f"PEMBANDING tiap hari {k}", [y for y in (hari(h, 1, k) for h in range(a // HARI, b // HARI) if (h + 3) % 7 < 5) if y])
    for nm, (hrf, q, k) in VAR.items():
        if u and nm != u: continue
        T = [y for y in (hari(h, d, k) for h, d in pilih(hrf, q, a, b)) if y]; lapor(nm, T, bool(u)); print(f"    PF {pf(T):.3f} stres {pf(T, 'rs'):.3f} · {len(T) / ((b - a) / 31557600):.0f}/thn · sebelum biaya {np.mean([y['r'] + y['b'] for y in T]):+.3f}R")
