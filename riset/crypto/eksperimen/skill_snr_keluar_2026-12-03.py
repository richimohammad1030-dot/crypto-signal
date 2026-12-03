"""SKILL SNR · TAHAP 2 PUTARAN 5 (crypto swing, 3 Des 2026) — SNR sebagai ACUAN KELUAR di atas lapisan T7 (K3).
DIDAFTARKAN SEBELUM MELIHAT HASIL (hipotesis + grid + aturan pilih + gerbang tidak diubah setelah run).

Dasar: K3 = v2 + K2 revenge (data /tmp/data/crypto_k2.csv, sama dengan t7_keluar_k2_wf_2026-12-03.py) + kunci b0,2 k0,2
+ parsial 50% di +1R + jeda 3. Pelajaran tahap 1: level PERIODE & SWING-D1 di crypto lebih sering DITEMBUS daripada dihormati.

Level (dihitung dari candle H1 yang SUDAH tutup sebelum t0 = waktu isi, dibekukan selama trade, tanpa melihat masa depan):
  PD = high/low hari UTC sebelumnya · PW = high/low minggu (Senin UTC) sebelumnya · SW = pivot fraktal D1 n=3 (terkonfirmasi
  3 hari tutup sebelum t0, umur <= 120 hari) · SEMUA = gabungan. Level "searah" = di sisi untung dari harga isi (BUY: > e),
  jaraknya dalam R = (lvl - e)*d/r0; dipakai hanya level >= 0,15R.
Hipotesis (H0 = tidak lebih baik dari K3 yang SAMA, P_rasio < 0,90):
  H1 PARSIAL-DI-LEVEL (A): 50% ditutup di level searah pertama (limit tepat di level, δ=0) atau sedikit sebelum (δ=0,1R),
     bila jarak level 0,3-2,0R; bila tidak ada level di rentang itu → parsial +1R seperti K3. (pantul = ambil untung di level)
  H2 TEMBUS-TRAILING (B): parsial +1R K3 tetap; setiap kali candle H1 TUTUP di atas level searah (BUY), SL sisa naik ke
     level itu - 0,1R mulai candle berikutnya (SL di balik level terakhir yang ditembus; tidak pernah turun; kunci 0,2R tetap).
  H3 GABUNGAN (AB): A + B (pantul → parsial di level; tembus → sisa ikut trailing level).
  H4 PARSIAL-SETELAH-TEMBUS (C): parsial 50% TIDAK di +1R tetapi DITUNDA sampai level searah pertama ditembus (close), lalu
     ditutup di open candle berikutnya (kelanjutan tembus dibiarkan berjalan dulu); bila level tak ditembus → tanpa parsial.
  Grid: 4 jenis level × {A δ0, A δ0,1, B, AB δ0, C} = 20 varian + K3 (21 calon). Biaya keluar baru 0,02R (sama t7_overlay).
Anti-optimis (ATURAN G): candle isi tidak dipakai untuk untung; dalam satu candle STOP dicek DULU (SL/kunci/trailing), parsial
  tidak dihitung pada candle yang sama dengan keluar sisa; kunci/trailing baru aktif candle berikutnya; gap → keluar di open.
  Catatan: t7_overlay.lapis menghitung parsial di SELURUH jalur trade asli walau kunci sudah keluar lebih dulu (optimis). Di sini
  K3 DIHITUNG ULANG dengan mesin yang sama (K3*) agar atribusi adil; K3 lapis asli juga dicetak sebagai info.
Walk-forward (sama skrip K3): jendela berlabuh pilih 2019-2021→uji 2022-23, 2019-2023→2024-25, 2019-2025→2026; skor pilih =
  (−tahun minus, jumlah T7/T4/T6 lolos, −runtun, R/thn/DD) HANYA di periode pilih; hasil uji disambung.
Gerbang LULUS tahap 2: WF tersambung vs K3* tersambung (K3* juga melalui jendela yang sama = tetap K3): signifikansi.banding
  P_rasio >= 0,90 DAN stres −0,03R/trade P_rasio >= 0,90 DAN tidak ada target T1/T3-T7 memburuk. Dilaporkan juga P vs juara
  live (massal_crypto_juara.csv) dan tiap varian tetap (tanpa seleksi) sebagai info. Cek 15m bila ada yang lolos.
PUTARAN 5b (didaftarkan 3 Des SETELAH run 5a, SEBELUM run 5b): run 5a menunjukkan level PD/PW hampir TIDAK PERNAH ada di sisi
  untung (entry = tembus high/low 72 candle → PD/PW sudah ditembus, ada di BELAKANG harga) sehingga PD/PW A/B/AB = K3 persis dan
  "PD/PW C" = K3 TANPA parsial (bukan efek SNR). Grid 5b memakai level yang BARU DITEMBUS (di belakang harga isi):
  H5 SL-DI-BALIK-LEVEL-TEMBUS (D): sebelum kunci aktif, SL sisa = level tembus terdekat di bawah isi (BUY) − buf, bila level
     itu berjarak 0,1-0,9R di belakang isi (lebih ketat dari SL 8 ATR); setelah kunci → K3 biasa. buf ∈ {0,1R, 0,25R};
     level ∈ {PD, PW, SW, ALL} → 8 varian. Aktif mulai candle setelah isi (candle isi = SL asli saja; sedikit optimis, dicatat).
  Seleksi WF 5b = K3* + 8 varian D + 20 varian 5a (semua calon tetap ikut), aturan pilih & gerbang sama.
Pemakaian: python3 riset/crypto/eksperimen/skill_snr_keluar_2026-12-03.py [data_dir=/tmp/data] [out_dir]"""
import sys, os, json, time, calendar, itertools
import numpy as np, pandas as pd
_R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
sys.path[:0] = [os.path.join(_R, 'massal'), _R]
import inti, crypto as B, t7_overlay as T7, signifikansi as SG

