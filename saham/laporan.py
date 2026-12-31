"""LAPORAN KEUANGAN SAHAM, dicek tiap Minggu; berkas hanya berubah bila ada laporan, dividen, atau riwayat baru.

Indonesia: Makmur (laba per kuartal, PBV, dividen, rasio lancar, margin kotor) dan CariSaham (riwayat 10 tahun, arus kas, utang), dicocokkan satu sama lain.
           Daftarnya di saham/daftar.json, disusun saham/pilih.py (nilai pasar >= Rp200 miliar, transaksi >= Rp80 juta per hari).
Amerika  : data resmi SEC (saham/sec.py); jumlah saham dari CompaniesMarketCap; daftarnya di saham/daftar_as.json, disusun saham/pilih_as.py (S&P 500, 400, dan 600).
Empat saham berulasan lengkap (LENGKAP) angkanya ditulis tangan di web/saham-inti.js; di sini hanya dipantau dan pemilik dikabari bila ada laporan baru.
Batas buatan sendiri (bukan dari paper): laba 12 bulan > 1,5x rata-rata 3 tahun = "puncak"; ROE antar sumber tidak cocok = "beda".
Pakai: python saham/laporan.py [--uji] [--pasar id|us]"""
import csv, datetime as dt, html, io, json, os, re, sys, tempfile, time
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from umum import F_LAPORAN, baca, bersih, kabari, tulis, unduh, ringkas
import rinci, sec

RINCI = {"id": {}, "us": {}}                               # rincian per saham (saham/rinci.py), ditulis ke berkas tersendiri
PERAMBAN = "Mozilla/5.0 (compatible; MyTradePro/1.0; +https://mytradepro.pages.dev)"
DAFTAR = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "daftar.json"), encoding="utf8"))
LENGKAP = ("BBCA", "BBRI", "ASII", "ICBP")
G_ID, G_AS = .06, .04                                     # batas pertumbuhan jangka panjang
# dividen 12 bulan yang terlewat di Makmur, diperiksa di pengumuman perusahaan: kode -> (jumlah, berlaku sampai)
DIVIDEN = {"AADI": (463.32 + 1182.74, "2027-06-01"), "ITMG": (992 + 1286.83, "2027-04-01")}
KOM = set("AADI ADMR ADRO AMMN ANTM BRMS BRPT BUMI DEWA DKFT ENRG ESSA HRUM INCO INDY INKP ITMG MBMA MDKA MEDC NICL PTBA PTRO RATU TINS TPIA AALI DSNG LSIP TAPG UNTR HRTA".split())
SEKTOR = [("Non-Primer", "Konsumen nonprimer"), ("Primer", "Konsumen primer"), ("Energi", "Energi"), ("Bahan", "Bahan baku"), ("Industri", "Industri"), ("Kesehatan", "Kesehatan"),
          ("Keuangan", "Keuangan"), ("Properti", "Properti"), ("Teknologi", "Teknologi"), ("Infrastruktur", "Infrastruktur"), ("Transportasi", "Transportasi")]
DAFTAR_AS = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "daftar_as.json"), encoding="utf8"))["saham"]   # disusun saham/pilih_as.py
BURSA = {"TXSE": "Texas Stock Exchange", "CBOE": "Cboe"}
GICS = {"Information Technology": "Teknologi informasi", "Communication Services": "Komunikasi", "Consumer Discretionary": "Konsumen nonprimer", "Consumer Staples": "Konsumen primer",
        "Health Care": "Kesehatan", "Financials": "Keuangan", "Industrials": "Industri", "Energy": "Energi", "Utilities": "Utilitas", "Real Estate": "Properti", "Materials": "Bahan baku"}
