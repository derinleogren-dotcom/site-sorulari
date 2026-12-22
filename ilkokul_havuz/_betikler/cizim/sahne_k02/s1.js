const X=require('./p.js');const{P,Q,A,go,K,D,R,E,O,G,T,ln,rot,mir,koy,clip,S,rr,el,RS,ES,limb,scal,kisi,parcalar,bt,kis,bone,gozlukY,fon}=X;const L={};
L['FB.3.4.3_O10_y']=()=>{let q=A.sinif({duzen:3,renk:'krem',yok:['raf'],h:640,zy:380});
 q+=P.kutu(218,490,'#3F7FC4',1.02)+P.kutu(450,490,'#F2C531',1.02)+P.kutu(682,490,'#9AA2A9',1.02);
 const c=(x,o,n)=>kisi({x,y:612,s:.92,yuz:'mutlu',bakis:[450,250],...o,[x<450?'sol':'sag']:{hedef:[x+(x<450?-1:1)*76,316],el:'tut',aci:180,nesne:G(0,-24,1.15,n)}});
 q+=c(118,{stil:'kisa',giysi:'#D94B45',altR:'#4A5F86',sag:undefined},P.kagitTop())+c(334,{stil:'orgu',sac:'#7B4B2C',giysi:'#6BAF5B',alt:'etek',altR:'#5F6FA8'},P.kocan())+c(566,{stil:'kivir',giysi:'#EE8F3F',altR:'#6A5A4E'},P.pet(.8))+c(786,{stil:'kut',sac:'#2F2723',giysi:'#9A78BE',altR:'#3f4d63'},P.teneke());
 return[900,640,q]};
