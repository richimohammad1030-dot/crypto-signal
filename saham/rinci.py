"""RINCIAN PER SAHAM: tabel keuangan 10 tahun, laba per kuartal, dividen, pemegang saham, pengurus, dan daftar laporan.

Satu berkas kecil per saham di web/data/saham/ (Indonesia) dan web/data/saham-as/ (Amerika), dibuka halaman Saham hanya saat sahamnya dibuka.
Sumbernya sama dengan saham/laporan.py (Makmur + CariSaham; SEC), jadi tidak ada unduhan tambahan selain daftar laporan SEC.
Angka uang: miliar rupiah atau juta dolar. Angka yang tidak lolos pemeriksaan dikosongkan (None), tidak ditebak."""
import datetime as dt, json, os, re, statistics
from umum import AKAR, bersih
import sec

F_ID, F_AS = os.path.join(AKAR, "web/data/saham"), os.path.join(AKAR, "web/data/saham-as")
BARIS_ID = {"rev": "Pendapatan", "eb": "EBITDA", "ni": "Laba bersih", "aset": "Aset", "modal": "Modal (Equity)", "utang": "Utang", "ocf": "Operating Cashflow", "capex": "Capital Expenditure (CAPEX)", "fcf": "Free Cashflow (FCF)"}


def b4(v, bagi=1.0):
    """4 angka penting, supaya berkas kecil dan tidak berubah karena pembulatan."""
    if v is None: return None
    v = v / bagi
    return 0 if v == 0 else (lambda x: int(x) if x == int(x) else x)(float(f"{v:.4g}"))


def _angka(x):
    m = re.fullmatch(r"\s*(-?[\d.]+(?:,\d+)?)\s*([TM]|%|Jt)?\s*", x or "")
    return float(m[1].replace(".", "").replace(",", ".")) * {"T": 1e12, "M": 1e9, "Jt": 1e6}.get(m[2], 1) if m else None


def _baris(u, label, n):
    m = re.search(r"\|" + re.escape(label) + r"\|((?:[^|]*\|){%d})" % n, u)
    return [_angka(x) for x in m[1].split("|")[:n]] if m else [None] * n


def _potong(c, a, *z):
    """Isi antara penanda a dan penanda terdekat di z, dipecah per kolom."""
    i = c.find(a)
    if i < 0: return []
    s = c[i + len(a):]; j = [x for x in (s.find(y) for y in z) if x >= 0]
    return [x.strip() for x in s[:min(j)].split("|") if x.strip()] if j else []


def _nama(t): return bersih(re.sub(r"\s+", " ", t))


