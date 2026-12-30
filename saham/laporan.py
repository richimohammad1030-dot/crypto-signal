"""LAPORAN KEUANGAN SAHAM, dicek tiap Minggu; berkas hanya berubah bila ada laporan, dividen, atau riwayat baru.

Indonesia: Makmur (laba per kuartal, PBV, dividen, rasio lancar) dan CariSaham (riwayat 10 tahun), dicocokkan satu sama lain.
Amerika  : data resmi SEC (saham/sec.py); jumlah saham dan daftar terbesar dari CompaniesMarketCap; anggota S&P 500 dari github.com/datasets.
Lima saham berulasan lengkap (LENGKAP) angkanya ditulis tangan di web/saham.html; di sini hanya dipantau dan pemilik dikabari bila ada laporan baru.
Batas buatan sendiri (bukan dari paper): laba 12 bulan > 1,5x rata-rata 3 tahun = "puncak"; ROE antar sumber tidak cocok = "beda".
Pakai: python saham/laporan.py [--uji] [--pasar id|us]"""
import csv, datetime as dt, html, io, json, os, re, sys, tempfile, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from umum import F_LAPORAN, baca, bersih, kabari, tulis, unduh, ringkas
import sec

PERAMBAN = "Mozilla/5.0 (compatible; MyTradePro/1.0; +https://mytradepro.pages.dev)"
DAFTAR = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "daftar.json"), encoding="utf8"))
LENGKAP = ("BBCA", "BBRI", "ASII", "ICBP", "TLKM")
G_ID, G_AS = .06, .04                                     # batas pertumbuhan jangka panjang
# dividen 12 bulan yang terlewat di Makmur, diperiksa di pengumuman perusahaan: kode -> (jumlah, berlaku sampai)
DIVIDEN = {"AADI": (463.32 + 1182.74, "2027-06-01"), "ITMG": (992 + 1286.83, "2027-04-01")}
KOM = set("AADI ADMR ADRO AMMN ANTM BRMS BRPT BUMI DEWA DKFT ENRG ESSA HRUM INCO INDY INKP ITMG MBMA MDKA MEDC NICL PTBA PTRO RATU TINS TPIA AALI DSNG LSIP TAPG UNTR HRTA".split())
SEKTOR = [("Non-Primer", "Konsumen nonprimer"), ("Primer", "Konsumen primer"), ("Energi", "Energi"), ("Bahan", "Bahan baku"), ("Industri", "Industri"), ("Kesehatan", "Kesehatan"),
          ("Keuangan", "Keuangan"), ("Properti", "Properti"), ("Teknologi", "Teknologi"), ("Infrastruktur", "Infrastruktur"), ("Transportasi", "Transportasi")]
GICS = {"Information Technology": "Teknologi informasi", "Communication Services": "Komunikasi", "Consumer Discretionary": "Konsumen nonprimer", "Consumer Staples": "Konsumen primer",
        "Health Care": "Kesehatan", "Financials": "Keuangan", "Industrials": "Industri", "Energy": "Energi", "Utilities": "Utilitas", "Real Estate": "Properti", "Materials": "Bahan baku"}
NAMA = {"MCD": "McDonald's", "GE": "GE Aerospace", "PEP": "PepsiCo", "QCOM": "Qualcomm", "AMD": "Advanced Micro Devices", "KLAC": "KLA Corporation", "ANTM": "Aneka Tambang", "TINS": "Timah"}
LEWATI = {"BX", "IBKR"}                                   # sebagian saham tidak diperdagangkan: laba per saham tidak bisa dihitung dari nilai pasar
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
    dps = q.get("dividendPerShare") or 0
    if k in DIVIDEN and dt.date.today().isoformat() < DIVIDEN[k][1]: dps = DIVIDEN[k][0]
    y = [fy.get(t) for t in range(lab - 9, lab + 1)]; a3 = sum(v or 0 for v in y[-3:]) / 3
    r1, r2 = e / b * 100, q.get("returnOnEquity") or 0; Y, qq = max(Q); ganti = (Y - 1, 4) not in Q and qq < 4
    cat = "rugi" if e <= 0 else "beda" if not ganti and abs(r1 - r2) > 3 and not (r2 and .67 <= r1 / r2 <= 1.5) else "puncak" if a3 <= 0 or e > 1.5 * a3 else ""
    w = re.search(r"\|Situs web\|([^|]+)\|", c); w = re.sub(r"^https?://", "", w[1].strip()).strip("/ ").lower() if w else ""
    return [k, bersih(NAMA.get(k) or re.sub(r"\s*\(Persero\)|\s*Tbk\.?|^PT\.?\s+", "", d["name"])), next(v for a, v in SEKTOR if a in d["sector"]), bersih(d.get("subIndustry") or d.get("subSector")),
            p, bulat(e), bulat(b, 1 if b < 1000 else 0), bulat(dps), bulat(tumbuh(e, b, dps, fy[lab], G_ID), 4), None if "Keuangan" in d["sector"] else q.get("currentRatio"),
            [None if v is None else bulat(v, 1 if abs(v) < 100 else 0) for v in y], sum(1 for t in range(lab - 9, lab + 1) if (dv.get(t) or 0) > 0), int(k in DAFTAR["lq45"]), cat,
            w if re.fullmatch(r"[a-z0-9.\-]+\.[a-z]{2,}(/[\w\-/]*)?", w) and k != "ISAT" else "", bulat(d["marketCap"] / 1e12, 1), int(k in KOM), int(d["subSector"] == "Bank"), f"{BULAN[qq * 3 - 1]} {Y}", lab]


