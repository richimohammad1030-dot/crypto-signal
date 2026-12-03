import sys, json, itertools, numpy as np, pandas as pd
sys.path[:0]=['riset/massal','riset','.']
import inti, crypto as B, t7_overlay as T7
df=pd.read_csv('/tmp/data/pit_k2_trades.csv')
K={}
def jalur(x):
    c=x['koin']
    if c not in K:
        a=np.array(json.load(open(f'/tmp/data/klines/{c}.json')),float); K[c]=a
    a=K[c]; T=a[:,0].astype(np.int64); i0=np.searchsorted(T,x['t0']); i1=np.searchsorted(T,x['t1'])
    s=slice(i0,max(i1,i0+1)); return T[s],a[s,1],a[s,2],a[s,3],a[s,4]
base=sorted([dict(t0=int(r.t_fill)//(1000 if r.t_fill>1e11 else 1),t1=int(r.t_exit)//(1000 if r.t_exit>1e11 else 1),r=float(r.R_REAL),w=1.0,
  strat="BUY" if r.d==1 else "SELL",koin=r.coin,e=float(r.e),d=int(r.d),r0=float(r.r0)) for r in df.itertuples()],key=lambda x:x['t1'])
(a_is,b_is),(a_o,b_o)=B.PERIODE
def row(nm,tr):
    s=inti.nilai(tr,B.RISIKO,a_is,None,0); o=inti.nilai(tr,B.RISIKO,a_o,b_o,0)
    return (s['beruntun'],nm,f"{nm:<26} SEMUA WR {s['wr']*100:.0f}% PF {s['pf']:.2f} %/thn {s['persen']:.0f} DD {s['dd']:.1f}% runtun {s['beruntun']} minus {s['minus']} | OOS WR {o['wr']*100:.0f}% %/thn {o['persen']:.0f} DD {o['dd']:.1f}% runtun {o['beruntun']}")

import calendar, signifikansi as SG, time
yr=lambda t: time.gmtime(t).tm_year
V={"off":base}
for b,k,p,f,jd in itertools.product((None,0.2,0.25,0.3,0.4,0.5,0.75),(0.05,0.1,0.2),(None,0.5,1.0),(0.0,0.33,0.5),(None,2,3)):
    if (p is None)!=(f==0.0): continue
    if b is None and k!=0.05: continue
    tr=base if (b is None and p is None) else T7.lapis(base,jalur,b,k,p,f)
    if jd: tr=inti.jeda_beruntun(tr,jd)
    if b is None and p is None and not jd: continue
    V[f"b{b} k{k} p{p} f{f} jeda{jd}"]=tr
print(len(V),"varian",flush=True)
def sk(tr,y0,y1):
    s=[x for x in tr if y0<=yr(x['t1'])<=y1]
    if len(s)<20: return (-99,)
    th={}
    for x in s: th[yr(x['t1'])]=th.get(yr(x['t1']),0)+x['r']
    r=np.array([x['r'] for x in sorted(s,key=lambda x:x['t1'])]); eq=np.cumsum(r); dd=float(np.max(np.maximum.accumulate(np.concatenate([[0],eq]))[1:]-eq))
    run=cur=0
    for v in r: cur=cur+1 if v<0 else 0; run=max(run,cur)
    lol=int(run<=10)+int((r>0).mean()>=0.40)+int(dd*B.RISIKO<=20)
    return (-sum(v<0 for v in th.values()), lol, -run, r.sum()/(y1-y0+1)/max(dd,1))
JEN=((2019,2021,2022,2023),(2019,2023,2024,2025),(2019,2025,2026,2026))
J0=sorted([dict(t0=int(r.t_fill)//(1000 if r.t_fill>1e11 else 1),t1=int(r.t_exit)//(1000 if r.t_exit>1e11 else 1),r=float(r.R_REAL)) for r in pd.read_csv('/tmp/data/pit_juara_trades.csv').itertuples()],key=lambda x:x['t1'])
uji=[];uj=[]
for a0,a1,b0,b1 in JEN:
    best=max(V,key=lambda n: sk(V[n],a0,a1)); print(f"pilih {a0}-{a1}: {best} skor {sk(V[best],a0,a1)} | off {sk(base,a0,a1)}")
    uji+=[x for x in V[best] if b0<=yr(x['t1'])<=b1]; uj+=[x for x in J0 if b0<=yr(x['t1'])<=b1]
print(row("WF penantang 2022-26",uji)[2]); print(row("juara 2022-26",uj)[2])
t22=calendar.timegm((2022,1,1,0,0,0))
g=SG.banding([(x['t1'],x['r']) for x in uj],[(x['t1'],x['r']) for x in uji],t22,None)
gs=SG.banding([(x['t1'],x['r']-0.03) for x in uj],[(x['t1'],x['r']-0.03) for x in uji],t22,None)
print("P_rasio",g['P_rasio_lebih_baik'],"P_R",g['P_R_lebih_baik'],g['penantang'],g['juara'],"| stres",gs['P_rasio_lebih_baik'])
print(row("WF stitched lengkap",uji)[2])
import json as _j

fx_=T7.lapis(base,jalur,0.2,0.2,1.0,0.5); fx_=inti.jeda_beruntun(fx_,3)
print(row("K2 + b0.2 k0.2 p1 f0.5 jeda3 (semua)",fx_)[2])
print(row("K2 saja",base)[2])
