"""T7 (kalah beruntun <= 10) lewat MANAJEMEN KELUAR, tanpa mengubah sinyal/entry (sesi dorong 3 Des 2026, pemilik: target tidak dilonggarkan).
Matematika: runtun kalah terpanjang ~ log(N*WR)/log(1/(1-WR)) -> dengan ribuan trade, WR 40-46% memberi runtun 12-14; T7 butuh WR ~55%+.
Lapisan di atas trade juara (jalur harga candle antara isi dan keluar asli; keluar hanya bisa LEBIH AWAL dari asli):
  KUNCI b/k : setelah harga mencapai +b R (dicek per candle CLOSE-nya selesai), SL pindah ke +k R mulai candle BERIKUTNYA (k > 0 = menang kecil).
  PARSIAL p/f: f bagian ditutup di +p R (limit) saat high/low menyentuhnya; sisanya mengikuti hasil asli / KUNCI.
Anti-optimis: di candle yang sama tidak ada asumsi urutan yang menguntungkan (KUNCI baru aktif candle berikutnya; jika candle berikutnya
membuka di bawah kunci -> keluar di open); biaya tambahan BIAYA R untuk tiap keluar baru.
AUDIT 3 Des 2026 (riset/AUDIT_2026-12-03.md) — BATASAN PASCA-PROSES, wajib dibaca sebelum memakai angka lapis() sebagai klaim:
  (1) tidak ada masuk ulang setelah keluar kunci (di mesin nyata slot/koin bebas lebih cepat -> trade crypto swing ±2x lipat);
  (2) trade REVENGE yang induk SL-nya berubah jadi keluar kunci tetap dihitung (crypto K3: 13/39 daftar bot, 11/27 PIT);
  (3) jalur() di skrip pemanggil (searchsorted t_exit = open candle keluar) TIDAK memuat candle keluar -> kunci tidak dicek di
      candle itu (sedikit pesimis). Angka live-konsisten: riset/audit_2026-12-03/audit_crypto_replay.py mode k3e (kunci di mesin)."""
import numpy as np

BIAYA = 0.02


def lapis(trades, jalur, b=None, k=0.1, p=None, f=0.0, lewati_isi=True):
    """trades: dict(t0,t1,r,...,e,d,r0) ; jalur(trade) -> (T, O, H, L, C) candle yang tumpang tindih [t0, t1).
    Mengembalikan daftar baru (r diganti). Trade tanpa e/d/r0 dibiarkan."""
    out = []
    for x in trades:
        if x.get("e") is None or not x.get("r0"):
            out.append(x); continue
        T, O, H, L, C = jalur(x)
        e, d, r0 = x["e"], x["d"], x["r0"]
        fav = (H - e) * d / r0 if d == 1 else (e - L) / r0          # ekskursi menguntungkan per candle (R)
        adv = (L - e) * d / r0 if d == 1 else (e - H) * 1 / r0        # titik terburuk per candle (R, negatif = rugi)
        opn = (O - e) * d / r0
        if lewati_isi and len(T) > 1:          # anti-optimis: candle tempat order terisi tidak dipakai (urutan dalam candle tidak diketahui)
            fav = fav.copy(); fav[0] = -np.inf
        r_part, sisa, t_out, j_out = 0.0, 1.0, None, None
        r_rest = x["r"]
        if b is not None:
            reach = np.flatnonzero(fav >= b)
            if len(reach) and reach[0] + 1 < len(T):
                for j in range(reach[0] + 1, len(T)):
                    if opn[j] <= k:   r_rest, t_out, j_out = max(opn[j], -1.0) - BIAYA, int(T[j]), j; break
                    if adv[j] <= k:   r_rest, t_out, j_out = k - BIAYA, int(T[j]), j; break
        if p is not None and f > 0:
            # PERBAIKAN 3 Des 2026 (temuan agen SNR): parsial hanya sah bila tersentuh SEBELUM posisi ditutup kunci
            # (candle keluar kunci = ambigu -> tidak dihitung); tanpa kunci: sebelum candle keluar asli.
            batas = j_out if j_out is not None else len(T) - 1
            hit = np.flatnonzero(fav[:batas] >= p)
            if len(hit):
                r_part, sisa = f * p - BIAYA * f, 1.0 - f
        y = dict(x, r=r_part + sisa * r_rest)
        if t_out is not None: y["t1"] = max(t_out + 1, x["t0"] + 1)
        out.append(y)
    return sorted(out, key=lambda z: z["t1"])
