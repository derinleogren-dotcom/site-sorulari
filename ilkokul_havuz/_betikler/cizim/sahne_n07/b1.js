const X=require('./o.js');const{K,D,R,E,O,G,T,ln,rot,mir,koy,clip,S,rr,el,RS,ES,limb,scal,kisi,parcalar,nokta,ver,A,Z,Y4,M,H5,H2,V,K9,K18,U,go,flip,yan,n3,ses,isin,titre,kulakTut,pr,kar,kitapE,hoparlor,minder,deniz,dalga,defter,ter}=X;const L=module.exports={};
const kepce=(k=1)=>{const f='#F5C842';return G(0,0,k,S('M-20,-150L-60,-250L-150,-280L-160,-262L-84,-228L-50,-140Z',f,-4,-4)+S('M-160,-286L-196,-232L-182,-222L-146,-266Z',f)+S('M-206,-236C-240,-220 -244,-170 -214,-150L-206,-160L-200,-148L-192,-160L-184,-150L-168,-176L-172,-232Z','#6E767E',-4,-3)+RS(-46,-146,150,78,f,8)+RS(-40,-230,80,92,f,6)+RS(-30,-220,58,56,'#BFE5F7',4)+RS(66,-172,14,30,'#4B535B',2)+S('M-90,-60H110Q136,-60 136,-32T110,-4H-90Q-116,-4 -116,-32T-90,-60Z','#3b434b')+[-84,-36,12,60,104].map(x=>O(x,-32,16,'#8b949c')+O(x,-32,5,'#3b434b',2)).join(''))};
L['T.D.2.4_O01_y']=()=>{let q=A.duvar(900,640,420,'#F9E1E2','#CFA377',{desen:'nokta'});
 // pencere
 const px=318,py=70,pw=270,ph=240;q+=R(px-14,py-14,pw+28,ph+28,'#fff',4)+clip(rr(px,py,pw,ph,2),R(px,py,pw,ph,'#CDEBFA',0,0)+A.apart(px+150,py+200,140,3,2,{kh:58,f:'#E8BE90'})+A.apart(px-20,py+200,120,2,2,{kh:58,f:'#BFD0E6'})+R(px,py+200,pw,60,'#9BA1A7',0,2)+G(px+160,py+236,.72,kepce())+titre(px+266,py+140,60,1,'#E0662F',4)+titre(px+20,py+176,50,-1,'#E0662F',4))+D(rr(px,py,pw,ph,2));
 q+=D(`M${px-14},${py-14}L${px-74},${py+10}V${py+ph+36}L${px-14},${py+ph+14}Z`,'#fff')+D(`M${px-24},${py+10}L${px-64},${py+28}V${py+ph+14}L${px-24},${py+ph-4}Z`,'#DDF1FB',2)+D(`M${px+pw+14},${py-14}L${px+pw+74},${py+10}V${py+ph+36}L${px+pw+14},${py+ph+14}Z`,'#fff')+D(`M${px+pw+24},${py+10}L${px+pw+64},${py+28}V${py+ph+14}L${px+pw+24},${py+ph-4}Z`,'#DDF1FB',2)+RS(px-24,py+ph+14,pw+48,16,'#fff',3);
 // TV
 q+=go(140,520,130,10)+RS(20,440,240,76,'#B97F48',4)+ln('M140,444V514')+O(128,478,4,'#F5C842',1.6)+O(152,478,4,'#F5C842',1.6)+RS(110,424,60,16,'#3b434b',3)+RS(18,262,244,166,'#3b434b',8)+clip(rr(30,274,220,142,4),R(30,274,220,142,'#7CC8EE',0,0)+D('M30,380Q100,352 180,376T250,368V420H30Z','#8CD06A',2)+O(66,300,15,'#FBD24A',2)+G(152,398,.62,H5.tilki()))+D(rr(30,274,220,142,4))+ses(262,300,-20,3,8,12)+ses(20,300,200,1,6,10);
 // kız masa
 const p=parcalar({x:716,y:604,s:.86,durus:'otur',otur:108,stil:'kuyruk',sac:'#7B4B2C',giysi:'#F29BB2',alt:'elbise',altR:'#F29BB2',yuz:'normal',don:-.7,golge:false,sol:{yer:[-14,120]},sag:{yer:[14,120]}});
 q+=A.sanOn(716,606,1.1)+p.arka+p.govde+p.bas+p.kol+A.masa(716,410,340,66,110,'#D9A265',{ka:18});
 q+=G(810,448,1,RS(-22,-34,44,38,'#5AA6A6',6)+O(0,-10,9,'#fff',2)+R(-14,-28,28,8,'#CFEBF5',2,1.6)+ln('M-20,-2C-60,30 -110,20 -150,4',2.6)+G(-190,-12,1.25,ln('M-24,6C-28,-40 28,-40 24,6',9)+ln('M-24,6C-28,-40 28,-40 24,6',4.6,'#fff')+RS(-36,-6,18,28,'#D94B45',6)+RS(18,-6,18,28,'#D94B45',6)));
 return[900,640,q]};
