"""Jembatan bot -> web proyek (Pemilik, 1 Des 2026).

Setiap run, bot mengirim "potret" sinyal aktifnya ke Supabase (tabel bot_signals) lewat fungsi bot_push bertoken.
Web membaca tabel itu untuk halaman "Chart & analisa". Pesan Telegram yang berisi sinyal diberi tombol ke halaman itu.

Prinsip aman: modul ini TIDAK PERNAH menggagalkan bot. Semua error hanya dicetak.
Retensi data diatur di database (hapus 14 hari setelah sinyal selesai, pengaman 60 hari).

Env:
  BOT_PUSH_TOKEN  token tulis (GitHub secret). Kosong -> tidak ada yang dikirim.
  WEB_URL         alamat web, mis. https://mytradepro.pages.dev. Kosong -> tombol tidak dipasang.
"""
import hashlib, json, os, time, urllib.request

SUPA_URL = "https://nhbyarsjourxjxtigmrb.supabase.co"
SUPA_KEY = "sb_publishable_aHGGKQv3cCWOJVWjdeIGMQ_NlyjAxLR"     # kunci publik (aman di repo); penulisan tetap butuh token
N_BAR = 150
NAMA = {"xau": "XAU", "fx": "FX MAJOR", "swing": "CRYPTO SWING", "intraday": "CRYPTO INTRADAY"}


# ------------------------------------------------------------------ Telegram
def markup(bot):
    """reply_markup tombol web untuk pesan sinyal, atau None bila WEB_URL belum diatur."""
    base = (os.environ.get("WEB_URL") or "").rstrip("/")
    if not base:
        return None
    return json.dumps({"inline_keyboard": [[{"text": "📊 Chart & analisa", "url": f"{base}/sinyal.html?bot={bot}"}]]})


# ------------------------------------------------------------------ kirim ke database
def push(rows):
    tok = os.environ.get("BOT_PUSH_TOKEN")
    if not tok or not rows:
        return 0
    body = json.dumps({"p_token": tok, "p_rows": rows}, default=float).encode()
    req = urllib.request.Request(f"{SUPA_URL}/rest/v1/rpc/bot_push", data=body, method="POST",
                                 headers={"apikey": SUPA_KEY, "Authorization": f"Bearer {SUPA_KEY}",
                                          "Content-Type": "application/json"})
    for _ in range(2):
        try:
            with urllib.request.urlopen(req, timeout=20) as r:
                return json.load(r)
        except Exception as e:
            err = e
            time.sleep(2)
    print("web.push gagal:", err)
    return 0


# ------------------------------------------------------------------ analisa otomatis
def _ema(x, n):
    k, out, e = 2 / (n + 1), [], None
    for v in x:
        e = v if e is None else e + k * (v - e)
        out.append(e)
    return out


def _atr(H, L, C, n=14):
    tr = [H[0] - L[0]] + [max(H[i] - L[i], abs(H[i] - C[i - 1]), abs(L[i] - C[i - 1])) for i in range(1, len(C))]
    return _ema(tr, n)[-1] if tr else 0


def _f(v):
    if v is None:
        return "-"
    a = abs(v)
    return f"{v:.2f}" if a >= 100 else f"{v:.4f}" if a >= 1 else f"{v:.5f}" if a >= 0.01 else f"{v:.6g}"


def bars(T, O, H, L, C):
    """Ringkas data ke N_BAR candle terakhir: [[t,o,h,l,c],...] + konteks tren dari data penuh."""
    T, O, H, L, C = [list(map(float, x)) for x in (T, O, H, L, C)]
    n = min(N_BAR, len(C))
    out = [[int(T[i]), O[i], H[i], L[i], C[i]] for i in range(len(C) - n, len(C))]
    e50, e200 = _ema(C, 50), _ema(C, 200)
    ctx = dict(px=C[-1], e50=e50[-1], e200=e200[-1] if len(C) >= 200 else None, atr=_atr(H, L, C))
    return out, ctx