NAMA = {"MCD": "McDonald's", "GE": "GE Aerospace", "PEP": "PepsiCo", "QCOM": "Qualcomm", "AMD": "Advanced Micro Devices", "KLAC": "KLA Corporation", "ANTM": "Aneka Tambang", "TINS": "Timah"}
LEWATI = {"BX", "IBKR", "CTVA"}                                   # sebagian saham tidak diperdagangkan: laba per saham tidak bisa dihitung dari nilai pasar; CTVA: bisnis benih dipisah menjadi VYLR 1 Okt 2026, laporan lamanya tidak cocok lagi dengan harganya
CIK_LAMA = {"XOM": "0000034088", "BLK": "0001364742"}     # perusahaan yang berganti induk: riwayat ada di nomor lama
BULAN = "Januari Februari Maret April Mei Juni Juli Agustus September Oktober November Desember".split()
bulat = lambda v, n=2: None if v is None else (int(v) if round(v, n) == int(v) else round(v, n))


def teks(s):
    s = re.sub(r"(?s)<(script|style)[^>]*>.*?</\1>", " ", s)
    return re.sub(r"(\|\s*)+", "|", re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "|", s))))


def angka(x):
    m = re.match(r"^(-?[\d\.]+(?:,\d+)?)\s*([TM]|%|Jt)?$", x.strip())
    return float(m[1].replace(".", "").replace(",", ".")) * {"T": 1e12, "M": 1e9, "Jt": 1e6}.get(m[2], 1) if m else None


def baris(t, label, n):
    m = re.search(r"\|" + re.escape(label) + r"\|((?:[^|]*\|){%d})" % n, t)
    return [angka(x) for x in m[1].split("|")[:n]] if m else [None] * n


def laba_12_bulan(Q, ttm, fy):
    """Laba per saham 4 kuartal terakhir. Bila kuartal IV belum diisi sumbernya, dihitung dari laba setahun dikurangi tiga kuartal."""
    Y, q = max(Q); kunci = []
    for _ in range(4): kunci.append((Y, q)); Y, q = (Y, q - 1) if q > 1 else (Y - 1, 4)
    kosong = [k for k in kunci if k not in Q]
    if not kosong: return ttm
    if len(kosong) == 1 and kosong[0][1] == 4:
        T = kosong[0][0]; tiga = [Q.get((T, i)) for i in (1, 2, 3)]
        if fy.get(T) is not None and None not in tiga: return sum(Q[k] for k in kunci if k in Q) + fy[T] - sum(tiga)
    raise ValueError("kuartal tidak lengkap")


def tumbuh(e, b, d, fy, batas):
    """ROE x bagian laba yang ditahan, dengan batas atas. Modal negatif: ROE dianggap 50%."""
    po = d / fy if fy and fy > 0 else (d / e if e > 0 else 1)
    if po > 1 and e > 0 and d <= e: po = d / e
    return min(batas, max(0, (e / b if b > 0 else .5) * (1 - min(1, max(0, po))))) if e > 0 else 0


