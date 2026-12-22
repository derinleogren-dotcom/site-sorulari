const fs=require('fs'),og=require('./og.js');const{K,C,R,O,E,D,G,T,ln,S,N,B,yildiz,bayrak,kafa,pat,agac}=og;
const MR='#1d2b53',IM='#1F4FB5';let WD={};
const KAR=[...new Set("\u00a0 ABCÇDEFGĞHIİJKLMNOÖPQRSŞTUÜVWXYZabcçdefgğhıijklmnoöpqrsştuüvwxyzâ0123456789.,:;?!()-–—’‘“”•…=/✓|")];
const ft={d:'DejaVu Sans',e:'El'};
const g1=(t,s,f='d',b=400)=>[...t].reduce((a,c)=>a+(c=='_'?0:c=='▢'?1.15:(WD[f+b][c]??.65)),0)*s;
const wrap=(t,s,w,f,b)=>{const o=[];for(const p of t.split('\n')){let c='';for(const k of p.split(' ')){const d=c?c+' '+k:k;if(c&&g1(d,s,f,b)>w){o.push(c);c=k}else c=d}o.push(c)}return o};
// tek satır: _altı çizili_, ▢ kırmızı kutu
function Y(x,y,t,o={}){const s=o.s||32,f=o.f||'d',b=o.b||400,c=o.c||'#222',W=g1(t,s,f,b);let cx=x-(o.a=='middle'?W/2:o.a=='end'?W:0),r='',u=false;
 for(const p of t.split(/([_▢])/)){if(!p)continue;if(p=='_'){u=!u;continue}const w=g1(p,s,f,b);
  if(p=='▢')r+=`<rect x="${cx+s*.1}" y="${y-s*.84}" width="${s*.95}" height="${s*1.02}" rx="4" fill="#fff" stroke="#D02A22" stroke-width="4"/>`;
  else{r+=`<text x="${cx}" y="${y}" font-size="${s}" font-family="${ft[f]}" font-weight="${b}" fill="${c}" xml:space="preserve">${p}</text>`;if(u)r+=`<path d="M${cx},${y+s*.2}H${cx+w}" stroke="${o.uc||'#222'}" stroke-width="3.5"/>`}
  cx+=w}return r}
// sarılmış blok; dönüş {s,h,n}; y = ilk satırın üst kenarı
function P(x,y,w,t,o={}){const s=o.s||32,lh=o.lh||Math.round(s*1.4),l=wrap(t,s,w,o.f||'d',o.b||400);const X=o.a=='middle'?x+w/2:o.a=='end'?x+w:x;return{s:l.map((q,i)=>Y(X,y+i*lh+lh/2+s*.35,q,o)).join(''),h:l.length*lh,n:l.length}}
// paragraflar: [metin, seçenek]
function PS(x,y,w,ar,o={}){let s='',h=0;for(const q of ar){const[t,p={}]=Array.isArray(q)?q:[q];h+=p.ust||0;const r=P(x+(p.gir||0),y+h,w-(p.gir||0),t,{...o,...p});s+=r.s;h+=r.h+(p.bos??o.bos??0)}return{s,h}}
// defter/kâğıt; ar satır aralığı; satırlar yazı tabanına oturur
function KG(x,y,w,ar,o={}){const lh=o.lh||62,m=o.m??74,ust=o.ust??22,p=PS(x+m,y+ust,w-m-(o.sag??28),ar,{s:34,c:MR,...o,lh});const h=Math.max(o.h||0,ust+p.h+(o.alt??24));let s=R(x,y,w,h,o.z||'#FFFEF8',o.r??8,3);
 const ci=o.ci||'#A9CBE8';if(o.tip=='kare'){for(let a=28;a<w-3;a+=28)s+=ln(`M${x+a},${y+2}V${y+h-2}`,1.2,'#C5DCEB');for(let a=28;a<h-3;a+=28)s+=ln(`M${x+2},${y+a}H${x+w-2}`,1.2,'#C5DCEB')}
 else if(o.tip!='duz'){for(let k=ust+lh*.5+(o.s||34)*.35+9;k<h-8;k+=lh)s+=ln(`M${x+3},${y+k}H${x+w-3}`,1.8,ci);if(m>=64)s+=ln(`M${x+52},${y+3}V${y+h-3}`,2.5,'#E08A86')}
 return{s:s+p.s,h,in:p.s}}
