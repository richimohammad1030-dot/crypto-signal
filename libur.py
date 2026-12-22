"""Kalender libur pasar XAU & FX (pemilik, 22 Des 2026): di hari market benar-benar TUTUP bot tidak mengirim sinyal, hanya pesan
MARKET LIBUR sekali. Hanya hari libur penting; Sabtu/Minggu bukan urusan modul ini (tidak ada pesan). Bot crypto tidak terpengaruh.

Dasar = tick arsip akun Exness Cent (ticks.ex2archive.com) 2019-2026 + jadwal CME, jam bot 07:00-23:00 WIB:
  FX  : tutup hanya 25 Des & 1 Jan (hari kerja). Jumat Agung, 24/26/31 Des, 2 Jan, dan libur AS lain = BUKA.
  XAU : tutup 25 Des, 1 Jan, dan Jumat Agung. Natal hari Sabtu -> Jumat 24 Des tutup; Natal/Tahun Baru hari Minggu -> Senin tutup.
        Tahun Baru hari Sabtu -> Jumat 31 Des tetap BUKA. 24 Des & libur AS lain hanya tutup lebih awal (setelah 23:00 WIB)."""
import datetime as dt

WIB = dt.timezone(dt.timedelta(hours=7))
HARI = ["Senin", "Selasa", "Rabu", "Kamis", "Jumat", "Sabtu", "Minggu"]
BULAN = ["", "Jan", "Feb", "Mar", "Apr", "Mei", "Jun", "Jul", "Agu", "Sep", "Okt", "Nov", "Des"]
GAYA = {"xau": ("🥇 <b>MARKET LIBUR</b> · XAUUSD", "Pasar emas", "━━━━━━━━━━━━━━━━━━━━"),
        "fx": ("🟣 <b>FX MAJOR</b> · <b>MARKET LIBUR</b>", "Pasar forex", "────────────────────")}


def paskah(y):
    """Minggu Paskah (kalender Gregorian, algoritme Meeus/Jones/Butcher)."""
    a = y % 19; b, c = divmod(y, 100); d, e = divmod(b, 4); g = (b - (b + 8) // 25 + 1) // 3
    h = (19 * a + b - d - g + 15) % 30; i, k = divmod(c, 4); l = (32 + 2 * e + 2 * i - h - k) % 7
    m = (a + 11 * h + 22 * l) // 451; bln, tgl = divmod(h + l - 7 * m + 114, 31)
    return dt.date(y, bln, tgl + 1)


def nama(bot, d):
    """Nama hari libur bila pasar `bot` ("xau"/"fx") tutup pada tanggal d (hari kerja), selain itu None."""
    w = d.weekday()
    if w >= 5: return None
    if (d.month, d.day) == (12, 25): return "Hari Natal"
    if (d.month, d.day) == (1, 1): return "Tahun Baru"
    if bot != "xau": return None
    if d == paskah(d.year) - dt.timedelta(days=2): return "Jumat Agung"
    if (d.month, d.day) == (12, 24) and w == 4: return "Hari Natal (pengganti)"
    if (d.month, d.day) == (12, 26) and w == 0: return "Hari Natal (pengganti)"
    if (d.month, d.day) == (1, 2) and w == 0: return "Tahun Baru (pengganti)"
    return None


def nama_utc(bot, ts):
    """Sama, untuk tanggal UTC dari detik epoch (hari candle)."""
    return nama(bot, dt.datetime.fromtimestamp(ts, dt.timezone.utc).date())


def hari_ini(now):
    return dt.datetime.fromtimestamp(now, WIB).date()


def buka_lagi(bot, d):
    x = d + dt.timedelta(days=1)
    while x.weekday() >= 5 or nama(bot, x): x += dt.timedelta(days=1)
    return x


def tgl(d):
    return f"{HARI[d.weekday()]}, {d.day} {BULAN[d.month]} {d.year}"


def pesan(bot, d):
    judul, pasar, garis = GAYA[bot]
    return "\n".join([judul, f"🗓 {tgl(d)}", garis, f"🔒 {pasar} tutup: <b>{nama(bot, d)}</b>", "⏸ Tidak ada sinyal hari ini",
                      f"▶️ Buka kembali: <b>{tgl(buka_lagi(bot, d))}</b>"])
