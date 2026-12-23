const{Q,A,N,go,mx,K,TEN,D,R,E,O,G,T,ln,rot,mir,koy,clip,S,rr,el,RS,ES,limb,scal,kisi,parcalar,nokta,yatakta,bebek,kucakta,degnekli,tekerlekli,bankArka,ver}=require('./o.js');const L={};
const tum=p=>p.arka+p.govde+p.bas+p.kol;const W=434;
L['Y.4.2.4_O01_y']=()=>{const H=470;const trib=(zy)=>R(0,0,W,H,'#CDEBFA',0,0)+A.bulut(340,40,.7)+D(`M-5,${zy-20}Q200,${zy-60} 440,${zy-24}V${zy+4}H-5Z`,'#8FC98A',2.2)+[40,130,310,400].map((x,i)=>A.agac(x,zy,.6+(i%2)*.15,i%2?'#7FBF63':'#6DB35A')).join('')+D(`M-5,${zy}H440V480H-5Z`,'#A5D286',2.2);
 const kz={stil:'kisaK',sac:'#7B4B2C',giysi:'#fff',kol:'kisa',alt:'sort',altR:'#59626B'},og={stil:'kisa',sac:'#2b2523',giysi:'#5FA552',kol:'kisa',alt:'sort',altR:'#4A5F86'};
 const bant=(o)=>{const n=nokta(o),s=o.s||1,dx=(o.don||0)*4*s;return ln(`M${n.bas[0]-49*s+dx},${n.bas[1]-24*s}Q${n.bas[0]+dx},${n.bas[1]-42*s} ${n.bas[0]+49*s+dx},${n.bas[1]-24*s}`,13*s)+ln(`M${n.bas[0]-49*s+dx},${n.bas[1]-24*s}Q${n.bas[0]+dx},${n.bas[1]-42*s} ${n.bas[0]+49*s+dx},${n.bas[1]-24*s}`,9*s,'#F08A24')};
 const k1={...kz,x:262,y:428,s:.76,durus:'kos',yon:1,yuz:'guler',don:.4,yakin:{yer:[-62,-62],el:'acik',aci:150},uzak:{yer:[86,-56],el:'acik',aci:215}};
 const a=trib(200)+D('M-5,250H440V480H-5Z','#D9764A',2.4)+ln('M-5,300H440M-5,352H440M-5,410H440',4,'#fff')+limb([[346,120],[346,300]],7,'#8A939B')+limb([[372,150],[372,446]],8,'#8A939B')+D('M338,108H360V140H338Z','#fff',2)+R(338,108,11,11,'#3b3b3b',0,0)+R(349,119,11,11,'#3b3b3b',0,0)+R(338,130,11,10,'#3b3b3b',0,0)
  +kisi({...og,x:96,y:392,s:.64,durus:'kos',yon:1,yuz:'zor',goz:'acik',don:.4})+kisi(k1)+bant(k1)+S('M306,252C300,262 300,272 306,284C340,290 346,300 372,290V276C346,284 340,266 306,268Z','#D94B45',0,-3)+S('M300,250C270,246 240,262 214,246C196,238 190,252 176,246L180,264C200,270 214,258 230,268C254,278 280,264 300,270Z','#D94B45',0,-3).replace(/$/,'');
 const p2=trib(180)+RS(40,378,190,74,'#EDEFF1',2)+RS(128,330,102,122,'#fff',2).slice(0,0)+RS(230,404,100,48,'#EDEFF1',2)+RS(126,326,108,126,'#F5C842',2)+(()=>{const o={...og,x:180,y:330,s:.6,yuz:'mutlu',don:.35,golge:false};const m={x:290,y:452,s:.6,yas:'yetiskin',durus:'ayakta',govde:'yan',yon:-1,stil:'kisa',sac:'#3b2d25',kep:'#3E6FA8',giysi:'#E9ECEE',yaka:'gomlek',altR:'#59626B',yuz:'mutlu',don:-.7,yakin:{hedef:[212,176],el:'tut',aci:80},uzak:{hedef:[196,170],el:'tut',aci:80,kat:'on'}};return '' })();
 const o2={...og,x:128,y:332,s:.62,yuz:'mutlu',don:.35,golge:false};const n2=nokta(o2);
 const k2={...kz,x:366,y:446,s:.72,yuz:'kiskanc',gozyasi:1,goz:'acik',don:-.5,kollar:'belde'};
 const pb=trib(180)+RS(6,390,84,62,'#DDE2E6',2)+RS(168,410,84,42,'#DDE2E6',2)+RS(78,330,100,122,'#F5C842',2)+E(128,392,0,0)+kisi(o2)+ln(`M${n2.omuzSol[0]+8},${n2.omuzSol[1]-8}L${n2.gogus[0]},${n2.gogus[1]+4}L${n2.omuzSag[0]-8},${n2.omuzSag[1]-8}`,7)+ln(`M${n2.omuzSol[0]+8},${n2.omuzSol[1]-8}L${n2.gogus[0]},${n2.gogus[1]+4}L${n2.omuzSag[0]-8},${n2.omuzSag[1]-8}`,4,'#D94B45')+ES(n2.gogus[0],n2.gogus[1]+14,13,13,'#F5C842',-2,-2)+O(n2.gogus[0],n2.gogus[1]+14,7,'#FBE28A',1.6)
  +kisi({x:236,y:452,s:.62,yas:'yetiskin',govde:'yan',yon:-1,stil:'kisa',sac:'#3b2d25',kep:'#3E6FA8',giysi:'#8A9BC0',altR:'#59626B',yuz:'mutlu',bakis:[128,130],yakin:{hedef:[n2.omuzSag[0]-2,n2.omuzSag[1]+4],el:'tut',aci:80},uzak:{gizle:1}})+kisi(k2)+bant(k2);
 return N.p2(a,pb,H)};