def tambahan_id(u, kol, n, q, keu, lab, saham, pk={}):
    """F-Score (8 dari 9 tanda; perubahan rasio lancar tidak tersedia) dan bahan model lain dari tabel tahunan CariSaham, dalam triliun rupiah.
    -> (tanda, [laba kotor/aset, EBITDA, utang, arus kas bebas]); lembaga keuangan: tidak dihitung.
    Satuan di tabel itu kadang salah (juta terbaca triliun), jadi jumlah saham dan penjualannya dicocokkan dulu dengan Makmur; yang tidak cocok dikosongkan."""
    if keu: return None, None
    K = [(int(y), a) for y, a in kol]; i, j = K.index((lab, "")), K.index((lab - 1, "")) if (lab - 1, "") in K else None
    g = lambda t: baris(u, t, n); R, N, E, A, U, C, B_, X, L = (g(t) for t in ("Pendapatan", "Laba bersih", "Earning per Share (EPS)", "Aset", "Utang", "Operating Cashflow", "Capital Expenditure (CAPEX)", "Free Cashflow (FCF)", "EBITDA"))
    E = [None if v is None else v / (1 if a else pk.get(int(y), 1)) for v, (y, a) in zip(E, kol)]
    kosong = [None] * 4; dekat = lambda a, b, k: bool(a and b and a * b > 0 and 1 / k < a / b < k)
    if not (R[i] and A[i] and N[i] and E[i]) or R[i] < 0 or not dekat(N[i] / E[i], saham[0] / saham[1], 1.8): return None, kosong
    ps = q.get("pricePerSales")
    if ps and not dekat(R[i], saham[0] / ps, 3): return None, kosong
    F = None
    try:
        s = lambda x: N[x] / E[x]
        if j is not None and None not in (R[j], N[j], A[j], C[i], L[i], L[j], E[j]) and dekat(R[i], R[j], 8) and dekat(A[i], A[j], 8):
            F = [N[i] > 0, C[i] > 0, N[i] / A[i] > N[j] / A[j], C[i] > N[i], (U[i] or 0) / A[i] <= (U[j] or 0) / A[j], None, s(i) <= s(j) * 1.02, L[i] / R[i] > L[j] / R[j], R[i] / A[i] > R[j] / A[j]]
            F = [None if v is None else int(v) for v in F]
    except (TypeError, ZeroDivisionError): F = None
    B = lambda x: None if x is None else round(x / 1e12, 4); gm = q.get("grossProfitMargin")
    ub = next((U[x] for x in range(n - 1, i, -1) if U[x] is not None), None); ut = U[i]                       # utang kuartal terakhir, kecuali melompat dari akhir tahun
    if ub is not None and (ut is None or dekat(ub, ut, 2.2)): ut = ub
    if ut is None and all(v is None for v in U[-4:]): ut = 0
    if ut is not None and not 0 <= ut <= A[i] * 1.2: ut = None
    eb = L[i] if L[i] is not None and abs(L[i]) <= R[i] * 1.5 else None
    fc = X[i] if None not in (X[i], C[i], B_[i]) and abs(C[i] - B_[i] - X[i]) <= .06 * max(abs(C[i]), abs(B_[i])) and abs(X[i]) <= max(R[i], A[i]) else None
    return F, [round(gm / 100 * R[i] / A[i], 4) if gm and abs(gm) <= 100 else None, B(eb), B(ut), B(fc)]


def jadwal(c):
    """Dividen terakhir pada jadwal CariSaham yang tanggal ex-nya dalam 12 bulan terakhir."""
    B = {x[:3]: i + 1 for i, x in enumerate(BULAN)}; B.update({"Agt": 8, "Ags": 8}); m = re.search(r"Jadwal dividen\|Cum date\|Ex date\|Pembayaran\|Dividen\|\s*[^|]*\|\s*(\d+) (\w{3})\w* (\d{4})\s*\|[^|]*\|\s*Rp\s?([\d.,]+)", c)
    if not m or m[2] not in B: return 0
    return (angka(m[4]) or 0) if 0 <= (dt.date.today() - dt.date(int(m[3]), B[m[2]], int(m[1]))).days <= 365 else 0