DATA = '/tmp/data'                 # diganti main() / keluarga malam (CM014)
OUT = '/home/claude/agen-snr-out'
BIAYA = T7.BIAYA
yr = lambda t: time.gmtime(t).tm_year

K = {}
def kline(c):
    if c not in K:
        a = np.array(json.load(open(f'{DATA}/klines/{c}.json')), float)
        T = a[:, 0].astype(np.int64)
        if T[0] > 1e11: T = T // 1000
        K[c] = (T, a[:, 1], a[:, 2], a[:, 3], a[:, 4], None)
    return K[c]

LV = {}
def level_koin(c):
    """Per koin: array harian (hari, H, L) + mingguan + pivot D1 n=3 (waktu konfirmasi)."""
    if c in LV: return LV[c]
    T, O, H, L, C, _ = kline(c)
    day = T // 86400
    ud, st = np.unique(day, return_index=True)
    DH = np.maximum.reduceat(H, st); DL = np.minimum.reduceat(L, st)
    wk = (ud + 3) // 7            # minggu mulai Senin (1970-01-01 = Kamis)
    uw, sw = np.unique(wk, return_index=True)
    WH = np.maximum.reduceat(DH, sw); WL = np.minimum.reduceat(DL, sw)
    n = 3; piv = []                 # (t_konfirmasi, harga)
    for i in range(n, len(ud) - n):
        if DH[i] == DH[i - n:i + n + 1].max(): piv.append(((ud[i + n] + 1) * 86400, DH[i], ud[i]))
        if DL[i] == DL[i - n:i + n + 1].min(): piv.append(((ud[i + n] + 1) * 86400, DL[i], ud[i]))
    piv = sorted(piv)
    LV[c] = dict(ud=ud, DH=DH, DL=DL, uw=uw, WH=WH, WL=WL, pt=np.array([p[0] for p in piv]), pp=np.array([p[1] for p in piv]),
                 pd_=np.array([p[2] for p in piv]))
    return LV[c]

