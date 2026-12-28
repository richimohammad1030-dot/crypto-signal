"""Bibit harian XAU-T8 satu sinyal (gold_t8.py): putar mesin LIVE yang sama di seluruh sejarah, simpan riwayat 5 konfigurasi untuk sinyal besok pagi.
Dipanggil riset/harian.py tiap malam sesudah 23:00 WIB -> riset/harian/xau_t8_bibit.json. Bila gagal, bot melanjutkan catatannya sendiri.
Pemakaian: python riset/xau/t8_bibit.py <repo> <data_dir> [batas_detik_utc]   (batas: hanya candle sebelum waktu itu, untuk uji)"""
import json, os, sys, time
REPO, DATA = os.path.abspath(sys.argv[1]), sys.argv[2]; BATAS = float(sys.argv[3]) if len(sys.argv) > 3 else 9e18
sys.path[:0] = [REPO, os.path.join(REPO, "riset"), os.path.join(REPO, "riset", "massal")]
import gold_t8 as G, xau as X


def hitung(rows, konfig):
    s = {"replay": True, "last_ts": 0, "t8": {"cf": G.awal(konfig)}}; G.GoldT8(s, lambda *a, **k: None, None, 0, None).run(rows, 0)
    besok = rows[-1][0] + 86400
    for c in s["t8"]["cf"]:
        G.bobot(c, besok); c.pop("h"); y = G.tahun(besok); c["ytd"] = {str(k): round(c["ytd"].get(str(k), 0.0), 6) for k in (y, y + 1)}
    return s["t8"]["cf"], s["hist"]


if __name__ == "__main__":
    D = X.muat(DATA)[0]; rows = [[int(D[0][i])] + [float(D[k][i]) for k in range(1, 5)] for i in range(len(D[0])) if D[0][i] < BATAS]
    while rows and (rows[-1][0] // 3600) % 24 != 15: rows.pop()                 # sampai tutup 23:00 WIB terakhir: tidak ada posisi terbuka
    CF = json.load(open(os.path.join(REPO, "riset", "xau", "eksperimen", "kandidat_xau_t8.json"))); y = G.tahun(rows[-1][0]); out = {}
    for th in sorted(k for k in CF if int(k) >= y): out[th], H = hitung(rows, CF[th])
    json.dump(dict(dibuat=int(time.time()), data_sampai=rows[-1][0], cf=out), open(os.environ.get("BIBIT_OUT") or G.BIBIT, "w"), indent=0)
    wib = time.strftime("%d %b %Y %H:%M", time.gmtime(rows[-1][0] + 3600 + 7 * 3600)); c = out[max(out)]
    print(f"Bibit XAU-T8 s.d. {wib} WIB · set {', '.join(out)} · ukuran besok " + " ".join(f"{G.bobot(x, rows[-1][0] + 86400) * x['m']:.2f}" for x in c) + f" · rugi beruntun {[x['run'] for x in c]}")
    R = sum(h[6] for h in H if h[2] >= G.g.time.time() - 30 * 86400); print(f"30 hari terakhir (mesin T8): {sum(h[2] >= time.time() - 30 * 86400 for h in H)} trade · {R:+.2f}R")