def satu_id(k):
    m = unduh(f"https://www.makmur.id/id/saham/{k.lower()}", PERAMBAN); time.sleep(.6)
    c = teks(unduh(f"https://carisaham.com/emiten/profile/{k}", PERAMBAN))
    d = json.loads(re.search(r'<script id="__NEXT_DATA__"[^>]*>(.*?)</script>', m, re.S)[1])["props"]["pageProps"]["equityDetail"]
    q = {a: (v / 100 if isinstance(v, (int, float)) else None) for a, v in (d.get("mostRecentQuarter") or {}).items()}
    ch = d.get("charts") or {}; p = ch[max(ch, key=int)]["close"] if ch else d["prevPrice"]
    Q = {(x["year"], x["quarter"]): x["data"]["eps"] / 100 for x in d.get("earningsPerShare") or []}
    u = c[c.index("Ringkasan laporan keuangan tahunan"):]; j = u.find("Penjelasan istilah"); u = u[:j] if j > 0 else u
    kol = re.findall(r"(\d{4})\s?\|(Anlz\|)?", re.match(r".*?\|Pos\|((?:\d{4}\s?\|(?:Anlz\|)?)+)", u)[1]); n = len(kol)
    E, V = baris(u, "Earning per Share (EPS)", n), baris(u, "Dividen per saham (DPS)", n)
    fy = {int(y): v for (y, a), v in zip(kol, E) if not a and v is not None}; dv = {int(y): v for (y, a), v in zip(kol, V) if not a}
    lab = max(fy); e = laba_12_bulan(Q, q["earningPerShare"], fy); b = p / q["priceBookValue"]
    # laba per saham sebagian tahun di sumber belum disesuaikan pecah saham (saham/rinci.py): disamakan dengan jumlah saham sekarang
    N, M = baris(u, "Laba bersih", n), baris(u, "Modal (Equity)", n); it = [i for i, (_, a) in enumerate(kol) if not a]
    pk = rinci.pecah([int(kol[i][0]) for i in it], [E[i] for i in it], [N[i] for i in it], [M[i] for i in it], d["marketCap"] / p, next((M[i] for i, (_, a) in enumerate(kol) if a), None))
    fy = {t: v / pk.get(t, 1) for t, v in fy.items()}; fy0 = fy[lab]; fy = {t: v for t, v in zip(sorted(fy), rinci.laba_wajar([fy[t] for t in sorted(fy)], p)) if v is not None}
    dps = q.get("dividendPerShare") or 0; jd = jadwal(c); dps = jd if jd > 1.1 * dps else dps                 # Makmur kadang belum memasukkan dividen terakhir
    F_ = max([1, *pk.values()]); F_ = round(F_) if abs(F_ / round(F_) - 1) < .06 else F_
    if F_ > 1.8 and e > 0 and dps > e and .1 <= dps / e / F_ <= 1: dps /= F_                                   # dividen sebelum pecah saham
    if k in DIVIDEN and dt.date.today().isoformat() < DIVIDEN[k][1]: dps = DIVIDEN[k][0]
    y = [fy.get(t) for t in range(lab - 9, lab + 1)]; t3 = [v for v in y[-3:] if v is not None]; a3 = sum(t3) / len(t3) if t3 else e
    r1, r2 = e / b * 100, q.get("returnOnEquity") or 0; Y, qq = max(Q); ganti = (Y - 1, 4) not in Q and qq < 4
    cat = "rugi" if e <= 0 else "beda" if not ganti and abs(r1 - r2) > 3 and not (r2 and .67 <= r1 / r2 <= 1.5) else "puncak" if a3 <= 0 or e > 1.5 * a3 else ""
    w = re.search(r"\|Situs web\|([^|]+)\|", c); w = re.sub(r"^https?://", "", w[1].strip()).strip("/ ").lower() if w else ""
    try: RINCI["id"][k] = rinci.satuan(rinci.id_(c, d, lab, pk, k), p)
    except Exception as x: print("rincian", k, "dilewati:", type(x).__name__, str(x)[:80])
    return [k, bersih(NAMA.get(k) or re.sub(r"\s*\(Persero\)|\s*Tbk\.?|^PT\.?\s+", "", d["name"])), next(v for a, v in SEKTOR if a in d["sector"]), bersih(d.get("subIndustry") or d.get("subSector")),
            p, bulat(e), bulat(b, 1 if b < 1000 else 0), bulat(dps), bulat(tumbuh(e, b, dps, fy0, G_ID), 4), None if "Keuangan" in d["sector"] else q.get("currentRatio"),
            [None if v is None else bulat(v, 1 if abs(v) < 100 else 0) for v in y], sum(1 for t in range(lab - 9, lab + 1) if (dv.get(t) or 0) > 0), int(k in DAFTAR["lq45"]), cat,
            w if re.fullmatch(r"[a-z0-9.\-]+\.[a-z]{2,}(/[\w\-/]*)?", w) and k != "ISAT" else "", bulat(d["marketCap"] / 1e12, 1), int(k in KOM), int(d["subSector"] == "Bank"), f"{BULAN[qq * 3 - 1]} {Y}", lab, *tambahan_id(u, kol, n, q, "Keuangan" in d["sector"], lab, (d["marketCap"], p), pk)]


def indonesia():
    out, gagal = [], []

    def satu(k):
        if len(gagal) > 40 and len(out) < len(gagal): return                          # sumber menolak: berhenti, jangan memaksa
        for ulang in (1, 0):
            try: out.append(satu_id(k)); break
            except Exception as e:
                if ulang and getattr(e, "code", 0) >= 500: time.sleep(20); continue    # gangguan sesaat di sumber: coba sekali lagi
                gagal.append(f"{k} ({type(e).__name__}: {str(e)[:60]})"); break
        time.sleep(1.2)
    with ThreadPoolExecutor(3) as T: list(T.map(satu, DAFTAR["id"]))
    return sorted(out, key=lambda r: r[0]), gagal


