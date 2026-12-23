const g=require('./og.js');const{K,C,pat,R,O,E,D,G,T,poly,yildiz,yuz,kafa,TIP,S,agac,ev,uret,basla,ln,P,LV,lev,dir,N,B,F,tablo,kisi,tik,damla,cetele,menekse,kaktus,sardunya,cic1,mt}=g;
const D5=['Pazartesi','Salı','Çarşamba','Perşembe','Cuma'];
const L5=d=>D(d,'none',5,'#555');const cim=C.cim;
const zemin=(w,h,f=cim)=>R(5,5,w-10,h-10,f,14,4);
const yolc=(d,f='#E3C590',w=30)=>ln(d,w+7,K)+ln(d,w,f);
const et=(x,y,t,w)=>{const W=w||[...t].reduce((a,c)=>a+(/[mM]/.test(c)?30:/[ilrt ]/.test(c)?13:20.5),0)+26;return R(x-W/2,y-30,W,42,'#fff',10,2.5)+T(x,y+1,t,29)};
const yer=(k,ad,x,y,s=1)=>G(x,y,s,B[k])+et(x,y+42,ad);
const tk=(c)=>(x,y)=>tik(x,y,1.05,c);
basla(async()=>{
await uret('HB.2.3.1',{
O02:[900,830,L5('M310,115H510M410,115V275M190,330V275H470V330M470,385H710M590,385V560M480,615V560H700V615')+yuz(310,115,85,TIP.dede)+yuz(510,115,85,TIP.nine)+T(300,238,'Dede',32)+T(520,238,'Nine',32)+yuz(190,385,85,{stil:'kut',sac:'#222',giysi:C.kir})+yuz(470,385,85,TIP.baba)+yuz(710,385,85,{stil:'uzun',sac:C.kes,giysi:C.yes})+T(190,518,'?',46)+T(470,508,'Baba',32)+T(710,508,'Anne',32)+yuz(480,680,85,F.yusuf)+yuz(700,680,85,{stil:'orgu',sac:'#B98A5A',giysi:C.sar})+T(480,806,'Yusuf',32)+T(700,806,'Kardeşi',32)],
O04:(()=>{const cm=D('M-52,-34Q0,-22 52,-34','none',3.5)+D('M-40,-32L-10,-29L-2,-20V32H-34V-14L-46,-8Z',C.mav)+D('M14,-28H42V34H31V-4H25V34H14Z',C.kir);const cp=G(0,2,1,D('M-26,-22H26L20,46H-20Z',pat('dik',C.gri,'#666',16))+R(-34,-34,68,12,'#8d97a3',4)+R(-9,-43,18,9,'#8d97a3',3));const r=[['Yemek yapmak',S.tencere,0],['Çamaşır asmak',cm,0],['Evi süpürmek',S.supurge,0],['Bulaşık yıkamak',S.tabak,0],['Çöpü atmak',cp,1]];
 return tablo({kol:[['Anne',TIP.anne],['Baba',TIP.baba],['Efe',F.efe]].map(([a,o])=>(x,y)=>yuz(x,y+58,46,o)+T(x,y+138,a,30)),hh:154,lw:404,cw:160,rh:104,renk:'#CFE3F5',yan:'#FFFDF4',rows:r.map(([a,ic,k])=>({b:(x,y)=>G(x+62,y,.72,ic)+T(x+116,y+11,a,28,'start'),c:[0,1,2].map(i=>i==k?tk('#2F5F9E'):null)}))})})(),
T16:(()=>{const v=[[2,2,2],[6,0,0],[1,5,0]],o=[[TIP.anne,TIP.baba,F.kerem],[{stil:'kut',sac:'#222',giysi:C.kir},{...TIP.baba,biyik:1,giysi:C.yes},F.ayse],[{stil:'at',sac:'#7a3f20',giysi:C.mor},{sac:'#222',sakal:1,giysi:C.tur},F.can]],n=['Anne','Baba','Çocuk'];let s='';v.forEach((a,i)=>{const x=20+i*372;s+=T(x+175,56,`${i+1}. aile`,36)+R(x,78,350,450,['#FFF7E6','#F0F7EA','#EEF4FA'][i],14,4);a.forEach((q,j)=>{const y=153+j*150;s+=(j?ln(`M${x},${y-75}H${x+350}`,2.5,'#888'):'')+yuz(x+62,y-14,44,o[i][j])+T(x+62,y+60,n[j],27);for(let k=0;k<q;k++)s+=yildiz(x+158+(k%3)*68,q>3?y-32+66*(k/3|0):y,29,C.sar,3)})});return[1134,600,s+T(495,580,'Her',30,'end')+yildiz(520,570,20,C.sar,3)+T(545,580,'bir iştir.',30,'start')]})(),
T25:(()=>{const dd=(()=>{const[a,b]=kafa({stil:'kel',sac:'#D5D5D5',biyik:1,gozluk:1});return G(-6,-26,.42,a+b)+D('M-26,-2Q-6,-8 14,-2L18,34H-28Z','#7C8FA6')+D('M-20,34H-8V54H-20ZM-4,34H10V54H-4Z','#4a4f58')+ln('M12,4L32,20',9,K)+ln('M12,4L32,20',5,'#7C8FA6')+ln('M34,54V22Q34,12 44,14',5,'#7A4B2A')})();
 const r=tablo({bas:'Birlikte yaptıklarımız',kol:[()=>''],hh:0,lw:460,cw:380,rh:130,rows:[['Oyun oynamak',S.oyun,6],['Yemek yapmak',S.tencere,4],['Dedeyi ziyaret',dd,1]].map(([a,ic,n],i)=>({b:(x,y)=>R(x+3,y-62,454,124,['#EEF4FA','#FFF7E6','#F0F7EA'][i],0,0)+G(x+80,y,.98,ic)+T(x+156,y+12,a,32,'start'),c:[(x,y)=>cetele(x-120,y,n,68,'#B8322D',27)]}))});return r})(),
T27:[900,830,L5('M310,115H510M410,115V275M190,330V275H470V330M470,385H710M590,385V600')+yuz(310,115,85,{...TIP.dede2,gozluk:0,giysi:'#8C9A6B'})+yuz(510,115,85,{...TIP.nine,giysi:C.mav})+T(300,238,'Dede',32)+T(520,238,'Nine',32)+yuz(190,385,85,{sac:'#222',sakal:1,giysi:C.tur})+yuz(470,385,85,{stil:'kut',sac:'#7a3f20',giysi:C.mor})+yuz(710,385,85,{sac:'#6b4a2f',gozluk:1,giysi:C.yes,yaka:1})+T(190,518,'?',46)+T(470,508,'Anne',32)+T(710,508,'Baba',32)+yuz(590,680,85,F.elif)+T(590,806,'Elif',32)]});
const ys=(x,y,r,ic)=>O(x,y,r,'#fff',4)+G(x,y,r/72,ic)+O(x,y,r-7,'none',0,`stroke="#D8161B" stroke-width="13"`)+ln(`M${x-(r-8)*.7},${y-(r-8)*.7}L${x+(r-8)*.7},${y+(r-8)*.7}`,12,'#D8161B')+O(x,y,r,'none',3);
const simBar=G(-16,6,.62,N.simit)+G(26,2,.58,N.kola);
await uret('HB.2.3.2',{T49:[900,880,R(0,0,900,560,'#F3EAD6',0,0)+R(20,60,150,500,'#A8733F',4,5)+R(38,84,114,200,'#C98F52',3,3)+R(38,310,114,220,'#C98F52',3,3)+O(150,300,9,C.sar,2.5)+D('M0,60H190V30H0Z','#D3C3A0',3.5)+R(0,556,900,12,'#B9A98A',0,3)
 +R(300,470,16,90,'#8d97a3',0,3)+R(764,470,16,90,'#8d97a3',0,3)+R(220,24,640,450,'#fff',18,5)+R(232,36,616,192,'#DCE8F2',12,0)+G(540,212,1.22,B.muze())+ys(335,350,84,simBar)+ys(540,350,84,G(0,0,.98,N.top))+ys(745,350,84,G(0,6,.88,N.foto))
 +R(130,600,640,250,'#FFF7E6',16,4,'stroke-dasharray="18 12"')+G(240,725,1.75,N.simit)+G(450,722,1.65,N.odev)+G(662,725,1.7,N.top)]});
const kapS=(c)=>c;
const sor=[];
const isle=(d,f)=>D5.map((_,i)=>d.includes(i)?f:null);
await uret('HB.2.3.3',{
O06:(()=>{const r=tablo({kol:D5,lw:120,cw:154,rh:130,renk:'#D9ECD0',ts:26,rows:[{b:(x,y)=>damla(x+60,y,1.05),c:isle([0,2,4],(x,y)=>damla(x,y,1.2))},{b:(x,y)=>R(x+32,y-28,56,56,'#fff',8,3.5)+tik(x+60,y,.8),c:isle([0,4],tk())}]});return[r[0]+140,r[1],r[2]+G(r[0]+58,r[1]-30,1.45,cic1())]})(),
O12:tablo({kol:[[N.sise,'Su','dağıtma'],[N.liste,'Listeyi','okuma'],[N.poset,'Çöp poşetini','taşıma'],[N.canta,'İlk yardım','çantasını','taşıma']].map(([ic,a,b,c],i)=>(x,y)=>G(x,y+62,.92,ic)+T(x,y+146,a,26)+T(x,y+178,b,26)+(c?T(x,y+210,c,26):'')),hh:228,lw:258,cw:0,kolw:1,...{cw:206},rh:112,ts:28,renk:'#FCEBC4',rows:[[F.can,'Can',[0,2]],[F.zeynep,'Zeynep',[1]],[F.yusuf,'Yusuf',[3]]].map(([o,ad,d])=>({o,ad,c:[0,1,2,3].map(i=>d.includes(i)?tk():null)}))}),
T08:[980,420,R(12,12,956,396,C.kah,8,5)+R(34,34,912,352,'#EBCB98',2,3)+R(250,52,480,64,'#fff',6,3)+T(490,96,'Nöbet Çizelgesi',36)+[['ece','Ece'],['can','Can'],['zeynep','Zeynep'],['yusuf','Yusuf'],['elif','Elif']].map(([k,a],i)=>{const x=52+i*176;return R(x,140,172,226,'#fff',4,3.5)+R(x,140,172,54,'#CDEBDD',4,3)+T(x+86,177,D5[i],27)+yuz(x+86,258,54,F[k])+T(x+86,350,a,30)+O(x+86,138,8,C.kir,2.5)}).join('')],
T14:(()=>{const r=tablo({kol:[()=>''],hh:0,lw:250,cw:330,rh:122,yan:0,ts:30,rows:[[F.ece,'Ece',5],[F.kerem,'Kerem',2],[F.ayse,'Ayşe',4]].map(([o,ad,n])=>({o,ad,c:[(x,y)=>cetele(x-70,y,n,66,'#3E7A35',30)]}))});return[r[0]+190,r[1],G(190,0,1,r[2])+G(105,330,1.6,cic1(C.mor,'#D9A93C'))]})(),
T26:[820,640,R(16,16,788,608,'#FFF9EA',20,5)+R(16,16,788,34,C.tur,16,4)+[['Kalemleri açmak',N.kalemtras,1],['Kitabı geri vermek',N.raf,0],['Tahtayı silmek',N.silgi,1],['Çiçeği sulamak',S.sulacicek,1]].map(([t,ic,v],i)=>{const y=122+i*142;return(i?ln(`M40,${y-71}H780`,2.5,'#C9B98F'):'')+G(118,y,1.08,ic)+T(210,y+12,t,34,'start')+R(676,y-37,74,74,'#fff',8,4)+(v?tik(713,y,1.15):'')}).join('')],
T42:(()=>{let s=R(20,16,900,330,'#BFE3F5',4,0)+D('M20,300Q200,240 420,290T920,270V346H20Z','#CFE6B8',2.5)+ln('M20,16V346M920,16V346M20,16H920M320,16V346M620,16V346',13,'#F4F1EA')+R(12,8,916,342,'none',4,4)+R(0,346,940,32,'#D9C7A3',4,4);[[170,'Kaktüs',1,kaktus()],[470,'Menekşe',2,menekse()],[770,'Sardunya',3,sardunya()]].forEach(([x,a,n,c])=>{s+=G(x,346,1.6,c)+R(x-138,398,276,208,'#fff',12,4)+T(x,442,a,34)+ln(`M${x-120},458H${x+120}`,2.5,'#999');for(let i=0;i<n;i++)s+=G(x+(i-(n-1)/2)*80,530,1.15,N.bardak)});return[940,626,s]})(),
T45:tablo({bas:'Görev Panosu',kol:D5,lw:324,cw:156,rh:130,ts:26,renk:'#E6D9F2',rows:[[F.zeynep,'Zeynep',N.tahta,[0,1,3]],[F.mert,'Mert',N.pencere,[0,2,3]]].map(([o,ad,ic,d])=>({b:(x,y)=>yuz(x+56,y,46,o)+T(x+108,y+10,ad,26,'start')+G(x+278,y,.68,ic),c:isle(d,tk('#2F5F9E'))}))})});
// kasabalar
const u=64,gx=i=>34+i*u,gy=j=>30+j*u;
const O11=()=>{const W=gx(13)+34,H=gy(11)+34;let s=R(gx(0),gy(0),13*u,11*u,'#EAF4DF',0,0);for(let i=0;i<=13;i++)s+=ln(`M${gx(i)},${gy(0)}V${gy(11)}`,1.6,'#A9C49A');for(let j=0;j<=11;j++)s+=ln(`M${gx(0)},${gy(j)}H${gx(13)}`,1.6,'#A9C49A');s+=R(gx(0),gy(0),13*u,11*u,'none',0,4);
 const M=(...p)=>'M'+p.map(([a,b])=>gx(a)+','+gy(b)).join('L');
 // otogar (7,8); hamam 2, göl 4; köprü 6, mağara 8; kale 9
 s+=yolc(M([1,6],[3,6],[3,8],[7,8],[11,8])+M([7,8],[7,3],[11,3]).replace(/^/,''),'#D9BE8A',15);
 const nk=(a,b)=>O(gx(a),gy(b),11,C.kir,3);
 const yr=(k,ad,a,b,dx,dy,sc)=>G(gx(a)+dx,gy(b)+dy,sc,B[k])+et(gx(a)+dx,gy(b)+dy+36,ad);
 s+=[[7,8],[9,8],[11,8],[3,6],[1,6],[11,3],[7,4],[7,3]].map((q,i)=>i>6?'':nk(...q)).join('')+nk(5,8);
 s+=yr('otogar','Otogar',7,8,0,96,.92)+yr('hamam','Hamam',9,8,0,-66,.88)+yr('gol','Göl',11,8,12,-66,.88)+yr('magara','Mağara',1,6,22,100,.82)+yr('kopru','Eski Köprü',3,6,14,-66,.95)+yr('kale','Kale',11,3,0,-66,1)+yr('okul','Okul',7,4,94,32,.88)+yr('market','Market',5,8,0,-66,.85);
 return[W,H,s]};
const T29=()=>{const W=1000,H=790;let s=zemin(W,H);s+=yolc('M165,205H835M165,455H835M165,205V690H650M500,205V690M835,205V455','#E3C590',26);
 s+=yer('selale','Şelale',165,190,1.2)+yer('kale','Kale',500,190,1.25)+yer('okul','Okul',835,190,1.2)+yer('hamam','Hamam',165,450,1.15)+yer('market','Market',500,450,1.15)+yer('magara','Mağara',835,450,1.2)+yer('gol','Göl',350,700,1.35)+yer('cesme','Çeşme',650,700,1.2);
 return[W,H,s+agac(60,680,.9)+agac(110,740,.75)+agac(840,700,1)+agac(920,740,.8)+agac(670,340,.8)+agac(330,340,.75)]};
const ok=(a)=>`<g transform="rotate(${a})">`+D('M-9,44V-10H-30L0,-46L30,-10H9V44Z','#fff',0)+'</g>';
const T36=()=>{let s=R(0,0,980,680,'#DCEFF9',0,0)+D('M0,370Q240,310 490,345T980,340V680H0Z','#CFE6B8',3)+agac(165,396,1)+agac(815,392,1.05)+agac(330,385,.75)+agac(660,388,.75);
 const y='#7B838B';s+=D('M330,680C360,560 330,510 0,480V400C290,420 420,440 452,470L468,350H512L528,470C560,440 690,420 980,400V480C650,510 620,560 650,680Z',y,4)+ln('M490,660V610M490,570V526M490,486V452M490,420V392',7,'#fff')+ln('M410,520Q350,470 250,456M200,450L130,444M570,520Q630,470 730,456M780,450L850,444',6,'#fff');
 const tb=(x,f,ic,a,k=1.15)=>[x-92,x+92].map(q=>R(q-6,220,12,q==0?0:[170,130,170][x<300?0:x<600?1:2],'#A9AFB5',2,2.5)).join('')+R(x-138,40,276,186,'#fff',14,4)+R(x-130,48,260,170,f,9,0)+G(x-50,133,k,ic)+G(x+76,133,1,ok(a));
 return[980,680,s+tb(165,'#0B57A4',P.yatak(),-90)+tb(490,'#0B57A4',P.pompa('#fff').replace(/fill="#fff" *\/>/,m=>m).replace('width="28" height="24" rx="2" fill="#fff"','width="28" height="24" rx="2" fill="#0B57A4"'),0)+tb(815,'#7A4B2A',P.kale(),90)+R(2,2,976,676,'none',0,4)]};
const T47=()=>{const W=960,H=700;let s=zemin(W,H)+ln('M185,560H480V330H800',37,K)+ln('M185,560H480V330H800',30,'#F1E6CB')+ln('M150,560V300',37,K)+ln('M150,545V300',30,'#A9AFB5')+ln('M150,560H480V330H800',37,K)+ln('M150,560H480V330H800',30,'#F7F2E2')+ln('M165,560H480V330H800',10,'#1F6FC4').replace('/>',' stroke-dasharray="26 22"/>');
 s+=yer('kale','Kale',165,235,1.45)+yer('durak','Durak',150,592,1.1)+yer('market','Market',370,500,1.05)+yer('cesme','Çeşme',590,268,1.2)+yer('gol','Göl',800,290,1.55);
 return[W,H,s+agac(640,520,1.1)+agac(740,600,1.2)+agac(860,520,1)+agac(400,190,.85)+agac(290,420,.7)+agac(560,640,.8)]};
await uret('HB.2.4.1',{O11:O11(),T29:T29(),T36:T36(),T47:T47()});
});
