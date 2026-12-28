"""
Templat pesan Telegram bot XAU — maksimal 2 bubble per run:
  1) SINYAL : order hari ini (07:00 WIB) / sinyal susulan (09:00-21:00 WIB) / pembatalan order (23:00 WIB)
  2) UPDATE : order terisi, posisi ditutup, posisi berjalan
"""
import datetime as dt
import html

SYM = "XAUUSD"
BAR = "━━━━━━━━━━━━━━━━━━━━"
SUB = "┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄"
BULAN = ["", "Jan", "Feb", "Mar", "Apr", "Mei", "Jun", "Jul", "Agu", "Sep", "Okt", "Nov", "Des"]
HARI = ["Senin", "Selasa", "Rabu", "Kamis", "Jumat", "Sabtu", "Minggu"]


def fmt(p):
    return f"{p:,.2f}"


def _w(ts):
    return dt.datetime.fromtimestamp(ts, dt.timezone.utc) + dt.timedelta(hours=7)


def _wib(ts):
    w = _w(ts)
    return f"{HARI[w.weekday()]}, {w.day:02d} {BULAN[w.month]} {w.year} · {w:%H:%M} WIB"


def _jam(ts):
    return f"{_w(ts):%H:%M} WIB"


def _durasi(t0, t1):
    s = max(0, int(t1 - t0))
    h, m = s // 3600, (s % 3600) // 60
    return f"{h} jam {m} menit" if h else f"{m} menit"


def _pre(lines):
    return "<pre>" + html.escape("\n".join(lines)) + "</pre>"


def _hasil(R, why=""):
    if R >= 3.5 or "TP" in why:
        return "🎯 KENA TP"
    if R >= 0.15:
        return "✅ UNTUNG"
    if R > -0.15:
        return "🟡 IMPAS"
    if R <= -0.9:
        return "❌ KENA SL"
    return "⚠️ RUGI SEBAGIAN"


def new_events():
    return {"order": None, "order2": None, "expire": False, "fill": [], "exit": [], "skip": [], "late": None, "geser": []}


def make_notifier(ev):
    def notify(kind, **k):
        if kind == "order":
            ev["order2" if k["pend"].get("mode") == "ID" else "order"] = k
        elif kind == "geser":
            ev["geser"].append(k)
        elif kind == "expire":
            ev["expire"] = True
        elif kind == "fill":
            ev["fill"].append(k)
        elif kind == "exit":
            ev["exit"].append(k)
        elif kind == "skip":
            ev["skip"].append(k)
        elif kind == "late":
            ev["late"] = k
    return notify


def _risiko(risk_pct, p, per_order=False):
    """v2: risiko saran = risiko dasar x bobot (MR/K6 saat tren efisien, atau strategi yang sedang lemah -> 0,5x)."""
    w = p.get("w", 1.0) if p else 1.0
    if p and p.get("w8") is not None:                 # XAU-T8 (2027): ukuran berubah tiap sinyal
        rp = round(risk_pct * w, 2)
        return (f"⚖️ Risiko sinyal ini <b>{rp:g}% modal</b> · ukuran menyesuaikan kinerja terakhir "
                f"({'di atas' if w > 1.02 else 'di bawah' if w < 0.98 else 'sama dengan'} biasa, {risk_pct:g}%)")
    rp = round(risk_pct * w, 3)
    teks = f"⚖️ Risiko saran {rp:g}% modal" + (" per order" if per_order else "")
    if w < 1:
        teks += f" (½ dari normal {risk_pct:g}%, penyesuaian risiko otomatis)"
    return teks


