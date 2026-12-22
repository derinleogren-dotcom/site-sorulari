const P=require('./p.js'),X=require('./sek.js');const{K,C,st,pat,R,O,E,D,G,T,MR,gen,M,H,N,ln}=P;const{Z,okk,nokt,kay}=X;
const SY=require('./lib.js').S;
// zengin paragraf: _altı çizili_  (~ = bölünmez boşluk)
function rp(x,y,t,s,w,o={}){const b=o.b||400,lh=o.ar||(o.lh||1.45)*s,c=o.c||'#222';const L=[];
 for(const p of t.split('\n')){let r=[];for(const k of p.split(' ')){if(r.length&&gen([...r,k].join(' ').replace(/_/g,''),s,b)>w){L.push(r);r=[k]}else r.push(k)}L.push(r)}
 let S='';L.forEach((r,i)=>{const q=r.join(' ').replace(/~/g,' '),yy=y+s*.95+i*lh,dz=q.replace(/_/g,''),W=gen(dz,s,b),x0=o.a=='middle'?x+(w-W)/2:x;S+=T(x0,yy,dz,s,'start',c,b);
  const pr=q.split('_');let cx=x0;pr.forEach((g,j)=>{const gw=gen(g,s,b);if(j%2)S+=ln(`M${cx},${yy+s*.2}H${cx+gw}`,3.5,c);cx+=gw})});
 return[S,y+L.length*lh]}
const tir=(y,w,adim=22,k=9)=>{let d='';for(let x=w-20,i=0;x>=20;x-=adim,i++)d+=`L${x},${y+(i%2?k:-k)}`;return d};
// sayfa türleri
function say(o){const s=o.s||36,tip=o.tip,sag=o.yer!='alt',[iw,ih,isv]=o.ic||[0,0,''];
 const A={gunluk:[92,62,60,56],kiv:[66,56,60,50],spiral:[70,92,60,50],kareli:[112,96,50,50],gazete:[62,56,60,56],kitap:[110,64,66,56],kart:[72,66,70,62],klips:[78,120,76,66]}[tip];
 const[tx,ty,pr,pb]=A;const TW=900-tx-pr;const c=o.c||(tip=='gunluk'||tip=='spiral'||tip=='kareli'?MR:'#222');let y=ty,S='';
 if(o.bas){const bs=o.bs||s+8;const orta=o.bo!==0;const q=rp(tx,y,o.bas,bs,TW,{a:orta?'middle':'start',b:700,c:o.bc||c});S+=q[0];y=q[1]+(o.ba??14);
  if(tip=='gazete'){S+=ln(`M${tx-20},${y-4}H${tx+TW+18}M${tx-20},${y+4}H${tx+TW+18}`,2.5);y+=24}
  else if(tip=='kitap'){S+=ln(`M${tx+TW/2-110},${y-2}H${tx+TW/2+110}`,3,o.rk||C.mor);y+=16}else if(tip=='klips'){S+=ln(`M${tx},${y-2}H${tx+TW}`,4,o.rk||C.mav);y+=18}}
 const y1=y,q=rp(tx,y,o.t,s,TW-(sag&&iw?iw+20:0),{lh:o.lh||1.5,c,a:o.a});S+=q[0];y=q[1];
 if(iw){if(sag){y=Math.max(y,y1+ih+6);S+=G(tx+TW-iw/2,o.icy=='alt'?y-ih/2:(y1+y)/2,1,isv)}else{S+=G(tx+TW/2,y+14+ih/2,1,isv);y+=ih+18}}
 const h=Math.ceil(y+pb),f=o.f||'#FFFDF6',r=o.rk||C.kir;let B='';
 if(tip=='gunluk'){B=R(14,14,872,h-28,r,16,4)+R(44,30,826,h-60,f,8,3)+ln(`M62,34V${h-34}`,2,'#C9BFA8')+[...Array(Math.floor((h-60)/46))].map((_,i)=>ln(`M29,${42+i*46}v20`,3,'#fff')).join('')+D(`M800,14H834V${74}L817,60L800,74Z`,o.sr||C.sar,3)}
 if(tip=='kiv')B=P.kiv(20,20,860,h-40,f,0,56);
 if(tip=='spiral')B=R(20,34,860,h-54,f,12,4)+H.spiral(50,20,800,15);
 if(tip=='kareli')B=R(20,34,860,h-54,f,8,4)+`<g opacity=".75">`+[...Array(29)].map((_,i)=>50+i*29).filter(v=>v<878).map(v=>ln(`M${v},36V${h-22}`,1.2,'#BBD3E6')).join('')+[...Array(60)].map((_,i)=>64+i*29).filter(v=>v<h-22).map(v=>ln(`M22,${v}H878`,1.2,'#BBD3E6')).join('')+'</g>'+ln(`M94,36V${h-22}`,3,'#E08A86')+[...Array(Math.floor((h-100)/90)+1)].map((_,i)=>O(54,80+i*90,9,'#fff',2.5)).join('');
 if(tip=='gazete')B=D(`M20,22H880V${h-35}${tir(h-26,900)}Z`,f,3.5);
 if(tip=='kitap')B=D(`M36,28H876V${h-16}H36Z`,'#E9E3D2',3)+D(`M30,22H866V${h-24}H30Z`,'#F6F1E3',3)+D(`M20,16H856V${h-32}H20Z`,f,3.5)+D(`M20,16H58Q74,${h/2} 58,${h-32}H20Z`,r,3)+ln(`M39,34V${h-50}`,3,'#fff');
 if(tip=='kart')B=R(16,16,868,h-32,r,24,4)+R(34,34,832,h-68,f,14,3)+[[52,52],[848,52],[52,h-52],[848,h-52]].map(p=>O(...p,6,r,2)).join('');
 if(tip=='klips')B=R(24,34,852,h-54,'#A8733F',14,4)+R(48,74,804,h-118,f,4,3)+R(350,22,200,62,'#B9BEC4',10,4)+O(450,40,9,'#fff',3);
 return[900,h,B+S]}
