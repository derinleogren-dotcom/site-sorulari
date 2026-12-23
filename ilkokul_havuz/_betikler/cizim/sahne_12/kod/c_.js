// ortak sahne yardımcıları
const q=require('./s.js');const{K,C,R,O,E,D,G,T,ln,rot,mir,koy,clip,S,rr,el,RS,ES,limb,scal,P,kos,s,M,N,A,N2,TEN}=q;const H=require('./h_.js'),B=require('./o_.js');const{F,goz}=H,{dz,golge}=B;
const N1=require('/home/user/site-sorulari/ilkokul_havuz/_betikler/cizim/sahne_01/nes.js');
const X={N1};
X.bt=(r=30,c='#D94B45',a=0)=>rot(a,G(0,-(r+16+r*.75),1,O(0,0,r,'#CFEBF9',0,'opacity=".45"')+B.buyutec(r,c,'<g/>')));
// karşıdan masa/tezgâh: üst yüzey + ön
X.tez=(w,h,y,f='#D9A265',d=90,on=30)=>{let z=D(`M0,${y}H${w}V${y+d}H0Z`,f);const r=s.rast(y);for(let i=0;i<9;i++)z+=ln(`M${r()*w},${y+10+r()*(d-18)}q60,-5 120,0t100,0`,1.8,koy(f,.82));return z+D(`M0,${y+d}H${w}V${y+d+on}H0Z`,koy(f,.82))+(y+d+on<h?R(0,y+d+on,w,h-y-d-on,koy(f,.68),0,0):'')};
X.karo=(w,h,f='#EAF1F4',a=64,b=46)=>R(0,0,w,h,f,0,0)+ln(dz(Math.ceil(h/b),j=>`M0,${j*b}H${w}`+dz(Math.ceil(w/a)+1,i=>`M${i*a-(j%2)*a/2},${j*b}v${b}`)),1.8,koy(f,.86));
X.tepe=(w,y,h,f,a=30)=>D(`M0,${y}C${w*.2},${y-a} ${w*.35},${y+a*.4} ${w*.55},${y-a*.3}S${w*.85},${y-a} ${w},${y}V${h}H0Z`,f,2.4);
X.defter=(k=1,f='#4F8FCB')=>G(0,0,k,rot(0,D('M-46,-30L0,-24L46,-30V28L0,34L-46,28Z','#fff')+ln('M0,-24V34')+ln('M-38,-14L-8,-10M-38,0L-8,4M-38,14L-8,18M8,-10L38,-14M8,4L38,0',2,'#8FA3B0')+D('M-46,28L0,34L46,28V34L0,41L-46,34Z',f,2.2)));
X.kalem=(L=54,f='#F5C842')=>D(`M-4,${-L}H4V-9L0,0L-4,-9Z`,f,2)+D('M-4,-9L0,0L4,-9Z','#F3D9B1',1.8)+R(-4,-L-5,8,7,'#E58A9A',2,1.8);
X.gozluk=(P0)=>'';
// bağdaş bacakları (P ile aynı koordinat)
X.bagdas=(c,ay='#5A6470')=>limb([[18,-22],[78,-20],[4,-4]],28,koy(c,.92))+limb([[-18,-22],[-78,-20],[-2,-4]],28,c)+S('M-8,-16C10,-20 34,-14 38,2H-6Z',ay,-2,-2)+S('M8,-13C-10,-18 -34,-12 -38,4H6Z',ay,-2,-2);
X.otur=(x,y,k,o,c,ay)=>P(x,y,k,{hip:[0,-24],boyun:[o.eg||0,-146],bacak:false,...o,yal:'kolsuz'})+G(x,y,k,X.bagdas(c,ay))+P(x,y,k,{hip:[0,-24],boyun:[o.eg||0,-146],bacak:false,...o,yal:'kol'});
X.karGoz=(o={})=>'';
// koyu/kör gözlüğü: baş merkezine göre
X.kgoz=(lk=0)=>{const f=lk*13;return `<g transform="translate(${f},4)">`+S('M-34,-9H-4Q-3,12 -18,13Q-33,12 -34,-9Z','#2F3338',-3,-3)+S('M34,-9H4Q3,12 18,13Q33,12 34,-9Z','#2F3338',-3,-3)+ln('M-5,-6H5',4)+ln(`M-34,-6L${-46-f},-3M34,-6L${46-f},-3`,3.4)+'</g>'};
// baş üstü eklenti: çocuk/yetişkin baş merkezi
X.bas=(x,y,k,o,ic)=>{const b=o.b?-440:-292,hip=o.hip||[0,o.b?-238:-168],n=o.boyun||[0,b];const a=-Math.atan2(hip[0]-n[0],-(n[1]-hip[1]));return `<g transform="translate(${x},${y}) scale(${(o.f?-1:1)*k},${k}) translate(${n[0]+64*Math.sin(a)+(o.bx||0)},${n[1]-64*Math.cos(a)+(o.by||0)}) rotate(${(o.br||0)+a*57.3*.5})">${ic}</g>`};
module.exports={...q,H,B,X,F,goz,dz,golge};
