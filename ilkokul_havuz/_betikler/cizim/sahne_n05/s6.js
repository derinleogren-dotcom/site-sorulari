const c=require('./c.js');const{A,Q,K,D,R,E,O,G,T,ln,rot,mir,koy,clip,S,rr,el,RS,ES,limb,scal,kisi,parcalar,nokta,bebek,go,C,k,p,n,Y,yt,dede,nine,all,pan,r3,r2,kay,ses,J,H,o18:{N:N18},o6:{N:N6},n3,N1,o11,H2,p2,h10}=c;const P=p2.P||p2;const YY=c.y7.Y,tas=YY.tas;
const L={};
const cg=['#EE8F3F','#4F8FCB','#F5C842','#D94B45','#5AA6A6','#9A78BE'],cs=['kivir','orgu','dik','kut','kisa','at'],csa=['#46342A','#7B4B2C','#A8733F','#221c1a','#221c1a','#5B3A26'];
const og=(i,o)=>kisi({stil:cs[i%6],sac:csa[i%6],giysi:cg[i%6],altR:J,canta:cg[(i+2)%6],...o});c.og=og;
const sutun=(x,y,h,w=34,kirik=1,f='#D8CDB6')=>go(x,y,w*.9,6)+RS(x-w*.75,y-14,w*1.5,14,koy(f,.92),2)+S(`M${x-w/2},${y-14}V${y-h}`+(kirik?`l${w*.25},-12l${w*.22},10l${w*.25},-16l${w*.28},14`:`h${w}`)+`V${y-14}Z`,f,-7,0)+ln([.25,.5,.75].map(a=>`M${x-w/2+w*a},${y-18}V${y-h+14}`).join(''),2,koy(f,.72))+(kirik?'':RS(x-w*.7,y-h-16,w*1.4,18,f,3));c.sutun=sutun;
L['HB.2.4.1_O01_y']=()=>{const w=1000,h=640,f='#D6C9AC';let q=R(0,0,w,h,'#BFE5F7',0,0)+A.bulut(150,60,.9)+A.bulut(860,80,.7)+D('M-5,330C120,120 300,60 500,60S880,120 1005,330V645H-5Z','#9BC777')+A.agac(60,330,.8)+A.cam(945,330,.9);
 const cx=500,cy=505,ry=(i)=>64+i*46,rx=(i)=>200+i*50;const r=A.rast(11);
 const ark=(a,b)=>`M${cx-a},${cy}A${a},${b} 0 0 1 ${cx+a},${cy}`;
 for(let i=8;i>=1;i--){const a=rx(i),b=ry(i),a0=a-50,b0=b-46;
  q+=D(ark(a,b)+`L${cx+a},${cy+14}H${cx-a}Z`,koy(f,.86))+D(ark(a-5,b-20)+`L${cx+a-5},${cy+14}H${cx-a+5}Z`,f,2);
  for(let j=0;j<10+i;j++){const t=Math.PI*(j+.5)/(10+i),u=Math.cos(t),v=Math.sin(t);if(cy-(b-14)*v>cy-6)continue;q+=ln(`M${cx+(a-3)*u},${cy-(b-4)*v}L${cx+(a-6)*u},${cy-(b-20)*v}`,1.6,'#8f8268')}
  for(let j=0;j<2;j++){const t=.3+r()*2.5,u=Math.cos(t),v=Math.sin(t);q+=G(cx+(a-14)*u,cy-(b-26)*v,.8,ln('M-6,-9L0,0L0,-13M0,0L7,-9',2.6,'#5E9A47'))}
  if(i%2){const t=.6+r()*2,u=Math.cos(t),v=Math.sin(t);q+=ln(`M${cx+(a-4)*u},${cy-(b-6)*v}l6,8l-6,7l8,8`,2,'#6e6350')}}
 q+=R(-5,cy,w+10,h,'#CDBE97',0,2.2)+E(cx,cy+34,250,72,'#E8DDC0')+E(cx,cy+34,214,58,'none',1.8);
 // merdiven yolu
 for(let i=0;i<8;i++){const y=cy-ry(i)+6-6;q+=R(cx-22+i*0,cy-ry(i+1)+4,44,23,koy(f,1.06),0,2)+R(cx-22,cy-ry(i+1)+27,44,22,koy(f,.92),0,2)}
 // çocuklar: 1. ve 2. basamak
 const ot=(i,t,s)=>{const a=rx(i)-24,b=ry(i)-22,x=cx+a*Math.cos(t),y=cy-b*Math.sin(t);return[x,y+34*s/.44]};
 [[3,2.28,0],[3,1.93,1],[3,1.2,2],[3,.86,3],[2,2.72,4],[2,.42,5]].forEach(([i,t,j])=>{const[x,y]=ot(i,t,.46);q+=og(j,{x,y,s:.46,durus:'otur',otur:80,golge:false,yuz:j%2?'mutlu':'guler',bakis:[430,440]})});
 q+=sutun(120,600,150,46)+sutun(214,616,92,46)+sutun(880,600,130,46)+rot(90,S('M-22,-60H22V60H-22Z','#D8CDB6',-7,0)+ln('M-11,-60V60M0,-60V60M11,-60V60',2,'#A99C80'),760,606);
 q+=yt({x:440,y:596,s:.62,stil:'topuz',sac:'#5B3A26',giysi:'#D9728A',alt:'etek',altR:'#46558A',yuz:'konus',don:.35,ly:-.5,sag:{hedef:[560,360],el:'acik',aci:-140}});
 return[w,h,q]};