const yirtik=(x,y,w)=>{let d=`M${x},${y}`;const n=Math.round(w/22);for(let i=1;i<=n;i++)d+=`L${x+w*i/n},${y+(i%2?-9:0)}`;return D(d+`V${y+6}H${x}Z`,'#FFFEF8',0)+ln(d,3)};
const igne=(x,y,f=C.kir)=>ln(`M${x},${y}L${x-8},${y+24}`,3.5,'#666')+O(x,y,12,f,3)+O(x-4,y-4,3,'#fff',0);
const bant=(x,y,w,a=0)=>`<rect x="${x-w/2}" y="${y-15}" width="${w}" height="30" fill="#E9DDB0" stroke="${K}" stroke-width="2" transform="rotate(${a} ${x} ${y})"/>`;
const rot=(x,y,a,s)=>`<g transform="translate(${x},${y}) rotate(${a})">${s}</g>`;
// imza: merkez (cx,cy)
const imza=(cx,cy,t,o={})=>{const s=o.s||54,w=g1(t,s,'e',700),c=o.c||IM;return rot(cx,cy,o.a??-5,Y(-w/2,s*.28,t,{s,f:'e',b:700,c})+(o.duz?ln(`M${-w/2},${s*.46}H${w/2}`,3,c):o.kuy===0?'':ln(`M${-w/2+4},${s*.46}C${-w/6},${s*.36} ${w/4},${s*.56} ${w/2+10},${s*.3}`,2.6,c)))};
// tablo
function TB(o){const s0=o.s||30,x0=o.x??20;let y=o.y??20,s='',ys=[];const W=o.w.reduce((a,b)=>a+b);const y0=y;let ic='';
 const sat=(r,j,bas)=>{const hs=r.map((v,i)=>typeof v=='string'?wrap(v,s0,o.w[i]-30,'d',bas||i==0&&o.kal!==0?700:400).length*s0*1.32+26:0);const h=Math.max(bas?(o.hh||66):(o.rh||72),...hs);let x=x0;ys.push(y);
  r.forEach((v,i)=>{s+=R(x,y,o.w[i],h,bas?(o.hf||'#CFE3F5'):o.zf?.(j,i)||(j%2?'#F6F8FA':'#fff'),0,3);if(typeof v=='function')ic+=v(x+o.w[i]/2,y+h/2,x,y,o.w[i],h);else if(v){const b=bas||i==0&&o.kal!==0?700:400,sol=!bas&&(o.sol||[0]).includes(i),n=wrap(v,s0,o.w[i]-30,'d',b).length;ic+=P(x+15,y+h/2-n*s0*.66,o.w[i]-30,v,{s:s0,b,lh:s0*1.32,a:sol?'start':'middle'}).s}x+=o.w[i]});y+=h};
 if(o.bas)sat(o.bas,-1,true);o.sat.forEach((r,j)=>sat(r,j));
 return{s:s+`<rect x="${x0}" y="${y0}" width="${W}" height="${y-y0}" fill="none" stroke="${K}" stroke-width="5"/>`+ic,h:y-y0,y,W,ys}}