L['Y.4.2.4_O06_y']=()=>{let q=A.okulBahcesi({duzen:2,h:620,zy:290,bina:'#E9C99A',zeminR:'#CFCBBF'})+R(-5,250,250,60,'#D9A07A',0,2.4)+R(650,250,260,60,'#D9A07A',0,2.4)+ln('M0,270H244M0,290H244M650,270H900M650,290H900M40,250v20M100,270v20M160,250v20M700,250v20M760,270v20M820,250v20',1.8,'#A8683F')+[240,636].map(x=>RS(x,206,28,106,'#C98663',2)+RS(x-5,196,38,14,'#E9DDC8',2)).join('');
 // levha
 q+=[372,530].map(x=>RS(x-8,90,16,360,'#8A5A34',2,-4,0)).join('')+go(450,452,110,9)+RS(326,66,248,140,'#fff',8,0,-5)+R(340,80,220,112,'#fff',4,2);
 q+=kisi({x:252,y:500,s:.74,govde:'yan',yon:1,eg:-8,stil:'dik',giysi:'#D94B45',palto:0,altR:'#4A5F86',yuz:'bagir',goz:'acik',don:.4,ayak:[[-8,-8],[118,-56]],ayakAci:[0,-26],yakin:{yer:[-36,52],el:'tut'},uzak:{yer:[44,40],el:'tut'}})+ln('M356,440l-14,-10M352,456l-18,2M360,424l-6,-16',3,'#D94B45');
 q+=kisi({x:88,y:560,s:.8,yas:'yetiskin',stil:'kisa',sac:'#3b2d25',sakal:1,giysi:'#5B7FA8',yaka:'gomlek',altR:'#59626B',yuz:'normal',goz:'acik',bakis:[200,330]}).slice(0,0);
 q+=kisi({x:470,y:0,s:0.001}).slice(0,0);
 q+=kisi({x:462,y:560,s:.76,stil:'uzun',sac:'#7B4B2C',giysi:'#F5C842',alt:'elbise',altR:'#F5C842',tayt:'#fff',yuz:'konus',bakis:[570,200],sag:{hedef:[512,432],el:'avuc',aci:-50}})+kisi({x:576,y:552,s:.7,yas:'yetiskin',stil:'kisa',sac:'#3b2d25',sakal:1,giysi:'#5B7FA8',yaka:'gomlek',altR:'#59626B',yuz:'normal',goz:'acik',bakis:[462,320],dirsek:'asagi'});
 // çizen
 q+='<g transform="translate(22,-22)">'+kisi({x:680,y:606,s:.8,durus:'bagdas',stil:'orgu',sac:'#2b2523',toka:'#D94B45',giysi:'#4F8FCB',altR:'#7A6BA8',yuz:'uzgun',goz:'asagi',ly:.4,don:-.1,sag:{hedef:[712,572],el:'tut',nesne:rot(200,R(-4,-26,8,30,'#D94B45',2,1.8)+D('M-4,-26L0,-34L4,-26Z','#D94B45',1.4))},sol:{hedef:[636,574],el:'normal'}})+rot(-3,D('M-52,-30H52L64,34H-64Z','#fff')+ES(0,2,27,20,'#FBE08A',-2,-2,2)+O(-9,-3,2.6,'#222',0)+O(9,-3,2.6,'#222',0)+ln('M-10,12Q0,4 10,12',2.4)+D('M-13,2q-4,8 0,10q5,-2 0,-10ZM13,2q-4,8 0,10q5,-2 0,-10Z','#5FB0D6',1),676,586)+[['#4F8FCB',588,600,10],['#5FA552',604,612,-20],['#F5C842',766,608,30]].map(([c,x,y,a])=>rot(a,R(-13,-3.5,26,7,c,2,1.8),x,y)).join('')+'</g>';
 q+=kisi({x:838,y:500,s:.74,govde:'yan',yon:-1,eg:-10,stil:'kivir',giysi:'#5FA552',altR:'#59626B',yuz:'kiskanc',goz:'acik',don:-.4,ayak:[[-26,-10],[30,-8]],yakin:{yer:[104,-34],el:'acik',aci:120},uzak:{yer:[-44,50],el:'tut'}})+'<g transform="translate(34,-66)">'+S('M602,176C598,162 612,156 622,160C634,162 636,176 628,184C618,190 604,188 602,176Z','#8D949B',-3,-3)+ln('M646,184q22,8 40,24M644,170q28,6 52,24',2.6,'#7E868D')+'</g>';
 return[900,620,q]};