def level_di(c, t0, jenis):
    v = level_koin(c); out = []
    d0 = t0 // 86400
    if jenis in ('PD', 'ALL'):
        j = np.searchsorted(v['ud'], d0) - 1           # hari lengkap terakhir sebelum hari t0
        if j >= 0: out += [v['DH'][j], v['DL'][j]]
    if jenis in ('PW', 'ALL'):
        w0 = (d0 + 3) // 7; j = np.searchsorted(v['uw'], w0) - 1
        if j >= 0: out += [v['WH'][j], v['WL'][j]]
    if jenis in ('SW', 'ALL'):
        m = (v['pt'] <= t0) & (v['pd_'] >= d0 - 120)
        out += list(v['pp'][m])
    return np.array(out, float)

def jalur(x):
    T, O, H, L, C, _ = kline(x['koin'])
    i0 = np.searchsorted(T, x['t0']); i1 = np.searchsorted(T, x['t1'])
    s = slice(i0, max(i1, i0 + 1)); return T[s], O[s], H[s], L[s], C[s]

def sim(x, jenis=None, mode='K3', delta=0.0, b=0.2, k=0.2, p=1.0, f=0.5, buf=0.1):
    """Mengembalikan trade baru. mode: K3 | A | B | AB | C."""
    if x.get('e') is None or not x.get('r0'): return x
    T, O, H, L, C = jalur(x)
    e, d, r0 = x['e'], x['d'], x['r0']
    fav = (H - e) / r0 if d == 1 else (e - L) / r0
    adv = (L - e) / r0 if d == 1 else (e - H) / r0
    opn = (O - e) * d / r0; cls = (C - e) * d / r0
    lv = []
    if jenis is not None:
        a = level_di(x['koin'], x['t0'], jenis)
        lv = sorted(set(np.round(((a - e) * d / r0)[(a - e) * d / r0 >= 0.15], 6)))
    # target parsial
    tp = p
    trail0 = -np.inf
    if mode == 'D' and jenis is not None:
        a = level_di(x['koin'], x['t0'], jenis); rr = (a - e) * d / r0
        rr = rr[(rr <= -0.1) & (rr >= -0.9)]
        if len(rr): trail0 = rr.max() - delta
    if mode in ('A', 'AB'):
        c_ = [l for l in lv if 0.3 <= l <= 2.0]
        if c_: tp = c_[0] - delta
    stop = -np.inf; lock = False; trail = -np.inf; nxt_lock = False; nxt_trail = -np.inf
    part_done = False; r_part = 0.0; sisa = 1.0; r_rest = None; t_out = None
    c_pending = False
    for j in range(len(T)):
        # aktifkan status dari candle sebelumnya
        if nxt_lock: lock = True
        trail = max(trail, nxt_trail)
        st = max(k if lock else -np.inf, trail, -np.inf if lock else trail0)
        if j > 0 and st > -np.inf:
            if opn[j] <= st: r_rest, t_out = max(opn[j], -1.0) - BIAYA, int(T[j]); break
            if adv[j] <= st: r_rest, t_out = st - BIAYA, int(T[j]); break
        if mode == 'C' and c_pending and not part_done:
            r_part, sisa, part_done = f * opn[j] - BIAYA * f, 1 - f, True
        if j == 0: continue                                    # candle isi tidak dipakai untuk untung
        if not part_done and mode != 'C' and fav[j] >= tp:
            r_part, sisa, part_done = f * tp - BIAYA * f, 1 - f, True
        if fav[j] >= b: nxt_lock = True
        if mode in ('B', 'AB', 'C') and lv:
            br = [l for l in lv if cls[j] > l]
            if br:
                if mode == 'C': c_pending = True
                else: nxt_trail = max(nxt_trail, br[-1] - buf)
    if r_rest is None: r_rest = x['r']
    y = dict(x, r=r_part + sisa * r_rest)
    if t_out is not None: y['t1'] = max(t_out + 1, x['t0'] + 1)
    return y

