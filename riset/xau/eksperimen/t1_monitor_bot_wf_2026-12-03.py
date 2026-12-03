"""#108 T1 2018/2021 di atas LIVE v2 (+ opsi kunci #107): monitor PF TINGKAT BOT (bukan per strategi, yang sudah ada di v2).
Pra-registrasi (sebelum melihat hasil): bobot trade non-REV x w bila PF bersih semua trade bot yang SUDAH TUTUP dalam `hari`
terakhir < ambang (min 20); REV ikut faktor induknya (w=0 -> induk & revenge hilang).
GRID: hari {90,180,365} x ambang {0,9 1,0 1,1} x w {0, 0,5} + tanpa monitor, x kunci {None, 1,5/0,1, 1,5/0,25} = 57 varian.
Skor & jendela WF sama dengan t7_keluar_wf_2026-12-03.py (risiko pilih 0,8)."""
import bisect, calendar, itertools, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path[:0] = [HERE, os.path.join(REPO, "riset", "massal"), os.path.join(REPO, "riset")]
import xau as B, inti, signifikansi as SG, t7_keluar_xau as TK
import importlib.util as _iu; _s = _iu.spec_from_file_location("wf107", os.path.join(HERE, "t7_keluar_wf_2026-12-03.py")); _w = _iu.module_from_spec(_s); _s.loader.exec_module(_w); skor, potong, ringkas, JEN = _w.skor, _w.potong, _w.ringkas, _w.JEN  # skor, potong, ringkas, JEN  # noqa (lihat bawah: impor via importlib)


def monitor_bot(tr, hari, amb, w, nmin=20):
    tutup = sorted(tr, key=lambda x: x["t1"]); t1s = [x["t1"] for x in tutup]
    pos = np.cumsum([max(x["r"], 0) for x in tutup]); neg = np.cumsum([max(-x["r"], 0) for x in tutup])
    fak = {}; out = []
    for x in sorted(tr, key=lambda x: x["t0"]):
        if x.get("induk") is not None:
            kf = fak.get(x["induk"], 1.0)
        else:
            j = bisect.bisect_left(t1s, x["t0"]); i = bisect.bisect_left(t1s, x["t0"] - hari * 86400); kf = 1.0
            if j - i >= nmin:
                p = pos[j - 1] - (pos[i - 1] if i else 0); q = neg[j - 1] - (neg[i - 1] if i else 0)
                if q > 0 and p / q < amb: kf = w
            fak[x["_id"]] = kf
        if kf > 0: out.append(dict(x, r=x["r"] * kf, w=x["w"] * kf))
    return sorted(out, key=lambda x: x["t1"])


if __name__ == "__main__":
    D, A, F = B.muat(sys.argv[1] if len(sys.argv) > 1 else None); L = TK.Lapis(D, A, F)
    V = {}
    for kn in ((None, None), (1.5, 0.1), (1.5, 0.25)):
        base = L.jalan(kn[0], kn[1] if kn[0] else 0.1)
        V[(kn, None)] = base
        for h, a, w in itertools.product((90, 180, 365), (0.9, 1.0, 1.1), (0.0, 0.5)):
            V[(kn, (h, a, w))] = monitor_bot(base, h, a, w)
    J = V[((None, None), None)]; uji, uj = [], []
    for a1, b0, b1 in JEN:
        best = max(V, key=lambda g: skor(V[g], a1))
        print(f"pilih <= {a1}: {best} skor {tuple(round(v, 3) for v in skor(V[best], a1))} | juara {tuple(round(v, 3) for v in skor(J, a1))}")
        uji += potong(V[best], b0, b1); uj += potong(J, b0, b1)
    for r in (0.5, 0.8):
        print(f"WF 2018-26 @{r}: pen {ringkas(inti.nilai(uji, r, t1_mulai=2015, minggu_min=3))}\n              juara {ringkas(inti.nilai(uj, r, t1_mulai=2015, minggu_min=3))}")
    t18 = calendar.timegm((2018, 1, 1, 0, 0, 0))
    g = SG.banding([(int(x["t1"]), x["r"]) for x in uj], [(int(x["t1"]), x["r"]) for x in uji], t18, None)
    print("P_rasio", g["P_rasio_lebih_baik"], g["penantang"], g["juara"])
    for k_ in sorted(V, key=lambda g: skor(V[g], 2026), reverse=True)[:5]:
        s = inti.nilai(V[k_], 0.5, "2005-01-01", None, 3, 2015); print("info penuh:", k_, ringkas(s))