L['Y.4.2.4_O11_y']=()=>{const c=(d,w,f)=>ln(d,w,f);let q=R(0,0,900,620,'#E7DCC4',0,0)+[...Array(6)].map((_,i)=>R(i*160,0,80,620,'#E1D4B8',0,0)).join('')+rot(-1.2,R(-386,-262,780,540,'#000',0,0,'opacity=".12"')+R(-392,-270,784,540,'#fff',3,2.4),450,312)+[[96,64],[812,52],[92,570],[812,566]].map(([x,y],i)=>ES(x,y,11,11,['#D94B45','#4F8FCB','#5FA552','#F5C842'][i],-3,-3)).join('');
 const r=A.rast(5);const kaba=(d,f,w=5)=>c(d,w,f)+`<g transform="translate(1.6,1.4)" opacity=".55">${c(d,w*.7,f)}</g>`;
 // güneş
 q+=kaba('M610,130C612,104 656,100 662,128C668,158 622,166 612,142M620,126L652,142M618,138L640,152M630,116L660,132','#F2B02E',6)+[0,45,90,135,180,225,270,315].map(a=>rot(a,kaba('M0,-46L2,-68','#F2B02E',5),637,134)).join('');
 // çim
 q+=kaba('M400,512C480,502 520,516 600,508S760,514 824,506','#5FA552',6)+[...Array(16)].map((_,i)=>kaba(`M${412+i*26},510l${-4+r()*6},-${14+r()*10}`,'#5FA552',4)).join('');
 const cop=(x,f,sc,h)=>{const y=506,t=y-h;return kaba(`M${x-30},${t}C${x-32},${t-40} ${x+30},${t-42} ${x+31},${t-2}C${x+32},${t+36} ${x-30},${t+34} ${x-30},${t}Z`,f,6)+`<circle cx="${x-11}" cy="${t-8}" r="4" fill="#333"/><circle cx="${x+11}" cy="${t-8}" r="4" fill="#333"/>`+kaba(`M${x-15},${t+6}Q${x},${t+22} ${x+15},${t+5}`,'#D94B45',4)+kaba(`M${x},${t+28}L${x},${y-70}L${x-22},${y}M${x},${y-70}L${x+22},${y}M${x-22},${y}h-12M${x+22},${y}h12`,f,7)+kaba(`M${x-22},${t+54}L${x+24},${t+52}L${x+30},${t+124}L${x-28},${t+126}ZM${x-20},${t+70}L${x+24},${t+62}M${x-22},${t+88}L${x+26},${t+80}M${x-24},${t+106}L${x+28},${t+98}`,f,5)+sc(t)};
 const el_=(x,X,f,F,t,t2)=>kaba(`M${x},${t+56}L${(x+X)/2},${t+110}`,f,6)+kaba(`M${X},${t2+56}L${(x+X)/2},${t+110}`,F,6);
 const P=[[446,'#D94B45',214],[556,'#4F8FCB',226],[668,'#8E5FB0',210],[778,'#EE8F3F',222]];
 for(let i=0;i<3;i++)q+=el_(P[i][0],P[i+1][0],P[i][1],P[i+1][1],506-P[i][2],506-P[i+1][2]);
 q+=P.map(([x,f,h],i)=>cop(x,f,t=>i%2?kaba(`M${x-26},${t-24}l-10,-16M${x-10},${t-34}l-4,-16M${x+10},${t-34}l4,-16M${x+26},${t-24}l10,-16`,'#5A3A20',5):kaba(`M${x-30},${t-6}C${x-44},${t+20} ${x-38},${t+34} ${x-42},${t+42}M${x+30},${t-6}C${x+44},${t+20} ${x+38},${t+34} ${x+42},${t+42}M${x-26},${t-22}Q${x},${t-46} ${x+26},${t-22}`,'#B9782E',6),h)).join('');
 // küçük çocuk + bulut
 const g='#8D949B';q+=kaba('M100,330C84,330 82,300 104,300C104,276 138,272 146,290C158,274 188,284 184,306C202,308 200,332 184,332Z','#5F666D',7)+kaba('M108,320L130,296M122,324L152,292M142,326L170,298M160,328L184,306',"#6F767D",5)+[[108,346],[126,352],[146,346],[164,354],[180,344],[116,372],[156,376]].map(([x,y])=>kaba(`M${x},${y}l-6,14`,'#6FA6C4',3.6)).join('')
  +kaba('M132,430C131,416 157,415 158,430C158,445 132,445 132,430Z',g,4.4)+`<circle cx="140" cy="428" r="2" fill="#333"/><circle cx="150" cy="428" r="2" fill="#333"/>`+kaba('M139,438Q145,432 151,438',g,2.8)+kaba('M145,443V476L136,506M145,476L154,506M145,452L133,470M145,452L157,470',g,4.4);
 return[900,620,q]};