def ambil_sec(cik):
    d = os.environ.get("SAHAM_SEC")                                             # untuk uji di komputer: folder berisi CIK....json
    f = os.path.join(d, f"CIK{cik}.json") if d else ""
    if f and os.path.exists(f): return open(f, encoding="utf8").read()
    return unduh(f"https://data.sec.gov/api/xbrl/companyfacts/CIK{cik}.json", detik=90)


def daftar_laporan(cik):
    d = os.environ.get("SAHAM_SEC"); f = os.path.join(d, f"S{cik}.json") if d else ""
    return json.load(open(f, encoding="utf8")) if f and os.path.exists(f) else json.loads(unduh(f"https://data.sec.gov/submissions/CIK{cik}.json", detik=60))


def saham_beredar(path):
    v = json.load(open(path, encoding="utf8"))["facts"]["dei"]["EntityCommonStockSharesOutstanding"]["units"]["shares"]
    return max(v, key=lambda x: (x["end"], x["filed"]))["val"]


def amerika():
    C = {r["k"]: r for r in DAFTAR_AS}; L = {}
    for hal in range(1, 41):                                                  # berhenti bila semua sudah ketemu atau halamannya habis
        if all(k in L for k in C): break
        try: s = unduh(f"https://companiesmarketcap.com/usa/largest-companies-in-the-usa-by-market-cap/?page={hal}", PERAMBAN); time.sleep(1.2)
        except Exception as e:
            if hal < 9: raise
            break
        for tr in re.findall(r"<tr[^>]*>(.*?)</tr>", s, re.S):
            m = re.search(r'class="company-name">(.*?)</div>.*?</span>([A-Z\.\-]+)</div>', tr, re.S)
            p, mc = re.search(r'price-td" data-sort="([\d.]+)"', tr), re.search(r'class="td-right" data-sort="([\d.]+)"', tr)
            if m and p and mc: L[m[2].replace(".", "-")] = dict(n=html.unescape(m[1]).strip(), p=float(p[1]) / 100, mc=float(mc[1]))
    import harga                                                              # anggota S&P 500 yang berkantor pusat di luar AS tidak ada di daftar itu: harga dari lembar Google
    G = {b[0].split(":")[-1].replace(".", "-"): harga.angka(b[1]) for b in harga.lembar("Saham") if b and not b[0].startswith("IDX:")}
    U, gagal = [], []
    for k, c in C.items():
        if k in LEWATI: continue
        x = L.get(k) or (dict(n=c["n"], p=G[k], mc=None) if G.get(k) else None)
        if x: U.append({**x, "k": k, "ch": 0, "cik": c["cik"], "gics": c["gics"], "sub": c["sub"], "nm": x["n"], "s": c["s"]})
        else: gagal.append(f"{k} (harga tidak ada)")
    # urutan: S&P 500, S&P 400, lalu S&P 600 dari yang terbesar; SAHAM_TARGET hanya dipakai saat menyusun daftar baru
    U.sort(key=lambda x: (x["s"], 0) if x["s"] == 500 else (510 + x["s"] / 100, -(x["mc"] or 0))); target = int(os.environ.get("SAHAM_TARGET") or 0)
    R = []
    with tempfile.TemporaryDirectory() as T:                                      # satu per satu, supaya berkas SEC (beberapa MB tiap perusahaan) tidak menumpuk
        for x in U:
            if target and len(R) >= target: break
            if len(gagal) > 60 and len(R) < len(gagal): break                         # sumber menolak: berhenti, jangan memaksa
            nama = [(x["k"], x["cik"])] + ([(x["k"] + "_lama", CIK_LAMA[x["k"]])] if x["k"] in CIK_LAMA else [])
            try:
                for n, cik in nama: open(os.path.join(T, n + ".json"), "w").write(ambil_sec(cik)); time.sleep(.25)
                if x["mc"] is None: x["mc"] = x["p"] * saham_beredar(os.path.join(T, x["k"] + ".json"))
                r, log = sec.hitung_as([x], T); gagal += [f"{a} ({b})" for a, b in log]
                if not r: continue
                if r[0]["catat"] == "beda" or not r[0]["ey"]: gagal.append(f"{x['k']} (laba per saham tidak cocok)"); continue
                ey = r[0]["ey"]; rapi = rinci.laba_wajar([v for _, v in ey], x["p"]); r[0]["ey"] = [a for a, v in zip(ey, rapi) if v is not None or a is ey[-1]]
                R += r; c = C[x["k"]]; r[0]["s"] = x["s"]
                try:
                    F = json.load(open(os.path.join(T, x["k"] + ".json"), encoding="utf8"))["facts"]; sec.gabung(F, x["k"], T)
                    RINCI["us"][x["k"]] = rinci.satuan(rinci.as_(F, daftar_laporan(x["cik"]), r[0], {"Exchange": BURSA.get(c["bursa"], c["bursa"]), "GICS Sub-Industry": x["sub"], "Headquarters Location": c["hq"], "Founded": c["berdiri"], "Date added": c["masuk"]}), x["p"]); time.sleep(0 if os.environ.get("SAHAM_SEC") else .2)
                except Exception as e: print("rincian", x["k"], "dilewati:", type(e).__name__, str(e)[:80])
            except Exception as e: gagal.append(f"{x['k']} ({type(e).__name__}: {str(e)[:50]})")
            finally:
                for n, _ in nama:
                    if os.path.exists(os.path.join(T, n + ".json")): os.remove(os.path.join(T, n + ".json"))
    out = []
    for r in R:
        e, b, d = r["e"], r["b"], r["d"]; ey = {sec.tahun(t): v for t, v in r["ey"]}; lab = max(ey); y = [ey.get(t) for t in range(lab - 9, lab + 1)]; t3 = [v for v in y[-3:] if v is not None]; a3 = sum(t3) / len(t3)   # tahun yang tidak ada dikosongkan, bukan diisi tahun yang lebih lama
        cat = "rugi" if e <= 0 else "modal" if b <= 0 else "puncak" if a3 <= 0 or e > 1.5 * a3 else ""
        g = tumbuh(e, b, d, y[-1], G_AS)
        Y, B, _ = r["akhir"].split("-")
        out.append([r["k"], bersih(NAMA.get(r["k"]) or re.sub(r"\s*\(.*?\)", "", r["n"])), GICS[r["sek"]], r["p"], 0, bulat(e), bulat(b), bulat(d), bulat(g, 4), bulat(r["c"]), [bulat(v) for v in y],
                    lab, 10 if r["k"] == "TMO" else r["nd"], cat, bulat(r["mc"] / 1e9, 0 if r["mc"] >= 1e11 else 1), r["fs"], r["fin"], f"{BULAN[int(B) - 1]} {Y}", int(r["cik"]), int(r["sek"] == "Energy"), r["tb"], r["s"]])
    return out, gagal


