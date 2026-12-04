# AUDIT INDEPENDEN 4 Des 2026 · intraday SZ1.5 (ukuran 0,5× bila biaya/R > 1,5 × MED 0,0204R)

Auditor independen (CAPEX disetujui pemilik, 4 Des 2026). Metode: membaca kode + log; replay penuh TIDAK dijalankan (batas waktu).
Objek: `riset/intraday/log.md` §"4 Des 2026 (CAPEX sore b)", `riset/intraday/eksperimen/capex_2026-12-04b.py`, `.json`, `_datar.json`,
`_pradaftar.md`, `hasil_capex_2026-12-04b.log`, `hasil_capex_2026-12-04b_datar.log`, `intraday_bot.py`.

## Ringkasan vonis

**Vonis keseluruhan: LOLOS-DENGAN-CATATAN sebagai pengurangan risiko; BELUM boleh jadi versi milestone.**
Angka di log cocok dengan kode. Saya tidak menemukan look-ahead pada biaya/R. Ada tiga kelemahan:
(a) urutan pra-daftar → hasil tidak bisa dibuktikan;
(b) DD hanya dihitung dari trade yang sudah tutup;
(c) bot live belum bisa menjalankan ukuran 0,5× bersyarat.

| # | Target | Vonis | Dasar |
|---|---|---|---|
| 1 | Pra-daftar ditulis sebelum hasil | **TIDAK TERVERIFIKASI** | Lihat §1 |
| 2 | Tidak ada look-ahead pada biaya/R (ex-ante) | **LOLOS** | Lihat §2 |
| 3 | MED dari 2020-21 saja | **LOLOS-DENGAN-CATATAN** | Lihat §3 |
| 4 | Stres per trade pada R penuh | **LOLOS-DENGAN-CATATAN** | Lihat §4 |
| 5 | DD dari ekuitas termasuk posisi terbuka | **GAGAL** (tidak sesuai definisi; angka DD terlalu optimistis) | Lihat §5 |
| 6 | Konsistensi dengan `intraday_bot.py` / bisa dijalankan live | **GAGAL** (belum diimplementasikan) | Lihat §6 |
| 7 | Nominal T1-T8 | **LOLOS** (sesuai log; kode `target()` konsisten) | log baris SZ1.5 NOM |
| 8 | Stres T1-T8 (2025 +5,9R, DD 13,4%, T8 5,9/mgg) | **LOLOS-DENGAN-CATATAN** (DD bersyarat §5; stres bersyarat §4) | log baris SZ1.5 STR |
| 9 | WF 3/3, P 0,70 | **LOLOS-DENGAN-CATATAN** (P tidak signifikan; grid q terkontaminasi putaran 1) | Lihat §7 |
| 10 | Dataran / tetangga SZ2.0 | **GAGAL** (bukan dataran) | Lihat §8 |

## 1. Pra-daftar sebelum hasil — TIDAK TERVERIFIKASI
- Pra-daftar, skrip, `.json`, dan kedua log masuk dalam **satu commit** (`01e3fd7`, 2026-12-04 16:42:44 +0700).
  mtime di salinan audit sama semua (16:42:49 +0700). Jadi urutan "pra-daftar → replay" tidak bisa dibuktikan dari stempel waktu file.
  Klaim "ditulis 09:26 UTC" hanya pernyataan di dalam teks.
- Isi pra-daftar memuat angka MED = 0,0204R. Angka ini hanya bisa diketahui setelah data order dibuat (`gen_A`/`gen_B`), walaupun bukan dari hasil trading.
  Artinya data sudah disentuh sebelum pra-daftar ditulis. Untuk median ex-ante, ini masih bisa diterima.
- Grid q {1,5; 2,0} dipilih setelah putaran 1 (`capex_2026-12-04`) melihat bahwa "buang q1,5" lolos stres pada data penuh 2020-26.
  Pilihan q ini sudah terinformasi oleh periode uji.
- Isi pra-daftar konsisten dengan kode: 6 varian, kriteria, jendela WF `JEN`, dan stres proporsional ditambah versi datar sekunder. Tidak ada varian tambahan.
- Syarat: mulai sekarang, commit pra-daftar **terpisah dan lebih dulu** daripada skrip hasil (hash/stempel waktu git).

