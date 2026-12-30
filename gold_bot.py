"""
Bot sinyal "Gold Daily Straddle" (XAUUSD) -> channel Telegram khusus XAU.

Aturan (versi MULTI-STRATEGI, live mulai 2 Nov 2026; chart H1; riset/xau/STRATEGI.md). Jam sinyal 07:00 & tutup 23:00 WIB
= aturan tetap pemilik. Posisi utama maks 1 per hari (dipilih jam 07:00) + revenge (R) setelah SL -> maks 2 posisi/hari:
A) MEAN REVERSION (prioritas): RSI(2) H1 close 07:00 <= MR_BUY (43,76) -> BUY market; >= MR_SELL (85) -> SELL market (masuk di open candle
   berikutnya). SL = 3 x ATR(14) H1, tanpa TP, ditutup 23:00 WIB.
B) BREAKOUT SEARAH TREN (K6), bila RSI(2) tidak ekstrem:
- 07:00 WIB (candle H1 yang close 07:00): range = high & low 3 candle H1 terakhir.
- Tren = close 07:00 vs EMA200 H1. Tren naik -> ORDER UTAMA BUY STOP di high range, BATAS BATAL di low range;
  tren turun -> ORDER UTAMA SELL STOP di low range, BATAS BATAL di high range.
- Jika harga menyentuh batas batal lebih dulu, order utama dibatalkan dan hari itu tidak ada trade (riset: ide #22 "K6",
  sama persis dengan OCO 2 sisi yang melewati hari bila sisi lawan tren terisi duluan).
- SL = 1,5 x ATR(14) dari entry. TP = 4R (6 x ATR).
- 23:00 WIB: order yang belum terisi dibatalkan, posisi yang masih terbuka ditutup.
HIBRIDA (ide #42b, live mulai 6 Nov 2026): tren harian = close H1 07:00 vs SMA 100 close 07:00 terakhir (TREND_D1_N).
   Tren NAIK (atau riwayat < 100 hari) -> ambang A di atas. Tren TURUN -> cermin: SELL bila RSI(2) >= MR_SELL_TURUN (70),
   BUY hanya bila RSI(2) <= MR_BUY_TURUN (15). Riwayat close 07:00 disimpan di state["c07"] (bibit gold_c07_seed.json).
C) SUSULAN (ide #37, live mulai 6 Nov 2026), hanya pada hari K6 dilewati (batas batal tersentuh): di candle pertama yang close
   09:00/11:00/.../21:00 WIB sejak batas batal tersentuh, RSI(2) H1 <= SUS_BUY -> BUY market; >= SUS_SELL -> SELL market
   (masuk di open candle berikutnya). Tidak ekstrem -> hari itu tetap tanpa trade (hanya 1 kali keputusan).
   SL = 3 x ATR(14) H1, TP = 1R, ditutup 23:00 WIB. Live: keputusan yang baru diproses >= 1 jam setelah candle close
   tidak dikirim & tidak dicatat (harga masuk sudah lewat).
0) KOMBINASI (ide #58, live mulai 11 Nov 2026, PRIORITAS UTAMA): pada candle 07:00, bila Alligator (SMMA 13/8/5 tergeser 8/5/3),
   histogram MACD 12/26/9, dan RSI(2) (<= 30 BUY / >= 70 SELL) sepakat arah -> market, SL 1,5 x ATR(14), tanpa TP, tutup 23:00.
   Hari kombinasi: MR & K6 tidak dipasang.
R) REVENGE (pemilik 30 Nov 2026, aturan baku SEMUA mesin XAU termasuk OCO): posisi nyata (bukan revenge) kena SL sebelum candle
   23:00 -> di candle keputusan pertama (close 09/11/.../21 WIB) pada/setelah candle SL; bila candle itu close <= 15:00 WIB ->
   market BERBALIK arah di open berikutnya, SL 4 x ATR(14), TP 3R, bobot risiko = bobot posisi asal, tutup 23:00.
   Maks 2 posisi/hari (posisi utama + revenge). Acuan riset/xau/eksperimen/mesin_v2.revenge.
Bot hanya membaca data publik & mengirim pesan; tidak punya akses ke akun broker.
"""
import bisect, json, os, sys, time, urllib.request, datetime as dt
from zoneinfo import ZoneInfo
NY = ZoneInfo("America/New_York")      # jam pasar emas: buka Minggu 18:00 ET, tutup Jumat 17:00 ET, istirahat harian 17:00-18:00 ET

HERE = os.path.dirname(os.path.abspath(__file__))
STATE_FILE = os.path.join(HERE, "gold_state.json")
CRYPTO_STATE = os.path.join(HERE, "state.json")       # tempat id channel XAU disimpan oleh pemroses perintah
RANGE_N, SL_ATR, RR, ATR_N = 3, 1.5, 4.0, 14
TREND_EMA = 200        # EMA close H1 penentu arah order utama (K6)
MR_N, MR_BUY, MR_SELL, MR_SL_ATR = 2, 43.76, 85.0, 3.0   # MR_SELL 71,22 -> 85 sejak 6 Nov 2026 (ide #40): RSI 71-85 -> K6
KOMBO_RSI_BUY, KOMBO_RSI_SELL, KOMBO_SL_ATR = 30.0, 70.0, 2.0   # ide #58; SL 1,5 -> 2,0 ATR sejak 30 Nov 2026 (v2, ide #94)
TREND_D1_N, MR_SELL_TURUN, MR_BUY_TURUN = 100, 70.0, 15.0   # hibrida ide #42b (cermin Connors saat tren harian turun)
C07_SEED = os.path.join(HERE, "gold_c07_seed.json")          # riwayat close 07:00 WIB (bibit SMA 100 hari; Setra lama = harga Exness)
STALE_S = 2 * 3600     # data dianggap macet bila candle H1 terakhir yang close lebih tua dari 2 jam (hari bursa)
LATE_S = 3 * 3600      # sinyal 07:00 dianggap TERLAMBAT bila baru diproses >= 10:00 WIB (close candle + 3 jam): tidak dicatat
SUS_BUY, SUS_SELL, SUS_SL_ATR, SUS_TP_R = 25.41, 77.10, 3.0, 1.0   # susulan: kuantil 35%/65% RSI(2) jam keputusan 2015-2021
SUS_JAM_UTC = (1, 3, 5, 7, 9, 11, 13)   # jam BUKA candle H1 (UTC) yang close 09:00, 11:00, ..., 21:00 WIB
SUS_LATE_S = 3600      # keputusan susulan TERLAMBAT bila diproses >= 1 jam setelah candle keputusan close
REV_SL_ATR, REV_TP_R, REV_JAM_MAKS = 4.0, 3.0, 7   # revenge: SL ATR, TP R, jam BUKA candle keputusan terakhir (UTC, close 15:00 WIB)
PLACE_HOUR_UTC = 23     # jam BUKA candle H1 (UTC) yang close 07:00 WIB
# ---- v2 (#93v2 + OCO adaptif, dipasang pemilik 27 Nov 2026; acuan riset/xau/eksperimen/mesin_v2.py) ----
V2_FILE = os.path.join(HERE, "gold_v2.json")   # tabel ambang ER20 per tahun + bibit trade bayangan (dibuat riset)
V2_BIAYA = 0.40
V2_W_REZ = 0.5                                  # MR / K6 0,5x bila ER20 > ambang tahun itu (rezim tren efisien)
V2_MON = (365, 1.0, 0.5, 20)                   # monitor per strategi: hari, ambang PF, bobot, min trade
V2_OCO = (365, float("inf"), 8)                 # 21 Des 2026 (audit, perintah pemilik): OCO adaptif DIMATIKAN -> selalu mesin dasar.
# Sebelumnya ambang PF 1,2: OCO aktif sejak 30 Nov dan rugi -6,0R/15 trade (WR 20%); 2005-2026 lapisan OCO netral (+0,1 R/thn,
# DD & tahun minus sama). OCO tetap disimulasikan di bayangan (sh) untuk dipantau; menyalakan lagi = ubah ambang ini + mesin_v2.
CLOSE_HOUR_UTC = 15     # jam BUKA candle H1 (UTC) yang close 23:00 WIB
SYM = "XAUUSD"
LINE = "━━━━━━━━━━━━━━━━━━"