def signal_bubble(ev, t, risk_pct, live_px=None, now=None):
    if not ev["order"] and not ev["expire"] and not ev.get("late"):
        return None
    L = [f"🥇 <b>SINYAL {SYM}</b> · XAU Intraday", f"🕐 {_wib(t)}", BAR]
    if ev.get("late") and ev["late"].get("strat") in ("SUS", "REV"):
        nm = "LANJUTAN"
        L += [f"⏰ <b>SINYAL {nm} TERLAMBAT</b>",
              f"Data harga jam {_jam(ev['late']['t'] + 3600)} baru tersedia {_jam(now) if now else 'lebih dari 1 jam kemudian'}.",
              f"Sinyal {nm.lower()} hari ini <b>tidak dikirim dan tidak dicatat</b>.",
              BAR]
    elif ev.get("late"):
        L += ["⏰ <b>SINYAL 07:00 TERLAMBAT</b>",
              f"Data harga jam 07:00 baru tersedia {_jam(now) if now else 'setelah 10:00 WIB'}.",
              "Sinyal hari ini <b>tidak dikirim dan tidak dicatat</b>. Tidak ada trade XAU dari bot hari ini.",
              BAR]
    if ev.get("cadangan") and ev["order"]:
        L.append("ℹ️ Sebagian candle terakhir dari <b>data cadangan</b> (Dukascopy belum terbit). Cocokkan harga close di bawah "
                 "dengan chart broker Anda sebelum masuk.")
    telat = (now - ev["order"]["t"] - 3600) if (ev["order"] and now) else 0
    if telat >= 1800:
        L.append(f"⚠️ Sinyal ini terkirim terlambat ±{telat / 3600:.1f} jam karena data harga tertunda. "
                 "Harga sekarang bisa sudah berbeda dari angka di bawah.")
    if ev["order"] and ev["order"]["pend"].get("mode") == "MR":
        p = ev["order"]["pend"]; d = p["d"]; arah = "BUY" if d == 1 else "SELL"
        L.append(f"🌅 <b>ORDER HARI INI · {arah} SEKARANG</b>")
        L.append(_pre([
            f"Harga 07:00     : {fmt(p['px'])}",
            "",
            f"{arah} MARKET",
            f"  Entry : ±{fmt(p['px'])} (harga saat ini)",
            f"  SL    : {fmt(p['px'] - d * p['dist'])}  ({'-' if d == 1 else '+'}{fmt(p['dist'])} dari entry)",
            "  TP    : tidak ada, tutup 23:00",
        ]))
        L += [BAR,
              f"👉 Masuk <b>{arah}</b> di harga pasar, pasang SL <b>{fmt(p['dist'])} USD</b> dari harga entry Anda",
              "⏰ Ditutup paling lambat <b>23:00 WIB</b>",
              _risiko(risk_pct, p)]
    elif ev["order"] and ev["order"]["pend"].get("mode") == "KOMBO":
        p = ev["order"]["pend"]; d = p["d"]; arah = "BUY" if d == 1 else "SELL"
        L.append(f"🌅 <b>ORDER HARI INI · {arah} SEKARANG</b>")
        L.append(_pre([
            f"Harga 07:00     : {fmt(p['px'])}",
            "",
            f"{arah} MARKET",
            f"  Entry : ±{fmt(p['px'])} (harga saat ini)",
            f"  SL    : {fmt(p['px'] - d * p['dist'])}  ({'-' if d == 1 else '+'}{fmt(p['dist'])} dari entry)",
            "  TP    : tidak ada, tutup 23:00",
        ]))
        L += [BAR,
              f"👉 Masuk <b>{arah}</b> di harga pasar, pasang SL <b>{fmt(p['dist'])} USD</b> dari harga entry Anda",
              "⏰ Ditutup paling lambat <b>23:00 WIB</b>",
              _risiko(risk_pct, p)]
    elif ev["order"] and ev["order"]["pend"].get("mode") == "ID":
        p = ev["order"]["pend"]; d = p["d"]; arah = "BUY" if d == 1 else "SELL"; jam = _jam(p["t"] + 3600)
        L.append(f"➕ <b>SINYAL TAMBAHAN · {arah} SEKARANG</b>")
        L.append(_pre([
            f"Harga {jam[:5]}     : {fmt(p['px'])}",
            "",
            f"{arah} MARKET",
            f"  Entry : ±{fmt(p['px'])} (harga saat ini)",
            f"  SL    : {fmt(p['px'] - d * p['dist'])}  ({'-' if d == 1 else '+'}{fmt(p['dist'])} dari entry)",
            "  TP    : tidak ada, tutup 23:00",
        ]))
        L += [BAR,
              "ℹ️ Ini posisi <b>terpisah</b> dari sinyal pagi. Posisi atau order pagi tetap berjalan (maks 2 posisi sehari).",
              f"👉 Masuk <b>{arah}</b> di harga pasar, pasang SL <b>{fmt(p['dist'])} USD</b> dari harga entry Anda",
              "⏰ Ditutup paling lambat <b>23:00 WIB</b>",
              _risiko(risk_pct, p)]
    elif ev["order"] and ev["order"]["pend"].get("mode") == "SUS":
        p = ev["order"]["pend"]; d = p["d"]; arah = "BUY" if d == 1 else "SELL"; jam = _jam(p["t"] + 3600)
        L.append(f"🔁 <b>SINYAL LANJUTAN · {arah} SEKARANG</b>")
        L.append(_pre([
            f"Harga {jam[:5]}     : {fmt(p['px'])}",
            "",
            f"{arah} MARKET",
            f"  Entry : ±{fmt(p['px'])} (harga saat ini)",
            f"  SL    : {fmt(p['px'] - d * p['dist'])}  ({'-' if d == 1 else '+'}{fmt(p['dist'])} dari entry)",
            f"  TP    : {fmt(p['px'] + d * p['dist'])}  ({'+' if d == 1 else '-'}{fmt(p['dist'])} dari entry, 1R)",
        ]))
        L += [BAR,
              "ℹ️ Order utama hari ini sudah dibatalkan; ini satu-satunya sinyal pengganti hari ini.",
              f"👉 Masuk <b>{arah}</b> di harga pasar, pasang SL & TP <b>{fmt(p['dist'])} USD</b> dari harga entry Anda",
              "⏰ Ditutup paling lambat <b>23:00 WIB</b>",
              _risiko(risk_pct, p)]
    elif ev["order"] and ev["order"]["pend"].get("mode") == "REV":
        p = ev["order"]["pend"]; d = p["d"]; arah = "BUY" if d == 1 else "SELL"; jam = _jam(p["t"] + 3600)
        L.append(f"🔄 <b>SINYAL LANJUTAN · {arah} SEKARANG</b>")
        L.append(_pre([
            f"Harga {jam[:5]}     : {fmt(p['px'])}",
            "",
            f"{arah} MARKET",
            f"  Entry : ±{fmt(p['px'])} (harga saat ini)",
            f"  SL    : {fmt(p['px'] - d * p['dist'])}  ({'-' if d == 1 else '+'}{fmt(p['dist'])} dari entry)",
            f"  TP    : {fmt(p['px'] + 3 * d * p['dist'])}  ({'+' if d == 1 else '-'}{fmt(3 * p['dist'])} dari entry, 3R)",
        ]))
        L += [BAR,
              "ℹ️ Posisi kedua hari ini (maks 2). SL lebar, jadi lot lebih kecil untuk risiko yang sama.",
              f"👉 Masuk <b>{arah}</b> di harga pasar, pasang SL <b>{fmt(p['dist'])} USD</b> & TP <b>{fmt(3 * p['dist'])} USD</b> dari harga entry Anda",
              "⏰ Ditutup paling lambat <b>23:00 WIB</b>",
              _risiko(risk_pct, p)]
    elif ev["order"] and ev["order"]["pend"].get("main"):
        p = ev["order"]["pend"]; d = p["main"]
        o = p["buy"] if d == 1 else p["sell"]
        batal = p["sell"][0] if d == 1 else p["buy"][0]
        arah = "BUY STOP" if d == 1 else "SELL STOP"
        L.append(f"🌅 <b>ORDER HARI INI · {arah}</b>")
        L.append(_pre([
            arah,
            f"  Entry : {fmt(o[0])}",
            f"  SL    : {fmt(o[1])}  (-{fmt(abs(o[0] - o[1]))})",
            f"  TP    : {fmt(o[2])}  (+{fmt(abs(o[2] - o[0]))})",
            "",
            f"BATAS BATAL : {fmt(batal)}",
        ]))
        if live_px is not None and (live_px - o[0]) * d >= 0:
            L.append(f"⚠️ Harga terakhir {fmt(live_px)} sudah melewati {arah} → order langsung terisi di harga pasar.")
        if live_px is not None and (batal - live_px) * d >= 0:
            L.append(f"⚠️ Harga terakhir {fmt(live_px)} sudah di batas batal → <b>jangan pasang</b> order hari ini.")
        L += [BAR,
              f"🚫 Harga menyentuh <b>{fmt(batal)}</b> sebelum {arah} terisi → <b>batalkan</b> order (bot dapat mengirim sinyal lanjutan)",
              "🔔 Saran: pasang price alert di batas batal",
              "🎯 TP = 4R · ⏰ berlaku s.d. <b>23:00 WIB</b>",
              _risiko(risk_pct, p)]
    elif ev["order"]:
        p = ev["order"]["pend"]
        b, s = p["buy"], p["sell"]
        L.append("🌅 <b>ORDER HARI INI · 2 ARAH</b> (BUY STOP & SELL STOP)")
        L.append(_pre([
            "BUY STOP",
            f"  Entry : {fmt(b[0])}",
            f"  SL    : {fmt(b[1])}  (-{fmt(b[0] - b[1])})",
            f"  TP    : {fmt(b[2])}  (+{fmt(b[2] - b[0])})",
            "",
            "SELL STOP",
            f"  Entry : {fmt(s[0])}",
            f"  SL    : {fmt(s[1])}  (-{fmt(s[1] - s[0])})",
            f"  TP    : {fmt(s[2])}  (+{fmt(s[0] - s[2])})",
        ]))
        warn = []
        if live_px is not None and live_px >= b[0]:
            warn.append(f"⚠️ Harga terakhir {fmt(live_px)} sudah di atas BUY STOP → order BUY langsung terisi di harga pasar.")
        if live_px is not None and live_px <= s[0]:
            warn.append(f"⚠️ Harga terakhir {fmt(live_px)} sudah di bawah SELL STOP → order SELL langsung terisi di harga pasar.")
        L += warn
        L += [BAR,
              "🔗 Satu terisi → <b>batalkan</b> order lainnya",
              "🎯 TP = 4R · ⏰ berlaku s.d. <b>23:00 WIB</b>",
              _risiko(risk_pct, p, True)]
    if ev["expire"]:
        if ev["order"]:
            L.append(SUB)
        L += ["⏰ <b>23:00 WIB · ORDER TIDAK TERISI</b>",
              "👉 <b>Batalkan</b> order XAU yang masih aktif.",
              BAR]
    return "\n".join(L)


