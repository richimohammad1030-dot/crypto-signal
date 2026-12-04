"""CAPEX 4 Des 2026 (sore) · FX · TANGGA RISIKO YTD. Pra-daftar: capex_2026-12-04_pradaftar.md (ditulis sebelum dijalankan).
Mesin dasar = #27 KOREKSI (b0,75/k0,4 + parsial 50% @1,5R + rng5 SUSULAN q80 WF + monitor PF pair w0,5).
Tangga: pengali risiko per trade dari P&L YTD trade yang sudah tutup sebelum entry (tanpa look-ahead).
Jalankan: nice -n 10 python riset/fx/eksperimen/tangga_ytd_fx_2026-12-04.py"""
import os, sys, time, heapq, itertools, calendar, json
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import t7_keluar_fx as T          # memasang sys.path repo
import inti, fx_live as FL

ST3, ST5 = 0.03, 0.05
GRID = list(itertools.product((0.4, 0.6), (2.0, 4.0), (3.0, 5.0), ("bay", "nyata")))
JENDELA = T.JENDELA


def thn(t): return time.gmtime(int(t)).tm_year


def tangga(trades, mulai, b, f, ukur, turun=0.25):
    """Pengali per trade ditentukan saat entry t0 dari trade yang t1 < t0 dalam tahun kalender yang sama."""
    xs = sorted(trades, key=lambda x: x["t0"]); buka = []; out = []
    th, Y, penuh, jatuh = None, 0.0, False, False
    for x in xs:
        while buka and buka[0][0] < x["t0"]:
            t1, _, rr = heapq.heappop(buka)
            if thn(t1) == th: Y += rr
        if thn(x["t0"]) != th:
            th, Y, penuh, jatuh = thn(x["t0"]), 0.0, False, False
        if jatuh and Y >= -f / 2: jatuh = False
        if Y <= -f: jatuh = True; penuh = False
        if Y >= b: penuh = True
        m = turun if jatuh else (1.0 if penuh else mulai)
        y = dict(x, r=x["r"] * m, w=x.get("w", 1.0) * m, m=m); out.append(y)
        heapq.heappush(buka, (x["t1"], id(y), x["r"] if ukur == "bay" else y["r"]))
    return sorted(out, key=lambda z: z["t1"])


def stres(tr, s): return [dict(x, r=x["r"] - s * x.get("m", 1.0)) for x in tr]


def nil(tr, a=None, b_=None, s=0.0): return inti.nilai(stres(tr, s), FL.RISK_PCT, a, b_, 3.0)


def skor(tr, y0, y1):
    s = nil(tr, f"{y0}-01-01", f"{y1 + 1}-01-01", ST3)
    if s is None: return (0, -99, 0, -99, 0)
    return (int(s["mgg"] >= 3.0), -len(s["minus"]), s["n_lolos"], -s["beruntun"], s["rasio"])


def ring(nm, tr, a=None, b_=None, s=0.0):
    z = nil(tr, a, b_, s)
    return (f"{nm:<34} n{z['n']} WR {z['wr']*100:.0f}% PF {z['pf']:.2f} %/thn {z['persen']:+.1f} DD {z['dd']:.1f}% runtun {z['beruntun']} "
            f"mgg {z['mgg']:.2f} minus {z['minus']} lolos {z['n_lolos']}/7 thn {{{', '.join(f'{k}: {float(v):+.1f}' for k, v in z['thn'].items())}}}"), z


