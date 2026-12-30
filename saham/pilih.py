"""PILIH SAHAM INDONESIA yang dipantau. Dijalankan tangan, misalnya tiap tiga bulan; menulis saham/daftar.json.

Syarat: nilai pasar >= Rp1 triliun, nilai transaksi rata-rata tiga bulan >= Rp1 miliar per hari, tidak di papan pemantauan khusus (notasi X),
dan punya laporan sedikitnya empat kuartal. Lama: sekitar satu jam karena membuka halaman tiap perusahaan satu per satu.
Pakai: python saham/pilih.py [folder_simpanan]"""
import datetime as dt, json, os, re, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from umum import unduh
P = "Mozilla/5.0 (compatible; MyTradePro/1.0; +https://mytradepro.pages.dev)"
F = os.path.join(os.path.dirname(os.path.abspath(__file__)), "daftar.json")


def layak(d):
    n = (d.get("summary") or {}).get("avgThreeMonthsVolume") or 0
    return (d.get("marketCap") or 0) >= 1e12 and n * (d.get("prevPrice") or 0) >= 1e9 and "X" not in (d.get("notations") or []) and len(d.get("earningsPerShare") or []) >= 4


def main():
    T = sys.argv[1] if len(sys.argv) > 1 else None
    K = sorted({k.upper() for k in re.findall(r"/saham/([a-z]{4})\b", unduh("https://www.makmur.id/sitemap-all-saham.xml", P)) if k[0] != "x"}); pilih, gagal = [], []   # berawalan X: reksa dana bursa
    for k in K:
        f = os.path.join(T, k + ".json") if T else ""
        try:
            if f and os.path.exists(f): d = json.load(open(f, encoding="utf8"))
            else:
                m = unduh(f"https://www.makmur.id/id/saham/{k.lower()}", P); time.sleep(1)
                d = json.loads(re.search(r'<script id="__NEXT_DATA__"[^>]*>(.*?)</script>', m, re.S)[1])["props"]["pageProps"]["equityDetail"]
            if layak(d): pilih.append(k)
        except Exception as e: gagal.append(k)
        if len(gagal) > 60: raise SystemExit("terlalu banyak halaman gagal dibaca, daftar lama dipertahankan")
    lama = json.load(open(F, encoding="utf8")); print(len(K), "perusahaan,", len(pilih), "terpilih; gagal:", gagal)
    print("masuk:", sorted(set(pilih) - set(lama.get("id", []))), "\nkeluar:", sorted(set(lama.get("id", [])) - set(pilih)))
    json.dump({"disusun": dt.date.today().isoformat(), "syarat": "nilai pasar >= Rp1 triliun, transaksi >= Rp1 miliar per hari, bukan papan pemantauan khusus", "id": pilih, "lq45": lama["lq45"]}, open(F, "w", encoding="utf8"), indent=0)


if __name__ == "__main__": main()
