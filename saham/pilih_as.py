"""PILIH SAHAM AMERIKA yang dipantau. Dijalankan tangan, misalnya tiap tiga bulan; menulis saham/daftar_as.json.

Calon: seluruh anggota S&P 500 dan S&P MidCap 400, lalu S&P SmallCap 600. Sumber keanggotaan: github.com/datasets (S&P 500) dan Wikipedia (400 dan 600); nomor CIK dan bursa: SEC.
Dari calon itu laporan.py memakai yang laporannya di SEC bisa dibaca, diurutkan 500, 400, lalu 600 dari nilai pasar terbesar, sampai 1.000 saham.
Pakai: python saham/pilih_as.py, lalu SAHAM_TARGET=1000 python saham/laporan.py --pasar us, lalu python saham/pilih_as.py --kunci"""
import csv, datetime as dt, html, io, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from umum import unduh
F = os.path.join(os.path.dirname(os.path.abspath(__file__)), "daftar_as.json")
KEMBAR = {"GOOGL": "GOOG", "FOXA": "FOX", "NWSA": "NWS"}         # dua kelas saham perusahaan yang sama: satu saja


def wikipedia(n):
    t = unduh(f"https://en.wikipedia.org/wiki/List_of_S%26P_{n}_companies"); i = t.index('id="constituents"'); t = t[i:t.index("</table>", i)]
    R = [[re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", c))).strip() for c in re.findall(r"<t[dh][^>]*>(.*?)</t[dh]>", r, re.S)] for r in re.findall(r"<tr.*?</tr>", t, re.S)]
    return [dict(zip(R[0], r)) for r in R[1:] if len(r) >= 5]


def kunci():
    """Sesudah laporan.py dijalankan dengan SAHAM_TARGET=1000: sisakan hanya saham yang terpakai, supaya daftarnya tetap dan sama dengan Google Sheets."""
    from umum import F_LAPORAN, baca
    d = json.load(open(F, encoding="utf8")); pakai = {r[0] for r in baca(F_LAPORAN, "SAHAM_LAPORAN")["us"]}; d["saham"] = [x for x in d["saham"] if x["k"] in pakai]; tulis_daftar(d["saham"]); print(len(d["saham"]), "saham dikunci")


def tulis_daftar(L):
    with open(F, "w", encoding="utf8") as f: f.write('{"disusun": "%s", "saham": [\n%s\n]}\n' % (dt.date.today().isoformat(), ",\n".join(json.dumps(x, ensure_ascii=False) for x in L)))


def main():
    if "--kunci" in sys.argv: return kunci()
    S = {r[2]: r for r in json.loads(unduh("https://www.sec.gov/files/company_tickers_exchange.json"))["data"]}; out, buang = [], []
    G = list(csv.DictReader(io.StringIO(unduh("https://raw.githubusercontent.com/datasets/s-and-p-500-companies/main/data/constituents.csv"))))
    for n, R in ((500, G), (400, wikipedia(400)), (600, wikipedia(600))):
        for r in R:
            k = re.split(r"[>/]", r["Symbol"])[-1].strip().replace(".", "-"); s = S.get(k)
            if k in {x["k"] for x in out} or KEMBAR.get(k): continue
            cik = (r.get("CIK") or (str(s[0]) if s else "")).zfill(10)
            if not re.fullmatch(r"[A-Z\-]{1,6}", k) or not int(cik) or not s: buang.append(k); continue
            out.append({"k": k, "n": re.sub(r"\[\d+\]", "", r["Security"]), "s": n, "gics": r["GICS Sector"], "sub": r["GICS Sub-Industry"], "hq": r.get("Headquarters Location", ""), "berdiri": r.get("Founded", ""), "masuk": r.get("Date added", ""), "cik": cik, "bursa": s[3] if s else ""})
    print(len(out), "calon; tanpa kode bursa di SEC (umumnya sudah diakuisisi):", buang)
    if len(out) < 1300: raise SystemExit("daftar tidak lengkap, daftar lama dipertahankan")
    tulis_daftar(out)


if __name__ == "__main__": main()