const bas=(t,o={})=>P(o.x??20,o.y??14,o.w||860,t,{s:o.s||38,b:700,a:'middle',c:o.c||'#222'});
// telefon mesajları: [sag?,metin]
function TEL(ad,ms,o={}){const W=760,x=40,w=680;let y=170,s='';for(const[sg,t]of ms){const s0=32,mw=470,l=wrap(t,s0,mw,'d',400),bw=Math.max(...l.map(q=>g1(q,s0)))+44,bh=l.length*44+28,bx=sg?x+w-36-bw:x+36;
  const x1=bx+bw,y1=y+bh,q=20;s+=D(sg?`M${bx+q},${y}H${x1-q}Q${x1},${y} ${x1},${y+q}V${y1-22}L${x1+20},${y1}H${bx+q}Q${bx},${y1} ${bx},${y1-q}V${y+q}Q${bx},${y} ${bx+q},${y}Z`:`M${bx+q},${y}H${x1-q}Q${x1},${y} ${x1},${y+q}V${y1-q}Q${x1},${y1} ${x1-q},${y1}H${bx-20}L${bx},${y1-22}V${y+q}Q${bx},${y} ${bx+q},${y}Z`,sg?'#CDECC0':'#fff',3)+P(bx+22,y+14,mw+6,t,{s:s0,lh:44}).s;y+=bh+26}
 const H=y+110;return[W,H+20,R(x-14,14,w+28,H-14,'#39424E',52,4)+R(x,58,w,H-128,o.z||'#E8EEF1',4,3)+R(x,58,w,86,o.ust||'#2E7D6B',4,3)+og.silu(x+66,101,30)+Y(x+116,114,ad,{s:38,b:700,c:'#fff'})+R(330,32,100,10,'#8d97a3',5,0)+O(380,H-36,18,'#8d97a3',2.5)+s]}
// sütun grafik; dönüş svg; (x,y) sol üst, w genişlik
function GR(o){const{x=20,y=20,w=860,v,k,mx,ad=1,b=40,ek}=o;const xl=x+110,yt=y+(o.t?70:16),yb=yt+mx/ad*b,xr=x+w;let s=o.t?Y((xl+xr)/2,y+38,o.t,{s:o.ts||36,b:700,a:'middle'}):'';
 for(let i=0;i<=mx;i+=ad){const q=yb-i/ad*b;s+=ln(`M${xl},${q}H${xr}`,1.8,'#AEB7BF')+Y(xl-14,q+10,''+i,{s:28,a:'end'})}
 const a=(xr-xl)/v.length;v.forEach((n,i)=>{const bw=o.bw||a*.56,X=xl+a*(i+.5);s+=R(X-bw/2,yb-n/ad*b,bw,n/ad*b,Array.isArray(o.f)?o.f[i]:o.f,0,3);if(k)s+=Y(X,yb+40,k[i],{s:o.ks||28,b:700,a:'middle'})});
 return{s:s+ln(`M${xl},${yt-12}V${yb}H${xr}`,5)+`<text transform="translate(${x+28},${(yt+yb)/2}) rotate(-90)" font-size="29" text-anchor="middle" font-weight="700" fill="#222">${ek}</text>`,yb:yb+(k?58:20)}}
