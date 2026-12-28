import sys,collections;R='/home/claude/crypto-signal/riset';sys.path[:0]=[R,R+'/..',R+'/massal']
import numpy as np,pandas as pd,backtest_intraday as B,signal_bot as sb,time
H1,M=B.load('/home/claude/data',sb.COINS);T=lambda s:int(pd.Timestamp(s).timestamp());AK=T('2026-12-27')
def st(L,a,b):
    r=np.array([o['R'] for o in L if a<=o['t']<b]);
    if len(r)<10: return f"n{len(r):4d}"
    return f"n{len(r):4d} PF {r[r>0].sum()/-r[r<=0].sum():.2f} WR {np.mean(r>0)*100:.0f} avg {r.mean():+.3f} R/th {r.sum()/((b-a)/31557600):+.0f}"
def hari(L,a,b,k='t_fill'):
    s={(o[k]+25200)//86400 for o in L if a<=o[k]<b};return len(s)/((b-a)/86400)*100
P2=[(T('2022-01-01'),T('2024-01-01')),(T('2024-01-01'),AK),(T('2026-01-01'),AK)]
def jalan(**u):
    P=dict(B.PARAM,**u);o=B.orders(H1,M,P);return (o,)+B.portfolio(o,sb.COINS,P['CAP'],P['PEND'])
if __name__=='__main__':
    o,s,t=jalan();btc=B.btc_regime_fn(H1)
    for a,b in P2:
        print(pd.to_datetime(a,unit='s').date(),'SEMUA',st(t,a,b),'hari terisi %.0f%% terkirim %.0f%%'%(hari(t,a,b),hari(s,a,b,'t')))
        for nm,f in (('A',lambda x:x['m']=='A'),('B long',lambda x:x['m']=='B' and x['d']==1),('B short',lambda x:x['m']=='B' and x['d']==-1),('isi 00-08',lambda x:(x['t_fill']+25200)%86400<8*3600),('isi 08-16',lambda x:8*3600<=(x['t_fill']+25200)%86400<16*3600),('isi 16-24',lambda x:(x['t_fill']+25200)%86400>=16*3600),('Sab-Min',lambda x:((x['t_fill']+25200)//86400+3)%7>=5),('koin 1-10',lambda x:sb.COINS.index(x['c'])<10),('koin 11-25',lambda x:10<=sb.COINS.index(x['c'])<25),('koin 26+',lambda x:sb.COINS.index(x['c'])>=25)): print('   ',nm.ljust(10),st([x for x in t if f(x)],a,b))
        D=range((a+25200)//86400+1,(b+25200)//86400);F={(x['t_fill']+25200)//86400 for x in t};S={(x['t']+25200)//86400 for x in s};c=collections.Counter()
        for d in D:
            if d in F: continue
            g=btc(d*86400);c[('ada order, tak terisi' if d in S else 'tanpa order')+{1:' BTC naik',-1:' BTC turun',0:' BTC netral'}[g]]+=1
        n=len(D);print('    hari kosong:',{k:f'{v/n*100:.0f}%' for k,v in c.most_common()})
