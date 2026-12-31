"""Pembaca data laporan resmi SEC (companyfacts, XBRL): laba 12 bulan, modal, dividen, riwayat 10 tahun yang disesuaikan pecah saham, F-Score."""
import datetime as dt, json, os
D=lambda s:dt.date.fromisoformat(s)
SEGAR=(dt.date.today()-dt.timedelta(days=240)).isoformat()      # laporan yang lebih tua dari ini dianggap usang
def ser(F,tag,unit='USD',tax='us-gaap'):
    return F.get(tax,{}).get(tag,{}).get('units',{}).get(unit,[])
def dur(F,tags,unit='USD'):
    """gabungan nilai periode {(start,end):(filed,val,form,first)} dari tag pertama yang mutakhir"""
    out={}
    for t in tags:
        for x in ser(F,t,unit):
            if 'start' not in x or x['form'].startswith('DEF'): continue
            k=(x['start'],x['end']);o=out.get(k)
            if o is None: out[k]=[x['filed'],x['val'],t,[(x['filed'],x['val'],x['form'])]]
            elif o[2]==t:
                o[3].append((x['filed'],x['val'],x['form']))
                if x['filed']>=o[0]: o[0],o[1]=x['filed'],x['val']
    return out
def yrs(d): # {end:val} tahunan
    r={}
    for (s,e),v in d.items():
        n=(D(e)-D(s)).days
        if 345<=n<=380 and any(h[2].startswith('10-K') or h[2].startswith('10-KT') for h in v[3]): r[e]=v
    return r
def ttm(d,end0=None):
    a=yrs(d)
    if not a: return None
    fe=max(a);q=[(s,e) for s,e in d if e>fe and 80<=(D(e)-D(s)).days<=290 and abs((D(s)-D(fe)).days)<=8]
    if not q: return a[fe][1],fe,fe
    s,e=max(q,key=lambda k:(k[1],-(D(k[1])-D(k[0])).days*0))
    e=max(k[1] for k in q);s=min(k[0] for k in q if k[1]==e);n=(D(e)-D(s)).days
    p=[(S,E) for S,E in d if abs((D(E)-D(e)).days-(-365))<=8 and abs((D(E)-D(S)).days-n)<=10]
    if not p: return None
    return a[fe][1]+d[(s,e)][1]-d[p[0]][1],e,fe
def inst(F,tags,unit='USD'):
    for t in tags:
        v={}
        for x in ser(F,t,unit):
            if 'start' in x: continue
            if x['end'] not in v or x['filed']>=v[x['end']][0]: v[x['end']]=(x['filed'],x['val'])
        if v and max(v)>SEGAR: return {k:a[1] for k,a in v.items()}
    return {}
NI=['NetIncomeLossAvailableToCommonStockholdersBasic','NetIncomeLoss','ProfitLoss']
def pilih(F):
    best=None
    for t in ['NetIncomeLoss','NetIncomeLossAvailableToCommonStockholdersBasic','ProfitLoss']:
        d=dur(F,[t]);r=ttm(d) if d else None
        if r and r[1]>SEGAR: return t,d,r
    d=dur(F,['NetIncomeLoss','NetIncomeLossAvailableToCommonStockholdersBasic','ProfitLoss']);r=ttm(d)
    return ('gabungan',d,r) if r and r[1]>SEGAR else None
def empat(F,akhir):
    """Laba empat kuartal yang berakhir pada `akhir` untuk pemegang saham induk, dari laba per kuartal. None bila ada kuartal yang hilang."""
    K={}
    for t in ['NetIncomeLossAvailableToCommonStockholdersBasic','NetIncomeLoss']:
        d=dur(F,[t]);n=lambda k:(D(k[1])-D(k[0])).days;Q={k[1]:v[1] for k,v in d.items() if 75<=n(k)<=105}
        for (a,b),v in d.items():
            if 345<=n((a,b))<=380 and (b not in Q or Q[b]==v[1]):
                m=[x[1] for (c,e),x in d.items() if c==a and 250<=n((c,e))<=290]
                Q.pop(b,None)
                if m: Q[b]=v[1]-m[-1]
        for e,v in Q.items(): K.setdefault(e,v)
    e=sorted(x for x in K if x<=akhir)[-4:]
    return sum(K[x] for x in e) if len(e)==4 and e[-1]==akhir and (D(e[3])-D(e[0])).days<285 else None