L['FB.3.4.3_T09_y']=()=>P.pan([0,1].map(i=>(w,h)=>{let q=R(0,0,w,h,i?'#B9DCA0':'#A5D286',0,0)+A.cim(w,0,h,34,'#8CC56C',i*3+4);const f=i?'#C98F52':'#DDB074';
 // sandalyeler
 const ch=(x,y,s)=>G(x,y,s,RS(-46,-30,92,60,i?'#8E6A4C':'#E9ECEE',8)+RS(-46,-38,92,16,i?'#7A5638':'#D5DADF',6));
 q+=ch(140,82,.9)+ch(294,82,.9);q+=R(46,392,22,70,koy(f,.7),0)+R(w-68,392,22,70,koy(f,.7),0)+D(`M66,96H${w-66}L${w-22},380H22Z`,f)+D(`M22,380H${w-22}V404H22Z`,koy(f,.84))+ln(`M58,150H${w-58}M50,206H${w-50}M42,262H${w-42}M33,320H${w-33}`,1.8,koy(f,.82))+ch(130,446,1.05)+ch(304,446,1.05);
 const tb=(x,y,k)=>i?E(x,y+4,46*k,22*k,'#000',0,'opacity=".14"')+ES(x,y,46*k,22*k,'#4F8FCB',-3,-4)+E(x,y,31*k,14*k,'#9CC4E8',2)+E(x,y,38*k,18*k,'none',1.8,'stroke-dasharray="4 5"'):E(x,y+3,46*k,21*k,'#000',0,'opacity=".12"')+D([...Array(24)].map((_,j)=>{const a=j*15/57.3,r=(j%2?.94:1);return`${j?'L':'M'}${(x+46*k*r*Math.cos(a)).toFixed(1)},${(y+21*k*r*Math.sin(a)).toFixed(1)}`}).join('')+'Z','#fff',2)+E(x,y,30*k,13*k,'#F1F3F5',1.8);
 const cat=(x,y,k)=>{const m=i?'#C3CAD0':'#fff';return G(x,y,k,S('M-3,30L-2.6,0H2.6L3,30Z',m,0,0,2)+S('M-8,-22V-4Q-8,2 0,2Q8,2 8,-4V-22L4,-22V-8H2V-22H-2V-8H-4V-22Z',m,0,0,1.8))};
 const cup=(x,y,k)=>i?G(x,y,k,S('M-15,-40H15L12,4Q0,9 -12,4Z','#E3F3F9',-4,0)+E(0,-40,15,4.5,'#F7FCFE',2)+ln('M-8,-30V-4',2.6,'#fff')):G(x,y,k,S('M-16,-42H16L11,4Q0,9 -11,4Z','#D94B45',-4,0)+E(0,-42,16,5,'#A9302C',2.2)+ln('M-14,-28Q0,-23 14,-28M-13,-16Q0,-11 13,-16',1.8,'#A9302C'));
 const pec=(x,y,k)=>G(x,y,k,D('M-20,-10L18,-14L22,12L-16,16Z','#F0D58E',2)+ln('M-18,-1L20,-5M-17,7L21,3',2,'#C99A3C'));
 for(const[x,y,k]of[[134,146,.92],[300,146,.92],[112,328,1.08],[322,328,1.08]]){const b=y<200;q+=tb(x,y,k)+(i?pec(x-62*k,y+2,k*.8):'')+cat(x-(i?60:60)*k,y-4,k*.95)+cup(x+52*k,y+(b?8:-22),k*.92)}
 if(!i)for(const[x,y]of[[150,232],[196,224],[240,232],[286,224]])q+=E(x,y+36,16,5,'#000',0,'opacity=".14"')+P.tr(x,y-6,P.pet(.86,1));
 else q+=E(w/2,268,44,10,'#000',0,'opacity=".14"')+G(w/2,266,1.25,ln('M28,-62C62,-66 60,-14 26,-16',11)+ln('M28,-62C62,-66 60,-14 26,-16',6,'#D9EEF6')+S('M-22,-80C-36,-50 -38,-6 -24,2Q0,8 24,2C38,-6 36,-50 24,-80L-30,-86Z','#E3F3F9',-5,0)+clip('M-22,-80C-36,-50 -38,-6 -24,2Q0,8 24,2C38,-6 36,-50 24,-80L-30,-86Z',D('M-50,-50H50V20H-50Z','#A9D8EF',1.8))+D('M-22,-80C-36,-50 -38,-6 -24,2Q0,8 24,2C38,-6 36,-50 24,-80L-30,-86Z')+ln('M-20,-40V-10',3,'#fff'));
 return q}),{lab:false,h:476});
