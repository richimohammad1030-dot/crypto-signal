"""#124 DATA (15 Des 2026): penyaring riwayat Setra yang BERGESER WAKTU (#116 +17 j, #120 +42/+25 j) sebelum dipakai riset harian.

Masalah: riset/harian.py menyusun xau.json = Dukascopy (> 21 hari) + Setra 21 hari terakhir. Bila penyedia menggeser riwayat Setra,
sebab_sl, bayangan, dan alarm korelasi pengawas ikut salah (14 Des: 4 SL 'DATA' dan bayangan sejak 22 Nov palsu). Bot live tidak
terdampak (candle real-time benar).

Aturan (per hari bursa UTC): bandingkan close Setra dengan acuan pada jam yang SAMA (geser 0). Acuan = Dukascopy (xau_panjang.json),
cadangan = cache candle yang dilihat bot live (gold_cache.json, kunci = hari unix). Hari dengan >= MIN_JAM jam cocok dan median
|selisih| > AMBANG USD dianggap GESER: candle Setra hari itu dibuang dan diganti candle acuan. Hari tanpa acuan dibiarkan (dicatat).
Normal (Nov-Des 2026, geser 0): median $0,1-0,3; geser 17-42 jam: $5-190. AMBANG $2 memberi jarak lebar di kedua sisi.

Pemakaian di riset/harian.py (USULAN untuk sesi project; sesi XAU hanya boleh menulis riset/xau/), tepat setelah `setra = [...]`:
    sys.path.insert(0, os.path.join(REPO, "riset", "xau", "eksperimen")); import setra_aman
    setra, ganti, cat = setra_aman.saring(setra, dk, os.path.join(REPO, "gold_cache.json"))
    ...lalu `ganti` ikut digabung bersama lama + setra + tambah (lewati ts yang sudah ada), dan `cat` ditulis ke bag/peringatan.
Uji: python setra_aman.py --uji
"""
import json, os, statistics

AMBANG = 2.0      # USD, median |close Setra - close acuan| per hari
MIN_JAM = 5       # minimal jam cocok agar hari bisa dinilai


def _per_hari(rows):
    h = {}
    for x in rows: h.setdefault(int(x[0]) // 86400, []).append(x)
    return h


def _cache(path):
    try: d = json.load(open(path))
    except Exception: return {}
    return {int(k): v for k, v in d.items()} if isinstance(d, dict) else {}


def saring(setra, dk, cache_path=None, ambang=AMBANG, min_jam=MIN_JAM):
    """setra, dk: list [ts, o, h, l, c]. Kembali (setra_bersih, pengganti, catatan:str)."""
    dk_hari = _per_hari([x for x in dk if not (x[1] == x[2] == x[3] == x[4])])
    cache = _cache(cache_path) if cache_path else {}
    bersih, ganti, geser, tanpa_acuan = [], [], [], []
    for d, rows in sorted(_per_hari(setra).items()):
        ref_rows = dk_hari.get(d) or cache.get(d) or []
        ref = {int(x[0]): x[4] for x in ref_rows}
        sel = [abs(x[4] - ref[int(x[0])]) for x in rows if int(x[0]) in ref]
        if len(sel) < min_jam:
            bersih += rows; tanpa_acuan.append(d); continue
        med = statistics.median(sel)
        if med > ambang:
            geser.append((d, med, "Dukascopy" if dk_hari.get(d) else "cache bot"))
            ganti += [list(x) for x in ref_rows]
        else:
            bersih += rows
    iso = lambda d: __import__("datetime").date.fromordinal(719163 + d).strftime("%d %b")
    cat = (f"Setra geser dibuang {len(geser)} hari" + (": " + ", ".join(f"{iso(d)} (${m:.0f}, {s})" for d, m, s in geser) if geser else "")
           + (f" · tanpa acuan {len(tanpa_acuan)} hari" if tanpa_acuan else ""))
    return bersih, ganti, cat


def _uji():
    import random
    random.seed(1); t0 = 1796601600; dk, st = [], []
    p = 3800.0
    for i in range(24 * 10):
        t = t0 + i * 3600
        if (t // 86400 + 4) % 7 >= 5: continue                      # akhir pekan kosong
        p += random.gauss(0, 6); dk.append([t, p, p + 3, p - 3, p + random.gauss(0, 1)])
    m = {x[0]: x for x in dk}
    for x in dk:
        d = x[0] // 86400
        if d == t0 // 86400 + 2:                                     # hari ke-3 digeser +42 jam
            y = m.get(x[0] + 42 * 3600)
            if y: st.append([x[0], *y[1:]])
        else:
            st.append([x[0], *[v + random.gauss(0, 0.15) for v in x[1:]]])
    b, g, c = saring(st, dk)
    assert len({x[0] // 86400 for x in g}) == 1 and all(x[0] // 86400 == t0 // 86400 + 2 for x in g), c
    assert not any(x[0] // 86400 == t0 // 86400 + 2 for x in b)
    b2, g2, c2 = saring(st, [])                                       # tanpa acuan -> tidak membuang apa pun
    assert len(b2) == len(st) and not g2
    print("OK:", c, "|", c2)


if __name__ == "__main__":
    import sys
    if "--uji" in sys.argv: _uji()
    elif len(sys.argv) >= 3:
        b, g, c = saring(json.load(open(sys.argv[1])), json.load(open(sys.argv[2])), sys.argv[3] if len(sys.argv) > 3 else None)
        print(c)