L['HB.2.4.1_O03_y']=()=>{const w=1000,h=620;let q=A.duvar(w,h,410,'#E9E1D2','#A87B52',{desen:'badana'})+R(0,0,w,26,'#C9B99A',0,2.4)+[170,410,650].map(x=>D(`M${x},26L${x-90},360H${x+90}Z`,'#F6F0DF',0)+RS(x-16,20,32,18,'#5B6670',3)).join('');
 // vitrin
 q+=go(410,574,370,14)+RS(60,440,700,130,'#8A5A34',3)+R(84,462,652,86,koy('#8A5A34',.88),2,2)+RS(52,428,716,18,'#A8733F',3)+RS(74,120,672,308,'#EEF5F7',2,0,0)+D('M74,428L104,390H716L746,428Z','#A33E46')+ln('M104,390V120M716,390V120',2,'#A9B8BE');
 // gaz lambası
 const lam=G(200,408,1.62,S('M-34,0L-26,-14H26L34,0Z','#B8862B',-3,-1)+S('M-8,-14V-26C-30,-28 -34,-52 -18,-58H18C34,-52 30,-28 8,-26V-14Z','#D9A83A',-4,-2)+RS(-15,-68,30,11,'#8A6A2A',3)+RS(17,-66,14,5,'#8A6A2A',2)+O(33,-63,5,'#8A6A2A',2)+D('M-13,-68C-27,-92 -20,-108 -11,-122V-146H11V-122C20,-108 27,-92 13,-68Z','#DDF1FA')+D('M0,-74C-9,-82 -4,-92 0,-102C5,-92 9,-82 0,-74Z','#F2913A',1.8)+ln('M-12,-86q-4,-10 0,-18',2.6,'#fff'));
 // bakır ibrik
 const ib=G(414,408,1.6,S('M-26,0L-20,-10H20L26,0Z','#A9602C',-3,-1)+S('M-36,-46C-38,-22 -26,-10 -14,-10H14C26,-10 38,-22 36,-46C34,-70 14,-76 10,-92H-10C-14,-76 -34,-70 -36,-46Z','#C97A3A',-7,-4)+D('M-33,-40C-52,-42 -58,-70 -66,-104L-78,-110L-60,-116C-52,-92 -48,-68 -30,-62Z','#C97A3A')+RS(-13,-104,26,13,'#A9602C',3)+S('M-13,-104C-11,-118 11,-118 13,-104Z','#C97A3A',-2,-1)+O(0,-119,4,'#D9A83A',1.8)+ln('M12,-98C46,-104 58,-66 34,-40',9)+ln('M12,-98C46,-104 58,-66 34,-40',4.4,'#A9602C')+ln('M-35,-52Q0,-40 35,-52M-34,-34Q0,-22 34,-34M-30,-43l6,6l6,-5l6,6l6,-5l6,6l6,-5l6,6l6,-5l6,6l6,-5',1.8,'#7d4119'));
 // tahta beşik
 const be=G(630,408,1.5,ln('M-58,-4Q0,18 58,-4',8)+ln('M-58,-4Q0,18 58,-4',3.6,'#7B4B2C')+ln('M-46,-4V-20M46,-4V-20',7)+S('M-62,-62H62L52,-16H-52Z','#B9793F',-5,-3)+S('M-72,-108Q-60,-122 -50,-108L-44,-16H-58Z','#A5672F',-3,-2)+S('M72,-92Q60,-106 50,-92L44,-16H58Z','#A5672F',-3,-2)+[-30,0,30].map(x=>O(x,-39,9,'#D9A265',2)+[0,60,120].map(a=>rot(a,ln('M-7,0H7',1.6,'#7B4B2C'),x,-39)).join('')).join('')+S('M-46,-62C-40,-78 40,-78 46,-62Z','#F1E3C2',-3,-2));
 q+=lam+ib+be+ln('M96,250l70,-96M112,290l110,-150M640,180l36,-44',4,'#fff')+D('M74,120H746V428H74Z','none')+RS(64,108,692,16,'#A8733F',3);
 q+=k('yusuf',{x:878,y:596,s:.98,govde:'yan',yon:-1,yuz:'mutlu',don:-.7,bakis:[420,340],kollar:'arkada'});
 return[w,h,q]};