const tel=(x,y,a,k=1)=>rot(a,D('M-46,-12L34,-18L48,10L-34,18Z','#3b4248')+D('M-38,-9L30,-14L41,7L-30,13Z','#DDF1FA',2),x,y,k);
const gulen=(x,y,r)=>ES(x,y,r,r,'#FBD24A',-3,-3)+ln(`M${x-r*.55},${y-r*.1}q${r*.2},${-r*.3} ${r*.4},0M${x+r*.15},${y-r*.1}q${r*.2},${-r*.3} ${r*.4},0`,2.6)+D(`M${x-r*.5},${y+r*.2}H${x+r*.5}Q${x},${y+r*.95} ${x-r*.5},${y+r*.2}Z`,'#8E3B34',2);
L['Y.4.2.4_T03_y']=()=>{let q=A.oda({duzen:3,renk:'gri',zy:380,h:640,desen:'cizgi',perde:'#F5C842',yok:['kapi']})+A.kanepe(300,536,470,'#6BAF8B');
 const o={x:300,y:580,s:1.02,durus:'otur',stil:'kisa',sac:'#B07A3E',giysi:'#D94B45',altR:'#4A5F86',ayakTip:'corap',ayakkabi:'#fff',yuz:'mahcup',goz:'acik',don:.1,egBas:6,basKay:[0,10]};const n=nokta(o).bas;
 const p=parcalar({...o,sol:{hedef:[n[0]-22,n[1]+50],el:'normal',aci:172},sag:{hedef:[n[0]+22,n[1]+50],el:'normal',aci:188}});
 const el=(x,y,m)=>`<g transform="translate(${x},${y}) scale(${m},1)">`+[[-20,-4,-20],[-10,-11,-12],[10,-11,12],[20,-3,20]].map(([a,b,c])=>rot(c,S(rr(-6.4,-36,12.8,46,6.4),TEN,-1.5,0,2.2),a,b)).join('')+S('M-23,2C-24,-12 22,-14 23,2C24,20 14,32 0,32C-14,32 -22,18 -23,2Z',TEN,-3,-2,2.4)+D('M-20,-4H20V6H-20Z',TEN,0)+rot(44,S(rr(-6,-26,12,34,6),TEN,-1,0,2.2),20,14)+'</g>';
 q+=p.arka+p.govde+p.bas+E(n[0]-22,n[1]+24,17,11,'#E8553F',0,'opacity=".75"')+E(n[0]+26,n[1]+24,17,11,'#E8553F',0,'opacity=".75"')+p.kol+el(n[0]-20,n[1]+36,-1)+el(n[0]+21,n[1]+36,1);
 q+=kisi({x:640,y:596,s:1.0,kilo:1,yas:'yetiskin',stil:'dik',sac:'#8A5A2E',giysi:'#9AA3AA',altR:'#3f5570',yuz:'guler',goz:'kapa',don:-.4,sol:{isaret:[470,540]},sag:{hedef:[690,372],el:'normal'}}).replace(/^/,'');
 q+=A.masa(404,560,330,40,46,'#D9A265')+tel(420,574,-4,1.15)+[[366,512,17],[414,488,21],[466,510,18]].map(a=>gulen(...a)).join('')+ln('M392,548q-6,-8 0,-14M420,548q-6,-10 0,-20M448,548q-6,-8 0,-14',2.4,'#59626B');
 return[900,640,q]};