def indonesia():
    out, gagal = [], []
    for k in DAFTAR["idx80"]:
        try: out.append(satu_id(k))
        except Exception as e: gagal.append(f"{k} ({type(e).__name__}: {str(e)[:60]})")
        if len(gagal) > 15 and len(out) < len(gagal): break                      # sumber menolak: berhenti, jangan memaksa
        time.sleep(1.2)
    return out, gagal


def amerika():
    s = unduh("https://companiesmarketcap.com/usa/largest-companies-in-the-usa-by-market-cap/", PERAMBAN); L = []
    for tr in re.findall(r"<tr[^>]*>(.*?)</tr>", s, re.S):
        m = re.search(r'class="company-name">(.*?)</div>.*?</span>([A-Z\.\-]+)</div>', tr, re.S)
        p, mc = re.search(r'price-td" data-sort="([\d.]+)"', tr), re.search(r'class="td-right" data-sort="([\d.]+)"', tr)
        if m and p and mc: L.append(dict(k=m[2], n=html.unescape(m[1]).strip(), p=float(p[1]) / 100, mc=float(mc[1]), ch=0))
    C = {r["Symbol"].replace(".", "-"): r for r in csv.DictReader(io.StringIO(unduh("https://raw.githubusercontent.com/datasets/s-and-p-500-companies/main/data/constituents.csv")))}
    U, gagal = [], []
    for x in L:
        c = C.get(x["k"]) or C.get({"GOOG": "GOOGL"}.get(x["k"], ""))
        if c and x["k"] not in LEWATI: U.append({**x, "cik": c["CIK"].zfill(10), "gics": c["GICS Sector"], "sub": c["GICS Sub-Industry"], "nm": x["n"]})
    with tempfile.TemporaryDirectory() as T:
        siap = []
        for x in U:
            try:
                for nama, cik in [(x["k"], x["cik"])] + ([(x["k"] + "_lama", CIK_LAMA[x["k"]])] if x["k"] in CIK_LAMA else []):
                    open(os.path.join(T, nama + ".json"), "w").write(unduh(f"https://data.sec.gov/api/xbrl/companyfacts/CIK{cik}.json", detik=90)); time.sleep(.4)
                siap.append(x)
            except Exception as e:
                gagal.append(f"{x['k']} ({str(e)[:50]})")
                if len(gagal) > 8 and len(siap) < len(gagal): break
        R = []
        for x in siap:
            try: r, log = sec.hitung_as([x], T); R += r; gagal += [f"{a} ({b})" for a, b in log]
            except Exception as e: gagal.append(f"{x['k']} ({type(e).__name__})")
    out = []
    for r in R:
        if r["catat"] == "beda" or not r["ey"]: gagal.append(f"{r['k']} (laba per saham tidak cocok)"); continue
        e, b, d, y = r["e"], r["b"], r["d"], [v for _, v in r["ey"]]; a3 = sum(y[-3:]) / 3; lab = int(r["ey"][-1][0])
        cat = "rugi" if e <= 0 else "modal" if b <= 0 else "puncak" if a3 <= 0 or e > 1.5 * a3 else ""
        g = tumbuh(e, b, d, y[-1], G_AS)
        Y, B, _ = r["akhir"].split("-")
        out.append([r["k"], bersih(NAMA.get(r["k"]) or re.sub(r"\s*\(.*?\)", "", r["n"])), GICS[r["sek"]], r["p"], 0, bulat(e), bulat(b), bulat(d), bulat(g, 4), bulat(r["c"]), [None] * (10 - len(y)) + [bulat(v) for v in y],
                    lab, 10 if r["k"] == "TMO" else r["nd"], cat, bulat(r["mc"] / 1e9, 0), r["fs"], r["fin"], f"{BULAN[int(B) - 1]} {Y}", int(r["cik"]), int(r["sek"] == "Energy")])
    return out, gagal


def gabung(lama, baru, m, daftar=None):
    """Pakai baris baru; yang gagal dibaca memakai baris lama. -> (baris, [kode berlaporan baru], alasan batal)"""
    L = {r[0]: r for r in lama}; ie, ia, ip = (5, 18, 4) if m == "id" else (5, 17, 3)
    if len(baru) < .85 * max(1, len(L)): return lama, [], f"hanya {len(baru)} dari {len(L)} saham terbaca"
    B = {r[0]: r for r in baru}
    aneh = [k for k, r in B.items() if k in L and L[k][ia] == r[ia] and L[k][ie] and abs(r[ie] / L[k][ie] - 1) > .3 and abs((r[ip] * L[k][ie]) / (L[k][ip] * r[ie] or 1) - 1) > .25]
    if len(aneh) > .15 * len(B): return lama, [], f"laba {len(aneh)} saham berubah besar tanpa laporan baru"
    for k in aneh: B[k] = L[k]
    if m == "id":      # modal per saham dihitung dari harga dibagi PBV yang dibulatkan: tanpa laporan baru, selisih kecil hanya pembulatan
        for k, r in B.items():
            o = L.get(k)
            if o and o[ia] == r[ia] and o[6] and abs(r[6] / o[6] - 1) < .05 and abs(r[8] - o[8]) < .004: r[6], r[8] = o[6], o[8]
            # nilai pasar sumber memakai penutupan kemarin, harganya bisa harga berjalan: jumlah saham lama dipertahankan
            if o and o[4] and r[4] and o[15] and abs((r[15] / r[4]) / (o[15] / o[4]) - 1) < .1: r[15] = bulat(r[4] * o[15] / o[4], 1)
    out = list(B.values()) + [r for k, r in L.items() if k not in B and (m == "us" or k in DAFTAR["idx80"])]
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
