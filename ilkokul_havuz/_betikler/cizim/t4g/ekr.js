const o=require('./ort.js'),t=require('./tortak.js');const{K,C,st,pat,R,O,E,D,G,T,ln,poly,yildiz,yuz,F,TIP,gen,sar,M,N,A,B,P,N2,rot}=o;
const uni=x=>typeof x=='function'?x():x;
// öğeler: (x,y,w)=>{S,h}
const yz=(m,q={})=>(x,y,w)=>{const s=q.s||30,l=sar(m,s,w,q.b||400),lh=q.lh||1.36,a=q.a||'start',X=a=='middle'?x+w/2:x;return{S:l.map((v,i)=>T(X,y+s*.98+i*s*lh,v,s,a,q.c||'#222',q.b||400)).join(''),h:s*1.25+(l.length-1)*s*lh,n:l.length,son:gen(l[l.length-1],s,q.b||400),l}};
const bs=(m,q={})=>yz(m,{s:36,b:700,a:'middle',...q});
const sut=(its,g=20)=>(x,y,w)=>{let S='',h=0;its.forEach((f,i)=>{const r=f(x,y+h,w);S+=r.S;h+=r.h+(i<its.length-1?g:0)});return{S,h}};
const sek=(i,h=120,k=1,dy=0)=>(x,y,w)=>({S:G(x+w/2,y+h/2+dy,k,uni(i)),h});
const bos=h=>()=>({S:'',h});
const kut=(its,q={})=>(x,y,w)=>{const p=q.p??24,r=sut(its,q.g??16)(x+p,y+p,w-2*p);const h=Math.max(r.h+2*p,q.mh||0);return{S:R(x,y,w,h,q.f||'#fff',q.r??16,q.sw??3)+r.S,h}};
const yan=(i,wi,its,q={})=>(x,y,w)=>{const r=sut(its,q.g??12)(x+wi+18,y,w-wi-18),h=Math.max(r.h,q.mh||wi);const r2=r.h<h?sut(its,q.g??12)(x+wi+18,y+(h-r.h)/2,w-wi-18):r;return{S:G(x+wi/2,y+h/2,q.k||wi/110,uni(i))+r2.S,h}};
const dugme=(m,f=C.mav,q={})=>(x,y,w)=>{const s=q.s||30,g=q.w||gen(m,s)+70,X=x+(w-g)/2,h=q.h||66;return{S:R(X,y,g,h,f,q.r??16,3.5)+T(X+g/2,y+h/2+s*.36,m,s,'middle',q.c||'#fff'),h}};
const AY={stil:'uzun',sac:C.koyu,giysi:C.mor,gozluk:1};
const KS={'Öğretmen Ayla Hanım':AY,Annem:TIP.anne,Babam:TIP.baba,Kerem:F.kerem,Yusuf:F.yusuf,Zeynep:F.zeynep,Elif:F.elif,Can:F.can,Defne:F.defne,'Ayşe':F.ayse,Ece:F.ece};
const RK={'Öğretmen Ayla Hanım':'#6A3F96',Kerem:'#23692B',Annem:'#A8480B',Babam:'#1F5C99',Yusuf:'#A8480B',Zeynep:'#23692B',Elif:'#A3262B',Can:'#23692B',Defne:'#1F5C99','Ayşe':'#6A3F96',Ece:'#A3262B'};
// konuşma balonu, ben: sağda
const bal=(ad,m,q={})=>(x,y,w)=>{const s=30,av=q.av===0?0:84,mw=w-av-(q.pay??46),lab=ad&&!q.adsiz;const l=sar(m,s,mw-44,400),iw=Math.max(...l.map(v=>gen(v,s,400)),lab?gen(ad,27):0)+44+(q.ek?48:0),bw=Math.min(iw,mw+(q.ek?20:0));
 const top=lab?38:0,h=22+top+l.length*41+16+(q.saat?34:0),ben=q.ben,bx=ben?x+w-av-bw:x+(av||22),f=q.f||(ben?'#CFE9C0':'#fff');
 const by=y+h-10;let S=ben?D(`M${bx+18},${y}H${bx+bw-18}Q${bx+bw},${y} ${bx+bw},${y+18}V${by-26}L${bx+bw+18},${y+h}H${bx+18}Q${bx},${y+h} ${bx},${y+h-18}V${y+18}Q${bx},${y} ${bx+18},${y}Z`,f):D(`M${bx+18},${y}H${bx+bw-18}Q${bx+bw},${y} ${bx+bw},${y+18}V${y+h-18}Q${bx+bw},${y+h} ${bx+bw-18},${y+h}H${bx-18}L${bx},${by-26}V${y+18}Q${bx},${y} ${bx+18},${y}Z`,f);
 if(lab)S+=T(bx+22,y+40,ad,27,'start',RK[ad]||'#222');l.forEach((v,i)=>S+=T(bx+22,y+18+top+28+i*41,v,s,'start','#222',400));
 if(q.ek){const L=l.length-1;S+=q.ek(bx+22+gen(l[L],s,400)+30,y+18+top+18+L*41)}
 if(q.saat)S+=T(bx+bw-18,y+h-14,q.saat,26,'end','#444',400);
 if(av)S+=yuz(ben?x+w-32:x+32,y+h-34,32,{...(KS[ad]||q.kisi||{}),cw:8});return{S,h}};
