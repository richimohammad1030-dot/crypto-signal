"""KELAYAKAN AUTOMATION TRADE per bot (permintaan pemilik 29 Nov 2026): dicek tiap malam oleh workflow riset-harian.
Bot dinyatakan LAYAK diajukan ke eksekusi otomatis (Binance / MT5 EA) bila SEMUA syarat terpenuhi:
  1. Milestone T1-T9 lolos untuk versi LIVE di backtest + walk-forward (docs/data.json -> bot.<b>.lolos_juara, dari saringan malam).
  2. Uji maju versi live saat ini >= 6 minggu DAN >= 30 trade selesai (sejak MULAI_VERSI).
  3. Hasil uji maju sehat: total R >= 0 dan PF live >= 1,0.
  4. Replay harian IDENTIK (riset/harian/<bot>.md tidak memuat BEDA/GAGAL pada bagian replay).
T10 (skill SNR) dilaporkan sebagai info, bukan syarat (pemilik boleh mengubah). Notifikasi Telegram dikirim SEKALI saat bot
pertama kali LAYAK (riset/kelayakan.json), dan sekali lagi bila status LAYAK hilang.
Keluaran: riset/kelayakan.json (status semua bot, dibaca dashboard) + riset/harian/LAYAK.txt bila ada perubahan (dikirim workflow).
Pemakaian: python riset/kelayakan.py <repo>"""
import datetime as dt, json, os, sys
REPO = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else ".")
WIB = dt.timezone(dt.timedelta(hours=7))
MIN_MINGGU, MIN_TRADE = 6, 30
# mulai versi live yang sedang berjalan (uji maju dihitung ulang setiap versi berubah)
MULAI_VERSI = {"xau": dt.datetime(2026, 12, 22, 7, tzinfo=WIB),     # v2 tanpa OCO adaptif (audit 21 Des; v2 sejak 30 Nov)
               "fx": dt.datetime(2026, 12, 23, 7, tzinfo=WIB),      # aturan kirim order dekat (pemilik 22 Des; versi sebelumnya sejak 30 Nov)
               "crypto": dt.datetime(2026, 10, 24, tzinfo=WIB),     # swing v2
               "intraday": dt.datetime(2026, 12, 21, 11, tzinfo=WIB)}   # intraday v3 + I-51 + SZ1.5 (keputusan pemilik 21 Des; v3 sejak 30 Okt)
if dt.datetime.now(WIB) >= dt.datetime(2027, 1, 1, tzinfo=WIB):      # versi live baru (pemilik 28 Des 2026): uji maju dihitung ulang
    MULAI_VERSI.update(crypto=dt.datetime(2027, 1, 1, tzinfo=WIB), xau=dt.datetime(2027, 1, 4, 7, tzinfo=WIB))
NAMA = {"xau": "XAU (emas)", "fx": "FX major", "crypto": "Crypto swing", "intraday": "Crypto intraday"}
STATE = {"xau": "gold_state.json", "fx": "fx_state.json", "crypto": "state.json", "intraday": "intraday_state.json"}
TUJUAN = {"xau": "MT5 EA (Exness)", "fx": "MT5 EA (Exness)", "crypto": "eksekutor Binance", "intraday": "eksekutor Binance"}


def trade_live(bot):
    p = os.path.join(REPO, STATE[bot])
    h = json.load(open(p)).get("hist", []) if os.path.exists(p) else []
    if bot == "intraday": return [(x[4], x[7]) for x in h if len(x) > 7]      # [coin, modul, d, t0, t1, e, ex, R, ...]
    return [(x[3], x[6]) for x in h if len(x) > 6]


def replay_ok(bot):
    """True bila kesetaraan live vs replay di rutinitas harian bersih (format laporan berbeda per bot)."""
    import re
    p = os.path.join(REPO, "riset", "harian", f"{bot}.md")
    if not os.path.exists(p): return None
    t = open(p, encoding="utf-8").read()
    if bot == "crypto":
        # 22 Des 2026: kesetaraan langkah (state live -> mesin); "live tanpa pasangan" di replay 2019+ = jalur slot berbeda, bukan bug
        m = re.search(r"KESETARAAN LANGKAH:.*?beda (\d+)", t); return None if m is None else int(m.group(1)) == 0
    if bot == "intraday":
        # selisih yang sudah diketahui & diperbaiki (tidak dihitung): I-45 jendela funding 72 jam, diperbaiki 29 Nov 2026
        DIKETAHUI = ("ATOM B-short isi Thu 26 Nov",)
        m = re.search(r"beda (\d+) · hanya replay (\d+)", t)
        if m is None: return None
        sisa = [ln for ln in t.splitlines() if ln.strip().startswith(("HANYA", "BEDA")) and not any(k in ln for k in DIKETAHUI)]
        return m.group(1) == "0" and not sisa
    bag = [b for b in t.split("### ") if "replay" in b.lower()[:80]] or [b for b in t.split("## ") if "replay" in b.lower()[:60]]
    if not bag: return None
    return not any(k in bag[0] for k in ("BEDA", "GAGAL"))


