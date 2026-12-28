from peta_intraday import *
import bisect,re
src=open('/home/claude/crypto-signal/riset/intraday/bayangan.py').read()
P=dict(B.PARAM);bi=B;M15=M;now=2_000_000_000
exec(src[src.index('def rev_i51'):src.index('I51 = [')]);exec(src[src.index('MED_CR ='):src.index('SZ_J = [')])
P=dict(B.PARAM)
def versi(cap=3,rk=99,sz=True,bs=1.0,hemat=0.0,Aw=1.0):
    o=[x for x in O if sb.COINS.index(x['c'])<rk];_,t=B.portfolio(o,sb.COINS,cap,3);L=[]
    for x in t+rev_i51(t):
        m=x.get('m','R');cr=x['cr'] if m=='R' else cr_juara(x);w=w_sz(cr) if sz else 1.0
        if m=='B' and x['d']==-1: w*=bs
        r=x['R']+(hemat*cr if x.get('why')!='TP' else 0)
        L.append((x['t_exit'],r,w))
    return sorted(L)
def lap(nm,L):
    s=nm.ljust(34)
    for a,b in((T('2020-03-01'),T('2022-01-01')),(T('2022-01-01'),T('2024-01-01')),(T('2024-01-01'),AK),(T('2022-01-01'),AK)):
        r=np.array([q*w for t,q,w in L if a<=t<b]);e=np.cumprod(1+r/100);dd=(1-e/np.maximum.accumulate(np.maximum(e,1))).max()*100;c=mx=0
        for v in r: c=c+1 if v<0 else 0;mx=max(mx,c)
        s+=f"| PF {r[r>0].sum()/-r[r<=0].sum():.2f} WR {(r>0).mean()*100:.0f} {r.sum()/((b-a)/31557600):+.0f}%/th DD {dd:.0f} rt {mx} "
    print(s)
O=jalan()[0]
lap('v3 polos',versi(sz=False));lap('LIVE (I51+SZ)',versi());lap('+ koin <=25',versi(rk=25));lap('+ B-short 0,5x',versi(bs=.5));lap('+ keluar limit (hemat 50% biaya)',versi(hemat=.5));lap('gabung 3',versi(rk=25,bs=.5,hemat=.5))
lap('koin <=25, slot 2',versi(cap=2,rk=25))