L['FB.3.4.3_T11_y']=()=>{const bg=(w,h,u,dx)=>fon(A.okulBahcesi({w:620,h,duzen:u,zy:200,zeminR:'#A5D286'})+A.cim(620,210,h,30),dx);
 const bed=(w,h)=>S(`M10,${h-78}Q${w/2},${h-104} ${w-10},${h-78}L${w},${h-20}Q${w/2},${h-8} 0,${h-20}Z`,'#8A5E3C',0,-6);
 return P.pan([(w,h)=>{let q=bg(w,h,1,170)+bed(w,h);const y=h-34;q+=P.dBitki(w/2,y-34,1.35,5)+S(`M${w/2-44},${y-24}C${w/2-34},${y-50} ${w/2+34},${y-50} ${w/2+44},${y-24}Q${w/2},${y-14} ${w/2-44},${y-24}Z`,'#4A3222',-3,-3)+[[-24,-30],[-4,-38],[18,-32],[4,-26]].map(([a,b])=>O(w/2+a,y+b,3,'#7B5638',1)).join('');
  const ku=rot(62,D('M-4,-60H4V-14H-4Z','#C98F52',2)+S('M-13,-16H13V8Q0,28 -13,8Z','#9AA3AA',-3,0)+S('M-12,2Q0,-10 12,2Q0,22 -12,2Z','#4A3222',-2,-2,1.8));
  q+=kisi({x:58,y:h-22,s:.8,durus:'diz',yon:1,stil:'at',sac:'#7B4B2C',giysi:'#F2C531',altR:'#4F7FB5',ly:.8,don:.8,yakin:{hedef:[92,y-86],el:'tut',nesne:ku}})+kisi({x:w-56,y:h-22,s:.8,durus:'diz',yon:-1,stil:'kisa',giysi:'#4F8FCB',altR:'#6A5A4E',ly:.8,don:-.8,yakin:{hedef:[w/2+38,y-36],el:'normal',aci:40},uzak:{hedef:[w/2+48,y-46],el:'normal'}});return q},
 (w,h)=>{let q=bg(w,h,2,0);const p=(x,y,a,c)=>rot(a,D('M-13,-3Q0,-14 13,-3Q8,8 -2,5Q-12,6 -13,-3Z',c,2)+ln('M-7,-2Q0,-7 7,-2',1.6,koy(c,.75)),x,y);
  const ar=p(-60,-100,10,'#F2A93B')+p(-26,-104,-20,'#EE8F3F')+p(12,-100,30,'#F2A93B')+G(44,-104,.6,P.kocan())+p(66,-98,-10,'#D9782E');
  q+=P.kompost(w-116,h-40,.95,0,ar);
  q+=kisi({x:58,y:h-30,s:.9,govde:'yan',yon:1,stil:'orgu',sac:'#3b2a20',giysi:'#D9728A',altR:'#5F6FA8',ly:.6,eg:6,yakin:{hedef:[w-128,h-232],el:'normal',aci:-20},uzak:{hedef:[w-162,h-226],el:'normal',aci:-20}});
  q+=p(w-130,h-196,30,'#F2A93B')+p(w-160,h-182,-30,'#EE8F3F')+G(w-104,h-184,.72,rot(24,P.kocan()))+p(w-136,h-164,70,'#D9782E');return q},
 (w,h)=>bg(w,h,1,60)+P.kompost(w/2,h-60,1.18,1)],{lab:['1. resim','2. resim','3. resim']})};
// kuş yuvası (0,0 taban ortası)
const yuva=(c,cat,k=1)=>G(0,0,k,RS(-40,-88,80,88,c,2,-8,0)+S('M-56,-84L0,-130L56,-84L48,-76L0,-114L-48,-76Z',cat,-3,-3)+D('M-40,-82L0,-114L40,-82Z',c,0)+O(0,-56,14,'#4A3222')+RS(-3,-34,6,14,'#8A5A34',1,0,0,2)+ln('M-40,-26H-20M22,-14H40',1.6,koy(c,.7)));
P.yuva=yuva;
L['HB.3.1.1_O01_y']=()=>{let q=A.okulBahcesi({duzen:2,zy:330,h:640,zeminR:'#A5D286',bina:'#F0C5A8'})+A.cim(900,340,640,24);const y=622,s=.98;
 const k1={x:170,y,s,stil:'kuyruk',gozluk:1,sac:'#7B4B2C',giysi:'#6BAF5B',ly:.8,don:.15,yuz:'mutlu',dirsek:'asagi',sag:{kalem:[196,468],kalemRenk:'#F2C531',kalemAci:30},sol:{hedef:[128,452],el:'normal',aci:0}};
 const k2={x:456,y,s,stil:'kisa',giysi:'#4F8FCB',onluk:'#9AA3AA',ly:.7,don:-.2,yuz:'normal',sag:{hedef:[592,338],el:'tut',aci:150,nesne:rot(-58,RS(-5,-72,10,84,'#C98F52',2)+S('M-26,-92H20Q28,-92 28,-84V-70H-26Z','#7F8990',-3,-3))},sol:{hedef:[420,410],el:'normal',aci:-20}};
 const k3={x:738,y,s,stil:'uzun',sac:'#2F2723',giysi:'#F5C842',onluk:'#D94B45',ly:.6,don:-.3,yuz:'mutlu',sol:{hedef:[668,392],el:'tut',aci:60,nesne:rot(-62,P.firca('#4F8FCB',66))},sag:{hedef:[760,436],el:'normal',aci:0}};
 const m=A.masa(450,430,860,96,96,'#D9A265')+G(168,470,1.15,D('M-62,-26H62L76,30H-76Z','#fff',2.2)+D('M-24,24V0L2,-20L28,0V24Z','none',2.4,'#4F8FCB')+O(2,6,6,'none',2.2,'')+ln('M-2,16H8',2,'#4F8FCB'))+rot(-14,RS(-54,-8,108,16,'#F5C842',2,0,-3)+ln([...Array(10)].map((_,i)=>`M${-46+i*10},-8v${i%2?5:8}`).join(''),1.6),160,506)
  +go(462,494,58,8)+P.tr(462,492,yuva('#E3B988','#C98F52',1.05))+ln('M504,404V384',4,'#59626B')+ln('M498,383h12',4,'#59626B')
  +go(644,494,52,8)+P.tr(644,492,yuva('#5B9BD5','#3F7FC4',.95))+P.boya(790,488,'#4F8FCB',.95);
 return[900,640,q+P.masada([k1,k2,k3],m)]};
