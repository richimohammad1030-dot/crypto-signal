"""R38 pedagang ritel Jepang (Click 365, bursa Tokyo): open interest harian -> pasangan JPY hari berikutnya. Aturan: PRADAFTAR_R38.md. python r38.py unduh [akhir] | hitung | (kosong = PILIH) | --uji VARIAN"""
import sys, subprocess, concurrent.futures as cf; from alat import *; from r11 import pf
D0 = FXD + "/tfx/"; PS = ["USDJPY", "EURJPY", "GBPJPY", "AUDJPY", "NZDJPY"]; AWAL = TS("2009-01-01")
def ambil(d):
    g = D0 + d + ".csv"
    if os.path.exists(g) and os.path.getsize(g) > 200: return 200
    r = subprocess.run(["curl", "-s", "-m", "60", "--retry", "2", "-A", "Mozilla/5.0", "-o", g, "-w", "%{http_code}", f"https://www.tfx.co.jp/kawase/document/PRT-010-CSV-003-{d}.CSV"], capture_output=True, text=True).stdout
    if r != "200" and os.path.exists(g): os.remove(g)
    return int(r)
def unduh(akhir="2016-12-31"):
    os.makedirs(D0, exist_ok=True)
    with cf.ThreadPoolExecutor(4) as e: print(pd.Series(list(e.map(ambil, [x.strftime("%Y%m%d") for x in pd.bdate_range("2008-08-14", akhir)]))).value_counts().to_dict())
@functools.lru_cache(None)
def baca():
    """per pasangan, indeks = hari bursa D (tutup 22:00 UTC, berkas terbit 05:45-07:05 Tokyo D+1): st settlement, h, l, vol, oi"""
    B = {p: [] for p in PS}
    for f in sorted(glob.glob(D0 + "20*.csv")):
        for s in open(f, encoding="shift_jis", errors="replace"):
            k = s.strip().split(",")
            if k[0] == "D01" and k[3].replace("/", "") in B:
                try: B[k[3].replace("/", "")].append((TS(k[1]) // HARI, float(k[14]), float(k[8]), float(k[10]), float(k[17]), float(k[18])))
                except ValueError: pass
    return {p: pd.DataFrame(v, columns=["D", "st", "h", "l", "vol", "oi"]).drop_duplicates("D").set_index("D") for p, v in B.items()}
@functools.lru_cache(None)
def sinyal():
    """q1/q3 = peringkat perubahan open interest 1/3 hari (0 = turun paling tajam) terhadap 250 hari bursa SEBELUM D; G = perubahan settlement / ATR 14 hari sebelum D (semua dari berkas bursa)"""
    O = {}
    for p, x in baca().items():
        x = x[(x.oi > 0) & (x.st > 0)]; pc = x.st.shift(); tr = np.maximum(x.h, pc) - np.minimum(x.l, pc); atr = tr.rolling(14, min_periods=8).mean().shift(); K = {"G": (x.st - pc) / atr}
        for n in (1, 3):
            a = np.log(x.oi / x.oi.shift(n)).values; K[f"q{n}"] = [np.nan if i < 80 else float(np.mean(a[max(n, i - 250):i] < a[i])) for i in range(len(a))]
        O[p] = pd.DataFrame(K, index=x.index)
    return O
def berikut(D): return D + (3 if (D + 3) % 7 == 4 else 1)
VAR = {"A 1hr 20%": ("A", 1, .2), "A 1hr 10%": ("A", 1, .1), "A 3hr 20%": ("A", 3, .2), "A 3hr 10%": ("A", 3, .1), "B 20%": ("B", 1, .2), "B 10%": ("B", 1, .1), "C 20%": ("C", 1, .2), "C 30%": ("C", 1, .3)}
LAIN = {"D jual paksa 20%": ("D", 1, .2), "PEMBANDING ikut gerak, OI biasa": ("P", 1, .3), "PEMBANDING turun, OI biasa": ("Q", 1, .3)}   # bukan varian
def pilih(hrf, n, u, a, b):
    """-> {hari trade: [(pasangan, arah)]}; arah dasar = melawan arus ritel (open interest naik = ritel membeli mata uang asing -> jual)"""
    K = {}
    for p, s in sinyal().items():
        q = s[f"q{n}"]; w = pd.Series(np.where(q <= u, 1, np.where(q >= 1 - u, -1, 0)), s.index); g = np.sign(s.G).where(s.G.abs() >= .5, 0)
        if hrf == "B": w = w.where(w == g, 0)                                    # ritel melawan gerak -> ikut gerak
        elif hrf == "C": w = w.where(w == -g, 0)                                 # ritel searah gerak (jual paksa / mengejar) -> lawan gerak
        elif hrf == "D": w = w.where((w == 1) & (g == -1), 0)
        elif hrf == "P": w = g.where((q > u) & (q < 1 - u), 0)
        elif hrf == "Q": w = (-g).where((q > u) & (q < 1 - u) & (g == -1), 0)
        for D, v in w[(w != 0) & w.notna()].items():
            h = berikut(int(D))
            if a // HARI <= h < b // HARI: K.setdefault(h, []).append((p, int(v)))
    return K
def dagang(hrf, n, u, a, b):
    T = []
    for h, L in sorted(pilih(hrf, n, u, a, b).items()):
        y = [trade(P(p), h * HARI, d, P(p).D.atr0.get(h, np.nan), h * HARI + 16 * 3600) for p, d in L]; y = [z for z in y if z]
        if y: T.append(dict(p="+".join(z["p"] for z in y), t0=min(z["t0"] for z in y), t1=max(z["t1"] for z in y), d=0, **{k: float(np.mean([z[k] for z in y])) for k in ("r", "rs", "b")}))
    return T
if __name__ == "__main__":
    if "unduh" in sys.argv: unduh(*sys.argv[2:3]); sys.exit()
    a0, b0 = AWAL, PILIH[1]
    if "hitung" in sys.argv:
        for p, x in baca().items(): print(p, len(x), pd.to_datetime(x.index[0], unit="D").date(), "oi median/tahun", x.oi.groupby(pd.to_datetime(x.index, unit="D").year).median().astype(int).to_dict(), "lompat>25%:", int((np.log(x.oi / x.oi.shift()).abs() > .25).sum()))
        for nm, k in (VAR | LAIN).items(): K = pilih(*k, a0, b0); th = pd.Series([pd.to_datetime(h, unit="D").year for h in K]).value_counts().sort_index(); print(f"{nm:<32} hari/tahun {len(K) / 8:.0f}  per tahun {th.to_dict()}  pasangan/hari {np.mean([len(v) for v in K.values()]):.1f}")
        sys.exit()
    u = sys.argv[sys.argv.index("--uji") + 1] if "--uji" in sys.argv else None; a, b = UJI if u else (a0, b0)
    for nm, k in (VAR | LAIN).items():
        if u and nm != u: continue
        T = dagang(*k, a, b); lapor(nm, T, bool(u)); print(f"    PF {pf(T):.3f} stres {pf(T, 'rs'):.3f} · {len(T) / ((b - a) / 31557600):.0f}/thn · sebelum biaya {np.mean([y['r'] + y['b'] for y in T]):+.3f}R")
