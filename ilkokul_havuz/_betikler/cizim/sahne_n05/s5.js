const c=require('./c.js');const{A,Q,K,D,R,E,O,G,T,ln,rot,mir,koy,clip,S,rr,el,RS,ES,limb,scal,kisi,parcalar,nokta,bebek,go,C,k,p,n,Y,yt,dede,nine,all,pan,r3,r2,kay,ses,J,H,o18:{N:N18},o6:{N:N6},n3,N1}=c;require('./s1.js');require('./s2.js');require('./s3.js');
const L={};
L['HB.2.3.2_T37_y']=()=>{const w=1000,h=640;let q=R(0,0,w,h,'#CDEBFA',0,0)+A.bulut(850,70,.8)+A.tepe(w,290,h,'#97C97C',24)+A.agac(900,330,1.2);
 q+=RS(-20,40,640,290,'#F6E2B8',0,-20,0)+S('M-60,46H640L590,-30H-60Z','#C9553F',0,-3)+R(-5,322,w+10,h,'#A5D286',0,2.4)+A.cim(w,330,h,24,'#A5D286',5)+A.agac(900,336,1.2);
 // pencere: açık kanatlar
 q+=R(196,86,300,206,'#fff',3)+clip(rr(208,98,276,182,2),R(200,90,300,200,'#DCEBF5',0,0)+[0,1,2,3,4,5].map(i=>R(210+i*52,90,24,200,'#CFE2EF',0,0)).join('')+D('M346,98V126','none',3)+ln('M306,128H386',3)+[[306,'#D94B45'],[346,'#F5C842'],[386,'#5FA552']].map(([x,f])=>ln(`M${x},128V146`,2)+O(x,154,9,f,2)).join('')
  // bebek + beşik
  +RS(236,196,220,20,'#fff',8)+bebek({x:352,y:200,s:1,yon:1,giysi:'#F3B7C0',yuz:'huzur',aci:0})+RS(222,170,16,120,'#B97F48',4)+RS(458,170,16,120,'#B97F48',4)+RS(222,230,252,12,'#B97F48',3)+[0,1,2,3,4,5,6,7,8].map(i=>RS(248+i*24,238,8,60,'#C98F52',2,-2,0,2)).join(''))+D(rr(208,98,276,182,2));
 q+=D('M208,94L140,74V300L208,284Z','#fff')+D('M200,106L150,92V282L200,270Z','#CFEAF4',2.2)+D('M484,94L552,74V300L484,284Z','#fff')+D('M492,106L542,92V282L492,270Z','#CFEAF4',2.2)+RS(184,286,324,14,'#fff',3);
 q+=k('defne',{x:140,y:604,s:.86,yuz:'normal',don:.6,ly:.4,bakis:[520,520],kollar:'arkada'});
 // örtü + 3 oyuncak
 q+=D('M300,470H930L980,610H250Z','#F29BB2')+D('M322,482H908L946,598H284Z','none',3,'#fff');
 q+=N6.davul(400,566,1.75)+rot(62,ln('M-40,0H40',8)+ln('M-40,0H40',4,'#C98F52')+O(42,0,6,'#C98F52',2),318,540).replace(/^/,'')+rot(20,ln('M-40,0H40',8)+ln('M-40,0H40',4,'#C98F52')+O(42,0,6,'#C98F52',2),478,576);
 // yarım yapboz
 const pz=(x,y,f,a=0)=>rot(a,D('M0,0H14C10,-9 26,-9 22,0H36V12C45,8 45,24 36,20V34H22C26,25 10,25 14,34H0V20C9,24 9,8 0,12Z',f,2.2),x,y);
 q+=D('M548,500H706L722,574H534Z','#fff')+clip('M548,500H706L722,574H534Z','')+pz(556,504,'#8CCBEE')+pz(592,504,'#8CCBEE')+pz(628,504,'#FBD24A')+pz(552,538,'#8CC56C')+pz(588,538,'#D94B45')+pz(652,546,'#5FA552',18)+pz(700,560,'#4F8FCB',-24)+pz(664,498,'#EE8F3F',30);
 // boya kalemi kutusu + resim kağıdı
 q+=D('M826,500H906L922,560H816Z','#fff')+ln('M838,546q8,-28 20,-26t16,18t22,-14',2.4,'#5FA552')+O(888,512,6,'#F5C842',1.8)+['#D94B45','#EE8F3F','#F5C842','#5FA552','#4F8FCB','#9A78BE'].map((f,i)=>S(`M${752+i*13},${524}V${500}l5.5,-13l5.5,13V524Z`,f,-2,0,2)+D(`M${755+i*13},${493}l2.5,-6l2.5,6Z`,'#fff',1)).join('')+RS(746,520,90,56,'#EE8F3F',4)+O(791,548,14,'#fff',2)+ln('M783,554l14,-12',4,'#4F8FCB');
 return[w,h,q]};
