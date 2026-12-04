"""AUDITOR KELAYAKAN AUTOMATION TRADING — "karyawan" berbentuk kode (direkrut pemilik 4 Des 2026). Jalan tiap malam di workflow
Rutinitas Harian (GitHub Actions, Rp0 token), setelah riset/harian.py, kelayakan.py dan pengawas.py.

Tugas: menilai tiap bot (XAU, FX major, crypto swing, crypto intraday) apakah LAYAK dijalankan sebagai automation trading
(eksekusi otomatis di akun nyata). Bila LAYAK → kabar 🚀 ke Telegram pemilik (sekali). Bila BELUM → daftar TITIK LEMAH / CELAH
yang harus ditambal beserta tindakan dan perkiraan tanggal (dikirim tiap Kamis dan setiap kali vonis/celah berubah).

11 butir (semua wajib LOLOS; kriteria hanya boleh diubah pemilik):
 A1 milestone T1-T9 versi LIVE lolos (dashboard lolos_juara)      A2 revenge/susulan aktif di live (ATURAN_BERSAMA J)
 A3 stres −0,03R/trade tetap PF >= 1 (versi_milestone teraudit)
 B4 uji maju >= 6 minggu & >= 30 trade sejak versi live            B5 hasil live dalam rentang ekspektasi backtest (z >= −2)
 B6 live = replay (IDENTIK)
 C7 data bersih (tanpa alarm DATA pengawas)                        C8 bot jalan normal (tanpa alarm state macet)
 C9 tanpa blocker "menunggu"
 D10 infrastruktur eksekusi siap (eksekutor/EA teruji + tempat jalan/VPS)   D11 ukuran minimum broker & pengaman terverifikasi
Konfigurasi yang diisi pemilik/sesi (tanpa ubah kode): riset/auditor/infrastruktur.json.
Keluaran: riset/auditor/vonis.json · riset/laporan/auditor/audit-terbaru.md · riset/harian/AUDITOR.txt (bila perlu dikirim).
Pemakaian: python riset/auditor/auditor.py <repo>"""
import datetime as dt, json, math, os, sys
REPO = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else ".")
sys.path.insert(0, os.path.join(REPO, "riset"))
import kelayakan as KL                      # trade_live, replay_ok, MULAI_VERSI, STATE (sumber yang sama dengan pemeriksa lama)
KL.REPO = REPO
WIB = dt.timezone(dt.timedelta(hours=7)); SEKARANG = dt.datetime.now(WIB)
BOTS = ("xau", "fx", "crypto", "intraday")
NAMA = {"xau": "XAU (emas)", "fx": "FX major", "crypto": "Crypto swing", "intraday": "Crypto intraday"}
MIN_MINGGU, MIN_TRADE = 6, 30


def jl(p, d=None):
    try: return json.load(open(os.path.join(REPO, p)))
    except Exception: return d


