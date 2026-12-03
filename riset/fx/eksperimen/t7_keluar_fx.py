"""T7 FX (kalah beruntun <= 10) lewat MANAJEMEN KELUAR di atas trade juara live (UTAMA + SUSULAN + LANJUT), sesi 3 Des 2026.
Sinyal/entry TIDAK berubah (ATURAN J: SUSULAN & LANJUT tetap di paket). Pustaka bersama untuk skrip WF (bagian bawah) dan
keluarga malam F016_ACAK di riset/fx/massal/keluarga_usulan.py.

Lapisan (versi FX dari riset/massal/t7_overlay.lapis, LEBIH konservatif):
  - jalur candle H1 = candle SETELAH candle isi s.d. SEBELUM candle keluar asli (candle isi & candle keluar diabaikan: urutan
    harga di dalamnya tidak diketahui, ATURAN G.1). Keluar baru hanya bisa LEBIH AWAL dari keluar asli.
  - KUNCI b/k : close/high candle mencapai +b R -> SL ke +k R mulai candle BERIKUTNYA (gap di bawah kunci -> keluar di open).
  - PARSIAL p/f: f bagian ditutup di +p R saat high/low candle (setelah candle isi) menyentuhnya.
  - biaya tiap keluar baru = spread asli pair (dalam R trade) + 0,02R slip (lapis crypto hanya 0,02R).
Pipa varian: rng5 SUSULAN (WF, opsional) -> lapis -> monitor PF per pair (opsional) -> jeda beruntun (opsional).
Jalankan WF: python riset/fx/eksperimen/t7_keluar_fx.py"""
import os, sys, time, itertools, calendar
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path[:0] = [os.path.join(REPO, "riset", "massal"), os.path.join(REPO, "riset"), HERE, os.path.join(REPO, "forex_major"),
                os.path.join(REPO, "riset", "fx", "massal")]
import backtest as B
import riset_putaran6 as P6, riset_putaran7 as P7, fx_live as FL
import inti

SLIP = 0.02


