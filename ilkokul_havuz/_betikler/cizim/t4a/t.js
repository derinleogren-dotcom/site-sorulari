const P=require('./p.js'),n=require('./nes.js'),Z0=require('./sek.js');
const {K,C,st,pat,R,O,E,D,G,T,poly,yildiz,gen,sar,MR,defterZ,igne,bant,notk,yuz,ln}=P;
const Pm=P.M,N=P.N,oN=P.H.N,B=P.H.B,A=n.A,X=n.M,S=P.S,Z=Z0.Z;
const F={...P.H.F,ada:{stil:'kut',sac:'#C98B45',giysi:C.mav,toka:C.kir},duru:{stil:'at',sac:'#222',giysi:C.mor,toka:C.sar},ali:{stil:'kisa',sac:'#222',giysi:C.kir,yaka:1},nermin:{stil:'topuz',sac:'#B9B0A8',gozluk:1,giysi:C.yes},anne:{stil:'uzun',sac:C.kes,giysi:C.tur},abla:{stil:'uzun',sac:'#6b2f1c',giysi:C.mor,gozluk:1}};
const kisi=(k,x,y,r,ad,s=28)=>yuz(x,y,r,F[k])+(ad?T(x,y+r+s+6,ad,s):'');
// çok satırlı metin, y=üst; yükseklik hesapla
const LH=1.34;
const ms=(t,s,w,b=400)=>sar(t,s,w,b).length*s*LH;
const yaz=(x,y,t,s,w,o={})=>{const a=o.a||'start',b=o.b||400;return sar(t,s,w,b).map((q,i)=>T(a=='middle'?x+w/2:x,y+s*.98+i*s*LH,q,s,a,o.c||'#222',b)).join('')};
const ok=(x1,y1,x2,y2,c=K,w=6,q=20)=>{const a=Math.atan2(y2-y1,x2-x1);return ln(`M${x1},${y1}L${x2-q*.7*Math.cos(a)},${y2-q*.7*Math.sin(a)}`,w,c)+D(`M${x2},${y2}L${x2-q*Math.cos(a-.5)},${y2-q*Math.sin(a-.5)}L${x2-q*Math.cos(a+.5)},${y2-q*Math.sin(a+.5)}Z`,c,1,c)};
const no=(x,y,i,f=C.sar,r=24)=>O(x,y,r,f,3)+T(x,y+r*.42,i,r*1.2);
const tik=P.tik,car=P.car;
const hilal=(x,y,r)=>O(x,y,r,'#D8161B',0)+O(x+r*.3,y,r*.8,'#fff',0);
const ilk=()=>ln('M-16,-28V-42H16V-28',7,'#555')+R(-46,-28,92,66,'#fff',9)+hilal(0,5,23);
// başlık satırı: ortalı yazı + iki yandan simge
const bas=(W,t,o={})=>{const s=o.s||36,l=sar(t,s,W-(o.i?230:60),700),g=Math.max(...l.map(q=>gen(q,s)));return l.map((q,i)=>T(W/2+(o.i?42:0),58+i*s*1.25,q,s)).join('')+(o.i?G(W/2-g/2-22,49+(l.length-1)*s*.62,typeof o.k=='number'?o.k:.62,o.i):'')};
const basH=(W,t,o={})=>72+sar(t,o.s||36,W-(o.i?230:60),700).length*(o.s||36)*1.25-(o.s||36)*.55;
// tablo: hücre: metin | '✓' '✗' | {t,i,k} (üstte simge) | {t,i,k,yan:1} | {y:n,m:3} yıldız | '?' | fn(cx,cy)
function tb(o){const W=o.w.reduce((a,b)=>a+b)+40,s=o.s||30,mn=o.rh||78;let y=o.ad?basH(W,o.ad,o)+8:20,Sx=o.ad?bas(W,o.ad,o):'';const y0=y;
 const hh=(v,w,b)=>typeof v=='string'?((v=='✓'||v=='✗'||v=='?')?60:v?ms(v,s,w-30,b)+30:0):typeof v=='function'?0:v.y!=null?60:v.yan?Math.max(100*(v.k||.7)+16,ms(v.t,s,w-130*(v.k||.7)-34,b)+30):100*(v.k||.7)+22+(v.t?ms(v.t,s,w-20,b):0);
 const hc=(v,x,yy,w,h,i,b)=>{const cx=x+w/2,cy=yy+h/2;if(typeof v=='function')return v(cx,cy,w,h);if(v=='✓')return tik(cx,cy,1.05);if(v=='✗')return car(cx,cy,1.05);if(v=='?')return T(cx,cy+17,'?',48,'middle','#C0392B');
  if(typeof v=='string')return v?(i==0&&!o.orta)||(o.sola&&o.sola.includes(i))?yaz(x+18,cy-ms(v,s,w-30,b)/2-2,v,s,w-30,{b}):yaz(x+10,cy-ms(v,s,w-30,b)/2-2,v,s,w-20,{b,a:'middle'}):'';
  if(v.y!=null)return[...Array(v.m)].map((_,j)=>yildiz(cx+(j-(v.m-1)/2)*(v.a||46),cy+2,v.r||20,j<v.y?C.sar:(v.bos||'#fff'),2.5)).join('');
  const k=v.k||.7;if(v.yan)return G(x+18+50*k+4,cy,k,v.i)+yaz(x+130*k+14,cy-ms(v.t,s,w-130*k-34,b)/2-2,v.t,s,w-130*k-34,{b});
  const H=100*k+(v.t?ms(v.t,s,w-20,b)+6:0);return G(cx,cy-H/2+50*k,k,v.i)+(v.t?yaz(x+10,cy-H/2+100*k+4,v.t,s,w-20,{b,a:'middle'}):'')};
 if(o.bas){let x=20;const h=Math.max(66,...o.bas.map((v,i)=>v?hh(v,o.w[i],700):0));o.bas.forEach((v,i)=>{Sx+=R(x,y,o.w[i],h,o.hf||'#CFE3F5',0,3)+(v?hc(typeof v=='string'?v:v,x,y,o.w[i],h,o.orta0?0:1,700):'');x+=o.w[i]});y+=h}
 o.sat.forEach((r,j)=>{let x=20;const h=Math.max(mn,...r.map((v,i)=>hh(v,o.w[i],(i==0&&!o.ince)||o.kalin?700:400)));r.forEach((v,i)=>{Sx+=R(x,y,o.w[i],h,(i==0&&o.sol)?(Array.isArray(o.sol)?o.sol[j]:o.sol):(o.alt||['#fff','#F7F8FA'])[j%2],0,3)+hc(v,x,y,o.w[i],h,i,(i==0&&!o.ince)||o.kalin?700:400);x+=o.w[i]});y+=h});
 return[W,Math.ceil(y+20),Sx+`<rect x="20" y="${y0}" width="${W-40}" height="${y-y0}" fill="none" ${st(5)}/>`]}
