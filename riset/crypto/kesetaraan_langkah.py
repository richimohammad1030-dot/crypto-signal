"""Kesetaraan bot swing LIVE vs mesin, langkah demi langkah (22 Des 2026, indikator Q4 no. 4).
Tiap run live menyimpan state.json ke git. Untuk tiap langkah: ambil state live SEBELUMNYA, jalankan signal_bot.Engine s.d. candle yang sama dengan
candle & funding Hyperliquid final, lalu bandingkan order, posisi, dan trade tutup dengan state live SESUDAHNYA. Tidak terpengaruh jalur slot
(replay dari 2019 di sebab_sl.py selalu mengisi 10 slot dengan koin lain, sehingga "live tanpa pasangan" di sana BUKAN bug).
Hasil disimpan di riset/crypto/kesetaraan_langkah.json: langkah yang sudah dicek tidak diulang. Selisih yang sudah dijelaskan = DIKETAHUI.
Pemakaian: python riset/crypto/kesetaraan_langkah.py <repo> <data_dir> [sejak YYYY-MM-DD | hari=3]"""
import bisect, copy, datetime as dt, json, os, subprocess, sys, time, urllib.request
REPO, DATA = os.path.abspath(sys.argv[1]), sys.argv[2]; A3 = sys.argv[3] if len(sys.argv) > 3 else "3"
sys.path.insert(0, REPO); import signal_bot as sb
W = dt.timezone(dt.timedelta(hours=7)); f = lambda t: dt.datetime.fromtimestamp(t, W).strftime("%a %d %b %H:%M")
MULAI = dt.datetime.strptime(A3, "%Y-%m-%d").replace(tzinfo=W).timestamp() if "-" in A3 else time.time() - int(A3) * 86400
FILE = os.path.join(REPO, "riset", "crypto", "kesetaraan_langkah.json")
GANTI = dt.datetime(2026, 11, 29, 20, tzinfo=W).timestamp()        # I-45: sebelum ini jendela funding live memuat 73 nilai
DIKETAHUI = {"a933ae93": "12 Des 15:00 PUMP: permintaan funding Hyperliquid gagal di run live -> dianggap 'tidak positif' -> order dibatalkan, slot ke SKY"}
git = lambda *a: subprocess.run(["git", "-C", REPO, *a], capture_output=True, text=True).stdout


def ambil(c, a):
    out, start = [], int(a) * 1000
    for _ in range(30):
        for k in range(8):
            try:
                q = urllib.request.Request("https://api.hyperliquid.xyz/info", headers={"Content-Type": "application/json"},
                                           data=json.dumps({"type": "fundingHistory", "coin": sb.HL_NAME.get(c, c), "startTime": start}).encode())
                d = json.load(urllib.request.urlopen(q, timeout=40)); break
            except Exception as e:
                if getattr(e, "code", 0) == 500: return out
                time.sleep(4 * (k + 1))
        else: raise RuntimeError(f"funding {c} gagal")
        out += [(x["time"] // 1000, float(x["fundingRate"])) for x in d or []]
        if len(d or []) < 500: return out
        start = d[-1]["time"] + 1
    return out


H = [(l[:8], l.split()[1]) for l in git("log", "--format=%H %ct", "--reverse", f"--since={int(MULAI - 6 * 3600)}", "--", "state.json").splitlines()]
baca = lambda h: json.loads(git("show", f"{h}:state.json"))
catat = json.load(open(FILE)) if os.path.exists(FILE) else {}
D, HL = {}, {}
for c in sb.COINS:
    p = f"{DATA}/klines/{c}.json"; r = {x[0]: x[:5] for x in (json.load(open(p)) if os.path.exists(p) else [])}
    for x in sb.http_json(f"https://data-api.binance.vision/api/v3/klines?symbol={c}USDT&interval=1h&limit=1000"):
        if x[6] < time.time() * 1000: r[x[0] // 1000] = [x[0] // 1000] + [float(v) for v in x[1:5]]
        else: r.pop(x[0] // 1000, None)
    if len(r) > sb.K + 50: D[c] = sb.prep([r[t] for t in sorted(r)])
    m = dict(ambil(c, MULAI - 4 * 86400)); k = sorted(m); HL[c] = (k, [m[x] for x in k])


GAGAL = set()                        # koin yang fundingnya gagal diambil di run live langkah ini (state["fund_gagal"], sejak 22 Des 2026)


def fund(c, t):
    if c in GAGAL: return None
    ts, rs = HL[c]; a = (bisect.bisect_left if t < GANTI else bisect.bisect_right)(ts, t - 72 * 3600); b = bisect.bisect_right(ts, t)
    return sum(rs[a:b]) / (b - a) if b - a >= 24 else None


def mesin(q, t):                      # sejak 1 Jan 2027 bot live memakai mesin K4 (swing_k4.py)
    import versi_2027 as V, swing_k4
    return swing_k4.EngineK4(q, fund, lambda *a, **k: None, V.MULAI) if V.swing_k4(t + 3600) else sb.Engine(q, fund, lambda *a, **k: None)


def inti(s, n0):
    b = lambda v: [round(x, 8) if isinstance(x, float) else x for x in v]
    o = {c: (b(v["pend"][:3]) if v.get("pend") else None, b(v["pos"][:4]) if v.get("pos") else None) for c, v in s["coins"].items() if v.get("pend") or v.get("pos")}
    for x in s.get("hist", [])[n0:]: o[f"TUTUP {x[0]}"] = (x[1], int(x[2]), int(x[3]), round(x[6], 3))
    return o


prev = hp = None; n = baru = 0; beda = []; trade = 0
for h, _ in H:
    try: s = baca(h)
    except Exception: continue
    if prev and s["last_ts"] > prev["last_ts"]:
        n += 1
        if h not in catat:
            baru += 1; GAGAL.clear(); GAGAL.update(s.get("fund_gagal", [])); q = copy.deepcopy(prev); n0 = len(q.get("hist", []))
            lihat = {c: {k: v[:bisect.bisect_right(d["T"], s["last_ts"])] for k, v in d.items()} for c, d in D.items()}
            mesin(q, s["last_ts"]).run(lihat, q["last_ts"]); X, Y = inti(s, n0), inti(q, n0)
            catat[h] = dict(t=s["last_ts"], tutup=len(s.get("hist", [])) - n0, beda={c: [X.get(c), Y.get(c)] for c in sorted(set(X) | set(Y)) if X.get(c) != Y.get(c)})
    prev = s
json.dump(catat, open(FILE, "w"), indent=0)
B = {h: v for h, v in catat.items() if v["beda"]}
print(f"KESETARAAN LANGKAH: {len(catat)} langkah live dicek sejak {f(min(v['t'] for v in catat.values())) if catat else '-'} · trade tutup {sum(v['tutup'] for v in catat.values())} · "
      f"beda {sum(h[:8] not in DIKETAHUI for h in B)} · diketahui {sum(h[:8] in DIKETAHUI for h in B)} (run ini: {baru} langkah baru dari {n})")
for h, v in B.items(): print(("  DIKETAHUI " + DIKETAHUI[h[:8]]) if h[:8] in DIKETAHUI else f"  BEDA {h} {f(v['t'] + 3600)} [live, mesin] {json.dumps(v['beda'])[:400]}")