L['HB.2.3.2_T38_y']=()=>{const w=1040,h=620;let q=R(0,0,w,h,'#38304a',0,0)+[...Array(9)].map((_,i)=>R(20+i*120,0,60,250,'#40375a',0,0)).join('')+D('M470,0H570L1040,250H0Z','#5a5175',0)+RS(482,-6,76,36,'#1f1a2b',4)+O(520,24,9,'#FBE28A');
 const f='#A83732';const sr=(y,s,X)=>X.map(x=>{const t=c.kolS(x,y,s,f);return t.arka+t.on}).join('');
 q+=R(-5,250,w+10,h,'#4a3f55',0)+sr(330,.72,[60,176,292,408,524,640,756,872,988])+R(-5,330,w+10,h,'#54475f',0)+sr(424,.86,[-10,132,274,416,558,700,842,984,1126])+R(-5,424,w+10,h,'#5f5069',0);
 const X=[112,316,520,724,928];X.forEach(x=>{const t=c.kolS(x,582,1.2,'#D94B45');q+=t.arka+t.on});
 const b={y:604,s:.88,durus:'otur',otur:114,golge:false};
 q+=k('elif',{...b,x:X[0],yuz:'mutlu',altR:'#5FA552',giysi:'#F2E3C0'})+k('zeynep',{...b,x:X[2],yuz:'mutlu'})+k('mert',{...b,x:X[4],yuz:'mutlu'});
 const ko={...C.kerem,...b,x:X[1]},kb=nokta(ko).bas;const z={...ko,yuz:'guler',sag:{hedef:[kb[0]+48,kb[1]+16],el:'tut',aci:180,nesne:rot(6,H.telefon(1.2),-4,-6),dirsek:'asagi'}};const ag=nokta(ko).agiz;
 q+=kisi(z)+G(ag[0],ag[1]-2,.9,D('M-16,-8Q0,-4 16,-8Q18,18 0,20Q-18,18 -16,-8Z','#8E3B34',2.4)+E(0,13,8,5,'#E0857C',0)+D('M-12,-6Q0,-3 12,-6L10,-2H-10Z','#fff',0))+ses(X[1]-62,kb[1]+10,.7,-1,'#F5C842');
 q+=c.nese('yusuf',{x:X[3],y:506,s:.86,golge:false,sol:{hedef:[X[3]-92,66],el:'acik',aci:170},sag:{hedef:[X[3]+92,66],el:'acik',aci:-170}});
 return[w,h,q]};