// dikey sütun grafiği
function gr(o){const nn=o.k.length,st0=o.st||2,b=(o.h||380)/o.mx,W=o.W||900,x0=150,x1=W-30,yT=basH(W,o.ad,o)+30,y0=yT+o.mx*b,Y=v=>y0-v*b,a=(x1-x0)/nn,w=o.bw||96;let q=bas(W,o.ad,o);
 for(let v=0;v<=o.mx;v+=st0)q+=ln(`M${x0},${Y(v)}H${x1}`,v?1.6:4,v?'#B4BBC2':K)+T(x0-14,Y(v)+10,v,27,'end','#222',400);
 let mh=0;o.k.forEach((k,i)=>{const c=x0+a*(i+.5),f=o.f[i%o.f.length];q+=R(c-w/2,Y(o.v[i]),w,o.v[i]*b,f,0,3)+(o.deg===0?'':(o.icde?'<g>':'<g stroke="#fff" stroke-width="8" paint-order="stroke">')+T(c,Y(o.v[i])+(o.icde?36:-12),o.v[i],30)+'</g>')+yaz(c-a/2+4,y0+8,k,o.ks||28,a-8,{a:'middle',b:700});mh=Math.max(mh,ms(k,o.ks||28,a-8,700));if(o.sim)q+=G(c,y0+mh+0,1,'')});
 q+=ln(`M${x0},${yT-14}V${y0}H${x1}`,4)+`<text transform="translate(46,${(yT+y0)/2}) rotate(-90)" font-size="28" text-anchor="middle" font-weight="700" fill="#222">${o.ek}</text>`;
 let hh=y0+mh+24;if(o.xk){q+=T((x0+x1)/2,hh+22,o.xk,28);hh+=40}
 return[W,Math.ceil(hh),q+(o.ust?o.ust({Y,x0,x1,y0,a,b}):'')]}