SPL=[1.5,2,3,4,5,6,7,8,10,15,20,25,30,50]
def eps10(F):
    d=dur(F,['EarningsPerShareDiluted','EarningsPerShareBasicAndDiluted','EarningsPerShareBasic','IncomeLossFromContinuingOperationsPerDilutedShare'],'USD/shares');a=yrs(d)
    es=sorted(a)
    if not es: return {},[]
    fac=1.0;out={};K=[]
    # nilai terakhir yang dilaporkan; pecah saham sesudah pelaporan terakhir dideteksi dari tahun berikutnya
    # faktor[y]= akumulasi pecah saham sesudah tanggal lapor terakhir untuk y
    ev=[]
    for e in es:
        h=sorted(a[e][3])
        for (f1,v1,_),(f2,v2,_) in zip(h,h[1:]):
            if v2 and v1 and v1*v2>0:
                r=v1/v2;c=min(SPL,key=lambda z:abs(z-r));
                if r>1.3 and abs(c-r)/c<.06: ev.append((f1,f2,c))
    # satukan peristiwa per tanggal lapor baru yang pertama kali memakai angka baru
    U_=[]
    for f1,f2,c in sorted(ev,key=lambda z:z[1]):
        if any(abs(c-c2)<1e-6 and (f1<g2 and f2>g1) for g1,g2,c2 in U_):
            for i,(g1,g2,c2) in enumerate(U_):
                if c2==c and f1<g2 and f2>g1: U_[i]=(max(f1,g1),min(f2,g2),c)
            continue
        U_.append((f1,f2,c))
    for e in es:
        L=max(x[0] for x in a[e][3]);k=1
        for g1,g2,c in U_:
            if L<g2 and L<=g1 or L<g2 and L<g2 and L<=g1: k*=c
        out[e]=a[e][1]/k
    return out,U_
def gabung(F,k,D_FOLDER):
    p=os.path.join(D_FOLDER,f'{k}_lama.json')
    if os.path.exists(p):
        for tax,g in json.load(open(p))['facts'].items():
            for t,v in g.items():
                for u,a in v['units'].items(): F.setdefault(tax,{}).setdefault(t,{}).setdefault('units',{}).setdefault(u,[]).extend(a)
def tambahan(F,gics,akhir,mc):
    """Bahan model Laba Kotor, EV/EBITDA, Arus Kas Bebas, dan Magic Formula, dalam miliar dolar. -> [laba kotor/aset, EBITDA, utang bersih, arus kas bebas, EBIT, ROC]
    Kolom yang tidak dilaporkan berisi None. Utang yang tidak ditemukan padahal ada beban bunga = None, bukan nol."""
    T=lambda tags:(lambda r:r[0] if r and r[1]==akhir else None)(ttm(dur(F,tags)))
    def I(tags):
        v=inst(F,tags);return v[max(v)] if v else None
    A=I(['Assets']);rev=None
    for t in(['RevenueFromContractWithCustomerExcludingAssessedTax'],['Revenues'],['RevenueFromContractWithCustomerIncludingAssessedTax'],['SalesRevenueNet']):
        r=T(t)
        if r and (rev is None or r>rev): rev=r
    gp=T(['GrossProfit'])
    if gp is None and rev:
        for t in('CostOfRevenue','CostOfGoodsAndServicesSold','CostOfGoodsSold','CostOfGoodsAndServiceExcludingDepreciationDepletionAndAmortization'):
            c=T([t])
            if c and 0<c<rev: gp=rev-c;break
    bunga=next((x for x in(T([t]) for t in('InterestExpense','InterestExpenseNonoperating','InterestExpenseDebt','InterestIncomeExpenseNonoperatingNet')) if x),None)
    ebit=T(['OperatingIncomeLoss'])
    if ebit is None:
        pt=next((x for x in(T([t]) for t in('IncomeLossFromContinuingOperationsBeforeIncomeTaxesExtraordinaryItemsNoncontrollingInterest','IncomeLossFromContinuingOperationsBeforeIncomeTaxesMinorityInterestAndIncomeLossFromEquityMethodInvestments')) if x is not None),None)
        ebit=pt+abs(bunga) if pt is not None and bunga else None
    da=max([x for x in(T([t]) for t in('DepreciationDepletionAndAmortization','DepreciationAmortizationAndAccretionNet','DepreciationAndAmortization','DepreciationAmortizationAndOther')) if x] or [0]) or None
    if da is None:
        d1,d2=T(['Depreciation']),T(['AmortizationOfIntangibleAssets']);da=(d1+(d2 or 0)) if d1 else None
    kas=I(['CashAndCashEquivalentsAtCarryingValue','CashCashEquivalentsRestrictedCashAndRestrictedCashEquivalents','Cash'])
    inv=I(['ShortTermInvestments','MarketableSecuritiesCurrent','AvailableForSaleSecuritiesDebtSecuritiesCurrent','DebtSecuritiesAvailableForSaleExcludingAccruedInterestCurrent']) or 0
    n1=I(['LongTermDebtNoncurrent','LongTermDebtAndCapitalLeaseObligations','LongTermNotesPayable','SeniorLongTermNotes'])
    pendek=I(['DebtCurrent']);lancar=I(['LongTermDebtCurrent','LongTermDebtAndCapitalLeaseObligationsCurrent','LongTermDebtAndFinanceLeaseObligationsCurrent']) or 0
    if pendek is None: pendek=lancar+(I(['ShortTermBorrowings','CommercialPaper','OtherShortTermBorrowings']) or 0)
    tot=I(['LongTermDebt','LongTermDebtAndCapitalLeaseObligationsIncludingCurrentMaturities','DebtInstrumentCarryingAmount'])
    ut=n1+pendek if n1 is not None else max(tot,tot-lancar+pendek) if tot is not None else pendek if pendek else 0 if not bunga or abs(bunga)<.002*(A or 1) else None
    lain=(I(['MinorityInterest','RedeemableNoncontrollingInterestEquityCarryingAmount']) or 0)+(I(['PreferredStockValue','PreferredStockValueOutstanding']) or 0)
    nd=ut+lain-kas-inv if ut is not None and kas is not None else None
    cfo=T(['NetCashProvidedByUsedInOperatingActivities']) 
    if cfo is None: cfo=T(['NetCashProvidedByUsedInOperatingActivitiesContinuingOperations'])
    cx=next((x for x in(T([t]) for t in('PaymentsToAcquirePropertyPlantAndEquipment','PaymentsToAcquireProductiveAssets','PaymentsToAcquireOtherPropertyPlantAndEquipment','PaymentsToAcquirePropertyPlantAndEquipmentAndIntangibleAssets','PaymentsForCapitalImprovements')) if x is not None),None)
    ca,cl,ppe=I(['AssetsCurrent']),I(['LiabilitiesCurrent']),I(['PropertyPlantAndEquipmentNet','PropertyPlantAndEquipmentAndFinanceLeaseRightOfUseAssetAfterAccumulatedDepreciationAndAmortization'])
    roc=None
    if None not in(ebit,ca,cl,ppe,kas) and gics not in('Utilities','Real Estate'):
        modal=max(0,(ca-kas-inv)-(cl-pendek))+ppe
        if modal>0: roc=round(min(ebit/modal,9.99),4)
    B=lambda x,n=4:None if x is None else round(x/1e9,n)
    return[None if gp is None or not A else round(gp/A,4),B(ebit+da) if ebit is not None and da is not None else None,B(nd),B(cfo-cx) if cfo is not None and cx is not None else None,B(ebit),roc]