if __name__ == "__main__":
    import fx as BANK, keluarga_usulan as KU, signifikansi as SG
    t_ = time.time()
    data = BANK.muat(None)[0]; M = BANK.Mesin(data)
    base = T.mentah(data); jalur = T.pembuat_jalur(data); FE = KU._fitur(M)
    print("cek juara:", len(base), round(sum(x["r"] for x in base), 2))
    lap = T.lapis(base, jalur, 0.75, 0.4, 1.5, 0.5)
    keep = {(x["pair"], x["t0"], x["strat"]) for x in KU._wf(base, FE, ("SUS",), "rng5", 0.8, 0.0, "atas", None)}
    dasar = inti.monitor_pf([x for x in lap if (x["pair"], x["t0"], x["strat"]) in keep], 365, 1.0, 0.5, 20, "pair")
    for x in dasar: x["m"] = 1.0
    V = {"DASAR (tanpa tangga)": dasar}
    for mu, b, f, uk in GRID: V[f"tangga m{mu} b{b:g} f{f:g} {uk}"] = tangga(dasar, mu, b, f, uk)
    print(len(V), "pilihan", f"{time.time() - t_:.0f} dtk", flush=True)

    print("\n== data penuh (nominal | stres 0,03 | stres 0,05) ==")
    for n, tr in V.items():
        for s in (0.0, ST3, ST5): print(ring(f"{n} s{s}", tr, "2015-06-01", None, s)[0])
    print("\n== juara live ==")
    for s in (0.0, ST3): print(ring(f"juara s{s}", base, "2015-06-01", None, s)[0])

    print("\n== WF berjangkar (skor stres 0,03, T8 keras) ==")
    uji, uj, pilih = [], [], []
    for a1, b0, b1 in JENDELA:
        best = max(V, key=lambda n: skor(V[n], 2015, a1)); pilih.append(best)
        print(f"pilih 2015-{a1}: {best} skor {tuple(round(v, 2) for v in skor(V[best], 2015, a1))} | dasar {tuple(round(v, 2) for v in skor(dasar, 2015, a1))}")
        print("   uji", ring(best, V[best], f"{b0}-01-01", f"{b1 + 1}-01-01")[0])
        uji += [x for x in V[best] if b0 <= thn(x["t0"]) <= b1]; uj += [x for x in base if b0 <= thn(x["t0"]) <= b1]
    hasil = {}
    print("\nSTITCH uji 2019-2026:")
    for nm, tr, s in (("WF tangga", uji, 0.0), ("WF tangga stres0.03", uji, ST3), ("WF tangga stres0.05", uji, ST5),
                      ("juara", uj, 0.0), ("juara stres0.03", uj, ST3)):
        line, z = ring(nm, tr, None, None, s); print(line); hasil[nm] = {k: z[k] for k in ("n", "wr", "pf", "persen", "dd", "beruntun", "mgg", "minus", "n_lolos")}
    t19 = calendar.timegm((2019, 1, 1, 0, 0, 0)); t23 = calendar.timegm((2023, 1, 1, 0, 0, 0))
    for nm, mul, s in (("2019+", t19, 0.0), ("2019+ stres", t19, ST3), ("2023+", t23, 0.0), ("2023+ stres", t23, ST3)):
        g = SG.banding([(x["t1"], x["r"] - s) for x in uj], [(x["t1"], x["r"] - s * x.get("m", 1.0)) for x in uji], mul, None)
        print(f"P_rasio {nm}: {g['P_rasio_lebih_baik']} P_R {g['P_R_lebih_baik']}"); hasil[f"P {nm}"] = g["P_rasio_lebih_baik"]
    akhir = pilih[-1]; print("\nPILIHAN TERAKHIR (<=2024) di data penuh / OOS:", akhir)
    for a, s in (("2015-06-01", 0.0), ("2015-06-01", ST3), ("2023-01-01", 0.0), ("2023-01-01", ST3)):
        print(ring(f"{a} s{s}", V[akhir], a, None, s)[0])
    # distribusi pengali (info)
    for n in pilih:
        ms = [x["m"] for x in V[n]]; print(f"pengali {n}: rata {sum(ms)/len(ms):.2f}")
    json.dump(dict(pilih=pilih, hasil=hasil), open(os.path.join(HERE, "hasil_tangga_ytd_fx_2026-12-04.json"), "w"), default=str, indent=1)
    print(f"selesai {time.time() - t_:.0f} dtk")