sys.path.insert(0, HERE)
from signal_bot import tg_send, http_json, atr, upcoming_news          # pakai fungsi yang sama dengan bot crypto
import commands
import libur
import versi_2027 as versi


def ema(x, n):
    """EMA sederhana (nilai awal = data pertama); sama dengan riset/xau/eksperimen/audit_mesin.ema."""
    out, k, e = [], 2 / (n + 1), None
    for v in x:
        e = v if e is None else e + k * (v - e)
        out.append(e)
    return out


def smma(x, n):
    """SMMA (Wilder/Alligator), nilai awal = data pertama; sama dengan riset/xau/eksperimen/pustaka.smma."""
    out, v = [], None
    for z in x:
        v = z if v is None else (v * (n - 1) + z) / n
        out.append(v)
    return out


def rsi(x, n):
    """RSI Wilder rekursif (alpha 1/n, awal 0); sama dengan riset/xau/eksperimen/multi_mesin.rsi."""
    out, au, ad, a, prev = [], 0.0, 0.0, 1 / n, None
    for v in x:
        if prev is not None:
            d = v - prev
            au += a * ((d if d > 0 else 0.0) - au); ad += a * ((-d if d < 0 else 0.0) - ad)
        prev = v
        out.append(100 - 100 / (1 + au / max(ad, 1e-12)))
    return out


def fmt(p):
    return f"{p:,.2f}"


def wib(ts):
    return (dt.datetime.fromtimestamp(ts, dt.timezone.utc) + dt.timedelta(hours=7)).strftime("%a %d %b %H:%M WIB")


def _jam_tutup(k):
    """Candle H1 (open k, UTC) di jam pasar tutup/istirahat: 17:00 ET tiap hari, Jumat >= 17:00 ET s.d. Minggu < 18:00 ET.
    Candle seperti ini (mis. Jumat 21:00 UTC di musim panas AS) hanya berisi kuotasi spread lebar -> dibuang (ide #47)."""
    w = dt.datetime.fromtimestamp(k, dt.timezone.utc).astimezone(NY)
    if (w.month, w.day) == (12, 24) and w.hour >= 14: return True      # malam Natal tutup 13:45 ET (candle terakhir 18:00 UTC, sama tiap tahun 2015-2026)
    return w.hour == 17 or w.weekday() == 5 or (w.weekday() == 4 and w.hour >= 17) or (w.weekday() == 6 and w.hour < 18)


# 21 Des 2026 (pemilik): Setra tidak lagi gratis -> DIHAPUS. Sumber XAU: Dukascopy BID (utama) -> Hyperliquid xyz:GOLD -> Yahoo GC=F
# (keduanya dikalibrasi ke Dukascopy), lalu SEMUA harga digeser ke harga Exness (akun pemilik, Bid XAUUSDc).
# Kalibrasi lewat Claude in Chrome 21 Des 2026: 1.213 candle H1 Bid Exness WebTerminal (7 Okt - 21 Des) vs Dukascopy 888 candle
# tumpang tindih: Exness - Dukascopy median +0,165 USD (p10 -0,05 / p90 +0,33; per minggu +0,07..+0,22). Hyperliquid -1,44 (bergeser
# -0,56..-2,14 per minggu), Yahoo GC=F -16,4 -> hanya cadangan terkalibrasi. Setra lama = Exness -0,03 (sumber yang sama).
EXNESS_OFF = 0.17      # USD: harga Exness = Dukascopy BID + EXNESS_OFF (perbarui bila kalibrasi ulang menunjukkan selisih lain)


def fetch_xau(now=None):
    """Candle H1 XAU/USD (harga Exness). Riwayat JENDELA_HARI: Dukascopy BID dari file repo riset/data -> cache gold_cache.json
    -> file M1 harian; jam setelah candle terakhir: file tick per jam Dukascopy. Jam yang masih hilang diisi Hyperliquid/Yahoo
    (terkalibrasi ke Dukascopy). Return (rows [[open_s, o, h, l, c]], info dict)."""
    global _BATAS
    now = now or time.time(); mulai = time.time()
    try:                                       # batas waktu total: sisa jam diisi cadangan, run selalu selesai sebelum timeout workflow
        _BATAS = mulai + UNDUH_MAKS_S * 0.4
        rows, diisi, gagal = isi_lubang([], maks_s=UNDUH_MAKS_S * 0.4, now=now)
        _BATAS = mulai + UNDUH_MAKS_S
        ekor = fetch_dukascopy(rows[-1][0] if rows else now - 3 * 86400)
    finally:
        _BATAS = None
    print(f"Unduh Dukascopy XAU {time.time() - mulai:.0f} dtk (batas {UNDUH_MAKS_S:.0f})", flush=True)
    ada = {r[0] for r in rows}
    rows = sorted(rows + [c for c in ekor if c[0] not in ada], key=lambda r: r[0])
    pakai = {}; ujung = max(ada) if ada else 0
    try:
        rows, pakai = isi_cadangan(rows, now)
    except Exception as e:
        print("Cadangan Hyperliquid/Yahoo gagal:", e)
    # jam di ujung data yang tetap kosong setelah cadangan: potong di sana (tanpa lubang), run berikutnya melanjutkan
    lubang = [k for k in jam_hilang(rows, now) if k > ujung]
    if lubang: rows = [r for r in rows if r[0] < lubang[0]]
    rows = [[r[0]] + [round(v + EXNESS_OFF, 3) for v in r[1:5]] for r in rows if not _libur(r[0])]
    return rows, {"gagal_hari": gagal, "cadangan": pakai}


# 26 Des 2026: sejak Setra dihapus, 5 run XAU (22-25 Des) terhenti di batas 10 menit workflow karena server Dukascopy lambat / HTTP 503.
UNDUH_MAKS_S = float(os.environ.get("XAU_UNDUH_MAKS_S") or 240)   # batas total unduhan Dukascopy per run bot
_BATAS = None                                                     # jam berhenti (hanya di run bot; riset = None = tanpa batas)


def _duka_get(url, timeout=60, coba=6):
    """Isi berkas; b"" = tidak ada (404); None = gagal atau batas waktu run habis."""
    batas = _BATAS
    for k in range(coba):
        sisa = batas - time.time() if batas else 1e9
        if sisa <= 1: return None
        t = min(timeout, 20, sisa) if batas else timeout
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"}), timeout=t) as r:
                if not batas: return r.read()
                isi = b""                      # dibaca bertahap: kiriman yang menetes tidak boleh melewati batas waktu
                while (x := r.read1(65536)):
                    isi += x
                    if time.time() > batas: return None
                n = r.headers.get("Content-Length")
                if n and len(isi) != int(n): raise OSError(f"terpotong {len(isi)}/{n}")
                return isi
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return b""
            print("Dukascopy HTTP", e.code, url[-45:], flush=True); time.sleep(max(0, min(2 * (k + 1), batas - time.time() if batas else 1e9)))
        except Exception as e:
            print("Dukascopy gagal:", e, url[-45:], flush=True); time.sleep(max(0, min(2 * (k + 1), batas - time.time() if batas else 1e9)))
    return None