const kirpi=(uyku)=>D('M-100,40C-116,-20 -84,-82 -10,-86C48,-88 76,-46 78,-6L70,40Z','#7A5236',3)+[...Array(13)].map((_,i)=>{const a=(188+i*12.5)/57.3,c=Math.cos(a),s=Math.sin(a);return D(`M${-14+78*c-9*-s},${10+82*s-9*c}L${-14+112*c},${10+116*s}L${-14+78*c+9*-s},${10+82*s+9*c}`,'#7A5236',3)}).join('')+ln('M-70,-10l-10,-16M-44,-34l-8,-18M-14,-42l0,-20M16,-34l8,-18M-50,8l-12,-14M-24,-10l-6,-18M6,-10l6,-18M-74,20l-14,-10M-30,24l-10,-14M0,20l2,-18',4,'#D9B48A')+D('M34,42C22,8 40,-18 66,-16C92,-12 100,10 122,16C126,26 116,36 104,40Z','#EBCB9F',3)+O(120,18,8,'#222',0)+(uyku?ln('M68,8Q78,17 88,8',4):O(78,6,5,'#222',0))+E(44,-8,11,12,'#EBCB9F')+ln('M108,32Q98,36 90,30',2.8)+E(-62,44,17,8,'#EBCB9F')+E(-16,46,17,8,'#EBCB9F')+E(40,46,17,8,'#EBCB9F');
const cic=(x,y,r=20,f=C.kir,o)=>og.cic5(x,y,r*.6,f,o);
const balon=(x,y,r,f,ip=80)=>ln(`M${x},${y+r*1.2}q10,${ip*.4} 0,${ip*.6}t0,${ip*.5}`,2.5,'#666')+D(`M${x-6},${y+r*1.3}L${x},${y+r*1.15}L${x+6},${y+r*1.3}Z`,f,2.5)+E(x,y,r,r*1.2,f)+ln(`M${x-r*.5},${y-r*.3}Q${x-r*.4},${y-r*.75} ${x},${y-r*.85}`,4,'#fff');
const gri=(x,y,w,n,a=30,son=.6)=>[...Array(n)].map((_,i)=>ln(`M${x},${y+i*a}H${x+w*(i==n-1?son:1)}`,8,'#C6CBD0')).join('');
let defsEk='';
async function uret(kod,ciz){const{chromium}=require('/opt/node-tools/node_modules/playwright');const b=await chromium.launch();try{const p=await b.newPage({viewport:{width:1200,height:1000},deviceScaleFactor:2});
 const F=fs.readFileSync(__dirname+'/caveat.ttf').toString('base64');const css=`@font-face{font-family:El;src:url(data:font/ttf;base64,${F});font-weight:400 700}*{margin:0}body{background:#fff}svg{display:block;font-family:'DejaVu Sans';font-kerning:none;font-variant-ligatures:none;font-feature-settings:"calt" 0}`;
 await p.setContent(`<style>${css}</style><p style="font-family:El">a<b>a</b></p>`);
 WD=await p.evaluate(async(kar)=>{await document.fonts.load('400 100px El');await document.fonts.load('700 100px El');const c=document.createElement('canvas').getContext('2d'),o={};c.fontKerning='none';for(const[f,n]of[['d','DejaVu Sans'],['e','El']])for(const b of[400,700]){c.font=`${b} 100px "${n}"`;const q=o[f+b]={};for(const k of kar)q[k]=c.measureText(k).width/100}return o},KAR);
 og.basla_defs?.();const d='/tmp/w/ciz/'+kod;fs.mkdirSync(d,{recursive:true});const sec=process.argv[2];
 for(const[ad,f]of Object.entries(ciz)){if(sec&&!`${kod}_${ad}`.includes(sec))continue;const[w,h,s]=f();const defs=og.defsAl();
  await p.setContent(`<style>${css}</style><svg xmlns="http://www.w3.org/2000/svg" width="${w}" height="${Math.ceil(h)}" viewBox="0 0 ${w} ${Math.ceil(h)}"><defs>${defs}</defs><rect width="100%" height="100%" fill="#fff"/>${s}</svg>`);await p.evaluate(()=>document.fonts.ready);
  const bb=await p.evaluate(()=>{const o=document.querySelector('svg').getBBox();return[...document.querySelectorAll('svg text')].filter(t=>{const r=t.getBoundingClientRect(),v=document.querySelector('svg').getBoundingClientRect();return r.left<2||r.right>v.right-2||r.bottom>v.bottom+4||r.top<-6}).map(t=>t.textContent)});if(bb.length)console.log('TAŞMA',kod,ad,bb);
  await(await p.$('svg')).screenshot({path:`${d}/${kod}_${ad}_y.png`})}}finally{await b.close()}}
module.exports={...og,MR,IM,g1,wrap,Y,P,PS,KG,yirtik,igne,bant,rot,imza,TB,bas,TEL,GR,kirpi,cic,balon,gri,uret};
