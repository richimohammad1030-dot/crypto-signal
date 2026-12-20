"""#143 (20 Des 2026 sore, sesi direktur). SL LEBAR AGAR BIAYA PER R KECIL (ide 17 Des, belum diuji): #141/#142 menunjukkan laba XAU
turun ±2,5%/thn per +0,01R biaya, dan biaya tetap 0,40 USD dibagi r0 (jarak SL). SL lebih lebar = r0 besar = biaya per R kecil,
tetapi WR/R per trade ikut berubah.
Pra-registrasi (ditetapkan sebelum dijalankan): juara LIVE v2 (Mesin.trades) dengan SL KOMBO/MR/K6 dikali f in {1,0 (juara), 1,25, 1,5};
TP dalam R tetap (MR tanpa TP, K6 'bot', susulan/revenge tidak diubah). Hipotesis utama: f = 1,5 lebih baik dari juara di
2005-2014 DAN 2015-2026 (rasio R/DD) serta di stres -0,03R. Bila ya -> jadi basis baru #133c di sesi berikut. Bukan klaim WF."""
import sys, os
REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path[:0] = [f"{REPO}/riset", f"{REPO}/riset/massal"]
import xau as B, inti, signifikansi as S
gb = B.gb
M = B.Mesin(*B.muat(None))
pj = lambda tr: [(int(x["t1"]), float(x["r"])) for x in tr]
f_ = lambda s: (f"minus {s['minus']} PF {s['pf']:.2f} WR {s['wr']:.0%} {s['persen']:+.1f}%/thn DD {s['dd']:.1f}% "
                f"runtun {s['beruntun']} mgg {s['mgg']:.1f} rasio {s['rasio']:.2f} lolos {s['n_lolos']}/7")
hasil = {}
for f in (1.0, 1.25, 1.5):
    tr = M.trades(ks=gb.KOMBO_SL_ATR * f, ms=gb.MR_SL_ATR * f, k6s=gb.SL_ATR * f) if f != 1.0 else M.trades()
    j = B.ke_inti(tr); js = [dict(x, r=x["r"] - 0.03) for x in j]
    bia = sum(B.BIAYA / x["r0"] * x["w"] for x in tr if x["w"] > 0) / max(1, sum(1 for x in tr if x["w"] > 0))
    hasil[f] = (j, js)
    print(f"SL x{f}: biaya rata {bia:.3f} R/trade")
    for a, b, lab in (("2005-01-01", "2015-01-01", "05-14"), ("2015-01-01", None, "15-26")):
        sn = inti.nilai(j, 0.5, a, b, 3, int(a[:4])); ss = inti.nilai(js, 0.5, a, b, 3, int(a[:4]))
        print(f"   {lab} normal", f_(sn)); print(f"   {lab} stres ", f_(ss))
a15 = int(inti.ts("2015-01-01")); a05 = int(inti.ts("2005-01-01"))
for f in (1.25, 1.5):
    for lab, m0, m1 in (("05-14", a05, a15), ("15-26", a15, None)):
        P = S.banding(pj(hasil[1.0][0]), pj(hasil[f][0]), m0, m1, sims=2000)["P_rasio_lebih_baik"]
        Ps = S.banding(pj(hasil[1.0][1]), pj(hasil[f][1]), m0, m1, sims=2000)["P_rasio_lebih_baik"]
        print(f"P_rasio SL x{f} vs juara {lab}: normal {P:.3f} stres {Ps:.3f}")