def analisa(d, entry, sl, tp, ctx, extra=()):
    L = []
    if ctx:
        px, e50, e200, a = ctx["px"], ctx["e50"], ctx.get("e200"), ctx["atr"]
        if e200:
            if px > e50 > e200: tren = "naik (harga di atas EMA50 dan EMA200)"
            elif px < e50 < e200: tren = "turun (harga di bawah EMA50 dan EMA200)"
            else: tren = "konsolidasi (harga, EMA50, dan EMA200 belum searah)"
        else:
            tren = "naik (harga di atas EMA50)" if px > e50 else "turun (harga di bawah EMA50)"
        searah = (d == 1 and px > e50) or (d == -1 and px < e50)
        L.append(f"Tren: {tren}. Arah sinyal {'searah dengan' if searah else 'berlawanan dengan'} tren jangka pendek.")
        if a and px:
            L.append(f"Volatilitas: rata-rata pergerakan per candle (ATR14) sebesar {_f(a)}, atau {a / px * 100:.2f}% dari harga.")
        if entry:
            L.append(f"Harga terakhir {_f(px)}; jarak ke level entry {(entry - px) / px * 100:+.2f}%.")
    if entry and sl:
        risk = abs(entry - sl)
        L.append(f"Jarak stop loss: {_f(risk)} ({risk / entry * 100:.2f}% dari entry).")
        if tp and risk:
            L.append(f"Rasio risk:reward 1:{abs(tp - entry) / risk:.2f}.")
    L += [x for x in extra if x]
    return "\n".join(L)


# ------------------------------------------------------------------ sinkron potret
TUTUP = {"tp", "sl", "be", "kadaluarsa", "batal", "terisi", "selesai"}


def _hasil(hist, sym, t_from, ri, ti=3):
    for h in reversed(hist or []):
        try:
            if h[0] == sym and h[ti] >= t_from:
                R = float(h[ri])
                return "tp" if R > 0.05 else "sl" if R < -0.05 else "be", R
        except Exception:
            pass
    return None, None


def sync(state, bot, items, hist=None, ri=6, sym_hist=lambda s: s, ti=3, ulang=False):
    """items: {slot: row}. Row: symbol, d (1/-1), side, tf, entry, sl, tp, status, conviction, analisa, candles, meta, t.
    Slot yang hilang dari potret diberi status akhir (dari hist bila ada). Tidak pernah melempar error.
    ulang=True (swing, slot = koin): slot yang sama bisa berisi sinyal BARU (posisi lama sudah tutup, atau arahnya berganti)
    -> sinyal lama ditutup dan sinyal baru mendapat id serta waktu rilis sendiri, sama dengan "ORDER BARU" di Telegram."""
    try:
        w = state.setdefault("web", {})
        ids = w.setdefault("ids", {})
        rows, now = [], int(time.time())
        for slot, r in items.items():
            x = ids.get(slot)
            if ulang and x:
                st, R = _hasil(hist, sym_hist(x["sym"]), x["t"], ri, ti)
                if st or x.get("d") != r.get("d"):
                    ids.pop(slot)
                    rows.append({"id": x["id"], "bot": bot, "symbol": x["sym"], "status": st or "kadaluarsa", "meta": {"R": R} if R is not None else {}})
            if slot not in ids:
                kunci = f"{bot}|{slot}" + (f"|{now}" if ulang else "")
                ids[slot] = {"id": f"{bot}-" + hashlib.sha1(kunci.encode()).hexdigest()[:12],   # id publik tanpa kode internal
                             "t": int(r.get("t") or now),
                             "sym": r["symbol"], "d": r.get("d")}
            row = {k: v for k, v in r.items() if k not in ("d", "t")}
            row.update(id=ids[slot]["id"], bot=bot, batch=bot)
            row.setdefault("meta", {})["arah"] = r.get("d")
            rows.append(row)
        aktif = {(r["symbol"], r.get("d")) for r in items.values()}
        for slot in [s for s in ids if s not in items]:
            x = ids.pop(slot)
            st, R = _hasil(hist, sym_hist(x["sym"]), x["t"], ri, ti)
            if st is None:
                st = "terisi" if (x["sym"], x.get("d")) in aktif else "kadaluarsa"
            rows.append({"id": x["id"], "bot": bot, "symbol": x["sym"], "status": st,
                         "meta": {"R": R} if R is not None else {}})
        w["t"] = now
        if rows:
            print(f"web: {push(rows)} baris {bot} dikirim")
    except Exception as e:
        print("web.sync gagal:", e)