L['T.D.2.4_O02_y']=()=>{let q=A.sokak({w:900,h:640,zy:300,duzen:2,t:0,palet:['#F6E7C8','#F3D9B0','#E9DDB0'],kaldirim:'#D9CBAE'});q+=A.agacBuyuk(470,360,1.02,'#74B45C');
 q+=go(150,560,150,14)+RS(20,500,260,60,'#A9713A',4)+R(12,488,276,18,'#C98F52',4)+ln('M85,508V558M150,508V558M215,508V558',2.2,'#7E5128');
 q+=kisi({x:150,y:494,s:.74,yas:'yetiskin',stil:'kisa',sac:'#46342A',biyik:1,giysi:'#fff',yelek:'#D94B45',altR:'#4A5060',yuz:'konus',don:.6,golge:false,sol:{hedef:[62,130],el:'acik',aci:170},sag:{hedef:[262,150],el:'acik',aci:-150}});
 // arka: Defne ve önündeki uzun adam (sağa sıralı, anlatıcıya bakıyor)
 const y=(x,yy,s,o)=>kisi({x,y:yy,s,govde:'yan',yon:-1,bakis:[150,200],yuz:'mutlu',...o});
 q+=y(806,560,.7,{stil:'orgu',sac:'#7B4B2C',giysi:'#F5C842',alt:'elbise',altR:'#F5C842',yuz:'zor',ly:-.8,ayakAci:[30,30],yakin:{yer:[-6,70]},uzak:{yer:[20,66]}});
 q+=y(672,570,.93,{yas:'yetiskin',stil:'kisa',sac:'#26211f',palto:'#39424E',giysi:'#39424E',altR:'#2B2F36',kasketK:'#5B6670'});
 q+=y(398,560,.66,{stil:'dik',giysi:'#4F8FCB',altR:'#6B5B4A',yuz:'guler'})+y(480,620,.7,{stil:'kut',sac:'#26211f',giysi:'#EE8F3F',altR:'#7A5FA0'})+y(560,560,.62,{stil:'kisa',sac:'#A5561A',giysi:'#6BAF5B',altR:'#4A5F86',yuz:'guler'});
 return[900,640,q]};
