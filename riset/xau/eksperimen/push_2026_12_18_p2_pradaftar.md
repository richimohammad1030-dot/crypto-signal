# Pra-registrasi #134 · push 18 Des putaran 2 (ditulis SEBELUM run, 09:12 UTC)

Tujuan: naikkan P_rasio #133c (0,699 vs juara 2015+) ke ≥ 0,90 tanpa melonggarkan gerbang. Risiko tetap dibatasi 0,8% (F.8).

## Cek sumber edge tak berkorelasi
- XAG: data perak di repo hanya 2015-21 (hasil_edge_fix_xag_2026-12-07) dan semua varian negatif setelah biaya → TIDAK dipakai.
- FX/PM fix (#114): negatif semua periode → tidak dipakai.
- Satu-satunya modul tambahan positif 2018-21 yang tersedia: **PDR posisi kedua (#111)** (+0,12 R/trade 2018-21, P 0,41→0,81 di #111).
  Basis #133c sudah memuat modul ID (w0/0,5/1,0); PDR belum.

## Hipotesis
H: menambah modul PDR (w 0,5) sebagai dimensi pilihan WF di basis #133c menaikkan P_rasio 2015+ ke ≥ 0,90 dengan T1-T8 tetap lolos (normal & stres).

## Aturan (identik #133c kecuali basis)
- Basis = rez{(1,1),(1,0)} × ID{0, 0,5, 1,0} × **PDR{0, 0,5}** = 12 basis × 36 kunci = 432 kombinasi.
- Seleksi WF bergulir 8 thn, kriteria #130 di riwayat STRES, monitor T2 #131, risiko ex-ante target DD 15%, batas 0,8%.
- **A (utama):** WF memilih bebas di 432 kombinasi (bobot PDR dipilih WF: 0 atau 0,5).
- **B (kepekaan, bukan klaim):** PDR w0,5 dipaksa (seleksi hanya di 216 kombinasi ber-PDR).
- Satu run, tanpa penyetelan lanjutan. Bobot PDR lain (1,0) tidak diuji di putaran ini.

## Gerbang
- T1-T8 lolos di deret WF 2015-2026 normal DAN stres (−0,03 R/trade).
- T9: `signifikansi.banding(juara, penantang)` P_rasio_lebih_baik ≥ 0,90 (2015+, normal). Dilaporkan juga stres & Feb25+.
- Bila A gagal T9 → dilaporkan gagal; tidak ada tweak beruntun.
