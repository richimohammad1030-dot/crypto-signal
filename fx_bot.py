"""
Bot sinyal FX MAJOR (EURUSD, GBPUSD, USDJPY, AUDUSD, USDCAD, USDCHF, NZDUSD) -> Telegram, label [FX MAJOR].
3 bot saling menutup celah (pemilik, 20 Nov 2026; riset forex_major/ putaran 1-7; strategi: riset/fx/STRATEGI.md):
  UTAMA   07:00 WIB (Selasa-Jumat): breakout level minggu lalu, OCO per pair, berlaku s/d 14:00 WIB, maks 2 posisi/hari.
  SUSULAN 15:00 WIB: pasang ulang level untuk pair yang UTAMA-nya tidak terisi, berlaku s/d 23:00 WIB.
  LANJUT  setelah UTAMA/SUSULAN kena TP: market searah.
  Semua ditutup 23:00 WIB. Risiko 0,75%/posisi.
Mesin = forex_major/fx_live.py (fungsi backtest yang sama -> live identik dengan riset). Tiap run: unduh H1 Dukascopy 7 pair (+ selisih Exness EXNESS_OFF_FX),
hitung ulang hari ini dari awal, kirim kejadian yang belum pernah dikirim (kunci di fx_state.json["sent"]).
Tujuan pesan: FX_TUJUAN=kanal (bawaan workflow sejak 20 Nov 2026) -> channel XAU (state.json gold_channel_id); selain itu chat pribadi.
Bot hanya membaca data publik & mengirim pesan; tidak punya akses ke akun broker.
"""
import datetime as dt, json, os, sys, time, urllib.request
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, "forex_major"))
import fx_live as F
import backtest as B
from signal_bot import tg_send, http_json
import commands
import libur
import web     # potret sinyal ke web proyek (tidak pernah menggagalkan bot)

STATE_FILE = os.path.join(HERE, "fx_state.json")
CRYPTO_STATE = os.path.join(HERE, "state.json")
HARI = ["Senin", "Selasa", "Rabu", "Kamis", "Jumat", "Sabtu", "Minggu"]
BULAN = ["", "Jan", "Feb", "Mar", "Apr", "Mei", "Jun", "Jul", "Agu", "Sep", "Okt", "Nov", "Des"]
BAR = "━━━━━━━━━━━━━━━━━━━━"
TAG = "🌐 <b>[FX MAJOR]</b>"
HIST_DAYS = 420          # riwayat H1 yang diunduh (>= 210 hari bursa: EMA200 D1 untuk label conviction)