def cek_bot(b, data, infra):
    st = jl(f"riset/{b}/status.json", {}) or {}; cfg = infra.get(b, {})
    butir = {}                                        # kode -> (status 'ok'|'gagal'|'belum', bukti, tindakan)
    # A1 milestone versi live
    lj = ((data.get("bot") or {}).get(b) or {}).get("lolos_juara") or {}
    gagal_t = [f"T{k}" for k in range(1, 10) if not lj.get(f"T{k}")]
    vm = st.get("versi_milestone") or {}; aud = (vm.get("audit") or {}) if isinstance(vm, dict) else {}
    aud_ok = isinstance(aud, dict) and str(aud.get("vonis", "")).upper().startswith("LOLOS")
    if not gagal_t:
        butir["A1"] = ("ok", "T1-T9 versi live lolos (saringan malam)", "")
    else:
        t = f"versi live gagal {', '.join(gagal_t)}"
        aksi = (f"pasang versi milestone teraudit ({vm.get('nama', '?')[:60]}) ke live setelah disetujui" if aud_ok
                else "riset manajer bot: tutup " + ", ".join(gagal_t) + " lalu minta audit independen")
        butir["A1"] = ("gagal", t + (" · ada versi milestone teraudit (belum live)" if aud_ok else ""), aksi)
    # A2 ATURAN J
    j = cfg.get("revenge_susulan_live")
    butir["A2"] = ("ok", "revenge/susulan aktif di live", "") if j else \
        ("gagal", "live belum punya revenge/susulan (ATURAN J)", "pasang revenge/susulan yang lolos uji (lihat kandidat di bayangan)")
    # A3 stres
    teks = json.dumps(vm, ensure_ascii=False).lower() if vm else ""
    if aud_ok and "stres" in teks:
        butir["A3"] = ("ok", "stres −0,03R tercantum di versi milestone teraudit", "")
    else:
        butir["A3"] = ("belum", "belum ada hasil stres −0,03R teraudit untuk versi live",
                       "manajer: laporkan stres −0,03R versi live/milestone + audit independen")
    # B4 uji maju
    mulai = KL.MULAI_VERSI[b].timestamp()
    tr = [(t, r) for t, r in KL.trade_live(b) if t >= mulai]
    mg = (SEKARANG.timestamp() - mulai) / 604800; n = len(tr)
    laju = n / mg if mg > 0.3 else 0
    if mg >= MIN_MINGGU and n >= MIN_TRADE:
        butir["B4"] = ("ok", f"{mg:.1f} mgg, {n} trade sejak {KL.MULAI_VERSI[b]:%d %b}", "")
        est = None
    else:
        sisa_m = max(0.0, MIN_MINGGU - mg); sisa_t = max(0, MIN_TRADE - n)
        perlu = max(sisa_m, (sisa_t / laju) if laju > 0 else 99)
        est = SEKARANG + dt.timedelta(weeks=perlu) if perlu < 99 else None
        butir["B4"] = ("gagal", f"uji maju baru {mg:.1f}/6 mgg, {n}/30 trade (±{laju:.1f}/mgg)",
                       f"tunggu uji maju (perkiraan {est:%d %b %Y})" if est else "tunggu uji maju (laju trade belum terukur)")
    # B5 ekspektasi
    rk = jl(f"riset/{b}/massal/ringkas.json", {}) or {}
    js = ((rk.get("juara") or {}).get("oos_") or (rk.get("juara") or {}).get("is_") or {})
    if js.get("rthn") is not None and js.get("mgg"):
        m = js["rthn"] / (js["mgg"] * 52.18)
        R = [r for _, r in tr]
        if len(R) >= 5:
            sd = max(0.8, (sum((x - sum(R) / len(R)) ** 2 for x in R) / (len(R) - 1)) ** 0.5)
            z = (sum(R) - len(R) * m) / (sd * math.sqrt(len(R)))
            butir["B5"] = (("ok" if z >= -2 else "gagal"), f"live {sum(R):+.2f}R vs ekspektasi {len(R) * m:+.2f}R (z {z:+.2f})",
                           "" if z >= -2 else "audit penyebab live di bawah ekspektasi (data, eksekusi, rezim) sebelum automation")
        else:
            butir["B5"] = ("belum", f"baru {len(R)} trade live sejak versi ini", "tunggu ≥ 5 trade")
    else:
        butir["B5"] = ("belum", "statistik backtest juara belum ada", "jalankan saringan malam")
    # B6 replay
    rp = KL.replay_ok(b)
    butir["B6"] = ("ok", "live = replay", "") if rp else \
        ("gagal" if rp is False else "belum", "replay harian BEDA/GAGAL" if rp is False else "replay belum terbaca",
         "manajer: samakan mesin live & riset (lihat riset/harian/%s.md)" % b)
    # C7-C9 dari pengawas & status
    al = (jl(f"riset/{b}/alarm.json", {}) or {}).get("alarm", [])
    dat = [a for a in al if a.startswith("DATA") and "diisi Dukascopy" not in a]   # lubang yang sudah diisi otomatis (#97) bukan celah
    mac = [a for a in al if a.startswith("BOT")]
    butir["C7"] = ("ok", "data bersih (pengawas)", "") if not dat else ("gagal", dat[0][:110], "perbaiki sumber data (pengawas DATA)")
    butir["C8"] = ("ok", "bot jalan normal", "") if not mac else ("gagal", mac[0][:110], "cek workflow bot / cron-job.org")
    blk = [x for x in st.get("blocker", []) if x.get("status") == "menunggu"]
    butir["C9"] = ("ok", "tanpa blocker menunggu", "") if not blk else \
        ("gagal", f"{len(blk)} blocker menunggu: {blk[0].get('judul', '')[:70]}", "jawab blocker di chat project Trading Bot")
    # D10 infrastruktur
    eks = cfg.get("eksekutor"); ada = bool(eks) and os.path.exists(os.path.join(REPO, eks))
    tempat = cfg.get("tempat_jalan_siap")
    if ada and cfg.get("eksekutor_teruji") and tempat:
        butir["D10"] = ("ok", f"{eks} teruji, tempat jalan siap", "")
    else:
        kurang = ([] if ada else [f"kode eksekusi ({cfg.get('jenis', '?')}) belum ada di repo"]) + \
                 ([] if cfg.get("eksekutor_teruji") else ["belum diuji akun demo/mode cek"]) + ([] if tempat else [cfg.get("catatan_tempat", "tempat jalan (VPS) belum ada")])
        butir["D10"] = ("gagal", "; ".join(kurang), "siapkan bagian yang kurang, lalu perbarui riset/auditor/infrastruktur.json")
    # D11 ukuran & pengaman
    if cfg.get("ukuran_minimum_ok") and cfg.get("pengaman_ok"):
        butir["D11"] = ("ok", "ukuran minimum broker & pengaman terverifikasi", "")
    else:
        butir["D11"] = ("belum", "ukuran minimum broker vs saldo/risiko & pengaman (batas rugi, STOP) belum diverifikasi",
                        f"verifikasi dengan saldo akun ({cfg.get('saldo', '?')}) dan isi infrastruktur.json")
    gagal = [k for k, v in butir.items() if v[0] != "ok"]
    if not gagal: vonis = "LAYAK"
    elif all(k in ("D10", "D11") for k in gagal): vonis = "LAYAK-SETELAH-INFRASTRUKTUR"
    else: vonis = "BELUM"
    if vonis == "BELUM":
        if any(k.startswith("A") or k in ("B5", "B6", "C7", "C8") for k in gagal):
            perk = "setelah celah " + ", ".join(k for k in gagal if not k.startswith("D") and k != "B4") + " ditambal" + \
                   (f"; uji maju paling cepat {est:%d %b %Y}" if est else "")
        elif est: perk = f"paling cepat {est:%d %b %Y} (uji maju) + infrastruktur"
        else: perk = "setelah uji maju cukup"
    else:
        perk = "sekarang" if vonis == "LAYAK" else "segera setelah infrastruktur siap"
    return dict(nama=NAMA[b], vonis=vonis, butir={k: dict(status=v[0], bukti=v[1], tindakan=v[2]) for k, v in butir.items()},
                celah=gagal, perkiraan=perk)


