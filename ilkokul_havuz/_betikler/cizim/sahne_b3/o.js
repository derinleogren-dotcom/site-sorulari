const D0='/home/user/site-sorulari/ilkokul_havuz/_betikler/cizim/';const X=require(D0+'sahne_n06/o.js'),b0=require(D0+'sahne_n04/b.js'),b=Object.values(b0).find(v=>v&&v.koli)||b0,e0=require(D0+'sahne_n01/e.js'),e=e0.makas?e0:Object.values(e0).find(v=>v&&v.makas),Y3=require(D0+'sahne_n03/y.js'),X3=require(D0+'sahne_n03/b.js').X||require(D0+'sahne_n03/b.js'),Q=require(D0+'kisi.js');
const {A,RS,R,E,O,D,G,T,ln,S,rr,el,koy,clip,rot}=X;
const C={blu:'#4F8FCB',kir:'#D94B45',sar:'#F5C842',yes:'#6BAF5B',tur:'#EE8F3F',mor:'#9A78BE',pem:'#EFA0B8',gri:'#8D949B'};
const P={ // değişmeyen kişiler
 kerem:{stil:'kisa',sac:'#2f2622',giysi:C.blu,altR:'#4A5F86'},defne:{stil:'kivir',sac:'#5A3A26',giysi:C.sar,alt:'elbise',altR:C.sar},
 elif:{stil:'at',sac:'#7B4B2C',giysi:C.tur,altR:'#4A5F86'},can:{stil:'dik',sac:'#6B4526',giysi:C.yes,altR:'#5b6470'},
 zeynep:{stil:'orgu',sac:'#4a2f20',giysi:C.kir,alt:'elbise',altR:C.kir},ece:{stil:'kuyruk',sac:'#2f2622',giysi:C.pem,alt:'elbise',altR:C.pem},
 yusuf:{stil:'yan',sac:'#8A5A34',giysi:C.kir,altR:'#4A5F86'},ayse:{stil:'kisaK',sac:'#241d1a',giysi:'#fff',hirka:'#fff',altR:'#7a5238'},
 mert:{stil:'kisa',sac:'#241d1a',giysi:C.blu,altR:'#5b6470'},ogr:{yas:'yetiskin',stil:'topuz',sac:'#5A3A26',giysi:C.gri,hirka:'#fff',alt:'etek',altR:'#4B5B78'}};
P.ayse={stil:'kisaK',sac:'#241d1a',giysi:'#4E9A5B',altR:'#7a5238'};
const k=(p,x,y,s,o={})=>X.kisi({...(P[p]||{}),x,y,s,...o});
const oda=(w,h,zy,d,z,o={})=>A.duvar(w,h,zy,d,z,o);
const et=(xs,ts,y,s=28)=>xs.map((x,i)=>T(x,y,ts[i],s)).join('');
const cim=(w,h,y,f='#A6D084')=>R(-5,y,w+10,h-y+5,f,0,2.4)+A.cim(w,y,h,Math.round(w/45),'#7DB85C');
const gok=(w,h,f='#CDEBFA')=>R(0,0,w,h,f,0,0);
// masada oturan/duran: kişi, masa, kollar
const mas=(os,ara,son='')=>{const p=os.map(o=>X.parcalar(o));return p.map(q=>q.arka+q.govde+q.bas).join('')+ara+p.map(q=>q.kol).join('')+son};
const pk=(p,x,y,s,o={})=>({...(P[p]||{}),x,y,s,...o});
const top=(x,y,r,f=C.tur)=>O(x,y,r,f)+clip(el(x,y,r,r),D(`M${x-r},${y}H${x+r}M${x},${y-r}V${y+r}`,'none',2.6)+O(x-r*1.25,y,r*.95,'none',2.6)+O(x+r*1.25,y,r*.95,'none',2.6))+O(x,y,r,'none');
const topS=(x,y,r,f=C.kir)=>O(x,y,r,koy(f))+clip(el(x,y,r,r),O(x-r*.2,y-r*.2,r*.95,f,0)+ln(`M${x-r},${y-r*.1}Q${x},${y+r*.5} ${x+r},${y-r*.1}`,4,'#fff'))+O(x,y,r,'none');
const ktp=(k=1,f=C.blu)=>G(0,0,k,D('M0,-20Q-24,-32 -48,-24V20Q-24,12 0,24Q24,12 48,20V-24Q24,-32 0,-20Z',f)+D('M0,-24Q-22,-34 -43,-27V14Q-22,8 0,18Q22,8 43,14V-27Q22,-34 0,-24Z','#fff',2)+ln('M0,-24V18',2)+O(-22,-10,8,C.sar,1.6)+D('M10,2l10,-16l12,16Z',C.yes,1.6));
const ktpKapak=(k=1,f=C.kir)=>G(0,0,k,RS(-30,-40,60,78,f,3)+R(-22,-30,44,34,'#fff',2,2)+O(0,-13,10,C.sar,1.8));
const etk=(x,y,t,s=28)=>{const w=t.length*s*.7+22;return RS(x-w/2,y-s*.36-s*.8,w,s*1.6,'#fff',7,0,0,2)+T(x,y,t,s)};
module.exports={etk,X,b,e,Y3,X3,Q,...X,...{C,P,k,oda,et,cim,gok,mas,pk,top,topS,ktp,ktpKapak,D0}};