AS = {x["k"] for x in DAFTAR_AS}


# perbaikan cara baca laba 31 Des 2026 (sec.py): saham ini memang harus berubah walaupun tanpa laporan baru. Hanya berlaku sampai tanggalnya.
ULANG = ("2027-01-05", {"FCX", "FOUR", "VNO"})


def gabung(lama, baru, m, daftar=None):
    """Pakai baris baru; yang gagal dibaca memakai baris lama. -> (baris, [kode berlaporan baru], alasan batal)"""
    L = {r[0]: r for r in lama}; ie, ia, ip = (5, 18, 4) if m == "id" else (5, 17, 3)
    if len(baru) < .85 * max(1, len(L)): return lama, [], f"hanya {len(baru)} dari {len(L)} saham terbaca"
    B = {r[0]: r for r in baru}
    ulang = ULANG[1] if m == "us" and dt.date.today().isoformat() < ULANG[0] else set()
    aneh = [k for k, r in B.items() if k not in ulang and k in L and L[k][ia] == r[ia] and L[k][ie] and abs(r[ie] / L[k][ie] - 1) > .3 and abs((r[ip] * L[k][ie]) / (L[k][ip] * r[ie] or 1) - 1) > .25]
    if len(aneh) > .15 * len(B): return lama, [], f"laba {len(aneh)} saham berubah besar tanpa laporan baru"
    for k in aneh: B[k] = L[k]
    if m == "id":      # modal per saham dihitung dari harga dibagi PBV yang dibulatkan: tanpa laporan baru, selisih kecil hanya pembulatan
        for k, r in B.items():
            o = L.get(k)
            if o and o[ia] == r[ia] and o[6] and abs(r[6] / o[6] - 1) < .05 and abs(r[8] - o[8]) < .004: r[6], r[8] = o[6], o[8]
            # nilai pasar sumber memakai penutupan kemarin, harganya bisa harga berjalan: jumlah saham lama dipertahankan
            if o and o[4] and r[4] and o[15] and abs((r[15] / r[4]) / (o[15] / o[4]) - 1) < .1: r[15] = bulat(r[4] * o[15] / o[4], 1)
    out = list(B.values()) + [r for k, r in L.items() if k not in B and k in (AS if m == "us" else DAFTAR["id"])]
    if m == "id": out.sort(key=lambda r: r[0])
    return out, [k for k in B if k in L and L[k][ia] != B[k][ia]], ""


