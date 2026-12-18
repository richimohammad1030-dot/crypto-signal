"""#135 (19 Des 2026 dini hari, sesi direktur). Fokus T9 XAU (P_rasio >= 0,90 vs juara), di atas versi terbaik #133c
(push_2026_12_18_c.py: #130 + monitor T2 #131 + risiko ex-ante DD latih -> 15%, batas 0,8%). Pemilik 18 Des: uji maju #133c TIDAK
dipersingkat, jadi T9 2026 hanya lewat P_rasio.
Pra-registrasi (ditetapkan sebelum dijalankan):
 #135a DIAGNOSA KEBUTUHAN (bukan klaim): tambah sleeve sintetis harian tak berkorelasi (hari kerja 2015-2026, normal iid,
       vol harian = 0,5 x vol harian #133c) dengan Sharpe tahunan S {0,5 1,0 1,5 2,0}, 3 benih -> P_rasio vs juara.
       Menjawab: seberapa kuat sumber edge baru yang dibutuhkan agar T9 lolos.
 #135b REM DD: di atas #133c, sebelum tiap entri hitung DD ekuitas (jumlah r x 0,5% trade yang sudah tutup, setelah rem) dari puncak;
       bila DD >= 7,5% (setengah target DD 15%) -> risiko trade itu x0,5. Satu aturan, tanpa parameter lain. Normal dan stres
       masing-masing dengan ekuitasnya sendiri. Klaim hanya dari deret WF 2015+ normal + stres + P_rasio vs juara."""
import sys, os, heapq, importlib.util as iu, numpy as np
REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path[:0] = [f"{REPO}/riset", f"{REPO}/riset/massal", f"{REPO}/riset/xau/eksperimen", f"{REPO}/riset/xau/massal"]
import xau as B, inti, signifikansi as S
s = iu.spec_from_file_location("c", os.path.join(REPO, "riset/xau/eksperimen/push_2026_12_18_c.py"))
C = iu.module_from_spec(s); s.loader.exec_module(C)
yr, terapkan, KUNCI, mon, skala = C.yr, C.terapkan, C.KUNCI, C.mon, C.skala
STRES, N, MMAX, T = C.STRES, 8, C.MMAX, 15.0


def rem(tr, batas=7.5, f=0.5):
    out, tunda, eq, puncak = [], [], 0.0, 0.0
    for x in sorted(tr, key=lambda x: x["t0"]):
        while tunda and tunda[0][0] <= x["t0"]:
            _, p = heapq.heappop(tunda); eq += p; puncak = max(puncak, eq)
        k = f if puncak - eq >= batas else 1.0
        y = dict(x, r=x["r"] * k, w=x["w"] * k, _rem=k); out.append(y); heapq.heappush(tunda, (x["t1"], y["r"] * 0.5))
    return out