// konuşma balonu: kuyruk sol/sağ
const bal=(x,y,w,h,f,yan,ty=y+h/2)=>{const r=24,sol=yan=='sol';return D(`M${x+r},${y}H${x+w-r}Q${x+w},${y} ${x+w},${y+r}`+(sol?'':`V${ty-16}L${x+w+34},${ty+4}L${x+w},${ty+18}`)+`V${y+h-r}Q${x+w},${y+h} ${x+w-r},${y+h}H${x+r}Q${x},${y+h} ${x},${y+h-r}`+(sol?`V${ty+18}L${x-34},${ty+4}L${x},${ty-16}`:'')+`V${y+r}Q${x},${y} ${x+r},${y}Z`,f,3.5)};
// sıralı konuşma [kisi,ad,metin,yan?]
function konus(l,o={}){const W=o.W||900,s=o.s||31,r=o.r||56;let y=o.ad?basH(W,o.ad,o)+12:20,q=o.ad?bas(W,o.ad,o):'';
 l.forEach(([k,ad,t,yan,f],i)=>{yan=yan||(i%2?'sag':'sol');const iw=Math.max(gen(ad,26),2*r)+20,bw0=W-iw-90,tw=Math.min(bw0-48,Math.max(...sar(t,s,bw0-48,400).map(c=>gen(c,s))))+2,bw=tw+48,h=Math.max(76,ms(t,s,tw+2)+36),H=Math.max(h,2*r+36),px=yan=='sol'?14+iw/2:W-14-iw/2;
  q+=kisi(k,px,y+r+2,r,ad,26)+bal(yan=='sol'?iw+54:W-iw-54-bw,y+(H-h)/2-(h<2*r?8:0),bw,h,f||(yan=='sol'?'#EAF3FB':'#FFF4D2'),yan,Math.min(y+r+6,y+(H-h)/2+h-30))+yaz((yan=='sol'?iw+54:W-iw-54-bw)+24,y+(H-h)/2-(h<2*r?8:0)+h/2-ms(t,s,tw+2)/2-2,t,s,tw+4);y+=H+(o.ara||20)});
 return[W,Math.ceil(y+4),q]}
// balon üstte, yüz altta; ızgara
function izgara(l,o={}){const W=o.W||900,c=o.c||2,cw=(W-20)/c,s=o.s||29,r=o.r||56;let y=o.ad?basH(W,o.ad,o)+10:18,q=o.ad?bas(W,o.ad,o):'';
 for(let i=0;i<l.length;i+=c){const sr=l.slice(i,i+c),h=Math.max(...sr.map(a=>ms(a[2],s,cw-60)+34));sr.forEach(([k,ad,t,f],j)=>{const x=10+j*cw+10,px=x+(cw-20)/2+(o.kay?(j%2?60:-60):0);q+=Pm.balonB(x,y,cw-20,h,px,y+h+30,f||'#fff')+yaz(x+20,y+h/2-ms(t,s,cw-60)/2-2,t,s,cw-60,{a:'middle'})+kisi(k,px,y+h+38+r,r,ad)});y+=h+38+2*r+58}
 return[W,Math.ceil(y-4),q]}
