"""Kontrol IM014 (12 Des 2026): apakah keunggulan 'A searah x1,5' datang dari SNR, atau sekadar risiko modul A dinaikkan?
Pembanding: A x1,5 SEMUA (tanpa SNR) dan A x1,25. Periode uji 2022-26 apa adanya (bukan WF; kontrol saja).
python3 riset/intraday/eksperimen/kontrol_a15_2026-12-12.py . /tmp/data"""
import sys, os, importlib.util, datetime as dt
REPO = sys.argv[1]; sys.path.insert(0, os.path.join(REPO, "riset", "massal")); sys.path.insert(0, os.path.join(REPO, "riset")); sys.path.insert(0, REPO)
import intraday as B, inti, numpy as np, signifikansi as SG
sp = importlib.util.spec_from_file_location("u", os.path.join(REPO, "riset/intraday/massal/keluarga_usulan.py")); U = importlib.util.module_from_spec(sp); sp.loader.exec_module(U)
M = B.Mesin(*B.muat(sys.argv[2])); tr = U._trade_lengkap(M); rv = U._rev_i51(M, tr)
mk = lambda f: sorted(U._ke_inti(tr, f) + rv, key=lambda x: x["t1"])
base = mk(lambda o: 1.0); t0 = int(dt.datetime(2022, 1, 1, tzinfo=dt.timezone.utc).timestamp())
Z = {id(o): U._rezim_snr(M, o, "hari", 0, 0.0) for o in tr}
V = {"A x1,5 semua": mk(lambda o: 1.5 if o["m"] == "A" else 1.0), "A x1,25 semua": mk(lambda o: 1.25 if o["m"] == "A" else 1.0),
     "IM014 hari pad0 A lawan1 searah1,5": mk(lambda o: (1.5 if Z[id(o)] == o["d"] else 1.0) if o["m"] == "A" else 1.0)}
na = sum(1 for o in tr if o["m"] == "A"); ns = sum(1 for o in tr if o["m"] == "A" and Z[id(o)] == o["d"]); print(f"trade A {na}, searah rezim hari {ns}")
f = lambda t, s=0.0: [(int(x["t1"]), float(x["r"]) - s) for x in t if x["t1"] >= t0]
for s in (0.0, 0.03):
    for nm, t in V.items():
        p = SG.banding(f(base, s), f(t, s), sims=3000); h = inti.nilai([dict(x, r=x["r"] - s) for x in t], B.RISIKO, "2022-01-01", None, B.MINGGU_MIN)
        print(f"stres {s} {nm}: %/thn {h['persen']:.1f} DD {h['dd']:.1f} minus {h['minus']} P {({k: round(v, 3) for k, v in p.items() if k.startswith('P_')})}")
    h = inti.nilai([dict(x, r=x["r"] - s) for x in base], B.RISIKO, "2022-01-01", None, B.MINGGU_MIN); print(f"stres {s} milestone: %/thn {h['persen']:.1f} DD {h['dd']:.1f}")
# A vs searah: R/trade
for lab, g in (("A searah", [o for o in tr if o["m"] == "A" and Z[id(o)] == o["d"]]), ("A lain", [o for o in tr if o["m"] == "A" and Z[id(o)] != o["d"]])):
    r = np.array([o["R"] for o in g]); print(lab, len(g), f"{r.mean():+.3f}")