const havuz=(w,h,zy,s2,o={})=>{let q=A.duvar(w,h,zy,'#DCEFF5','#E6E0D2',{desen:'karo',ah:zy,zemin:'karo'});q+=A.pencere(w*.1,36,w*.32,zy*.4,{dis:'yaz',cam:1})+A.pencere(w*.58,36,w*.32,zy*.4,{dis:'yaz'});return q};
const su=(w,h,y,o={})=>R(-5,y-16,w+10,16,'#F7FAFB',0,2.2)+R(-5,y,w+10,h-y+5,'#6FBFE3',0)+ln([...Array(26)].map((_,i)=>{const x=(i*97)%w-20,yy=y+18+(i*53)%(h-y-20);return`M${x},${yy}q10,-8 20,0t20,0`}).join(''),2.4,'#BFE6F7');P.su=su;
const kulvar=(w,y)=>ln(`M-5,${y}Q${w/2},${y+8} ${w+5},${y}`,3)+[...Array(Math.ceil(w/22))].map((_,i)=>E(i*22+8,y+6*Math.sin(Math.PI*(i*22+8)/w)*.7,10,5.5,i%2?'#fff':'#D94B45',1.8)).join('');
L['HB.3.1.1_O02_y']=()=>P.pan([(w,h)=>{const y=190;let q=havuz(w,h,y-20)+su(w,h,y);
 const yuz=(x,yy,s,c,o={},ko)=>{const p={x,y:yy,s,govde:'yan',yon:1,eg:52,stil:'kel',giysi:'#F8D3AE',kol:'kolsuz',golge:false,egBas:-26,don:.25,...o};const a=parcalar(p);const wl=o.wl;return clip(`M-20,-50H${w+20}V${wl}Q${x+60*s},${wl+12} ${x-20},${wl}H-20Z`,a.arka+a.govde+a.bas+bt(p,bone(c)+gozlukY(4))+a.kol)+ln(`M${x-60*s},${wl+4}q${14*s},-9 ${28*s},0t${28*s},0t${28*s},0t${28*s},0t${28*s},0t${28*s},0`,4,'#fff')};
 q+=kulvar(w,222);
 q+=yuz(70,332,.46,'#F5C842',{wl:236,yuz:'zor',yakin:{hedef:[116,182],el:'normal'}})+kulvar(w,262)+yuz(56,408,.52,'#6BAF5B',{wl:302,yuz:'zor',yakin:{hedef:[116,246],el:'normal'}});
 q+=kulvar(w,322);
 const wl=430;q+=ln('M40,440q12,-10 24,0t24,0M66,416q12,-10 24,0t24,0',5,'#fff')+[[150,398],[132,414],[166,386],[118,392],[142,376]].map(([a,b])=>P.damla(a,b,1.1)).join('');
 q+=yuz(96,640,1.12,'#D94B45',{wl,yuz:'guler',yakin:{hedef:[392,404],el:'normal',aci:-75},uzak:{hedef:[330,450],el:'normal'}});return q},
 (w,h)=>{const zy=300;let q=havuz(w,h,zy)+su(w,h,392);
  // tramplen
  q+=RS(20,330,30,60,'#9AA3AA',2)+RS(120,330,30,60,'#9AA3AA',2)+RS(-10,316,250,16,'#EDF2F5',4,0,-6)+R(180,316,60,16,'#4F8FCB',3,2.2);
  const c={x:206,y:316,s:.62,govde:'yan',yon:1,stil:'kel',giysi:'#F8D3AE',kol:'kolsuz',alt:'sort',altR:'#4F8FCB',ayakTip:'ciplak',yuz:'korkmus',ly:.9,don:.9,hip:[-16,-138],eg:16,diz:[[16,-78],[24,-74]],ayak:[[-6,-8],[6,-8]],golge:false,yakin:{hedef:[232,192],el:'normal',aci:60},uzak:{hedef:[244,188],el:'normal'}};
  q+=kis(c,{kafa:bone('#D94B45')+S('M-44,-36Q0,-58 44,-36L44,-22Q0,-42 -44,-22Z','#4F8FCB',-2,-2,2.2)});
  q+=ln('M168,268q-7,-6 0,-12t0,-12M160,300q-7,-6 0,-12M254,268q7,-6 0,-12t0,-12',3,'#7B8894');
  q+=kisi({x:70,y:384,s:.66,yas:'yetiskin',stil:'at',sac:'#7B4B2C',giysi:'#F2A93B',altR:'#3f4d63',yuz:'guler',bakis:[206,120],sag:{hedef:[140,230],el:'avuc'}});
  return q}],{lab:false,h:500});
