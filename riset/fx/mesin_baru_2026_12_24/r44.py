"""R44 hari Bank Jepang (BOJ) membeli obligasi pemerintah. Aturan: PRADAFTAR_R44.md. python r44.py unduh [thn0 thn1] | hitung | (kosong = PILIH) | --uji VARIAN"""
import sys, re, io, html, zipfile, subprocess, datetime as dt; from alat import *
D0 = f"{FXD}/boj/"; B = "https://www.boj.or.jp/en/statistics/boj/fm/ope/m_release"; BLN = {m: i + 1 for i, m in enumerate("January February March April May June July August September October November December".split())}
def unduh(a=2005, b=2016):
    os.makedirs(D0, exist_ok=True)
    def amb(u, f):
        if not os.path.exists(f) or os.path.getsize(f) < 2000: subprocess.run(["curl", "-sSL", "-m", "60", "--retry", "2", "-A", "Mozilla/5.0", u, "-o", f])
    for y in range(a, b + 1):
        amb(f"{B}/{y}/index.htm", f"{D0}idx_{y}.htm")
        for f in sorted(set(re.findall(r"ope\d{4}\.(?:htm|pdf|zip|xlsx|xls)", open(f"{D0}idx_{y}.htm", errors="replace").read()))): amb(f"{B}/{y}/{f}", D0 + f)
def tgl(s, Y, M):
    """'12/2' | '2' | datetime -> tanggal tawaran; hari polos memakai bulan berkas"""
    if isinstance(s, (dt.datetime, pd.Timestamp)): return s.date()
    m = re.fullmatch(r"(?:(\d{4})/)?(?:(\d{1,2})/)?(\d{1,2})\*?", str(s).strip().replace(".0", ""))
    if not m: return None
    try: return dt.date(int(m[1] or Y), int(m[2] or M), int(m[3]))
    except ValueError: return None
ang = lambda s: float(re.sub(r"[^\d.]", "", str(s)) or "nan")
def memo(t, Y, M):
    """catatan kaki sampai Okt 2010: '... 300.0 billion yen on December 4' (kalimat 2005-2008) atau '(Residual maturity ...) Offered worth 230.0 billion yen on March 4, Exercised at ...'"""
    O = []
    for m in re.finditer(r"offered outright purchase operations of JGBs(.*?)(?:The purchases were|Securities lending|\(Memo2\))", t):
        for j, bl, h in re.findall(r"([\d,.]+) billion yen(?: each)? on\s+(\w+)\s+(\d+)", m[1]): O.append((dt.date(Y, BLN.get(bl, M), int(h)), "semua", ang(j) * 10))
    for m in re.finditer(r"\((Residual maturity[^)]*|[Ff]loating[^)]*|[Ii]nflation[^)]*)\)((?:(?!\((?:Residual|[Ff]loating|[Ii]nflation|Memo)).)*)", t):
        for j, bl, h in re.findall(r"Offered worth ([\d,.]+) billion yen on\s+(\w+)\s+(\d+)", m[2]): O.append((dt.date(Y, BLN.get(bl, M), int(h)), re.sub(r"\D+", "-", m[1]).strip("-") or m[1][:8], ang(j) * 10))
    return O
