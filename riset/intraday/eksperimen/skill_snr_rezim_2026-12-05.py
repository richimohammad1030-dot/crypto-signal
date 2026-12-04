import sys, os, importlib.util, datetime as dt, json
REPO=sys.argv[1]; sys.path.insert(0, os.path.join(REPO,"riset","massal")); sys.path.insert(0, os.path.join(REPO,"riset")); sys.path.insert(0, REPO)
import intraday as B, inti, numpy as np, signifikansi as SG
sp=importlib.util.spec_from_file_location("u", os.path.join(REPO,"riset/intraday/massal/keluarga_usulan.py")); U=importlib.util.module_from_spec(sp); sp.loader.exec_module(U)
M=B.Mesin(*B.muat(sys.argv[2]))
tr=U._trade_lengkap(M); rv=U._rev_i51(M,tr); base=sorted(U._ke_inti(tr,lambda o:1.0)+rv,key=lambda x:x["t1"])
V={"MILESTONE":base}
for b in (2026120503, 7, 11, 23):
    M.benih=b
    for nm,t in U.IM014_ACAK_snr_rezim(M,n=60): V[nm]=t
print("varian", len(V))
ts=lambda y: int(dt.datetime(y,1,1,tzinfo=dt.timezone.utc).timestamp())
def skor(t, a, b, stres=0.0):
    tt=[dict(x,r=x["r"]-stres) for x in t]; h=inti.nilai(tt,B.RISIKO,a,b,B.MINGGU_MIN)
    return (-len(h["minus"]), h["persen"]/h["dd"]) if h else (-99,0)
for stres in (0.0, 0.03):
    uji_j, uji_p, pilih = [], [], []
    for y_sel, (y0, y1) in ((2021,(2022,2024)), (2023,(2024,2026)), (2025,(2026,2028))):
        best=max(V, key=lambda n: skor(V[n], "2020-03-01", f"{y_sel+1}-01-01", stres)); pilih.append(best)
        f=lambda t: [(int(x["t1"]), float(x["r"])-stres) for x in t if ts(y0) <= x["t1"] < ts(y1)]
        uji_j += f(base); uji_p += f(V[best])
    p=SG.banding(uji_j, uji_p, sims=3000)
    def ring(u):
        r=np.array([x[1] for x in u]); yrs=sorted({dt.datetime.utcfromtimestamp(x[0]).year for x in u})
        per={y: round(sum(x[1] for x in u if dt.datetime.utcfromtimestamp(x[0]).year==y),1) for y in yrs}
        eq=np.cumsum(r); dd=float(np.max(np.maximum.accumulate(eq)-eq)); return per, round(dd,1), round(float(r.sum()),1)
    print(f"stres {stres}: pilihan {pilih}")
    print("  milestone", ring(uji_j), " pilihan", ring(uji_p), " P_rasio", round(p["P_rasio_lebih_baik"],3), {k: round(v,3) for k,v in p.items() if k.startswith("P_")})
