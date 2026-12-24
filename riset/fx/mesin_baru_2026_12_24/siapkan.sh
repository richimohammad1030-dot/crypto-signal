#!/bin/bash
# Siapkan data pencarian mesin FX (±10-15 menit, jalankan di latar): nohup bash siapkan.sh > /tmp/siap.log 2>&1 &   -> selesai bila baris terakhir "SIAP"
# Spread akun Cent & tambalan candle 2023 sudah ada di bekal/ (jangan mengunduh tick indeks/crypto: memori habis).
# Hasil di $FXD: m5/ (28 pasangan + XAG, WTI, indeks; HistData UTC), sus_mentah.pkl, sumber/ (suku bunga, COT, jadwal bank sentral)
set -u; H=$(cd "$(dirname "$0")" && pwd); P=$H/../../push_2026_12_22; export FXD=${FXD:-$HOME/fxd}; mkdir -p "$FXD"/{hd,m5,sumber,log}; cd "$FXD"
pip install --break-system-packages -q numpy pandas scipy numba scikit-learn lightgbm jpholiday openpyxl 2>&1 | tail -1
G=("EURUSD,GBPUSD,USDJPY,AUDUSD,USDCAD" "USDCHF,NZDUSD,EURJPY,GBPJPY,AUDJPY" "EURGBP,EURCHF,AUDNZD,AUDCAD,NZDCAD,SPXUSD" "EURAUD,EURCAD,EURNZD,GBPAUD,GBPCAD,NSXUSD" "GBPCHF,GBPNZD,CADJPY,CHFJPY,NZDJPY" "CADCHF,AUDCHF,NZDCHF,XAGUSD,WTIUSD")
[ -n "${UJI_KECIL:-}" ] && G=("USDJPY" "XAGUSD")
for i in "${!G[@]}"; do python3 "$P/unduh_histdata.py" "${G[$i]}" ${MULAI:-2005} > log/hd$i.log 2>&1 & done; wait                         
cd sumber; A="curl -sL -m 180 --retry 3 -A Mozilla/5.0"
for x in DGS2 DGS10 VIXCLS DCOILWTICO; do curl -sL -m 180 --retry 3 "https://fred.stlouisfed.org/graph/fredgraph.csv?id=$x" -o us_$x.csv; done
$A "https://data-api.ecb.europa.eu/service/data/YC/B.U2.EUR.4F.G_N_A.SV_C_YM.SR_2Y?format=csvdata&startPeriod=2004-09-01" -o eu_2y.csv
$A "https://api.statistiken.bundesbank.de/rest/data/BBSIS/D.I.ZST.ZI.EUR.S1311.B.A604.R02XX.R.A.A._Z._Z.A?format=csv&lang=en" -o de_2y.csv
$A "https://www.mof.go.jp/english/policy/jgbs/reference/interest_rate/historical/jgbcme_all.csv" -o jp_all.csv
$A "https://www.bankofcanada.ca/valet/observations/BD.CDN.2YR.DQ.YLD/csv?start_date=2001-01-01" -o ca_2y.csv
$A "https://www.bankofengland.co.uk/-/media/boe/files/statistics/yield-curves/glcnominalddata.zip" -o uk_kurva.zip
$A "https://www.rba.gov.au/statistics/tables/csv/f2-data.csv" -o au_2y.csv; $A "https://data.snb.ch/api/cube/rendoblid/data/csv/en" -o ch_yield.csv
for y in $(seq 2005 2026); do $A "https://www.cftc.gov/files/dea/history/deacot$y.zip" -o cot_$y.zip; done
$A "https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm" -o fomc_kini.htm; for y in $(seq 2005 2020); do $A "https://www.federalreserve.gov/monetarypolicy/fomchistorical$y.htm" -o fomc_$y.htm; done
for y in $(seq 2005 2026); do $A "https://www.ecb.europa.eu/press/press_conference/monetary-policy-statement/$y/html/index_include.en.html" -o ecb_$y.htm; done
$A "https://www.bankofengland.co.uk/-/media/boe/files/monetary-policy-summary-and-minutes/mpcvoting.xlsx" -o boe_mpc.xlsx
cd ..; ls hd | cut -c1-6 | sort -u | xargs -P 1 -n 1 python3 "$P/konversi_m5.py" hd m5 > log/konv.log 2>&1
grep -h ERR log/hd*.log | sort | uniq -c | head -5; echo "m5 $(ls m5 | wc -l) · sumber $(find sumber -size +2k | wc -l) · kosong: $(find sumber -size -2k -printf '%f ')"
[ -z "${UJI_KECIL:-}" ] && (cd "$H" && python3 trio.py bahan | tail -1); echo SIAP