L['Y.4.2.4_T05_y']=()=>{let q=A.park({duzen:1,h:620,zy:270})+A.agacBuyuk(300,470,1.02)+A.bank(330,520,1.5,'#B97F48');
 const o={y:548,s:.86,durus:'otur',otur:92};const a={...o,x:206,stil:'kivirK',sac:'#2b2523',giysi:'#5AA6A6',altR:'#59626B',yuz:'mutlu',goz:'yanBak',don:.6,sag:{hedef:[290,462],el:'isaret',aci:-90}};
 const b={...o,x:322,stil:'uzun',sac:'#E8C25A',giysi:'#8E5FB0',altR:'#4A5F86',yuz:'konus',goz:'yanBak',don:1,egBas:6,basKay:[8,0]},c={...o,x:434,stil:'kut',sac:'#A8642E',giysi:'#F5C842',altR:'#6A7FA8',yuz:'guler',goz:'yanBak',don:-.3};
 const n=nokta(b),m=nokta(c).bas;const pa=parcalar(a),pb=parcalar({...b,sag:{hedef:[384,336],el:'acik',aci:175}}),pc=parcalar(c);
 q+=pa.arka+pc.arka+pb.arka+pa.govde+pa.bas+pc.govde+pc.bas+ln(`M${m[0]-44},${m[1]-34}Q${m[0]},${m[1]-80} ${m[0]+44},${m[1]-34}`,13)+ln(`M${m[0]-44},${m[1]-34}Q${m[0]},${m[1]-80} ${m[0]+44},${m[1]-34}`,9,'#D94B45')+pc.kol+pb.govde+pb.bas+pb.kol+pa.kol;
 q+=kisi({x:700,y:596,s:1.02,stil:'at',sac:'#6B3F26',giysi:'#F29BB2',alt:'elbise',altR:'#F29BB2',tayt:'#fff',yuz:'uzgun',goz:'acik',don:-.6,egBas:-9,sol:{hedef:[604,416],el:'avuc',aci:30},sag:{hedef:[796,416],el:'avuc',aci:-30}});return[900,620,q]};
