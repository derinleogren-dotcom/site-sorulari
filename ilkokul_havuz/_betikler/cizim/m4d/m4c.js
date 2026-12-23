const f=require('./f.js');const{K,C,st,pat,R,O,E,D,G,T,ln,poly,gen,sar,blok,ok,etk}=f;
const GR='#B9BEC4',KIR=C.kir,MAV=()=>pat('cizgi','#4F8FCB','#DCEBFA',16);
const rot=(x,y,a,s)=>`<g transform="translate(${x},${y}) rotate(${a})">${s}</g>`;
// çubuk mıknatıs, merkez; l/r: 'k' 'm' 'g'; tl,tr yazı
const ren=c=>c=='k'?KIR:c=='m'?MAV():c||GR;
const cub=(x,y,w,h,o={})=>{const s=o.s||h*.62,yz=(cx,t,c)=>!t?'':t=='[]'?R(cx-h*.28,-h*.28,h*.56,h*.56,'#fff',4,2.5):(c=='m'?O(cx,0,s*.62,'#fff',0):'')+T(cx,s*.36,t,s,'middle',c=='k'?'#fff':'#222');
 return rot(x,y,o.a||0,R(-w/2,-h/2,w/2,h,ren(o.l),0,0)+R(0,-h/2,w/2,h,ren(o.r),0,0)+(o.l!=o.r||o.cz?ln(`M0,${-h/2}V${h/2}`,2.5):'')+R(-w/2,-h/2,w,h,'none',o.k??5,3.5)+yz(-w/2+h*.55,o.tl,o.l)+yz(w/2-h*.55,o.tr,o.r))};
// disk yandan: üst/alt renk
const disk=(x,y,w,h,u,a,r=0)=>rot(x,y,r,R(-w/2,-h/2,w,h/2,ren(u),0,0)+R(-w/2,0,w,h/2,ren(a),0,0)+ln(`M${-w/2},0H${w/2}`,2.5)+R(-w/2,-h/2,w,h,'none',6,3.5));
// at nalı, uçlar aşağı; kol uzunluğu L
const nal=(x,y,L=130,a=0,s=1,f=GR)=>`<g transform="translate(${x},${y}) rotate(${a}) scale(${s})">`+D(`M-120,${L}V0A120,120 0 0 1 120,0V${L}H58V0A58,58 0 0 0 -58,0V${L}Z`,f,4)+ln(`M-120,${L-66}H-58M58,${L-66}H120`,2.5)+'</g>';
// ataç: üstü 0, boyu 50; tutunca üstten asılı
const atc=(x,y,k=1,a=0)=>{const d='M6,14V38Q6,46 0,46Q-6,46 -6,38V8Q-6,0 1,0Q10,0 10,8V44Q10,54 0,54Q-10,54 -10,44V16';return `<g transform="translate(${x},${y}) rotate(${a}) scale(${k})">`+ln(d,5.4,'#3b3b3b')+ln(d,2.6,'#C5CDD4')+'</g>'};
const no=(x,y,n,f='#FFF3C4',r=26)=>O(x,y,r,f,3.5)+T(x,y+r*.42,n,r*1.2);
const pus=(x,y,r,a,o={})=>{let s=O(x,y,r,o.k||'#C9A24B',4)+O(x,y,r*.84,'#fff',3);for(let i=0;i<24;i++){const q=i*Math.PI/12,p=i%6?.76:.68;s+=ln(`M${x+r*p*Math.cos(q)},${y+r*p*Math.sin(q)}L${x+r*.81*Math.cos(q)},${y+r*.81*Math.sin(q)}`,i%6?2:4)}
 return s+rot(x,y,a,D(`M0,${-r*.62}L${r*.13},0H${-r*.13}Z`,KIR,2.5)+D(`M0,${r*.62}L${r*.13},0H${-r*.13}Z`,'#fff',2.5))+O(x,y,r*.06,'#444',2)};