# ---- #97 (29-30 Nov 2026): API Setra kehilangan banyak candle Senin & Selasa di riwayat -> isi dari Dukascopy (BID, M1 harian) ----
ISI_FILE = os.path.join(HERE, "gold_cache.json")   # {hari_utc: [[open_s, o, h, l, c], ...]} candle Dukascopy pengisi lubang
ISI_MIN = 20                                       # hari bursa UTC dengan < 20 candle = bolong
# (definisi SETRA_HARI / JENDELA_HARI di bawah)


def _duka_hari_xau(day):
    """Candle H1 satu hari UTC dari file M1 harian Dukascopy XAUUSD. None = gagal jaringan, [] = belum terbit/kosong."""
    import lzma, struct
    t0 = int(day) * 86400; g = time.gmtime(t0)
    b = _duka_get(f"https://datafeed.dukascopy.com/datafeed/XAUUSD/{g.tm_year}/{g.tm_mon - 1:02d}/{g.tm_mday:02d}/BID_candles_min_1.bi5",
                  timeout=40, coba=3)
    if b is None: return None
    if not b: return []
    raw = lzma.decompress(b); bars = {}
    for i in range(len(raw) // 24):
        t, o, c, l, h, v = struct.unpack(">5if", raw[i * 24:(i + 1) * 24])
        if v <= 0 and o == c == l == h: continue
        k = (t0 + t) // 3600 * 3600
        if k not in bars: bars[k] = [k, o / 1000, h / 1000, l / 1000, c / 1000]
        else: x = bars[k]; x[2] = max(x[2], h / 1000); x[3] = min(x[3], l / 1000); x[4] = c / 1000
    return [bars[k] for k in sorted(bars) if not (bars[k][1] == bars[k][2] == bars[k][3] == bars[k][4])]


SETRA_HARI = 21        # jendela pengecekan jam hilang (nama lama dipertahankan; Setra sudah tidak dipakai sejak 21 Des 2026)
JENDELA_HARI = 70      # panjang riwayat H1 yang dipakai bot (indikator: EMA200 H1, Alligator, MACD, ER20)


def _repo_duka():
    import gzip
    p = os.path.join(HERE, "riset", "data", "xau_dukascopy_h1.json.gz")
    return json.load(gzip.open(p, "rt")) if os.path.exists(p) else []


def isi_lubang(rows, maks_s=240, now=None):
    """#97 (30 Nov 2026): data H1 bot = Dukascopy BID untuk semua hari yang lebih tua dari SETRA_HARI dan untuk hari bursa
    bolong (< ISI_MIN candle) + Setra untuk SETRA_HARI terakhir. Sumber Dukascopy: file repo riset/data (diperbarui rutinitas
    harian tiap bulan), lalu cache gold_cache.json, lalu unduh M1 harian. Return (rows_baru, hari_diisi, hari_gagal)."""
    now = now or time.time()
    potong = int((now - SETRA_HARI * 86400) // 86400) * 86400
    mulai = int((now - JENDELA_HARI * 86400) // 86400)
    setra = [r for r in rows if r[0] >= potong]
    cache = json.load(open(ISI_FILE)) if os.path.exists(ISI_FILE) else {}
    repo = {}
    for r in _repo_duka():
        if r[0] >= mulai * 86400 and not (r[1] == r[2] == r[3] == r[4]): repo.setdefault(r[0] // 86400, []).append(r)
    hitung = {}
    for r in setra: hitung[r[0] // 86400] = hitung.get(r[0] // 86400, 0) + 1
    ada = {r[0] for r in setra}; tambah, diisi, gagal = [], [], []; batas = time.time() + maks_s
    d1 = int(now // 86400)
    for d in range(mulai, d1):
        if d * 86400 >= potong and hitung.get(d, 0) >= ISI_MIN: continue
        isi = repo.get(d) or cache.get(str(d))
        if isi is None and time.gmtime(d * 86400).tm_wday == 5: continue             # Sabtu: pasar tutup
        if isi is None and time.gmtime(d * 86400).tm_wday == 4 and libur.nama_utc("xau", d * 86400): continue   # Jumat libur: tidak ada berkas
        if isi is None:
            isi = _duka_hari_xau(d) if time.time() < batas else None
            if isi is None: gagal.append(d); continue
            if isi: cache[str(d)] = isi                 # [] (belum terbit/libur) tidak disimpan -> dicoba lagi
        baru = [c for c in isi if c[0] not in ada]
        if baru:
            tambah += baru
            if d * 86400 >= potong: diisi.append(d)
    cache = {k: v for k, v in cache.items() if int(k) >= mulai - 3}
    json.dump(cache, open(ISI_FILE, "w"))
    return sorted(setra + tambah, key=lambda r: r[0]), diisi, gagal

def _pasar_buka(k):
    """Jam (open candle k) di mana emas diperdagangkan (waktu New York, otomatis ikut pergantian musim)."""
    return not _jam_tutup(k)


def _tepi_pekan(k):
    """Jam yang bisa kosong/tipis: jam pertama setelah buka (18:00 ET) dan jam terakhir sebelum tutup harian (16:00 ET)."""
    w = dt.datetime.fromtimestamp(k, dt.timezone.utc).astimezone(NY)
    return w.hour in (16, 18)


JAM_FILE = os.path.join(HERE, "gold_jam.json")   # {open_s: [o, h, l, c]} candle tick per jam yang sudah pasti (26 Des 2026)


def _duka_jam_xau(k):
    """Candle H1 (open k) dari file tick per jam Dukascopy. None = gagal, [] = kosong/belum terbit."""
    import lzma, struct
    g = time.gmtime(k)
    b = _duka_get(f"https://datafeed.dukascopy.com/datafeed/XAUUSD/{g.tm_year}/{g.tm_mon - 1:02d}/{g.tm_mday:02d}/{g.tm_hour:02d}h_ticks.bi5")
    if b is None: return None
    raw = lzma.decompress(b) if b else b""
    bid = [struct.unpack(">3i2f", raw[i * 20:(i + 1) * 20])[2] / 1000 for i in range(len(raw) // 20)]
    return [k, bid[0], max(bid), min(bid), bid[-1]] if bid else []


def fetch_dukascopy(after_ts):
    """Ujung data (jam setelah riwayat harian): candle H1 XAU/USD Dukascopy (harga BID) yang sudah close dan open > after_ts.
    Hanya jam pasar buka (bukan libur) yang diminta. Hari lampau dengan > 8 jam dibutuhkan memakai file M1 harian; bila belum
    terbit atau gagal, dan untuk hari berjalan, file tick per jam. Riset: berhenti di jam pertama yang gagal agar tidak ada lubang.
    26 Des 2026: jam yang sudah terunduh disimpan di gold_jam.json (dulu tiap run mengunduh ulang seluruh hari) dan jam yang
    kurang diunduh 4 sekaligus. Di run bot (_BATAS terisi) jam yang gagal dilewati: fetch_xau mengisinya dari cadangan, dan memotong
    data di jam itu bila cadangan juga gagal."""
    from concurrent.futures import ThreadPoolExecutor
    now = time.time(); hari_ini = int(now // 86400); hidup = _BATAS is not None
    try: simpan = {int(k): v for k, v in json.load(open(JAM_FILE)).items()} if hidup and os.path.exists(JAM_FILE) else {}
    except Exception: simpan = {}
    out = {}; per_hari = {}
    for k in range(int(after_ts) // 3600 * 3600 + 3600, int(now) // 3600 * 3600, 3600):
        if k + 3600 <= now and _pasar_buka(k) and not _libur(k): per_hari.setdefault(k // 86400, []).append(k)
    jam = []
    for d in sorted(per_hari):
        kurang = [k for k in per_hari[d] if k not in simpan]
        m1 = _duka_hari_xau(d) if d < hari_ini and len(kurang) > 8 else None
        if m1: out.update({r[0]: r for r in m1})
        else: jam += per_hari[d]
    berhenti = []
    def ambil(k):
        if k in simpan: return [k, *simpan[k]]
        if any(b < k for b in berhenti): return None                                # hanya jam SESUDAH jam gagal; jam yang lebih awal tetap diselesaikan
        try: r = _duka_jam_xau(k)
        except Exception as e: print("Dukascopy rusak:", e, wib(k)); r = None
        if r is None and not hidup and not _tepi_pekan(k): berhenti.append(k)        # riset (tanpa batas waktu): jangan mencoba sisanya
        return r
    with ThreadPoolExecutor(4) as ex: hasil = dict(zip(jam, ex.map(ambil, jam)))
    if hidup:
        # hanya jam yang sudah close >= 1 jam: file tick jam terakhir bisa belum lengkap saat diunduh
        simpan.update({k: r[1:] for k, r in hasil.items() if r and now - (k + 3600) >= 3600})
        try: json.dump({str(k): simpan[k] for k in sorted(simpan) if k >= now - 5 * 86400}, open(JAM_FILE, "w"))
        except Exception as e: print("Simpan jam XAU gagal:", e)
    for k in jam:
        r = hasil[k]
        if r is None and not hidup and not _tepi_pekan(k):   # jam tepi akhir pekan (bisa kosong) gagal -> lewati, bukan lubang data
            out = {t: x for t, x in out.items() if t < k}; break
        if r: out[k] = r
    return [out[k] for k in sorted(out) if k > after_ts and k + 3600 <= now and not (out[k][1] == out[k][2] == out[k][3] == out[k][4])]


# Hari pasar emas tutup (libur.py: 25 Des, 1 Jan, Jumat Agung + pengganti): candle sumber 24 jam (Hyperliquid/Yahoo) tidak dipakai.
def _libur(k):
    """Candle (open k, UTC) di sesi libur? Hari bursa berganti 17:00 ET, jadi sesi libur mulai malam SEBELUMNYA: candle 23:00 UTC
    (= dasar sinyal 07:00 WIB) sudah termasuk libur, dan candle 23:00 UTC di tanggal libur sudah sesi berikutnya."""
    return libur.nama("xau", (dt.datetime.fromtimestamp(k, dt.timezone.utc).astimezone(NY) + dt.timedelta(hours=7)).date()) is not None


def jam_hilang(rows, now=None, hari=SETRA_HARI):
    """Jam pasar buka (bukan jam tepi pekan) dalam `hari` terakhir s.d. candle terakhir yang sudah close, yang tidak ada di rows.
    Hari lampau dengan < 10 candle (libur/bolong total) dilewati di sini; hari itu urusan isi_lubang (Dukascopy harian)."""
    now = now or time.time()
    ada = {r[0] for r in rows}
    hitung = {}
    for k in ada: hitung[k // 86400] = hitung.get(k // 86400, 0) + 1
    akhir = int(now) // 3600 * 3600 - 3600            # open candle terakhir yang sudah close
    hari_ini = int(now // 86400)
    out = []
    for k in range(int(now - hari * 86400) // 3600 * 3600, akhir + 1, 3600):
        if k in ada or _jam_tutup(k) or _tepi_pekan(k): continue
        if _libur(k): continue
        if k // 86400 < hari_ini - 1 and hitung.get(k // 86400, 0) < 10: continue
        out.append(k)
    return out


def isi_cadangan(rows, now=None):
    """Sumber ke-3 & ke-4 (cadangan.py): isi jam yang masih hilang setelah Dukascopy dengan Hyperliquid xyz:GOLD,
    lalu Yahoo GC=F; keduanya dikalibrasi ke data utama. Return (rows_baru, {sumber: jumlah candle})."""
    import cadangan
    pakai = {}
    hilang = jam_hilang(rows, now)
    for nama, ambil in (("Hyperliquid", lambda h: cadangan.hyperliquid("xyz:GOLD", min(h) - 5 * 86400, now)),
                        ("Yahoo GC=F", lambda h: cadangan.yahoo("GC=F", (time.time() - min(h)) / 86400 + 5, now))):
        if not hilang: break
        add = cadangan.isi_jam(rows, ambil(hilang), hilang, 3)
        if add:
            rows = sorted(rows + add, key=lambda r: r[0]); pakai[nama] = len(add)
            hilang = jam_hilang(rows, now)
    return rows, pakai


class GoldEngine:
    """Urutan per candle sama persis dengan backtest:
       1) order terisi?  2) posisi kena SL/TP?  3) jam tutup 23:00  4) jam pasang 07:00"""
    def __init__(self, state, notify, now=None, jenis="dasar", bobot=None):
        self.s, self.notify = state, notify
        self.trades = []
        self.now = now          # waktu nyata (live); None = replay/backtest (tidak ada aturan terlambat)
        self.jenis = jenis      # "dasar" (KOMBO/MR/K6/SUS) | "oco" (OCO 2 sisi lama, v2)
        self.bobot = bobot or (lambda strat, t07: (1.0, 1.0))

    def record(self, d, e, ex, r0, t0, t1, why, strat="K6", w=1.0, w_rez=1.0):
        R = (ex - e) * d / r0 if r0 else 0.0
        self.trades.append((t0, t1, d, e, ex, r0, strat))
        if strat != "REV" and why.startswith("kena SL") and (t1 // 3600) % 24 != CLOSE_HOUR_UTC:
            self.s["rev_wait"] = {"d": -d, "w": w, "w_rez": w_rez}      # R) revenge: tunggu jam keputusan berikutnya
        if self.s.get("v2") and strat == "REV":
            pass                 # revenge tidak masuk trade bayangan (monitor PF/aktivasi OCO = mesin tanpa revenge, sama dengan riset)
        elif self.s.get("v2"):   # sub-state v2: trade BAYANGAN (dipakai monitor PF / aktivasi OCO)
            self.s.setdefault("sh", []).append([int(t0), int(t1), strat, R, r0, w_rez])
        else:
            self.s.setdefault("hist", []).append(["XAU", d, t0, t1, e, ex, round(R, 3), strat])
        self.notify("exit", d=d, entry=e, exit=ex, R=R, t0=t0, t=t1, why=why, r0=r0, strat=strat, w=w)

    def step(self, i, T, O, H, L, C, A):
        s = self.s
        t, hr = T[i], (T[i] // 3600) % 24
        pend, pos = s.get("pend"), s.get("pos")
        # 1a) mean reversion / susulan: masuk market di open candle pertama setelah sinyal
        if pos is None and pend and pend.get("mode") in ("MR", "SUS", "KOMBO", "REV"):
            d, st = pend["d"], pend["mode"]; fill = O[i]; slp = fill - d * pend["dist"]
            tpp = fill + d * {"SUS": SUS_TP_R, "REV": REV_TP_R}[st] * pend["dist"] if st in ("SUS", "REV") else None
            s["pend"] = None
            w, wr = pend.get("w", 1.0), pend.get("w_rez", 1.0)
            s["pos"] = {"d": d, "e": fill, "sl": slp, "tp": tpp, "r0": pend["dist"], "t0": t, "strat": st, "w": w, "w_rez": wr}
            self.notify("fill", d=d, entry=fill, sl=slp, tp=tpp, t=t, strat=st, w=w)
            if (d == 1 and L[i] <= slp) or (d == -1 and H[i] >= slp):
                s["pos"] = None
                self.record(d, fill, slp, pend["dist"], t, t, "kena SL di candle yang sama", st, w, wr)
        # 1b) order stop K6 terisi? (BUY STOP dicek lebih dulu)
        elif pos is None and pend:
            b, sl_ = pend["buy"], pend["sell"]
            hit = None
            if H[i] >= b[0]:
                hit = (1, max(b[0], O[i]), b[1], b[2])
            elif L[i] <= sl_[0]:
                hit = (-1, min(sl_[0], O[i]), sl_[1], sl_[2])
            if hit and pend.get("main", hit[0]) != hit[0]:
                # K6: batas batal (sisi lawan tren) tersentuh lebih dulu -> order utama dibatalkan, hari dilewati
                s["pend"] = None
                self.notify("skip", d=hit[0], level=(b if hit[0] == 1 else sl_)[0], main=pend["main"], t=t)
                s["sus_wait"] = True          # C) tunggu jam keputusan susulan berikutnya
                hit = None
            if hit:
                d, fill, slp, tpp = hit
                r0 = abs(fill - slp)
                st, w, wr = pend.get("strat", "K6"), pend.get("w", 1.0), pend.get("w_rez", 1.0)
                s["pend"] = None
                s["pos"] = {"d": d, "e": fill, "sl": slp, "tp": tpp, "r0": r0, "t0": t, "strat": st, "w": w, "w_rez": wr}
                self.notify("fill", d=d, entry=fill, sl=slp, tp=tpp, t=t, strat=st, w=w)
                if (d == 1 and L[i] <= slp) or (d == -1 and H[i] >= slp):
                    s["pos"] = None
                    self.record(d, fill, slp, r0, t, t, "kena SL di candle yang sama", st, w, wr)
        # 2) kelola posisi (SL dicek lebih dulu dari TP)
        elif pos is not None and pos["t0"] < t:
            d, st = pos["d"], pos.get("strat", "K6")
            w, wr = pos.get("w", 1.0), pos.get("w_rez", 1.0)
            if (d == 1 and L[i] <= pos["sl"]) or (d == -1 and H[i] >= pos["sl"]):
                s["pos"] = None; self.record(d, pos["e"], pos["sl"], pos["r0"], pos["t0"], t, "kena SL", st, w, wr)
            elif pos.get("tp") is not None and ((d == 1 and H[i] >= pos["tp"]) or (d == -1 and L[i] <= pos["tp"])):
                s["pos"] = None; self.record(d, pos["e"], pos["tp"], pos["r0"], pos["t0"], t, "kena TP", st, w, wr)
        # 3) jam tutup 23:00 WIB
        if hr == CLOSE_HOUR_UTC:
            s.pop("sus_wait", None); s.pop("rev_wait", None)
            if s.get("pend"):
                s["pend"] = None
                self.notify("expire")
            if s.get("pos"):
                p = s["pos"]; s["pos"] = None
                self.record(p["d"], p["e"], C[i], p["r0"], p["t0"], t, "ditutup jam 23:00", p.get("strat", "K6"), p.get("w", 1.0), p.get("w_rez", 1.0))
        # 4) jam pasang 07:00 WIB
        if hr == PLACE_HOUR_UTC and s.get("pos") is None and self.now is not None and self.now - (t + 3600) >= LATE_S:
            # live: data candle 07:00 baru tersedia >= 10:00 WIB -> sinyal hari ini tidak dikirim & tidak dicatat
            self.notify("late", t=t)
        elif hr == PLACE_HOUR_UTC and s.get("pos") is None and self.jenis == "oco":
            s["t07"] = t
            hi, lo, a = max(H[i - RANGE_N + 1:i + 1]), min(L[i - RANGE_N + 1:i + 1]), A[i]
            if abs(hi - (hi - SL_ATR * a)) > 0.5:     # OCO 2 sisi (juara lama = audit_mesin.replay): tanpa sisi utama
                s["pend"] = {"buy": [hi, hi - SL_ATR * a, hi + RR * SL_ATR * a],
                             "sell": [lo, lo + SL_ATR * a, lo - RR * SL_ATR * a],
                             "t": t, "hi": hi, "lo": lo, "strat": "OCO", "w": 1.0, "w_rez": 1.0, "rsi": round(self.R2[i], 1)}
                self.notify("order", pend=s["pend"], t=t, price=C[i])
        elif hr == PLACE_HOUR_UTC and s.get("pos") is None:
            s["t07"] = t
            hi, lo, a = max(H[i - RANGE_N + 1:i + 1]), min(L[i - RANGE_N + 1:i + 1]), A[i]
            r2 = self.R2[i]
            ma = self.MA.get(t)
            turun = ma is not None and C[i] <= ma
            b_, s_ = (MR_BUY_TURUN, MR_SELL_TURUN) if turun else (MR_BUY, MR_SELL)
            kd = self.kombo(i)
            if kd:                                     # 0) KOMBINASI Alligator + MACD + RSI(2) sepakat (ide #58), prioritas utama
                if KOMBO_SL_ATR * a > 0.5:
                    w, wr = self.bobot("KOMBO", t)
                    s["pend"] = {"mode": "KOMBO", "d": kd, "dist": KOMBO_SL_ATR * a, "t": t, "rsi": round(r2, 1),
                                 "px": C[i], "a": a, "macd": round(self.MH[i], 3), "tren": 1 if C[i] > self.E[i] else -1,
                                 "w": w, "w_rez": wr}
                    self.notify("order", pend=s["pend"], t=t, price=C[i])
            elif r2 <= b_ or r2 >= s_:                   # A) mean reversion diprioritaskan; K6 tidak dipasang hari ini
                if MR_SL_ATR * a > 0.5:
                    d = 1 if r2 <= b_ else -1
                    w, wr = self.bobot("MR", t)
                    s["pend"] = {"mode": "MR", "d": d, "dist": MR_SL_ATR * a, "t": t, "rsi": round(r2, 1),
                                 "px": C[i], "a": a, "tren": 1 if C[i] > self.E[i] else -1,
                                 "d1": -1 if turun else 1, "ma": round(ma, 2) if ma is not None else None, "w": w, "w_rez": wr}
                    self.notify("order", pend=s["pend"], t=t, price=C[i])
            elif abs(hi - (hi - SL_ATR * a)) > 0.5:    # B) K6; sama dengan backtest: abaikan order dengan SL < 0,5 USD
                tren = 1 if C[i] > self.E[i] else -1
                w, wr = self.bobot("K6", t)
                s["pend"] = {"buy": [hi, hi - SL_ATR * a, hi + RR * SL_ATR * a],
                             "sell": [lo, lo + SL_ATR * a, lo - RR * SL_ATR * a],
                             "t": t, "hi": hi, "lo": lo, "main": tren, "ema": round(self.E[i], 2), "rsi": round(r2, 1),
                             "strat": "K6", "w": w, "w_rez": wr}
                self.notify("order", pend=s["pend"], t=t, price=C[i])
        # 5) susulan: satu kali keputusan di jam keputusan pertama setelah batas batal K6 tersentuh
        if s.get("sus_wait") and hr in SUS_JAM_UTC and s.get("pos") is None and s.get("pend") is None:
            s.pop("sus_wait", None)
            r2, a = self.R2[i], A[i]
            if (r2 <= SUS_BUY or r2 >= SUS_SELL) and SUS_SL_ATR * a > 0.5:
                if self.now is not None and self.now - (t + 3600) >= SUS_LATE_S:
                    self.notify("late", t=t, strat="SUS")
                else:
                    d = 1 if r2 <= SUS_BUY else -1
                    w, wr = self.bobot("SUS", s.get("t07", t))
                    s["pend"] = {"mode": "SUS", "d": d, "dist": SUS_SL_ATR * a, "t": t, "rsi": round(r2, 1),
                                 "px": C[i], "a": a, "tren": 1 if C[i] > self.E[i] else -1, "w": w, "w_rez": wr}
                    self.notify("order", pend=s["pend"], t=t, price=C[i])

        # 6) revenge: satu kali keputusan di jam keputusan pertama pada/setelah candle SL (close <= 15:00 WIB)
        rw = s.get("rev_wait")
        if rw and hr in SUS_JAM_UTC and s.get("pos") is None and s.get("pend") is None:
            s.pop("rev_wait", None)
            a = A[i]
            if hr <= REV_JAM_MAKS and REV_SL_ATR * a > 0.5:
                if self.now is not None and self.now - (t + 3600) >= SUS_LATE_S:
                    self.notify("late", t=t, strat="REV")
                else:
                    s["pend"] = {"mode": "REV", "d": rw["d"], "dist": REV_SL_ATR * a, "t": t, "rsi": round(self.R2[i], 1),
                                 "px": C[i], "a": a, "tren": 1 if C[i] > self.E[i] else -1, "w": rw["w"], "w_rez": rw["w_rez"]}
                    self.notify("order", pend=s["pend"], t=t, price=C[i])

    def kombo(self, i):
        """Arah kombinasi #58 bila Alligator, MACD, dan RSI(2) 30/70 sepakat; selain itu 0."""
        if i < 8:
            return 0
        jaw, teeth, lips = self.AL[0][i - 8], self.AL[1][i - 5], self.AL[2][i - 3]
        alg = 1 if lips > teeth > jaw else -1 if lips < teeth < jaw else 0
        mac = 1 if self.MH[i] > 0 else -1
        r = self.R2[i]
        rs = 1 if r <= KOMBO_RSI_BUY else -1 if r >= KOMBO_RSI_SELL else 0
        return alg if alg != 0 and alg == mac == rs else 0

    def run(self, rows, since):
        T, O, H, L, C, A = self.siapkan(rows)
        start = 250 if self.s.get("replay") else 50
        for i in range(start, len(rows)):
            if T[i] > since:
                self.step(i, T, O, H, L, C, A)
                self.s["last_ts"] = T[i]
        return C[-1] if C else None

    def siapkan(self, rows):
        T = [r[0] for r in rows]; O = [r[1] for r in rows]; H = [r[2] for r in rows]; L = [r[3] for r in rows]; C = [r[4] for r in rows]
        A = atr(H, L, C, ATR_N)
        self.E = ema(C, TREND_EMA)
        self.R2 = rsi(C, MR_N)
        # ide #58: Alligator (SMMA 13/8/5 harga median, tergeser 8/5/3) + histogram MACD 12/26/9
        mp = [(h + l) / 2 for h, l in zip(H, L)]
        self.AL = (smma(mp, 13), smma(mp, 8), smma(mp, 5))
        m_ = [a_ - b_ for a_, b_ in zip(ema(C, 12), ema(C, 26))]
        self.MH = [a_ - b_ for a_, b_ in zip(m_, ema(m_, 9))]
        # SMA 100 close 07:00 WIB (hibrida #42b): riwayat tersimpan (state/bibit) + candle 07:00 di rows; replay = rows saja
        c07 = {} if self.s.get("replay") else {int(k): v for k, v in (self.s.get("c07") or {}).items()}
        if not self.s.get("replay") and os.path.exists(C07_SEED):
            c07 = {**{int(k): v for k, v in json.load(open(C07_SEED)).items()}, **c07}
        for k in range(len(rows)):
            if (T[k] // 3600) % 24 == PLACE_HOUR_UTC: c07[int(T[k])] = C[k]
        ts_ = sorted(c07); vals = [c07[k] for k in ts_]; self.MA = {}
        for k in range(TREND_D1_N - 1, len(ts_)):
            self.MA[ts_[k]] = sum(vals[k - TREND_D1_N + 1:k + 1]) / TREND_D1_N
        if not self.s.get("replay"):
            self.s["c07"] = {str(k): c07[k] for k in ts_[-150:]}
        return T, O, H, L, C, A


class GoldV2:
    """v2 (#93v2 + OCO adaptif, 27 Nov 2026; acuan riset/xau/eksperimen/mesin_v2.py). Dua mesin berjalan BERSAMAAN tiap candle:
    mesin dasar (KOMBO/MR/K6/SUS) dan mesin OCO 2 sisi. Keduanya selalu disimulasikan (trade bayangan -> monitor PF & aktivasi
    OCO); hanya mesin AKTIF hari itu yang diteruskan ke Telegram & dicatat di hist. Aktif dipilih di candle 07:00:
    OCO bila PF bersih trade bayangan OCO yang tutup dalam 365 hari >= 1,2 (min 8), selain itu dasar.
    Bobot risiko trade dasar = w_rez (MR/K6 0,5x bila ER20 > ambang tahun itu) x w_mon (0,5x bila PF 365 hari strategi < 1,0)."""
    def __init__(self, state, notify, now=None):
        self.s, self.real, self.now = state, notify, now
        cfg = json.load(open(V2_FILE)) if os.path.exists(V2_FILE) else {}
        self.tabel = {int(k): v for k, v in (cfg.get("tabel") or {}).items()}
        rep = bool(state.get("replay"))
        if "v2_dasar" not in state:                       # migrasi dari mesin lama: lanjutkan order/posisi hari berjalan
            sd = {k: state[k] for k in ("pend", "pos", "sus_wait", "rev_wait", "c07") if state.get(k) is not None}
            if sd.get("pos") is not None:
                sd["pos"].setdefault("strat", "K6")
            state["v2_dasar"] = dict(sd, v2=True, sh=[]); state["v2_oco"] = {"v2": True, "sh": [], "migrasi": True}
        self.sd, self.so = state["v2_dasar"], state["v2_oco"]
        if rep: self.sd["replay"] = self.so["replay"] = True
        self.bib_d = [] if rep else (cfg.get("seed_dasar") or [])
        self.bib_o = [] if rep else (cfg.get("seed_oco") or [])
        self.ed = GoldEngine(self.sd, self._wrap("dasar"), None, "dasar", self.bobot)
        self.eo = GoldEngine(self.so, self._wrap("oco"), None, "oco")

    # ---- statistik bergulir dari trade bayangan ----
    @staticmethod
    def _pf(rs):
        p = sum(r for r in rs if r > 0); q = -sum(r for r in rs if r < 0)
        return p / q if q > 0 else float("inf")

    def _jendela(self, sh, t, hari, strat=None):
        lo = t - hari * 86400
        return [(x[3] - V2_BIAYA / x[4]) * (x[5] if strat else 1.0) for x in sh
                if lo <= x[1] < t and (strat is None or x[2] == strat) and x[4]]

    def oco_aktif(self, t07):
        hari, amb, nmin = V2_OCO
        rs = self._jendela(self.bib_o + self.so.get("sh", []), t07 + 3600, hari)
        return len(rs) >= nmin and self._pf(rs) >= amb

    def er20(self, t07):
        X = int(t07 // 86400); k = bisect.bisect_right(self.hari, X)
        if k < 21: return None
        dc = [self.tutup[d] for d in self.hari[k - 21:k]]
        s_ = sum(abs(dc[j + 1] - dc[j]) for j in range(20))
        return abs(dc[-1] - dc[0]) / s_ if s_ > 0 else 0.0

    def bobot(self, strat, t07):
        t_sig = t07 + 3600; w_rez = 1.0
        thr = self.tabel.get((dt.datetime.fromtimestamp(t_sig, dt.timezone.utc) + dt.timedelta(hours=7)).year) or [None, None]
        er = self.er20(t07)
        if er is not None:
            if strat == "MR" and thr[0] is not None and er > thr[0]: w_rez = V2_W_REZ
            if strat == "K6" and thr[1] is not None and er > thr[1]: w_rez = V2_W_REZ
        hari, amb, w_m, nmin = V2_MON
        rs = self._jendela(self.bib_d + self.sd.get("sh", []), t_sig, hari, strat)
        w_mon = w_m if (len(rs) >= nmin and self._pf(rs) < amb) else 1.0
        return w_rez * w_mon, w_rez

    # ---- penerusan ke Telegram: hanya mesin aktif hari itu ----
    def _wrap(self, jenis):
        def f(kind, **k):
            h = self.s.get("hari") or {"aktif": "dasar", "telat": False}
            if h.get("aktif") != jenis or h.get("telat"):
                return
            if kind == "order" and k["pend"].get("mode") in ("SUS", "REV") and self.now is not None and self.now - (k["t"] + 3600) >= SUS_LATE_S:
                h["telat"] = True; self.real("late", t=k["t"], strat=k["pend"]["mode"]); return
            if kind == "exit":
                w = k.get("w", 1.0)
                self.s.setdefault("hist", []).append(["XAU", k["d"], k["t0"], k["t"], k["entry"], k["exit"], round(k["R"] * w, 3),
                                                      k.get("strat", "K6"), w])
            self.real(kind, **k)
        return f

    def run(self, rows, since):
        T, O, H, L, C, A = self.ed.siapkan(rows)
        self.eo.R2 = self.ed.R2; self.eo.E = self.ed.E
        self.tutup = {}
        for r in rows: self.tutup[int(r[0] // 86400)] = r[4]
        self.hari = sorted(self.tutup)
        mulai_o = since
        if self.so.pop("migrasi", False):                 # mesin OCO baru: simulasikan hari berjalan sejak candle 07:00 terakhir
            j07 = [t for t in T if (t // 3600) % 24 == PLACE_HOUR_UTC and t <= since]
            mulai_o = j07[-1] - 1 if j07 else since
            if j07: self.s["hari"] = {"t07": j07[-1], "aktif": "dasar", "telat": False}
        start = 250 if self.s.get("replay") else 50
        for i in range(start, len(rows)):
            t = T[i]
            if t <= min(since, mulai_o): continue
            if t > since and (t // 3600) % 24 == PLACE_HOUR_UTC:
                telat = self.now is not None and self.now - (t + 3600) >= LATE_S
                self.s["hari"] = {"t07": t, "aktif": "oco" if self.oco_aktif(t) else "dasar", "telat": telat}
                if telat: self.real("late", t=t)
            if t > since: self.ed.step(i, T, O, H, L, C, A)
            self.eo.step(i, T, O, H, L, C, A)
            if t > since:
                self.s["last_ts"] = t
                if (t // 3600) % 24 == CLOSE_HOUR_UTC:      # hari tanpa candle 07:00 (libur) -> mesin dasar (sama dengan riset)
                    self.s["hari"] = {"t07": None, "aktif": "dasar", "telat": False}
        h = self.s.get("hari") or {}
        akt = self.so if h.get("aktif") == "oco" else self.sd
        self.s["pend"] = None if h.get("telat") else akt.get("pend")
        self.s["pos"] = None if h.get("telat") else akt.get("pos")
        for sub in (self.sd, self.so):                      # simpan 450 hari trade bayangan terakhir
            if sub.get("sh"): sub["sh"] = [x for x in sub["sh"] if x[1] >= (T[-1] - 450 * 86400)]
        return C[-1] if C else None


# Templat pesan ada di gold_templates.py


# ---------------------------------------------------------------- main
def send_health(state, start, end, jenis):
    """Lapis 2: cek kesehatan strategi XAU ke chat pribadi pemilik (bukan channel)."""
    try:
        import kesehatan
        hist = state.get("hist", [])
        per = [h[6] for h in hist if start.timestamp() <= h[3] < end.timestamp()]
        last = end - dt.timedelta(days=1)
        judul = f"{jenis} {start:%d %b} - {last:%d %b %Y}" if jenis == "Minggu" else f"{jenis} {start:%B %Y}"
        txt = kesehatan.build("xau", hist, None, judul, per)
        if txt:
            tg_send(txt)
    except Exception as e:
        print("Cek kesehatan gagal:", e)


def main():
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass
    risk_pct = float(os.environ.get("XAU_RISK_PCT") or "0.5")
    state = json.load(open(STATE_FILE)) if os.path.exists(STATE_FILE) else {"last_ts": 0}
    cstate = json.load(open(CRYPTO_STATE)) if os.path.exists(CRYPTO_STATE) else {}
    target = cstate.get("gold_channel_id")      # None -> kirim ke chat pribadi pemilik
    import html
    for k in ("setra_err", "stale_warn", "isi_warn", "isi_log", "cad_log"):     # sisa era Setra (dihapus 21 Des 2026)
        state.pop(k, None)
    try:
        rows, info = fetch_xau()
    except Exception as e:
        rows, info = [], {}
        print("Ambil data XAU gagal:", e)
    now_ = time.time()
    w_now = dt.datetime.fromtimestamp(now_, dt.timezone.utc) + dt.timedelta(hours=7)
    # Hari libur penting (22 Des 2026, pemilik): kirim MARKET LIBUR sekali; tidak ada sinyal, news, atau alarm data tertinggal.
    tgl_ini = libur.hari_ini(now_); hari_libur = libur.nama("xau", tgl_ini)
    if hari_libur and state.get("libur") != tgl_ini.isoformat():
        tg_send(libur.pesan("xau", tgl_ini), chat=target); state["libur"] = tgl_ini.isoformat()
    hari_bursa = w_now.weekday() < 5 and w_now.hour >= 7 and not hari_libur
    pakai = info.get("cadangan") or {}
    state["cad_aktif"] = bool(pakai)
    state["cad2_log"] = pakai
    if pakai:
        if not state.get("cad2_warn") and not hari_libur:          # sekali per kejadian (sampai Dukascopy lengkap lagi)
            tg_send("ℹ️ <b>Data XAU cadangan</b>: " + ", ".join(f"{v} candle dari {k}" for k, v in pakai.items()) +
                    " (Dukascopy belum terbit; harga dikalibrasi ke Dukascopy + selisih Exness).")
        state["cad2_warn"] = int(now_)
    else:
        state.pop("cad2_warn", None)
    last_ok = rows[-1][0] + 3600 if rows else 0
    if hari_bursa and now_ - last_ok > STALE_S:
        tag = str(last_ok)
        if state.get("data_warn") != tag:
            akhir = wib(last_ok) if last_ok else "-"
            tg_send(f"⚠️ <b>DATA XAU TERTINGGAL</b>\nCandle terakhir close {akhir} (Dukascopy/Hyperliquid/Yahoo belum ada yang baru). "
                    "Sinyal bisa terlambat; bot mencoba lagi run berikutnya.")
            state["data_warn"] = tag
    elif not hari_libur and state.pop("data_warn", None):
        tg_send("✅ Data XAU sudah lengkap lagi.")
    if len(rows) < 100:
        tg_send("⚠️ Bot XAU: data harga tidak cukup."); sys.exit(1)
    first = state.get("last_ts", 0) == 0
    if first:
        # run pertama: mulai dari jam tutup (23:00 WIB) terakhir agar order/posisi hari ini ikut terbentuk
        closes = [r[0] for r in rows if (r[0] // 3600) % 24 == CLOSE_HOUR_UTC]
        since = closes[-1] if closes else rows[-1][0] - 1
    else:
        since = state["last_ts"]
    import gold_templates as gt
    ev = gt.new_events()
    base_notify = gt.make_notifier(ev)
    import jurnal
    T_, H_, L_ = [r[0] for r in rows], [r[2] for r in rows], [r[3] for r in rows]
    def notify(kind, **k):
        if kind == "order":   # faktor saat order dipasang (dipakai riset)
            p = k["pend"]
            if p.get("mode") in ("MR", "SUS", "KOMBO", "REV", "ID"):
                state["feat"] = dict(strat=p["mode"], rsi=p["rsi"], atr=round(p["a"], 3),
                                     hari=dt.datetime.fromtimestamp(p["t"], commands.WIB).strftime("%a"))
            else:
                a = abs(p["buy"][0] - p["buy"][1]) / SL_ATR
                state["feat"] = dict(strat=p.get("strat", "K6"), range=round(p["hi"] - p["lo"], 3), atr=round(a, 3),
                                     range_atr=round((p["hi"] - p["lo"]) / a, 3) if a else None, rsi=p.get("rsi"),
                                     hari=dt.datetime.fromtimestamp(p["t"], commands.WIB).strftime("%a"))
        if kind == "exit":    # Lapis 1: catat trade selesai ke jurnal
            r0 = k.get("r0")
            try:
                mfe, mae = jurnal.mfe_mae(T_, H_, L_, k["t0"], k["t"], k["d"], k["entry"], r0)
                jurnal.append("xau", dict(sym=SYM, d=k["d"], t0=k["t0"], t1=k["t"], entry=k["entry"], exit=k["exit"],
                                          R=round(k["R"], 3), alasan=k.get("why"), r0=round(r0, 3) if r0 else None,
                                          mfe=mfe, mae=mae, **(state.get("feat") or {})))
            except Exception as e:
                print("Jurnal gagal ditulis:", e)
        base_notify(kind, **k)
    if versi.xau_t8(now_):                  # Januari 2027 (pemilik 28 Des 2026): lapisan XAU-T8 di atas mesin yang sama (gold_t8.py)
        import gold_t8
        eng = gold_t8.GoldT8(state, notify, now=time.time(), mulai=versi.MULAI)
    else:
        eng = GoldV2(state, notify, now=time.time())
    px = eng.run(rows, since)
    import web     # potret sinyal ke web proyek (tidak pernah menggagalkan bot)
    try: web.sync(state, "xau", web.items_xau(state, rows), hist=state.get("hist"), ri=6, sym_hist=lambda s: "XAU")
    except Exception as e: print("web gagal:", e)
    t_last = rows[-1][0] + 3600
    # Maksimal 2 bubble: (1) SINYAL order/pembatalan, (2) UPDATE terisi/ditutup/posisi berjalan
    buf = []
    # Peringatan news: event USD berdampak tinggi dalam 3 jam ke depan dan sebelum tutup 23:00 WIB
    # (setelah itu bot tidak punya posisi/order). Dikirim sekali per event, sebelum bubble lain.
    now = time.time()
    w = dt.datetime.fromtimestamp(now, dt.timezone.utc) + dt.timedelta(hours=7)
    close_ts = (w.replace(hour=23, minute=0, second=0, microsecond=0) - dt.timedelta(hours=7)).replace(tzinfo=dt.timezone.utc).timestamp()
    sent = state.get("news_sent", [])
    news = [n for n in upcoming_news(now) if n[0] <= close_ts and f"{n[0]}|{n[1]}" not in sent]
    if news and not hari_libur:
        nb = gt.news_bubble(news, state.get("pos"), state.get("pend"), px, now)
        buf.append(nb)
        tg_send(nb, chat=target)
        state["news_sent"] = (sent + [f"{n[0]}|{n[1]}" for n in news])[-50:]
    ev["cadangan"] = bool(state.get("cad_aktif"))
    bub = [gt.signal_bubble(ev, t_last, risk_pct, live_px=px if state.get("pend") else None, now=time.time()),
           gt.update_bubble(ev, state.get("pos"), px, t_last, state.get("pos2")) if state.get("last_ts", 0) > since or ev["fill"] or ev["exit"] or ev["skip"] or ev["geser"] else None]
    if ev["order2"]:                        # sinyal tambahan 15:00 (T8), bisa bersamaan dengan sinyal lanjutan
        bub.insert(1, gt.signal_bubble(dict(ev, order=ev["order2"], expire=False, late=None), t_last, risk_pct, now=time.time()))
    if ev["skip"]:
        bub.reverse()            # "hari ini dilewati" tampil sebelum sinyal susulan di run yang sama
    for b in bub:
        if b:
            buf.append(b)
            tg_send(b, chat=target, markup=web.markup("xau"))
    # rekap otomatis mingguan: Jumat malam setelah candle tutup 23:00 WIB diproses (hasil Senin-Jumat lengkap).
    # Cadangan: jika rekap Jumat terlewat, dikirim di run pertama hari Senin. Bulanan tetap tanggal 1.
    now_wib = dt.datetime.now(commands.WIB)
    wk, _ = commands.period_bounds("minggu", now_wib, previous=True)        # minggu lalu
    this_wk, _ = commands.period_bounds("minggu", now_wib)                   # minggu ini
    fri_close = this_wk + dt.timedelta(days=4, hours=22)                     # candle Jumat 22:00-23:00 WIB
    if (now_wib.weekday() == 4 and state.get("last_ts", 0) >= fri_close.timestamp()
            and state.get("recap_week") != this_wk.isoformat()):
        # now = Senin depan + previous=True -> periode minggu ini, tanpa label "(berjalan)"
        tg_send(commands.build_recap(state, "minggu", True, risk_pct, now_wib + dt.timedelta(days=3), fmt).replace("REKAP", "REKAP XAU"), chat=target)
        state["recap_week"] = this_wk.isoformat()
        send_health(state, this_wk, this_wk + dt.timedelta(days=7), "Minggu")
    elif now_wib.weekday() == 0 and state.get("recap_week") != wk.isoformat():
        tg_send(commands.build_recap(state, "minggu", True, risk_pct, now_wib, fmt).replace("REKAP", "REKAP XAU"), chat=target)
        state["recap_week"] = wk.isoformat()
        send_health(state, wk, wk + dt.timedelta(days=7), "Minggu")
    mo, _ = commands.period_bounds("bulan", now_wib, previous=True)
    # bot XAU hanya jalan Senin-Jumat: jika tanggal 1 jatuh di akhir pekan, rekap bulanan dikirim di run pertama bulan itu
    if now_wib.day <= 3 and state.get("recap_month") != mo.isoformat():
        tg_send(commands.build_recap(state, "bulan", True, risk_pct, now_wib, fmt).replace("REKAP", "REKAP XAU"), chat=target)
        state["recap_month"] = mo.isoformat()
        send_health(state, mo, commands.period_bounds("bulan", now_wib)[0], "Bulan")
    json.dump(state, open(STATE_FILE, "w"), indent=1)
    print(*buf, sep="\n\n")


if __name__ == "__main__":
    main()