def id_(c, d, lab):
    """c = teks halaman CariSaham, d = equityDetail Makmur, lab = tahun buku terakhir. -> dict"""
    u = c[c.index("Ringkasan laporan keuangan tahunan"):]; j = u.find("Penjelasan istilah"); u = u[:j] if j > 0 else u
    kol = re.findall(r"(\d{4})\s?\|(Anlz\|)?", re.match(r".*?\|Pos\|((?:\d{4}\s?\|(?:Anlz\|)?)+)", u)[1]); n = len(kol)
    ix = [i for i, (y, a) in enumerate(kol) if not a and lab - 9 <= int(y) <= lab]; th = [int(kol[i][0]) for i in ix]
    G = lambda t: [_baris(u, t, n)[i] for i in ix]
    R = {k: G(t) for k, t in BARIS_ID.items()}; eps, dps, npm = G("Earning per Share (EPS)"), G("Dividen per saham (DPS)"), G("Net Profit Margin (NPM)")
    # satuan di sumber kadang salah (juta terbaca triliun): jumlah saham tersirat harus sebanding dengan jumlah saham sekarang
    beredar = d.get("tradableShares") or 0
    if d.get("prevPrice") and d.get("marketCap"): beredar = d["marketCap"] / d["prevPrice"]
    for i in range(len(ix)):
        N, E = R["ni"][i], eps[i]
        if N and E and beredar and not 1 / 15 < (N / E) / beredar < 15:
            for k in R: R[k][i] = None
        if R["rev"][i] and N is not None and npm[i] is not None and abs(N / R["rev"][i] * 100 - npm[i]) > max(3, abs(npm[i]) * .12): R["rev"][i] = None
        if R["utang"][i] is not None and (R["utang"][i] < 0 or (R["aset"][i] and R["utang"][i] > 1.2 * R["aset"][i])): R["utang"][i] = None
        if R["aset"][i] and R["modal"][i] and R["modal"][i] > 1.02 * R["aset"][i]: R["modal"][i] = None
        o, x, f = R["ocf"][i], R["capex"][i], R["fcf"][i]
        if None not in (o, x, f) and abs(o - abs(x) - f) > .08 * max(abs(o), abs(x)): R["capex"][i] = R["fcf"][i] = None
    if "Keuangan" in str(d.get("sector")):                                          # bank: arti "pendapatan" di sumber kadang berganti antar tahun (kotor atau sesudah beban bunga)
        for i in range(1, len(ix)):
            a, b, x, y = R["rev"][i - 1], R["rev"][i], R["ni"][i - 1], R["ni"][i]
            if a and b and x and y and not .6 < b / a < 1.6 and .7 < y / x < 1.4: R["rev"][i] = None
    for k in ("rev", "aset", "modal", "eb", "ocf", "capex", "utang"):              # lompatan 40 kali dari nilai tengah = salah satuan
        v = [abs(x) for x in R[k] if x]; t = statistics.median(v) if v else 0
        if t: R[k] = [None if x and (abs(x) > 40 * t) else x for x in R[k]]
    q = {a: (v / 100 if isinstance(v, (int, float)) else None) for a, v in (d.get("mostRecentQuarter") or {}).items()}
    jual = next((x for x in reversed(R["rev"]) if x), None)                         # penjualan harus sebanding dengan nilai pasar / (harga terhadap penjualan) di Makmur
    if jual and q.get("pricePerSales") and d.get("marketCap") and not 1 / 6 < jual / (d["marketCap"] / q["pricePerSales"]) < 6: R = {k: [None] * len(ix) for k in R}
    s = d.get("summary") or {}; rv = s.get("returnVal") or {}
    pm = _potong(c, "Pemegang saham dengan kepemilikan 1% atau lebih|Nama|Jumlah saham|Persentase|", "|Lihat ", "|Profil ")
    pm = [[_nama(pm[i]), _angka(pm[i + 2])] for i in range(0, len(pm) - 2, 3) if _angka(pm[i + 2]) is not None]
    umum = sum(x[1] for x in pm if x[0].startswith("Masyarakat")); pm = [["Saham treasuri (dibeli kembali perusahaan)" if x[0].lower().startswith("saham treasury") else x[0], x[1]] for x in pm if not x[0].startswith("Masyarakat")]
    pm = sorted(pm + ([["Masyarakat", round(umum, 2)]] if umum else []), key=lambda x: -x[1])[:10]
    ak = _potong(c, "|Nama|Lokasi|Kepemilikan|", "|Manajemen "); an = []
    if len(ak) % 4 == 0: an = [[_nama(ak[i]), _nama(ak[i + 1]), _angka(ak[i + 3])] for i in range(0, len(ak), 4) if (_angka(ak[i + 3]) or 0) > 0]
    an.sort(key=lambda x: -(x[2] or 0))
    org = lambda a, *z: (lambda x: [[_nama(x[i]), _nama(x[i + 1])] for i in range(0, len(x) - 1, 2)])(_potong(c, a, *z))
    di = org("|Direksi|", "|Dewan Komisaris|", "|Komite Audit|", "|Facebook|"); ko = org("|Dewan Komisaris|", "|Komite Audit|", "|Facebook|")
    urut = lambda a: sorted(a, key=lambda x: (not re.match(r"(Wakil )?Presiden|Direktur Utama|Komisaris Utama", x[1]), x[1].startswith("Wakil")))[:12]
    satu = lambda t: (lambda x: _nama(x[0]) if x else "")(_potong(c, f"|{t}|", "|"))
    jd = _potong(c, "Jadwal dividen|Cum date|Ex date|Pembayaran|Dividen|", "|Pemegang saham"); jd = [[jd[i + 1], jd[i + 2], jd[i + 3]] for i in range(0, len(jd) - 3, 4) if jd[i + 3].startswith("Rp")][:4]
    al = ((d.get("companyProfile") or {}).get("addresses") or [{}])[0]
    ks = sorted((x["year"], x["quarter"], round(x["data"]["eps"] / 100, 2)) for x in d.get("earningsPerShare") or [] if isinstance((x.get("data") or {}).get("eps"), (int, float)))
    tq = statistics.median([abs(a[2]) for a in ks]) if ks else 0; ks = [(a, b, None if tq and abs(v) > 15 * tq else v) for a, b, v in ks]
    return {"th": th, **{k: [b4(x, 1e9) for x in v] for k, v in R.items()}, "eps": [b4(x) for x in eps], "dps": [b4(x) for x in dps],
            "kw": [[f"K{a[1]} {a[0]}", b4(a[2])] for a in ks[-12:]],
            "rs": {k: q.get(a) for k, a in (("gpm", "grossProfitMargin"), ("opm", "operatingProfitMargin"), ("npm", "netIncomeMargin"), ("roa", "returnOnAssets"), ("der", "debtEquityRatio"), ("cr", "currentRatio"), ("qr", "quickRatio"), ("ps", "pricePerSales"))},
            "hr": {k: round(rv[k] / 100, 1) for k in ("1m", "3m", "6m", "1y", "3y", "5y") if isinstance(rv.get(k), (int, float))}, "hrt": dt.date.today().isoformat(),
            "vol": int(s["avgThreeMonthsVolume"]) if s.get("avgThreeMonthsVolume") else None, "lb": int(beredar) or None,
            "pm": pm, "ak": an[:10], "akn": len(an), "di": urut(di), "ko": urut(ko), "dv": jd,
            "pr": {"papan": satu("Papan pencatatan"), "cat": satu("Tanggal pencatatan"), "alamat": bersih(al.get("address")) if len(str(al.get("address") or "")) <= 60 else re.sub(r"[<>\"`{}\\]", " ", str(al["address"]))[:140].strip()}}