// kart ızgarası [metin,simge,k]
function kart(l,o={}){const W=o.W||900,c=o.c||2,ar=o.ar||24,cw=(W-40-(c-1)*ar)/c,s=o.s||30,fs=o.f||['#FFF4D2','#E3F1DB','#E4EEF9','#F9E2DC'];let y=o.ad?basH(W,o.ad,o)+10:20,q=o.ad?bas(W,o.ad,o):'';
 for(let i=0;i<l.length;i+=c){const sr=l.slice(i,i+c),ih=o.ih??(sr.some(a=>a[1])?110:0),us=ih?Math.max(ih+34,58):58,h=(o.h||Math.max(...sr.map(a=>ms(a[0],s,cw-40,o.b||400))))+us+24;
  sr.forEach(([t,ic,k],j)=>{const x=20+j*(cw+ar);q+=(o.sekil=='not'?notk(x,y,cw,h,fs[(i+j)%fs.length])+bant(x+cw/2,y+2,90,-3):R(x,y,cw,h,fs[(i+j)%fs.length],14,3.5))+(o.nosuz?'':no(x+36,y+36,i+j+1,'#fff'))+(ic?G(x+cw/2,y+20+ih/2,k||1,ic):'')+yaz(x+20,y+us+((o.h||h-us-24)-ms(t,s,cw-40,o.b||400))/2,t,s,cw-40,{a:o.a||'middle',b:o.b||400})+(o.okl&&j<c-1?ok(x+cw-6,y+h/2,x+cw+ar+4,y+h/2,K,6,18):'')});y+=h+(o.ay||24)}
 return[W,Math.ceil(y-4),q]}
// defter sayfası: ad + satırlar (başında işaret)
function defter(o){const W=o.W||900,s=o.s||32,ar=o.ar||58,m=o.m??86,w=W-40;const l=[];o.l.forEach((t,i)=>{const p=typeof t=='string'?{t}:t;sar(p.t,s,w-m-(p.im?82:46)-(o.sagb||0),p.b||400).forEach((q,j)=>l.push({q,im:j?0:(p.im||0),gen:p.im&&p.im!='•',b:p.b,ic:!!p.im}))});
 const n0=l.length+(o.ad?1:0)+(o.ek??1),h=n0*ar+16;let q=defterZ(20,20,w,h,ar,o.f||'#FFFEF8',m>60)+(o.ad?T(20+(w+(m>60?52:0))/2,20+ar-10,o.ad,s+5,'middle',MR):'');
 l.forEach((p,i)=>{const y=20+ar*(i+1+(o.ad?1:0))-10;q+=(p.im=='•'?O(20+m+8,y-11,6,o.im||C.kir,2):p.im=='☐'||p.im=='☑'?P.kutu(20+m+14,y-11,p.im=='☑',38):p.im?T(20+m,y,p.im,s,'start',MR,700):'')+T(20+m+(p.ic?(p.gen?52:40):0),y,p.q,s,'start',MR,p.b||400)});
 return[W,h+40,q+(o.i?G(W-(o.ix||110),h+20-(o.iy||80),o.k||1,o.i):'')]}
const ekle=(r,sv,dw=0,dh=0)=>[r[0]+dw,r[1]+dh,r[2]+sv];
const calis=(kod,o)=>P.uret(kod,o);
const kos=f=>P.basla(async()=>{await P.hazirla();await f()});
module.exports={...P,Pm,N,oN,B,A,X,S,Z,F,kisi,ms,yaz,ok,no,ilk,hilal,bas,basH,tb,gr,bal,konus,izgara,kart,defter,ekle,calis,kos,LH};