const telon='';
L['HB.3.1.1_O04_y']=()=>{const oda=(w,h,i)=>{let q=fon(A.oda({w:700,h,zy:310,duzen:1,renk:'seftali',yok:['saksi'],perde:'#6E9BC8',desen:'cizgi'}),i?250:40);return q+A.hali(w/2,h-6,w*.95,130,['#5F8F6A','#F1E3C2','#C0504A'])};
 const nine={yas:'yasli',ortu:'#B7799A',giysi:'#7D8FB8',hirka:'#F5E9D6',alt:'etek',altR:'#5A4E6E',sac:'#C9CDD1',kas:'#aaa',ayakTip:'terlik',ayakkabi:'#8E5A34',gozluk:1};
 const kiz={stil:'orgu',sac:'#5b3a24',giysi:'#5FA552',alt:'elbise',toka:'#F5C842'};
 return P.pan([(w,h)=>{let q=oda(w,h,0);const kt=A.koltuk(292,h-34,1.02,'#7E9B6E');
  const a={...nine,x:292,y:h-28,s:.88,durus:'otur',otur:112,yuz:'saskin',dirsek:'asagi',bakis:[250,300],sag:{hedef:[318,336],el:'normal'},sol:{hedef:[262,284],el:'tut',aci:150,nesneUst:'',nesne:rot(-10,P.tel(1.25),0,-18)}},b={...kiz,x:118,y:h-26,s:.92,yuz:'guler',bakis:[250,270],sag:{hedef:[218,268],el:'isaret',aci:-90}};
  const p=parcalar(a),r=parcalar(b);return q+kt.arka+p.arka+p.govde+p.bas+kt.on+r.arka+r.govde+r.bas+p.kol+r.kol},
 (w,h)=>{const ayna=s=>`<g transform="translate(${w},0) scale(-1,1)">${s}</g>`;let q=oda(w,h,1);let q0=q;q='';const kt=A.koltuk(140,h-34,1.02,'#7E9B6E');const sis=(x,y,a)=>rot(a,ln('M0,44V-52',5.4)+ln('M0,44V-52',2.8,'#DDE2E6')+O(0,44,4.5,'#F5C842',1.8),x,y);
  const ay=h-28;const a={...nine,x:140,y:ay,s:.88,durus:'otur',otur:112,yuz:'guler',bakis:[300,240],dirsek:'asagi',sol:{hedef:[110,290],el:'tut',aci:-60},sag:{hedef:[172,286],el:'tut',aci:60}};
  const p=parcalar(a);const cd='M-26,0H26V96C10,100 0,92 -10,98L-26,94Z',orgu=clip(cd,D(cd,'#D94B45',0)+ln([...Array(8)].map((_,i)=>`M-28,${8+i*12}q5,6 10,0t10,0t10,0t10,0t10,0t10,0`).join(''),2.2,'#A9302C'))+D(cd);
  q+=kt.arka+p.arka+p.govde+p.bas+kt.on+P.tr(142,282,orgu)+sis(118,276,48)+sis(166,276,-48)+p.kol;
  const by=h-28,b={...kiz,x:338,y:by,s:.9,yuz:'dusun',goz:'asagi',ly:.6,don:-.35,dirsek:'asagi',sol:{hedef:[306,262],el:'tut',aci:-50},sag:{hedef:[370,262],el:'tut',aci:50}};
  const c=parcalar(b);const dol='M314,262C300,240 350,232 352,254C356,276 312,286 318,266C326,246 366,262 350,276C334,292 308,270 330,252C350,240 372,270 344,286';
  q+=c.arka+c.govde+c.bas+sis(314,258,40)+sis(362,258,-40)+ln(dol,7)+ln(dol,3.6,'#D94B45')+ln('M344,286C330,330 388,350 372,400C366,430 340,440 326,440',6.4)+ln('M344,286C330,330 388,350 372,400C366,430 340,440 326,440',3.4,'#D94B45')+c.kol+go(300,h-24,30,6)+P.tr(300,h-46,O(0,0,24,'#D94B45')+ln('M-18,-14Q4,-14 18,14M-23,0Q-2,2 8,22M-8,-22Q16,-16 23,4',2.2,'#A9302C'));return q0+ayna(q)}],{lab:false,h:500})};
