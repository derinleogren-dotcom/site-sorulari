const n=require('./nes.js');const{K,C,st,pat,R,O,E,D,G,T,ln,poly,yildiz,yuz,F,gen,sar,blok,M,ok,rot}=n;
// el yazısı
const H=(x,y,t,s=36,a='start',c='#1d2b53')=>`<text x="${x}" y="${y}" font-size="${s}" text-anchor="${a}" fill="${c}" style="font-family:Caladea;font-style:italic;font-weight:700">${t}</text>`;
const Hs=(x,y,t,s,w,lh=1.4)=>{const l=sar(t,s*.84,w,400);return{S:l.map((q,i)=>H(x,y+i*s*lh,q,s)).join(''),n:l.length,h:l.length*s*lh}};
const pin=(x,y,c=C.kir)=>O(x,y,11,c,3)+O(x-3,y-3,3,'#fff',0);
const mantar=(w,h,bas)=>R(8,8,w-16,h-16,C.kah,10,4)+R(28,28,w-56,h-56,'#E3C08C',4,2.5)+(bas?(()=>{const g=gen(bas,34)+70;return R(w/2-g/2,42,g,64,'#fff',8,3)+T(w/2,86,bas,34)+pin(w/2-g/2+18,60)+pin(w/2+g/2-18,60)})():'');
const kagit=(x,y,w,h,f='#F3E3BE')=>D(`M${x+4},${y+6}L${x+w*.3},${y}L${x+w*.62},${y+5}L${x+w-3},${y+2}L${x+w},${y+h*.4}L${x+w-5},${y+h*.7}L${x+w-1},${y+h-4}L${x+w*.55},${y+h}L${x+w*.25},${y+h-5}L${x+2},${y+h-1}L${x+5},${y+h*.6}L${x},${y+h*.3}Z`,f,3.5);
const metin=(x,y,t,s,w,b=400,a='start',lh=1.32)=>{const l=sar(t,s,w,b);return{S:l.map((q,i)=>T(x,y+s+i*s*lh,q,s,a,'#222',b)).join(''),h:l.length*s*lh,n:l.length}};
// kart: ortada simge, altında metin
const kart=(x,y,w,h,i,t,o={})=>R(x,y,w,h,o.f||'#fff',12,3.5)+(o.no?O(x+30,y+30,22,C.sar)+T(x+30,y+40,o.no,28):'')+G(x+w/2,y+(o.iy||85),o.k||1,i)+blok(x+w/2,y+(o.ty||h-(h-(o.iy||85)-60*(o.k||1))/2),t,o.s||28,w-24,'middle',o.b||700);
// zaman şeridi: ol:[yıl,metin,simge], üst=simge+alt=metin
const serit=(o)=>{const W=o.W||1100,x0=70,x1=W-70,y=o.y,X=v=>x0+30+(v-o.a)/(o.b-o.a)*(x1-x0-60);return{X,S:ln(`M${x0-30},${y}H${x1+10}`,9)+D(`M${x1+8},${y-15}L${x1+42},${y}L${x1+8},${y+15}Z`,K)}};
const calis=(kod,o)=>n.uret('SB.'+kod,o);
const kos=f=>n.basla(async()=>{await require('./tortak.js').hazirla();await f()});
const zig=(x,y,w,c)=>D(`M${x},${y}h${w}`,'none',4,c);
module.exports={...n,H,Hs,pin,mantar,kagit,metin,kart,serit,uret2:calis,kos};
