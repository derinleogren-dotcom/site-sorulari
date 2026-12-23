const C='/home/user/site-sorulari/ilkokul_havuz/_betikler/cizim/';
const X=require(C+'sahne_k02/p.js'),H=require(C+'sahne_k03/h.js').H;const Q=X.Q;
const F={ // sabit kadro
 kerem:{stil:'kisa',giysi:'#4F8FCB',kol:'kisa',altR:'#5B6670'},
 can:{stil:'kivirK',sac:'#5b3a24',giysi:'#F4F1EA',yelek:'#3F78B5',altR:'#6A5A4E'},
 efe:{stil:'yan',gozluk:1,giysi:'#5FA552',kol:'kisa',altR:'#4A5F86'},
 mert:{stil:'dik',giysi:'#fff',cizgi:'#D94B45',kol:'kisa',altR:'#4A5F86'},
 yusuf:{stil:'kisa',sac:'#2F2723',giysi:'#C93F39',altR:'#59626B'},
 elif:{stil:'orgu',sac:'#7B4B2C',giysi:'#EE8F3F',altR:'#4A5F86'},
 ece:{stil:'at',sac:'#7B4B2C',giysi:'#F29BB2',alt:'elbise',altR:'#F29BB2'},
 zeynep:{stil:'at',sac:'#3b2a20',giysi:'#F5C842',altR:'#4A5F86'},
 ayse:{stil:'kut',sac:'#3b2a20',giysi:'#fff',hirka:0,altR:'#6A5A7E',giysi:'#5FA552'},
 ela:{stil:'kisaK',sac:'#7B4B2C',giysi:'#9A78BE',altR:'#4A5F86'},
 defne:{stil:'kivir',fiyonk:'#D94B45',sac:'#5b3a24',giysi:'#F5C842',alt:'elbise',altR:'#F5C842'},
 mor:{stil:'uzun',sac:'#C98A3E',giysi:'#8C68B4',altR:'#59626B'},
 ogr:{yas:'yetiskin',stil:'uzun',sac:'#7B4B2C',giysi:'#9AA3AB',yaka:'gomlek',alt:'etek',altR:'#4B535B'},
};
let ki0;const k=(a,o)=>ki({...F[a],...o}),kk=(a,o)=>({...F[a],...o});
// boş konuşma balonu: elips + kuyruk
// saç eki: uzun kıvırcık + fiyonk (Defne)
const {bt}=X;const par=o=>{const p=X.parcalar(o);if(o.fiyonk){const h=o.sac||'#5b3a24';p.arka=p.arka;const cu=[-1,1].map(q=>[[50,-6],[57,14],[55,34],[44,50]].map(([a,b])=>Q.ES(q*a,b,15,14,h,-3,-3)).join('')).join('');p.arka+=p.govde;p.govde=bt(o,cu);p.bas+=bt(o,Q.S('M34,-60C14,-82 8,-56 34,-54C60,-50 62,-78 34,-60Z',o.fiyonk,-2,-2,2.2)+Q.O(35,-58,5.5,o.fiyonk,2))}return p};
const ki=o=>{if(!o.fiyonk)return Q.kisi(o);const p=par(o);return p.arka+p.govde+p.bas+p.kol};
const kis=(o,k={})=>{const p=par(o);return p.arka+p.govde+p.bas+(k.kafa?bt(o,k.kafa):'')+(k.orta||'')+p.kol};
const masada=(ks,m,son='')=>{const p=ks.map(k=>par(k));return p.map(a=>a.arka+a.govde+a.bas).join('')+m+p.map(a=>a.kol).join('')+son};
const balon=(x,y,rx,ry,tx,ty)=>{const s=tx<x?-1:1,b=x+s*rx*.35;return Q.D(`M${b-16},${y+ry*.8}L${tx},${ty}L${b+18},${y+ry*.78}`,'#fff')+Q.E(x,y,rx,ry,'#fff')+Q.D(`M${b-14},${y+ry*.8}L${b+(tx-b)*.12},${y+ry+4}L${b+16},${y+ry*.78}L${b+14},${y+ry*.6}H${b-12}Z`,'#fff',0)};
const temas=async(ad,ks,kol=2)=>{const fs=require('fs');const{chromium}=require('/opt/node-tools/node_modules/playwright');const b=await chromium.launch();const p=await b.newPage({viewport:{width:kol*760+10,height:600}});await p.setContent(`<style>*{margin:0}body{display:grid;grid-template-columns:repeat(${kol},750px);gap:10px;font:18px sans-serif;align-content:start}img{width:750px}</style>`+ks.map(q=>`<div>${q}<br><img src="data:image/png;base64,${fs.readFileSync(`/tmp/w/ciz/n01/png/${q}_y.png`).toString('base64')}"></div>`).join(''));fs.mkdirSync('/tmp/w/ciz/n01/t',{recursive:true});await p.screenshot({path:`/tmp/w/ciz/n01/t/${ad}.png`,fullPage:true});await b.close()};
// çalıştır: node sN.js [kod…]
const kos=async(L,ad)=>{const s=process.argv.slice(2);const M={},ks=Object.keys(L).filter(q=>!s.length||s.some(z=>q.endsWith(z)));for(const q of ks)M[q+'_y']=L[q];await Q.baski(M,'/tmp/w/ciz/n01/png');for(let i=0;i<ks.length;i+=6)await temas(ad+'_'+(i/6),ks.slice(i,i+6))};
require(C+'sahne_k02/s2.js');const N6=require(C+'sahne_k06/o.js').N,N16=require(C+'sahne_k16/c.js').N,N18=require(C+'sahne_k18/o.js').N,N19=require(C+'sahne_k19/b.js').N;
module.exports={...X,masada,par,kisi:ki,parcalar:par,kis,H,N6,N16,N18,N19,F,k,kk,balon,kos,nokta:Q.nokta,Q,elele:Q.elele,yatakta:Q.yatakta,ver:Q.ver,degnekli:Q.degnekli,tekerlekli:Q.tekerlekli,bisiklet:Q.bisiklet,sanArka:Q.sanArka,bebek:Q.bebek,omuzunaEl:Q.omuzunaEl};