// balon: alt kenar yb sabit
function bal(x,yb,w,t,s,tx,ty,o={}){const q=rp(x+24,0,t,s,w-48,{a:'middle',lh:1.35}),h=q[1]+34;return M.balonB(x,yb-h,w,h,tx,ty,o.f||'#fff')+kay(0,yb-h+18,q[0])}
const F=H.F;const boy=(x,y,s,o)=>G(x,y-262*s,s,M.boy(o));
const arka=(x,y,s,o)=>G(x,y-262*s,s,M.boy({...o})+(o.stil=='uzun'?D('M-50,-10C-52,-78 52,-78 50,-10L54,78H-54Z',o.sac)+ln('M-20,20V70M0,10V70M20,20V70',2.5):E(0,-6,46,50,o.sac)));
const domino=(x,y,w,h,a,b,f1='#fff',f2='#fff',s=32)=>R(x,y,w,h,'#fff',14,4)+D(`M${x+w/2},${y}V${y+h}H${x+14}Q${x},${y+h} ${x},${y+h-14}V${y+14}Q${x},${y} ${x+14},${y}Z`,f1)+D(`M${x+w/2},${y}V${y+h}H${x+w-14}Q${x+w},${y+h} ${x+w},${y+h-14}V${y+14}Q${x+w},${y} ${x+w-14},${y}Z`,f2)+T(x+w/4,y+h/2+s*.36,a,s)+T(x+w*.75,y+h/2+s*.36,b,s)+O(x+w/2,y+h/2,6,K,0);
const etk=(x,y,w,h,t,s=32,f='#FCEBC4')=>D(`M${x-w/2},${y+h/2}L${x-w/2+24},${y}H${x+w/2}V${y+h}H${x-w/2+24}Z`,f,3.5)+O(x-w/2+24,y+h/2,6,'#fff',2.5)+T(x+14,y+h/2+s*.36,t,s);
const kale=()=>R(-80,-10,160,80,'#C9B89A')+[-80,-52,-24,4,32,60].map(x=>R(x,-26,20,18,'#C9B89A',0,2.5)).join('')+[-1,1].map(q=>R(q*88-26,-52,52,122,'#B8A684')+[-26,-6,14].map(a=>R(q*88+a,-68,12,18,'#B8A684',0,2.5)).join('')+R(q*88-6,-30,12,24,'#4a4036',5,2.5)).join('')+D('M-22,70V34Q-22,10 0,10Q22,10 22,34V70Z','#6b4a2f')+ln('M0,-26V-84',4)+D('M0,-84L38,-72L0,-60Z',C.kir,2.5)+ln('M-60,20h16M46,14h16M-56,46h14M40,44h18',2.5,'#7d6d4e');
const tac=()=>D('M-60,34L-70,-30L-34,2L0,-44L34,2L70,-30L60,34Z',C.sar,3.5)+R(-62,30,124,20,'#E3A92B',4,3.5)+[[-70,-34,C.kir],[0,-50,C.mav],[70,-34,C.kir]].map(a=>O(a[0],a[1],9,a[2],3)).join('')+[-34,0,34].map((x,i)=>O(x,40,6,i%2?C.kir:C.mav,2)).join('');
const cadir=()=>D('M-90,56L0,-50L90,56Z',C.tur,3.5)+D('M-26,56L0,-50L26,56Z','#7A4B2A',3)+ln('M0,-50L-10,-66M0,-50L10,-66M-90,56l-18,8M90,56l18,8',4)+ln('M-116,58H116',4,'#6BAF5B');
const yaprakG=(f=C.tur)=>D('M0,40V-4M0,20C-44,24 -44,-24 0,-48C44,-24 44,24 0,20Z',f,3)+ln('M0,20V-34M0,4L-18,-10M0,4L18,-10',2.5,'#7a3d10');
const kitaplar=()=>R(-60,24,120,24,C.kir,3)+R(-50,0,108,24,pat('cizgi',C.mav,'#fff',14),3)+R(-62,-24,112,24,C.yes,3)+G(-4,-52,.7,H.N.elma);
module.exports={...P,Z,okk,nokt,kay,SY,rp,say,bal,boy,arka,F,domino,etk,kale,tac,cadir,yaprakG,kitaplar,tir,pano:X.pano};