# ------------------------------------------------------------------ pembentuk potret per bot
def items_swing(state, data):
    out = {}
    for c, cs in (state.get("coins") or {}).items():
        D = data.get(c)
        if not cs or not D:
            continue
        cand, ctx = bars(D["T"], D["O"], D["H"], D["L"], D["C"])
        ex = []                     # publik: tanpa detail strategi
        if cs.get("pos"):
            d, e, sl, t0, r0, ext = (cs["pos"] + [None, None])[:6]
            r0 = r0 or abs(e - sl)
            out[c] = dict(symbol=c + "USDT", d=d, side="BUY" if d == 1 else "SELL", tf="H1", entry=e, sl=sl, tp=e + d * r0,
                          status="aktif", conviction=cs.get("conv"), candles=cand, t=t0, meta=dict(sebagian=1 if (ext or {}).get("part") else 0),
                          analisa=analisa(d, e, sl, e + d * r0, ctx, ex))
        elif cs.get("pend"):
            d, e, sl = cs["pend"][:3]
            tp = e + d * abs(e - sl)
            out[c] = dict(symbol=c + "USDT", d=d, side="BUY STOP" if d == 1 else "SELL STOP", tf="H1", entry=e, sl=sl, tp=tp,
                          status="pending", conviction=cs.get("conv"), candles=cand, 
                          analisa=analisa(d, e, sl, tp, ctx, ex))
    return out


def items_intraday(state, data):
    out = {}
    for o in state.get("orders") or []:
        if o.get("live") not in ("pend", "open"):
            continue
        D = data.get(o["c"])
        if not D:
            continue
        cand, ctx = bars(D["T"], D["O"], D["H"], D["L"], D["C"])
        d = o["d"]; e = o.get("fill") if o["live"] == "open" else o["lim"]
        sl, tp = e - d * o["r0"], o.get("tp")
        if o["m"] == "R" and tp is None:
            tp = e + d * o["r0"]    # sama dengan pesan Telegram (REV_TPM = 1)
        buka = o["live"] == "open"
        meta = dict(w=o.get("w", 1.0), berlaku=int(o["t_fill"] + o["hb"] * 900) if buka and o.get("t_fill") else int(o["t0"] + o["vb"] * 900) if not buka and o["m"] != "R" else None)
        ex = []                     # publik: tanpa detail strategi
        out[f"{o['c']}-{o['m']}-{o['t0']}"] = dict(
            symbol=o["c"] + "USDT", d=d, side=("BUY" if d == 1 else "SELL") + ("" if o["live"] == "open" else (" MARKET" if o["m"] == "R" else " LIMIT")),
            tf="M15", entry=e, sl=sl, tp=tp, status="aktif" if buka else "pending", meta=meta,
            candles=cand, t=o["t0"], analisa=analisa(d, e, sl, tp, ctx, ex))
    return out


def jam23(t):
    """23:00 WIB pada hari perdagangan (WIB) yang memuat t."""
    return (int(t) + 25200) // 86400 * 86400 + 57600


def items_xau(state, rows):
    T, O, H, L, C = zip(*[(r[0], r[1], r[2], r[3], r[4]) for r in rows])
    cand, ctx = bars(T, O, H, L, C)
    out, p = {}, state.get("pend")
    for pos in [x for x in (state.get("pos"), state.get("pos2")) if x]:      # pos2/pend2: sinyal tambahan 15:00 (XAU-T8, 2027)
        d = pos["d"]
        out[f"pos-{pos['t0']}"] = dict(symbol="XAUUSD", d=d, side="BUY" if d == 1 else "SELL", tf="H1", entry=pos["e"], sl=pos["sl"],
                                       tp=pos.get("tp"), status="aktif", candles=cand, t=pos["t0"], meta=dict(w=pos.get("w", 1.0)),
                                       analisa=analisa(d, pos["e"], pos["sl"], pos.get("tp"), ctx,
                                                       ["Seluruh posisi ditutup paling lambat pukul 23.00 WIB."]))
    for p in [x for x in (p, state.get("pend2")) if x]:
        st = p.get("mode") or p.get("strat")
        w = p.get("w", 1.0)
        if "buy" in p:
            m = p.get("main")       # 1/-1: hanya satu order yang diumumkan; level sisi lain = batas batal, BUKAN order (28 Des 2026)
            for d, k in ((1, "buy"), (-1, "sell")):
                if m and d != m:
                    continue
                e, sl, tp = p[k]
                batal = p["sell" if d == 1 else "buy"][0] if m else None
                ket = f"Order batal bila harga menyentuh {_f(batal)} sebelum terisi." if m else "Jika satu sisi tereksekusi, order di sisi lain dibatalkan."
                out[f"{p['t']}-{k}"] = dict(symbol="XAUUSD", d=d, side=f"{k.upper()} STOP", tf="H1", entry=e, sl=sl, tp=tp,
                                            status="pending", candles=cand, t=p["t"], meta=dict(w=w, batal=batal, berlaku=jam23(p["t"])),
                                            analisa=analisa(d, e, sl, tp, ctx, [ket + " Seluruh posisi ditutup pukul 23.00 WIB."]))
        else:
            d, e = p["d"], p["px"]
            sl = e - d * p["dist"]
            tpr = {"SUS": 1.0, "REV": 3.0}.get(st)
            tp = e + d * tpr * p["dist"] if tpr else None
            out[f"{p['t']}-{st}"] = dict(symbol="XAUUSD", d=d, side=("BUY" if d == 1 else "SELL") + " MARKET", tf="H1", entry=e, sl=sl,
                                         tp=tp, status="pending", candles=cand, t=p["t"], meta=dict(w=w),
                                         analisa=analisa(d, e, sl, tp, ctx, ["Eksekusi di harga pasar.", "Tanpa target tetap; posisi ditutup pukul 23.00 WIB." if not tp else "Seluruh posisi ditutup paling lambat pukul 23.00 WIB."]))
    return out