def fetch_setra(pair, days=HIST_DAYS):
    """(LAMA, tidak dipakai sejak 29 Nov 2026) Candle H1 Setra: feed FX Setra tertinggal 12-20 jam & bolong (±12 candle/hari)."""
    sym = f"{pair[:3]}%2F{pair[3:]}"; rows = {}; now = time.time()
    start = int((now - days * 86400) * 1000)
    for _ in range(20):
        d = http_json(f"https://setra.id/api/md/candles?symbol={sym}&tf=1h&limit=1000&start={start}").get("data", [])
        if not d: break
        for c in d: rows[c["t"] // 1000] = [c["t"] // 1000, c["o"], c["h"], c["l"], c["c"]]
        nxt = d[-1]["t"] + 3600 * 1000
        if nxt <= start or len(d) < 2: break
        start = nxt
    return [rows[k] for k in sorted(rows) if k + 3600 <= now]


# ---- Sumber data sejak 29 Nov 2026: DUKASCOPY BID (sama dengan data backtest forex_major/data) ----
# 21 Des 2026 (pemilik): harga disamakan dengan Exness (Bid akun pemilik, simbol ...c). Kalibrasi Claude in Chrome: ekspor H1 WebTerminal
# Exness vs Dukascopy BID (fx_cache, 297-298 candle tumpang tindih per pair, 1-21 Des): median Exness - Dukascopy dalam pip
# EURUSD -0,2 (p10/p90 -0,4/0) · GBPUSD -0,1 (-0,4/+0,2) · USDJPY -0,3 (-0,6/-0,1) · AUDUSD 0 (-0,2/+0,2) · USDCAD -0,2 (-0,5/0)
# USDCHF -0,3 (-0,5/0) · NZDUSD -0,3 (-0,4/-0,1). Geseran konstan: indikator, level relatif & R tidak berubah (riset tetap Dukascopy).
EXNESS_OFF_FX = {"EURUSD": -0.00002, "GBPUSD": -0.00001, "USDJPY": -0.003, "AUDUSD": 0.0,
                 "USDCAD": -0.00002, "USDCHF": -0.00003, "NZDUSD": -0.00003}


def ke_exness(pair, rows):
    off, nd = EXNESS_OFF_FX.get(pair, 0.0), digits(pair)
    return rows if not off else [[r[0]] + [round(v + off, nd) for v in r[1:5]] for r in rows]


CACHE_FILE = os.path.join(HERE, "fx_cache.json")      # candle Dukascopy setelah akhir file repo (dibuat bot, di-commit workflow)
DUKA = "https://datafeed.dukascopy.com/datafeed"
_BATAS = None          # batas waktu unduh Dukascopy untuk SELURUH run (semua pair)


def _duka_get(url, coba=4):
    import urllib.error
    for k in range(coba):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"}), timeout=40) as r:
                return r.read()
        except urllib.error.HTTPError as e:
            if e.code == 404: return b""
            time.sleep(2 * (k + 1))
        except Exception:
            time.sleep(2 * (k + 1))
    return None


def _duka_hari(pair, day):
    """Candle H1 satu hari UTC dari file M1 harian Dukascopy (None = gagal, [] = belum terbit/libur)."""
    import lzma, struct
    div = 1000 if pair.endswith("JPY") else 100000
    t0 = int(day) * 86400; g = time.gmtime(t0)
    b = _duka_get(f"{DUKA}/{pair}/{g.tm_year}/{g.tm_mon - 1:02d}/{g.tm_mday:02d}/BID_candles_min_1.bi5")
    if b is None: return None
    if not b: return []
    raw = lzma.decompress(b); bars = {}
    for i in range(len(raw) // 24):
        t, o, c, l, h, v = struct.unpack(">5if", raw[i * 24:(i + 1) * 24])
        if v <= 0 and o == c == l == h: continue
        k = (t0 + t) // 3600 * 3600
        if k not in bars: bars[k] = [k, o / div, h / div, l / div, c / div]
        else: x = bars[k]; x[2] = max(x[2], h / div); x[3] = min(x[3], l / div); x[4] = c / div
    return [bars[k] for k in sorted(bars)]


def _duka_jam(pair, k):
    """Candle H1 dari file tick per jam Dukascopy (BID). None = gagal, [] = kosong."""
    import lzma, struct
    div = 1000 if pair.endswith("JPY") else 100000; g = time.gmtime(k)
    b = _duka_get(f"{DUKA}/{pair}/{g.tm_year}/{g.tm_mon - 1:02d}/{g.tm_mday:02d}/{g.tm_hour:02d}h_ticks.bi5")
    if b is None: return None
    if not b: return []
    raw = lzma.decompress(b)
    bid = [struct.unpack(">3i2f", raw[i * 20:(i + 1) * 20])[2] / div for i in range(len(raw) // 20)]
    return [[k, bid[0], max(bid), min(bid), bid[-1]]] if bid else []


def _repo_rows(pair, dari):
    import glob, gzip
    rows = []
    for f in sorted(glob.glob(os.path.join(HERE, "forex_major", "data", f"{pair}_h1_*.json.gz"))):
        y = int(f.rsplit("_", 1)[1][:4])
        if y < time.gmtime(dari).tm_year: continue
        rows += json.load(gzip.open(f, "rt"))
    return [r for r in rows if r[0] >= dari]


def fetch(pair, days=HIST_DAYS, cache=None):
    """Candle H1 Dukascopy BID yang SUDAH close, [open_s, o, h, l, c]: file repo (forex_major/data, sama dengan backtest)
    + cache bot + unduhan baru (M1 harian untuk hari yang sudah lewat, tick per jam untuk hari berjalan / M1 belum terbit)."""
    now = time.time(); dari = int(now - days * 86400)
    base = {r[0]: r for r in _repo_rows(pair, dari)}
    cache = cache if cache is not None else {}
    for r in cache.get(pair, []): base[r[0]] = r
    akhir = max(base) if base else dari
    hari_ini = int(now // 86400)
    from concurrent.futures import ThreadPoolExecutor
    global _BATAS
    if _BATAS is None: _BATAS = time.time() + float(os.environ.get("FX_UNDUH_MAKS_S", "720"))   # total 1 run (pengaman timeout)
    batas = _BATAS
    # 1) hari yang sudah lewat: file M1 harian (paralel)
    hari = list(range(akhir // 86400, hari_ini))
    with ThreadPoolExecutor(8) as ex: res = list(ex.map(lambda d: (d, _duka_hari(pair, d) if time.time() < batas else None), hari))
    perlu_jam = []
    for d, r in res:                                   # berurutan; berhenti di kegagalan pertama (tanpa lubang data)
        if r is None: perlu_jam = None; break
        if not r: perlu_jam.append(d)                  # M1 belum terbit / libur -> coba per jam
        for x in r: base[x[0]] = x
    if perlu_jam is None:
        perlu_jam = []
    else:
        perlu_jam.append(hari_ini)
    # 2) per jam (hari berjalan & hari yang M1-nya belum ada), paralel, tanpa jam pasar tutup
    akhir = max(base) if base else dari
    jam = []
    for d in perlu_jam:
        for h in range(24):
            k = d * 86400 + h * 3600; g = time.gmtime(k)
            if k <= akhir or k + 3600 > now: continue
            if g.tm_wday == 5 or (g.tm_wday == 6 and h < 21) or (g.tm_wday == 4 and h >= 22): continue
            jam.append(k)
    with ThreadPoolExecutor(8) as ex: rj = list(ex.map(lambda k: _duka_jam(pair, k) if time.time() < batas else None, jam))
    for r in rj:
        if r is None: break                            # gagal: lanjut di run berikutnya (tanpa lubang)
        for x in r: base[x[0]] = x
    out = [base[k] for k in sorted(base) if k + 3600 <= now and k >= dari]
    cache[pair] = [r for r in out if r[0] > _repo_akhir(pair)][-24 * 40:]
    # 3) CADANGAN (18 Des 2026): jam pasar 7 hari terakhir yang belum ada di Dukascopy (gagal unduh / belum terbit) diisi
    #    Yahoo Finance (harga tengah, dikalibrasi ke Dukascopy BID). Tidak masuk cache -> run berikutnya coba Dukascopy lagi.
    hilang = jam_hilang_fx({r[0] for r in out}, now)
    if hilang:
        import cadangan
        add = cadangan.isi_jam(out, cadangan.yahoo(cadangan.YAHOO_FX[pair], 10, now), hilang, digits(pair))
        if add:
            out = sorted(out + add, key=lambda r: r[0])
            CADANGAN_FX[pair] = len(add)
    return out


CADANGAN_FX = {}       # pair -> jumlah candle Yahoo yang dipakai run ini


def jam_hilang_fx(ada, now=None, hari=7):
    """Jam pasar FX (Minggu 22:00 UTC s.d. Jumat 21:00 UTC, tanpa 25 Des & 1 Jan) dalam `hari` terakhir yang tidak ada."""
    now = now or time.time(); out = []
    for k in range(int(now - hari * 86400) // 3600 * 3600, int(now) // 3600 * 3600, 3600):
        if k in ada or k + 3600 > now: continue
        g = time.gmtime(k); h = g.tm_hour
        if g.tm_wday == 5 or (g.tm_wday == 6 and h < 22) or (g.tm_wday == 4 and h >= 21): continue   # jam tepi pekan dilewati
        if (g.tm_mon, g.tm_mday) in ((12, 25), (1, 1)) or (g.tm_mon, g.tm_mday, h) in ((12, 24, 21), (12, 24, 22), (12, 24, 23), (12, 31, 21), (12, 31, 22), (12, 31, 23)): continue
        out.append(k)
    return out


def _repo_akhir(pair):
    import glob, gzip
    fs = sorted(glob.glob(os.path.join(HERE, "forex_major", "data", f"{pair}_h1_*.json.gz")))
    if not fs: return 0
    rows = json.load(gzip.open(fs[-1], "rt"))
    return rows[-1][0] if rows else 0


def digits(pair):
    return 3 if pair.endswith("JPY") else 5


def px(pair, v):
    return f"{v:.{digits(pair)}f}"


def wib(ts, fmt="%H:%M"):
    return (dt.datetime.fromtimestamp(ts, dt.timezone.utc) + dt.timedelta(hours=7)).strftime(fmt) + " WIB"


def tanggal(d):
    w = dt.datetime.fromtimestamp(d * 86400, dt.timezone.utc)
    return f"{HARI[w.weekday()]}, {w.day} {BULAN[w.month]} {w.year}"


def arah(side):
    return "BUY" if side > 0 else "SELL"


def key(t):
    return f"{t['strat']}|{t['pair']}|{t['t']}"


def exit_px(t):
    risk = abs(t["entry"] - t["sl"])
    return t["entry"] + t["side"] * (t["R"] + B.SPREAD[t["pair"]] * B.PIP[t["pair"]] / risk) * risk


def be_aktif(P, t, last_t):
    """UTAMA: harga sudah mencapai +0,5R setelah terisi (SL dipindah ke entry)?"""
    trig = t["entry"] + t["side"] * 0.5 * abs(t["entry"] - t["sl"]); H = P.h1
    for i in range(len(H["t"])):
        if H["t"][i] < t["t"] or H["t"][i] > last_t: continue
        if (t["side"] > 0 and H["h"][i] >= trig) or (t["side"] < 0 and H["l"][i] <= trig): return int(H["t"][i])
    return None


def msg_signal(judul, orders, d, catatan):
    L = [BAR, f"{TAG} {judul}", f"🗓 {tanggal(d)}", BAR]
    for pair, lst in sorted(orders.items()):
        L.append(f"<b>{pair}</b>")
        for o in sorted(lst, key=lambda o: -o["side"]):
            jenis = {"stop": "STOP", "limit": "LIMIT", "market": "MARKET"}[o["kind"]]
            L.append(f"  {'🟢' if o['side'] > 0 else '🔴'} {arah(o['side'])} {jenis} <code>{px(pair, o['price'])}</code>"
                     f" · SL <code>{px(pair, o['sl'])}</code> · TP <code>{px(pair, o['tp'])}</code>")
    L += [BAR] + catatan
    return "\n".join(L)


def cek_data():
    """python fx_bot.py --cek-data : unduh data Dukascopy, bandingkan dengan Setra, TANPA kirim pesan/ubah state."""
    import numpy as np
    for p in F.PAIRS:
        c = {}; t0 = time.time(); r = fetch(p, cache=c); dt_ = time.time() - t0
        akhir = r[-1][0] if r else 0
        S = {x[0]: x for x in fetch_setra(p, 30)}; D = {x[0]: x for x in r}
        hasil = []
        for L in (0, 12, 15, 18):
            ts = [t for t in S if t - L * 3600 in D]
            if len(ts) > 30:
                a = [np.log(S[t][4] / S[t][1]) for t in ts]; b = [np.log(D[t - L * 3600][4] / D[t - L * 3600][1]) for t in ts]
                hasil.append(f"lag{L} {np.corrcoef(a, b)[0, 1]:.2f}")
        print(f"{p}: {len(r)} candle, terakhir {wib(akhir + 3600, '%a %d %b %H:%M')} WIB, cache {len(c.get(p, []))}, {dt_:.0f} dtk"
              f" · Setra 30 hari {len(S)} candle · korelasi Setra vs Dukascopy: {' '.join(hasil)}")


def run():
    try: sys.stdout.reconfigure(encoding="utf-8")
    except Exception: pass
    risk = float(os.environ.get("FX_RISK_PCT") or F.RISK_PCT)
    state = json.load(open(STATE_FILE)) if os.path.exists(STATE_FILE) else {}
    cstate = json.load(open(CRYPTO_STATE)) if os.path.exists(CRYPTO_STATE) else {}
    target = cstate.get("gold_channel_id") if os.environ.get("FX_TUJUAN") == "kanal" else None
    sent_l = list(state.get("sent", [])); sent = set(sent_l); out = []
    diam = not state            # run pertama: tandai kejadian hari ini sebagai terkirim tanpa mengirim (uji maju mulai bersih)
    def send(k, text):
        if k in sent: return
        sent.add(k); sent_l.append(k); out.append(text)
        if not diam: tg_send(text, chat=target, markup=web.markup("fx") if k.split("|")[0] in ("SIG", "FILL", "BE", "EXIT", "RUN") else None)

    def rekap(w, selesai, hist):
        """Rekap mingguan Jumat 23:00 (+ cadangan Senin) & bulanan (tanggal 1-3, juga bila hari itu market libur)."""
        now_wib = dt.datetime.now(commands.WIB)
        this_wk, _ = commands.period_bounds("minggu", now_wib); wk, _ = commands.period_bounds("minggu", now_wib, previous=True)
        if w == 4 and selesai and state.get("recap_week") != this_wk.isoformat():
            tg_send(commands.build_recap(state, "minggu", True, risk, now_wib + dt.timedelta(days=3), lambda x: f"{x:g}").replace("REKAP", "REKAP FX MAJOR"), chat=target)
            state["recap_week"] = this_wk.isoformat()
        elif now_wib.weekday() == 0 and state.get("recap_week") not in (wk.isoformat(), this_wk.isoformat()) and hist:
            tg_send(commands.build_recap(state, "minggu", True, risk, now_wib, lambda x: f"{x:g}").replace("REKAP", "REKAP FX MAJOR"), chat=target)
            state["recap_week"] = wk.isoformat()
        mo, _ = commands.period_bounds("bulan", now_wib, previous=True)
        if now_wib.day <= 3 and state.get("recap_month") != mo.isoformat() and hist:
            tg_send(commands.build_recap(state, "bulan", True, risk, now_wib, lambda x: f"{x:g}").replace("REKAP", "REKAP FX MAJOR"), chat=target)
            state["recap_month"] = mo.isoformat()

    # Hari libur penting (25 Des, 1 Jan): pasar FX tutup di Exness, tetapi Dukascopy tetap menerbitkan candle 07:00-15:00 WIB ->
    # tanpa pengaman ini bot mengirim sinyal di hari libur (audit 22 Des 2026). Kirim MARKET LIBUR sekali, tidak ada sinyal.
    tgl_ini = libur.hari_ini(time.time())
    if libur.nama("fx", tgl_ini):
        if state.get("libur") != tgl_ini.isoformat():
            tg_send(libur.pesan("fx", tgl_ini), chat=target); state["libur"] = tgl_ini.isoformat()
        rekap(None, False, state.get("hist", []))
        print("Market libur:", libur.nama("fx", tgl_ini), "-> tidak ada sinyal")
        json.dump(dict(state, sent=sent_l[-3000:]), open(STATE_FILE, "w"), indent=1); return

    data, gagal = [], []
    cache = json.load(open(CACHE_FILE)) if os.path.exists(CACHE_FILE) else {}
    for p in F.PAIRS:
        try:
            rows = ke_exness(p, fetch(p, cache=cache))      # cache tetap harga Dukascopy mentah
            if len(rows) < 2000: raise RuntimeError(f"data kurang ({len(rows)} candle)")
            data.append(B.Pair(p, rows))
        except Exception as e:
            gagal.append(f"{p}: {e}")
    json.dump(cache, open(CACHE_FILE, "w"))
    if CADANGAN_FX:
        if not state.get("cad_warn"):
            tg_send("ℹ️ <b>Data FX cadangan</b>: Dukascopy belum lengkap → " +
                    ", ".join(f"{p} {n} candle" for p, n in CADANGAN_FX.items()) + " dari Yahoo Finance (dikalibrasi).")
        state["cad_warn"] = int(time.time())
    else:
        state.pop("cad_warn", None)
    if gagal:
        tag = "|".join(gagal)
        if state.get("warn") != tag: tg_send("⚠️ Bot FX MAJOR gagal mengambil data Dukascopy:\n" + "\n".join(gagal)); state["warn"] = tag
        if len(data) < len(F.PAIRS):
            json.dump(dict(state, sent=sent_l[-3000:]), open(STATE_FILE, "w"), indent=1); sys.exit(1)
    else:
        state.pop("warn", None)
    last = max(int(P.t[-1]) for P in data)                 # open candle H1 terakhir yang sudah close
    # hari keputusan = hari UTC tempat candle BERIKUTNYA dibuka (07:05 WIB: candle terakhir close = Minggu 23:00 UTC -> hari = Senin).
    # Bug 30 Nov 2026: d = last // 86400 memakai hari Minggu -> sinyal "Minggu" palsu + langsung kadaluarsa.
    d = (last + 3600) // 86400
    w = (d + 3) % 7                                        # 0 = Senin
    if w >= 5:                                             # Sabtu/Minggu: pasar FX tutup, tidak ada hari keputusan
        print("Akhir pekan -> tidak ada sinyal")
        json.dump(dict(state, sent=sent_l[-3000:]), open(STATE_FILE, "w"), indent=1); return
    stale = time.time() - (last + 3600) > 2 * 3600
    if stale and w < 5 and 0 <= (time.time() % 86400) // 3600 < 16:
        if state.get("stale") != last:
            tg_send(f"⚠️ Data FX Dukascopy macet: candle terakhir close {wib(last + 3600, '%a %d %b %H:%M')}."); state["stale"] = last
    if time.time() - (last + 3600) > 3 * 3600 and (time.gmtime().tm_wday < 5 or (time.gmtime().tm_wday == 6 and time.gmtime().tm_hour >= 23)):
        # data belum mengejar (unduhan Dukascopy belum lengkap): JANGAN kirim sinyal dari data basi; cache tetap tersimpan
        print(f"Data tertinggal {(time.time() - last - 3600) / 3600:.1f} jam -> tidak ada sinyal run ini")
        json.dump(dict(state, sent=sent_l[-3000:]), open(STATE_FILE, "w"), indent=1); return
    r = F.day(data, d)
    selesai = last >= d * 86400 + 15 * 3600              # candle 22:00-23:00 WIB sudah close
    Pm = {P.name: P for P in data}

    import fx_templates as T
    now_px = {P.name: float(P.c[-1]) for P in data}
    conv = {}
    for bot in ("N3", "SUS", "B3"):
        for p, lst in r["orders"][bot].items():
            for o in lst: conv.setdefault((p, o["side"]), F.conviction(Pm[p], d, o["side"])[0])
    cv = lambda t: conv.get((t["pair"], t["side"]))
    # 1) sinyal UTAMA (sekali per hari)
    if r["orders"]["N3"]:
        send(f"SIG|N3|{d}", T.signal("SINYAL UTAMA · 07:00", d * 86400, r["orders"]["N3"], now_px, conv, "14:00 WIB",
             ["🛡 Untung +0,5R → geser SL ke entry",
              "📦 Maks <b>2 posisi</b>/hari · 1 per pair · maks 2 searah USD"], risk))
    # 2) terisi + kuota
    for bot in ("N3", "SUS", "B3"):
        for t in r["trades"][bot]:
            send(f"FILL|{key(t)}", T.fill(F.NAMA[bot], t, cv(t)))
    if len(r["trades"]["N3"]) >= 2:
        send(f"KUOTA|{d}", T.info("KUOTA UTAMA PENUH", last + 3600, ["🔒 2 posisi UTAMA hari ini sudah terisi → <b>batalkan semua order UTAMA lain</b>"]))
    blok = [t for t in r["raw_utama"] if key(t) not in {key(x) for x in r["trades"]["N3"]}]
    for t in blok:
        if len(r["trades"]["N3"]) < 2:
            send(f"BLOK|{key(t)}", T.info("ORDER TIDAK DIAMBIL", last + 3600, [f"⛔ {t['pair']} {arah(t['side'])} (UTAMA): sudah ada 2 posisi searah USD → batalkan order {t['pair']}"]))
    # 3) kadaluarsa UTAMA 14:00 WIB
    if r["orders"]["N3"] and last >= d * 86400 + 6 * 3600:
        isi = {t["pair"] for t in r["trades"]["N3"]}
        sisa = [p for p in r["orders"]["N3"] if p not in isi]
        if sisa: send(f"EXP|N3|{d}", T.info("ORDER UTAMA KADALUARSA", d * 86400 + 7 * 3600,
                      [f"⌛ Batalkan order UTAMA yang belum terisi: <b>{', '.join(sorted(sisa))}</b>", "🔁 Sinyal susulan dikirim setelah candle 15:00 WIB"]))
    # 4) sinyal SUSULAN (15:00 WIB)
    if r["orders"]["SUS"]:
        send(f"SIG|SUS|{d}", T.signal("SINYAL SUSULAN · 15:00", d * 86400 + 8 * 3600, r["orders"]["SUS"], now_px, conv, "23:00 WIB",
             ["🔁 Pengganti order UTAMA yang tidak terisi"], risk))
    # 5) LANJUT (market setelah TP)
    for pair, lst in r["orders"]["B3"].items():
        for o in lst:
            send(f"SIG|B3|{pair}|{o['t_on']}", T.lanjut(dict(o), o["t_on"], now_px[pair], conv.get((pair, o["side"])), risk))
    # 6) BE, keluar, tutup 23:00
    hist = state.setdefault("hist", [])
    for bot in ("N3", "SUS", "B3"):
        for t in r["trades"][bot]:
            if bot == "N3":
                tb = be_aktif(Pm[t["pair"]], t, min(last, t["t_exit"]) if t["why"] != "close" or selesai else last)
                if tb is not None and (t["why"] == "close" or t["t_exit"] > tb):
                    send(f"BE|{key(t)}", T.be(F.NAMA[bot], t, tb + 3600))
            if t["why"] == "close" and not selesai: continue          # masih terbuka
            k = f"EXIT|{key(t)}"
            if k not in sent and not diam:
                hist.append([t["pair"], t["side"], t["t"], t["t_exit"], round(float(t["entry"]), 6), round(float(exit_px(t)), 6), round(float(t["R"]), 3), bot])
            send(k, T.keluar(F.NAMA[bot], t, exit_px(t), risk))
    # 6b) update posisi berjalan tiap 2 jam (candle close 09:00, 11:00, ..., 21:00 WIB), seperti bot XAU
    jam_wib = ((last + 3600) // 3600 + 7) % 24
    if not selesai and jam_wib in (9, 11, 13, 15, 17, 19, 21):
        buka = []
        for bot in ("N3", "SUS", "B3"):
            for t in r["trades"][bot]:
                if t["why"] != "close": continue
                sl = t["entry"] if bot == "N3" and be_aktif(Pm[t["pair"]], t, last) is not None else t["sl"]
                buka.append((F.NAMA[bot], t, now_px[t["pair"]], sl))
        if buka: send(f"RUN|{d}|{jam_wib}", T.berjalan(last + 3600, buka, risk))
    if selesai and any(r["trades"].values()):
        send(f"TUTUP|{d}", T.info("TUTUP HARIAN", d * 86400 + 16 * 3600, ["🔚 Semua order & posisi FX MAJOR hari ini ditutup"]))
    rekap(w, selesai, hist)
    try: web.sync(state, "fx", web.items_fx(r, Pm, F.NAMA, conv, last, d, selesai), hist=hist, ri=6)
    except Exception as e: print("web gagal:", e)
    state["sent"] = sent_l[-3000:]; state["last"] = last
    state["live_start"] = state.get("live_start") or int(time.time())
    json.dump(state, open(STATE_FILE, "w"), indent=1)
    print(*out, sep="\n\n")


if __name__ == "__main__" and "--cek-data" in sys.argv:
    cek_data(); sys.exit(0)
if __name__ == "__main__":
    run()