L['HB.2.4.1_O05_y']=()=>{const w=1060,h=660;let q=YY.selale(w,h,{cx:410,fw:110,ty:130,py:440,cat:30,s:2,ag:[[.05,.85],[.14,.7],[.55,.7],[.66,.9],[.9,.8]],arka:A.bulut(180,50,.7),kaya:[[250,474,1.3],[560,476,1.4],[620,490,.9]],on:''});
 q+=D(`M-5,560C200,530 420,560 640,540S920,520 1065,530V665H-5Z`,'#8CC46C',2.4)+A.cim(w,560,h,16,'#8CC46C',4)+A.agac(1010,470,1.5);
 // ahşap korkuluk
 q+=[650,770,890,1010].map(x=>RS(x-8,430,16,130,'#A9713A',3)).join('')+RS(620,452,450,14,'#B97F48',4)+RS(620,502,450,14,'#B97F48',4);
 q+=[[90,1],[210,4],[326,3]].map(([x,j])=>og(j,{x,y:640,s:.64,govde:'yan',yon:1,yuz:'mutlu',don:.6,bakis:[760,360]})).join('');
 q+=k('ece',{x:760,y:636,s:.86,yuz:'konus',don:-.3,kep:'#F5C842',sol:{isaret:[470,330]}});
 q+=D('M838,236C780,60 1050,40 1046,150C1050,236 930,262 870,240Q840,292 806,322Q826,276 838,236Z','#fff',3);
 return[w,h,q]};
