const X=require('./o.js');const{K,D,R,E,O,G,T,ln,rot,mir,koy,clip,S,rr,el,RS,ES,limb,scal,kisi,parcalar,nokta,ver,A,Z,Y4,M,H5,H2,V,K9,K18,U,go,flip,yan,n3,ses,isin,titre,kulakTut,pr,kar,kitapE,hoparlor,minder,deniz,dalga,defter,ter,nota}=X;const L=module.exports={};
const teker=(x,y,r,f='#D94B45')=>O(x,y,r,f)+O(x,y,r*.76,'#F6E3C4')+ln([0,30,60,90,120,150].map(a=>`M${x+r*.76*Math.cos(a/57.3)},${y+r*.76*Math.sin(a/57.3)}L${x-r*.76*Math.cos(a/57.3)},${y-r*.76*Math.sin(a/57.3)}`).join(''),3,f)+O(x,y,r*.22,'#3b434b');
const ayiB=(k,sal,atki)=>{const f='#9A6636',g='#7E5128';return G(0,0,k,go(0,2,62,9)
 +limb([[sal*44,-150],[sal*82,-178],[sal*88,-226]],32,f)+ES(sal*88,-236,20,22,f)+E(sal*88,-232,10,10,'#D9B28A',0)+[-10,0,10].map(a=>E(sal*88+a,-250,4,5,'#D9B28A',0)).join('')
 +S('M-46,-160C-72,-120 -72,-50 -54,-20V-2H-10V-22H10V-2H54V-20C72,-50 72,-120 46,-160Z',f,-7,-4)+E(0,-84,34,46,'#D9B28A',2)
 +limb([[-sal*46,-146],[-sal*70,-110],[-sal*62,-74]],32,f)+ES(-sal*60,-66,17,18,f)+S('M-60,-6Q-60,-20 -36,-20Q-10,-20 -10,2H-60ZM60,-6Q60,-20 36,-20Q10,-20 10,2H60Z',g,-2,-2)
 +ES(-38,-236,18,18,f)+ES(38,-236,18,18,f)+E(-38,-236,9,9,'#D9B28A',0)+E(38,-236,9,9,'#D9B28A',0)+S(el(0,-200,52,48),f,-6,-5)+ES(0,-184,24,19,'#E6C9A2',-2,-2,2)+E(0,-194,9,6.5,'#2a2220',0)+ln('M0,-188v7M0,-181q-8,8 -14,1M0,-181q8,8 14,1',2.6)+O(-20,-212,5.6,'#2a2220',0)+O(20,-212,5.6,'#2a2220',0)+O(-18,-214,1.9,'#fff',0)+O(22,-214,1.9,'#fff',0)
 +S('M-46,-166Q0,-142 46,-166L48,-146Q0,-120 -48,-146Z',atki,-3,-2)+S('M16,-138L38,-142L44,-92L22,-88Z',atki,-3,-2)+ln('M24,-104l18,-3M22,-116l18,-3',2.4,'#fff'))};