def lapis(tr, jeda=3, **kw):
    tr = sorted([sim(x, **kw) for x in tr], key=lambda z: z['t1'])
    return inti.jeda_beruntun(tr, jeda) if jeda else tr

def load(fn):
    df = pd.read_csv(fn)
    return sorted([dict(t0=int(r.t_fill) // (1000 if r.t_fill > 1e11 else 1), t1=int(r.t_exit) // (1000 if r.t_exit > 1e11 else 1),
                        r=float(r.R_REAL), w=1.0, strat="BUY" if r.d == 1 else "SELL", koin=r.coin, e=float(r.e), d=int(r.d), r0=float(r.r0))
                   for r in df.itertuples()], key=lambda x: x['t1'])

def sk(tr, y0, y1):
    s = [x for x in tr if y0 <= yr(x['t1']) <= y1]
    if len(s) < 20: return (-99,)
    th = {}
    for x in s: th[yr(x['t1'])] = th.get(yr(x['t1']), 0) + x['r']
    r = np.array([x['r'] for x in sorted(s, key=lambda x: x['t1'])]); eq = np.cumsum(r)
    dd = float(np.max(np.maximum.accumulate(np.concatenate([[0], eq]))[1:] - eq))
    run = cur = 0
    for v in r: cur = cur + 1 if v < 0 else 0; run = max(run, cur)
    lol = int(run <= 10) + int((r > 0).mean() >= 0.40) + int(dd * B.RISIKO <= 20)
    return (-sum(v < 0 for v in th.values()), lol, -run, r.sum() / (y1 - y0 + 1) / max(dd, 1))

(a_is, b_is), (a_o, b_o) = B.PERIODE
def row(nm, tr):
    s = inti.nilai(tr, B.RISIKO, a_is, None, 0); o = inti.nilai(tr, B.RISIKO, a_o, b_o, 0)
    return (f"{nm:<30} SEMUA n {s['n'] if 'n' in s else len(tr)} WR {s['wr']*100:.0f}% PF {s['pf']:.2f} %/thn {s['persen']:.0f} DD {s['dd']:.1f}% "
            f"runtun {s['beruntun']} minus {s['minus']} | OOS WR {o['wr']*100:.0f}% PF {o['pf']:.2f} %/thn {o['persen']:.0f} DD {o['dd']:.1f}% runtun {o['beruntun']}")

def stat(tr):
    r = np.array([x['r'] for x in sorted(tr, key=lambda x: x['t1'])]); eq = np.cumsum(r)
    dd = float(np.max(np.maximum.accumulate(np.concatenate([[0], eq]))[1:] - eq)); run = cur = 0
    for v in r: cur = cur + 1 if v < 0 else 0; run = max(run, cur)
    w, l = r[r > 0].sum(), -r[r < 0].sum()
    th = {}
    for x in tr: th[yr(x['t1'])] = th.get(yr(x['t1']), 0) + x['r']
    return dict(n=len(r), R=round(r.sum(), 1), wr=round((r > 0).mean() * 100, 1), pf=round(w / max(l, 1e-9), 2), dd=round(dd, 1), runtun=run,
                minus=sum(v < 0 for v in th.values()))

JEN = ((2019, 2021, 2022, 2023), (2019, 2023, 2024, 2025), (2019, 2025, 2026, 2026))
T22 = calendar.timegm((2022, 1, 1, 0, 0, 0))