const rnd=s=>()=>(s=(s*16807)%2147483647)/2147483647;
// demir tozu: iki kutuplu alan yönünde kısa çizgiler
function toz(P1,P2,n,sg,seed,o={}){const r=rnd(seed),g=()=>Math.sqrt(-2*Math.log(r()+1e-9))*Math.cos(6.283*r());let s='';
 const B=(x,y)=>{let bx=0,by=0;[[P1,1],[P2,-1]].forEach(([p,q])=>{const dx=x-p[0],dy=y-p[1],d=Math.hypot(dx,dy)**3+400;bx+=q*dx/d;by+=q*dy/d});return Math.atan2(by,bx)};
 const c=(x,y,l)=>{if(o.kut&&(x<o.kut[0]||x>o.kut[2]||y<o.kut[1]||y>o.kut[3]))return;const a=B(x,y);s+=ln(`M${(x-l*Math.cos(a)).toFixed(1)},${(y-l*Math.sin(a)).toFixed(1)}L${(x+l*Math.cos(a)).toFixed(1)},${(y+l*Math.sin(a)).toFixed(1)}`,3.2,'#4a4a4a')};
 [P1,P2].forEach(p=>{for(let i=0;i<n;i++)c(p[0]+g()*sg*(o.sx||1),p[1]+g()*sg,5+r()*4)});(o.ek||[]).forEach(([x0,y0,x1,y1,m])=>{for(let i=0;i<m;i++)c(x0+r()*(x1-x0),y0+r()*(y1-y0),4+r()*3)});return s}
