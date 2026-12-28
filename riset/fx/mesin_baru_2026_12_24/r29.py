"""R29 gabungan delapan sinyal lambat -> trade harian 07:00-23:00 WIB. Aturan: PRADAFTAR_R29.md. python r29.py [--uji]"""
import sys, importlib; ARG = sys.argv[1:]; sys.argv = sys.argv[:1]; from alat import *; from r11 import pf
KEL = dict(r10="A10/5", r12="A utama", r17="B utama", r18="A utama", r21="A utama", r22="A 12bln", r25="A 13mgg", r26="A tingkat")
def posisi(a, b):
    """trade tiap keluarga pada varian utamanya; mulai 90 hari sebelum a supaya posisi lama ikut terbaca"""
    O = {}
    for m, v in KEL.items():
        M = importlib.import_module(m); k = dict(C=M.cot()) if m == "r12" else {}
        if m == "r17": M.gabung = lambda L: L                                                         # keranjang yuan: pakai posisi per pasangan, bukan rata-ratanya
        T = M.dagang(*M.VAR[v], a=a - 90 * HARI, b=b, **k); T = [z for g in T for z in (g if isinstance(g, list) else [g])]
        O[m] = [(z["t0"], z["t1"], z["p"], z["d"]) for z in T]
    return O
def pasang(b, s): return (b + s, 1) if b + s in SEMUA else (s + b, -1)
def skor(O, ts):
    S = dict.fromkeys(MU, 0.); n = 0
    for L in O.values():
        q = [(p, d) for t0, t1, p, d in L if t0 <= ts < t1]; n += bool(q)
        for p, d in q: S[p[:3]] += d / len(q); S[p[3:]] -= d / len(q)
    return S, n
def dagang(O, a, b, jam=16, empat=False, amb=0.):
    T = []
    for w in pd.bdate_range(pd.to_datetime(a, unit="s"), pd.to_datetime(b, unit="s") - pd.Timedelta(days=1)):
        ts = int(w.timestamp()); S, n = skor(O, ts); x = sorted(MU, key=lambda c: (-S[c], c))
        for i, j in ((0, 7), (1, 6)) + (((0, 6), (1, 7)) if empat else ()):
            if S[x[i]] - S[x[j]] <= 0 or S[x[i]] - S[x[j]] < amb: continue
            p, d = pasang(x[i], x[j]); e = ts + jam * 3600 + (2 * HARI if jam == 24 and w.weekday() == 4 else 0)
            q = trade(P(p), ts, d, P(p).D.atr0.get(ts // HARI, np.nan), e)
            if q: T.append(dict(q, s="R29"))
    return T
VAR = {"V1 utama": dict(), "V2 24 jam": dict(jam=24), "V3 empat": dict(empat=True), "V4 selisih>=1": dict(amb=1.)}
if __name__ == "__main__":
    a, b = UJI if "--uji" in ARG else PILIH; O = posisi(a, b); print({k: len(v) for k, v in O.items()})
    for nm, v in VAR.items():
        if "--uji" in ARG and nm != "V1 utama": continue
        T = dagang(O, a, b, **v); lapor(nm, T, "--uji" in ARG); print(f"    PF {pf(T):.3f} stres {pf(T, 'rs'):.3f} avg stres {np.mean([y['rs'] for y in T]):+.3f} kotor {np.mean([y['r'] + y['b'] for y in T]):+.3f} · {len(T) / ((b - a) / 31557600):.0f}/thn")