L['T.D.2.5_T24_y']=()=>{let q=R(0,0,900,640,'#BFE0F2',0,0)+A.bulut(110,80,.9)+S('M180,340L470,40L620,190L700,110L920,330V400H180Z','#8FA3B8',-12,0)+D('M470,40L372,142L410,150L440,124L474,160L508,132L540,152L562,132ZM700,110L650,160L676,170L702,150L730,172L760,168Z','#fff',2.4)+D('M-5,300C160,240 420,330 905,260V645H-5Z','#F4F9FC',2.4)+[[60,.9],[150,.7],[680,.8],[770,1],[860,1.15]].map(([x,k])=>A.cam(x,320,k,'#4F8570')+[0,1,2].map(i=>D(`M${x-(16-i*2)*k},${320-(66+i*40)*k}L${x},${320-(98+i*38)*k}L${x+(16-i*2)*k},${320-(66+i*40)*k}q${-8*k},${8*k} ${-16*k},0t${-16*k},0Z`,'#fff',1.6)).join('')).join('');
 // ray
 q+=D('M-5,446H905V476H-5Z','#B9C4CC',2)+[...Array(24)].map((_,i)=>RS(i*39,452,22,18,'#8A5A34',1,-2,0,2)).join('')+ln('M-5,448H905',9)+ln('M-5,448H905',4.6,'#C9CDD1');
 // tren, sağa giden
 const yz=(x,y,o)=>{const p=parcalar({x,y:y+(o.yas?205:150),s:.36,golge:false,yuz:'guler',...o});return p.arka+p.govde+p.bas};
 const vag=(x,ys)=>RS(x,266,236,144,'#D94B45',8)+R(x,372,236,12,'#F5C842',0,2)+S(`M${x-8},270Q${x+118},232 ${x+244},270Z`,'#A5322D')+D(`M${x-8},264Q${x+118},222 ${x+244},264Q${x+200},260 ${x+160},266Q${x+100},256 ${x+50},266Q${x+20},260 ${x-8},264Z`,'#fff',2)+[0,1].map(i=>{const wx=x+22+i*106;return clip(rr(wx,286,86,72,6),R(wx,286,86,72,'#DDF1FB',0,0)+yz(wx+43,300,ys[i]))+D(rr(wx,286,86,72,6),'none',4)}).join('')+[56,180].map(a=>teker(x+a,418,28)).join('');
 q+=ln('M244,404H270M500,404H530',10)+vag(12,[{stil:'orgu',sac:'#7B4B2C',giysi:'#F5C842'},{stil:'kisa',giysi:'#6BAF5B'}])+vag(262,[{stil:'topuz',sac:'#C9CDD1',giysi:'#8A62B0',yas:'yasli',kas:'#aaa'},{stil:'dik',sac:'#A5561A',giysi:'#4F8FCB'}]);
 q+=RS(524,232,120,178,'#D94B45',4)+RS(512,218,146,20,'#3b434b',4)+RS(544,256,76,64,'#DDF1FB',5)+S('M644,296H806Q830,296 830,346T806,398H644Z','#4B535B',0,-10)+[690,740].map(x=>R(x,295,10,104,'#F5C842',0,2)).join('')+S('M772,298L764,226H808L800,298Z','#3b434b')+RS(754,208,64,22,'#D94B45',4)+S('M684,298Q684,262 706,262T728,298Z','#F5C842')+O(832,346,14,'#FFF3B8')+RS(524,396,310,22,'#A5322D',3)+S('M830,398H852L888,444H820Z','#D94B45')+teker(580,412,38)+teker(676,420,28)+teker(746,420,28)+teker(808,424,22)+ln('M580,412H746',8)+ln('M580,412H746',4,'#C9CDD1');
 q+=[[786,176,18],[752,140,24],[700,104,32],[630,78,38]].map(([x,y,r])=>S(scal([[x-r,y],[x-r*.7,y-r*.8],[x+r*.1,y-r],[x+r*.9,y-r*.5],[x+r,y+r*.4],[x+r*.2,y+r*.9],[x-r*.7,y+r*.7]],r*.62),'#fff',-3,-3,2.4)).join('');
 q+=D('M-5,484C200,470 600,496 905,478V645H-5Z','#fff',2.4)+ln('M60,600q40,-12 80,0M720,540q40,-12 80,0M400,500q30,-8 60,0',3,'#C9D9E6');
 q+=G(150,624,.92,ayiB(1,1,'#4F8FCB'))+G(420,630,1,ayiB(1,-1,'#F5C842'))+G(700,622,.92,ayiB(1,1,'#5FA552'));
 return[900,640,q]};
