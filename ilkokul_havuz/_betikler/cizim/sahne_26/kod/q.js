const b=require('./s.js');const{C,R,O,E,D,G,T,ln,rot,mir,koy,clip,S,rr,el,RS,ES,P,s,M,N,A,N2,scal,limb,TEN}=b;
const H5=require('../sahne_05/hay.js'),n3=require('../sahne_03/n.js').n,n1=require('../sahne_01/nes.js'),H2=require('../sahne_02/h.js'),O2=require('../sahne_02/o.js');
const{W:WW}=require('./obj.js');const q={};const r_=s.rast;
q.di=(n,f)=>[...Array(n)].map((_,i)=>f(i)).join('');const di=q.di;
q.golge=(x,y,a,c='#7FA864',b=a*.16)=>E(x,y,a,b,c,0);
q.tepe=(w,y,h,f,a=30,f2)=>D(`M-5,${y+a*.4}C${w*.15},${y-a} ${w*.32},${y-a} ${w*.5},${y+a*.3}S${w*.84},${y-a*.9} ${w+5},${y}V${h+5}H-5Z`,f);
q.dag=(x,y,w,h,f='#8FA4B5',kar=1)=>{const d=`M${x-w/2},${y}L${x-w*.2},${y-h*.55}L${x-w*.13},${y-h*.6}L${x},${y-h}L${x+w*.1},${y-h*.72}L${x+w*.18},${y-h*.6}L${x+w/2},${y}Z`;return D(d,f,0)+clip(d,D(`M${x},${y-h}L${x+w*.02},${y-h*.6}L${x-w*.04},${y-h*.35}L${x+w*.05},${y}H${x+w}V${y-h}Z`,koy(f,.84),0)+(kar?D(`M${x-w*.3},${y-h*1.1}V${y-h*.62}L${x-w*.08},${y-h*.66}L${x-w*.03},${y-h*.58}L${x+w*.02},${y-h*.7}L${x+w*.07},${y-h*.6}L${x+w*.3},${y-h*.66}V${y-h*1.1}Z`,'#fff',2):''))+D(d)};
q.dalga=(w,y,f,h,a=10,l=60,o=0)=>{let d=`M${-l+o},${y}`;for(let x=-l+o;x<w+l;x+=l)d+=`q${l*.25},${-a} ${l*.5},0t${l*.5},0`;return D(d+`V${h+20}H${-l+o}Z`,f,0)+ln(d,2.2,koy(f,.75))};
q.kopuk=(l,c='#fff',w=2.6)=>l.map(([x,y,k=1])=>ln(`M${x},${y}q${9*k},${-6*k} ${18*k},0t${18*k},0`,w,c)).join('');
q.tas=(x,y,r,f='#A9AFB5')=>S(`M${x-r},${y}C${x-r*1.05},${y-r*.55} ${x-r*.55},${y-r*.85} ${x-r*.1},${y-r*.8}C${x+r*.5},${y-r*.95} ${x+r*1.05},${y-r*.45} ${x+r},${y}Z`,f,-r*.12,-r*.12)+ln(`M${x-r*.4},${y-r*.5}q${r*.2},${-r*.1} ${r*.35},${r*.05}`,2,koy(f,.65));
q.cicek=(x,y,f='#fff',k=1,o='#F5C842',sap=22)=>G(x,y,k,ln(`M0,0Q2,${-sap*.5} 0,${-sap}`,3,'#4F8A3C')+D(`M1,${-sap*.35}q9,-8 13,-2q-4,7 -13,2Z`,'#6DB35A',1.6)+di(6,i=>rot(i*60,E(0,-6.5,3.8,5.6,f,1.8),0,-sap-4))+O(0,-sap-4,4,o,1.8));
q.cicekler=(w,y0,h,n,t=5,k0=.7)=>{const r=r_(t),c=['#fff','#F28CA6','#F5C842','#B79AD8','#E4574F'];const l=di(0,0);let a=[];for(let i=0;i<n;i++)a.push([r()*w,y0+r()*(h-y0),i]);return a.sort((a,b)=>a[1]-b[1]).map(([x,y,i])=>q.cicek(x,y,c[i%5],k0+(y-y0)/(h-y0)*.6,i%5==2?'#D98A2B':'#F5C842')).join('')};
q.kalem=(a=0,f='#F5C842',L=70)=>rot(a,D(`M-4.5,${-L}H4.5V-14L0,0L-4.5,-14Z`,f,2.2)+D('M-4.5,-14L0,0L4.5,-14Q0,-18 -4.5,-14Z','#F3D9B4',1.8)+D('M-1.6,-5L0,0L1.6,-5Z','#333',.8)+R(-4.5,-L-10,9,10,'#E58A8A',2,2)+R(-4.8,-L-1,9.6,5,'#C3C9CE',0,1.8));
// kapalı defter, elin arkasında; ortası 0,0
q.defterK=(a=0,f='#4F8FCB',w=62,h=80)=>rot(a,RS(-w/2+4,-h/2+4,w,h,'#fff',3)+RS(-w/2,-h/2,w,h,f,4)+ln(`M${-w/2+12},${-h/2}V${h/2}`,2.4,koy(f,.65)));
// açık defter (yandan/önden, sayfalar yukarı bakar)
q.defterA=(a=0,f='#D94B45',k=1,yazi=1)=>rot(a,D('M-54,-14L0,-4L54,-14L62,24L0,34L-62,24Z',f,2.4)+S('M-50,-18Q-22,-22 0,-8Q22,-22 50,-18L57,18Q26,12 0,27Q-26,12 -57,18Z','#fff',0,0)+ln('M0,-8V27',2)+(yazi?ln('M-42,-8q17,-3 34,5M-45,2q18,-3 37,5M42,-8q-17,-3 -34,5M45,2q-18,-3 -37,5',1.8,'#A9BFD3'):''),0,0,k);
q.canta=(f,yon=1)=>S('M-30,-60C-34,-84 34,-84 30,-60L34,40Q0,52 -34,40Z',f)+RS(-24,-6,48,38,koy(f,.86),6)+ln('M-24,-34H24',2.4)+ln('M-10,-78q10,-14 20,0',5);
q.buyutec=(a=0,k=1)=>rot(a,RS(-5,24,10,46,'#8A5A34',4,-2,0)+O(0,0,25,'#DDF1FB',0)+O(0,0,25,'none',0,'stroke="#3a3a3a" stroke-width="9"')+O(0,0,25,'none',0,'stroke="#9AA3AB" stroke-width="4.5"')+ln('M-12,-4Q-8,-13 2,-14',3,'#fff'),0,0,k);
q.sulu=(k=1,f='#4F8FCB')=>G(0,0,k,ln('M-30,-36C-66,-40 -66,22 -30,18',12)+ln('M-30,-36C-66,-40 -66,22 -30,18',6,koy(f,.8))+S('M26,14L74,-34L84,-28L36,34Z',f)+S('M70,-46L98,-26L88,-14L62,-38Z',koy(f,.85))+S('M-34,-34H34L38,36Q0,46 -38,36Z',f)+E(0,-34,34,9,koy(f,.6))+ln('M-36,8H36',2,koy(f,.65)));
// kaktüs (saguaro) alt orta 0,0
q.kaktus=(k=1)=>{const f='#6BA85A';const ar=(d,w)=>ln(d,w+5)+ln(d,w,f);const dk=(l)=>l.map(([x,y])=>ln(`M${x-5},${y-4}L${x},${y}L${x+5},${y-4}M${x},${y}V${y-7}`,1.8,'#2F4A2A')).join('');return G(0,0,k,ln('M0,0V-1',1)+S('M-34,2C-38,-90 -40,-180 -34,-210C-28,-250 28,-250 34,-210C40,-180 38,-90 34,2Z',f,-9,-4)+ar('M-32,-80H-58Q-82,-80 -82,-104V-146',30)+ar('M32,-110H56Q78,-110 78,-134V-180',28)+S('M-34,2C-38,-90 -40,-180 -34,-210C-28,-250 28,-250 34,-210C40,-180 38,-90 34,2Z',f,-9,-4)+ln('M-16,0V-214M0,0V-226M16,0V-214M-82,-90V-140M78,-120V-174',2.2,'#4C8340')+dk([[-24,-30],[-8,-52],[8,-26],[24,-60],[-24,-96],[-8,-120],[8,-90],[24,-130],[-24,-160],[-8,-186],[8,-156],[24,-192],[-88,-110],[-75,-130],[72,-140],[85,-160],[-62,-80],[58,-108]])+ln('M-36,-40l-9,-4M-37,-140l-9,-5M37,-60l9,-4M37,-170l9,-5M-98,-126l-9,-4M94,-150l9,-4',2.2,'#2F4A2A'))};
q.koltukY=0;
// lale (yalın)
q.lale=(f='#D94B45',yap='#4F8FCB',sap=44)=>ln(`M0,0Q3,${-sap*.5} 0,${-sap}`,4,koy(yap,.8))+D(`M0,-4C-20,-10 -22,-32 -17,-44C-8,-34 -1,-20 0,-4ZM0,-4C20,-10 22,-32 17,-44C8,-34 1,-20 0,-4Z`,yap,2)+D(`M-13,${-sap-6}C-17,${-sap-24} -13,${-sap-32} -12,${-sap-36}L-4,${-sap-25}L0,${-sap-38}L4,${-sap-25}L12,${-sap-36}C13,${-sap-32} 17,${-sap-24} 13,${-sap-6}Q0,${-sap+7} -13,${-sap-6}Z`,f,2.2)+ln(`M-4,${-sap-25}Q-6,${-sap-10} 0,${-sap}Q6,${-sap-10} 4,${-sap-25}`,1.8,koy(f,.65));
q.tabure=(x,y,k=1,f='#B97F48')=>G(x,y,k,RS(-30,-66,9,66,koy(f,.85),1)+RS(21,-66,9,66,koy(f,.85),1)+ln('M-24,-28H24',6)+ln('M-24,-28H24',2.6,f)+RS(-38,-78,76,14,f,5));
q.su=(d,f='#8CC8E8')=>D(d,f);
q.kedi=(f='#EE9646',k='#B4601F')=>N2.kedi(f,k);
q.baykusK=WW.baykus;
q.yildiz=(x,y,r=8,f='#F7D84B')=>b.n.yildiz(x,y,r,f,1.6);
q.ay=(x,y,r,f='#F7E08A')=>D(`M${x+r*.35},${y-r}A${r},${r} 0 1 0 ${x+r*.35},${y+r}A${r*1.08},${r*1.08} 0 0 1 ${x+r*.35},${y-r}Z`,f,2.6);
q.damla=(x,y,k=1,f='#7FC4EA')=>G(x,y,k,D('M0,-14C8,-2 10,3 10,8A10,10 0 0 1 -10,8C-10,3 -8,-2 0,-14Z',f,2.2)+ln('M-4,8q0,4 4,5',2,'#fff'));
q.tasduvar=(d,f,x0,y0,x1,y1,t=3,sz=34)=>{const r=s.rast(t);let z='';for(let y=y0,j=0;y<y1;y+=sz*.62,j++){let x=x0-(j%2)*sz*.5;while(x<x1){const w=sz*(.8+r()*.6);z+=D(rr(x+1.5,y+1.5,w-3,sz*.62-3,5),[f,koy(f,1.06),koy(f,.92)][r()*3|0],1.5,koy(f,.6));x+=w}}return D(d,koy(f,.7),0)+clip(d,z)+D(d)};
module.exports={...b,q,di,H5,n3,n1,H2,O2,WW};
