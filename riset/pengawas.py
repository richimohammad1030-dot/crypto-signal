"""PENGAWAS HARIAN (pemilik 30 Nov 2026: "tidak ada yang terlewat, tidak ada waktu nganggur"). Dijalankan workflow Rutinitas
Harian setelah riset/harian.py & kelayakan.py. Memeriksa SEMUA bot dan menulis:
  riset/pengawas.json         status lengkap + id alarm yang sudah dikirim (dibaca dashboard & sesi riset)
  riset/<bot>/alarm.json      alarm aktif bot itu -> sesi riset WAJIB menangani di awal sesi (ATURAN_BERSAMA H)
  riset/harian/PENGAWAS.txt   ringkasan harian ke Telegram pribadi pemilik (selalu dikirim; alarm baru ditandai 🔴)
Pemeriksaan:
  A. Data: XAU Setra (21 hari) vs Dukascopy (korelasi return, selisih harga, candle per hari bursa) · FX Dukascopy (candle per
     hari, umur candle terakhir) · umur state tiap bot (bot berhenti jalan?).
  B. Kinerja live per strategi: rugi 2 minggu berturut-turut (>= 2 trade/minggu) = WAJIB AKSI; minggu ini vs minggu lalu.
  C. Blocker menunggu jawaban pemilik (status.json) -> dikirim sekali per blocker baru.
  D. Mesin malam: saringan 0 varian = MENGANGGUR; penantang P >= 0,90 (signifikansi.json) = SIAP diproses.
  E. Sesi riset terlambat: laporan terakhir > 5 hari (jadwal 2x/minggu per bot).
Pemakaian: python riset/pengawas.py <repo> [data_dir]"""
import datetime as dt, glob, gzip, html, json, os, re, sys, time
import numpy as np
REPO = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else ".")
sys.path.insert(0, REPO)
import libur                                       # 26 Des 2026: hari libur pasar bukan "data bolong" / "bot berhenti"
DATA = sys.argv[2] if len(sys.argv) > 2 else "/tmp/data"
WIB = dt.timezone(dt.timedelta(hours=7)); NOW = time.time()
BOTS = ("xau", "fx", "crypto", "intraday")
NAMA = {"xau": "XAU", "fx": "FX", "crypto": "Crypto swing", "intraday": "Crypto intraday"}
STATE = {"xau": "gold_state.json", "fx": "fx_state.json", "crypto": "state.json", "intraday": "intraday_state.json"}
alarm = {b: [] for b in BOTS}; info = {b: [] for b in BOTS}


def jl(p, d=None):
    try: return json.load(open(p))
    except Exception: return d


def hari_bursa(d, b): return time.gmtime(d * 86400).tm_wday < 5 and not libur.nama_utc(b, d * 86400)


def min_candle(d): return 15 if time.gmtime(d * 86400)[1:3] == (12, 24) else 20      # 24 Des pasar tutup lebih awal


def candle_terakhir(b, now):
    """Open candle jam kerja terakhir yang seharusnya sudah diproses bot XAU/FX (Sen-Jum 00:00-15:00 UTC, bukan hari libur)."""
    k = int(now) // 3600 * 3600 - 3600
    while time.gmtime(k).tm_wday > 4 or time.gmtime(k).tm_hour > 15 or libur.nama_utc(b, k): k -= 3600
    return k


