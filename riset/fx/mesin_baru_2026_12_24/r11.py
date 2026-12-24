"""R11 jadwal bank sentral. Aturan: PRADAFTAR_R11.md. python r11.py [jadwal | --uji VARIAN]"""
import sys, re, zoneinfo; from alat import *; from yield2 import muat; S = f"{FXD}/sumber"
BANK = dict(USD=("America/New_York", "12:15", "16:00", ("EURUSD", "GBPUSD", "AUDUSD", "USDJPY")), EUR=("Europe/Berlin", "13:30", "16:00", ("EURUSD", "EURGBP", "EURJPY", "EURAUD")), GBP=("Europe/London", "11:45", "14:00", ("GBPUSD", "EURGBP", "GBPJPY", "GBPAUD")))
TUNDA = 0
def jadwal():
    J = dict(USD=set(), EUR=set(), GBP=set())
    for y in range(2005, 2021):
        for t in re.findall(r"<h5[^>]*>([^<]*Meeting - \d{4})", open(f"{S}/fomc_{y}.htm", errors="ignore").read()):
            if "nscheduled" in t or "ancel" in t: continue
            m = re.match(r"\s*([A-Za-z/]+)\s+(?:\d+\s*-\s*)?(?:([A-Za-z]+)\s+)?(\d+)", t); J["USD"].add(pd.Timestamp(f"{(m[2] or m[1]).split('/')[-1]} {m[3]} {y}"))
    s = open(f"{S}/fomc_kini.htm", errors="ignore").read()
    for t in set(re.findall(r"monetary(202[1-6]\d{4})a", s)): J["USD"].add(pd.Timestamp(t))
    for y in range(2005, 2027): J["EUR"] |= {pd.Timestamp(t) for t in re.findall(r'isoDate="(\d{4}-\d\d-\d\d)"', open(f"{S}/ecb_{y}.htm", errors="ignore").read())}
    x = pd.read_excel(f"{S}/boe_mpc.xlsx", sheet_name=None, header=None)
    for f in x.values(): J["GBP"] |= {pd.Timestamp(v) for v in f.values.ravel() if isinstance(v, (pd.Timestamp, __import__("datetime").datetime)) and v.year >= 2005}
    J["GBP"] = {t + pd.Timedelta(days=1) if t.weekday() == 2 and t.year < 2017 else t for t in J["GBP"]}   # sampai 2016 rapat Rabu-Kamis, diumumkan Kamis; berkas kadang mencatat Rabu
    J["GBP"] -= {pd.Timestamp("2020-03-19")}; J["EUR"] -= {pd.Timestamp("2021-07-08")}                       # darurat / tinjauan strategi, bukan rapat terjadwal (ditulis sebelum UJI dibuka)
    return {k: sorted(t for t in v if t == pd.Timestamp("2010-05-10") or t.weekday() in (1, 2, 3) and t not in map(pd.Timestamp, ("2008-10-08", "2020-03-03", "2020-03-11"))) for k, v in J.items()}
def jam(b, d, hm): return int(pd.Timestamp(f"{d.date()} {hm}", tz=BANK[b][0]).timestamp())
def geser(ts, h):
    """maju/mundur h jam, waktu akhir pekan (Jumat 21:00 - Minggu 22:00 UTC) tidak dihitung"""
    n = 1 if h > 0 else -1; q = abs(h) * 12
    while q:
        ts += 300 * n; w = (ts // HARI + 3) % 7; s = ts % HARI
        if not (w == 5 or (w == 4 and s >= 75600) or (w == 6 and s < 79200)): q -= 1
    return ts
def gabung(L): return dict(p="X", t0=min(z["t0"] for z in L), t1=max(z["t1"] for z in L), d=0, s="R11", **{k: float(np.mean([z[k] for z in L])) for k in ("r", "rs", "b")}) if len(L) >= 3 else None
def dagang(kel, u, h, a, b, J, Y):
    T = []
    for m, (_, t1, t2, PP) in BANK.items():
        y = Y[m]; dy = y.diff(); sd = dy.rolling(250, min_periods=200).std()
        for d in J[m]:
            if not a <= d.timestamp() < b: continue
            A, R = jam(m, d, t1), jam(m, d, t2) + TUNDA; k = lambda p: 1 if p[:3] == m else -1; dh = int(d.timestamp()) // HARI; at = {p: P(p).D.atr0.get(dh, np.nan) for p in PP}
            if kel == "A": ts0 = geser(A, -u); L = [trade(P(p), ts0, -k(p), P(p).D.atr0.get(ts0 // HARI, np.nan), A) for p in PP]   # ATR yang diketahui saat masuk
            elif kel == "B":
                g = float(np.mean([k(p) * (P(p).o[P(p).i(R)] - P(p).o[P(p).i(A)]) / at[p] for p in PP]))
                if not abs(g) >= u: continue
                L = [trade(P(p), R, int(np.sign(g)) * k(p), at[p], geser(R, h)) for p in PP]
            else:
                if d not in y.index or not abs(dy[d]) >= u * sd[d]: continue
                e = pd.bdate_range(d, periods=h + 2); ts0 = int(e[1].timestamp()) + 25200; L = [trade(P(p), ts0, int(np.sign(dy[d])) * k(p), 2 * P(p).D.atr0.get(ts0 // HARI, np.nan), int(e[h + 1].timestamp()) + 25200) for p in PP]
            g = gabung([z for z in L if z]); T += [dict(g, m=m)] if g else []
    return T
VAR = {"A24": ("A", 24, 0), "A12": ("A", 12, 0), "A48": ("A", 48, 0), "B.25/24": ("B", .25, 24), "B.25/8": ("B", .25, 8), "B.25/72": ("B", .25, 72), "B.50/24": ("B", .5, 24), "D.5/10": ("D", .5, 10), "D.5/5": ("D", .5, 5), "D.5/20": ("D", .5, 20), "D1/10": ("D", 1., 10)}
def pf(T, kol="r"): r = np.array([z[kol] for z in T]); return r[r > 0].sum() / -r[r < 0].sum()
if __name__ == "__main__":
    J = jadwal()
    if "jadwal" in sys.argv:
        for k, v in J.items(): print(k, len(v), {y: sum(t.year == y for t in v) for y in range(2006, 2027)}, [str(t.date()) for t in v if t.year == 2008])
        sys.exit()
    Y = muat()
    if "--uji" in sys.argv: v = sys.argv[sys.argv.index("--uji") + 1]; T = dagang(*VAR[v], *UJI, J, Y); lapor(v, T, True); print("PF", round(pf(T), 3), round(pf(T, "rs"), 3)); sys.exit()
    for nm, v in VAR.items(): T = dagang(*v, *PILIH, J, Y); lapor(nm, T); print(f"    PF {pf(T):.3f} stres {pf(T, 'rs'):.3f} · {len(T) / 11:.0f} keputusan/thn · info per bank avg R:", {m: round(float(np.mean([z['r'] for z in T if z['m'] == m] or [np.nan])), 3) for m in BANK})