PEND = ["RevenueFromContractWithCustomerExcludingAssessedTax", "Revenues", "RevenueFromContractWithCustomerIncludingAssessedTax", "SalesRevenueNet", "RevenuesNetOfInterestExpense"]
CAPEX = ["PaymentsToAcquirePropertyPlantAndEquipment", "PaymentsToAcquireProductiveAssets", "PaymentsToAcquireOtherPropertyPlantAndEquipment", "PaymentsToAcquirePropertyPlantAndEquipmentAndIntangibleAssets", "PaymentsForCapitalImprovements"]
ISI8K = {"2.02": "Pengumuman hasil keuangan", "5.02": "Perubahan pengurus", "1.01": "Perjanjian penting", "2.01": "Akuisisi atau penjualan aset selesai", "5.07": "Hasil rapat pemegang saham", "2.03": "Pinjaman atau kewajiban baru",
         "1.02": "Pengakhiran perjanjian", "2.05": "Biaya restrukturisasi", "3.03": "Perubahan hak pemegang saham", "5.03": "Perubahan anggaran dasar", "7.01": "Informasi untuk investor", "8.01": "Peristiwa lain"}


def _tahunan(F, tags, besar=False):
    out = {}
    for t in tags:
        for e, v in sec.yrs(sec.dur(F, [t])).items():
            if e not in out or (besar and v[1] > out[e]): out[e] = v[1]
    return out


def _titik(F, tags):
    out = {}
    for t in tags:
        v = {}
        for x in sec.ser(F, t):
            if "start" not in x and (x["end"] not in v or x["filed"] >= v[x["end"]][0]): v[x["end"]] = (x["filed"], x["val"])
        for e, (_, a) in v.items(): out.setdefault(e, a)
    return out


def _kuartal(F, tags, besar=False):
    """Nilai per kuartal; kuartal penutup tahun = setahun dikurangi sembilan bulan."""
    out = {}
    for t in tags:
        d = {k: v[1] for k, v in sec.dur(F, [t]).items()}; hari = lambda k: (sec.D(k[1]) - sec.D(k[0])).days; K = {}
        for k, v in d.items():
            if 75 <= hari(k) <= 105: K[k[1]] = v
        for (s, e), v in d.items():
            if 345 <= hari((s, e)) <= 380 and e not in K:
                m = [x for (a, b), x in d.items() if a == s and 250 <= hari((a, b)) <= 290]
                if m: K[e] = v - m[-1]
        for e, v in K.items():
            if e not in out or (besar and v > out[e]): out[e] = v
    return out