L['HB.2.3.2_T42_y']=()=>{const w=1000,h=640;let q=R(0,0,w,h,'#F6D9DF',0,0)+R(0,0,w,40,'#D9728A',0);
 // vitrin
 q+=R(30,110,330,290,'#fff',4)+R(44,124,302,262,'#FBF1DD',0,2.4)+RS(44,250,302,12,'#C98F52',0)+RS(44,372,302,14,'#C98F52',0);
 const pasta=(x,y,f,s=1)=>G(x,y,s,E(0,0,46,7,'#EDF2F5')+S('M-36,-2V-34H36V-2Q0,6 -36,-2Z','#FBE9C9',-4,0)+S('M-36,-26V-40Q0,-50 36,-40V-26q-6,10 -12,0t-12,0t-12,0t-12,0t-12,0t-12,0Z',f,-3,-2)+O(0,-50,7,'#D94B45',2));
 q+=pasta(110,244,'#F29BB2',1.1)+pasta(276,244,'#8A5A34',1.1)+pasta(90,364,'#fff',.95)+pasta(194,364,'#F5C842',.95)+pasta(298,364,'#8CC56C',.95)+ln('M64,200l50,-60M80,216l40,-48',4,'#fff');
 q+=[0,1,2,3,4,5,6,7].map(i=>D(`M${14+i*46},58H${60+i*46}V104Q${37+i*46},124 ${14+i*46},104Z`,i%2?'#fff':'#D94B45')).join('');
 q+=R(-5,440,w+10,h,'#D6D0C6',0)+ln('M0,510H1000M0,576H1000M200,440L130,640M420,440L390,640M620,440L640,640M840,440L910,640',1.5,'#BDB6AA');
 q+=RS(446,70,300,372,'#A8733F',3)+R(472,96,190,346,'#F9E8C8',0,2.4)+D('M662,96L740,60V478L662,442Z','#A8733F')+D('M676,120L726,98V330L676,336Z','#CFEAF4',2.2)+O(684,372,5,'#F5C842',2)+RS(486,150,110,14,'#C98F52',2)+pasta(540,148,'#F29BB2',.8)+R(472,436,190,14,'#A9A08F',0,2);
 // adam
 const m={x:560,y:540,s:.86,yas:Y,stil:'kisa',sac:'#46342A',giysi:'#4F7FC0',altR:'#4B535B',yuz:'zor',don:.5};const g=nokta(m);
 const z=parcalar({...m,sol:{hedef:[478,346],el:'kavra',aci:-120,yalnizEl:0},sag:{hedef:[646,346],el:'kavra',aci:120}});const el2=parcalar({...m,sol:{hedef:[478,346],el:'kavra',aci:-120,yalnizEl:1},sag:{hedef:[646,346],el:'kavra',aci:120,yalnizEl:1}}).kol;
 const kx=562,ky=344,ag=g.agiz[1];q+=z.arka+z.govde+z.bas+z.kol+RS(kx-98,ag+14,196,ky-ag-14,'#fff',4,-8,-4)+D(`M${kx-10},${ag+14}h20V${ky}h-20Z`,'#F29BB2',2)+S(`M${kx},${ag+16}C${kx-44},${ag-16} ${kx-50},${ag+18} ${kx},${ag+16}C${kx+44},${ag-16} ${kx+50},${ag+18} ${kx},${ag+16}Z`,'#F29BB2',-2,-2)+el2;
 q+=k('elif',{x:800,y:614,s:.92,govde:'yan',yon:-1,yuz:'saskin',don:-.7,bakis:[580,260]});
 return[w,h,q]};
const mrk=(w,h,zy,o={})=>{let q=R(0,0,w,h,'#F3F1EA',0,0)+[0,1,2,3].map(i=>RS(120+i*260,16,130,14,'#fff',3,0,0)).join('')+R(-5,zy,w+10,h,'#DCE0E3',0,2.4)+ln([...Array(15)].map((_,i)=>`M${w/2+(i-7)*w/12},${zy}L${w/2+(i-7)*w/5},${h}`).join('')+[.2,.5].map(t=>`M0,${zy+(h-zy)*t}H${w}`).join(''),1.5,'#C3C9CE');return q};
const reyon=(x,y,w,h,kat,t,bos=[])=>{const r=A.rast(t*31+7),cs=['#D94B45','#4F8FCB','#F5C842','#6BAF5B','#EE8F3F','#9A78BE','#5AA6A6'];let q=RS(x,y-h,w,h,'#B8C1C8',2,-8,0)+R(x+8,y-h+8,w-16,h-12,'#8A949C',0,2);const b=(h-12)/kat;for(let i=0;i<kat;i++){const yy=y-h+8+b*(i+1)-8;if(!bos.includes(i)){let a=x+14,n=0;while(a<x+w-34){const g=20+r()*12,hh=b*(.5+r()*.25),f=cs[(i*3+(r()*7|0))%7],tp=(i+t)%3;q+=tp==0?RS(a,yy-hh,g,hh,f,2,-3,0,2)+R(a+3,yy-hh*.65,g-6,hh*.3,'#fff',1,0):tp==1?RS(a+g*.3,yy-hh-3,g*.4,10,'#fff',2,0,0,1.8)+RS(a,yy-hh*.85,g,hh*.85,f,6,-3,0,2):RS(a,yy-hh*.8,g,hh*.8,f,g/3,-3,0,2)+ln(`M${a},${yy-hh*.4}h${g}`,3,'#fff');a+=g+5}}q+=RS(x,yy,w,8,'#DCE2E6',1,0,-2,2.2)}return q};c.mrk=mrk;c.reyon=reyon;
L['HB.2.3.2_T43_y']=()=>{const w=1000,h=640;let q=mrk(w,h,390)+reyon(20,400,300,320,4,2)+reyon(336,400,300,320,4,5,[1,2])+reyon(652,400,330,320,4,8);
 q+=[[352,206],[400,206]].map(([x,y])=>RS(x,y-42,40,42,'#D9A860',2,-4,-2)).join('');
 const kt=(x,y,a,s=1)=>rot(a,RS(-30*s,-26*s,60*s,52*s,'#D9A860',3,-6,-5)+R(-6*s,-26*s,12*s,52*s,'#F1E3C2',0,1.8),x,y);
 q+=go(470,520,200,26)+kt(400,476,0)+kt(470,470,-14)+kt(540,478,10)+kt(436,432,8,.9)+kt(366,540,-22)+kt(452,540,16)+kt(536,546,-6)+kt(606,532,30);
 const y={x:232,y:612,s:.92,yuz:'saskin',don:.7,bakis:[470,500]};const m=n('yusuf',y).agiz;
 q+=kisi({x:108,y:586,s:.68,stil:'kuyruk',sac:'#A8733F',giysi:'#5B9BD5',alt:'elbise',altR:'#5B9BD5',yuz:'uzgun',don:.6,bakis:[470,500]});
 q+=k('yusuf',{...y,sag:{hedef:[m[0]+4,m[1]+4],el:'normal',aci:160,dirsek:'asagi'}});
 q+=yt({x:838,y:596,s:.84,durus:'yuru',yon:-1,stil:'topuz',sac:'#46342A',giysi:'#fff',yelek:'#5FA552',altR:'#4B535B',yuz:'normal',don:-.8,bakis:[240,320]});
 return[w,h,q]};