const tar=(d,c,w=5,a=13,sd=4)=>{const r=A.rast(sd);let q='';for(let x=-500;x<900;x+=a)q+=`M${x+r()*5},${400}L${x+400+r()*8},${-20}`;return clip(d,ln(q,w,c))};
L['T.D.2.5_T32_y']=()=>{let q=R(0,0,900,640,'#D9A265',0,0)+ln('M0,120H900M0,300H900M0,470H900',2,'#C08A50')+R(56,44,800,580,'#000',8,0,'opacity=".14"')+RS(44,30,800,580,'#3F78B5',10)+R(58,40,772,558,'#fff',4,2.2)+ln([...Array(17)].map((_,i)=>`M62,${72+i*32}H826`).join(''),1.5,'#CFE0EE')+[...Array(12)].map((_,i)=>O(76,70+i*46,6,'#D9E0E6',2)+ln(`M40,${70+i*46}q18,-14 36,0`,4,'#8b949c')).join('');
 const bal='M-150,10C-150,-60 -80,-92 0,-86C70,-82 110,-44 126,-6C140,-22 148,-46 176,-56C178,-36 172,-26 162,-16C178,-18 190,-10 196,4C174,14 150,12 136,14C110,52 40,70 -30,68C-100,66 -150,50 -150,10Z';
 const balina=(k,f,g,c)=>G(0,0,k,D(bal,f)+tar(bal,g,5,12)+D('M-146,26C-90,34 -30,34 10,20C10,44 -10,62 -40,68C-100,66 -142,50 -146,26Z','#EAF2F7',2.4)+ln('M-126,38q40,10 110,0M-112,50q40,8 90,2',2.4,'#9AB2C4')+D(bal,'none',3.4)+D('M-20,26C-10,60 10,78 34,78C40,56 26,34 8,20Z',f,3)+O(-96,-6,7,'#222',0)+O(-94,-8,2.2,'#fff',0)+ln('M-146,18Q-116,30 -92,20',3));
 const sig=(x,y,k)=>G(x,y,k,ln('M0,0Q0,-40 0,-60M0,-56Q-8,-88 -34,-84T-54,-52M0,-56Q8,-88 34,-84T54,-52M0,-60Q0,-86 0,-96',8,'#5CB0DD'));
 q+=G(262,212,1.02,ln('M-190,76q16,-12 32,0t32,0t32,0t32,0t32,0t32,0t32,0t32,0t32,0t32,0t32,0',5,'#5CB0DD')+balina(1,'#5B94C9','#3F78B5'))+sig(250,128,.86);
 // deve
 const kum='M500,300C560,274 640,290 700,278S800,282 812,296V322H494Z';
 q+=D(kum,'#F5D77A',2.6)+tar(kum,'#E0B84A',5,12,6)+G(650,298,1.3,U.deve(0,0,1));
 // yavru: annenin yüzgeci yanında
 const su='M200,430C300,412 420,436 520,420S660,424 700,432V586H200Z';q+=D(su,'#A9DBF0',2.4)+tar(su,'#7CC0E2',5,13,8)+D(su,'none',2.4);
 q+=clip(su,G(552,490,.72,balina(1,'#5B94C9','#3F78B5')))+D(su,'none',3)+G(322,500,.42,balina(1,'#8CBCE0','#6BA3CF'))+ln('M250,560q10,-8 20,0t20,0M430,570q10,-8 20,0t20,0',4,'#fff');
 // el + silgi
 q+=G(884,520,1,rot(-90,'',0,0)+S('M40,-34C0,-44 -40,-40 -70,-34C-92,-30 -94,-10 -76,-8C-90,-4 -92,12 -76,16C-84,22 -80,36 -66,36C-30,42 10,44 40,40Z','#F8D3AE',-3,-4)+ln('M-76,-8H-40M-76,16H-44',2.4,'#B97E55')+S('M8,-48H60V54H8Z','#D94B45'))+rot(-10,S('M-26,-16H26V16H-26Z','#EE9AA8',-3,-3)+R(4,-16,22,32,'#4F8FCB',0,2.4),792,512)+S('M824,498C806,492 796,500 800,510C808,518 822,516 832,512Z','#F8D3AE',-2,-2);
 return[900,640,q]};