L['T.D.2.4_O03_y']=()=>{let q=R(0,0,900,640,'#E3F1F5',0,0)+ln([...Array(6)].map((_,i)=>`M0,${40+i*44}H900`).join('')+[...Array(18)].map((_,i)=>`M${i*52},0V270`).join(''),1.5,'#C3DDE5')+[330,520,710].map(x=>R(x,40,140,120,'#BFE5F7',2)+ln(`M${x+70},40v120`,4,'#fff')+D(rr(x,40,140,120,2))).join('');
 q+=R(-5,266,910,150,'#F1E9D8',0,2.4)+ln('M0,310H900M0,360H900M200,266L120,416M400,266L370,416M600,266L630,416M800,266L880,416',1.6,'#D6CBB4');
 q+=R(-5,416,910,30,'#4F8FCB',0,2.4)+ln([...Array(18)].map((_,i)=>`M${i*52},416v30`).join(''),1.8,'#2F6FA5')+deniz(900,446,640,'#6EC4E4')+dalga(900,470,630,26);
 q+=[540,600].map((y,j)=>[...Array(16)].map((_,i)=>O(30+i*58,y+(i%2)*4,9,i%2?'#D94B45':'#fff',2)).join('')).slice(1,2).join('');
 const od=parcalar({x:140,y:412,s:.68,yas:'yetiskin',stil:'kisa',giysi:'#fff',kol:'kisa',alt:'sort',altR:'#3F6FA5',ayakkabi:'#EE8F3F',yuz:'konus',bakis:[500,300],sag:{hedef:[226,236],el:'kavra'},sol:{yer:[-20,110]}});
 q+=od.arka+od.govde+od.bas+rot(8,S('M-34,60V-30Q-34,-70 0,-70Q34,-70 34,-30V60Z','#F28A4E')+ln('M-20,40H20M-20,26H20',3,'#fff'),252,238)+od.kol;
 const c=(x,bone,o)=>{const oo={x,y:512,s:.86,durus:'otur',otur:96,golge:false,kol:'kolsuz',alt:'sort',ayakTip:'ciplak',bere2:0,stil:'kel',...o};const p=parcalar(oo),b=nokta(oo).bas;const s=.86;
  return p.arka+p.govde+p.bas+G(b[0],b[1],s,S('M-52,-6C-56,-84 56,-84 52,-6Q30,-26 0,-27Q-30,-26 -52,-6Z',bone,-6,-4)+ln('M-34,-44Q0,-60 34,-44',2.2,koy(bone,.7)))+p.kol};
 q+=c(404,'#3F78B5',{giysi:'#F5C842',altR:'#F5C842',don:-.8,egBas:-10,yuz:'zor',goz:'sik',sag:{hedef:[478,330],el:'acik',aci:180},sol:{yer:[-24,80]}})+c(604,'#D94B45',{giysi:'#D94B45',altR:'#3F6FA5',yuz:'guler',don:0,ly:.3,sol:{hedef:[548,424]},sag:{hedef:[660,424]}})+c(800,'#F5C842',{giysi:'#5FA552',altR:'#5FA552',don:.8,egBas:10,yuz:'zor',goz:'sik',sol:{hedef:[726,330],el:'acik',aci:180},sag:{yer:[24,80]}});
 const da=(x,y,r,k=1)=>rot(r,S('M0,-20C-10,-4 -12,10 0,14C12,10 10,-4 0,-20Z','#A9E0F5',-2,-2,2.2),x,y,k);
 q+=S('M470,560C486,530 474,500 492,470C500,500 512,490 514,452C530,486 540,480 548,440C560,470 576,470 584,430C596,470 606,470 620,430C630,470 648,476 660,440C668,482 684,480 694,452C700,492 712,500 720,470C738,500 724,530 742,560Q606,590 470,560Z','#D9F2FB',-4,-4)+ln('M540,520q10,-20 4,-40M604,520q-4,-26 4,-46M668,520q-8,-20 0,-40',3,'#8CCBEA');
 q+=[[470,430,-40],[500,392,-30],[452,374,-50],[522,350,-10],[740,430,40],[708,392,30],[756,374,50],[690,346,10],[486,340,-30],[726,334,30]].map(([x,y,r],i)=>da(x,y,r,i%2?.8:1.1)).join('');
 return[900,640,q]};
L['T.D.2.4_O04_y']=()=>{let q=R(0,0,900,640,'#BFE5F7',0,0)+A.bulut(420,70,.8)+A.bulut(120,120,.6)+deniz(900,300,640,'#4F9CCB')+dalga(900,310,420,22);
 // ada kule
 q+=`<g transform="translate(110,0)">`+S('M560,322C590,296 620,290 690,292C750,290 790,300 820,322Q690,340 560,322Z','#B9A98A',-6,-4)+G(690,300,1,RS(-46,-30,92,34,'#fff',2)+S('M-50,-28L-36,-50H36L50,-28Z','#C9553F')+RS(-24,-130,48,82,'#fff',2)+R(-6,-118,12,18,'#4B535B',5,2)+R(-6,-86,12,18,'#4B535B',5,2)+RS(-32,-140,64,12,'#fff',2)+RS(-16,-166,32,28,'#fff',2)+S('M-22,-164L0,-204L22,-164Z','#7B8792')+ln('M0,-204V-222',4)+R(-8,-24,16,28,'#8A5A34',2,2)+[-34,24].map(a=>R(a,-20,10,12,'#BFE5F7',1,1.8)).join(''))+'</g>';
 q+=U.marti(440,170,.9)+flip(610,60,.72,U.marti(0,0,1));
 // baca
 q+=S('M40,430L56,130H196L212,430Z','#EE8F3F',-14,0)+D('M52,200H200L196,130H56Z','#2F3640')+E(126,130,70,16,'#1f242b')+ln('M46,320H206',10,'#fff')+limb([[196,240],[240,240]],9,'#C9CDD1')+S('M236,222L300,198V282L236,258Z','#F5C842')+E(300,240,11,42,'#C99A2E');
 q+=S(scal([[80,120],[60,96],[78,66],[112,58],[134,30],[176,24],[208,40],[222,66],[204,96],[176,112],[140,120]],22),'#fff',-6,-6)+ses(306,240,0,4,26,26,'#E0662F',8);
 q+=D('M-5,420H905V645H-5Z','#D9A265',2.4)+ln('M0,470H900M0,524H900M0,586H900',2,'#B07F48');
 q+=R(-5,356,910,12,'#fff',3)+R(-5,392,910,8,'#fff',2,2)+[...Array(11)].map((_,i)=>R(20+i*86,356,10,70,'#fff',1,2)).join('');
 q+=kisi(kulakTut({x:420,y:606,s:.9,stil:'at',sac:'#46342A',giysi:'#EE8F3F',altR:'#4A5F86',yuz:'zor',goz:'sik',dirsek:'yana'}));
 q+=kisi({x:610,y:606,s:.84,yas:'yetiskin',stil:'kisa',biyik:0,sac:'#46342A',giysi:'#fff',cizgi:'#4F8FCB',altR:'#59606E',yuz:'normal',don:-.7,sag:{isaret:[790,190]},sol:{yer:[-22,130]}});
 return[900,640,q]};
