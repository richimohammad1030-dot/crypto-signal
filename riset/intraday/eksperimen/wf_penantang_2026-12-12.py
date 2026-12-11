"""WF penantang saringan malam 12 Des 2026 (alarm PENANTANG SIAP: 19 varian IM013/IM014 P_rasio sampel penuh >= 0,90).

PRA-DAFTAR (ditulis sebelum run):
- P sampel-penuh saringan malam = pasca-hoc (varian terbaik dari ratusan acak, dilihat termasuk OOS) -> bukan bukti.
- Uji wajib = walk-forward berlabuh, aturan pilih SAMA dengan 5 Des: skor = (-tahun minus, %/thn / DD) di 2020-03..Y;
  pilih <=2021 -> uji 2022-23, <=2023 -> uji 2024-25, <=2025 -> uji 2026. Pembanding = versi milestone (juara v3 + I-51).
- Ruang: (a) IM013 (SNR acuan keluar) 4 benih x 40, (b) IM014 (SNR konteks rezim) 4 benih x 60, (c) gabungan a+b.
  Tambahan sebagai kontrol: varian persis yang ditandai siap (bila muncul di ruang acak) dilaporkan apa adanya, TIDAK dipakai memilih.
- Gerbang: P_rasio WF >= 0,90 DAN stres -0,03R/trade P_rasio >= 0,90 (ATURAN G). Tidak memenuhi = GAGAL, gerbang tidak dilonggarkan.
- IM014 'searah 1,5' = risiko 1,5x pada trade A searah -> juga dilaporkan per-trade R/risiko (rasio R/DD tetap dihitung pada bobot itu).
python3 riset/intraday/eksperimen/wf_penantang_2026-12-12.py . /tmp/data
"""
import sys, os, importlib.util, datetime as dt, time
REPO = sys.argv[1]; sys.path.insert(0, os.path.join(REPO, "riset", "massal")); sys.path.insert(0, os.path.join(REPO, "riset")); sys.path.insert(0, REPO)
import intraday as B, inti, numpy as np, signifikansi as SG
sp = importlib.util.spec_from_file_location("u", os.path.join(REPO, "riset/intraday/massal/keluarga_usulan.py")); U = importlib.util.module_from_spec(sp); sp.loader.exec_module(U)
t_0 = time.time()
M = B.Mesin(*B.muat(sys.argv[2]))
tr = U._trade_lengkap(M); rv = U._rev_i51(M, tr); base = sorted(U._ke_inti(tr, lambda o: 1.0) + rv, key=lambda x: x["t1"])
V13, V14 = {}, {}
for b in (2026121201, 7, 11, 23):
    M.benih = b
    for nm, t in U.IM014_ACAK_snr_rezim(M, n=60): V14[nm] = t
print("IM014", len(V14), f"{time.time()-t_0:.0f}s", flush=True)
for b in (2026121201, 7, 11, 23):
    M.benih = b
    for nm, t in U.IM013_ACAK_snr_keluar(M, n=40): V13[nm] = t
print("IM013", len(V13), f"{time.time()-t_0:.0f}s", flush=True)
ts = lambda y: int(dt.datetime(y, 1, 1, tzinfo=dt.timezone.utc).timestamp())

def skor(t, a, b, stres=0.0):
    tt = [dict(x, r=x["r"] - stres) for x in t]; h = inti.nilai(tt, B.RISIKO, a, b, B.MINGGU_MIN)
    return (-len(h["minus"]), h["persen"] / h["dd"]) if h else (-99, 0)

def ring(u):
    r = np.array([x[1] for x in u]); yrs = sorted({dt.datetime.utcfromtimestamp(x[0]).year for x in u})
    per = {y: round(sum(x[1] for x in u if dt.datetime.utcfromtimestamp(x[0]).year == y), 1) for y in yrs}
    eq = np.cumsum(r); dd = float(np.max(np.maximum.accumulate(eq) - eq)); return per, round(dd, 1), round(float(r.sum()), 1)

def wf(V, label):
    for stres in (0.0, 0.03):
        uji_j, uji_p, pilih = [], [], []
        for y_sel, (y0, y1) in ((2021, (2022, 2024)), (2023, (2024, 2026)), (2025, (2026, 2028))):
            best = max(V, key=lambda n: skor(V[n], "2020-03-01", f"{y_sel+1}-01-01", stres)); pilih.append(best)
            f = lambda t: [(int(x["t1"]), float(x["r"]) - stres) for x in t if ts(y0) <= x["t1"] < ts(y1)]
            uji_j += f(base); uji_p += f(V[best])
        p = SG.banding(uji_j, uji_p, sims=3000)
        print(f"[{label}] stres {stres}: pilihan {pilih}")
        print("   milestone", ring(uji_j), "\n   pilihan  ", ring(uji_p), "\n   P", {k: round(v, 3) for k, v in p.items() if k.startswith("P_")}, flush=True)

wf(V13, "IM013"); wf(V14, "IM014"); wf({**V13, **V14}, "IM013+IM014")
# kontrol: varian siap (pasca-hoc) yang kebetulan ada di ruang acak -> apa adanya 2022-26 (bukan bukti)
for nm in ("IM014 ACAK snr-rezim hari pad0 A lawan1 searah1.5 +I51", "IM013 ACAK snr-keluar A dua n3 u60 bNone k0.2 pNone buf0.25 +I51"):
    V = V14 if nm.startswith("IM014") else V13
    if nm in V:
        f = lambda t: [(int(x["t1"]), float(x["r"])) for x in t if x["t1"] >= ts(2022)]
        p = SG.banding(f(base), f(V[nm]), sims=3000)
        print("[kontrol pasca-hoc]", nm, ring(f(V[nm])), {k: round(v, 3) for k, v in p.items() if k.startswith("P_")})
print(f"selesai {time.time()-t_0:.0f}s")