# ---------------- A. data ----------------
def cek_data():
    # XAU (21 Des 2026: Setra dihapus) -> cek kelengkapan Dukascopy 21 hari (bot = Dukascopy + selisih Exness)
    k = jl(os.path.join(DATA, "xau_panjang.json"))
    if k:
        n = {}
        for x in k:
            if x[0] >= NOW - 22 * 86400: n[x[0] // 86400] = n.get(x[0] // 86400, 0) + 1
        kurang = [d for d in range(int(NOW // 86400) - 21, int(NOW // 86400) - 1) if hari_bursa(d, "xau") and n.get(d, 0) < min_candle(d)]
        info["xau"].append(f"data Dukascopy XAU 21 hari: {len(kurang)} hari bursa < 20 candle")
        if kurang: alarm["xau"].append(f"DATA: Dukascopy XAU bolong {len(kurang)} hari bursa: "
                                       + ", ".join(time.strftime("%d %b", time.gmtime(d * 86400)) for d in kurang[-6:]))
    # FX: repo + cache
    cache = jl(os.path.join(REPO, "fx_cache.json"), {}) or {}
    for p in ("EURUSD", "GBPUSD", "USDJPY", "AUDUSD", "USDCAD", "USDCHF", "NZDUSD"):
        rows = []
        for f in sorted(glob.glob(os.path.join(REPO, "forex_major", "data", f"{p}_h1_*.json.gz")))[-2:]: rows += json.load(gzip.open(f, "rt"))
        rows += cache.get(p, [])
        if not rows: alarm["fx"].append(f"DATA: {p} tanpa data"); continue
        n = {}
        for x in rows: n[x[0] // 86400] = n.get(x[0] // 86400, 0) + 1
        # 18 Des 2026: hanya hari yang SEHARUSNYA sudah lengkap di data bot. Bot FX tidak jalan 23:39-07:39 WIB, jadi saat
        # pengawas jalan (07:02 WIB) candle 16:00-23:00 UTC kemarin memang belum diunduh -> dulu alarm palsu tiap pagi.
        akhir = (max(x[0] for x in rows) + 3600) // 86400
        kurang = [d for d in range(int(NOW // 86400) - 10, min(int(NOW // 86400), akhir)) if hari_bursa(d, "fx") and n.get(d, 0) < min_candle(d)]
        if kurang: alarm["fx"].append(f"DATA: {p} kurang candle di {len(kurang)} hari bursa ("
                                      + ", ".join(time.strftime("%d %b", time.gmtime(d * 86400)) for d in kurang[-4:]) + ")")
    # umur state (bot berhenti?)
    w = time.gmtime(NOW)
    pasar = w.tm_wday < 5
    for b in BOTS:
        st = jl(os.path.join(REPO, STATE[b]), {}) or {}
        lt = st.get("last_ts") or st.get("last_t") or st.get("last") or 0
        batas = {"xau": 6, "fx": 6, "crypto": 6, "intraday": 3}[b] * 3600
        if b in ("crypto", "intraday"):
            harap = NOW - 3600
        else:
            # XAU & FX hanya jalan Senin-Jumat 07-23 WIB (candle open 00:00-15:00 UTC). Umur dihitung terhadap candle jam
            # kerja terakhir yang seharusnya sudah diproses (dulu: NOW - lt -> alarm palsu "tidak maju 8 jam" tiap pagi).
            harap = candle_terakhir(b, NOW)
        if lt and harap - lt > batas:
            alarm[b].append(f"BOT: state tidak maju {(harap - lt) / 3600:.0f} jam kerja (bot berhenti / data macet?)")


# ---------------- B. kinerja live per strategi ----------------
def trades(b):
    h = (jl(os.path.join(REPO, STATE[b]), {}) or {}).get("hist", [])
    if b == "intraday": return [(x[4], x[7], f"modul {x[1]}") for x in h if len(x) > 7]
    if b == "crypto": return [(x[3], x[6], "BUY" if x[1] == 1 else "SELL") for x in h if len(x) > 6]
    return [(x[3], x[6], x[7] if len(x) > 7 else "?") for x in h if len(x) > 6]


def cek_kinerja():
    senin = dt.datetime.now(WIB).replace(hour=0, minute=0, second=0, microsecond=0)
    senin -= dt.timedelta(days=senin.weekday()); s0 = senin.timestamp()
    W = [(s0 - 14 * 86400, s0 - 7 * 86400), (s0 - 7 * 86400, s0), (s0, NOW)]
    for b in BOTS:
        tr = trades(b)
        if not tr: continue
        R = [sum(r for t, r, _ in tr if a <= t < z) for a, z in W]
        info[b].append(f"live: minggu lalu {R[1]:+.2f}R · minggu ini {R[2]:+.2f}R")
        for st in sorted({x[2] for x in tr}):
            per = [[r for t, r, s in tr if s == st and a <= t < z] for a, z in W[:2]]
            if all(len(p) >= 2 and sum(p) < 0 for p in per):
                alarm[b].append(f"KINERJA: {st} rugi 2 minggu berturut-turut ({sum(per[0]):+.2f}R, {sum(per[1]):+.2f}R) → WAJIB AKSI "
                                "(audit, kecilkan/ganti, aturan H)")


# ---------------- C. blocker ----------------
def cek_blocker():
    for b in BOTS:
        for x in (jl(os.path.join(REPO, "riset", b, "status.json"), {}) or {}).get("blocker", []):
            if x.get("status") == "menunggu":
                alarm[b].append(f"BLOCKER menunggu jawaban Anda: {x.get('judul')} (id {x.get('id')}) — jawab di chat project Trading Bot")


# ---------------- D. mesin malam ----------------
def cek_massal():
    for b in BOTS:
        t = open(os.path.join(REPO, "riset", b, "massal", "terbaru.md"), encoding="utf-8").read() \
            if os.path.exists(os.path.join(REPO, "riset", b, "massal", "terbaru.md")) else ""
        m = re.search(r"Varian diuji malam ini: (\d+)", t)
        if m:
            info[b].append(f"saringan malam: {m.group(1)} varian")
            if m.group(1) == "0": alarm[b].append("MESIN MALAM MENGANGGUR: 0 varian diuji → tambah keluarga ide / cek keluarga ACAK")
        g = re.search(r"Keluarga GAGAL malam ini: (.+)", t)
        if g: alarm[b].append(f"MESIN MALAM: keluarga gagal → {g.group(1)[:160]}")
        sig = jl(os.path.join(REPO, "riset", b, "massal", "signifikansi.json"), {}) or {}
        siap = [n for n, v in sig.items() if v.get("siap") and v.get("tanggal", "") >= (dt.date.today() - dt.timedelta(days=2)).isoformat()]
        if siap: alarm[b].append(f"PENANTANG SIAP ({len(siap)}, P ≥ 0,90): {siap[0][:70]} → sesi berikutnya WAJIB walk-forward + bayangan")


# ---------------- E. sesi riset ----------------
def cek_sesi():
    for b in BOTS:
        # 23 Des 2026: sesi riset Duet menulis YYYY-MM-DD.txt (tanpa awalan "riset-") -> semua laporan bertanggal dihitung
        tgs = [m.group(1) for f in glob.glob(os.path.join(REPO, "riset", "laporan", b, "*")) if (m := re.search(r"(\d{4}-\d{2}-\d{2})", os.path.basename(f)))]
        if not tgs: alarm[b].append("SESI: belum ada laporan riset"); continue
        tg = max(tgs)
        umur = (dt.date.today() - dt.date.fromisoformat(tg)).days
        info[b].append(f"sesi riset terakhir {tg}")
        jeda = b in ("crypto", "intraday") and dt.date.today() < dt.date(2027, 1, 6)      # sesi 2 bot ini dijeda pemilik s.d. 31 Des
        if umur > 5 and not jeda: alarm[b].append(f"SESI RISET TERLAMBAT: laporan terakhir {umur} hari lalu (jadwal 2x/minggu) → cek scheduled task")


def main():
    for f in (cek_data, cek_kinerja, cek_blocker, cek_massal, cek_sesi):
        try: f()
        except Exception as e: alarm["xau" if f is cek_data else BOTS[0]].append(f"pengawas {f.__name__} gagal: {e}")
    p = os.path.join(REPO, "riset", "pengawas.json"); lama = jl(p, {}) or {}
    dikirim = set(lama.get("dikirim", []))
    baru_semua = []
    L = [f"🛰 <b>PENGAWAS HARIAN</b> · {dt.datetime.now(WIB):%a %d %b %H:%M} WIB"]
    for b in BOTS:
        for a in alarm[b]:
            k = f"{b}|{re.sub(r'[-+]?[0-9.,]+', '#', a)[:90]}"
            if k not in dikirim: baru_semua.append(k)
        json.dump({"tanggal": dt.date.today().isoformat(), "alarm": alarm[b], "info": info[b]},
                  open(os.path.join(REPO, "riset", b, "alarm.json"), "w"), indent=1, ensure_ascii=False)
        tanda = "✅" if not alarm[b] else "🟠"
        L.append(f"\n{tanda} <b>{NAMA[b]}</b> · " + html.escape(" · ".join(info[b]), quote=False))
        for a in alarm[b]:
            k = f"{b}|{re.sub(r'[-+]?[0-9.,]+', '#', a)[:90]}"
            L.append(("🔴 BARU " if k not in dikirim else "• ") + html.escape(a, quote=False))
    kl = jl(os.path.join(REPO, "riset", "kelayakan.json"), {}) or {}
    layak = [v["nama"] for v in (kl.get("bot") or {}).values() if v.get("layak")]
    L.append("\n🚀 Layak automation: " + (", ".join(layak) if layak else "belum ada"))
    json.dump({"diperbarui": dt.datetime.now(WIB).strftime("%Y-%m-%d %H:%M"), "alarm": alarm, "info": info,
               "dikirim": sorted(dikirim | set(baru_semua))[-300:]}, open(p, "w"), indent=1, ensure_ascii=False)
    open(os.path.join(REPO, "riset", "harian", "PENGAWAS.txt"), "w", encoding="utf-8").write("\n".join(L)[:3900])
    print("\n".join(L))


if __name__ == "__main__":
    main()