def intisari(R, m):
    """Isi yang menentukan perlu tidaknya menyimpan: semua kolom kecuali harga dan nilai pasar yang berubah tiap hari."""
    x = (4, 6, 15) if m == "id" else (3, 4, 14)
    return {r[0]: [v for i, v in enumerate(r) if i not in x] for r in R}


def main():
    uji = "--uji" in sys.argv; pilih = sys.argv[sys.argv.index("--pasar") + 1] if "--pasar" in sys.argv else None
    lama = baca(F_LAPORAN, "SAHAM_LAPORAN"); baru = dict(lama); pesan, ubah, hasil, buruk = [], False, [], False
    for m, ambil in (("id", indonesia), ("us", amerika)):
        if pilih and m != pilih: continue
        try: R, gagal = ambil()
        except Exception as e: buruk = True; pesan.append(f"{m}: gagal ({type(e).__name__}: {str(e)[:80]})"); continue
        print(m, len(R), "terbaca; gagal:", gagal)
        hasil.append(f"{m} {len(R)} saham terbaca, gagal {len(gagal)}" + (f": {', '.join(gagal)}" if gagal else ""))
        G, lap, batal = gabung(lama.get(m, []), R, m)
        if batal: buruk = True; pesan.append(f"{m}: tidak disimpan, {batal}"); continue
        semua = {r[0] for r in G}; isi = {k: v for k, v in RINCI[m].items() if k in semua}
        if not uji and len(isi) >= .7 * len(semua): print(m, "rincian ditulis:", rinci.simpan(rinci.F_ID if m == "id" else rinci.F_AS, isi, semua), "dari", len(isi))
        elif len(isi) < .7 * len(semua): pesan.append(f"{m}: rincian hanya {len(isi)} dari {len(semua)} saham, berkas lama dipakai")
        if intisari(G, m) != intisari(lama.get(m, []), m): baru[m] = G; ubah = True; print(m, "laporan baru:", lap)
        perlu = [k for k in lap if k in LENGKAP]
        if perlu: pesan.append(f"laporan baru {', '.join(perlu)}: ulasan di halaman Saham perlu ditinjau")
        if lap: pesan.append(f"{m}: {len(lap)} saham memakai laporan terbaru")
    if ubah and not uji: baru["disusun"] = dt.date.today().isoformat(); tulis(F_LAPORAN, "SAHAM_LAPORAN", baru)
    print("berubah" if ubah else "tidak ada perubahan")
    ringkas("Laporan saham", "; ".join(hasil + pesan + ["berkas berubah" if ubah else "tidak ada perubahan"]), buruk)
    if pesan: kabari("Laporan saham MyTradePro: " + "; ".join(pesan))


if __name__ == "__main__":
    main()
