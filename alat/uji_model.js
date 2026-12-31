/* Uji terbatas model Nilai Wajar dan PER pada saham Indonesia: laporan tahun buku yang sudah terbit saat itu, harga 3 dan 5 tahun lalu dari Makmur, tanpa dividen. Angkanya tampil di halaman Saham, tab Cara hitung. Pakai: node alat/uji_model.js */
const fs=require('fs'),vm=require('vm');globalThis.window=globalThis;for(const f of['data/saham-laporan.js','data/saham-harga.js','saham-inti.js'])(0,eval)(fs.readFileSync('web/'+f,'utf8'));
const Q=MESIN_SAHAM(SAHAM_HARGA,SAHAM_LAPORAN),med=a=>{a=[...a].sort((x,y)=>x-y);return a.length?a[a.length>>1]:null},pf=x=>x==null?'-':(x*100).toFixed(0)+'%';
for(const[h,th,ky]of[['3 tahun',2022,'3y'],['5 tahun',2020,'5y']]){
 const R=[];for(const s of Q.DS('id')){const j=JSON.parse(fs.readFileSync(`web/data/saham/${s.k}.json`));const r=j.hr&&j.hr[ky],i=j.th.indexOf(th);if(r==null||i<3)continue;const p0=s.p/(1+r/100),e=j.eps&&j.eps[i],d=(j.dps&&j.dps[i])||0;const lb=j.lb;const b=j.modal[i]!=null&&lb?j.modal[i]*1e9/lb:null;if(e==null||b==null||b<=0||!(p0>0))continue;
  const roe=e/b,g=Math.max(0,Math.min(.06,roe*(1-Math.min(d,e)/(e||1)))),q=.132,V=x=>b*(roe-g)/(x-g);let v=null;const E3=j.eps.slice(i-2,i+1).filter(x=>x!=null),a3=E3.reduce((x,y)=>x+y,0)/E3.length;if(e>0&&roe>g+.01){const lo=Math.min(V(q+.01),V(q-.01)),hi=Math.max(V(q+.01),V(q-.01));v=lo>p0?1:hi<p0?-1:0;if(e>1.5*a3&&v===1)v=0}
  R.push({k:s.k,r:r/100,v,per:e>0?p0/e:null,mc:s.mc})}
 const all=R.map(x=>x.r);console.log('\n'+h,'n',R.length,'median semua',pf(med(all)),'naik',pf(all.filter(x=>x>0).length/all.length));
 for(const[n,f]of[['lolos',x=>x.v===1],['di tengah',x=>x.v===0],['tidak lolos',x=>x.v===-1],['tidak dihitung/rugi',x=>x.v===null]]){const A=R.filter(f).map(x=>x.r);console.log(n.padEnd(20),A.length,'median',pf(med(A)),'rata',pf(A.reduce((a,b)=>a+b,0)/A.length),'mengalahkan median',pf(A.filter(x=>x>med(all)).length/A.length))}
 const P=R.filter(x=>x.per).sort((a,b)=>a.per-b.per),z=P.length/5|0;for(let q=0;q<5;q++){const A=P.slice(q*z,(q+1)*z).map(x=>x.r);console.log('PER kelompok',q+1,'median',pf(med(A)),'rata',pf(A.reduce((a,b)=>a+b,0)/A.length))}
}
