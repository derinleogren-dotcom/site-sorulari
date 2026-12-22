const X=require('./s.js');const{K,C,R,O,E,D,G,T,ln,rot,mir,koy,clip,S,rr,el,RS,ES,P,kos,s,M,N,scal}=X;
const L={};const ms=s.masa;s.masa=(x,y,w,d,bk=0,f,o={})=>ms(x,y,w,d,bk,f,bk||w<900?o:{ka:240,...o});const V={x:.35,y:.3};L.V=V;
const ac=(f,k=1.13)=>koy(f,k);
const J=p=>'M'+p.map(q=>q.join(',')).join('L')+'Z';
L.gol=(x,y,a,b=a*.18)=>E(x,y,a,b,'rgba(40,40,40,.16)',0);
// bloklar: (x,y) alt yüzün merkezi
L.pri=(x,y,w,h,d,f,sw=2.8)=>{const dx=d*V.x,dy=d*V.y,l=x-w/2-dx/2,r=l+w,b=y+dy/2,t=b-h;let q=R(l,t,w,h,f,1,sw);if(dy>.5)q+=D(J([[l,t],[l+dx,t-dy],[r+dx,t-dy],[r,t]]),ac(f),sw);if(dx>1)q+=D(J([[r,t],[r+dx,t-dy],[r+dx,b-dy],[r,b]]),koy(f,.78),sw);if(dx<-1)q+=D(J([[l,t],[l+dx,t-dy],[l+dx,b-dy],[l,b]]),koy(f,.78),sw);return q};
L.kup=(x,y,a,f,sw)=>L.pri(x,y,a,a,a,f,sw);
L.sil=(x,y,r,h,f,sw=2.8)=>{const e=r*V.y;const d=`M${x-r},${y-h}V${y}A${r},${e} 0 0 0 ${x+r},${y}V${y-h}Z`;return clip(d,D(d,f,0)+R(x+r*.38,y-h-9,r,h+30,koy(f,.8),0,0))+D(d,'none',sw)+E(x,y-h,r,e,ac(f),sw)};
L.kon=(x,y,r,h,f,sw=2.8)=>{const e=r*V.y,k=Math.min(.95,e/h),c=Math.sqrt(1-k*k);const d=`M${x},${y-h}L${x-r*c},${y-e*k}A${r},${e} 0 1 0 ${x+r*c},${y-e*k}Z`;const d2=`M${x-r*c},${y-e*k}A${r},${e} 0 0 0 ${x+r*c},${y-e*k}L${x},${y-h}Z`;return clip(d2,D(d2,f,0)+D(`M${x},${y-h}L${x+r*.34},${y+e+4}H${x+r+9}Z`,koy(f,.8),0))+D(d2,'none',sw)};
L.kur=(x,y,r,f,sw=2.8)=>ES(x,y-r,r,r,f,-r*.2,-r*.16,sw)+ln(`M${x-r*.62},${y-r*1.35}Q${x-r*.45},${y-r*1.68} ${x-r*.12},${y-r*1.74}`,3.4,'#fff');
L.pir=(x,y,a,h,f,sw=2.8)=>{const dx=a*V.x,dy=a*V.y,l=x-a/2-dx/2,r=l+a,b=y+dy/2,t=[x,y-h];return D(J([[l,b],[r,b],t]),f,sw)+(dx>1?D(J([[r,b],[r+dx,b-dy],t]),koy(f,.74),sw):dx<-1?D(J([[l,b],[l+dx,b-dy],t]),koy(f,.74),sw):'')};
L.ucp=(x,y,w,h,d,f,sw=2.8)=>{const dx=d*V.x,dy=d*V.y,l=x-w/2-dx/2,r=l+w,b=y+dy/2,m=(l+r)/2;return (dx>0?D(J([[r,b],[m,b-h],[m+dx,b-h-dy],[r+dx,b-dy]]),koy(f,.76),sw):D(J([[l,b],[m,b-h],[m+dx,b-h-dy],[l+dx,b-dy]]),koy(f,.76),sw))+D(J([[l,b],[r,b],[m,b-h]]),f,sw)};
// yan yatan silindir, yuvarlak ucu bize bakar: (x,y) ön yüzün alt noktası
L.yat=(x,y,r,d,f,sw=2.8)=>{const dx=d*V.x,dy=d*V.y,c=y-r;const n=Math.hypot(dx,dy)||1,px=dy/n*r,py=dx/n*r;const d1=`M${x-px},${c-py}L${x-px+dx},${c-py-dy}A${r},${r} 0 0 1 ${x+px+dx},${c+py-dy}L${x+px},${c+py}Z`;return D(d1,koy(f,.8),sw)+O(x,c,r,f,sw)+O(x,c,r*.7,'none',1.6,`style="stroke:${koy(f,.8)}"`)};
// fiyat/bilgi kartı: alt orta (x,y)
L.kart=(x,y,w,h,t='',sz=34,o={})=>(o.ayak===0?'':D(`M${x+w/2-14},${y-6}L${x+w/2+10},${y+3}H${x-w/2+10}Z`,'#BFC5CA',2))+RS(x-w/2,y-h,w,h,o.f||'#fff',5,-4,-3)+(t?T(x,y-h/2+sz*.36,t,sz):'');
L.asili=(x,y,w,h,t,sz=36)=>ln(`M${x-w*.34},${y}L${x},${y-26}L${x+w*.34},${y}`,2.6)+O(x,y-26,4,'#8a8f94',2)+RS(x-w/2,y,w,h,'#fff',6,-4,-3)+T(x,y+h/2+sz*.36,t,sz);
L.levha=(x,y,w,h,yz,t,sz=44,f='#A8733F')=>RS(x-8,y+h/2,16,yz-y-h/2,f,1,-4,0)+RS(x-w/2-7,y-7,w+14,h+14,f,6)+R(x-w/2,y,w,h,'#fff',4,2.2)+T(x,y+h/2+sz*.36,t,sz);
// hasır sepet: üst orta (x,y) w genişlik h yükseklik; ic önce çizilir
L.sepet=(x,y,w,h,ic='',f='#C99655')=>{const a=w/2,b=w*.13;const d=`M${x-a},${y}C${x-a*.97},${y+h*.6} ${x-a*.86},${y+h*.9} ${x-a*.74},${y+h}Q${x},${y+h+b*.9} ${x+a*.74},${y+h}C${x+a*.86},${y+h*.9} ${x+a*.97},${y+h*.6} ${x+a},${y}Q${x},${y+b*1.9} ${x-a},${y}Z`;let q='';const n=Math.round(h/15);for(let j=0;j<=n+1;j++){const yy=y+8+j*15;q+=ln(`M${x-a},${yy}Q${x},${yy+b*1.8} ${x+a},${yy}`,2,koy(f,.62));for(let i=0;i<w/17;i++){const xx=x-a+8+i*17+(j%2)*8.5,t=(xx-x)/a;q+=ln(`M${xx},${yy+b*.92*(1-t*t)}v14`,2,koy(f,.62))}}
 return E(x,y,a,b,koy(f,.55))+ic+clip(d,D(d,f,0)+R(x+a*.45,y-9,a,h+50,koy(f,.86),0,0)+q)+D(d)+ln(`M${x-a},${y}Q${x},${y+b*1.9} ${x+a},${y}`,13)+ln(`M${x-a},${y}Q${x},${y+b*1.9} ${x+a},${y}`,8,ac(f,1.1))};