def tahun(e):
    """Tahun buku dari tanggal penutupannya. Tahun 52/53 minggu yang ditutup 1-10 Januari dihitung sebagai tahun sebelumnya."""
    return int(e[:4])-(e[5:7]=='01' and int(e[8:10])<=10)
def hitung_as(U, D_FOLDER):
    R=[];LOG=[]
    for x in U:
        F=json.load(open(os.path.join(D_FOLDER,x['k']+'.json')))['facts'];gabung(F,x['k'],D_FOLDER);k=x['k'];sh=x['mc']/x['p']
        fin=x['gics']=='Financials' and not any(w in x['sub'] for w in('Transaction','Exchanges','Asset Management'))
        p=pilih(F)
        if not p: LOG.append((k,'laba tidak ada'));continue
        tag,nd,(ni,akhir,fe)=p
        pref=inst(F,['PreferredStockValue','PreferredStockValueOutstanding']) if fin else {}
        # laba untuk pemegang saham biasa: tanpa bagian pemegang saham nonpengendali dan dividen saham preferen
        d2=dur(F,['NetIncomeLossAvailableToCommonStockholdersBasic']);r2=ttm(d2) if d2 else None
        if r2 and r2[1]==akhir and (fin or r2[0]<=ni*1.02 if ni>0 else True): ni=r2[0]
        elif tag=='ProfitLoss':                                                        # hanya laba gabungan yang tersedia setahun penuh
            z=empat(F,akhir);ni=z if z is not None else ni
        eq=inst(F,['StockholdersEquity','StockholdersEquityIncludingPortionAttributableToNoncontrollingInterest'])
        if not eq: LOG.append((k,'modal tidak ada'));continue
        be=max(eq);bv=eq[be]-(pref.get(be,0) if fin else 0)
        ep,sp=eps10(F);ey=sorted(ep)[-10:]
        pays=dur(F,['PaymentsOfDividendsCommonStock','PaymentsOfDividends','PaymentsOfOrdinaryDividends','DividendsCommonStockCash','DividendsCommonStock','PaymentsOfDividendsCommonStockAndRestrictedStockUnits']);dv=ttm(pays) if pays else None
        dps=dur(F,['CommonStockDividendsPerShareDeclared','CommonStockDividendsPerShareCashPaid'],'USD/shares');dt_=ttm(dps) if dps else None
        div=abs(dv[0]) if dv and dv[1]>SEGAR else 0                                   # sebagian perusahaan menulis pembayaran dividen sebagai angka minus
        da=yrs(pays);dy=yrs(dps)
        def adadiv(e): return (da.get(e) and da[e][1]>0) or (dy.get(e) and dy[e][1]>0)
        A=inst(F,['Assets']);AC=inst(F,['AssetsCurrent']);LC=inst(F,['LiabilitiesCurrent'])
        LT=inst(F,['LongTermDebtNoncurrent','LongTermDebt','LongTermDebtAndCapitalLeaseObligations'])
        cfo=yrs(dur(F,['NetCashProvidedByUsedInOperatingActivities','NetCashProvidedByUsedInOperatingActivitiesContinuingOperations']))
        rev=yrs(dur(F,['Revenues','RevenueFromContractWithCustomerExcludingAssessedTax','RevenuesNetOfInterestExpense','SalesRevenueNet','RevenueFromContractWithCustomerIncludingAssessedTax']))
        gp=yrs(dur(F,['GrossProfit']));cost=yrs(dur(F,['CostOfRevenue','CostOfGoodsAndServicesSold','CostOfGoodsSold']))
        opi=yrs(dur(F,['OperatingIncomeLoss']))
        ws=yrs(dur(F,['WeightedAverageNumberOfDilutedSharesOutstanding','WeightedAverageNumberOfSharesOutstandingBasic'],'shares'))
        na=yrs(nd)
        def prev(e,S):
            c=[z for z in S if 350<=(D(e)-D(z)).days<=380];return c[0] if c else None
        fs=None;why=[];sub=None
        if not fin:
            e=fe;q=prev(e,na)
            try:
                pp=prev(q,A) or None
                a0,a1=A[e],A[q];G=lambda z:(gp[z][1] if z in gp else rev[z][1]-cost[z][1] if z in cost else None)
                m0,m1=G(e),G(q)
                if m0 is None or m1 is None: m0,m1,sub=opi[e][1],opi[q][1],'usaha'
                l0,l1=LT.get(e),LT.get(q)
                if l0 is None or l1 is None: l0=l1=0 if not LT else (_ for _ in ()).throw(KeyError('utang'))
                s0,s1=ws[e][1],ws[q][1]
                for g1,g2,c in sp:
                    pass
                fs=[na[e][1]>0,cfo[e][1]>0,na[e][1]/a0>na[q][1]/a1,cfo[e][1]>na[e][1],l0/a0<=l1/a1 if LT else True,AC[e]/LC[e]>AC[q]/LC[q],s0<=s1*1.001,m0/rev[e][1]>m1/rev[q][1],rev[e][1]/a0>rev[q][1]/a1]
                fs=[int(z) for z in fs]
            except Exception as z: why.append('F:'+type(z).__name__+str(z)[:25])
        cr=None if fin else (AC[max(AC)]/LC[max(LC)] if AC and LC else None)
        e=ni/sh;b=bv/sh
        if not ep:  # tanpa laba per saham tunggal (mis. beberapa kelas saham)
            ep={z:na[z][1]/sh for z in na};ey=sorted(ep)[-10:]
        ep={z:ep[z] for z in ep if z in ey};rs=(na[fe][1]/sh)/ep[ey[-1]] if ep[ey[-1]] else 1;catat=''
        if rs>1.33 and tag=='ProfitLoss':
            z=empat(F,fe);rs=(z/sh)/ep[ey[-1]] if z else rs
        if not .75<=rs<=1.33 and abs(na[fe][1]/sh)>.05:
            c_=min(SPL,key=lambda z:abs(z*rs-1))
            if abs(c_*rs-1)<.1: ep={z:v/c_ for z,v in ep.items()};catat=f'pecah {c_}'
            else: catat='beda'
        d=div/sh;dq=dt_[0] if dt_ and dt_[1]>SEGAR else 0
        if dq and (not d or .72<=dq/d<=1.4): d=dq
        R.append(dict(k=k,n=x['nm'],sek=x['gics'],sub=x['sub'],p=x['p'],ch=x['ch'],mc=x['mc'],e=e,b=b,d=d,catat=catat,dps=dt_[0] if dt_ and dt_[1]>SEGAR else None,akhir=akhir,be=be,fe=fe,ey=[(z,round(ep[z],3)) for z in ey],epsfy=ep[ey[-1]] if ey else None,efy=na[fe][1]/sh,nd=sum(1 for z in sorted(na)[-10:] if adadiv(z)),npos=len(na),c=cr,fs=fs,sub_m=sub,fin=int(fin),why=why,sp=[(z[1],z[2]) for z in sp],cik=x['cik'],tag=tag,tb=None if x['gics']=='Financials' else tambahan(F,x['gics'],akhir,x['mc'])))

    return R,LOG