const sise=(x,y,a,s=1)=>rot(a,P.pet(1),x,y,s);
L['HB.2.4.1_O07_y']=()=>{const w=1060,h=640;let q=R(0,0,w,h,'#BFE5F7',0,0)+A.gunes(960,70,32)+A.bulut(300,60,.9)+R(-5,150,w+10,140,'#5BA7D6',0,2.4)+ln('M60,190q14,-8 28,0t28,0M260,176q14,-8 28,0t28,0M520,200q14,-8 28,0t28,0M760,180q14,-8 28,0t28,0M900,214q14,-8 28,0t28,0M400,226q14,-8 28,0t28,0',2.6,'#CDEBFA')+S('M-5,262Q90,236 180,260T370,258T560,262T750,256T940,262T1065,256V645H-5Z','#F2DDA4',0,10,2.6,'#fff');
 // kaplumbağa izi
 for(let i=0;i<11;i++){const t=i/10,x=640-t*140,y=276+t*196,s=.6+t*.5;q+=[-1,1].map(j=>G(x+j*22*s,y,s,ln(j<0?'M8,-6Q-2,-6 -10,4':'M-8,-6Q2,-6 10,4',4,'#C9AC6B'))).join('')}q+=ln('M640,276Q580,380 502,470',2.4,'#C9AC6B');
 // yuva + ahşap kafes
 q+=E(470,522,86,26,'#DCC07F')+[[450,518],[470,512],[490,518],[462,526],[482,526]].map(([x,y])=>ES(x,y,11,10,'#fff',-2,-2,2)).join('')+D('M396,520L426,470H516L546,520','none',9)+D('M396,520L426,470H516L546,520','none',4.6,'#B97F48')+ln('M396,520H546M396,520V544M546,520V544M456,470L446,520M486,470L496,520',8)+ln('M396,520H546M396,520V544M546,520V544M456,470L446,520M486,470L496,520',4,'#B97F48');
 // kazan çocuk
 const kr=rot(-58,ln('M0,8V-46',8)+ln('M0,8V-46',4,'#D94B45')+S('M-15,6H15V28Q0,46 -15,28Z','#D94B45',-3,-2)+ln('M-9,-48H9',8)+ln('M-9,-48H9',4,'#D94B45'),0,0);
 q+=kisi({x:680,y:588,s:.8,durus:'diz',yon:-1,stil:'dik',sac:'#A8733F',giysi:'#fff',kol:'kisa',alt:'sort',altR:'#5FA552',ayakTip:'ciplak',yuz:'guler',bakis:[560,540],eg:18,yakin:{hedef:[606,500],el:'tut',nesne:G(-8,10,1,rot(116,ln('M0,8V-46',8)+ln('M0,8V-46',4,'#D94B45')+S('M-15,6H15V28Q0,46 -15,28Z','#D94B45',-3,-2),0,0))}})+S('M590,570Q604,546 622,562Q636,552 640,572Z','#DCC07F',-3,-3);
 // şişe atan kız
 q+=kisi({x:800,y:560,s:.76,stil:'kuyruk',sac:'#5B3A26',giysi:'#3E7FC0',kol:'kolsuz',alt:'sort',altR:'#3E7FC0',ayakTip:'ciplak',yuz:'normal',don:.5,bakis:[930,480],sag:{hedef:[876,366],el:'acik',aci:-80}})+sise(916,462,50,.9)+ln('M882,386Q904,406 910,430',2.6,'#8A939B')+sise(960,590,96,.9);
 // resim yapan
 q+=kisi({x:990,y:352,s:.46,durus:'bagdas',stil:'kisa',giysi:'#F5C842',altR:J,yuz:'mutlu',ly:.6,sol:{hedef:[970,312],el:'kavra'},sag:{hedef:[1006,308],el:'tut',nesne:ln('M4,-12L-6,10',5)+ln('M4,-12L-6,10',2.4,'#D94B45')}})+rot(0,D('M960,326L970,306H1012L1022,326Z','#fff',2)+ln('M978,318q8,-8 14,-2t12,-4',1.8,'#4F8FCB'));
 q+=k('ayse',{x:150,y:612,s:.96,yuz:'korkmus',don:.7,bakis:[560,480],hirka:'#fff',sag:{yer:[24,60],el:'normal',aci:150,dirsek:'asagi'}});
 return[w,h,q]};
