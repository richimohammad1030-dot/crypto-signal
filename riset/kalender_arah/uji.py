"""Seberapa sering arah "di atas perkiraan = mata uang menguat" benar? (1 Jan 2027)
Bahan: ekonomi_okt_des_2026.json.gz (susunan alat/kalender_ekonomi.py), forex_major/data_m5 (sampai 20 Nov 2026), dan klines Binance EURUSDT, PAXGUSDT (emas), BTCUSDT (sampai 31 Des 2026).
Satu pengamatan = satu waktu rilis; waktu rilis dengan kejutan berlawanan arah dihitung terpisah (campuran). Pakai: python uji.py FOLDER_KLINES"""
import bisect, collections as c, gzip, json, math, os, sys
A = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../.."); E = json.load(gzip.open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "ekonomi_okt_des_2026.json.gz"))); H = {}
for p in ("EURUSD", "GBPUSD", "USDJPY", "AUDUSD"): H[p] = [(x[0], x[1]) for x in json.load(gzip.open(f"{A}/forex_major/data_m5/{p}_m5_2026.json.gz"))]
for p in ("EURUSDT", "PAXGUSDT", "BTCUSDT"): H[p] = [tuple(x) for x in json.load(open(f"{sys.argv[1]}/{p}.json"))]
akhir = H["EURUSD"][-1][0]; H["EURUSD"] += [x for x in H["EURUSDT"] if x[0] > akhir]; T = {p: [x[0] for x in v] for p, v in H.items()}
def h(p, t): i = bisect.bisect_left(T[p], t); return H[p][i][1] if i < len(T[p]) and T[p][i] - t <= 900 else None
def w(a, n): p, z = a / n, 1.96; q = 1 + z * z / n; m, s = (p + z * z / 2 / n) / q, z * math.sqrt(p * (1 - p) / n + z * z / 4 / n / n) / q; return f"{m - s:.0%}-{m + s:.0%}"
PS = {"USD": ("EURUSD", -1), "EUR": ("EURUSD", 1), "GBP": ("GBPUSD", 1), "JPY": ("USDJPY", -1), "AUD": ("AUDUSD", 1)}
def uji(judul, dampak, pasang, men, banding=5):
    G = c.defaultdict(list)
    for x in E["a"]:
        arah = E["j"][x[1]][2]
        if x[3] != dampak or not arah or x[4] is None or x[banding] is None or x[2] not in pasang or not x[8]: continue
        s = (x[4] > x[banding]) - (x[4] < x[banding])
        if banding == 6 : s = (x[5] > x[6]) - (x[5] < x[6]) if x[5] is not None else 0          # arah tersirat dari perkiraan dibanding sebelumnya
        if s: G[(x[0], x[2])].append(s * arah)
    n = ok = mix = 0; g = []
    for (t, mu), v in G.items():
        p, s = pasang[mu]; a, b = h(p, t), h(p, t + men * 60)
        if not a or not b or a == b: continue
        if len(set(v)) > 1: mix += 1; continue
        n += 1; r = s * v[0] * (b / a - 1); ok += r > 0; g.append(r * 1e4)
    print(f"{judul:34} dampak {dampak} {men:3} mnt: {ok}/{n} = {ok / n:.0%} ({w(ok, n)}), rata-rata {sum(g) / n:+.1f} bps, |gerak| {sum(map(abs, g)) / n:.1f}, campuran {mix}" if n else f"{judul} kosong")
for d in (3, 2, 1):
    for men in (15, 60, 240): uji("mata uang", d, PS, men)
for d in (3, 2):
    uji("emas, data USD", d, {"USD": ("PAXGUSDT", -1)}, 60); uji("bitcoin, data USD", d, {"USD": ("BTCUSDT", -1)}, 60); uji("USD saja", d, {"USD": PS["USD"]}, 60)
    uji("perkiraan dibanding sebelumnya", d, PS, 60, 6)
# besar gerak satu jam sesudah rilis USD berdampak tinggi, dibanding jam yang sama pada hari kerja lain tanpa rilis tinggi atau sedang
import datetime as dt
tinggi = {x[0] for x in E["a"] if x[3] == 3 and x[2] == "USD" and x[8] and E["j"][x[1]][1] != "pidato"}; semua = {x[0] for x in E["a"] if x[3] >= 2 and x[2] == "USD"}
for p, nm in (("EURUSD", "EUR/USD"), ("PAXGUSDT", "emas"), ("BTCUSDT", "Bitcoin")):
    g = lambda t: abs(h(p, t + 3600) / h(p, t) - 1) * 100 if h(p, t) and h(p, t + 3600) else None
    a = [g(t) for t in sorted(tinggi) if g(t) is not None]; jam = {t % 86400 for t in tinggi if g(t) is not None}; hari = {t // 86400 for t in tinggi}
    b = [g(d * 86400 + j) for d in range(min(hari), max(hari) + 1) if dt.date(1970, 1, 1).toordinal() + d and (d + 3) % 7 < 5 for j in jam if not any(abs(d * 86400 + j - s) < 3600 for s in semua) and g(d * 86400 + j) is not None]
    md = lambda v: sorted(v)[len(v) // 2]; print(f"{nm}: sesudah rilis tinggi rata-rata {sum(a) / len(a):.2f}% median {md(a):.2f}% (n {len(a)}); jam biasa {sum(b) / len(b):.2f}% median {md(b):.2f}% (n {len(b)})")
