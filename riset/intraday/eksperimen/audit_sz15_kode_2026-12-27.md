# Audit kode SZ1.5 · riset vs bot live (27 Des 2026, sesi direktur; baca kode saja, tanpa data)
Sumber: riset/intraday/eksperimen/push_2026_12_18_sz.py (riset) vs intraday_bot.py VERSI intraday-v3-ms (live 21 Des).
Tujuan: memastikan aturan SZ1.5 di bot live sama dengan yang diuji (syarat "versi milestone" K2 18 Des).

| Butir | Riset | Live | Putusan |
|---|---|---|---|
| Ambang | cr > 1,5 × MED, MED 0,0204 | SZ_Q 1,5 × MED_CR 0,020402 | SAMA |
| Ukuran | 0,5x | SZ_W 0,5 | SAMA |
| cr modul A | (taker+maker)/100 × lim / r0, lim = C − A_OFF·ATR, r0 = A_SL·ATR (candle sinyal) | sama, candle sinyal i | SAMA |
| cr modul B | (taker+maker)/100 × lim / (B_SL·a), lim = open 07:00 − tren·B_K·a | sama (info H1 close 07:00 WIB) | SAMA |
| cr revenge I-51 | 2·taker/100 × close candle keluar / r0 (C[i−1], i = candle setelah keluar) | 2·taker/100 × C[i], i = candle keluar | SAMA (indeks setara) |
| Syarat short B | funding rata-rata 72 jam > 0 | sb.fetch_funding_avg > 0 (HL dulu sejak B9) | SAMA |
| Stres riset | 0,03R × cr/MED × w (sebanding biaya) | – | lebih berat dari 0,03R datar untuk order mahal: konservatif |

Temuan: tidak ada beda aturan SZ1.5 antara riset dan live. Tidak ada pengintipan data baru yang terlihat (cr dihitung dari harga
limit/close candle sinyal yang sudah tutup). Batas audit: tidak menjalankan replay (data intraday diblok di sesi Duet); kesetaraan
angka live = replay sudah dicek sesi B9 22 Des (beda 0, sisa ATOM bug lama).