L['HB.2.4.1_O08_y']=()=>{const gol=(w,h,ak)=>{let q=R(0,0,w,h,ak?'#F7B36B':'#CDEBFA',0,0)+(ak?O(w*.72,120,30,'#FBD24A')+R(0,0,w,60,'#F29B5A',0,0):A.gunes(70,64,24)+A.bulut(w*.7,56,.7));q+=D(`M-5,150Q80,70 190,130T380,110T${w+5},140V220H-5Z`,ak?'#9A8A6A':'#86B774',2.4)+R(-5,180,w+10,130,ak?'#D99A6E':'#7DBFE3',0,2.4)+ln('M60,214h40M200,204h50M360,220h44M120,248h50M300,256h40',2.6,ak?'#F6CFA0':'#CDEBFA')+S(`M-5,300Q120,280 260,296T${w+5},288V${h+5}H-5Z`,ak?'#C9A86E':'#D9C48C',0,8,2.4);
   return q+[[24,300],[54,306],[w-30,298],[w-62,306]].map(([x,y])=>G(x,y,1.1,YY.saz(0,0,1))).join('')};
 const po=(x,y,s=1,f='#3E7FA8')=>G(x,y,s,go(0,0,34)+S('M-32,-4C-42,-40 -22,-58 -8,-66H8C22,-58 42,-40 32,-4Q0,6 -32,-4Z',f)+S('M-8,-66L-18,-84L0,-76L18,-84L8,-66Z',f,-2,-1)+ln('M-14,-50q-8,20 -4,38M10,-54q10,20 6,40',2,koy(f,.65)));
 return pan(1080,580,[(w,h)=>{let q=gol(w,h,0);const s=(x,y,a,z=.72)=>sise(x,y,a,z),tn=(x,y,a)=>rot(a,P.teneke(1),x,y,.8);
   q+=s(110,226,80)+s(250,240,100)+s(350,232,70)+N18.poset(180,262,.5)+N18.poset(420,250,.5)+D('M60,262h120','none',0);
   q+=s(56,324,84)+tn(116,330,70)+s(196,326,104)+N18.poset(262,346,.62)+tn(322,328,100)+s(376,326,76)+s(470,330,100)+tn(418,340,20)+N18.poset(158,346,.55)+tn(110,h-22,80)+s(214,h-16,96)+tn(420,h-20,100);
   return q+[56,160,264,368,472].map((x,i)=>og(i,{x,y:h-30-(i%2)*12,s:.42,canta:null,eldiven:'#F5C842',yuz:['saskin','uzgun','normal','uzgun','saskin'][i],ly:0,sag:{yer:[22,104],el:'tut',nesneUst:G(0,2,.5,S('M-14,0H14L20,64Q0,72 -20,64Z','#3E7FA8',-3,-2))}})).join('')},
  (w,h)=>{let q=gol(w,h,1);const od=(x,y,s,yn)=>`<g transform="translate(${x},${y}) scale(${s*yn},${s})">${(H2.H||H2).ordek('#B98A5C','#3F8A5C')}</g>`+ln(`M${x-60*s},${y+34*s}h${120*s}`,3,'#F6CFA0');
   q+=od(170,226,.62,1)+od(330,240,.62,-1)+N18.cop(468,392,.92);
   q+=[52,142,232,322,412].map((x,i)=>og(i,{x:x+2,y:h-52,s:.5,canta:null,durus:'bagdas',yuz:'guler'})).join('');
   return q+[60,150,240,330,420].map((x,i)=>po(x+38,h-12,.66)).join('')}],['sabah','akşam'])};
