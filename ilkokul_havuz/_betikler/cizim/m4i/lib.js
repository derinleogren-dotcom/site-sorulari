const A=require('./m1a.js');const fs=require('fs');const W0=require('./w.json');
const {K,R,B,G,Y,O,P,Pk,Br,Gr,W,S,LG,LB,Sand,Tan,NS,c,e,r,p,l,st,g,rep}=A;
const wd=(s,z,f='d')=>[...s].reduce((q,x)=>q+(W0[f][x]??.7),0)*z;
const T=(x,y,s,z=30,o={})=>`<text x="${x}" y="${y+z*.36}" font-size="${z}" font-weight="bold" text-anchor="${o.a||'middle'}" fill="${o.f||'#2b2f36'}" stroke="none">${s}</text>`;
const HC='#26417a';
const H=(x,y,s,z=54,o={})=>`<text x="${x}" y="${y+z*.31}" font-size="${z}" font-family="Cav" font-weight="700" text-anchor="${o.a||'middle'}" fill="${o.f||HC}" stroke="none">${s}</text>`;
const N0=n=>Array.from({length:n},(_,i)=>i);
// eşitlik: '▢' boş kutu, '[20]' el yazılı kutu, '{ad}' o.sub
const parts=(s,z,o)=>s.split(' ').map(k=>{const bw=z*(o.bw||1.6),bh=z*(o.bh||1.4);
 if(k=='▢')return[bw,(x,y)=>r(x,y-bh/2,bw,bh,o.bf||W,8,st(K,3.5))];
 if(k[0]=='[')return[bw,(x,y)=>r(x,y-bh/2,bw,bh,o.bf||W,8,st(K,3.5))+H(x+bw/2,y,k.slice(1,-1),z*1.25,{f:o.hc})];
 if(k[0]=='{'){const q=o.sub[k.slice(1,-1)];return[q[0],q[1]]}
 return[wd(k,o.h?z*1.0:z,o.h?'h':'d'),(x,y)=>o.h?H(x,y,k,z,{a:'start',f:o.f}):T(x,y,k,z,{a:'start',f:o.f})]});
const eqw=(s,z,o={})=>{const q=parts(s,z,o),gp=z*(o.g||.34);return q.reduce((a,b)=>a+b[0],0)+gp*(q.length-1)};
const eq=(cx,cy,s,z=48,o={})=>{const q=parts(s,z,o),gp=z*(o.g||.34);let x=o.a=='start'?cx:cx-eqw(s,z,o)/2;return q.map(([w,f])=>{const b=f(x,cy);x+=w+gp;return b}).join('')};
const box=(cx,cy,w=80,h=70,f=W)=>r(cx-w/2,cy-h/2,w,h,f,8,st(K,3.5));
// etiket: ortalı çok satır
const tag=(cx,cy,lines,z=28,o={})=>{lines=[].concat(lines);const w=o.w||Math.max(...lines.map(s=>wd(s,z)))+z*1.1,h=lines.length*z*1.4+z*.5;return r(cx-w/2,cy-h/2,w,h,o.f||'#FFF6D8',o.rx??8,st(K,3))+lines.map((s,i)=>T(cx,cy+(i-(lines.length-1)/2)*z*1.4,s,z,{f:o.c})).join('')};
const tabela=(cx,cy,lines,z,yb,o={})=>r(cx-7,cy,14,yb-cy,Br)+tag(cx,cy,lines,z,o);
// defter: k='kare'|'cizgi'
const defter=(x,y,w,h,k='cizgi',s=62,o={})=>{let b=r(x,y,w,h,o.f||'#FFFEF8',10);
 if(k=='kare'){for(let i=s;i<w-2;i+=s)b+=l(x+i,y+2,x+i,y+h-2,st('#BBD4E8',1.6));for(let i=s;i<h-2;i+=s)b+=l(x+2,y+i,x+w-2,y+i,st('#BBD4E8',1.6))}
 else{for(let i=o.t||s;i<h-8;i+=s)b+=l(x+4,y+i,x+w-4,y+i,st('#A9CBE8',2));b+=l(x+66,y+3,x+66,y+h-3,st('#E9A0A0',2.5))}
 if(o.sp!==0)b+=rep(Math.floor((h-20)/44),i=>c(x+26,y+34+i*44,8,W)+p(`M${x+26} ${y+34+i*44}Q${x-26} ${y+18+i*44} ${x-14} ${y+42+i*44}`,'none',st('#7b8189',4)));
 return b+r(x,y,w,h,'none',10)};