L['HB.2.3.2_T44_y']=()=>{const w=1100,h=620;let q=R(0,0,w,h,'#E9E4D8',0,0)+R(0,0,w,34,'#C9BFA8',0)+R(0,330,w,120,'#CDBFA2',0,2.2)+R(0,440,w,h,'#8C7B6B',0);
 q+=[20,386,752].map((x,i)=>{const d=rr(x,60,328,200,18);return clip(d,`<g transform="translate(${x},60)">`+A.park({w:328,h:210,zy:130,duzen:i+1,yok:['yol','cicek']})+'</g>')+D(d,'none',11)+D(d,'none',6,'#B9B09A')}).join('')+[368,734].map(x=>RS(x-9,34,18,410,'#B9B09A',2)).join('');
 const st=(x,f)=>{const t=c.kolS(x,560,1.08,f);return t.arka+t.on};const f='#3E7A72';
 const X=[[98,264],[464,630],[830,996]];X.flat().forEach(x=>q+=st(x,f));
 const co={y:584,s:.8,durus:'otur',otur:112,golge:false},ye={y:584,s:.8,yas:Y,durus:'otur',otur:118,golge:false};
 // sol
 q+=kisi({...co,x:98,stil:'kivir',sac:'#46342A',giysi:'#EE8F3F',altR:J,yuz:'guler',don:-.2,sol:{hedef:[62,346],el:'tut',aci:180,nesne:H.telefon(1.25)},})+ses(92,318,.62,1)+ses(32,318,.62,-1);
 q+=yt({...ye,x:264,stil:'kisa',sac:'#46342A',biyik:1,giysi:'#6A7FB0',altR:'#4B535B',yuz:'aci',goz:'acik',don:-.8});
 // orta
 const zo={...C.zeynep,...co,x:464,yuz:'huzur'},zb=nokta(zo).bas;q+=kisi(zo)+G(zb[0],zb[1]-4,.8,ln('M-50,8C-58,-90 58,-90 50,8',13)+ln('M-50,8C-58,-90 58,-90 50,8',8,'#D94B45')+RS(-64,-14,24,42,'#D94B45',9)+RS(40,-14,24,42,'#D94B45',9));
 const kd=parcalar({...ye,x:630,stil:'uzun',sac:'#A8733F',giysi:'#D9728A',altR:'#5B6670',yuz:'mutlu',goz:'asagi',ly:.5,sol:{hedef:[592,424],el:'kavra',aci:-40},sag:{hedef:[668,424],el:'kavra',aci:40}});q+=kd.arka+kd.govde+kd.bas+N18.kitapKap(630,428,.95,'#4F8FCB')+kd.kol;
 // sağ
 const ra=G(830,432,1,RS(-44,-30,88,54,'#A9713A',7)+O(-20,-2,18,'#6b4226')+ln('M-32,-8h24M-34,0h28M-32,8h24',1.8,'#c98f52')+R(8,-20,28,12,'#FBF1DD',2,1.8)+O(14,8,6,'#fff',1.8)+O(30,8,6,'#fff',1.8)+ln('M34,-30L56,-66',3.4));
 const ef=p('efe',{...co,x:830,yuz:'guler',sol:{hedef:[786,436],el:'kavra',aci:-70},sag:{hedef:[874,436],el:'kavra',aci:70}});q+=ef.arka+ef.govde+ef.bas+ra+ef.kol+ses(886,398,.62,1)+ses(774,398,.62,-1);
 const so={...ye,x:996,ortu:'#E9C46A',giysi:'#5AA6A6',alt:'etek',altR:'#4B535B',yuz:'zor',goz:'sik',don:-.3},sb=nokta(so).bas;
 q+=yt({...so,sol:{hedef:[sb[0]-42,sb[1]+8],el:'acik',aci:165},sag:{hedef:[sb[0]+42,sb[1]+8],el:'acik',aci:-165}});
 return[w,h,q]};
