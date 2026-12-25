import sys, time, types, json, calendar, os
import gold_bot as baru, gold_lama as lama
U=lambda *a: calendar.timegm(a+(0,0)); asli=time.time
c=json.load(open('gold_cache.json')); asli23=c[str(U(2026,12,23,0)//86400)]
def jam(g, palsu):
    off=palsu-asli(); g.time=types.SimpleNamespace(**{**vars(time),'time':lambda: asli()+off})
def siapkan(): json.dump({k:v for k,v in c.items() if int(k)*86400<U(2026,12,23,0)}, open('gold_cache.json','w'))
def ambil(g, palsu):
    siapkan(); jam(g,palsu); t=asli(); rows,info=g.fetch_xau(); return asli()-t, {r[0]:r for r in rows}, info
json.dump({},open('gold_jam.json','w')); R={}
for h in (8,10,12,16):
    d,r,i=ambil(baru,U(2026,12,23,h)+300); R[h]=r
    print(f'BARU jam {h:02d}:05 UTC: {d:.0f} dtk · candle 23 Des {sum(k>=U(2026,12,23,0) for k in r)}/{h} · cadangan {i["cadangan"]} · tersimpan {len(json.load(open("gold_jam.json")))}',flush=True)
A={r[0]:[round(v+baru.EXNESS_OFF,3) for v in r[1:]] for r in asli23}
b=[max(abs(x-y) for x,y in zip(R[16][k][1:],A[k])) for k in A if k in R[16]]
print('selisih terbesar tick vs berkas harian yang dipakai bot:',max(b),'USD dari',len(b),'candle')
if 'lama' in sys.argv:
    d,r,i=ambil(lama,U(2026,12,23,16)+300); s=[k for k in r if k in R[16]]
    print(f'LAMA jam 16:05: {d:.0f} dtk · cadangan {i["cadangan"]} · candle sama {sum(r[k]==R[16][k] for k in s)}/{len(s)} · jumlah {len(r)} vs {len(R[16])}',flush=True)
import io, contextlib
asl=[k for k in A if k in R[16] and R[16][k][1:]==A[k]]; print('candle identik dengan berkas harian:',len(asl),'dari 16')