## 2. Look-ahead biaya/R — LOLOS
- A (`capex_2026-12-04b.py:36-37`): `lim` dan `r0` berasal dari `C[i]` dan `A[i]` (bar i sudah tutup). Order dibuat pada `t1 = T[i+1]`. Ini ex-ante.
- B (`:55-56`): `O[i]` adalah open 00:00 (waktu order) dan `a = GA[k]` dengan `k` = bar H1 `T[i]-3600`. Keduanya diketahui saat order dibuat.
- Revenge (`:114-115`): `r0` dari ATR H1 sebelum `o["t"]`, harga `C[i-1]` = close bar sebelum open market. Ini ex-ante.
- Fee yang dipakai adalah konstanta `P["TAKER"]+P["MAKER"]`. Tidak memakai fill aktual.
- `sized()` (`:164-169`) hanya menskalakan R dan tidak mengubah slot/urutan `portfolio()`. Akibatnya set trade SZ1.5 = off (n 3075 identik). Ini konsisten.

## 3. MED dari 2020-21 — LOLOS-DENGAN-CATATAN
- `:160` menghitung median atas **semua order yang dihasilkan** (A0+B0, `t < 2022`), bukan atas trade yang diambil/terisi. Ini sesuai pra-daftar ("median order").
- Catatan:
  - Hasil dihitung sekali lalu dibekukan, sehingga tidak ada kebocoran ke 2022+.
  - B mendominasi (43.219 vs 1.716 order A). Ambang efektif praktis ditentukan oleh B.
  - Untuk live, MED harus menjadi **konstanta tetap 0,0204**, bukan dihitung ulang (bergulir).

## 4. Stres — LOLOS-DENGAN-CATATAN
- `per_tahun`/`ukur`/`ddR_harian` (`:126, :131, :138`) memakai `R − 0,03 × w`. Jadi trade 0,5× hanya mendapat −0,015R (proporsional). Ini sesuai pra-daftar.
- Versi R penuh (`STRES_DATAR=1`, `:176`) juga lolos: 2025 +3,0R, DD 14,0R / 13,8%. Target "stres pada R penuh" terpenuhi lewat log `_datar`.
- **Kelemahan model**: slip nyata dalam satuan R sebanding dengan biaya/R (slip% × harga / SL). Trade yang dikecilkan justru trade dengan cr tertinggi,
  sehingga stres seragam −0,03R **meremehkan** biaya pada kelompok inilah. Disarankan stres yang sebanding dengan cr, misalnya −k × cr/MED × 0,03R.
- Belum diuji: WF stres datar memilih milestone di jendela ≤2023 (dicatat agen riset). Hasil peka terhadap model stres.

## 5. DD — GAGAL (definisi)
- `ukur()` (`:137-142`) dan `ddR_harian()` (`:129-133`) membangun ekuitas **hanya dari R trade yang sudah tutup**, diurutkan menurut `t_exit` dan diagregasi per hari keluar.
  Floating loss posisi terbuka (CAP posisi bersamaan) tidak dihitung.
- Akibatnya DD 13,4% / 13,6R adalah batas bawah. DD ekuitas mark-to-market bisa lebih besar.
  Arah bias sama untuk milestone, jadi perbandingan relatif masih informatif. Tetapi T6 absolut (< 20%) belum terbukti.
- Syarat: hitung DD MTM per bar 15m (jumlah PnL terbuka semua posisi × w) untuk off dan SZ1.5.

## 6. Konsistensi dengan `intraday_bot.py` — GAGAL (belum bisa live)
- `intraday_bot.py:395`: `risk = modal * risk_pct * faktor / 100; qty = risk / o["r0"]`. **Tidak ada** perhitungan cr dan tidak ada faktor 0,5× bersyarat.
  Bot sekarang menjalankan varian `off`.