// oyuncak kamyonet: teker altı y=0, orta x=0, sağa bakar; tas: kasa içi
const kamyonet=(x,y,s=1,tas=0,fr=C.mav)=>G(x,y,s,(tas?D('M-68,-46C-70,-72 -36,-78 -34,-46Z','#A39A8C')+D('M-38,-46C-40,-68 -4,-72 -4,-46Z','#C9C2B4'):'')+D('M-78,-50H4V-14H-78Z',fr)+ln('M-52,-50V-16M-26,-50V-16',2.5)+D('M4,-14V-82H38L56,-48H78V-14Z',fr)+D('M14,-50V-72H33L44,-50Z','#DFF1FB',2.5)+[-46,46].map(a=>O(a,-15,15,'#444')+O(a,-15,6,'#ddd',2)).join(''));
const masa=(x,y,w,h,f='#D9A25F')=>R(x+24,y+14,18,h-14,C.kah)+R(x+w-42,y+14,18,h-14,C.kah)+R(x,y,w,18,f,3);
const hali=(x,y,w)=>R(x,y,w,18,pat('dik','#B7556B','#F2D6A8',14),2)+[0,1,2].map(i=>ln(`M${x},${y+3+i*6}l-14,${i*3}M${x+w},${y+3+i*6}l14,${i*3}`,3,'#8a5a2b')).join('');
// küçük nesneler ~100 birim
const I={
vida:(f='#AEB4BA')=>rot(0,0,35,D('M-6,-30H6V32L0,46L-6,32Z',f,2.5)+[-20,-8,4,16,28].map(y=>ln(`M-9,${y+4}L9,${y-3}`,3)).join('')+D('M-19,-30Q-17,-46 0,-46Q17,-46 19,-30Z',f,3)),
civi:(f='#AEB4BA')=>rot(0,0,35,R(-5,-38,10,68,f,0,2.5)+D('M-5,30L0,46L5,30Z',f,2.5)+R(-15,-47,30,9,f,2,2.5)),
somun:()=>D(poly([0,60,120,180,240,300].map(a=>[40*Math.cos(a/57.3),40*Math.sin(a/57.3)])),'#AEB4BA')+O(0,0,18,'#fff')+O(0,0,24,'none',2),
cambil:()=>O(0,0,34,'#CDECF7')+D('M-18,14Q-6,-26 8,-4T22,-14Q18,12 2,12T-18,14Z','#5BA36B',2.5)+ln('M-20,-14q5,-9 13,-11',4,'#fff'),
dembil:()=>O(0,0,34,'#8D949B')+ln('M-20,-12q5,-10 15,-12',5,'#fff'),
halka:()=>O(0,0,36,'#8D949B',3.5)+O(0,0,21,'#fff',3.5)+ln('M-27,-10q4,-12 14,-16',3.5,'#E8EBEE'),
kasik:(f='#D3D8DD')=>rot(0,0,40,E(0,-28,16,22,f)+R(-4.5,-7,9,56,f,4,3)+E(0,-28,9,14,'none',2)),
kup:()=>D('M-30,-14L4,-24L32,-12V24L-2,36L-30,24Z','#D9A25F')+ln('M-30,-14L-2,-2L32,-12M-2,-2V36M-22,0q8,6 14,4M8,8q10,0 18,-6M8,22q10,0 18,-6',2.5,'#7A4B2A'),
kutu:(f=C.kir)=>D('M-22,-36H22L26,-28V32L22,40H-22L-26,32V-28Z',f)+E(0,-36,22,6,'#D3D8DD',2.5)+D('M-26,-10L26,-20V8L-26,18Z','#fff',2.5)+E(0,-37,7,2.5,'#8D949B',2),
boru:(f='#C9683A')=>rot(0,0,-24,R(-46,-13,92,26,f,0)+E(-46,0,7,13,f)+E(46,0,7,13,'#5a2e14')+ln('M-34,-5H30',3,'#F0B48F')),
mandal:()=>rot(0,0,-20,D('M-46,-13H22Q30,-13 34,-5L46,-3V-1H-46Z','#E3B878')+D('M-46,13H22Q30,13 34,5L46,3V1H-46Z','#E3B878')+ln('M-34,-7H6M-34,7H6',2,'#9a6b35')),
atas:()=>rot(-4,-34,14,atc(0,0,1.35)),
sise:()=>f.N.sise,
kapak:(c=C.kir)=>D('M-36,-10H36V18H-36Z',pat('dik',c,'#8E1F1B',9))+E(0,-10,36,14,c)+E(0,-10,24,8,'none',2),
sunger:()=>R(-42,-22,84,44,pat('nokta',C.sar,'#B98F1B',16),6),
yay:()=>[...Array(5)].map((_,i)=>E(0,-28+i*14,28,9,'none',4.5,'')).join('')+ln('M-28,-28V-36M28,28V38',4),
kil:()=>D('M-44,24Q-50,-10 -22,-20Q0,-36 24,-20Q50,-8 44,24Z','#B8693F')+ln('M-24,-4q10,-8 20,-2M6,8q10,-6 18,0',3,'#7a3f20'),
pano:(c='#C98F52')=>R(-44,-34,88,64,C.kah,4)+R(-36,-26,72,48,c,1,2.5),
can:null};
// grafik (tek ya da çok dizili)
function graf(o){const W=900,xl=140,xr=870,mx=o.mx,H=o.H||440,n=o.k.length;const tl=sar(o.ad,36,W-60);let S='',y=52;tl.forEach(q=>{S+=T(W/2,y,q,36);y+=46});y-=10;
 if(o.leg){let w=o.leg.reduce((a,q)=>a+gen(q,28)+86,0)-40,x=W/2-w/2;S+=R(x-20,y-2,w+40,52,'#fff',8,2.5);o.leg.forEach((q,i)=>{S+=R(x,y+10,34,28,o.f[i],2,3)+T(x+44,y+34,q,28,'start');x+=gen(q,28)+86});y+=66}
 const yt=y+16,yb=yt+H,px=H/mx,a=(xr-xl)/n,m=o.v.length,bw=o.bw||Math.min(130,a*.62/m),s=30;S+=R(xl,yt-6,xr-xl,H+6,o.zem||'#F7FAFC',0,0);
 if(o.ince)for(let v=o.ince;v<mx;v+=o.ince)S+=ln(`M${xl},${yb-v*px}H${xr}`,1.2,'#D3DAE0');
 for(let v=0;v<=mx;v+=o.adim)S+=ln(`M${xl-8},${yb-v*px}H${xr}`,1.8,'#AEB8C0')+T(xl-16,yb-v*px+10,v,27,'end','#222',400);
 let nl=1;o.k.forEach((k,i)=>{const cx=xl+a*(i+.5);o.v.forEach((d,j)=>{const h=d[i]*px;if(h)S+=R(cx-bw*m/2+j*bw,yb-h,bw,h,Array.isArray(o.f)?(m>1?o.f[j]:o.f[i]):o.f,0,3.5)});const l=sar(k,s,a-10);nl=Math.max(nl,l.length);l.forEach((q,z)=>S+=T(cx,yb+42+z*38,q,s))});
 S+=ln(`M${xl},${yt-10}V${yb}H${xr}`,5)+(o.ek?`<text transform="translate(46,${(yt+yb)/2}) rotate(-90)" font-size="30" text-anchor="middle" font-weight="700" fill="#222">${o.ek}</text>`:'');
 let B=yb+58+(nl-1)*38;if(o.xk){S+=T((xl+xr)/2,B+28,o.xk,30);B+=48}if(o.alt){S+=o.alt(xl,a,B);B+=o.alth}return[W,Math.ceil(B),S]}
module.exports={...f,GR,KIR,MAV,rot,cub,disk,nal,atc,no,pus,rnd,toz,kamyonet,masa,hali,I,graf,ren};