L['Y.4.2.4_T09_y']=()=>{const H=450;const fon=()=>A.duvar(W,H,270,'#FCE2CC','#A9774C',{desen:'lambri',ah:90})+A.pencere(36,34,86,110,{perde:'#4F8FCB'})+A.resim(300,40,96,74,O(18,-10,10,'#FBD24A',2)+D('M-50,18Q-10,-10 50,18V50H-50Z','#8CC56C',2))+A.kanepe(217,372,400,'#C98B6A');
 const kg=(x,y,a)=>rot(a,D('M-26,-32L24,-34L28,30L-24,32Z','#fff',2.2)+ln('M-16,-20L16,-21M-15,-8L18,-9M-14,4L18,3M-13,16L8,15',1.8,'#9AA3AA'),x,y);
 const an={yas:'yetiskin',s:.62,durus:'otur',otur:118,stil:'topuz',sac:'#6B3F26',giysi:'#5AA6A6',altR:'#59626B'},ba={yas:'yetiskin',s:.62,durus:'otur',otur:118,stil:'kisa',sac:'#3b2d25',biyik:1,giysi:'#5B7FA8',altR:'#4A4F55'},kz={s:.62,durus:'otur',otur:100,stil:'orgu',sac:'#4A3428',toka:'#F5C842',giysi:'#8E5FB0',altR:'#6A7FA8'};
 const a=fon()+A.sanOn(376,408,.68,'#8A5A34')+kisi({...kz,x:376,y:420,yuz:'uzgun',goz:'asagi',don:.35,ly:.9,egBas:5})+(()=>{const p=parcalar({...an,x:82,y:414,yuz:'konus',don:1,dirsek:'asagi',sag:{hedef:[134,292],el:'kavra',aci:-60}}),r=parcalar({...ba,x:236,y:414,yuz:'normal',don:-1,dirsek:'asagi',sol:{hedef:[182,292],el:'kavra',aci:60}});return p.arka+p.govde+p.bas+r.arka+r.govde+r.bas+kg(158,272,4)+p.kol+r.kol})();
 const b=fon()+kisi({...an,x:84,y:414,yuz:'mutlu',don:.8})+kisi({...ba,x:350,y:414,yuz:'mutlu',don:-.8,sol:{hedef:[298,300],el:'tut',nesne:kg(-4,-22,4)}})+kisi({...kz,x:214,y:418,yuz:'konus',don:.1,sol:{hedef:[158,248],el:'acik',aci:172}});
 return N.p2(a,b,H)};
L['Y.4.2.4_T16_y']=()=>{let q=A.oda({duzen:1,renk:'mavi',zy:370,h:640,yok:['saksi','resim','pencere'],desen:'nokta'})+A.pencere(330,50,150,150,{perde:'#EE8F3F'});
 q+=R(596,76,190,296,'#fff',2)+R(608,88,166,284,'#E9D3AE',0,2.2)+R(608,320,166,52,'#C99560',0,2)+S('M774,88L820,68V396L774,372Z','#B97F48',-2,0)+O(812,240,5,'#F5C842',2);
 q+=kisi({x:688,y:438,s:.78,yas:'cocuk',stil:'uzun',sac:'#6B3F26',gozluk:1,giysi:'#5AA6A6',altR:'#4A5F86',yuz:'saskin',bakis:[340,480],sol:{hedef:[652,206],el:'normal',aci:170}});
 // masa ve gemi
 q+=A.masa(190,292,330,44,190,'#D9A265')+E(180,300,0,0);
 q+=RS(116,296,14,18,'#8A5A34',1)+RS(238,296,14,18,'#8A5A34',1)+S('M62,238C70,280 96,302 120,304H252C284,300 306,270 316,226L286,240H92Z','#B9824A',-3,-6)+ln('M80,262H298M96,284H280',2,'#8A5A34')+[130,170,210].map(x=>O(x,272,5,'#5b4030',2)).join('')+D('M200,239H286L272,262H210Z','#5b4030',2)+[222,244,264].map(x=>ln(`M${x},239V260`,2.4,'#D9A265')).join('')+RS(232,204,40,34,'#C98F52',2);
 q+=rot(-8,limb([[0,0],[118,0]],6,'#C98F52')+limb([[40,-20],[40,20]],4,'#C98F52')+limb([[80,-14],[80,14]],4,'#C98F52'),214,326);
 q+=A.hali(400,632,760,150,['#EE8F3F','#F1E3C2','#EE8F3F']);
 const bl=(x,y,w,h,a=0,f='#D9A265')=>rot(a,RS(-w/2,-h,w,h,f,2)+ln(`M${-w/2+6},${-h/2}q${w*.2},-3 ${w-14},0`,1.6,koy(f,.75)),x,y);
 q+=kisi({x:270,y:604,s:.7,durus:'bagdas',stil:'kivir',sac:'#EBC765',giysi:'#8CCB62',altR:'#4F8FCB',ayakTip:'corap',ayakkabi:'#fff',yuz:'guler',don:.3,sag:{hedef:[372,476],el:'tut'}});
 q+=go(392,606,50,6)+bl(392,606,74,22)+bl(390,584,62,22,0,'#C98F52')+bl(394,562,56,20,2)+bl(390,542,46,20,-2,'#B9824A')+bl(393,521,40,20,2)+bl(388,500,34,18,-6,'#C98F52');
 q+=bl(480,610,60,14,-16)+bl(170,618,56,13,14,'#C98F52')+bl(500,582,44,13,24,'#B9824A')+limb([[140,588],[190,600]],5,'#C98F52');
 q+=rot(12,D('M-34,30Q-26,-20 6,-40L2,-18L14,-12L4,2L16,10L8,30Z','#fff')+ln('M-20,14Q-14,-6 0,-20',1.8,'#A9B1B8'),600,584)+rot(30,D('M-6,-34C16,-26 28,0 28,24L6,26L14,12L0,6L10,-8L-4,-14Z','#fff')+ln('M8,-12Q18,0 20,14',1.8,'#A9B1B8'),642,590);
 return[900,640,q]};