def mentah(data):
    """Trade juara persis M.tiga() (fx.Mesin) + e/d/r0/sp untuk lapisan keluar."""
    UK, SK, B3K = dict(FL.UK), dict(FL.SK), dict(FL.B3K)
    B.MAX_DAY = 2
    try: main = B.portfolio(P6.run_gen(data, P6.utama_gen(UK)))
    finally: B.MAX_DAY = 4
    filled = {(t["pair"], t["t"] // 86400) for t in main}
    sus = P6.run_gen(data, P7.sus_gen(dict(SK, um=UK["dow"]), filled, UK["exp"]))
    b3 = P6.run_gen(data, P7.bot3_gen(B3K, main + sus))
    Pm = {P.name: P for P in data}; out = []
    for tr, k in ((main, "N3"), (sus, "SUS"), (b3, "B3")):
        for t in tr:
            r0 = abs(t["entry"] - t["sl"])
            out.append(dict(t0=t["t"], t1=t["t_exit"], r=t["R"], w=1.0, strat=k, pair=t["pair"], e=t["entry"], d=int(t["side"]),
                            r0=r0, sp=Pm[t["pair"]].spread / r0 if r0 > 0 else 0.0))
    return sorted(out, key=lambda x: x["t1"])


def pembuat_jalur(data):
    Pm = {P.name: P for P in data}
    def jalur(x):
        P = Pm[x["pair"]]; i0 = np.searchsorted(P.t, x["t0"], "right"); i1 = np.searchsorted(P.t, x["t1"])
        s = slice(i0, max(i1, i0)); return P.t[s], P.o[s], P.h[s], P.l[s], P.c[s]
    return jalur


def lapis(trades, jalur, b=None, k=0.1, p=None, f=0.0):
    out = []
    for x in trades:
        if x.get("e") is None or not x.get("r0"):
            out.append(x); continue
        T, O, H, L, C = jalur(x)
        if len(T) == 0:
            out.append(x); continue
        e, d, r0 = x["e"], x["d"], x["r0"]; biaya = x.get("sp", 0.0) + SLIP
        fav = (H - e) / r0 if d == 1 else (e - L) / r0
        adv = (L - e) / r0 if d == 1 else (e - H) / r0
        opn = (O - e) * d / r0
        r_part, sisa, t_out, j_out = 0.0, 1.0, None, None
        r_rest = x["r"]
        if b is not None:
            reach = np.flatnonzero(fav >= b)
            if len(reach) and reach[0] + 1 < len(T):
                for j in range(reach[0] + 1, len(T)):
                    if opn[j] <= k: r_rest, t_out, j_out = max(opn[j], -1.0) - biaya, int(T[j]), j; break
                    if adv[j] <= k: r_rest, t_out, j_out = k - biaya, int(T[j]), j; break
        # PERBAIKAN 3 Des 2026: parsial hanya bila tersentuh SEBELUM keluar kunci (candle keluar = ambigu, tidak dihitung)
        if p is not None and f > 0 and np.any(fav[:(j_out if j_out is not None else len(T) - 1)] >= p):
            r_part, sisa = f * (p - biaya), 1.0 - f
        y = dict(x, r=r_part + sisa * r_rest)
        if t_out is not None: y["t1"] = max(t_out + 1, x["t0"] + 1)
        out.append(y)
    return sorted(out, key=lambda z: z["t1"])


# ---------------- grid TERDAFTAR SEBELUM melihat hasil (3 Des 2026) ----------------
KUNCI = [(None, None), (0.5, 0.05), (0.5, 0.2), (0.75, 0.05), (0.75, 0.2), (0.75, 0.4), (1.0, 0.2), (1.0, 0.4), (1.25, 0.4)]
PARSIAL = [(None, 0.0), (0.5, 0.33), (0.5, 0.5), (0.75, 0.5), (1.0, 0.33), (1.0, 0.5), (1.5, 0.5)]
JEDA = [None, 3, 4, 5, 6]
RNG5 = [False, True]          # SUSULAN dilewati bila rng5 > kuantil 80% WF (F008 terbaik 27 Nov)
MONPF = [False, True]         # monitor PF per pair 365 h < 1,0 -> 0 (F001)
# WF-2 (didaftarkan SETELAH melihat WF-1: pilihan WF-1 gagal T8 karena monitor w0 & jeda membuang trade):
# monitor juga w0,5 (frekuensi tetap) dan T8 (>= 3 trade/mgg di jendela pilih) jadi SYARAT KERAS seleksi.
WF2 = "--wf2" in sys.argv
if WF2: MONPF = [False, True, 0.5]


def varian(base, jalur, FE=None):
    """Generator (nama, trades) seluruh grid terdaftar."""
    import keluarga_usulan as KU
    lap = {}
    for (b, k), (p, f) in itertools.product(KUNCI, PARSIAL):
        lap[(b, k, p, f)] = base if (b is None and p is None) else lapis(base, jalur, b, k, p, f)
    filt = {}
    for rg in RNG5:
        if rg:
            keep = {(x["pair"], x["t0"], x["strat"]) for x in KU._wf(base, FE, ("SUS",), "rng5", 0.8, 0.0, "atas", None)}
            filt[rg] = keep
    for (b, k, p, f), rg, mp, jd in itertools.product(lap, RNG5, MONPF, JEDA):
        tr = lap[(b, k, p, f)]
        if rg: tr = [x for x in tr if (x["pair"], x["t0"], x["strat"]) in filt[True]]
        if mp: tr = inti.monitor_pf(tr, 365, 1.0, 0.0 if mp is True else mp, 20, "pair")
        if jd: tr = inti.jeda_beruntun(tr, jd)
        yield f"b{b} k{k} p{p} f{f} rng5{int(rg)} monPF{0 if not mp else ('w0' if mp is True else f'w{mp}')} jeda{jd}", tr


def tahun(t): return inti.tahun(t)


def skor(tr, y0, y1, stres):
    """Skor seleksi terdaftar: (-tahun minus, jumlah target lolos, -runtun, rasio R/thn:DD) di jendela pilih, r - stres."""
    s = inti.nilai([dict(x, r=x["r"] - stres) for x in tr], FL.RISK_PCT, f"{y0}-01-01", f"{y1 + 1}-01-01", 3.0)
    if s is None: return (-99, 0, -99, 0)
    k = (-len(s["minus"]), s["n_lolos"], -s["beruntun"], s["rasio"])
    return ((int(s["mgg"] >= 3.0),) + k) if WF2 else k


JENDELA = ((2018, 2019, 2020), (2020, 2021, 2022), (2022, 2023, 2024), (2024, 2025, 2026))   # pilih 2015..a1, uji b0..b1


if __name__ == "__main__":
    import fx as BANK, keluarga_usulan as KU, signifikansi as SG
    t_ = time.time()
    data = BANK.muat(None)[0]; M = BANK.Mesin(data)
    base = mentah(data); cek = M.tiga()
    print("cek reproduksi juara:", len(base), len(cek), round(sum(x["r"] for x in base), 2), round(sum(x["r"] for x in cek), 2))
    jalur = pembuat_jalur(data); FE = KU._fitur(M)
    V = dict(varian(base, jalur, FE)); print(len(V), "varian", f"{time.time() - t_:.0f} dtk", flush=True)
    ST = BANK.STRES; R = FL.RISK_PCT

    def ring(nm, tr, a=None, b=None, stres=0.0):
        s = inti.nilai([dict(x, r=x["r"] - stres) for x in tr], R, a, b, 3.0)
        return (f"{nm:<58} n{s['n']} WR {s['wr']*100:.0f}% PF {s['pf']:.2f} %/thn {s['persen']:+.1f} DD {s['dd']:.1f}% runtun {s['beruntun']} "
                f"mgg {s['mgg']:.1f} minus {s['minus']} lolos {s['n_lolos']}/7 thn {s['thn']}")

    print("\n== juara (live) ==")
    print(ring("juara semua", base, "2015-06-01")); print(ring("juara OOS 2023+", base, "2023-01-01"))
    print(ring("juara semua stres", base, "2015-06-01", None, ST))
    # 15 teratas data penuh (INFORMASI saja; bukan dasar pilihan)
    top = sorted(V, key=lambda n: skor(V[n], 2015, 2026, ST), reverse=True)[:15]
    print("\n== 15 teratas data penuh (skor stres; info, BUKAN pilihan) ==")
    for n in top: print(ring(n, V[n], "2015-06-01"), "| stres", skor(V[n], 2015, 2026, ST))
    print("\n== walk-forward berjangkar ==")
    uji, uj, pilih = [], [], []
    for a1, b0, b1 in JENDELA:
        best = max(V, key=lambda n: skor(V[n], 2015, a1, ST)); pilih.append(best)
        print(f"pilih 2015-{a1}: {best} skor {tuple(round(v, 2) for v in skor(V[best], 2015, a1, ST))} | juara {tuple(round(v, 2) for v in skor(base, 2015, a1, ST))}")
        print("   uji", ring(best, V[best], f"{b0}-01-01", f"{b1 + 1}-01-01"))
        print("   jr ", ring("juara", base, f"{b0}-01-01", f"{b1 + 1}-01-01"))
        uji += [x for x in V[best] if b0 <= tahun(x["t0"]) <= b1]; uj += [x for x in base if b0 <= tahun(x["t0"]) <= b1]
    print("\nSTITCH uji 2019-2026:"); print(ring("WF penantang", uji)); print(ring("juara", uj))
    print(ring("WF penantang stres", uji, None, None, ST)); print(ring("juara stres", uj, None, None, ST))
    t19 = calendar.timegm((2019, 1, 1, 0, 0, 0)); t23 = calendar.timegm((2023, 1, 1, 0, 0, 0))
    for nm, mul, s in (("2019+", t19, 0.0), ("2019+ stres", t19, ST), ("2023+", t23, 0.0), ("2023+ stres", t23, ST)):
        g = SG.banding([(x["t1"], x["r"] - s) for x in uj], [(x["t1"], x["r"] - s) for x in uji], mul, None)
        print(f"P_rasio {nm}: {g['P_rasio_lebih_baik']} P_R {g['P_R_lebih_baik']} pen {g['penantang']} jr {g['juara']}")
    akhir = pilih[-1]; print("\nPILIHAN TERAKHIR (<=2024) di data penuh:", akhir)
    print(ring("semua", V[akhir], "2015-06-01")); print(ring("OOS 2023+", V[akhir], "2023-01-01"))
    print(ring("semua stres", V[akhir], "2015-06-01", None, ST)); print(ring("OOS stres", V[akhir], "2023-01-01", None, ST))
    print(f"selesai {time.time() - t_:.0f} dtk")