// ---- cihazlar: [w,h,S]
const TM=[['#2F6FA8','#E3EEF6','#3C4654'],['#2E7D5B','#E9F3E4','#2b2b2f'],['#7A4FA0','#F0EAF6','#6B7480'],['#B85A1E','#FBF0E2','#3C4654'],['#A83A40','#F9EAEA','#444b57']];
function tel(q){const W=q.W||700,v=TM[q.v||0],bh=q.bar?92:0,x=44,w=W-88,ic=sut(q.ic,q.g??24),r0=ic(x+20,0,w-40),mh=q.mh||0,ch=Math.max(r0.h+56,mh),y=74,H=y+bh+ch+84;const r=ic(x+20,y+bh+28+(q.orta?(ch-56-r0.h)/2:0),w-40);
 let S=R(14,10,W-28,H-20,v[2],52,4)+R(x,y,w,bh+ch,q.zem||v[1],8,3)+R(W/2-46,36,92,12,'#9aa3ad',6,2)+O(W/2+76,42,7,'#9aa3ad',2)+O(W/2,H-46,21,'#9aa3ad',2.5)+R(W-16,150,9,80,'#777',4,2.5);
 if(bh){S+=D(`M${x},${y+bh}V${y+8}Q${x},${y} ${x+8},${y}H${x+w-8}Q${x+w},${y} ${x+w},${y+8}V${y+bh}Z`,q.bf||v[0]);const b=q.bar;S+=ln(`M${x+34},${y+30}L${x+20},${y+46}L${x+34},${y+62}`,5,'#fff');const ix=x+88;S+=b.kisi?yuz(ix,y+46,34,{...KS[b.kisi],cw:6}):b.i?O(ix,y+46,35,'#fff',3)+G(ix,y+46,b.k||.5,uni(b.i)):'';S+=T(ix+(b.i||b.kisi?50:-30),y+58,b.t,33,'start','#fff')}
 return[W,H,S+r.S]}
function tabl(q){const W=q.W||900,v=TM[q.v||0],x=62,w=W-124,p=q.p??30,ic=sut(q.ic,q.g??24),r0=ic(x+p,0,w-2*p),ch=Math.max(r0.h+2*p,q.mh||460),y=44,H=ch+88,r=ic(x+p,y+(ch-r0.h)/2,w-2*p);
 return[W,H,R(8,8,W-16,H-16,q.cf||v[2],38,4)+R(x,y,w,ch,q.zem||v[1],8,3)+(q.arka?q.arka(x,y,w,ch):'')+O(35,H/2,14,'#9aa3ad',2.5)+O(W-35,H/2,6,'#9aa3ad',0)+r.S]}
