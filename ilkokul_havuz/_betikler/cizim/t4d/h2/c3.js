const g=require('./og.js');const{K,C,pat,R,O,E,D,G,T,poly,yildiz,yuz,kafa,TIP,S,agac,ev,uret,basla,ln,P,LV,lev,dir,dlev,N,B,spiral,F}=g;
const cocuk=()=>LV.uyari(P.cocuk2()),tren=()=>LV.uyari(P.tren()),inek=()=>LV.uyari(P.inek()),isci=()=>LV.uyari(P.isci()),isik=()=>LV.uyari(P.isik()),bisY=()=>LV.yasak(P.bis()),yayaY=()=>LV.yasak(P.yaya()),bisM=()=>LV.mecbur(P.bis('#fff')),ilk=()=>LV.panel(P.arti());
const kart=(x,y,w,h,s,r,f='#fff',dy=0)=>R(x,y,w,h,f,16,4)+lev(x+w/2,y+h/2+dy,r,s);
// üçgenin görsel ortası için 12 birim aşağı
const u=1;
const sira=(l,o={})=>{const n=l.length,w=o.w||300,W=w*n;return[W,o.H||340,l.map((s,i)=>lev(w*(i+.5),(o.y||145)+(o.uc&&o.uc.includes(i)?o.r*.2:0),o.r||112,s)+(o.ad?T(w*(i+.5),o.H-22,o.ad(i+1),32):'')).join('')]};
const cim=(W,y,H)=>D(`M0,${y}H${W}V${H}H0Z`,'#CFE6B8',0)+ln(`M0,${y}H${W}`,3);
const defter=(W,H,ic)=>R(12,30,W-24,H-42,'#FFFDF4',12,4)+[...Array(Math.floor((H-120)/44))].map((_,i)=>ln(`M16,${96+i*44}H${W-16}`,1.6,'#BFD6E6')).join('')+spiral(30,14,W-60,16)+ic;
const otla=(x,y)=>ln(`M${x-8},${y}l-3,-14M${x},${y}v-18M${x+8},${y}l3,-14`,3.5,'#5C9A4F');
const agz=(x,y,w,h,ad,ic,pic)=>D(`M${x},${y}L${x+w},${y}L${x+w-22},${y+46}H${x+22}Z`,'#A8733F',4)+ic+D(`M${x},${y}H${x+w}V${y+h}H${x}Z`,'none',0)+D(`M${x},${y+70}H${x+w}V${y+h}H${x}Z`,'#DDB27A',4)+D(`M${x},${y}L${x-26},${y+30}L${x-26},${y+96}L${x},${y+70}ZM${x+w},${y}L${x+w+26},${y+30}L${x+w+26},${y+96}L${x+w},${y+70}Z`,'#CF9F63',4)+T(x+w/2,y+h+42,ad,32);
const yaprak=(x,y,a,f,k=1)=>`<g transform="translate(${x},${y}) rotate(${a}) scale(${k})">`+D('M0,14L-4,2L-16,4L-10,-4L-14,-14L-4,-10L0,-20L4,-10L14,-14L10,-4L16,4L4,2Z',f,2)+ln('M0,14V20',2.5)+'</g>';
basla(async()=>{const A={};
A.O01=[900,690,[tren(),bisY(),ilk(),yayaY(),inek(),bisM()].map((s,i)=>{const x=20+(i%3)*294,y=20+(i/3|0)*335;return kart(x,y,272,258,s,102,['#F4F8FB','#FFFBEF'][i/3|0],(i==0||i==4)?20:0)+T(x+136,y+306,i+1,38)}).join('')];
A.O05=[800,440,defter(800,440,lev(215,210,122,cocuk())+lev(585,190,112,LV.yayag())+T(215,380,'1. levha',34)+T(585,380,'2. levha',34))];
A.O08=[960,460,defter(960,460,[cocuk(),bisM(),ilk()].map((s,i)=>T(170+i*310,92,i+1,38)+lev(170+i*310,i?224:240,104,s)+T(170+i*310,400,['Okul geçidi','Bisiklet giremez','İlk yardım'][i],33,'middle','#2F4F9E',400).replace('<text','<text font-style="italic"')).join(''))];
A.O12=sira([LV.uyari(),LV.yasak(),LV.kare()],{H:330,r:115,y:140,uc:[0],ad:i=>i+'. levha'});
A.T04=[930,410,[LV.yayag(),LV.uyari(P.yaya()),yayaY()].map((s,i)=>{const x=20+i*305;return R(x,20,280,310,'#fff',4,3.5)+D(`M${x+280},290V330H${x+240}Z`,'#DDE3E8',3)+['#EE8F3F','#6BAF5B','#9A78BE'].map((c,j)=>j==i?R(x+100,10,80,24,c,2,2.5):'').join('')+lev(x+140,170+(i==1?20:0),105,s)+T(x+140,388,`${i+1}. çizim`,32)}).join('')];
A.T09=[930,480,cim(930,400,412)+[ilk(),LV.panel(P.catal()),LV.panel(P.pompa())].map((s,i)=>dlev(155+i*310,140,112,400,s)+otla(195+i*310,400)+T(155+i*310,458,`${i+1}. levha`,32)).join('')];
const kc=(x,y,s,r=62)=>R(x-74,y-74,148,170,'#fff',8,3.5)+lev(x,y+8,r,s);
A.T12=[1160,420,agz(50,150,470,180,'1. kutu',kc(128,110,cocuk())+kc(285,110,tren())+kc(442,110,isik()))+agz(600,150,320,180,'2. kutu',kc(680,110,bisY())+kc(840,110,yayaY()))+R(985,90,150,190,'#fff',8,4)+lev(1060,195,62,inek())+T(1060,372,'Kalan kart',29)];
A.T23=[760,480,cim(760,430,480)+dlev(200,170,140,430,bisM())+dlev(560,170,140,430,bisY())+otla(250,430)+otla(515,430)];
// T24
const kald=(x,w)=>R(x,300,w,34,'#C9CDD1',0,3)+[...Array(5)].map((_,i)=>ln(`M${x+w*(i+1)/6},300V334`,2.5)).join('');
A.T24=[1000,560,[0,1,2].map(i=>{const x=12+i*330,w=316;let s=R(x,20,w,470,'#DCEFF9',0,0)+D(`M${x},300V200Q${x+w/2},170 ${x+w},200V300Z`,'#CFE6B8',2.5)+kald(x,w)+R(x,334,w,156,'#7B838B',0,3);
 if(i==0)s+=ln(`M${x+14},470H${x+w-14}`,6,'#fff').replace('/>',' stroke-dasharray="44 26"/>')+agac(x+66,296,1)+dlev(x+205,110,72,304,LV.park());
 if(i==1)s+=[0,1,2,3].map(j=>ln(`M${x+22+j*90},340V462`,7,'#fff')).join('')+ln(`M${x+22},340H${x+292}`,7,'#fff')+dlev(x+110,110,72,304,LV.P())+agac(x+262,296,.95,'#8CBF5A');
 if(i==2)s+=[0,1,2,3,4,5].map(j=>R(x+30+j*46,342,26,140,'#fff',0,0)).join('')+agac(x+60,290,.8)+agac(x+250,292,1.05,'#8CBF5A');
 return s+R(x,20,w,470,'none',8,4)+T(x+w/2,540,`${i+1}. yer`,34)}).join('')];
// T33
A.T33=(()=>{let s=R(0,0,960,660,'#DCEFF9',0,0)+D('M0,190Q480,130 960,190V260H0Z','#CFE6B8',2.5)+G(480,250,1.35,B.kutup)+agac(120,250,1.35,'#E0A03A')+agac(840,250,1.35,'#D9713A')+agac(250,246,.9,'#C98F3A')+R(-5,248,970,24,'#C9CDD1',0,3)+R(-5,272,970,150,'#7B838B',0,3);
 let r=7;const rn=()=>(r=(r*16807)%2147483647)/2147483647;const cl=['#E0A03A','#D9713A','#C2512F','#E8C24A','#A8733F'];
 for(let y=274;y<408;y+=17)for(let x=-6;x<970;x+=23)s+=yaprak(x+rn()*14,y+rn()*10,rn()*360,cl[rn()*5|0],.95+rn()*.35);
 s+=R(-5,412,970,218,'#D9DDE0',0,3.5)+[1,2,3,4,5].map(i=>ln(`M${i*192},412V630`,2,'#9aa2a8')).join('');
 [bisM(),LV.girme(),LV.yayag()].forEach((q,i)=>{const x=160+i*320;s+=dlev(x,500,74,612,q)+E(x,612,20,6,'#9aa2a8',2.5)+T(x,676,i+1,36)});return[960,694,s.replace("height=\"660\"","height=\"630\"")]})();
A.T34=sira([cocuk(),yayaY(),bisM()],{H:340,r:115,y:140,uc:[0],ad:i=>i+'. levha'});
A.T39=(()=>{let s=R(0,0,700,800,'#DCEFF9',0,0)+D('M0,590V440Q350,390 700,440V590Z','#CFE6B8',2.5)+ev(120,590,170,190,pat('tugla',C.kir,'#8E1F1B',20),{duv:'#FBF3DF'})+ev(565,590,190,160,pat('dik',C.mav,'#2F5F9E',18),{duv:'#FCE3B8'})+agac(262,590,1.15)+agac(450,590,.95)+R(-5,586,710,120,'#D9DDE0',0,3.5)+[1,2,3].map(i=>ln(`M${i*175},588V704`,2,'#9aa2a8')).join('')+R(-5,706,710,100,'#7B838B',0,3)+ln('M20,756H690',6,'#fff').replace('/>',' stroke-dasharray="50 30"/>');
 return[700,800,s+R(341,50,18,600,'#A9AFB5',3,3)+E(350,650,24,7,'#9aa2a8',3)+lev(350,158,118,cocuk())+lev(350,340,100,bisY())+R(2,2,696,796,'none',0,4)]})();
A.T40=(()=>{let s=R(0,0,960,760,'#CDEBF8',0,0)+R(0,120,960,120,C.mav,0,3)+ln('M60,160q12,-9 24,0t24,0M330,200q12,-9 24,0t24,0M600,155q12,-9 24,0t24,0M820,205q12,-9 24,0t24,0',4,'#fff')+D('M700,118h70l-14,20h-42ZM735,118v-62l32,50h-32','#fff',3)+O(110,60,34,C.sar)+D('M0,240H960V760H0Z','#F2DC9B',3);
 const yol=(a,b,c,d,f)=>D(`M${a},244L${b},244L${d},600L${c},600Z`,f,4);
 s+=yol(200,270,70,250,'#B9BEC4')+yol(445,515,390,570,'#C9A9A0')+yol(690,760,710,890,'#D9CDB4')+R(0,600,960,160,'#9AA2A8',0,3.5);
 [[160,bisY()],[480,bisM()],[800,LV.mecbur(P.yetcoc())]].forEach(([x,q],i)=>{const lx=[298,612,896][i];s+=dlev(lx,330,58,590,q)+E(lx,592,16,5,'#8d97a3',2.5)+R([160,480,800][i]-68,520,136,50,'#fff',10,3)+T([160,480,800][i],556,`${i+1}. yol`,32)});
 // kız ve bisiklet arkadan
 const gx=345;s+=G(gx,735,.98,E(0,-4,9,46,'#333',3)+E(0,-4,3,38,'#777',0)+ln('M0,-52V-92',8,C.kir)+D('M-26,-92Q0,-104 26,-92Q22,-80 0,-80Q-22,-80 -26,-92Z','#333')+ln('M-46,-118V-108M46,-118V-108M-46,-118H46',7,'#555')+D('M-19,-92L-22,-28H-8L-4,-86ZM19,-92L22,-28H8L4,-86Z','#3F5F8F')+E(-16,-24,12,7,'#fff')+E(16,-24,12,7,'#fff')+D('M-26,-164Q0,-176 26,-164L30,-92Q0,-80 -30,-92Z',C.mor)+ln('M-24,-156L-44,-120M24,-156L44,-120',13,K)+ln('M-24,-156L-44,-120M24,-156L44,-120',8,C.ten)+R(-7,-180,14,16,C.ten,0,2.5)+O(0,-200,26,'#3f2a1e')+D('M-10,-186Q-14,-160 -4,-146Q8,-160 10,-186Z','#3f2a1e',2.5)+D('M-32,-200C-34,-246 34,-246 32,-200Q0,-190 -32,-200Z',C.sar)+E(-13,-220,4,12,'#7a5d10',0)+E(0,-223,4,13,'#7a5d10',0)+E(13,-220,4,12,'#7a5d10',0));
 return[960,760,s+R(2,2,956,756,'none',0,4)]})();
A.T41=[980,340,[bisY(),ilk(),yayaY(),cocuk()].map((s,i)=>kart(16+i*241,20,224,240,s,92,'#FFF7E6',i==3?18:0)+T(128+i*241,316,i+1,38)).join('')];
A.T45=sira([isci(),cocuk(),inek()],{H:340,r:120,y:140,uc:[0,1,2],ad:i=>i+'. levha'});
await uret('HB.2.2.3',A);
const Z={};
const tel=(x,n,ad,f)=>R(x-125,20,250,420,f,34,5)+R(x-104,52,208,330,'#F5F8FA',8,3)+R(x-28,34,56,9,'#fff',4,0)+O(x,411,15,'#fff',2.5)+R(x-90,68,180,82,'#fff',10,3)+T(x,130,n,60)+[...Array(12)].map((_,i)=>O(x-58+58*(i%3),190+50*(i/3|0),19,'#DCE8F2',2.5)).join('')+T(x,492,ad,34);
Z.T15=[940,515,tel(160,'121','Ayşe',C.mor)+tel(470,'112','Kerem',C.tur)+tel(780,'211','Mert',C.yes)];
Z.O11=[900,680,R(16,16,868,648,'#FFFDF4',10,4)+[['“112, buyurun. Ne oldu?”',0],['“Apartmanın bodrumundan',1,'duman çıkıyor.”'],['“Neredesiniz?”',0],['',1]].map(([t,k,t2],i)=>{const y=100+i*150;const x=k?160:170,w=k?560:540;const px=k?808:92;
 return (k?yuz(px,y-8,52,F.can):O(px,y-8,52,'#DCE8F2',3)+G(px,y-8,.78,N.kulak))+T(px,y+76,k?'Can':'Görevli',27)+D(k?`M${x+w-4},${y-22}L${x+w+26},${y-6}L${x+w-4},${y+10}`:`M${x+4},${y-22}L${x-22},${y-6}L${x+4},${y+10}`,k?'#FCEBC4':'#E8F1FA',3)+R(x,y-58,w,108,k?'#FCEBC4':'#E8F1FA',18,3)+R(k?x+w-20:x+2,y-20,18,28,k?'#FCEBC4':'#E8F1FA',0,0)+(t2?T(x+28,y-14,t,31,'start','#222',400)+T(x+28,y+28,t2,31,'start','#222',400):T(x+28,y+8,t,31,'start','#222',400))}).join('')];
Z.T35=(()=>{let s=R(0,0,980,640,'#DCEFF9',0,0)+D('M0,462V330Q490,290 980,330V462Z','#CFE6B8',2.5);
 // sarı ev
 const kapi=(x,n)=>R(x,300,92,160,C.kah,4,4)+O(x+78,388,6,C.sar,2)+R(x+18,322,56,50,'#1F5FA8',6,3)+T(x+46,360,n,36,'middle','#fff');
 s+=R(30,170,370,290,'#F8D65A',0,4)+D('M4,170L215,50L426,170Z',pat('tugla',C.kir,'#8E1F1B',22),4)+kapi(290,8);
 s+=`<clipPath id="pw"><rect x="56" y="220" width="210" height="150"/></clipPath>`+R(56,220,210,150,'#FFF4D6',0,0)+'<g clip-path="url(#pw)">';
 const bas=(x,y,k,o)=>{const[a,b]=kafa(o);return G(x,y,k,a+E(0,104,74,52,o.giysi)+b)};
 s+=bas(210,290,.62,{stil:'topuz',sac:'#EDEDED',gozluk:1,giysi:C.mor})+bas(118,300,.72,{stil:'at',sac:C.kes,giysi:C.kir,toka:C.sar})+ln('M160,382L158,340',17,K)+ln('M160,382L158,340',12,C.kir)+R(145,288,15,46,'#333',4,2.5)+O(155,326,10,C.ten,2.5)+'</g>'+R(56,220,210,150,'none',0,6)+R(48,370,226,14,'#fff',2,3);
 // beyaz ev
 s+=R(640,200,310,260,'#fff',0,4)+D('M616,200L795,96L974,200Z',pat('dik',C.mav,'#2F5F9E',20),4)+kapi(664,3)+R(790,256,130,110,'#BFE3F5',0,5)+ln('M855,256V366M790,311H920',4)+R(782,366,146,12,'#E3E6E9',2,3);
 s+=R(-5,460,420,44,'#C9CDD1',0,3)+R(625,460,360,44,'#C9CDD1',0,3)+D('M415,460H625L700,640H340Z','#7B838B',3)+R(-5,504,350,140,'#CFE6B8',0,0)+D('M0,504H396L340,640H0Z','#CFE6B8',3)+D('M980,504H644L700,640H980Z','#CFE6B8',3)+ln('M520,474V500M520,526V558M520,586V628',8,'#fff');
 s+=R(392,232,12,248,'#A9AFB5',2,3)+E(398,480,17,5,'#8d97a3',2.5)+R(384,196,232,62,'#1F5FA8',8,4)+R(390,202,220,50,'none',5,2.5,'').replace(K,'#fff')+T(500,239,'Lale Sokak',32,'middle','#fff');
 return[980,640,s+R(2,2,976,636,'none',0,4)]})();
Z.T41=[930,480,cim(930,400,412)+[LV.P(),LV.kare(P.otobus(),1.3),LV.toplan()].map((s,i)=>dlev(155+i*310,140,112,400,s)+otla(115+i*310,400)+T(155+i*310,458,`${i+1}. levha`,32)).join('')];
await uret('HB.2.2.4',Z);
});