const pist=(w,h,zy)=>{let q=R(0,0,w,h,'#CDEBFA',0,0)+A.bulut(w*.5,50,.7)+A.tepe(w,zy-10,h,'#93C98A',20)+[30,110,190,270].map((x,i)=>A.agac(x,zy,.7+i%2*.15)).join('')+R(-5,zy,w+10,h-zy+5,'#C8674A',0,2.4);return q+ln([.18,.42,.72].map(t=>`M-5,${zy+(h-zy)*t}H${w+5}`).join(''),4,'#fff')+R(-5,zy-3,w+10,8,'#A5D286',0,2)};P.pist=pist;
P.fmak=(k=1)=>G(0,0,k,RS(-34,-22,68,46,'#3b4248',6)+R(-14,-31,24,11,'#59626B',2,2.2)+O(0,1,17,'#C3CAD0',2.4)+O(0,1,11,'#4F6F94',2)+O(-3,-3,3.4,'#fff',0)+R(20,-17,8,6,'#F5C842',1,1.6));
P.kediR=G(0,0,1,S('M-20,18C-26,-6 -14,-16 0,-16C14,-16 26,-6 20,18Z','#F2A354',-2,-2,1.8)+S('M-16,-30L-14,-44L-5,-36H5L14,-44L16,-30C18,-18 8,-12 0,-12C-8,-12 -18,-18 -16,-30Z','#F2A354',-2,-2,1.8)+O(-6,-27,1.8,'#222',0)+O(6,-27,1.8,'#222',0)+ln('M-3,-20q3,3 6,0M-10,-21h-10M10,-21h10',1.5)+ln('M20,12C34,12 32,-4 26,-8',4,'#F2A354'));
L['HB.3.1.1_O14_y']=()=>P.pan([(w,h)=>{let q=fon(A.park({w:600,h,duzen:2,yok:['cicek'],zy:230}),300);q+=P.cicek(w-34,h-24,1.75,'#D94B45');const o={x:72,y:h-24,s:.86,govde:'yan',yon:1,eg:12,stil:'kisa',giysi:'#5FA552',kol:'kisa',altR:'#4A5F86',yuz:'mutlu',ly:.5,don:.8,yakin:{hedef:[122,h-292],el:'tut',aci:170},uzak:{hedef:[136,h-290],el:'tut'}};return q+kis(o,{orta:rot(16,G(0,0,.82,RS(-26,-22,46,46,'#3b4248',6)+R(-14,-31,22,11,'#59626B',2,2.2)+RS(18,-15,22,30,'#C3CAD0',3)+RS(38,-18,9,36,'#59626B',3)+ln('M47,-12Q51,0 47,12',3,'#8CCBEE')),118,h-318)})},
 (w,h)=>{let q=fon(A.oda({w:600,h,duzen:2,renk:'lila',zy:280}),330)+A.sanOn(w/2,h-20,.9);const o={x:w/2,y:h-20,s:.88,durus:'otur',otur:96,stil:'kut',sac:'#7B4B2C',giysi:'#F5C842',kol:'kisa',yuz:'mutlu',goz:'asagi',ly:.6,dirsek:'asagi',sag:{kalem:[126,h-138],kalemRenk:'#4F8FCB',kalemAci:28},sol:{hedef:[70,h-122],el:'normal'}};return q+P.masada([o],A.masa(w/2,h-158,w+10,66,100,'#C98F52')+G(w/2,h-122,1.15,D('M-72,26L-66,40H66L72,26Z','#D94B45',2.2)+[0,1,2].map(i=>D(`M-70,${28-i*3}L-2,${22-i*3}L70,${28-i*3}`,'none',1.4)).join('')+D('M-58,-22L-2,-26V18L-70,22Z M-2,-26L54,-22L66,22L-2,18Z','#fff',2.2)+ln([0,1,2,3,4].map(i=>`M${-52-i*2},${-15+i*7}q5,-4 10,0t10,0t10,0t10,0`+(i<3?`M8,${-15+i*7}q5,-4 10,0t10,0t10,0`:'')).join(''),2)))},
 (w,h)=>pist(w,h,250)+ln(`M16,${h-190}h26M8,${h-160}h30M18,${h-120}h20`,4,'#fff')+kisi({x:112,y:h-40,s:.9,durus:'kos',yon:1,stil:'dik',sac:'#5b3a24',giysi:'#EE8F3F',kol:'kisa',alt:'sort',altR:'#4A5F86',yuz:'guler',ayakkabi:'#D94B45'}),
 (w,h)=>{let q=fon(A.sinif({w:600,h,duzen:3,renk:'yesil',zy:280}),10)+A.sanOn(w/2,h-20,.9,'#4F8FCB');const o={x:w/2,y:h-20,s:.88,durus:'otur',otur:96,stil:'at',sac:'#2F2723',giysi:'#4F8FCB',kol:'kisa',yuz:'guler',goz:'asagi',ly:.6,dirsek:'asagi',sag:{kalem:[140,h-126],kalemRenk:'#EE8F3F',kalemAci:28},sol:{hedef:[60,h-112],el:'normal'}};return q+P.masada([o],A.masa(w/2,h-158,w+10,72,96,'#DDB074')+D(`M54,${h-154}H162L176,${h-92}H40Z`,'#fff',2.2)+G(108,h-116,.95,`<g transform="scale(1,.8)">${P.kediR}</g>`)+P.kalemler(196,h-120,.62))}],{h:460});
module.exports={L};
