"""Alat bersama data Saham MyTradePro (halaman web/saham.html). Hanya pustaka bawaan Python."""
import hashlib, json, os, re, sys, urllib.request
AKAR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F_HARGA, F_LAPORAN = os.path.join(AKAR, "web/data/saham-harga.js"), os.path.join(AKAR, "web/data/saham-laporan.js")
UA = "MyTradePro/1.0 (+https://mytradepro.pages.dev)"


def unduh(url, ua=UA, detik=40, maks=60_000_000):
    """Isi halaman sebagai teks. SAHAM_SIMPAN=folder menyimpan hasil unduhan supaya uji berulang tidak membebani sumber."""
    f = os.path.join(os.environ["SAHAM_SIMPAN"], hashlib.md5(url.encode()).hexdigest()) if os.environ.get("SAHAM_SIMPAN") else ""
    if f and os.path.exists(f): return open(f, encoding="utf8").read()
    t = _unduh(url, ua, detik, maks)
    if f: open(f, "w", encoding="utf8").write(t)
    return t


def _unduh(url, ua, detik, maks):
    r = urllib.request.Request(url, headers={"User-Agent": ua, "Accept-Encoding": "gzip"})
    with urllib.request.urlopen(r, timeout=detik) as f:
        b = f.read(maks)
        if f.headers.get("Content-Encoding") == "gzip":
            import gzip
            b = gzip.decompress(b)
    return b.decode("utf-8", "replace")


def baca(path, nama):
    if not os.path.exists(path): return {}
    t = open(path, encoding="utf8").read()
    return json.loads(t[t.index("=") + 1:].rstrip().rstrip(";"))


def tulis(path, nama, isi):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    t = json.dumps(isi, ensure_ascii=False, separators=(",", ":"), allow_nan=False).replace("<", "\\u003c")
    with open(path + ".baru", "w", encoding="utf8") as f: f.write(f"window.{nama}={t};\n")
    os.replace(path + ".baru", path)


def bersih(t):
    """Nama dari situs lain: buang tanda yang bisa menjadi HTML."""
    return re.sub(r"\s+", " ", re.sub(r"[<>\"`{}\\]", " ", str(t or ""))).strip()[:60]


def kabari(teks):
    """Pesan pribadi ke pemilik (bukan kanal). Diam bila token tidak ada, misalnya saat uji di branch."""
    print("KABAR:", teks)
    if not os.environ.get("TELEGRAM_TOKEN"): return
    sys.path.insert(0, AKAR)
    from signal_bot import tg_send
    tg_send(teks)


def ringkas(judul, teks, masalah=False):
    """Hasil singkat yang tampil di halaman run GitHub, supaya run hijau yang datanya tidak lengkap tetap terlihat."""
    if os.environ.get("GITHUB_ACTIONS"): print(f"::{'warning' if masalah else 'notice'} title={judul}::" + re.sub(r"[\r\n%]+", " ", teks)[:900])
