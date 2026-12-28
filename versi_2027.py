"""Saklar versi live 1 Januari 2027 (perintah pemilik 28 Des 2026: versi terbaik yang pernah diuji dipasang live mulai 1 Jan 2027).
Sebelum MULAI bot berjalan dengan aturan lama tanpa perubahan apa pun. Untuk membatalkan atau kembali ke versi lama: isi SWING_K4 / XAU_T8 dengan False.
Angka uji dan catatan: riset/PEMASANGAN_2027.md."""
MULAI = 1798736400            # 1 Jan 2027 00:00 WIB
SWING_K4 = True               # crypto swing: K4 (kunci untung +0,1R, revenge searah), risiko 0,54%
XAU_T8 = True                 # emas: XAU-T8 satu sinyal (ukuran 0,1-1,0%, kunci saat rugi beruntun, sinyal tambahan inside day)
RISIKO_SWING_K4 = 0.54        # % modal per trade (disetujui pemilik 18 Des 2026)


def swing_k4(t): return SWING_K4 and t >= MULAI
def xau_t8(t): return XAU_T8 and t >= MULAI
