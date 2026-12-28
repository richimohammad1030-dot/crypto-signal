"""Saringan awal pengisi hari kosong Intraday (5 rancangan, satu setelan masing-masing, ditulis SEBELUM dijalankan 28 Des 2026).
Dikirim 07:00 WIB hanya di hari tanpa order modul B; koin 5 teratas; limit k ATR H1, TP di open, SL 1,5 ATR, kedaluwarsa 12 jam, tutup 24 jam (sama dgn modul B).
F1 ambang volatilitas dilepas (rezim & funding tetap) | F2 BTC netral: ikut tren koin sendiri | F3 BTC turun: beli lebih dalam 2 ATR
F4 BTC turun: jual tanpa syarat funding | F5 BTC netral: beli di 1 ATR tanpa melihat tren"""
from peta_intraday import *
o,s,t=jalan();P=dict(B.PARAM);btc=B.btc_regime_fn(H1);ada={x['t'] for x in o if x['m']=='B'}
def buat(nm):
    out=[]
    for c in sb.COINS[:5]:
        D=M[c];G=H1[c];TT=D['T']
        for i in np.flatnonzero(TT%86400==0):
            ts=int(TT[i])
            if i<900 or ts<P['START'] or ts in ada: continue
            k=D['h1'].get(ts-3600)
            if k is None or k<400: continue
            a=G['A'][k];tr=int(G['reg'][k]);g=btc(ts);kk=1.0;d=0;f=(B.funding_avg72(G,int(G['T'][k])) or 0)
            if nm=='F1' and tr and tr==g and (tr>0 or f>0): d=tr
            if nm=='F2' and g==0 and tr and (tr>0 or f>0): d=tr
            if nm=='F3' and g==-1: d,kk=1,2.0
            if nm=='F4' and g==-1 and tr==-1: d=-1
            if nm=='F5' and g==0: d=1
            if not d: continue
            op=D['O'][i];lim=op-d*kk*a;r,_=B.sim(D,i,d,lim,1.5*a,lim+d*a,48,96,None,P);out.append(dict(r,t=ts,c=c,m=nm,d=d,vr=0.))
    return out
W=[(T('2020-03-01'),T('2024-01-01')),(T('2024-01-01'),AK),(T('2026-01-01'),AK)]
print('dasar',*[f"| {st(t,*w)} hari {hari(t,*w):.0f}%" for w in W])
X={}
for nm in('F1','F2','F3','F4','F5'):
    X[nm]=buat(nm);e=[x for x in X[nm] if x['filled']];print(nm,'sendiri',*[f"| {st(e,*w)} hari {hari(e,*w):.0f}%" for w in W])
for L in (['F1'],['F1','F2'],['F1','F2','F3'],['F1','F3','F5']):
    _,tt=B.portfolio(o+sum((X[k] for k in L),[]),sb.COINS,3,3);print('live +',L,*[f"| {st(tt,*w)} hari {hari(tt,*w):.0f}%" for w in W])
# koin 26+ dibuang dari modul B
q=[x for x in o if sb.COINS.index(x['c'])<25]
for cap in(3,):
    _,tt=B.portfolio(q,sb.COINS,cap,3);print('tanpa koin 26+',*[f"| {st(tt,*w)} hari {hari(tt,*w):.0f}%" for w in W+[(T('2022-01-01'),AK)]])
print('dasar 2022+',st(t,T('2022-01-01'),AK))
print('--- ukuran kecil 0,1x')
base=[(x['t_exit'],x['R'],1.) for x in t]
for L in (['F1','F2','F3'],):
    e=[x for k in L for x in X[k] if x['filled']]
    for w in W:
        r=np.array([q for a_,q,_ in base if w[0]<=a_<w[1]]);z=.1*np.array([x['R'] for x in e if w[0]<=x['t']<w[1]]);y=(w[1]-w[0])/31557600;u=np.r_[r,z];print(L,'PF',round(r[r>0].sum()/-r[r<0].sum(),2),'->',round(u[u>0].sum()/-u[u<0].sum(),2),'R/th',round(r.sum()/y,1),'->',round(u.sum()/y,1),'hari',round(hari(t+e,*w)))
