const k=require('./kk.js'),h=require('./hh.js'),o=require('./ortak.js');
const {K,C,R,O,E,D,G,T,ln,pat,yildiz,yuz,tw}=k;
// 3B blok: ortografik eğik. o: x,y sol-ön-alt; nx,ny(derin),nz; a birim; f renk ya da (i,j,k)->renk
const mix=(h,k)=>{const n=[1,3,5].map(i=>parseInt(h.slice(i,i+2),16));const to=k>0?255:0,a=Math.abs(k);return '#'+n.map(v=>Math.round(v+(to-v)*a).toString(16).padStart(2,'0')).join('')};
const blok3=(x,y,nx,ny,nz,a,f,o={})=>{const w=o.w||a,H=o.h||a,dx=o.dx||a*.5,dy=o.dy||a*.34,F=typeof f=='function'?f:()=>f;let s='';
 const g=o.g||0,X=i=>x+i*(w+g);const sw=o.sw||3;
 const P=(p,c)=>D('M'+p.map(q=>q.map(v=>v.toFixed(1)).join(',')).join('L')+'Z',c,sw);
 for(let i=0;i<nx;i++)for(let j=ny-1;j>=0;j--){const c=F(i,j,nz-1),X0=X(i)+j*dx,Y=y-nz*H-j*dy;s+=P([[X0,Y],[X0+w,Y],[X0+w+dx,Y-dy],[X0+dx,Y-dy]],mix(c,.42))}
 for(let i=nx-1;i>=0;i--){if(i<nx-1&&!g)continue;for(let j=0;j<ny;j++)for(let k=0;k<nz;k++){const X0=X(i)+w+j*dx,Y=y-k*H-j*dy;s+=P([[X0,Y],[X0+dx,Y-dy],[X0+dx,Y-dy-H],[X0,Y-H]],mix(F(i,j,k),-.16))}}
 for(let i=0;i<nx;i++)for(let k=0;k<nz;k++){s+=R(X(i),y-(k+1)*H,w,H,F(i,0,k),0,sw)+(o.on?o.on(X(i),y-(k+1)*H,w,H,i,k):'')}
 return s};
const bos=(x,y,w,h,o={})=>R(x-w/2,y-h/2,w,h,'#fff',o.r??6,o.sw||4,o.d===0?'':'stroke-dasharray="10 7"');
const ok=(x1,y1,x2,y2,w=6,c=K)=>{const a=Math.atan2(y2-y1,x2-x1),q=w*3.2;const p=(r,b)=>[x2-q*Math.cos(a+b),y2-q*Math.sin(a+b)].map(v=>v.toFixed(1)).join(',');return ln(`M${x1},${y1}L${(x2-q*.7*Math.cos(a)).toFixed(1)},${(y2-q*.7*Math.sin(a)).toFixed(1)}`,w,c)+D(`M${x2},${y2}L${p(0,.48)}L${p(0,-.48)}Z`,c,1.5,c)};
const oklu=(x1,x2,y,t,s=32,bg='#fff')=>k.olcu(x1,y,x2,y,t,{s,bg});
// metin içinde ▢ yerine boş kutu
const fm=(x,y,t,s=34,a='middle',c='#222',kal)=>{const bw=s*1.35,p=String(t).split('▢');const W=p.reduce((q,u)=>q+tw(u,s),0)+(p.length-1)*bw;let X=a=='middle'?x-W/2:a=='end'?x-W:x,z='';p.forEach((u,i)=>{if(u)z+=`<text xml:space="preserve" x="${X}" y="${y+s*.36}" font-size="${s}" fill="${c}" font-weight="700">${u}</text>`;X+=tw(u,s);if(i<p.length-1){z+=R(X+s*.08,y-s*.62,bw-s*.16,s*1.24,'#fff',4,kal||3);X+=bw}});return z};
const KS={Kerem:{stil:'kisa',sac:C.koyu,giysi:C.yes},'Ayşe':{stil:'kut',sac:C.koyu,giysi:C.mor,toka:C.kir},Yusuf:{stil:'kisa',sac:C.kes,giysi:C.tur},Ece:{stil:'orgu',sac:C.kes,giysi:C.mav},Defne:{stil:'uzun',sac:C.kes,giysi:C.kir,toka:C.sar},Can:{stil:'kivir',sac:C.koyu,giysi:C.kir},Elif:{stil:'at',sac:C.kes,giysi:C.sar,toka:C.mor},Mert:{stil:'kisa',sac:'#8A5A2B',giysi:C.mav,gozluk:1},Efe:{stil:'kisa',sac:C.kes,giysi:C.yes,yaka:1}};
const kisi=(ad,x,y,r=70,s=32)=>yuz(x,y,r,KS[ad])+T(x,y+r+s*1.15,ad,s);
const ap=(x,y,w,a,f)=>`<g transform="translate(${x},${y}) rotate(${a})">${f}</g>`;
const calis=(kod,f)=>h.basla(async()=>{const c=f();for(const[a,v]of Object.entries(c))if(/undefined|NaN/.test(v[2]))console.log('BOZUK',a);await k.uret(kod,c)});
module.exports={...k,X:h.X,sar:h.sar,blok:h.blok,tab:h.tab,igne:h.igne,mantar:h.mantar,yaprak2:h.kagit,cz:h.cz,bant:o.bant,notk:o.notk,mix,blok3,bos,ok,oklu,fm,KS,kisi,ap,calis,gen:h.gen};
