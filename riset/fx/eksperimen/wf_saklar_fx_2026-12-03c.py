"""FX MILESTONE 3 Des 2026 (c) putaran 4 — SAKLAR REZIM ex-ante (angka tetap) di atas juara/#27, WF berjangkar = ruang F018.

=== PRA-REGISTRASI (ditulis setelah putaran 1-3 gagal, sebelum skrip ini dijalankan) ===
Hipotesis: risiko UTAMA/SUSULAN/LANJUT diturunkan dengan aturan yang bisa dihitung SEBELUM order dan ambangnya ANGKA TETAP
(bukan dipas ke 2019): (a) BIAYA: spread/jarak SL > C (mekanisme: edge kotor breakout ±0,1-0,2R) → × wc; (b) VOL: ATR14/ATR100 D1
< V → × wv. Peringatan jujur: (a) terkontaminasi sebagian (diagnosa 3 Des b melihat spread/R 2019 tertinggi); (b) bukti lama
BERLAWANAN (label conviction 24 Nov: rezim tenang R/trade LEBIH baik) → (b) diharapkan tidak terpilih. Bobot 0 boleh (T8 diukur).
GRID: lapisan {O0,O1,O2,O3} × C {-, 0,08, 0,10, 0,12} × wc {0, 0,5, 0,75} × V {-, 0,7, 0,8, 0,9} × wv {0, 0,5, 0,75} × modul
{SUS, N3+SUS, semua} (kombinasi C=- & V=- = lapisan saja, dihitung sekali) → 4 × (1 + 3·(3·3·... )) varian, dicetak saat jalan.
SKOR/WF/P_rasio/stres sama dengan edge_tenang_fx_2026-12-03c.py (targets-first, r − 0,05R, T8 ≥ 3/mgg).
Jalankan: python riset/fx/eksperimen/wf_saklar_fx_2026-12-03c.py"""
import os, sys, time, itertools, calendar
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
E1 = __import__("edge_tenang_fx_2026-12-03c")
import inti, fx_live as FL

C_ = [None, 0.08, 0.10, 0.12]; WC = [0.0, 0.5, 0.75]; V_ = [None, 0.7, 0.8, 0.9]; WV = [0.0, 0.5, 0.75]
MOD = [("SUS",), ("N3", "SUS"), ("N3", "SUS", "B3")]


def ruang():
    for o in E1.GRID_O:
        yield (o, None, 0, None, 0, ())
        for c, wc, v, wv, mod in itertools.product(C_, WC, V_, WV, MOD):
            if c is None and v is None: continue
            if c is None and wc != WC[0]: continue
            if v is None and wv != WV[0]: continue
            yield (o, c, wc, v, wv, mod)


def rakit(RU, key):
    o, c, wc, v, wv, mod = key
    tr = RU.varian(None, None, o)
    if c is None and v is None: return tr
    hari = RU.tenang_vol(v) if v else set(); out = []
    for x in tr:
        k = 1.0
        if x["strat"] in mod:
            if c is not None and x.get("sp", 0) > c: k *= wc
            if v is not None and (x["pair"], x["t0"] // 86400) in hari: k *= wv
        if k > 0: out.append(dict(x, r=x["r"] * k) if k != 1.0 else x)
    return out


if __name__ == "__main__":
    import fx as BANK, signifikansi as SG
    t_ = time.time(); data = BANK.muat(None)[0]; RU = E1.Ruang(data); base = RU.base
    K = list(ruang()); print(len(K), "varian terdaftar", flush=True)
    SK = {}
    for key in K:
        tr = rakit(RU, key); SK[key] = [E1.skor(tr, 2015, a1) for a1, _, _ in E1.JENDELA]
    uji, uj, pilih = [], [], []
    for w, (a1, b0, b1) in enumerate(E1.JENDELA):
        best = max(K, key=lambda k: SK[k][w]); pilih.append(best); tr = rakit(RU, best)
        print(f"pilih 2015-{a1}: {best} skor {SK[best][w]}")
        print("   uji", E1.ring(str(best), tr, f"{b0}-01-01", f"{b1 + 1}-01-01"))
        uji += [x for x in tr if b0 <= inti.tahun(x["t0"]) <= b1]; uj += [x for x in base if b0 <= inti.tahun(x["t0"]) <= b1]
    print("STITCH uji 2019-2026:"); print(E1.ring("WF penantang", uji)); print(E1.ring("juara", uj))
    print(E1.ring("WF penantang stres", uji, None, None, E1.STRES)); print(E1.ring("juara stres", uj, None, None, E1.STRES))
    print("per modul WF:", E1.per_modul(uji))
    t19 = calendar.timegm((2019, 1, 1, 0, 0, 0)); t23 = calendar.timegm((2023, 1, 1, 0, 0, 0))
    for nm, mul, s in (("2019+", t19, 0.0), ("2019+ stres", t19, E1.STRES), ("2023+", t23, 0.0), ("2023+ stres", t23, E1.STRES)):
        g = SG.banding([(x["t1"], x["r"] - s) for x in uj], [(x["t1"], x["r"] - s) for x in uji], mul, None)
        print(f"P_rasio {nm}: {g['P_rasio_lebih_baik']} P_R {g['P_R_lebih_baik']}")
    akhir = rakit(RU, pilih[-1]); print("\nPILIHAN TERAKHIR di data penuh:", pilih[-1])
    print(E1.ring("semua", akhir, "2015-06-01")); print(E1.ring("semua stres", akhir, "2015-06-01", None, E1.STRES))
    print(E1.ring("OOS 2023+", akhir, "2023-01-01"))
    # kepekaan: varian terbaik data penuh yang 0 tahun minus (info, BUKAN pilihan)
    nol = [k for k in K if not inti.nilai(rakit(RU, k), FL.RISK_PCT, "2015-06-01", None, 3.0)["minus"]]
    print(f"\nvarian dengan 0 tahun minus di data penuh (normal): {len(nol)}/{len(K)}")
    for k in nol[:5]: print(E1.ring(str(k), rakit(RU, k), "2015-06-01"))
    print(f"selesai {time.time() - t_:.0f} dtk")