L['T.D.2.5_T34_y']=()=>yan(3,460,.76,(i,w,h)=>{const zy=h*.52;let q=A.duvar(w,h,zy,'#DCEBF5','#C9A77A',{desen:'lambri',ah:90,zemin:'karo'});
 const sira=(x,y,k=1)=>G(x,y,k,go(0,4,92,9)+RS(-82,-118,14,118,'#8A5A34',1,-3,0)+RS(68,-118,14,118,'#8A5A34',1,-3,0)+RS(-78,-108,156,34,'#C08A50',2)+D('M-74,-150H74L92,-124H-92Z','#DDB074')+RS(-92,-124,184,16,'#B97F48',3));
 if(i==0){q+=A.tahta(20,60,160,130,'yesil')+V.kapiAcik(w-128,zy+16,86,250,{f:'#4F8FCB',ic:'#F4EAD0',yon:1});q+=sira(88,h-70,.9);
  q+=kisi({x:236,y:h-26,s:.94,durus:'kos',yon:1,stil:'dik',giysi:'#EE8F3F',altR:'#4A5F86',yuz:'saskin'})+ln(`M110,${h-330}h50M96,${h-290}h56M110,${h-250}h40`,5,'#fff');return q}
 if(i==1){q+=A.tahta(34,60,w-68,150,'yesil');const dx=262;q+=sira(dx,h-50,1.2);
  const o={x:118,y:h-44,s:1.0,durus:'topuk',yon:1,eg:34,stil:'kisaK',sac:'#7B4B2C',giysi:'#D9728A',altR:'#4A5F86',yuz:'normal',goz:'asagi',egBas:24,ly:.9};const b=nokta(o).bas;
  const p=parcalar({...o,yakin:{hedef:[b[0]-26,b[1]-30],el:'acik',aci:120},uzak:{hedef:[dx-90,h-92],el:'tut'}});return q+p.arka+p.govde+p.bas+p.kol+G(dx-92,h-92,1,ES(0,0,14,11,'#F8D3AE',-2,-2)+ln('M-10,-4h20M-11,2h20',1.8,'#B97E55'))}
 q+=A.pencere(50,60,120,130)+A.pano(230,60,120,130,3)+sira(306,zy+70,.62);
 return q+kisi({x:138,y:h-40,s:1,durus:'comel',yon:1,stil:'kisa',giysi:'#5FA552',altR:'#6B5B4A',yuz:'normal',yakin:{yer:[16,104]},uzak:{yer:[30,100]}})},{et:n3});
const yavruKopek=(k=1)=>{const f='#B98650',g='#8A5A34';return G(0,0,k,go(0,2,74,10)+S('M44,-10C70,-4 88,-18 92,-34C80,-34 66,-34 48,-30Z',f,-2,-2)+S('M-46,0C-58,-50 -40,-110 0,-112C40,-110 58,-50 46,0Z',f,-6,-4)+D('M-20,0C-28,-36 -20,-70 0,-72C20,-70 28,-36 20,0Z','#F1DFC0',2)+S('M-34,2V-40Q-22,-50 -12,-40V2Q-24,8 -34,2ZM34,2V-40Q22,-50 12,-40V2Q24,8 34,2Z',f,-2,-2)
 +S('M-56,-150C-58,-196 -30,-212 0,-212C30,-212 58,-196 56,-150C54,-112 28,-98 0,-98C-28,-98 -54,-112 -56,-150Z',f,-5,-5)+S('M-42,-190C-70,-186 -88,-150 -84,-104C-66,-98 -52,-116 -48,-146Z',g,-3,-3)+S('M42,-190C70,-186 88,-150 84,-104C66,-98 52,-116 48,-146Z',g,3,-3)
 +ES(0,-126,27,20,'#F1DFC0',-2,-2,2)+E(0,-137,10,7.5,'#26211f',0)+ln('M0,-130v8M-12,-112Q0,-124 12,-112',3)+[-24,24].map(x=>E(x,-156,13,15,'#26211f',0)+O(x+4,-162,5,'#fff',0)+O(x-4,-150,2.6,'#fff',0)).join('')+ln('M-40,-176L-20,-184M40,-176L20,-184',4,g)
 +D('M-34,-138q-9,14 0,18q9,-4 0,-18Z','#8FCBEA',1.8))};