def as_(F, sub, r, baris):
    """F = facts SEC, sub = daftar laporan SEC, r = hasil sec.hitung_as, baris = baris constituents.csv. -> dict"""
    ni = sec.yrs(sec.pilih(F)[1]); E = sorted(ni)[-10:]; g = lambda d: [b4(d.get(e), 1e6) for e in E]
    rev, gp, op = _tahunan(F, PEND, True), _tahunan(F, ["GrossProfit"]), _tahunan(F, ["OperatingIncomeLoss"])
    biaya = _tahunan(F, ["CostOfRevenue", "CostOfGoodsAndServicesSold", "CostOfGoodsSold"])
    for e in E:
        if e not in gp and e in rev and 0 < biaya.get(e, 0) < rev[e]: gp[e] = rev[e] - biaya[e]
    aset = _titik(F, ["Assets"]); modal = _titik(F, ["StockholdersEquity", "StockholdersEquityIncludingPortionAttributableToNoncontrollingInterest"])
    pj, pd, tot = _titik(F, ["LongTermDebtNoncurrent", "LongTermDebtAndCapitalLeaseObligations"]), _titik(F, ["LongTermDebtCurrent", "DebtCurrent", "LongTermDebtAndCapitalLeaseObligationsCurrent"]), _titik(F, ["LongTermDebt"])
    ut = {e: pj[e] + pd.get(e, 0) if e in pj else tot[e] for e in E if e in pj or e in tot}
    ocf = _tahunan(F, ["NetCashProvidedByUsedInOperatingActivities", "NetCashProvidedByUsedInOperatingActivitiesContinuingOperations"]); cx = _tahunan(F, CAPEX)
    beli = _tahunan(F, ["PaymentsForRepurchaseOfCommonStock"]); eps = dict(r["ey"])
    # dividen per saham disesuaikan pecah saham dengan perbandingan yang sama seperti laba per saham
    mentah = {e: v[1] for e, v in sec.yrs(sec.dur(F, ["EarningsPerShareDiluted", "EarningsPerShareBasicAndDiluted", "EarningsPerShareBasic"], "USD/shares")).items()}
    dps = {e: v[1] for e, v in sec.yrs(sec.dur(F, ["CommonStockDividendsPerShareDeclared", "CommonStockDividendsPerShareCashPaid"], "USD/shares")).items()}
    fk = lambda e: (eps[e[:4]] / mentah[e]) if mentah.get(e) and eps.get(e[:4]) else 1
    qn, qr = _kuartal(F, sec.NI if not r["fin"] else ["NetIncomeLoss", *sec.NI]), _kuartal(F, PEND, True); Q = sorted(qn)[-12:]
    # pendapatan yang lebih kecil daripada laba = hanya sebagian pendapatan yang terbaca (umumnya properti dan bank): dikosongkan
    rev = {e: v for e, v in rev.items() if not (e in ni and ni[e][1] > .95 * v)}; qr = {e: v for e, v in qr.items() if not (e in qn and qn[e] > .95 * v)}
    fl, x = [], sub["filings"]["recent"]; jml = {"10-K": 0, "10-Q": 0, "8-K": 0, "DEF 14A": 0}; batas = {"10-K": 2, "10-Q": 3, "8-K": 5, "DEF 14A": 1}
    for i, m in enumerate(x["form"]):
        if m not in jml or jml[m] >= batas[m] or not x["primaryDocument"][i]: continue
        jml[m] += 1; it = [ISI8K[a] for a in x["items"][i].split(",") if a in ISI8K] if m == "8-K" else []
        fl.append([m, x["filingDate"][i], x["reportDate"][i], f"{x['accessionNumber'][i].replace('-', '')}/{x['primaryDocument'][i]}", it[0] if it else ""])
    return {"th": [int(e[:4]) for e in E], "rev": g(rev), "gp": g(gp), "op": g(op), "ni": [b4(ni[e][1], 1e6) for e in E], "aset": g(aset), "modal": g(modal), "utang": g(ut), "ocf": g(ocf),
            "capex": g(cx), "fcf": [b4(ocf[e] - cx[e], 1e6) if e in ocf and e in cx else None for e in E], "beli": g(beli), "eps": [eps.get(e[:4]) for e in E], "dps": [b4(dps[e] * fk(e)) if e in dps else None for e in E],
            "kw": [[e, b4(qn[e], 1e6), b4(qr.get(e), 1e6)] for e in Q], "lb": int(r["mc"] / r["p"]), "lp": fl,
            "pr": {"bursa": bersih(baris.get("Exchange") or (sub.get("exchanges") or [""])[0]), "usaha": bersih(baris.get("GICS Sub-Industry")), "kantor": bersih(baris.get("Headquarters Location")), "berdiri": bersih(baris.get("Founded")),
                   "sp": bersih(baris.get("Date added")), "tb": sub.get("fiscalYearEnd") or "", "cik": int(r["cik"])}}


def simpan(folder, isi, semua=None):
    """Tulis berkas yang isinya berubah saja; hrt (tanggal perubahan harga) tidak dihitung sebagai perubahan sendiri. -> jumlah ditulis"""
    os.makedirs(folder, exist_ok=True); n = 0
    for k, v in isi.items():
        if not re.fullmatch(r"[A-Z0-9\-]{1,8}", k): continue
        p = os.path.join(folder, f"{k}.json")
        if os.path.exists(p):
            try:
                a = json.load(open(p, encoding="utf8"))
                if {**a, "hrt": 0} == {**v, "hrt": 0}: continue
            except ValueError: pass
        t = json.dumps(v, ensure_ascii=False, separators=(",", ":"), allow_nan=False)
        with open(p + ".baru", "w", encoding="utf8") as f: f.write(t + "\n")
        os.replace(p + ".baru", p); n += 1
    if semua:
        for f in os.listdir(folder):
            if f.endswith(".json") and f[:-5] not in semua: os.remove(os.path.join(folder, f))
    return n