def main():
    data = jl("docs/data.json", {}) or {}; infra = jl("riset/auditor/infrastruktur.json", {}) or {}
    lama = jl("riset/auditor/vonis.json", {}) or {}
    hasil = {b: cek_bot(b, data, infra) for b in BOTS}
    baru = {"_catatan": "Vonis auditor kode (riset/auditor/auditor.py), diperbarui tiap malam.",
            "tanggal": SEKARANG.strftime("%Y-%m-%d %H:%M WIB"), "bot": hasil}
    # laporan lengkap
    L = [f"# Audit kelayakan automation trading · {SEKARANG:%d %b %Y %H:%M} WIB", "",
         "| Bot | Vonis | Celah | Perkiraan |", "|---|---|---|---|"]
    for b, h in hasil.items():
        L.append(f"| {h['nama']} | {h['vonis']} | {', '.join(h['celah']) or '-'} | {h['perkiraan']} |")
    for b, h in hasil.items():
        L += ["", f"## {h['nama']} — {h['vonis']}", "| Butir | Status | Bukti | Tindakan |", "|---|---|---|---|"]
        for k, v in h["butir"].items():
            L.append(f"| {k} | {'✅' if v['status'] == 'ok' else ('❌' if v['status'] == 'gagal' else '⏳')} | {v['bukti']} | {v['tindakan']} |")
    os.makedirs(os.path.join(REPO, "riset", "laporan", "auditor"), exist_ok=True)
    open(os.path.join(REPO, "riset", "laporan", "auditor", "audit-terbaru.md"), "w", encoding="utf-8").write("\n".join(L) + "\n")
    # pesan Telegram: LAYAK baru (segera) · ringkasan celah tiap Kamis atau bila vonis/celah berubah
    lb = lama.get("bot") or {}
    pesan = []
    for b, h in hasil.items():
        if h["vonis"] == "LAYAK" and (lb.get(b) or {}).get("vonis") != "LAYAK":
            pesan.append(f"🚀 <b>{h['nama']} LAYAK DIAJUKAN KE AUTOMATION TRADING</b>\nSemua 11 butir audit lolos. Saran: mulai dengan "
                         "risiko/lot minimum selama 2 minggu, lalu naikkan bertahap. Balas di chat project Trading Bot untuk memulai.")
    berubah = any(((lb.get(b) or {}).get("vonis"), (lb.get(b) or {}).get("celah")) != (h["vonis"], h["celah"]) for b, h in hasil.items())
    if pesan or berubah or SEKARANG.weekday() == 3:
        R = ["🧾 <b>AUDIT KELAYAKAN AUTOMATION</b>"] + pesan
        for b, h in hasil.items():
            ikon = {"LAYAK": "🟢", "LAYAK-SETELAH-INFRASTRUKTUR": "🟡"}.get(h["vonis"], "🔴")
            R.append(f"\n{ikon} <b>{h['nama']}</b>: {h['vonis']} · {h['perkiraan']}")
            for k in h["celah"][:5]:
                v = h["butir"][k]; R.append(f"• {k} {v['bukti']}" + (f" → {v['tindakan']}" if v["tindakan"] else ""))
        import html
        teks = "\n".join(R)
        teks = teks.replace("<b>", "\x00b").replace("</b>", "\x00/b")
        teks = html.escape(teks, quote=False).replace("\x00b", "<b>").replace("\x00/b", "</b>")
        open(os.path.join(REPO, "riset", "harian", "AUDITOR.txt"), "w", encoding="utf-8").write(teks[:3900])
    elif os.path.exists(os.path.join(REPO, "riset", "harian", "AUDITOR.txt")):
        os.remove(os.path.join(REPO, "riset", "harian", "AUDITOR.txt"))
    json.dump(baru, open(os.path.join(REPO, "riset", "auditor", "vonis.json"), "w"), indent=1, ensure_ascii=False)
    for b, h in hasil.items(): print(f"{h['nama']}: {h['vonis']} · celah {h['celah']} · {h['perkiraan']}")


if __name__ == "__main__":
    main()