L['T.D.2.5_T45_y']=()=>{const et=['1. hikâye','2. hikâye','3. hikâye'],W=276,H=430,k=.72,w=(W-34)/k,h=(H-34)/k;
 const ic=[
 ()=>{const c=w/2;let q=R(0,0,w,h,'#6F8293',0,0)+A.apart(-60,h*.72,180,5,3,{f:'#5E6A78',kh:74}).replace(/#BFE5F7/g,'#8FA0AE').replace(/#9cbccb/gi,'#7B8C9A')+RS(150,60,w,h*.72-60,'#4F5B69',0)+RS(200,100,54,60,'#F5D77A',2)+RS(280,100,54,60,'#7B8C9A',2)+R(-5,h*.72,w+10,h,'#59636E',0,2.4)+ln(`M0,${h*.72+24}H${w}`,3,'#8b949c')+E(c,h-60,140,30,'#8FA9BC',2)+A.sokakLamba(56,h*.74,1.1);
  q+=ln([...Array(70)].map((_,i)=>`M${(i*83)%w},${(i*137)%(h-60)}l-9,30`).join(''),3.4,'#BFDDEE')+G(c+6,h-66,1.2,yavruKopek())+ln(`M${c-110},${h-50}q14,-10 28,0M${c+80},${h-44}q14,-10 28,0M${c-20},${h-36}q14,-8 28,0`,3,'#DDEEF7');q+=ln([[-70,-260],[-40,-280],[0,-286],[44,-278],[76,-256]].map(([a,b])=>`M${c+6+a},${h-66+b}l${a*.16},-12`).join(''),4,'#DDEEF7');return q},
 ()=>{const c=w/2;let q=A.duvar(w,h,h*.62,'#FFF1BF','#C99560',{desen:'nokta'})+ln(`M0,30Q${c},90 ${w},30`,3)+[...Array(8)].map((_,j)=>D(`M${10+j*42},${38+[8,18,25,28,28,25,18,8][j]}h28l-14,30Z`,['#D94B45','#4F8FCB','#6BAF5B','#F5C842'][j%4],2)).join('');
  q+=[[40,150,'#D94B45'],[w-40,140,'#4F8FCB'],[w-90,120,'#6BAF5B']].map(([x,y,f])=>ln(`M${x},${y+36}q-8,40 4,90`,2.4)+ES(x,y,28,34,f)+D(`M${x-6},${y+40}h12l-6,-8Z`,f,2)).join('');
  const s=(x,y,o,f)=>{const oo={x,y,s:.8,golge:false,yuz:'guler',...o};const b=nokta(oo).bas;return kisi(oo)+rot(o.don>0?8:o.don<0?-8:0,S('M-26,0L0,-72L26,0Q0,10 -26,0Z',f,-4,0)+ln('M-17,-24L14,-12M-10,-44L9,-34',4,'#fff')+O(0,-74,8,'#fff',2.2),b[0]+(o.don||0)*4,b[1]-48)};
  q+=s(c,h-90,{stil:'kivir',giysi:'#6BAF5B',don:0},'#F5C842')+s(66,h-50,{stil:'orgu',sac:'#7B4B2C',giysi:'#D9728A',don:.5},'#4F8FCB')+s(w-66,h-50,{stil:'kisa',sac:'#26211f',giysi:'#4F8FCB',don:-.5},'#D94B45');
  q+=RS(-10,h-128,w+20,140,'#fff',0)+ln([0,1,2,3,4,5,6].map(j=>`M${j*56},${h-100}q28,26 56,0`).join(''),3,'#D9728A')+G(c,h-124,1.5,go(0,2,76,8)+U.pasta(0,0,1));return q},
 ()=>{let q=R(0,0,w,h,'#BFE5F7',0,0)+A.gunes(60,70,34)+A.bulut(250,150,.8)+D(`M-5,${h*.74}C${w*.3},${h*.58} ${w*.7},${h*.56} ${w+5},${h*.72}V${h+5}H-5Z`,'#8FCB74',2.4)+A.agac(w-40,h*.68,.8)+A.cim(w,h*.7,h,16)+[[40,h-60,'#D94B45'],[w-40,h-40,'#F5C842'],[w/2,h-24,'#fff'],[90,h-22,'#F29BB2']].map(([x,y,f])=>A.cicek(x,y,1,f)).join('');
  q+=ln(`M112,${h-252}Q180,${h-340} 236,132`,2.4)+rot(18,G(0,0,1.15,V.ucurtma(1)),232,120);
  q+=kisi({x:230,y:h-60,s:.78,durus:'kos',yon:-1,stil:'at',sac:'#7B4B2C',giysi:'#F5C842',altR:'#7A5FA0',yuz:'guler'})+kisi({x:104,y:h-50,s:.8,durus:'kos',yon:-1,stil:'dik',giysi:'#D94B45',altR:'#4A5F86',yuz:'guler',uzak:{hedef:[112,h-256],el:'tut',kat:'on'}});return q}];
 return[900,H+90,R(0,0,900,H+90,'#fff',0,0)+[0,1,2].map(i=>{const x=4+i*299,f='#C98F52';return D(`M${x+W},26l10,-6V${H+2}l-10,10Z`,'#F1EBDC')+RS(x,16,W,H,f,6)+R(x+17,33,W-34,H-34,'#fff',2,0)+clip(rr(x+17,33,W-34,H-34,3),`<g transform="translate(${x+17},33) scale(${k})">${ic[i]()}</g>`)+D(rr(x+17,33,W-34,H-34,3))+T(x+W/2,H+68,et[i],30)}).join('')]};
L['T.D.2.5_T46_y']=()=>{let q=R(0,0,900,640,'#F6E3B8',0,0)+[0,1,2,3,4,5].map(i=>RS(i*160+30,0,14,250,'#E0B96A',0,-4,0)).join('')+[290,490,682].map(x=>ln(`M${x},0V34`,4)+S(`M${x-46},34H${x+46}L${x+34},66Q${x},80 ${x-34},66Z`,'#F5C842')+isin(x,72,24,50,[30,60,90,120,150],'#F2A93B',5)).join('');
 q+=S('M-10,-10H64C60,120 40,220 -10,300Z','#C0424F')+S('M910,-10H836C840,120 860,220 910,300Z','#C0424F')+D('M-5,330L60,250H840L905,330Z','#D9A265',2.4)+RS(-5,330,910,66,'#A9713A',0)+ln('M90,336V392M250,336V392M410,336V392M570,336V392M730,336V392',2,'#7E5128');
 const dav=(x,y,k)=>G(x,y,k,go(0,4,72,8)+S('M-66,-96C-78,-60 -76,-30 -62,0Q0,22 62,0C76,-30 78,-60 66,-96Z','#D93A32',-7,0)+ln('M-72,-60Q0,-38 72,-60M-72,-30Q0,-8 70,-30',4,'#F5C842')+E(0,-96,66,17,'#FBF3DC'));
 const dc=(x,o)=>{const oo={x,y:322,s:.49,yas:'yetiskin',golge:false,giysi:'#2F3640',yaka:'gomlek',altR:'#2F3640',yuz:'mutlu',...o};const cb=(a,l)=>rot(a,ln(`M0,14V${-l}`,8)+ln(`M0,14V${-l}`,4,'#E2B878')+O(0,-l,5,'#E2B878',2));return kisi({...oo,sol:{hedef:[x-46,128],el:'tut',nesne:cb(30,40)},sag:{hedef:[x+40,176],el:'tut',nesne:cb(-150,34)}})};
 const xs=[190,390,590];q+=xs.map((x,i)=>dc(x,[{stil:'kisa'},{stil:'topuz',sac:'#7B4B2C'},{stil:'kivir',sac:'#26211f'}][i])).join('')+xs.map(x=>dav(x,320,1.02)+isin(x,214,74,98,[-168,-150,-30,-12],'#E0662F',6)+ses(x-86,270,180,0)).join('')+[290,490].map(x=>ses(x-6,262,-90,3,14,13,'#E0662F',6)).join('');
 // flütçü
 const f=(()=>{const o={x:772,y:322,s:.5,yas:'yetiskin',durus:'otur',otur:116,golge:false,stil:'uzun',sac:'#A5561A',giysi:'#5A7FA8',alt:'etek',altR:'#2F3640',yuz:'normal',goz:'kapa',don:-.2,dirsek:'asagi'};const a=nokta(o).agiz;const p=parcalar({...o,sol:{hedef:[a[0]-54,a[1]+16],el:'tut'},sag:{hedef:[a[0]-20,a[1]+14],el:'tut'}});return A.sanOn(772,324,.78)+p.arka+p.govde+p.bas+ln(`M${a[0]+18},${a[1]+3}L${a[0]-84},${a[1]+12}`,10)+ln(`M${a[0]+18},${a[1]+3}L${a[0]-84},${a[1]+12}`,6,'#DDE2E6')+p.kol})();q+=f;
 q+=D('M-5,396H905V645H-5Z','#B0605E',2.4);
 const kt=(x)=>({a:RS(x-88,424,176,210,'#3F6FA5',24)+R(x-66,440,132,150,'#5A8CC4',14,2),o:RS(x-104,540,26,110,'#6B4A34',8)+RS(x+78,540,26,110,'#6B4A34',8)});
 const kx=[70,260,450,640,830].map(kt);q+=kx.map(k=>k.a).join('');
 const p=parcalar(kulakTut({x:450,y:706,s:.88,durus:'otur',otur:116,golge:false,stil:'dik',giysi:'#6BAF5B',ekose:'#DDF0D5',altR:'#4A5F86',yuz:'aci',goz:'sik'}));
 q+=p.arka+p.govde+p.bas+kx.map(k=>k.o).join('')+p.kol;
 return[900,640,q]};
L['T.D.2.5_T47_y']=()=>{let q=A.sinif({w:900,h:620,zy:390,duzen:3,renk:'lila',yok:['raf','pano','pencere'],desen:'nokta'})+A.raf(20,404,170,250,3,{t:3})+A.saksi(850,410,1);
 const c=(x,o,f)=>{const oo={x,y:596,s:1,...o};const b=nokta(oo).bas;const y=b[1]-120;const p=parcalar({...oo,sol:{hedef:[x-58,y+22],el:'kavra',aci:-150},sag:{hedef:[x+58,y+22],el:'kavra',aci:150}});return p.arka+p.govde+p.bas+RS(x-64,y-52,128,92,f,8)+p.kol};
 q+=c(170,{stil:'orgu',sac:'#7B4B2C',giysi:'#EE8F3F',altR:'#4A5F86',yuz:'mutlu'},'#4FA34A')+c(450,{stil:'kisa',sac:'#26211f',gozluk:1,giysi:'#5AA6A6',altR:'#59606E',yuz:'normal'},'#D93A32')+c(730,{stil:'dik',sac:'#A5561A',kep:'#3F78D5',giysi:'#F1E3C2',cizgi:'#9A78BE',altR:'#6B5B4A',yuz:'normal'},'#F5C842');
 return[900,620,q]};
