"""Tambah catatan ke Changelog publik MyTradePro (tabel bot_changelog, Supabase).

WAJIB dipakai sesi mana pun yang MEMASANG perubahan ke bot live (pemilik, 1 Des 2026).
  python riset/changelog.py --bot xau --judul "XAU/USD versi 3" --isi "Peningkatan kualitas sinyal pada kondisi pasar sideways."
bot: xau | fx | swing | intraday | semua.  Opsional --tanggal 2026-12-05 (default hari ini WIB).
Bahasa profesional, singkat, TANPA nama strategi/indikator/parameter/ide riset (web ini publik).
Butuh env BOT_PUSH_TOKEN. Tanpa token: lewat Supabase MCP (project nhbyarsjourxjxtigmrb):
  insert into bot_changelog (bot, tanggal, judul, isi) values ('xau', current_date, '...', '...');
"""
import argparse, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from riset.keputusan_owner import rpc

if __name__ == "__main__":
    a = argparse.ArgumentParser()
    a.add_argument("--bot", required=True, choices=["xau", "fx", "swing", "intraday", "semua"])
    a.add_argument("--judul", required=True); a.add_argument("--isi", default=""); a.add_argument("--tanggal")
    x = a.parse_args()
    tok = os.environ.get("BOT_PUSH_TOKEN") or sys.exit("BOT_PUSH_TOKEN tidak ada; pakai Supabase MCP (lihat docstring).")
    print("changelog id:", rpc("changelog_tambah", {"p_token": tok, "p_bot": x.bot, "p_judul": x.judul, "p_isi": x.isi, "p_tanggal": x.tanggal}))