def main():
    global DATA, OUT
    if len(sys.argv) > 1: DATA = sys.argv[1]
    if len(sys.argv) > 2: OUT = sys.argv[2]
    os.makedirs(OUT, exist_ok=True)
    base = load(f'{DATA}/crypto_k2.csv')
    J0 = load(f'{DATA}/massal_crypto_juara.csv')
    V = {'K3*': lapis(base, mode='K3')}
    k3_lama = inti.jeda_beruntun(T7.lapis(base, jalur, 0.2, 0.2, 1.0, 0.5), 3)
    for jen, (mode, dl) in itertools.product(('PD', 'PW', 'SW', 'ALL'), (('A', 0.0), ('A', 0.1), ('B', 0.0), ('AB', 0.0), ('C', 0.0))):
        V[f'{jen} {mode}{"" if mode not in ("A","AB") else " d"+str(dl)}'] = lapis(base, jenis=jen, mode=mode, delta=dl)
    for jen, dl in itertools.product(('PD', 'PW', 'SW', 'ALL'), (0.1, 0.25)):
        V[f'{jen} D buf{dl}'] = lapis(base, jenis=jen, mode='D', delta=dl)
    print(len(V), 'calon (1 K3* + 20 SNR 5a + 8 SNR 5b)', flush=True)
    print(row('K3 lapis asli (info)', k3_lama)); print(row('K3* (mesin ini)', V['K3*']))
    for n_, tr in V.items():
        if n_ == 'K3*': continue
        s22 = [x for x in tr if x['t1'] >= T22]; k22 = [x for x in V['K3*'] if x['t1'] >= T22]
        g = SG.banding([(x['t1'], x['r']) for x in k22], [(x['t1'], x['r']) for x in s22], T22, None, sims=1000)
        print(row(n_, tr), f"| tetap 2022-26 vs K3* P_rasio {g['P_rasio_lebih_baik']}", flush=True)
    uji, uk, uj, pil = [], [], [], []
    for a0, a1, b0, b1 in JEN:
        best = max(V, key=lambda n: sk(V[n], a0, a1)); pil.append(best)
        print(f"pilih {a0}-{a1}: {best} skor {tuple(round(float(z),3) for z in sk(V[best], a0, a1))} | K3* {tuple(round(float(z),3) for z in sk(V['K3*'], a0, a1))}")
        uji += [x for x in V[best] if b0 <= yr(x['t1']) <= b1]
        uk += [x for x in V['K3*'] if b0 <= yr(x['t1']) <= b1]
        uj += [x for x in J0 if b0 <= yr(x['t1']) <= b1]
    print(row('WF SNR 2022-26', uji)); print(row('K3* 2022-26', uk)); print(row('juara live 2022-26', uj))
    hasil = dict(pilihan=pil, wf=stat(uji), k3=stat(uk), juara=stat(uj))
    for nm, ref in (('vs_K3', uk), ('vs_juara', uj)):
        g = SG.banding([(x['t1'], x['r']) for x in ref], [(x['t1'], x['r']) for x in uji], T22, None)
        gs = SG.banding([(x['t1'], x['r'] - 0.03) for x in ref], [(x['t1'], x['r'] - 0.03) for x in uji], T22, None)
        print(nm, 'P_rasio', g['P_rasio_lebih_baik'], 'P_R', g['P_R_lebih_baik'], g['penantang'], g['juara'], '| stres', gs['P_rasio_lebih_baik'])
        hasil[nm] = dict(P_rasio=g['P_rasio_lebih_baik'], P_R=g['P_R_lebih_baik'], stres=gs['P_rasio_lebih_baik'], pen=g['penantang'], ref=g['juara'])
    g = SG.banding([(x['t1'], x['r']) for x in uj], [(x['t1'], x['r']) for x in uk], T22, None)
    print('info K3* vs juara P_rasio', g['P_rasio_lebih_baik']); hasil['K3_vs_juara'] = g['P_rasio_lebih_baik']
    json.dump(hasil, open(f'{OUT}/crypto_snr_keluar.json', 'w'), indent=1, default=str)

if __name__ == '__main__':
    main()
