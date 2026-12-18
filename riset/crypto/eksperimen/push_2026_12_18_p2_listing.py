"""Putaran 2 · tanggal listing pair USDT di Binance spot (BUKAN candle pertama data riset yang mulai 2019-10).
Sumber 1: data-api.binance.vision /api/v3/klines startTime=0 interval 1d limit 1 (pair aktif) → candle pertama sejak pair dibuka.
Sumber 2 (pair delisting): arsip data.binance.vision data/spot/monthly/klines/<SYM>USDT/1d/ → zip bulan paling awal → baris pertama.
Argumen: <folder data> <keluaran json>"""
import io, json, os, re, sys, zipfile, urllib.request
from concurrent.futures import ThreadPoolExecutor
DATA, OUT = sys.argv[1:3]
coins = sorted(f[:-5] for f in os.listdir(f"{DATA}/klines") if f.endswith(".json"))
get = lambda u: urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "riset"}), timeout=30).read()
def satu(c):
    s = c + "USDT"
    try:
        r = json.loads(get(f"https://data-api.binance.vision/api/v3/klines?symbol={s}&interval=1d&startTime=0&limit=1"))
        if isinstance(r, list) and r: return c, int(r[0][0]) // 1000, "api"
    except Exception: pass
    try:
        x = get(f"https://s3-ap-northeast-1.amazonaws.com/data.binance.vision?delimiter=/&prefix=data/spot/monthly/klines/{s}/1d/").decode()
        ks = sorted(k for k in re.findall(r"<Key>([^<]+\.zip)</Key>", x))
        if ks:
            z = zipfile.ZipFile(io.BytesIO(get("https://data.binance.vision/" + ks[0])))
            t = int(z.read(z.namelist()[0]).decode().split(",")[0])
            return c, (t // 1000000 if t > 1e14 else t // 1000), "arsip"
    except Exception as e: return c, None, f"gagal {e}"
    return c, None, "tidak ada"
with ThreadPoolExecutor(16) as ex: res = list(ex.map(satu, coins))
json.dump({c: dict(t=t, src=s) for c, t, s in res}, open(OUT, "w"), indent=0)
from collections import Counter
print(Counter(s.split()[0] for _, _, s in res)); print([c for c, t, s in res if t is None])