// bilgisayar: tip 'pc' | 'diz'
function pc(q){const W=q.W||920,v=TM[q.v||0],x=36,w=W-72,p=q.p??34,bh=q.pencere===0?0:78,ic=sut(q.ic,q.g??22),r0=ic(x+p,0,w-2*p),ch=Math.max(r0.h+2*p,q.mh||400),y=34,sh=bh+ch,r=ic(x+p,y+bh+(ch-r0.h)/2,w-2*p),e=y+sh+(q.diz?22:30);let S=R(10,10,W-20,e-10,v[2],24,4)+R(x,y,w,sh,q.zem||v[1],4,3);
 if(q.diz)S+=D(`M0,${e}H${W}L${W-34},${e+36}H34Z`.replace('M0','M4').replace('H'+W,'H'+(W-4)),'#C3C9CF',4)+D(`M${W/2-80},${e}H${W/2+80}L${W/2+68},${e+14}H${W/2-68}Z`,'#9aa3ad',2.5);else S+=D(`M${W/2-60},${e}H${W/2+60}L${W/2+76},${e+50}H${W/2-76}Z`,'#9aa3ad',3.5)+R(W/2-150,e+48,300,18,'#C3C9CF',8,3.5);
 if(bh){S+=R(x,y,w,bh,'#D5DBE1',4,3)+O(x+28,y+39,9,C.kir,2.5)+O(x+56,y+39,9,C.sar,2.5)+O(x+84,y+39,9,C.yes,2.5)+R(x+112,y+13,w-136,52,'#fff',24,2.5);S+=q.adr?T(x+140,y+49,q.adr,28,'start','#222',400):q.mail?G(x+150,y+39,.42,M.zarf()):O(x+146,y+39,13,'#CFE3F5',2.5)+ln(`M${x+133},${y+39}h26M${x+146},${y+26}q-9,13 0,26q9,-13 0,-26`,2)+ln(`M${x+176},${y+39}h${q.cz||190}`,7,'#C3C9CF')}
 return[W,e+(q.diz?42:72),S+(q.arka?q.arka(x,y+bh,w,ch):'')+r.S]}