def news_bubble(news, pos, pend, px, now):
    """Peringatan event USD berdampak tinggi untuk XAU. news: list (t, judul, forecast, previous).
    Netral: tidak menyuruh menutup posisi."""
    L = ["⚠️ <b>PERINGATAN NEWS</b> · USD dampak tinggi", f"🕐 {_wib(now)}", BAR,
         f"📅 <b>JADWAL</b> · {len(news)} event"]
    rows = []
    for t, title, fc, prev in news:
        m = max(0, int(t - now) // 60)
        rows.append(f"{_jam(t)} · {m // 60} jam {m % 60} mnt lagi" if m >= 60 else f"{_jam(t)} · {m} mnt lagi")
        rows.append(f"  {title}")
        info = " · ".join(x for x in (f"Forecast {fc}" if fc else "", f"Sebelumnya {prev}" if prev else "") if x)
        if info:
            rows.append(f"  {info}")
        rows.append("")
    L.append(_pre(rows[:-1]))
    L.append(SUB)
    if pos:
        R = (px - pos["e"]) * pos["d"] / pos["r0"] if pos.get("r0") and px else 0.0
        L.append(f"📂 <b>POSISI {SYM} · {'BUY' if pos['d'] == 1 else 'SELL'}</b> · {R:+.2f}R")
        L.append(_pre([f"Entry : {fmt(pos['e'])}"] + ([f"Kini  : {fmt(px)}"] if px else []) +
                      [f"SL    : {fmt(pos['sl'])}", f"TP    : {fmt(pos['tp']) if pos.get('tp') is not None else '- (tutup 23:00)'}"]))
    elif pend and pend.get("mode") in ("MR", "SUS", "KOMBO", "REV"):
        L.append(f"⏳ <b>SINYAL {'BUY' if pend['d'] == 1 else 'SELL'} MARKET</b> baru dikirim")
    elif pend and pend.get("main"):
        d = pend["main"]
        L.append(f"⏳ <b>ORDER AKTIF</b> · bisa terisi saat news")
        L.append(_pre([f"{'BUY STOP ' if d == 1 else 'SELL STOP'}   : {fmt((pend['buy'] if d == 1 else pend['sell'])[0])}",
                       f"BATAS BATAL : {fmt((pend['sell'] if d == 1 else pend['buy'])[0])}"]))
    elif pend:
        L.append(f"⏳ <b>ORDER 2 ARAH AKTIF</b> · bisa terisi saat news")
        L.append(_pre([f"BUY STOP  : {fmt(pend['buy'][0])}", f"SELL STOP : {fmt(pend['sell'][0])}"]))
    else:
        L.append("📂 Tidak ada posisi atau order aktif.")
    L += [BAR,
          "ℹ️ Emas biasanya bergerak tajam saat news USD. Pastikan <b>SL sudah terpasang</b>.",
          "Keputusan menutup posisi atau membatalkan order ada di tangan masing-masing."]
    return "\n".join(L)


def update_bubble(ev, pos, px, t, pos2=None):
    if not (ev["fill"] or ev["exit"] or ev.get("skip") or ev.get("geser") or pos or pos2):
        return None
    L = [f"📊 <b>UPDATE {SYM}</b>", f"🕐 {_wib(t)}", BAR]
    first = True
    def sep():
        nonlocal first
        if not first:
            L.append(SUB)
        first = False
    for k in ev.get("skip", []):
        sep()
        arah = "BUY STOP" if k["main"] == 1 else "SELL STOP"
        L.append("🚫 <b>HARI INI DILEWATI</b>")
        L.append(_pre([f"Batas batal {fmt(k['level'])} tersentuh lebih dulu ({_jam(k['t'])})"]))
        L.append(f"👉 <b>Batalkan {arah}</b> yang masih aktif. Bot dapat mengirim <b>sinyal lanjutan</b> "
                 "bila kondisi memenuhi (paling lambat 21:00 WIB).")
    for k in ev["fill"]:
        sep()
        arah = "BUY" if k["d"] == 1 else "SELL"
        lawan = "SELL STOP" if k["d"] == 1 else "BUY STOP"
        mr = k.get("strat") in ("MR", "SUS", "KOMBO", "REV", "ID")
        L.append(f"✅ <b>TERISI · {arah}</b>" + {"SUS": " (lanjutan)", "REV": " (lanjutan)", "ID": " (tambahan)"}.get(k.get("strat"), ""))
        L.append(_pre([f"Entry : {fmt(k['entry'])}  ({_jam(k['t'])})",
                       f"SL    : {fmt(k['sl'])}",
                       f"TP    : {fmt(k['tp']) if k.get('tp') is not None else '- (tutup 23:00)'}"]))
        if mr:
            L.append(f"👉 Posisi model dihitung dari harga open {_jam(k['t'])}. Pastikan SL"
                     + (" & TP" if k.get("tp") is not None else "") + " di akun Anda terpasang.")
        else:
            L.append(f"👉 Hapus alert batas batal. Pastikan tidak ada order XAU lain yang aktif (mis. {lawan}).")
    for k in ev.get("geser", []):
        sep()
        arah = "BUY" if k["d"] == 1 else "SELL"
        L.append(f"🔒 <b>GESER SL · {arah}</b>")
        L.append(_pre([f"Entry : {fmt(k['entry'])}", f"SL    : {fmt(k['old'])} → {fmt(k['sl'])}"]))
        L.append("👉 Harga sudah melewati SL baru. <b>Tutup posisi sekarang</b> di harga pasar." if k.get("lewat") else
                 "👉 Pindahkan SL ke angka baru untuk mengunci untung kecil.")
    for k in ev["exit"]:
        sep()
        arah = "BUY" if k["d"] == 1 else "SELL"
        L.append(f"🏁 <b>DITUTUP · {arah}</b> · {_hasil(k['R'], k.get('why', ''))}")
        L.append(_pre([f"Entry  : {fmt(k['entry'])}",
                       f"Keluar : {fmt(k['exit'])}  ({k['why']})",
                       f"Gerak  : {(k['exit'] - k['entry']) * k['d']:+.2f} USD",
                       f"Hasil  : {k['R']:+.2f}R",
                       f"Lama   : {_durasi(k['t0'], k['t'])}"]))
        if "23:00" in k["why"]:
            L.append("👉 Jika masih terbuka di akun Anda, <b>tutup sekarang</b>.")
    for pos in [x for x in (pos, pos2) if x]:
        sep()
        d, e = pos["d"], pos["e"]
        R = (px - e) * d / pos["r0"] if pos["r0"] else 0.0
        tanda = "🟢" if R > 0 else "🔴" if R < 0 else "⚪"
        L.append(f"📂 <b>POSISI BERJALAN · {'BUY' if d == 1 else 'SELL'}</b> · {tanda} <b>{R:+.2f}R</b>")
        L.append(_pre([f"Entry : {fmt(e)}",
                       f"Kini  : {fmt(px)}  ({(px - e) * d:+.2f} USD)",
                       f"SL    : {fmt(pos['sl'])}",
                       f"TP    : {fmt(pos['tp']) if pos.get('tp') is not None else '- (tutup 23:00)'}",
                       f"Lama  : {_durasi(pos['t0'], t)}"]))
        L.append("⏰ Ditutup paling lambat <b>23:00 WIB</b>")
    L.append(BAR)
    return "\n".join(L)