L.yigin=(x,y,w,sat,f,ad)=>{let q='';for(let j=0;j<sat;j++){const n=ad-j,g=w/ad;for(let i=0;i<n;i++)q+=f(x+(i-(n-1)/2)*g,y-j*g*.62,i+j)}return q};
L.ters=(l)=>l; 
L.limon=(x,y,k=1,a=0)=>`<g transform="translate(${x},${y}) rotate(${a}) scale(${k})">`+S('M-32,0C-28,-20 -12,-24 2,-23C18,-22 24,-12 34,-4Q38,1 32,5C24,14 16,23 0,23C-16,23 -28,16 -32,0Z','#F7D84B',-4,-4,2.4)+ln('M-14,-12q8,-6 16,-3',2.6,'#FFF3B5')+'</g>';
L.mandalina=(x,y,r=22)=>ES(x,y,r,r*.9,'#F2932E',-4,-4,2.4)+D(`M${x},${y-r*.7}q${r*.3},${-r*.55} ${r*.8},${-r*.45}q${-r*.2},${r*.5} ${-r*.8},${r*.45}Z`,'#4E9145',1.8);
L.gozluk=0;
// oyuncak araba yandan (zemin y)
L.araba=(x,y,k,f)=>G(x,y,k,S('M-92,-22C-96,-52 -78,-56 -52,-58C-38,-92 -26,-98 4,-98C32,-98 42,-84 56,-58C84,-56 96,-50 94,-22Q92,-16 84,-16H-84Q-92,-16 -92,-22Z',f,-8,-7)+D('M-38,-58C-30,-80 -22,-86 -4,-86V-58ZM8,-58V-86C24,-86 32,-78 42,-58Z','#CDEBFA',2.4)+ln('M2,-58V-24M-18,-46h10M18,-46h10',2.2)+ES(90,-42,6,9,'#FBE58A')+ES(-91,-42,5,8,'#B5322E')+R(-98,-26,24,9,'#C9CDD1',3,2.2)+R(76,-26,24,9,'#C9CDD1',3,2.2)+[-52,52].map(a=>O(a,-20,21,'#3C4249',2.8)+O(a,-20,11,'#C9CDD1',2.2)+O(a,-20,4,'#5B6670',1.6)).join(''));
L.ipatla=(x,y,k,f)=>{const r=(d)=>ln(d,9)+ln(d,4.6,f);return G(x,y,k,r('M-58,-26C-96,-70 -20,-108 10,-70C34,-38 -30,-16 -44,-44C-56,-76 60,-120 80,-62C88,-40 70,-28 58,-24')+rot(-32,RS(-9,-14,18,54,'#D9A265',7)+R(-9,-4,18,7,f,0,2),-72,-34)+rot(30,RS(-9,-14,18,54,'#D9A265',7)+R(-9,-4,18,7,f,0,2),70,-34))};
L.top2=(x,y,r,a,b)=>clip(el(x,y-r,r,r),O(x,y-r,r,a,0)+D(`M${x},${y-2*r}C${x-r*.9},${y-1.6*r} ${x-r*.9},${y-.4*r} ${x},${y}C${x-r*.2},${y-.5*r} ${x-r*.2},${y-1.5*r} ${x},${y-2*r}ZM${x},${y-2*r}C${x+r*.6},${y-1.6*r} ${x+r*.6},${y-.4*r} ${x},${y}C${x+r*1.6},${y-.3*r} ${x+r*1.6},${y-1.7*r} ${x},${y-2*r}Z`,b,2.2)+D(`M${x+r*.5},${y-1.95*r}A${r},${r} 0 0 1 ${x-r*.5},${y-.08*r}A${r*1.25},${r*1.25} 0 0 0 ${x+r*.5},${y-1.95*r}Z`,'rgba(0,0,0,.12)',0))+O(x,y-r,r,'none',2.8)+E(x,y-2*r+5,r*.16,5,'#fff',2);
// tente
L.tente=(x,y,w,h,n,f,a=26)=>{let q='';const g=(w)/n,G2=(w+2*a)/n;for(let i=0;i<n;i++){const x1=x+i*g,x2=x1+g,X1=x-a+i*G2,X2=X1+G2;q+=D(`M${x1},${y}H${x2}L${X2},${y+h}A${G2/2},${G2*.42} 0 0 1 ${X1},${y+h}Z`,i%2?'#fff':f,2.4)}return q+RS(x-4,y-10,w+8,13,koy(f,.8),3)};
L.isim={yusuf:{stil:'kisa',giysi:'#D94B45',alt:'#4A5F86'},can:{stil:'dik',sac:'#6E4427',giysi:'#EE8F3F',kol:'kisa',alt:'#4A6A4A'},kerem:{stil:'kivir',giysi:'#4F8FCB',kol:'kisa',alt:'#7A6248'},mert:{stil:'kisa',sac:'#7B4B2C',giysi:'#5FA05A',alt:'#4A5F86'},efe:{stil:'yan',giysi:'#F5C842',kol:'kisa',alt:'#4A5F86'},ayse:{stil:'kut',sac:'#33271F',giysi:'#5FA05A',hirka:'#fff',alt:'#8A5A2B',kuma:'etek'},defne:{stil:'uzun',sac:'#7B4B2C',giysi:'#F5C842',kuma:'elbise',kol:'kisa'},ece:{stil:'orgu',sac:'#5A3A26',giysi:'#EE9BB0',kuma:'elbise',kol:'kisa'},elif:{stil:'at',sac:'#4A3226',giysi:'#F5C842',gozluk:1,alt:'#6B73A8'},zeynep:{stil:'kisaK',sac:'#33271F',giysi:'#F5C842',kol:'kisa',alt:'#4F77A8',toka:'#D94B45'}};
module.exports={...X,L,V,J,ac};
L.vw=(x,y,f)=>{const a=V.x,b=V.y;V.x=x;V.y=y;const r=f();V.x=a;V.y=b;return r};
L.karpuz=(x,y,r)=>{const st=[-.78,-.42,0,.42,.78].map(k=>{let d=`M${x},${y-2*r}`;const n=8;for(let i=1;i<=n;i++){const t=i/n*Math.PI,X=x+k*r*1.12*Math.sin(t)+(i<n?(i%2?5:-5):0),Y=y-r-r*Math.cos(t);d+=`L${X},${Y}`}return ln(d,r*.13,'#2F6B35')}).join('');return clip(el(x,y-r,r,r),O(x,y-r,r,'#7DB95A',0)+st+D(`M${x+r*.4},${y-2*r}A${r*1.3},${r*1.3} 0 0 1 ${x-r*.7},${y}H${x+r*1.2}V${y-2*r}Z`,'rgba(0,0,0,.13)',0))+O(x,y-r,r,'none',2.8)+ln(`M${x},${y-2*r}q-4,-12 8,-18`,5,'#5b6b2f')};
// yatay boru: ön ağız solda (x,y): ağzın alt noktası
L.boru=(x,y,r,len,f,ic='#3d4247',e=.42,dik=0)=>{const c=y-r,d=`M${x},${c-r}L${x+len},${c-r-dik}A${r*e},${r} 0 0 1 ${x+len},${c+r-dik}L${x},${c+r}Z`;return clip(d,D(d,f,0)+D(`M${x-9},${c+r*.4}L${x+len+r},${c+r*.4-dik}V${y+30}H${x-9}Z`,koy(f,.8),0))+D(d)+E(x,c,r*e,r,koy(f,1.12))+E(x,c,r*e*.82,r*.82,ic,2.4)};
L.kagitS=0;
module.exports.vw=L.vw;
