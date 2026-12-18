"""PUSH 18 Des 2026 — cache WF LINTAS F012 0,5 + F026 0,5 (reproduksi persis wf_lintas_fx_2026-12-09.py, wa=0,5).
Menyimpan per jendela: trade ansambel F012-top10 & F026-top5 (data PENUH 2015-2026, supaya aturan lapisan bisa dipilih di IS
jendela itu), plus trade dasar. Keluaran: /tmp/fxpush/lintas.pkl (bukan file repo)."""
import os, sys, time, pickle
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import t7_keluar_fx as T
W = __import__("wf_ansambel_fx_2026-12-06")
A = __import__("wf_f026_fx_2026-12-09")
if __name__ == "__main__":
    import fx as BANK, keluarga_usulan as KU
    t_ = time.time(); data = BANK.muat(None)[0]; M = BANK.Mesin(data); base = T.mentah(data)
    VA, VB = {}, {}
    for bn in (2026120600, 2026120800): M.benih = bn; VA.update(dict(KU.F012_ACAK(M, 250)))
    for bn in A.BENIH: M.benih = bn; VB.update(dict(KU.F026_ACAK_ansambel(M, 40)))
    SA = {n: [W.skor(VA[n], 2015, a1) for a1, _, _ in W.JENDELA] for n in VA}
    SB = {n: [W.skor(VB[n], 2015, a1) for a1, _, _ in W.JENDELA] for n in VB}
    pil, nama, ukuran = [], [], {}
    for w, (a1, b0, b1) in enumerate(W.JENDELA):
        ua = sorted([n for n in VA if SA[n][w] is not None], key=lambda n: SA[n][w], reverse=True)[:10]
        ub = sorted([n for n in VB if SB[n][w] is not None], key=lambda n: SB[n][w], reverse=True)[:5]
        pil.append((W.ansambel(VA, ua), W.ansambel(VB, ub))); nama.append((ua, ub))
        for V, nm, dst in ((VA, ua, "A"), (VB, ub, "B")):     # ukuran efektif ansambel per trade (rata-rata w) untuk lapisan kunci
            sz = {}
            for n in nm:
                for x in V[n]:
                    k_ = (x["pair"], x["t0"], x["strat"]); sz[k_] = sz.get(k_, 0.0) + float(x.get("w", 1.0)) / len(nm)
            ukuran.setdefault(w, {})[dst] = sz
    os.makedirs("/tmp/fxpush", exist_ok=True)
    pickle.dump(dict(pil=pil, nama=nama, base=base, ukuran=ukuran, jendela=W.JENDELA), open("/tmp/fxpush/lintas.pkl", "wb"))
    print(nama[0][0][:3], nama[0][1][:2]); print(f"selesai {time.time()-t_:.0f} dtk")
