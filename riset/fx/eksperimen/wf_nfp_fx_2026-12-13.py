"""FX 13 Des 2026 — ide #41 SUSULAN-NFP: SUSULAN (15:00-23:00 WIB) pada hari rilis Non-Farm Payrolls AS (Jumat pertama bulan,
19:30/20:30 WIB) melintasi rilis berita terbesar -> spread melebar & whipsaw; breakout level minggu lalu tidak bermakna di hari itu.
Pemicu: 2 SL SUSULAN live Jum 4 Des 2026 (= hari NFP; AUDUSD & USDCAD) + kategori backtest "breakout palsu".

=== PRA-REGISTRASI ===
Diagnosis (trade juara, dicetak SEKALIGUS untuk 3 periode -> jujur: periode 2019+ ikut terlihat sebelum aturan dipasang):
  SUS hari NFP R/trade <=2018 -0,19 (n 23) · 2019-22 -0,11 (n 22) · 2023+ -0,02 (n 45) vs hari lain +0,14 / +0,17 / +0,09.
ATURAN TETAP (tanpa grid): hari NFP = Jumat dengan tanggal <= 7 (kalender ex-ante; aproksimasi jadwal BLS). Trade SUS hari itu dan trade
  B3 (LANJUT) yang dibuka >= 15:00 WIB hari itu: w = 0 [TERDAFTAR]; w = 0,5 [info]. UTAMA tidak disentuh (order kedaluwarsa 14:00 WIB).
DIPASANG di atas: juara live, WF F026 ANSAMBEL5 (kolam 240, 9 Des), WF F027 ANSAMBEL5 (kolam 280, 13 Des) — seleksi jendela tidak diubah.
Gerbang & target = wf_f027_fx_2026-12-13 (evaluasi()).
Jalankan: python riset/fx/eksperimen/wf_nfp_fx_2026-12-13.py"""
import os, sys, time, calendar, json
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import t7_keluar_fx as T
import inti
W = __import__("wf_ansambel_fx_2026-12-06")
A = __import__("wf_f026_fx_2026-12-09")
Z = __import__("wf_f027_fx_2026-12-13")


def nfp(t):
    g = time.gmtime(t + 7 * 3600); return g.tm_wday == 4 and g.tm_mday <= 7


def lapis_nfp(tr, w=0.0):
    out = []
    for x in tr:
        kena = nfp(x["t0"]) and (x["strat"] == "SUS" or (x["strat"] == "B3" and time.gmtime(x["t0"] + 7 * 3600).tm_hour >= 15))
        if not kena: out.append(x)
        elif w > 0: out.append(dict(x, r=x["r"] * w))
    return out


if __name__ == "__main__":
    import fx as BANK, keluarga_usulan as KU
    t_ = time.time(); data = BANK.muat(None)[0]; M = BANK.Mesin(data); base = T.mentah(data)
    t19 = calendar.timegm((2019, 1, 1, 0, 0, 0)); t23 = calendar.timegm((2023, 1, 1, 0, 0, 0)); hasil = {}
    for w in (0.0, 0.5):
        print(W.ring(f"juara + NFP w{w} data penuh", lapis_nfp(base, w), "2015-06-01")[0])
    print(W.ring("juara data penuh", base, "2015-06-01")[0])
    V27 = {}
    for bn in Z.BENIH: M.benih = bn; V27.update(dict(KU.F027_ACAK_lintas(M, 40)))
    V26 = {}
    for bn in A.BENIH: M.benih = bn; V26.update(dict(KU.F026_ACAK_ansambel(M, 40)))
    print("kolam", len(V27), len(V26), f"{time.time()-t_:.0f} dtk", flush=True)
    P27 = Z.wf(V27, 5, "F027x"); P26 = Z.wf(V26, 5, "F026")
    for tag, pil in (("F026 ANSAMBEL5", P26), ("F027 ANSAMBEL5", P27)):
        for w, lab in ((1.0, "[dasar]"), (0.0, "[TERDAFTAR]"), (0.5, "[info]")):
            f = (lambda tr, w=w: lapis_nfp(tr, w)) if w < 1 else None
            uji, uj = Z.jahit(pil, base, f); t = f"WF {tag} + NFP w{w} {lab}"
            hasil[t] = Z.evaluasi(t, uji, uj, f(pil[-1]) if f else pil[-1], t19, t23)
    json.dump(hasil, open(os.path.join(HERE, "hasil_wf_nfp_fx_2026-12-13.json"), "w"), indent=1, default=str)
    print(f"selesai {time.time()-t_:.0f} dtk")