// e-posta başlık satırları
const eb=(sat)=>(x,y,w)=>{let S='',h=0;sat.forEach(([a,b])=>{const l=sar(b,29,w-166,400),hh=26+l.length*38;S+=T(x+6,y+h+40,a+':',29,'start','#444')+(b=='.'?ln(`M${x+152},${y+h+40}H${x+w-20}`,4,'#777').replace('/>',' stroke-dasharray="1 13"/>'):l.map((v,i)=>T(x+152,y+h+40+i*38,v,29,'start','#222',a=='Konu'?700:400)).join(''));h+=hh;S+=ln(`M${x},${y+h}H${x+w}`,2.5,'#9aa3ad')});return{S,h}};
// ---- yeni nesneler (~100 birim)
const Y={};
const bulut=(f)=>D('M-52,14C-74,10 -72,-22 -46,-22C-44,-48 -8,-54 4,-34C18,-46 46,-38 44,-14C68,-14 68,14 46,14Z',f);
Y.yagmur=()=>G(0,-14,1,bulut('#AEB9C4'))+[-40,-20,0,20,40].map((x,i)=>ln(`M${x},${10+i%2*4}l-8,22`,5,C.mav)).join('')+[-28,-6,16].map(x=>ln(`M${x-6},42l-5,13`,5,C.mav)).join('');
Y.kantin=()=>D('M-60,-24L-50,-50H50L60,-24Z',C.kir)+D('M-30,-24L-25,-50H0V-24ZM30,-24L25,-50H50L60,-24Z','#fff')+R(-52,-24,104,26,'#FBF3DF')+R(-60,0,120,50,C.kah,3)+G(-30,-10,.3,N.elma)+G(28,-13,.34,N.bardak)+ln('M-50,18H50',3);
Y.tost=()=>D('M-42,-22Q-48,-36 -30,-36H30Q48,-36 42,-22V30H-42Z','#E0A85C')+D('M-32,-18Q-34,-27 -24,-27H24Q34,-27 32,-18V21H-32Z','#F5D79C',2.5)+ln('M-20,-20L-4,12M-2,-20L14,12M16,-20L28,4',4,'#B8772E');
Y.ayran=()=>D('M-26,-34H26L19,42H-19Z','#fff')+D('M-24,-14H24L21,16H-21Z',C.mav,2.5)+E(0,-34,27,8,'#F2FAFE')+D('M-15,-35q5,-6 10,0t10,0t10,0','none',2.5);
Y.kitaplar=()=>R(-60,26,112,22,C.kir,4)+R(-48,29,96,16,'#fff',2,2)+R(-60,26,18,22,C.kir,4,2.5)+R(-48,4,108,22,C.yes,4)+R(-48,8,92,14,'#fff',2,2)+R(44,4,16,22,C.yes,4,2.5)+R(-54,-18,96,22,C.sar,4)+R(-38,-14,76,14,'#fff',2,2)+R(-54,-18,16,22,C.sar,4,2.5)+G(-2,-38,.62,rot(-6,N.kitap));
Y.dis=()=>D('M0,-32C-16,-46 -44,-42 -42,-10C-40,8 -32,16 -30,34C-28,52 -14,52 -12,34C-10,16 10,16 12,34C14,52 28,52 30,34C32,16 40,8 42,-10C44,-42 16,-46 0,-32Z','#fff',4)+ln('M-28,-20Q-26,-30 -16,-30',4,C.mav);
Y.kurabiye=(x,y)=>O(x,y,19,'#D9A05A')+[[-7,-5],[6,-8],[8,5],[-4,7],[0,-1]].map(a=>O(x+a[0],y+a[1],3,'#5A3A2A',0)).join('');
Y.tepsi=()=>R(-120,-52,240,104,'#AEB6BE',16)+R(-106,-40,212,80,'#8A939C',10,2.5)+[-78,-26,26,78].map(x=>Y.kurabiye(x,-19)+Y.kurabiye(x,20)).join('');
Y.oynat=()=>O(0,0,40,'#fff',4)+D('M-12,-20L22,0L-12,20Z',C.kir,3);
Y.kameraV=()=>R(-46,-26,62,52,'#444B57',8)+D('M16,-8L46,-24V24L16,8Z','#444B57')+O(-28,-10,6,C.kir,2);
Y.aglar=(x,y,r=19)=>G(x,y,r/40,O(0,0,42,C.sar,5)+O(-15,-8,5.5,'#222',0)+O(15,-8,5.5,'#222',0)+D('M-17,24Q0,6 17,24','none',5)+D('M17,2C26,12 28,24 18,25C8,24 9,12 17,2Z',C.mav,3));
Y.levha=()=>ln('M0,40V74',9,'#777')+rot(45,R(-40,-40,80,80,C.tur,8,4)+R(-32,-32,64,64,'none',5,2.5))+G(-2,2,.62,P.isci());
Y.musluk=()=>R(-58,-26,14,44,'#9aa3ad',2)+D('M-44,-14H14Q40,-14 40,16V24H18V16Q18,10 10,10H-44Z','#C9D0D6')+R(-14,-32,16,18,'#9aa3ad',2)+R(-34,-46,56,14,C.kir,7)+D('M29,34C36,46 38,50 38,55A9,9 0 0 1 20,55C20,50 22,46 29,34Z',C.mav,2.5);
Y.koli=()=>D('M-48,-20L0,-38L48,-20V32L0,52L-48,32Z','#D9A864')+D('M-48,-20L0,-2L48,-20M0,-2V52','none',3)+D('M-29,-27L-19,-31L29,-13V5L19,9V-9Z','#F2DDB0',2.5);
Y.kapak=()=>D('M-62,-86H62V86H-62Z','#2F5F8E',4)+D('M-62,-86H-50V86H-62Z','#1F4468',3)+D('M-6,-42L-49,-60V-24Z','#FFE98A',0)+D('M22,-42L61,-58V-26Z','#FFE98A',0)+D('M-50,40Q-32,30 -14,40T24,40T62,40V86H-50Z','#7FC3EA',3)+D('M-14,46L-10,40Q10,20 32,42L38,52H-20Z','#8d8478')+D('M-4,38L0,-30H16L20,38Z','#fff')+D('M-3,20L-1,2H17L19,20Z',C.kir,2.5)+R(-3,-48,22,18,'#FFE98A',1,2.5)+D('M-7,-48L8,-64L23,-48Z',C.kir,2.5);
Y.ev=()=>D('M-50,2L0,-44L50,2H36V44H12V16H-12V44H-36V2Z','#fff',5);
Y.pil=()=>R(-46,-24,84,48,'#fff',7,5)+R(38,-10,10,20,K,3,2)+R(-39,-17,11,34,C.kir,2,0)+'';
Y.okas=()=>O(0,0,44,'#fff',4)+D('M0,28L-24,2H-10V-26H10V2H24Z',C.mav,3);
Y.film=()=>rot(-8,R(-66,-34,132,68,'#333',4)+[-56,-36,-16,4,24,44].map(x=>R(x,-29,11,9,'#fff',1,0)+R(x,20,11,9,'#fff',1,0)).join('')+[-60,-19,22].map(x=>R(x,-15,37,30,'#CFE3F5',1,2)).join(''));
Y.qr=()=>{let s=R(-105,-105,210,210,'#fff',4,3);const a=10,m=21,g=(i,j)=>R(-105+i*a,-105+j*a,a+.4,a+.4,'#222',0,0),goz=(i,j)=>i<8&&j<8||i>12&&j<8||i<8&&j>12;let r=7;for(let i=1;i<m-1;i++)for(let j=1;j<m-1;j++){r=(r*1103515245+12345)%2147483648;if(!goz(i,j)&&(r>>16)%5<2.4)s+=g(i,j)}for(const[i,j]of[[1,1],[14,1],[1,14]])s+=R(-105+i*a,-105+j*a,60,60,'#222',0,0)+R(-95+i*a,-95+j*a,40,40,'#fff',0,0)+R(-87+i*a,-87+j*a,24,24,'#222',0,0);return s};
Y.ayakkabi=()=>D('M-54,-30L-34,-34Q-24,-14 -4,-24L12,-34Q20,-10 44,-4Q58,0 58,20H-58Q-60,-10 -54,-30Z',C.kir)+D('M-58,20H60V30Q58,36 50,36H-50Q-58,36 -58,30Z','#fff')+ln('M0,-20l10,10M10,-28l11,11',4,'#fff')+D('M-40,14Q-10,16 14,-4L20,2Q-8,24 -40,14Z','#fff',2.5);
const kosan=(x,y,s,f,sac,sh,kiz)=>G(x,y,s,ln('M-4,-38L-18,-24L-32,-28',9)+ln('M4,-38L16,-22L10,-2',9)+ln('M-4,-38L-18,-24L-32,-28',5,C.ten)+ln('M4,-38L16,-22L10,-2',5,C.ten)+ln('M-32,-30l-3,8M8,0H18',6,sh)+ln('M8,-64L26,-54L34,-66',8)+ln('M-2,-64L-20,-60L-18,-46',8)+D('M-8,-72Q4,-78 14,-70L10,-36H-10Z',f,2.8)+D('M-11,-42H11L14,-28H4L0,-34L-6,-26L-14,-30Z',sh,2.5)+ln('M8,-64L26,-54L34,-66',4.5,C.ten)+ln('M-2,-64L-20,-60L-18,-46',4.5,C.ten)+(kiz?D('M-2,-98Q-26,-98 -28,-80Q-14,-84 -4,-88Z',sac,2.5):'')+O(8,-90,14,C.ten,2.8)+D('M-6,-88C-8,-110 24,-110 22,-94C14,-100 4,-98 -6,-88Z',sac,2.5)+O(14,-90,2.2,'#222',0)+D('M10,-83q4,3 7,0','none',2.2));
Y.kosu=()=>D('M-150,0H150','none',4,'#B9905A')+kosan(-90,0,.95,C.mav,C.koyu,'#333')+kosan(0,0,1,C.kir,C.kes,'#2F5F8E',1)+kosan(92,0,.95,C.yes,'#6b4a2f','#333');
Y.gezegen=()=>rot(-16,E(0,0,92,24,'none',11,'')+E(0,0,92,24,'none',0,'stroke="#E9D3A0" stroke-width="7"')+O(0,0,50,'#E3B25E')+D('M-49,-12Q0,2 49,-12M-49,10Q0,26 49,10','none',4,'#B98236')+D('M-92,0C-92,14 -50,24 0,24C50,24 92,14 92,0','none',12)+D('M-92,0C-92,14 -50,24 0,24C50,24 92,14 92,0','none',7,'#E9D3A0'));
Y.dalkus=()=>ln('M-96,46Q0,34 96,50M40,44L70,26',10)+ln('M-96,46Q0,34 96,50M40,44L70,26',5,C.kah)+[[-70,40,-30],[74,24,40],[62,48,130],[-46,46,200]].map(a=>rot(a[2],D('M0,0C-12,-10 -10,-24 0,-30C10,-24 12,-10 0,0Z',C.yes,2.5),a[0],a[1])).join('')+G(0,0,1,N.kus);
Y.ek=()=>rot(35,D('M14,-20V22A14,14 0 0 1 -14,22V-26A9,9 0 0 1 4,-26V18A4,4 0 0 1 -5,18V-14','none',5));
Y.resim=()=>R(-40,-30,80,60,'#fff',4)+R(-32,-22,64,44,'#E3E8ED',1,2.5)+D('M-32,22L-10,-4L6,12L16,2L32,16V22Z','#AEB6BE',2.5)+O(16,-10,6,'#fff',2.5);
const tele=sut;
module.exports={...o,uni,yz,bs,sut,sek,bos,kut,yan,dugme,bal,tel,tabl,pc,eb,Y,TM,KS,kosan,car:t.car};
