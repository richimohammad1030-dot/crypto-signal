import re,sys,time,os,urllib.request,urllib.parse,zipfile,io
B="https://www.histdata.com/download-free-forex-historical-data/?/ascii/1-minute-bar-quotes/"
UA={"User-Agent":"Mozilla/5.0"}
def one(p,y,m=None):
    fn=f"hd/{p}_{y}{'' if m is None else f'{m:02d}'}.csv"
    if os.path.exists(fn): return "ada"
    u=f"{B}{p.lower()}/{y}"+("" if m is None else f"/{m}")
    h=urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=60).read().decode("utf8","ignore")
    g=lambda k: re.search(rf'id="{k}" value="([^"]*)"',h)
    if not g("tk") or not g("tk").group(1): return "kosong"
    d={k:g(k).group(1) for k in("tk","date","datemonth","platform","timeframe","fxpair")}
    r=urllib.request.urlopen(urllib.request.Request("https://www.histdata.com/get.php",data=urllib.parse.urlencode(d).encode(),headers={**UA,"Referer":u}),timeout=180).read()
    z=zipfile.ZipFile(io.BytesIO(r)); n=[x for x in z.namelist() if x.endswith(".csv")][0]
    open(fn,"wb").write(z.read(n)); return len(r)
for p in sys.argv[1].split(","):
    for y in range(int(sys.argv[2]),2027):
        for m in ([None] if y<2026 else range(1,13)):
            for t in range(3):
                try: print(p,y,m,one(p,y,m),flush=True); break
                except Exception as e: print(p,y,m,"ERR",str(e)[:80],flush=True); time.sleep(3)
            time.sleep(.4)
