"""#128 (17 Des 2026 c) KUNCI LABA TAHUN BERJALAN + RISIKO DASAR BARU (arahan pemilik 17 Des: boleh ganti risiko/strategi,
T1-T10 tetap). Post-mortem: 2018 puncak +3,5% lalu tutup -0,9%; 2021 puncak +5,0% lalu -3,8% (juara lokal, risiko 0,5%).
Aturan (tanpa lihat masa depan, reset tiap 1 Jan): risiko trade = R0 x w; w = 1 sampai laba tahun berjalan (trade yang sudah
TUTUP sebelum t0, tahun kalender t0) >= L %, lalu w = wlo sampai akhir tahun (wlo 0 = trade dilewati).
Grid pra-registrasi 36: R0 {0,5 0,75 1,0} x L {2 3 4 6} x wlo {0 0,25 0,5}.
WF anchored per tahun uji 2015-2026: pilih param pada 2005..Y-1 (kunci inti: minus, target lolos, rasio), terapkan di Y.
Pakai: python3 ytd_kunci_2026-12-17c.py  (dari repo, butuh riset/data)."""
import sys, os, datetime as dt, itertools
REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path[:0] = [f"{REPO}/riset", f"{REPO}/riset/massal", f"{REPO}/riset/xau/eksperimen", f"{REPO}/riset/xau/massal"]
import xau as B, inti, signifikansi as S

yr = lambda t: dt.datetime.fromtimestamp(t, dt.timezone.utc).year
GRID = list(itertools.product((0.5, 0.75, 1.0), (2, 3, 4, 6), (0.0, 0.25, 0.5)))


def terapkan(j, R0, L, wlo, s=0.0):
    """j: trade inti juara (r pada risiko 0,5). Hasil: r diskalakan ke risiko R0 x w, dinyatakan relatif risiko 0,5."""
    out = []; tutup = []  # (t1, tahun, persen)
    for x in sorted(j, key=lambda x: x["t0"]):
        y = yr(x["t0"])
        ytd = sum(p for t1, yy, p in tutup if yy == y and t1 <= x["t0"])
        w = 1.0 if ytd < L else wlo
        if w <= 0: continue
        k = R0 * w / 0.5; r = (x["r"] - s) * k
        out.append(dict(x, r=r, w=x["w"] * k)); tutup.append((x["t1"], yr(x["t1"]), r * 0.5))
    return out


def pilih(j, Y):
    best = None
    for g in GRID:
        sn = inti.nilai(terapkan(j, *g), 0.5, "2005-01-01", f"{Y}-01-01", 3, 2005)
        if sn is None: continue
        k = inti.kunci(sn)
        if best is None or k < best[0]: best = (k, g)
    return best[1]


def main():
    M = B.Mesin(*B.muat(None)); j = B.ke_inti(M.trades())
    pj = lambda tr: [(int(x["t1"]), float(x["r"])) for x in tr]
    a15 = int(inti.ts("2015-01-01"))
    f = lambda s: (f"minus {s['minus']} PF {s['pf']:.2f} WR {s['wr']:.0%} {s['persen']:+.1f}%/thn DD {s['dd']:.1f}% "
                   f"runtun {s['beruntun']} mgg {s['mgg']:.1f} lolos {s['n_lolos']}/7 thn {s['thn']}")
    sj = inti.nilai(j, 0.5, "2015-01-01", None, 3, 2015)
    print("JUARA 2015+ |", f(sj))
    print("== data penuh 2015+ (36 varian, pasca-lihat) ==")
    for g in GRID:
        tr = terapkan(j, *g); s = inti.nilai(tr, 0.5, "2015-01-01", None, 3, 2015)
        ss = inti.nilai(terapkan(j, *g, s=0.03), 0.5, "2015-01-01", None, 3, 2015)
        print(g, "|", f(s).split(" thn ")[0], "| stres minus", ss["minus"], f"{ss['persen']:+.1f}%")
    print("== WF anchored (pilih 2005..Y-1, uji Y) ==")
    wf = []
    for Y in range(2015, 2027):
        g = pilih(j, Y); tr = [x for x in terapkan(j, *g) if yr(x["t0"]) == Y]
        wf += tr; print(Y, "pilih", g, "thn %+.1f%%" % (sum(x["r"] for x in tr) * 0.5))
    s = inti.nilai(wf, 0.5, "2015-01-01", None, 3, 2015)
    print("WF 2015+ |", f(s))
    P = S.banding(pj([x for x in j if x["t0"] >= a15]), pj(wf), a15, sims=3000)["P_rasio_lebih_baik"]
    print("P_rasio WF vs juara 2015+:", round(P, 3))


if __name__ == "__main__":
    main()