L['HB.2.3.2_T48_y']=()=>{const w=1000,h=640;let q=A.park({w,h,duzen:1,yok:['cicek']});
 const cc=(x,y)=>S(`M${x-90},${y}Q${x},${y-34} ${x+90},${y}Q${x},${y+26} ${x-90},${y}Z`,'#8A5A34',0,-5)+[[-60,0,'#D94B45'],[-36,-6,'#F5C842'],[-10,-8,'#D94B45'],[16,-8,'#fff'],[42,-5,'#F29BB2'],[66,0,'#F5C842'],[-24,8,'#F29BB2'],[4,10,'#F5C842'],[32,8,'#D94B45']].map(([a,b,f])=>A.cicek(x+a,y+b,.95,f)).join('');
 q+=cc(480,384)+kisi({x:770,y:392,s:.36,durus:'kos',yon:1,stil:'at',sac:'#5B3A26',giysi:'#D9728A',altR:J,yuz:'guler',golge:false})+kisi({x:640,y:396,s:.36,durus:'kos',yon:1,stil:'kisa',giysi:'#F5C842',altR:'#5B6670',yuz:'guler',golge:false})+H.top(712,388,11);
 q+=N18.cop(880,480,1.15);
 q+=N18.kopek(600,574,1.05,1,'#A9713A','#D94B45');
 const a={...C.can,x:300,y:604,s:.98,yuz:'mutlu',don:.5};
 q+=ln('M362,430Q480,520 646,472',7)+ln('M362,430Q480,520 646,472',3.4,'#4F8FCB');
 q+=k('can',{...a,sol:{hedef:[206,396],el:'tut',aci:30,nesneUst:G(0,8,1,S('M-22,-2C-34,30 -30,78 -22,92Q0,98 24,92C34,70 32,30 20,-2Z','#4F8FCB',-5,-3)+ln('M-10,4q-8,40 -2,78M8,4q6,40 0,80',2,'#2f5f8f')+ln('M-22,-2q-6,-14 4,-20M20,-2q8,-14 -2,-20',4,'#4F8FCB'))},sag:{hedef:[362,430],el:'tut'}});
 q+=go(476,604,26,4)+S('M450,602C446,590 458,588 462,586C458,576 472,574 474,570C484,574 494,580 488,588C500,590 502,600 496,604Q472,610 450,602Z','#7A4B2A',-3,-3);
 return[w,h,q]};