- Interaksi dengan pengaman monitor edge T2 (`intraday_bot.py:293`, `MON_W = 0,5`) tidak dimodelkan. SZ × monitor bisa menghasilkan 0,25× dan belum diuji.
- Revenge: replay menskalakan revenge dengan cr dari `C[i-1]`. Bot harus memakai definisi persis yang sama (fee 2×TAKER, harga close terakhir).
- Ukuran minimum Binance: notional = risiko × harga / SL = risiko × (fee/cr).
  - Trade ber-cr tinggi (yang dikecilkan) justru punya notional **besar**, jadi min notional (umumnya 5 USDT di USDⓈ-M) jarang mengikat.
  - Risiko nyata ada di pembulatan `stepSize`/`minQty` koin kecil berharga tinggi per unit dan di **batas notional/leverage maksimum** per tier.
  - Keduanya belum dicek dan tidak dimodelkan. qty tidak dibulatkan ke `stepSize` (`:395`, format `.6g`).

## 7. WF — LOLOS-DENGAN-CATATAN
- Log mengonfirmasi SZ1.5 dipilih 3/3. Uji 2022-26 stres: 0 tahun minus, DD 13,6R vs 21,5R.
- P_rasio nominal 0,697 / stres 0,732 **tidak signifikan**. P_R 0,02 berarti SZ1.5 **menghasilkan R lebih sedikit** (21,8 vs 27,9 R/thn).
  Ini pengurangan risiko, bukan edge baru. Nominal 2022 turun 36,6 → 19,3 dan 2023 turun 25,7 → 14,4.
- Grid q berasal dari putaran 1 yang sudah melihat 2022-26 (§1), sehingga WF tidak sepenuhnya out-of-sample.

## 8. Tetangga SZ2.0 — GAGAL (bukan dataran)
- SZ2.0 stres 2025 −3,0R (datar −3,8), lebih buruk daripada milestone (−0,6). DD 18,1%.
- Hasilnya tidak monoton: q 1,5 lolos, q 2,0 lebih buruk daripada off pada 2025.
  Kriteria pra-daftar sendiri berbunyi: "bila hanya satu q lolos sementara q lain rusak → bukan dataran, tidak diklaim".
  Menurut aturan itu sendiri, **klaim seharusnya tidak dinyatakan lolos penuh**. Agen riset mengakuinya sebagai catatan (2), tetapi tetap menulis "lolos semua kriteria". Ini inkonsisten.

## Bug / temuan kode
1. `capex_2026-12-04b.py:137-142, 129-133`: DD hanya dari trade yang sudah tutup (bukan MTM). Lihat §5.
2. `capex_2026-12-04b.py:6`: docstring "Pemakaian" menunjuk `capex_2026-12-04.py` (skrip putaran 1), bukan `-04b`. Kosmetik, tetapi menyesatkan reproduksi.
3. `capex_2026-12-04b.py:2-3`: docstring menyebut pra-daftar `capex_2026-12-04_pradaftar.md` (putaran 1), bukan `_04b_`.
4. `capex_2026-12-04b.py:178`: hitungan `n05` mode datar memakai `(q or 9)`. Untuk off/PR menghasilkan 0 secara kebetulan; ini hanya untuk pelaporan.
5. `intraday_bot.py:395`: tidak ada sizing SZ dan tidak ada pembulatan `stepSize`/`minQty`.
6. Ketidakkonsistenan vonis vs kriteria dataran pra-daftar (§8).

## Syarat sebelum menjadi versi milestone
1. Kriteria dataran: tunjukkan bahwa SZ1.5 bukan titik tunggal, misalnya q 1,25 / 1,75 dengan **pra-daftar baru yang di-commit terpisah lebih dulu**.
   Pengecualian dari kriteria dataran pra-daftar butuh keputusan pemilik.
2. DD mark-to-market termasuk posisi terbuka (off vs SZ1.5), T6 tetap < 20% di stres.
3. Stres sebanding cr (§4) dan stres datar; tidak ada tahun minus.
4. Implementasi di `intraday_bot.py`:
   - MED konstanta 0,0204;
   - cr dihitung identik dengan replay (A, B, revenge);
   - aturan gabungan dengan monitor T2 didefinisikan;
   - pembulatan `stepSize`/`minQty`/min notional dan cek notional maksimum per tier;
   - uji unit paritas replay ↔ bot pada sampel order.
5. Uji maju bayangan SZ1.5 berdampingan dengan off (minimal sesuai ATURAN bayangan yang berlaku) sebelum promosi.
6. Laporan menyatakan eksplisit: R/thn turun (P_R 0,02). Ini pertukaran return ↔ DD, bukan perbaikan edge.
