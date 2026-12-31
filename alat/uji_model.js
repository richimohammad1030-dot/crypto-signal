/* Uji terbatas sembilan model pada saham Indonesia: laporan tahun buku yang sudah terbit saat itu, harga 3 dan 5 tahun lalu dari Makmur, tanpa dividen. Angkanya tampil di halaman Saham, tab Cara hitung. Pakai: node alat/uji_model.js
   Batasnya: hanya dua titik awal, saham yang sudah keluar dari bursa tidak ikut, dan jumlah saham memakai jumlah sekarang. */
const fs=require('fs');globalThis.window=globalThis;for(const f of['data/saham-laporan.js','data/saham-harga.js','saham-inti.js'])(0,eval)(fs.readFileSync('web/'+f,'utf8'));
const Q=MESIN_SAHAM(SAHAM_HARGA,SAHAM_LAPORAN),med=a=>{a=[...a].sort((x,y)=>x-y);return a.length?a[a.length>>1]:null},pf=x=>x==null?'-':(x*100).toFixed(0)+'%';
for(const[h,th,ky]of[['3 tahun',2022,'3y'],['5 tahun',2020,'5y']]){
 const R=[];for(const s of Q.DS('id')){const j=JSON.parse(fs.readFileSync(`web/data/saham/${s.k}.json`)),r=j.hr&&j.hr[ky],i=j.th.indexOf(th);if(r==null||i<3)continue;
  const p0=s.p/(1+r/100),y=k=>j[k]?j[k][i]??null:null,e=y('eps'),d=y('dps')||0,b=y('modal')!==null&&j.lb?y('modal')*1e9/j.lb:null;if(e==null||b==null||b<=0||!(p0>0))continue;
  const roe=e/b,g=Math.max(0,Math.min(.06,roe*(1-Math.min(d,e)/(e||1)))),q=.132,V=x=>b*(roe-g)/(x-g);let v=null;const E3=j.eps.slice(i-2,i+1).filter(x=>x!=null),a3=E3.reduce((x,y)=>x+y,0)/E3.length;if(e>0&&roe>g+.01){const lo=Math.min(V(q+.01),V(q-.01)),hi=Math.max(V(q+.01),V(q-.01));v=lo>p0?1:hi<p0?-1:0;if(e>1.5*a3&&v===1)v=0}
  const E5=j.eps.slice(Math.max(0,i-4),i+1).filter(x=>x!=null),a5=E5.length>=4?E5.reduce((x,y)=>x+y,0)/E5.length:null,mc=p0*j.lb/1e9,A=y('aset'),A0=j.th[i-1]===th-1?j.aset[i-1]:null,nb=!s.bank&&s.sek!=='Keuangan';
  R.push({k:s.k,r:r/100,wajar:v,epv:e>0&&a5>0?(a5/(q+.01)>p0?1:a5/(q-.01)<p0?-1:0):null,pe:e>0?e/p0:null,pbv:b/p0,ps:nb&&y('rev')>0?y('rev')/mc:null,kas:nb&&y('fcf')!==null?y('fcf')/mc:null,akrual:nb&&A>0&&y('ni')!==null&&y('ocf')!==null&&Math.abs((y('ni')-y('ocf'))/A)<=1?-(y('ni')-y('ocf'))/A:null,aset:nb&&A>0&&A0>0?-(A/A0-1):null,laba:nb&&y('gp')!=null&&A>0?y('gp')/A:null})}
 const all=R.map(x=>x.r),M=med(all),cetak=(n,A)=>console.log(n.padEnd(30),String(A.length).padStart(4),'nilai tengah',pf(med(A)).padStart(5),' di atas nilai tengah semua saham',pf(A.filter(x=>x>M).length/A.length));
 console.log('\n'+h);cetak('semua saham',all);
 for(const m of['wajar','epv'])for(const[n,t]of[['lolos',1],['tidak lolos',-1]])cetak(m+' '+n,R.filter(x=>x[m]===t).map(x=>x.r));
 for(const m of['pe','pbv','ps','kas','laba','akrual','aset']){const P=R.filter(x=>x[m]!==null).sort((a,b)=>b[m]-a[m]),z=Math.round(P.length/5);if(z<10)continue;cetak(m+' seperlima teratas',P.slice(0,z).map(x=>x.r));cetak(m+' seperlima terbawah',P.slice(-z).map(x=>x.r))}
}