def items_fx(r, Pm, nama, conv, last, d, selesai, sinyal=(), lewat=0.1, be=None):
    """sinyal: isi fx_sinyal.json hari ini (batas "Lewat" di Telegram = entry +/- lewat x a). be(P, t, last): SL sudah digeser ke entry?"""
    hari, batas = d, {(x["pair"], x["side"]): x["price"] + x["side"] * lewat * x["a"] for x in sinyal if x.get("a")}
    out = {}
    if selesai:
        return out                                          # 23:00 WIB: semua order & posisi hari ini ditutup
    for bot, per in r["orders"].items():
        if bot == "B3":
            continue                                        # order MARKET lanjutan: langsung terisi -> tampil sebagai posisi
        if bot == "N3" and not r.get("kirim") and (last >= d * 86400 + 6 * 3600 or len(r["trades"]["N3"]) >= 2):
            continue                                        # UTAMA kadaluarsa 14:00 WIB / kuota 2 posisi penuh
        for pair, lst in per.items():
            P = Pm.get(pair)
            if P is None:
                continue
            h = P.h1; cand, ctx = bars(h["t"], h["o"], h["h"], h["l"], h["c"])
            if any(t["pair"] == pair for t in r["trades"][bot]):
                continue                                    # salah satu kaki terisi -> kaki lain batal
            for o in lst:
                d = o["side"]; jenis = {"stop": "STOP", "limit": "LIMIT", "market": "MARKET"}[o["kind"]]
                out[f"{bot}-{pair}-{d}-{o.get('t_on', '')}"] = dict(
                    symbol=pair, d=d, side=("BUY " if d > 0 else "SELL ") + jenis, tf="H1", entry=o["price"], sl=o["sl"], tp=o["tp"],
                    status="pending", conviction=conv.get((pair, d)), candles=cand, meta=dict(berlaku=hari * 86400 + 57600, lewat=batas.get((pair, d))),
                    analisa=analisa(d, o["price"], o["sl"], o["tp"], ctx, ["Seluruh posisi ditutup paling lambat pukul 23.00 WIB."]))
        for t in r["trades"][bot]:
            if t["why"] != "close":
                continue                                    # sudah keluar -> slot hilang -> status dari hist
            P = Pm.get(t["pair"]); h = P.h1; cand, ctx = bars(h["t"], h["o"], h["h"], h["l"], h["c"])
            d = t["side"]; sl = t["entry"] if be and bot == "N3" and be(P, t, last) is not None else t["sl"]      # sama dengan pesan GESER SL KE ENTRY
            out[f"{bot}-{t['pair']}-{d}-pos-{t['t']}"] = dict(
                symbol=t["pair"], d=d, side="BUY" if d > 0 else "SELL", tf="H1", entry=t["entry"], sl=sl, tp=t.get("tp"),
                status="aktif", conviction=conv.get((t["pair"], d)), candles=cand, t=t["t"], meta=dict(sl0=t["sl"]),
                analisa=analisa(d, t["entry"], t["sl"], t.get("tp"), ctx, ["Stop loss sudah digeser ke harga entry." if sl != t["sl"] else "", "Seluruh posisi ditutup paling lambat pukul 23.00 WIB."]))
    return out