const balonD=(x,y,k,ic)=>G(x,y,k,S(scal([[-120,20],[-140,-14],[-126,-50],[-90,-74],[-44,-88],[6,-92],[56,-86],[98,-68],[128,-38],[130,0],[104,32],[60,46],[10,50],[-40,48],[-86,40]],30),'#fff',-3,-4,2.6,'#E4ECF1')+ic);
const simit=(k)=>G(0,0,k,O(0,0,46,'#C98236')+O(0,0,17,'#fff')+O(0,0,40,'none',0)+[...Array(26)].map((_,i)=>{const a=i*57/57.3,r=26+(i%3)*6;return rot(i*47,E(0,0,4.2,2.2,'#FBEBC2',1),r*Math.cos(a),r*Math.sin(a))}).join(''));
const sut=(k)=>G(0,0,k,D('M-24,-70H24L19,0Q0,6 -19,0Z','#EAF6FB')+D('M-22,-54H22L19,0Q0,6 -19,0Z','#fff',2)+E(0,-54,22,5,'#F4F1E8',2)+E(0,-70,24,5.5,'none',2.4));
L['T.D.2.4_O07_y']=()=>{let q=A.sinif({w:900,h:640,zy:380,duzen:3,renk:'mavi',yok:['pencere','raf','pano'],desen:'nokta'})+A.raf(20,396,230,330,4,{t:2})+A.pencere(330,70,150,170,{perde:'#F5C842'});
 q+=A.hali(450,622,860,190,['#6BAF5B','#F1E3C2','#F5C842']);
 q+=A.sanOn(210,560,1.15,'#D9A265');const o={x:210,y:562,s:.88,durus:'otur',otur:102,stil:'orgu',sac:'#7B4B2C',giysi:'#5FA552',hirka:'#F1E3C2',alt:'etek',altR:'#7A5FA0',yuz:'konus',goz:'asagi',dirsek:'asagi',sol:{hedef:[166,378],el:'kavra',aci:-40},sag:{hedef:[254,378],el:'kavra',aci:40}};
 const p=parcalar(o);q+=p.arka+p.govde+p.bas+G(210,372,1.02,kitapE(1,'#D94B45'))+p.kol;
 q+=minder(470,596,86,'#4F8FCB')+minder(712,600,92,'#F5C842');
 q+=kisi({x:470,y:590,s:.9,durus:'bagdas',golge:false,stil:'kut',sac:'#26211f',giysi:'#3F78B5',altR:'#59606E',yuz:'mutlu',bakis:[210,330]});
 q+=kisi({x:712,y:594,s:.94,durus:'bagdas',golge:false,stil:'kisa',giysi:'#D94B45',altR:'#4A5F86',yuz:'uzgun',don:.5,ly:-.8,dirsek:'yana',sol:{hedef:[696,520],el:'normal',aci:-80},sag:{hedef:[728,532],el:'normal',aci:80}});
 q+=O(742,300,9,'#fff')+O(750,274,14,'#fff')+balonD(730,150,1.12,G(-46,-18,1,simit(1))+G(62,16,1.15,sut(1)));
 return[900,640,q]};