def main():
    M = B.Mesin(*B.muat(None)); j = B.ke_inti(M.trades())
    s = iu.spec_from_file_location("w", os.path.join(REPO, "riset/xau/eksperimen/edge_baru_wf_2026-12-03d.py"))
    W = iu.module_from_spec(s); s.loader.exec_module(W)
    import itertools
    E, MD = W.LP.Eng(M.D, M.A, M.F), W.E2.Modul2(M.D, M.A)
    idt = MD.jalan([v for v in W.E2.SEMUA if W.E2.nama(v) == "ID"][0])
    basis = {}
    for rez, mo in itertools.product(((1, 1), (1, 0)), (None, 0.5, 1.0)):
        tr = W.gabung(E, [(idt, mo)] if mo else [], rez, None)
        basis[f"rez{rez} ID{mo}"] = [dict(t0=x["t0"], t1=x["t1"], r=x["r"], w=x["w"], strat=x.get("strat")) for x in tr]
    kn = {(b, g): terapkan(tr, *g) for b, tr in basis.items() for g in KUNCI}
    ks = {(b, g): terapkan(tr, *g, s=STRES) for b, tr in basis.items() for g in KUNCI}
    wn, ws, mY = [], [], {}
    for Y in range(2015, 2027):
        best = None
        for kk, tr in ks.items():
            sn = inti.nilai(tr, 0.5, f"{Y-N}-01-01", f"{Y}-01-01", 3, Y - N)
            if sn is None: continue
            k = (-sn["n_lolos"], len(sn["minus"]), -sn["rasio"])
            if best is None or k < best[0]: best = (k, kk)
        kk = best[1]
        mY[Y] = min(MMAX, T / max(inti.nilai(mon(ks[kk]), 0.5, f"{Y-N}-01-01", f"{Y}-01-01", 3, Y - N)["dd"], 1e-6))
        wn += [x for x in kn[kk] if yr(x["t0"]) == Y]; ws += [x for x in ks[kk] if yr(x["t0"]) == Y]
    a, b_ = skala(mon(wn), mY), skala(mon(ws), mY)
    pj = lambda tr: [(int(x["t1"]), float(x["r"])) for x in tr]
    a15 = int(inti.ts("2015-01-01")); j15 = pj([x for x in j if x["t0"] >= a15])
    j15s = pj([dict(x, r=x["r"] - STRES) for x in j if x["t0"] >= a15])
    nilai = lambda tr: inti.nilai(tr, 0.5, "2015-01-01", None, 3, 2015)
    f = lambda s: (f"minus {s['minus']} PF {s['pf']:.2f} WR {s['wr']:.0%} {s['persen']:+.1f}%/thn DD {s['dd']:.1f}% "
                   f"runtun {s['beruntun']} mgg {s['mgg']:.1f} lolos {s['n_lolos']}/7")
    Pn = S.banding(j15, pj(a), a15, sims=3000)
    print("#133c (reproduksi) |", f(nilai(a)), f"| P {Pn['P_rasio_lebih_baik']:.3f} rasio juara {Pn['juara']['rasio']} vs {Pn['penantang']['rasio']}")
    print("   stres |", f(nilai(b_)))
    # #135a
    d0 = a15 // 86400; nd = int(max(x["t1"] for x in a)) // 86400 - d0 + 1
    dd = S._daily(pj(a), d0, nd); hk = [i for i in range(nd) if ((i + d0 + 4) % 7) < 5]
    sig = 0.5 * dd[hk].std()
    sh = dd[hk].mean() / dd[hk].std() * np.sqrt(252)
    print(f"#135a Sharpe harian #133c ~ {sh:.2f}; vol sleeve = 0,5x")
    for Sx in (0.5, 1.0, 1.5, 2.0):
        Ps = []
        for seed in (1, 2, 3):
            rg = np.random.default_rng(seed); z = rg.normal(Sx * sig / np.sqrt(252), sig, len(hk))
            sl = [((d0 + i) * 86400 + 43200, float(v)) for i, v in zip(hk, z)]
            Ps.append(S.banding(j15, pj(a) + sl, a15, sims=2000)["P_rasio_lebih_baik"])
        print(f"   sleeve Sharpe {Sx}: P_rasio {np.round(Ps, 3).tolist()} rata {np.mean(Ps):.3f}")
    # #135b
    an, bs = rem(a), rem(b_)
    P = S.banding(j15, pj(an), a15, sims=3000); Pss = S.banding(j15s, pj(bs), a15, sims=3000)["P_rasio_lebih_baik"]
    sa, sb = nilai(an), nilai(bs)
    print("#135b rem DD 7,5% | normal", f(sa), f"| P {P['P_rasio_lebih_baik']:.3f} rasio {P['penantang']['rasio']} | dipotong {sum(1 for x in an if x['_rem'] < 1)}/{len(an)}")
    print("    thn", {k: round(float(v), 1) for k, v in sa["thn"].items()})
    print("    STRES", f(sb), f"| P stres vs juara stres {Pss:.3f}")
    print("    stres thn", {k: round(float(v), 1) for k, v in sb["thn"].items()})


if __name__ == "__main__":
    main()