const kagit=(x,y,w,h,f,rot=0)=>g(x+w/2,y+h/2,r(-w/2,-h/2,w,h,f,4)+p(`M${w/2-34} ${h/2}L${w/2} ${h/2-34}H${w/2-34}Z`,'#ffffff',st(K,2)),1,rot);
const para=(x,y,s,f='#8FCB9B',k=1,rot=0)=>g(x,y,r(-105,-52,210,104,f,6)+r(-95,-42,190,84,'#ffffff',4,'fill-opacity=".55" '+st(K,1.5))+c(-62,0,26,f)+c(-62,0,18,W)+p('M-70 8Q-62 -14 -54 8Z',f,st(K,1.5))+p('M-24 -30h110M-24 30h110','none',st(K,1.5))+T(32,0,s,s.length>4?32:40),k,rot);
const zemin=(w,y,h,f)=>r(-5,y,w+10,h+10,f);
const raf=(x,y,w,f=Br)=>r(x,y,w,18,f,3);
const ahsap=(x,y,w,h,f=Tan)=>r(x,y,w,h,f,4)+rep(Math.floor(h/26),i=>p(`M${x+20+(i%3)*w*.18} ${y+16+i*26}h${w*.3}M${x+w*.62-(i%2)*40} ${y+20+i*26}h${w*.22}`,'none',st('#B07F45',2)));
const ayrac=(x1,x2,y,h=22)=>{const m=(x1+x2)/2;return p(`M${x1} ${y}Q${x1} ${y-h/2} ${x1+h/2} ${y-h/2}H${m-h/2}Q${m} ${y-h/2} ${m} ${y-h}Q${m} ${y-h/2} ${m+h/2} ${y-h/2}H${x2-h/2}Q${x2} ${y-h/2} ${x2} ${y}`,'none',st(K,4))};
const okuc=(x,y,a,f=K,s=1)=>g(x,y,p('M0 0L-20 -10V10Z',f,st(f,2)),s,a);
// yay; x1->x2, tepe h (yukarı +), ok
const yay=(x1,x2,y,h,col=R,o={})=>p(`M${x1} ${y}Q${(x1+x2)/2} ${y-2*h} ${x2} ${y}`,'none',st(col,o.w||5)+(o.d?` stroke-dasharray="${o.d}"`:''))+(o.ok===0?'':okuc(x2,y,Math.atan2(2*h,(x2-x1)/2)*180/Math.PI,col));
const dogru=(x0,y,u,n,o={})=>l(x0-26,y,x0+n*u+34,y,st(K,4.5))+okuc(x0+n*u+46,y,0)+rep(n+1,i=>(o.tick&&!o.tick(i))?'':l(x0+i*u,y-13,x0+i*u,y+13,st(K,4))+(o.lab&&o.lab(i)!==''?T(x0+i*u,y+40,String(o.lab(i)),o.z||28):''));
const kurbaga=(x,y,s=1,f=G)=>g(x,y,e(-34,-14,20,14,f)+e(34,-14,20,14,f)+e(-34,-3,20,6,f)+e(34,-3,20,6,f)+e(0,-28,38,28,f)+e(0,-18,22,16,'#F4F3D0',st(K,1.5))+l(-16,-12,-18,0,st(K,8))+l(16,-12,18,0,st(K,8))+l(-16,-12,-18,0,st(f,4))+l(16,-12,18,0,st(f,4))+c(-18,-54,13,f)+c(18,-54,13,f)+c(-18,-55,7,W,st(K,1.5))+c(18,-55,7,W,st(K,1.5))+c(-18,-54,3.5,K)+c(18,-54,3.5,K)+p('M-18 -37Q0 -26 18 -37'),s);
const portakal=(x,y,q=20,f=O)=>c(x,y,q,f)+c(x-q*.3,y+q*.2,q*.07,K,NS)+c(x+q*.3,y+q*.35,q*.07,K,NS)+c(x+q*.1,y+q*.05,q*.07,K,NS)+p(`M${x} ${y-q*.75}q${q*.5} ${-q*.7} ${q*.95} ${-q*.35}q${-q*.4} ${q*.55} ${-q*.95} ${q*.35}Z`,G,st(K,1.8));
const kasa=(x,y,w,h,f=Tan)=>r(x+8,y-10,16,h+10,f)+r(x+w-24,y-10,16,h+10,f)+rep(3,i=>r(x,y+i*h/3+3,w,h/3-6,f,3)+c(x+16,y+(i+.5)*h/3,2.5,K,NS)+c(x+w-16,y+(i+.5)*h/3,2.5,K,NS));
const file=(cx,cy,rx,ry,col=R)=>{const id='n'+Math.round(cx)+'_'+Math.round(cy);return `<clipPath id="${id}"><ellipse cx="${cx}" cy="${cy}" rx="${rx}" ry="${ry}"/></clipPath><g clip-path="url(#${id})">`+rep(Math.ceil((rx+ry)*2/26),i=>{const q=-rx-ry+i*26;return l(cx+q-ry,cy-ry,cx+q+ry,cy+ry,st(col,1.8))+l(cx+q+ry,cy-ry,cx+q-ry,cy+ry,st(col,1.8))})+'</g>'+e(cx,cy,rx,ry,'none',st(col,3.5))+p(`M${cx-16} ${cy-ry+3}Q${cx} ${cy-ry-10} ${cx-14} ${cy-ry-34}H${cx+14}Q${cx} ${cy-ry-10} ${cx+16} ${cy-ry+3}Z`,col)+r(cx-11,cy-ry-16,22,10,Y,4)};
const agac=(x,y,s=1,f=G)=>g(x,y,r(-9,-50,18,50,Br)+p('M0 -150C32 -156 52 -132 46 -110C66 -96 58 -58 28 -58C14 -44 -14 -44 -28 -58C-58 -58 -66 -96 -46 -110C-52 -132 -32 -156 0 -150Z',f),s);
const tablo=(x,y,ws,h,rows,o={})=>{let b='';rows.forEach((q,i)=>{let X=x;q.forEach((s,j)=>{b+=r(X,y+i*h,ws[j],h,i==0?(o.hd||LB):(i%2?W:'#F6F7F8'),0,st(K,2.5))+(typeof s=='function'?s(X+ws[j]/2,y+(i+.5)*h):T(X+ws[j]/2,y+(i+.5)*h,s,i==0?(o.hz||28):(o.z||32)));X+=ws[j]})});return b+r(x,y,ws.reduce((a,v)=>a+v,0),h*rows.length,'none',0,st(K,4))};
const kart=(cx,cy,w,h,f,ic,rot=0)=>g(cx,cy,r(-w/2,-h/2,w,h,f,14,st(K,3.5))+r(-w/2+9,-h/2+9,w-18,h-18,W,8,st(K,1.8))+ic,1,rot);
const canta=0;
const run=async(D)=>{const{chromium}=require('/opt/node-tools/node_modules/playwright');const F=fs.readFileSync(__dirname+'/caveat.ttf').toString('base64');const only=process.argv.slice(2);const br=await chromium.launch();const pg=await br.newPage({deviceScaleFactor:2,viewport:{width:900,height:700}});
 await pg.setContent(`<style>@font-face{font-family:Cav;src:url(data:font/ttf;base64,${F});font-weight:400 700}</style><body style="margin:0"><span style="font-family:Cav;font-weight:700;position:absolute;top:-99px">a</span><div id="q"></div>`);await pg.evaluate(()=>document.fonts.ready);let n=0;
 for(const[k,[w,h,b]]of Object.entries(D)){if(only.length&&!only.some(o=>k.endsWith(o)))continue;if(/undefined|NaN/.test(b))console.log('BOZUK',k);const d='/tmp/w/ciz/'+k.split('_')[0];fs.mkdirSync(d,{recursive:true});await pg.setViewportSize({width:Math.ceil(w),height:Math.ceil(h)});await pg.evaluate(s=>{document.getElementById('q').innerHTML=s},A.svg(w,h,b).replace('<svg ','<svg style="display:block" '));await pg.screenshot({path:`${d}/${k}_y.png`});n++}
 await br.close();console.log(n)};
module.exports={...A,wd,T,H,HC,N0,eq,eqw,box,tag,tabela,defter,kagit,para,zemin,raf,ahsap,ayrac,okuc,yay,dogru,kurbaga,portakal,kasa,file,agac,tablo,kart,run};