L['T.D.2.4_O08_y']=()=>yan(3,450,.74,(i,w,h)=>{const zy=h*.6,c=w/2;const kt=A.koltuk(c-16,h-52,1.16,['#5F8F9E','#D9A03F','#8A6FAE'][i]);
 let q=A.oda({w,h,zy,duzen:9,renk:['mavi','seftali','yesil'][i],desen:['nokta','cizgi','lambri'][i]});
 const hp=RS(w-74,h-128,60,14,'#A8733F',3)+RS(w-66,h-114,8,70,'#8A5A34',1)+RS(w-30,h-114,8,70,'#8A5A34',1)+hoparlor(w-44,h-130,.86,'#4F8FCB')+ses(w-44,h-196,-90,3,14,13);
 const o={x:c-16,y:h-46,s:.9,durus:'otur',otur:116,golge:false};let p,ek='';
 if(i==0){q+=A.pencere(40,50,170,190,{dis:'kar',perde:'#D94B45'});p=parcalar({...o,stil:'at',sac:'#7B4B2C',giysi:'#F5C842',kol:'kisa',alt:'sort',altR:'#4A5F86',yuz:'zor',sol:{hedef:[c+20,h-252],el:'acik',aci:-120},sag:{hedef:[c-52,h-236],el:'acik',aci:120}});const b=nokta(o).bas;ek=[-1,1].map(a=>titre(b[0]+a*76,b[1]-20,60,a,'#4F8FCB',4)+titre(b[0]+a*92,b[1]-10,44,a,'#4F8FCB',4)).join('')}
 if(i==1){q+=A.resim(230,50,110,90,O(16,-14,9,'#FBD24A',2)+D('M-60,20C-30,-14 -6,0 10,14Q34,-6 70,20V60H-60Z','#8CC56C',2));p=parcalar(kulakTut({...o,x:c+10,stil:'dik',giysi:'#5FA552',altR:'#59606E',yuz:'aci',goz:'sik'}));}
 if(i==2){q+=A.pencere(40,60,130,150,{dis:'gece',perde:'#5F8F6A'});p=parcalar({...o,stil:'kut',sac:'#26211f',giysi:'#D9728A',altR:'#6A5A7E',yuz:'bagir',goz:'yari',egBas:-20,sol:{yer:[-24,100]},sag:{hedef:[c-2,h-256],el:'acik',aci:150}});}
 if(i==1){const k2=A.koltuk(c+10,h-90,1.1,'#D9A03F');const pp=parcalar(kulakTut({...o,x:c+10,y:h-84,s:.86,stil:'dik',giysi:'#5FA552',altR:'#59606E',yuz:'aci',goz:'sik'}));
  q+=A.hali(c,h-8,w*1.0,100,['#5AA6A6','#F1E3C2']);q+=k2.arka+pp.arka+pp.govde+pp.bas+k2.on+pp.kol+hp;
  const bb=parcalar({x:58,y:h-46,s:.78,yas:'yetiskin',govde:'yan',yon:1,eg:12,stil:'kisa',giysi:'#8D949B',altR:'#4A5F86',yuz:'normal',goz:'asagi',yakin:{hedef:[138,h-236],el:'tut'},uzak:{gizle:1}});
  q+=bb.arka+bb.govde+bb.bas+go(190,h-22,90,9)+ln(`M142,${h-240}L226,${h-36}`,13)+ln(`M142,${h-240}L226,${h-36}`,8,'#C9CDD1')+S(`M196,${h-20}L206,${h-42}H252L262,${h-20}Z`,'#3b434b')+ln(`M130,${h-232}C40,${h-250} 20,${h-120} 74,${h-60}`,12)+ln(`M130,${h-232}C40,${h-250} 20,${h-120} 74,${h-60}`,7,'#6E767E')+bb.kol+G(92,h-18,.92,S('M-62,0V-34C-62,-72 -20,-84 20,-80C54,-76 66,-50 66,-24V0Z','#D94B45')+R(-34,-60,40,16,'#fff',5,2.2)+O(-40,0,17,'#3b434b')+O(-40,0,6,'#C9CDD1',2)+O(44,2,13,'#3b434b')+O(44,2,5,'#C9CDD1',2))+titre(168,h-108,54,1,'#E0662F',4.5)+titre(34,h-116,50,-1,'#E0662F',4.5);return q}
 return q+kt.arka+p.arka+p.govde+p.bas+kt.on+p.kol+ek+hp},{et:n3});