L['Y.4.2.4_T23_y']=()=>{const H=330;const f=(d,z)=>A.duvar(W,H,236,d,z,{zemin:'tahta'});const k={x:217,y:310,s:.66,stil:'at',sac:'#7B4B2C',toka:'#D94B45',giysi:'#33363B',altR:'#33363B',ayakkabi:'#33363B'};
 const p1=f('#FCE2CC','#C99560')+kisi({...k,yuz:'guler',sol:{yer:[-104,-34],el:'acik',aci:110},sag:{yer:[104,-34],el:'acik',aci:-110}});
 const p2=f('#E1EFD9','#D0A878')+kisi({...k,yuz:'bagir',goz:'acik',ayak:[[-20,-8],[46,-44]],sol:{yer:[-44,-76],el:'tut',aci:180},sag:{yer:[44,-76],el:'tut',aci:180}})+ln('M262,306l20,4M258,316l12,8M240,318v10',3.4)+E(217,60,0,0);
 const k3={...k,x:200,govde:'yan',yon:1,eg:24,yuz:'saskin',don:.5,ayak:[[-24,-10],[30,-8]]};const n=nokta(k3).bas;
 const p3=f('#DCEBF5','#C9A070')+kisi({...k3,yuz:'normal',goz:'acik',yakin:{hedef:[n[0]-30,n[1]+8],el:'acik',aci:-172},uzak:{yer:[30,60],el:'normal'}})+ln('M330,100q12,14 0,28M348,88q20,26 0,52M366,78q28,36 0,72',3.4,'#8D949B');
 // 4: çömelmiş, yüz dizlerde
 const s4=G(217,300,.92,go(0,4,84,9)+S('M-20,-150C-60,-150 -84,-110 -86,-60C-88,-30 -80,-14 -60,-10H30L20,-130Z','#33363B',-4,-4,2.6,'#26282c')+S('M34,-24H82Q92,-22 92,-8V0H30Z','#33363B',-2,-2)+S('M-40,-22H18Q30,-20 30,-6V0H-44Z','#33363B',-2,-2).slice(0,0)+S('M-62,-46C-58,-14 -30,-6 0,-14L34,-22L74,-10L88,-18C84,-60 86,-92 72,-118C62,-134 42,-132 36,-116C20,-84 -20,-70 -62,-46Z','#3E4248',-5,-4,2.6,'#2b2e33')+ln('M50,-104C62,-76 62,-44 60,-22',2.2,'#1f2124')
  +S('M-34,-152C-104,-166 -112,-110 -96,-74C-92,-60 -84,-54 -76,-52C-82,-80 -78,-104 -40,-118Z','#7B4B2C',-3,-3)+S('M-46,-150C-46,-204 10,-218 46,-196C78,-176 82,-136 64,-112C46,-96 6,-96 -20,-108C-38,-118 -46,-132 -46,-150Z','#7B4B2C',-6,-6)+ln('M-20,-190C10,-176 24,-150 22,-108M10,-204C40,-186 50,-156 46,-112M-40,-162C-20,-150 -8,-130 -6,-108',2,'#5a3520')+O(-42,-138,9,'#D94B45',2.4)
  +limb([[-30,-112],[10,-66],[66,-74]],24,'#33363B').replace(/#33363B/g,'#4A4F56')+S('M62,-88C78,-92 92,-84 92,-72C90,-60 74,-56 62,-62Z',TEN,-2,-2,2.4)+ln('M78,-88L90,-80M80,-74H92M78,-64L88,-64',1.8,'#B97E55'));
 const p4=f('#EBE4F4','#C4A07A')+s4;
 return N.p4([p1,p2,p3,p4],H)};
module.exports={L};