L['HB.2.3.2_T50_y']=()=>pan(1080,570,[(w,h)=>{let q=R(0,0,w,h,'#F3D9A8',0,0)+R(0,0,w,34,'#A8482F',0)+[...Array(12)].map((_,i)=>D(`M${-6+i*48},34H${42+i*48}V72Q${18+i*48},90 ${-6+i*48},72Z`,i%2?'#fff':'#D94B45')).join('');
  q+=RS(300,110,110,212,'#8A5A34',2)+R(314,126,82,100,'#CFEAF4',2,2.2)+O(396,250,5,'#F5C842',2)+R(30,120,220,130,'#fff',3)+R(42,132,196,106,'#6b5a4c',0,2.4)+ln('M140,132V238',4,'#fff')+O(92,170,12,'#FBE28A',2)+O(190,170,12,'#FBE28A',2)+R(-5,322,w+10,h,'#D6D0C6',0)+ln(`M0,380H${w}M0,440H${w}`,1.5,'#BDB6AA');
  const a={y:470,s:.68,yas:Y,durus:'otur',otur:120,golge:false};q+=A.sanOn(108,452,.86)+A.sanOn(262,452,.86);
  const m=parcalar({...a,x:108,stil:'kisa',sac:'#46342A',biyik:1,giysi:'#5AA6A6',altR:'#5B6670',yuz:'mutlu',don:.3,sag:{hedef:[142,330],el:'tut',aci:-40},sol:{hedef:[72,356],el:'kavra'}}),f=parcalar({...a,x:262,stil:'uzun',sac:'#7B4B2C',giysi:'#9A78BE',alt:'etek',altR:'#5B4A6E',yuz:'mutlu',don:-.2,sol:{hedef:[230,330],el:'tut',aci:40},sag:{hedef:[298,356],el:'kavra'}});
  q+=m.arka+m.govde+m.bas+f.arka+f.govde+f.bas+A.masa(186,346,340,52,72,'#D9A265');
  const kase=(x)=>ln(`M${x+10},362L${x+34},328`,0)+S(`M${x-32},362Q${x-26},388 ${x-10},388H${x+10}Q${x+26},388 ${x+32},362Z`,'#fff',-4,-2)+E(x,362,32,8,'#E38B3A')+ln(`M${x-10},346q-5,-8 0,-14t0,-14M${x+10},346q-5,-8 0,-14t0,-14`,2.4,'#8A949C');
  q+=kase(108)+kase(258)+ekO(184,372)+ln('M142,332L128,360M230,332L240,360',6)+ln('M142,332L128,360M230,332L240,360',2.8,'#C9CDD1');
  return q+m.kol+f.kol+k('kerem',{x:440,y:h-10,s:.84,durus:'yuru',yon:-1,yuz:'guler',don:-.6,bakis:[200,200],yakin:{gizle:0,yer:[28,130]},uzak:{hedef:[374,200],el:'acik',aci:170}})},
 (w,h)=>{let q=R(0,0,w,h,'#CDEBFA',0,0)+A.bulut(120,60,.8);
  // inşaat iskeleti
  q+=[0,1,2].map(i=>RS(200,60+i*92,340,16,'#B9B3A8',0)).join('')+[210,320,430,520].map(x=>RS(x,76,18,264,'#B9B3A8',0,-5,0)).join('')+ln('M180,40V340M180,130H540M180,222H540',5,'#D9A02B')+R(-5,340,w+10,h,'#D9BE93',0)+ln('M40,372h26M430,360h30M480,470h24M210,480h26',2.4,'#A98F66');
  const tg=(x,y)=>RS(x,y,44,20,'#C9653F',1,-3,-2,2.2);
  q+=yt({x:392,y:470,s:.7,durus:'ayakta',govde:'yan',yon:-1,eg:10,meslek:'isci',baret:'#F5C842',giysi:'#EE8F3F',altR:'#5B6670',yuz:'mutlu',bakis:[150,200],yakin:{hedef:[306,298],el:'kavra',aci:60,nesne:tg(-26,2)},uzak:{hedef:[330,330],el:'tut'}});
  let d='';for(let i=0;i<4;i++)for(let j=0;j<5;j++){const x=196+j*46-(i%2)*22;d+=tg(x,390+i*22)}q+=tg(196,368)+tg(242,368)+tg(334,368)+d+R(174,366,0,0)+go(480,484,46)+[0,1,2].map(i=>[0,1].map(j=>tg(436+j*46,464-i*21)).join('')).join('');
  return q+k('kerem',{x:100,y:h-10,s:.84,durus:'yuru',yon:1,yuz:'guler',don:.6,bakis:[380,180],yakin:{yer:[-28,130]},uzak:{hedef:[176,210],el:'acik',aci:-170}})}],r2);
const ekO=(x,y)=>D(`M${x-30},${y+6}H${x+30}L${x+22},${y+18}H${x-22}Z`,'#C98F52',2.2)+c.ekm(x,y,.7);
module.exports=L;if(require.main===module)c.run(L);
