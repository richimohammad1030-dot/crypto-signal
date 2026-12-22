"""Rata-rata funding Hyperliquid 72 jam (sumber bot live) untuk keputusan SELL Crypto Swing, Mei 2023 - 22 Des 2026.
Dipakai pit.py, backtest_crypto.py, crypto/eksperimen/_replay.py: Hyperliquid dulu, arsip Binance hanya bila HL belum mencatat koin itu.
File: riset/data/funding_hl_swing.json.gz {koin: {jam sejak 12 Mei 2023: rata-rata}}. Pra-daftar & hasil: crypto/eksperimen/k4_funding_hl_pradaftar.md"""
import gzip, json, os
AWAL = 1683849600
_D = None


def rata72(coin, t):
    global _D
    if _D is None:
        with gzip.open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "funding_hl_swing.json.gz"), "rt") as f: _D = json.load(f)
    return _D.get(coin, {}).get(str((int(t) - AWAL) // 3600)) if t >= AWAL else None
