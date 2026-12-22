"""Kesetaraan bot XAU live vs mesin per langkah (22 Des 2026): state gold_state.json berurutan di git, kode bot sesuai tanggalnya, candle Dukascopy.
Dijalankan manual dari akar repo (butuh riwayat git penuh). Hasil 22 Des: riset/INDIKATOR_Q4_2026.md no. 4."""
import json,gzip,sys,subprocess,types,copy,datetime as dt,os,io,contextlib
R=os.path.abspath('.');os.chdir(R);sys.path.insert(0,R)
W=dt.timezone(dt.timedelta(hours=7));f=lambda t:dt.datetime.fromtimestamp(t,W).strftime('%a %d %b %H:%M')
g=lambda *a:subprocess.run(['git',*a],capture_output=True,text=True).stdout
X={r[0]:r[:5] for r in json.load(gzip.open('riset/data/xau_dukascopy_h1.json.gz','rt')) if not r[1]==r[2]==r[3]==r[4]}
for v in json.load(open('gold_cache.json')).values():
    for r in v: X[r[0]]=r[:5]
H=[l.split() for l in g('log','--format=%h %ct','--reverse','--','gold_state.json').splitlines()]
M={}
def mod(h):
    b=g('rev-parse',f'{h}:gold_bot.py').strip()
    if b not in M:
        m=types.ModuleType('gb'+b[:6]);m.__file__=R+'/gold_bot.py';exec(compile(g('show',f'{h}:gold_bot.py'),b[:6],'exec'),m.__dict__);M[b]=m
    return b[:6],M[b]
prev=None;n=b=0;gal={};tut=0;sama=0
for h,ct in H:
    try:s=json.loads(g('show',f'{h}:gold_state.json'))
    except Exception: continue
    if prev and s.get('last_ts',0)>prev.get('last_ts',0)>0 and s['last_ts']<=max(X):
        bl,m=mod(h);q=copy.deepcopy(prev);n0=len(q.get('hist',[]));off=getattr(m,'EXNESS_OFF',0.14)
        rows=[[r[0]]+[round(v+off,3) for v in r[1:5]] for t,r in sorted(X.items()) if s['last_ts']-70*86400<=t<=s['last_ts']]
        try:
            K=getattr(m,'GoldV2',None) or m.GoldEngine
            with contextlib.redirect_stdout(io.StringIO()): e=(K(q,lambda *a,**k:None,now=int(ct)) if 'now' in K.__init__.__code__.co_varnames else K(q,lambda *a,**k:None));e.run(rows,q['last_ts'])
        except Exception as ex: gal[bl]=repr(ex)[:120];prev=s;continue
        n+=1
        k=lambda z:[(x[1],x[2],x[3],(x[7] if len(x)>7 else '')) for x in z.get('hist',[])[n0:]];A,B=k(s),k(q);tut+=len(A)
        pos=lambda z:z.get('pos') and (z['pos'].get('d'),z['pos'].get('t0') or z['pos'].get('t'))
        dR=[abs(x[6]-y[6]) for x,y in zip(s.get('hist',[])[n0:],q.get('hist',[])[n0:])] if A==B else [9]
        if A!=B or pos(s)!=pos(q) or any(v>.1 for v in dR):
            b+=1;print(h,bl,f(prev['last_ts']+3600),'->',f(s['last_ts']+3600),'| tutup live',s.get('hist',[])[n0:],'mesin',q.get('hist',[])[n0:],'| pos',pos(s),pos(q))
    prev=s
print('langkah',n,'beda',b,'trade tutup',tut,'gagal',gal)
