"""FX MILESTONE 3 Des 2026 (c) putaran 3 — cek UKURAN modul MOS (momentum sesi) sebelum WF.

=== PRA-REGISTRASI (ditulis setelah putaran 1-2, sebelum skrip ini dijalankan) ===
Temuan putaran 1-2: fade TENANG DAN momentum MOS sama-sama PF 0,35-0,74 di H1 → tanda aturan candle isi "terburuk" (SL dihitung
bila low/high candle isi menyentuh SL, padahal untuk ORDER STOP ekstrem itu bisa terjadi SEBELUM isi) menghukum dua arah. Untuk
fade (limit) aturan itu realistis (harga harus melewati level dulu sebelum ke SL); untuk stop tidak. Maka:
GERBANG UKURAN (bukan seleksi): MOS mandiri (semua pair-hari Selasa-Jumat, tanpa syarat UTAMA) pada 4 pair (EURUSD GBPUSD USDJPY
AUDUSD) 2020-02..2026 dihitung di (a) H1 terburuk, (b) H1 jalur OHLC mesin (sama dengan UTAMA/SUSULAN), (c) M5 terburuk (candle 5 menit
= urutan hampir pasti; ATURAN G.1). Grid sama dengan putaran 2 (m 0,25/0,4 · s 0,25/0,4 · t 1,0/1,5) = 8 konfigurasi.
Aturan lanjut TERDAFTAR: MOS hanya boleh masuk WF bila M5 (c) PF > 1,05 setelah spread di ≥ 6/8 konfigurasi DAN (b) tidak lebih
optimis dari (c) > 20% PF (G.6). Bila gagal → MOS ditutup (tidak ada WF). Periode 2020+ (tidak menyentuh 2019).
Jalankan: python riset/fx/eksperimen/sesi_mom_jalur_fx_2026-12-03c.py"""
import os, sys, itertools
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
E2 = __import__("sesi_mom_fx_2026-12-03c")
import backtest as B, fx_live as FL, inti

PAIR4 = ["EURUSD", "GBPUSD", "USDJPY", "AUDUSD"]


def ringkas(tr):
    s = inti.nilai(tr, FL.RISK_PCT, "2020-02-01", None, 0)
    return s, f"n{s['n']} WR {s['wr']*100:.0f}% PF {s['pf']:.2f} R/thn {s['rthn']:+.1f} runtun {s['beruntun']}"


if __name__ == "__main__":
    h1 = [B.load(p) for p in PAIR4]
    os.environ["FX_DATA"] = "data_m5/{pair}_m5_*.json.gz"; m5 = [B.load(p) for p in PAIR4]
    lolos = 0
    for m, s, t in itertools.product((0.25, 0.4), (0.25, 0.4), (1.0, 1.5)):
        a = ringkas(E2.mos_semua(h1, set(), set(), m, s, t, "terburuk"))
        b = ringkas(E2.mos_semua(h1, set(), set(), m, s, t, "mesin"))
        c = ringkas(E2.mos_semua(m5, set(), set(), m, s, t, "terburuk"))
        ok = c[0]["pf"] > 1.05 and b[0]["pf"] <= 1.2 * c[0]["pf"]; lolos += ok
        print(f"m{m} s{s} t{t} | H1 terburuk {a[1]} | H1 mesin {b[1]} | M5 {c[1]} | {'LOLOS' if ok else 'gagal'}", flush=True)
    print(f"gerbang ukuran: {lolos}/8 lolos (syarat >= 6) -> {'lanjut WF' if lolos >= 6 else 'MOS DITUTUP'}")