def baca(f):
    """-> [(tanggal tawaran, kelompok tenor, jumlah ditawarkan dalam 100 juta yen)]"""
    n = os.path.basename(f); Y, M = 2000 + int(n[3:5]), int(n[5:7]); O = []
    if n.endswith("htm"):
        t = html.unescape(re.sub(r"<[^>]+>", "|", open(f, encoding="shift_jis", errors="replace").read())); t = re.sub(r"[\|\s]*\|[\|\s]*", "|", t); t = re.sub(r"[ \r\n\t]+", " ", t)
        O += memo(t, Y, M)
        k = t.split("|")
        for i, s in enumerate(k[:-2]):
            if re.match(r"Outright [Pp]urchases? of JGBs", s) and (d := tgl(k[i - 1], Y, M)) and tgl(k[i + 1], Y, M): O.append((d, (re.search(r"\((.*?)\)", s) or [0, "semua"])[1], ang(k[i + 2])))
    elif n.endswith("pdf"):
        q = subprocess.run(["pdftotext", "-layout", f, "-"], capture_output=True, text=True).stdout; O += memo(re.sub(r"\s+", " ", q), Y, M)
        for s in q.splitlines():
            if m := re.match(r"\s*([\d/]+)\*?\s+Outright [Pp]urchases? of JGBs\s*(.*?)\s{2,}([\d/]+)\*?\s+([\d,]+)", s):
                if d := tgl(m[1], Y, M): O.append((d, m[2].strip("() ") or "semua", ang(m[4])))
    else:
        if n.endswith("zip"): z = zipfile.ZipFile(f); q = io.BytesIO(z.read(z.namelist()[0]))
        else: q = f
        for d in pd.read_excel(q, sheet_name=None, header=None).values():
            for r in d.values.tolist():
                for i, s in enumerate(r[:-2]):
                    if isinstance(s, str) and i and re.match(r"Outright [Pp]urchases? of JGBs", s.strip()):
                        g = next((tgl(v, Y, M) for v in r[:i][::-1] if tgl(v, Y, M)), None); v = [w for w in r[i + 1:] if isinstance(w, (int, float)) and np.isfinite(w)]
                        if g: O.append((g, s.strip()[len("Outright Purchases of JGBs"):].strip(), float(v[0]) if v else np.nan))
    return [(d, k, j) for d, k, j in O if abs((d - dt.date(Y, M, 15)).days) < 25]
@functools.lru_cache(None)
def ops(a=2005, b=2016):
    x = pd.DataFrame([o for f in sorted(glob.glob(D0 + "ope*")) if a <= 2000 + int(os.path.basename(f)[3:5]) <= b for o in baca(f)], columns=["d", "k", "j"]).drop_duplicates(["d", "k", "j"]); return x.sort_values("d").reset_index(drop=True)
J4 = ("USDJPY", "EURJPY", "GBPJPY", "CADJPY"); VAR = {f"{n} {k}": (q, k) for n, q in (("UJ", J4[:1]), ("J4", J4)) for k in (16, 6)}
def dagang(q, k, a, b, beli=True):
    import jpholiday; H = {(d - dt.date(1970, 1, 1)).days for d in ops(*((2005, 2016) if b <= PILIH[1] else (2016, 2026))).d}; out = []
    for h in range(a // HARI, b // HARI):
        if (h + 3) % 7 > 4 or jpholiday.is_holiday(dt.date(1970, 1, 1) + dt.timedelta(h)) or (h in H) != beli: continue
        y = [z for p in q if (z := trade(P(p), h * HARI + 4500, 1, P(p).D.atr0.get(h, np.nan), h * HARI + k * 3600))]
        if y: out.append(dict(p="+".join(z["p"] for z in y), t0=min(z["t0"] for z in y), t1=max(z["t1"] for z in y), d=0, **{c: float(np.mean([z[c] for z in y])) for c in ("r", "rs", "b")}))
    return out
if __name__ == "__main__":
    if "unduh" in sys.argv: i = sys.argv.index("unduh"); unduh(*(int(v) for v in sys.argv[i + 1:i + 3])); sys.exit()
    if "cek" in sys.argv:
        x = ops(); y = pd.to_datetime(x.d).dt.year; print("hari/tahun", x.groupby(y).d.nunique().to_dict()); print("bulan kosong", sorted(set((a, b) for a in range(2005, 2017) for b in range(1, 13)) - set((d.year, d.month) for d in x.d)))
        print(x.k.value_counts().head(25).to_dict()); print("tanpa jumlah", x.j.isna().sum(), "akhir pekan", sum(d.weekday() > 4 for d in x.d)); sys.exit()
    from r42 import tampil; a, b = PILIH; u = sys.argv[sys.argv.index("--uji") + 1] if "--uji" in sys.argv else None
    if u: a, b = UJI
    for nm, v in VAR.items():
        if not u or nm == u: tampil(nm, dagang(*v, a, b), a, b, bool(u)); tampil("  pembanding tanpa beli", dagang(*v, a, b, False), a, b)
