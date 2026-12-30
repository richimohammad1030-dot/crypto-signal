"""R27 kurs riil murah/mahal (FRED RBxxBIS, bulanan). Aturan: PRADAFTAR_R27.md. python r27.py hitung | (kosong = PILIH) | --uji VARIAN"""
import sys, subprocess; from alat import *; from r42 import fred, tampil; from r36 import jalankan
NEG = dict(USD="US", EUR="XM", GBP="GB", JPY="JP", AUD="AU", NZD="NZ", CAD="CA", CHF="CH")
def pasang(beli, jual): return (beli + jual, 1) if beli + jual in SEMUA else (jual + beli, -1)
@functools.lru_cache(None)
def nilai(uk):
    """murah = angka besar. L: jarak dari rata-rata 60 bulan sebelumnya; V: perubahan 5 tahun (rata bulan ke-54..66 yang lalu)"""
    q = np.log(pd.DataFrame({m: fred(f"RB{c}BIS") for m, c in NEG.items()})); return (q.shift(1).rolling(60).mean() if uk == "L" else q.shift(54).rolling(13).mean()) - q
def arah(uk, k, acak=0):
    v = nilai(uk); O = {}
    for t in range(TS("2006-01-03") // HARI, UJI[1] // HARI, 7):                                                    # tiap Selasa; data bulan M dipakai mulai bulan M+2
        b = (pd.to_datetime(t, unit="D").to_period("M") - 2).to_timestamp()
        if b not in v.index or v.loc[b].isna().any(): continue
        r = list(v.loc[b].sort_values(ascending=False).index); O[t] = [pasang(r[i], r[7 - i]) for i in range(k)]
    return O
VAR = {f"{u} {k}v{k} {h}": (u, k, h) for u in "VL" for k in (2, 3) for h in "HM"}
if __name__ == "__main__":
    a, b = PILIH
    if "hitung" in sys.argv:
        for u in "VL":
            O = arah(u, 2); y = pd.to_datetime(list(O), unit="D").year; print(u, pd.Series(y).value_counts().sort_index().to_dict(), "ganti susunan/thn", round(sum(set(x) != set(z) for x, z in zip(list(O.values()), list(O.values())[1:])) / 21, 1)); v = nilai(u); print({str(c): " ".join(v.loc[c].sort_values(ascending=False).index) for c in ("2007-06-01", "2009-02-01", "2011-08-01", "2015-01-01")})
        sys.exit()
    u = sys.argv[sys.argv.index("--uji") + 1] if "--uji" in sys.argv else None
    if u: a, b = UJI
    for nm, (k, n, h) in ({u: VAR[u]} if u else VAR).items(): tampil(nm, jalankan(arah(k, n), h, a, b), a, b, bool(u))