const deveK=(x,y,s,yon=1)=>`<g transform="translate(${x},${y}) scale(${s*yon},${s})">${o11.deve('')}</g>`;
L['HB.2.4.1_O10_y']=()=>{const gk=(w,h,z='#D9C08E')=>R(0,0,w,h,'#E3F0F3',0,0)+A.bulut(w*.8,40,.5)+D(`M-5,300H${w+5}V${h+5}H-5Z`,z,2.2);
 const kr=(X,y,s)=>{const f='#D3BE95';let q=RS(-170,-150,340,150,f,0,0,0)+tas(-170,-150,340,150,f,7,18,32)+D('M-170,-150H170V0H-170Z');for(let i=0;i<9;i++)q+=RS(-168+i*40,-168,22,20,f,0,-3,0);for(const a of[-168,168])q+=RS(a-20,-176,40,176,koy(f,.94),0,-6,0)+S(`M${a-24},-176L${a},-206L${a+24},-176Z`,'#9A8A6A');
  q+=RS(-68,-234,136,234,'#E3D3AE',0,-8,0)+R(-56,-222,112,222,'none',0,2)+D('M-42,0V-120C-42,-160 -12,-170 0,-192C12,-170 42,-160 42,-120V0Z',koy(f,.72))+[0,1,2,3].map(i=>ln(`M${-40+i*9},${-124-i*13}q6,-12 12,0t12,0t12,0`.slice(0,28+i),0)).join('');
  // mukarnas
  for(let j=0;j<4;j++){const m=6-j,wd=74-j*18;for(let i=0;i<m;i++)q+=D(`M${-wd/2+i*wd/m},${-118-j*14}v-8q${wd/m/2},-10 ${wd/m},0v8q${-wd/m/2},9 ${-wd/m},0Z`,'#F1E6C9',1.6)}
  q+=D('M-26,0V-84Q0,-112 26,-84V0Z','#4a3527')+[[-49,-200],[49,-200]].map(([a,b])=>[0,45].map(z=>rot(z,R(-7,-7,14,14,'#C98A3E',0,1.6),a,b+3)).join('')).join('')+ln([0,1,2,3,4,5].map(i=>`M-52,${-180+i*30}l5,7l-5,7M52,${-180+i*30}l-5,7l5,7`).join(''),2,'#8a7648');return G(X,y,s,q)};
 return pan(1080,520,[(w,h)=>gk(w,h)+[[256,150],[262,118],[252,88]].map(([x,y],i)=>ln(`M${x},${y}q-10,-10 0,-20q10,-10 0,-20`,4,'#A9B1B8')).join('')+RS(240,176,24,60,'#B9A47C',0)+G(w/2,330,.98,YY.hamam(0,0,1))+D(`M130,330H214L250,${h+5}H84Z`,'#E8D9B0',2.2)+A.cali(24,340,.5)+A.cali(w-26,342,.5),
  (w,h)=>gk(w,h,'#E3CC98')+kr(w/2,336,.88)+deveK(110,h-26,.62)+deveK(236,h-60,.55,1),
  (w,h)=>gk(w,h,'#CFC5B2')+ln(`M0,360H${w}M0,410H${w}M90,300L50,${h}M250,300L300,${h}`,1.6,'#a59b86')+G(w/2-34,390,1.02,YY.cesme(0,0,1,{su:1}))+(()=>{const o={x:262,y:h-22,s:.62,yas:Y,durus:'bukul',yon:-1,eg:26,ortu:'#D94B45',giysi:'#5B7F8E',alt:'etek',altR:'#46558A',yuz:'mutlu',bakis:[160,350],yakin:{hedef:[196,360],el:'tut'},uzak:{hedef:[190,364],el:'tut'}};return kisi(o)+G(168,404,.62,S('M-24,0C-40,-20 -40,-46 -14,-58V-76H14V-58C40,-46 40,-20 24,0Z','#C97A3A',-6,-3)+RS(-18,-84,36,10,'#A9602C',3)+ln('M12,-72C48,-78 52,-40 32,-28',9)+ln('M12,-72C48,-78 52,-40 32,-28',4.4,'#A9602C')+ln('M-33,-30Q0,-20 33,-30',2,'#7d4119'))})()],['Hamam','Kervansaray','Çeşme'])};
module.exports=L;if(require.main===module)c.run(L);