def nilai(bot, data):
    v = (data.get("bot") or {}).get(bot) or {}
    lj = v.get("lolos_juara") or {}
    t19 = {f"T{k}": bool(lj.get(f"T{k}")) for k in range(1, 10)}
    mulai = MULAI_VERSI[bot].timestamp()
    tr = [(t, r) for t, r in trade_live(bot) if t >= mulai]
    R = [r for _, r in tr]; gp = sum(r for r in R if r > 0); gl = -sum(r for r in R if r < 0)
    minggu = (dt.datetime.now(dt.timezone.utc).timestamp() - mulai) / 86400 / 7
    rp = replay_ok(bot)
    syarat = {
        "milestone T1-T9": all(t19.values()),
        f"uji maju >= {MIN_MINGGU} mgg & >= {MIN_TRADE} trade": minggu >= MIN_MINGGU and len(R) >= MIN_TRADE,
        "uji maju sehat (R >= 0, PF >= 1)": bool(R) and sum(R) >= 0 and (gl == 0 or gp / gl >= 1.0),
        "replay IDENTIK": rp is True,
    }
    return dict(nama=NAMA[bot], layak=all(syarat.values()), syarat=syarat, gagal_T=[k for k, x in t19.items() if not x],
                T10=bool(lj.get("T10")), minggu=round(max(minggu, 0), 1), trade=len(R), R=round(sum(R), 2),
                pf=round(gp / gl, 2) if gl > 0 else None, tujuan=TUJUAN[bot], mulai=MULAI_VERSI[bot].strftime("%d %b %Y"))


def main():
    dp = os.path.join(REPO, "docs", "data.json")
    data = json.load(open(dp)) if os.path.exists(dp) else {}
    p = os.path.join(REPO, "riset", "kelayakan.json")
    lama = json.load(open(p)) if os.path.exists(p) else {}
    baru = {"diperbarui": dt.datetime.now(WIB).strftime("%Y-%m-%d %H:%M WIB"), "bot": {}}
    pesan = []
    for b in ("xau", "fx", "crypto", "intraday"):
        n = nilai(b, data); baru["bot"][b] = n
        dulu = ((lama.get("bot") or {}).get(b) or {}).get("layak", False)
        if n["layak"] and not dulu:
            pesan.append(f"🚀 <b>{n['nama']} LAYAK DIAJUKAN KE AUTOMATION TRADE</b> ({n['tujuan']})\n"
                         f"Milestone T1-T9 lolos · uji maju {n['minggu']} mgg, {n['trade']} trade, {n['R']:+.2f}R"
                         f"{', PF ' + str(n['pf']) if n['pf'] else ''} · replay IDENTIK"
                         f"{'' if n['T10'] else ' · catatan: skill SNR (T10) belum lulus'}.\n"
                         "Balas di chat project Trading Bot untuk memulai pemasangan.")
        elif dulu and not n["layak"]:
            pesan.append(f"⚠️ <b>{n['nama']}</b> tidak lagi memenuhi syarat automation: "
                         + ", ".join(k for k, x in n["syarat"].items() if not x))
    json.dump(baru, open(p, "w"), indent=1, ensure_ascii=False)
    out = os.path.join(REPO, "riset", "harian", "LAYAK.txt")
    if pesan:
        open(out, "w", encoding="utf-8").write("\n\n".join(pesan))
    elif os.path.exists(out):
        os.remove(out)
    for b, n in baru["bot"].items():
        print(f"{n['nama']}: {'LAYAK' if n['layak'] else 'belum'} · " + " · ".join(f"{k} {'✅' if x else '❌'}" for k, x in n["syarat"].items())
              + f" · gagal {n['gagal_T']} · {n['minggu']} mgg {n['trade']} trade {n['R']:+.2f}R")


if __name__ == "__main__":
    main()
