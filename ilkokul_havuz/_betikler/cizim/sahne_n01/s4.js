const X=require('./x.js'),e=require('./e.js');const{P,A,H,N6,N16,N18,N19,go,K,D,R,E,O,G,T,ln,rot,mir,koy,clip,S,rr,el,RS,ES,limb,scal,kisi,parcalar,k,kk,balon,nokta,yatakta,fon,kis,masada,bt,F}=X;const L={};
const TR=['1. resim','2. resim','3. resim'];
const palet=(x,y,z=1)=>G(x,y,z,G(26,-56,1,rot(8,P.firca('#D94B45',70))+rot(24,P.firca('#4F8FCB',66),8,2))+S('M-46,0C-66,-22 -52,-62 -12,-68C30,-74 58,-48 50,-18C46,0 30,-8 22,-14C12,-20 4,-10 8,0C2,8 -30,12 -46,0Z','#E6BE82',-4,-3)+[[-34,-20,'#D94B45'],[-30,-42,'#F5C842'],[-8,-54,'#6BAF5B'],[16,-50,'#4F8FCB'],[34,-34,'#9A78BE']].map(([a,b,c])=>E(a,b,8.5,7,c,2)).join('')+E(-8,-16,6,5,'#8A6A42',2));
const tren=(x,y,z=1)=>G(x,y,z,S('M-52,-14V-34H-4V-60H46V-14Z','#D94B45',-4,-3)+R(4,-52,32,18,'#CDEBFA',2,2.2)+RS(-8,-68,60,10,'#3F78B5',3)+S('M-46,-34L-50,-56H-26L-30,-34Z','#3b4248',-2,0)+R(-54,-61,32,7,'#F5C842',2,2)+S('M-52,-14L-66,-2H-40V-14Z','#F5C842',-1,-1)+R(-52,-18,98,7,'#3b4248',0,0)+[-32,-6].map(a=>O(a,-8,10,'#3b4248')+O(a,-8,4,'#F5C842',1.8)).join('')+O(28,-13,15,'#3b4248')+O(28,-13,6,'#F5C842',1.8));
const davulC=(x,y,z=1)=>G(x,y,z,G(0,0,.66,P.davul(0,0,1))+rot(60,RS(-3,-32,6,56,'#D9A265',2,0,0,2)+O(0,26,6,'#E8C08A',2),-6,-60)+rot(-60,RS(-3,-32,6,56,'#C98F52',2,0,0,2)+O(0,26,6,'#E8C08A',2),8,-62));
L['HB.2.1.3_O01']=()=>{const w=1040,h=600;let q=A.oda({w,h,duzen:1,renk:'yesil',zy:400,yok:['pencere','resim','saksi']});const raf=(x)=>go(x,522,170,9)+[-150,150].map(a=>RS(x+a-9,250,18,270,'#A8733F',2,-4,0)).join('')+RS(x-172,250,344,20,'#C98F52',4)+RS(x-160,440,320,14,'#B97F48',3);
 q+=k('efe',{x:74,y:560,s:.98,yuz:'mutlu',don:.3})+raf(318)+N6.topF(200,212,37)+davulC(312,250,1.08)+tren(430,250,.96);
 q+=k('elif',{x:966,y:560,s:.98,yuz:'mutlu',don:-.3})+raf(722)+palet(608,250,.92)+davulC(726,250,1.08)+A.saksi(840,250,.72,'#5A9BD0');
 return[w,h+56,R(0,0,w,h+56,'#fff',0,0)+q+ln(`M0,${h}H${w}`)+T(250,h+42,'Efe',32)+T(790,h+42,'Elif',32)]};
const eld=(c)=>c;
L['HB.2.1.3_O02']=()=>{const w=900,h=620;let q=R(0,0,w,h,'#C9DDEC',0,0)+A.tepe(w,250,h,'#E3EEF5',36)+A.ev(700,300,250,150,{cat:'#C9553F'})+S('M546,152L612,50H790L856,152Q830,166 806,152T750,154T690,152T630,154T580,152Z','#fff',0,-4)+A.cam(80,320,1.5,'#5E927E')+A.cam(210,300,1.1,'#5E927E')+A.cit(-10,910,340,56,'#C98F52')+D('M-5,330Q240,312 460,334T905,326V625H-5Z','#F6FAFD')+N18.kar(w,h,44,5);
 q+=go(450,590,100,10)+ES(450,508,92,84,'#fff',-8,-8,2.6)+ES(450,384,64,60,'#fff',-6,-6,2.6)+ln('M404,540q20,10 40,4M478,470q14,8 26,4M426,404q10,6 22,4',2.2,'#B9CBD8');
 const a=kk('ayse',{x:206,y:590,s:1,giysi:'#4C9A4A',altR:'#6A5A7E',ayakTip:'bot',ayakkabi:'#8A4B2C',atki:'#F5C842',eldiven:'#D94B45',yuz:'saskin',yuz:'normal',don:.7});
 const n=nokta(a);q+=kis({...a,sag:{hedef:[372,410],el:'acik',aci:-90},sol:{yer:[-34,110]}},{orta:(()=>{const x=n.bel[0]+8,y=n.bel[1]-14;return G(x,y,1.05,[-9,12].map((d,i)=>rot(i?14:-10,S('M-10,8V-18C-18,-18 -20,-32 -12,-32L-9,-28C-10,-46 -4,-50 0,-44C3,-52 10,-48 9,-40C15,-44 17,-34 13,-26V8Z','#3F8FE0',-2,-2,2.2),d,-4)).join('')+S('M-30,2H34V32Q34,40 26,40H-22Q-30,40 -30,32Z','#4C9A4A',-3,-3)+ln('M-24,8H28',2,koy('#4C9A4A',.6)))})()});
 const c=kk('can',{x:690,y:590,s:1,stil:'kivir',yelek:null,giysi:'#3F78B5',ayakTip:'bot',ayakkabi:'#59626B',yuz:'nefes',don:-.2,ly:.4,eg:3,dirsek:'asagi',ten:'#F8D3AE'});const m=nokta(c).agiz;
 q+=kisi({...c,yuz:'nefes',sol:{hedef:[m[0]-26,m[1]+44],el:'avuc',aci:0},sag:{hedef:[m[0]+22,m[1]+44],el:'avuc',aci:0}}).split('#F8D3AE').join('#F8D3AE');
 const kz=parcalar({...c,ten:'#F2988A',sol:{hedef:[m[0]-26,m[1]+44],el:'avuc',aci:0,yalnizEl:1},sag:{hedef:[m[0]+22,m[1]+44],el:'avuc',aci:0,yalnizEl:1}}).kol;q+=kz;
 q+=[[-70,20,0],[-88,6,1],[-104,-14,2]].map(([a,b,i])=>D(scal([[-10,4],[-14,-4],[-4,-12],[8,-10],[14,0],[6,8]].map(([u,v])=>[m[0]+a+u*(1+i*.25),m[1]+b+v*(1+i*.25)]),7+i*2),'#fff',2)).join('')+ln(`M604,300q-10,12 0,24M590,290q-14,22 0,44M776,300q10,12 0,24M790,290q14,22 0,44`,3.2,'#59626B');return[w,h,q]};
const balonU=(x,y,c)=>S(`M${x},${y+44}C${x-26},${y+34} ${x-34},${y-34} ${x},${y-36}C${x+34},${y-34} ${x+26},${y+34} ${x},${y+44}Z`,c,-5,-4)+D(`M${x-6},${y+50}L${x},${y+43}L${x+6},${y+50}Z`,c,2)+ln(`M${x},${y+50}q-8,26 0,50t0,40`,1.8);
L['HB.2.1.3_O04']=()=>{const w=900,h=640;let q=A.oda({w,h,duzen:2,renk:'lila',zy:400,yok:['raf','resim'],dis:'yaz'})+balonU(80,90,'#D94B45')+balonU(156,130,'#F5C842')+balonU(820,96,'#4F8FCB')+balonU(762,140,'#6BAF5B');
 q+=go(112,540,100,10)+A.masa(112,400,200,50,90,'#C98F52')+N16.pasta(112,432,.86);
 const a=kk('yusuf',{x:330,y:606,s:1.08,yuz:'mutlu',don:.6}),b=kk('zeynep',{x:700,y:606,s:1.08,alt:'elbise',altR:'#F5C842',yuz:'guler',don:-.6});
 q+=kisi({...b,sol:{hedef:[578,412],el:'avuc'},sag:{hedef:[640,440],el:'avuc'}});
 const hx=458,hy=340;const n=[];for(let i=0;i<=12;i++){const t=i/12*Math.PI,t2=i/12*2*Math.PI,x=hx-46*Math.sin(t2)*(i%2?1:.94),y=hy+66-66*Math.cos(t2)+(i%3-1)*3;n.push([x,y])}
 const cs=['#D94B45','#F5C842','#4F8FCB','#6BAF5B','#EE8F3F','#9A78BE'];q+=ln('M'+n.map(p=>p.join(',')).join('L'),3,'#8A6A42')+n.slice(0,-1).map((p,i)=>{const r=n[i+1],a=Math.atan2(r[1]-p[1],r[0]-p[0])*57.3;return rot(a,S('M-13,-8L10,-9L14,8L-9,9Z',cs[i%6],-2,-2,2)+E(-11,0,3,7,koy(cs[i%6],.5),1.5),(p[0]+r[0])/2,(p[1]+r[1])/2)}).join('');
 q+=kisi({...a,s:1.08,golge:true,sag:{hedef:[hx,hy+2],el:'tut',aci:-90},}).slice(0,0)+(()=>{const p=parcalar({...a,sag:{hedef:[hx,hy-2],el:'tut',aci:-90}});return p.arka+p.govde+p.bas+p.kol})();
 q+=[[hx-4,hy-6,'#D94B45'],[hx+8,hy+2,'#4F8FCB'],[hx-8,hy+7,'#F5C842']].map(([x,y,c])=>O(x,y,3.6,c,0)).join('');
 // ikinci uç sol elde değil, serbest ucu Yusuf'un öbür eli
 return[w,h,q]};
const ucur=(x,y,z,a,kuy=1)=>N6.ucurtma(x,y,z,a,'#D94B45','#F07A6E',kuy);
const tepeF=(w,h,x)=>fon(R(0,0,900,h,'#CDEBFA',0,0)+A.bulut(120,60,.8)+A.bulut(460,90,1)+A.bulut(760,56,.8)+A.tepe(900,300,h,'#93C98A',50)+D('M-5,350Q220,290 460,330T905,320V600H-5Z','#A5D286',2.4)+A.agac(700,320,.7)+A.cim(900,350,h,34)+ln('M60,170q50,-20 90,0t60,-10M330,200q50,-18 90,0t60,-10M610,170q50,-20 90,0t60,-10',3,'#fff'),x);
L['HB.2.1.3_O06']=()=>{const a=o=>kk('ela',o),b=o=>kk('mert',o);return P.pan([(w,h)=>{const u=[142,h-190];return tepeF(w,h,10)+kisi(a({x:58,y:h-30,s:.82,eg:-6,yuz:'kiskanc',goz:'acik',don:.6}))+kisi(b({x:226,y:h-30,s:.82,eg:6,yuz:'kiskanc',goz:'acik',don:-.6}))+ucur(u[0],u[1],.95,0)+parcalar(a({x:58,y:h-30,s:.82,eg:-6,sag:{hedef:[u[0]-32,u[1]-2],el:'tut',aci:-90}})).kol.slice(0,0)+elK(a({x:58,y:h-30,s:.82,eg:-6}),{sag:{hedef:[u[0]-30,u[1]-2],el:'tut',aci:-90}},'sol')+elK(b({x:226,y:h-30,s:.82,eg:6}),{sol:{hedef:[u[0]+30,u[1]-2],el:'tut',aci:90}},'sag')},
 (w,h)=>{const u=[158,h-352];const m=kk('mert',{x:228,y:h-46,s:.74,yuz:'normal',don:-.5,ly:-.4});return tepeF(w,h,250)+(()=>{const p=parcalar({...m,sol:{hedef:[164,h-316],el:'tut',aci:140}});return p.arka+p.govde+p.bas+ucur(u[0],u[1],.86,8)+ln(`M${u[0]-2},${u[1]+4}Q132,${h-250} 104,${h-176}`,2.2)+p.kol})()+(()=>{const o=a({x:66,y:h-26,s:.82,yuz:'normal',don:.5,ly:-.3,dirsek:'asagi'});return kisi({...o,sol:{hedef:[84,h-178],el:'tut',aci:-60},sag:{hedef:[122,h-178],el:'tut',aci:60}})+G(103,h-180,1,RS(-9,-13,18,26,'#F5C842',3)+R(-13,-16,26,6,'#8A5A34',2,2)+R(-13,11,26,6,'#8A5A34',2,2))})()},
 (w,h)=>{const u=[128,74];return tepeF(w,h,560)+ucur(u[0],u[1],.9,-14)+ln(`M${u[0]},${u[1]+6}Q160,200 142,${h-190}`,2.2)+kisi(a({x:80,y:h-28,s:.74,yuz:'guler',don:.4,ly:-.5,sag:{hedef:[142,h-190],el:'tut',aci:-150}}))+kisi(b({x:206,y:h-28,s:.74,yuz:'guler',don:-.4,ly:-.5,sol:{hedef:[143,h-172],el:'tut',aci:150}}))}],{lab:TR,h:480});
 function elK(o,ko,giz){return parcalar({...o,...ko,[giz]:{gizle:1}}).kol}};
const kapiF=(w,h)=>A.duvar(w,h,400,'#F0D3B4','#CFC8BC',{desen:'badana',zemin:'karo'})+RS(w/2-92,60,184,342,'#8E4B3A',4)+R(w/2-74,78,148,322,'#A85C46',0,2.4)+R(w/2-52,100,104,120,koy('#A85C46',.86),2,2.4)+R(w/2-52,250,104,120,koy('#A85C46',.86),2,2.4)+O(w/2+60,236,6,'#F5C842',2)+RS(w/2-120,398,240,16,'#B7B0A3',2)+D('M'+(w/2-90)+','+(414)+'h180l22,26h-224Z','#5F8F6A')+RS(30,120,60,70,'#fff',3).slice(0,0)+A.sokakLamba(w-40,400,.01).slice(0,0);
const cicekS=(x,y,z,sol)=>G(x,y,z,(sol?ln('M-4,-52C-10,-100 -4,-140 22,-138C38,-136 44,-122 46,-108',8)+ln('M-4,-52C-10,-100 -4,-140 22,-138C38,-136 44,-122 46,-108',4,'#A07A4A')+[-60,-30,0,30,60].map(a=>rot(a,S('M0,-4C-9,2 -10,20 -2,30C8,24 10,8 0,-4Z','#9A5A4A',-1,-1,2),46,-100)).join('')+ES(46,-102,10,8,'#6b4a2e',-1,-1,2)+S('M0,-60C-10,-66 -26,-58 -30,-36C-20,-34 -6,-46 0,-60Z','#B08A50',-2,-1,2)+S('M4,-74C14,-72 24,-62 22,-44C12,-46 4,-58 4,-74Z','#B08A50',-2,-1,2)
 :ln('M0,-50C-3,-80 2,-100 0,-120',8)+ln('M0,-50C-3,-80 2,-100 0,-120',4,'#4C8F3F')+S('M0,-58C-22,-56 -38,-72 -38,-88C-18,-88 -4,-76 0,-58Z','#5FA552',-2,-2,2.2)+S('M0,-66C22,-64 38,-80 38,-96C18,-96 4,-84 0,-66Z','#5FA552',-2,-2,2.2)+[0,60,120,180,240,300].map(a=>rot(a,ES(0,-18,11,15,'#D94B45',-2,-2,2.2),0,-134)).join('')+O(0,-134,10,'#F5C842',2.2))
 +S('M-34,-46H34L25,0H-25Z','#C97B4A',-5,0)+E(0,-54,34,7,sol?'#C9A77A':'#5B3F2A',2.2)+(sol?ln('M-18,-55l8,3l6,-4l8,4l10,-3M-4,-56l-2,-3',1.8,'#6b4a2e'):'')+D('M-40,-54Q0,-42 40,-54V-42Q0,-30 -40,-42Z','#C97B4A'));
L['HB.2.1.3_O08']=()=>P.pan([(w,h)=>{const m=[216,h-168];return kapiF(w,h)+N6.bavul(44,h-24,.9,'#F5C842')+k('kerem',{x:122,y:h-26,s:.92,yuz:'guler',don:.5,sag:{hedef:[m[0]-28,m[1]-20],el:'kavra',aci:-60}})+k('can',{x:316,y:h-26,s:.92,stil:'kivir',yuz:'guler',don:-.5,sol:{hedef:[m[0]+30,m[1]-20],el:'kavra',aci:60}})+cicekS(m[0],m[1],1.12)+''},
 (w,h)=>{const m=[250,h-186];return kapiF(w,h)+N6.bavul(44,h-24,.9,'#F5C842')+k('kerem',{x:116,y:h-26,s:.92,yuz:'normal',don:.5})+(()=>{const o=kk('can',{x:322,y:h-26,s:.92,stil:'kivir',yuz:'mahcup',goz:'asagi',don:-.2,ly:.8,dirsek:'asagi',egBas:-4});return kisi({...o,sol:{hedef:[m[0]-4,m[1]+4],el:'avuc'}})+cicekS(m[0]+4,m[1]+2,1.12,1)})()}],{lab:['İlk gün','Dönüş günü'],h:500});
L['HB.2.1.3_O09']=()=>{const w=960,h=640;let q=A.sokak({w,h,duzen:2,t:2,zy:300});
 // seksek perspektif: 1,2,1,2,1
 const y0=386,Y=(t)=>y0+t*236,Wd=t=>62+t*34;let g='';const sat=[1,2,1,2,1];const c=560;let t=0;sat.slice().reverse().forEach((n,i)=>{const a=i/5,b=(i+1)/5;for(let j=0;j<n;j++){const o=n==1?-.5:j-1;const p=(u,v)=>[c+u*Wd(v)*1.0-v*18,Y(v)];const A1=p(o,a),B=p(o+1,a),C=p(o+1,b),Dd=p(o,b);g+=D(`M${A1}L${B}L${C}L${Dd}Z`,'none',9,'#A9A297')+D(`M${A1}L${B}L${C}L${Dd}Z`,'none',5.5,'#fff')}});
 q+=g;q+=E(552,452,24,4,'#000',0,'opacity=".18"');
 q+=k('elif',{x:560,y:430,s:.76,yuz:'guler',don:-.1,ayak:[[-6,-2],[44,-66]],ayakAci:[0,60],sol:{yer:[-76,10],el:'acik',aci:80},sag:{yer:[76,10],el:'acik',aci:-80}});
 const f=kk('efe',{x:836,y:584,s:.98,yuz:'mutlu',don:-.6});q+=kisi({...f,sol:{hedef:[768,400],el:'avuc',nesneUst:S('M-20,-2C-22,-12 -8,-18 6,-17C22,-16 26,-6 20,0Q0,5 -20,-2Z','#8D949B',-3,-3,2.4)}});
 q+=k('ela',{x:180,y:600,s:1.02,yuz:'mutlu',don:.7});return[w,h,q+balon(200,80,150,54,196,156)]};
L['HB.2.1.3_O11']=()=>{const w=940,h=640;let q=A.sinif({w,h,duzen:1,renk:'krem',zy:370,t:6,dis:'sehir'});
 q+=k('kerem',{x:640,y:596,s:.98,yuz:'uzgun',yuz:'dusun',don:-.6})+k('zeynep',{x:806,y:596,s:.98,yuz:'dusun',don:-.6});
 const a=kk('elif',{x:250,y:616,s:1.1,yuz:'zor',don:.35,ly:.6}),g=nokta(a).gogus;
 const p=parcalar({...a,sol:{hedef:[g[0]+22,g[1]+16],alci:1,el:'normal',aci:-80},sag:{hedef:[428,430],el:'tut',aci:-30}});
 q+=p.arka+p.govde+ln(`M${g[0]-34},${g[1]-66}L${g[0]-46},${g[1]+20}M${g[0]+32},${g[1]-68}L${g[0]+18},${g[1]+12}`,14)+ln(`M${g[0]-34},${g[1]-66}L${g[0]-46},${g[1]+20}M${g[0]+32},${g[1]-68}L${g[0]+18},${g[1]+12}`,9,'#4F8FCB')+S(`M${g[0]-66},${g[1]+4}L${g[0]+34},${g[1]+4}V${g[1]+32}Q${g[0]-10},${g[1]+48} ${g[0]-60},${g[1]+40}Z`,'#4F8FCB',-3,-3)+p.bas;
 q+=A.masa(330,480,520,80,90,'#DDB074');
 // açık fermuarlı çanta, kitaplar taşıyor
 q+=G(440,540,1.25,go(0,2,70,8)+[['#D94B45',-34,-8],['#6BAF5B',-12,3],['#F5C842',12,-4],['#4F8FCB',34,7]].map(([c,a,r])=>rot(r,R(-11,-152,22,90,c,2,2.4)+ln('M-5,-140h10M-5,-132h10',2,'#fff'),a,0)).join('')+S('M-60,-92C-40,-104 40,-104 60,-92C66,-60 66,-26 60,-6Q58,4 46,4H-46Q-58,4 -60,-6C-66,-26 -66,-60 -60,-92Z','#9A78BE',-7,-4)+ln('M-60,-92C-40,-104 40,-104 60,-92',10)+ln('M-60,-92C-40,-104 40,-104 60,-92',5,'#E8C95A')+ln([-50,-40,-30,-20,-10,0,10,20,30,40,50].map(a=>`M${a},${-100+Math.abs(a)*.1}v7`).join(''),1.6)+RS(-36,-54,72,44,koy('#9A78BE',1.12),8)+ln('M-36,-38H36',2)+S('M-22,-104h16v12h-16Z','#F5C842',-1,-1,2));
 q+=p.kol;return[w,h,q]};
const kilKap=(x,y,z=1,c='#C98A5E')=>G(x,y,z,go(0,1,40,6)+S('M-48,-46H48C46,-18 30,0 0,0C-30,0 -46,-18 -48,-46Z',c,-7,-3)+E(0,-46,48,12,koy(c,.72))+ln('M-40,-28Q0,-14 40,-28',2,koy(c,.7)));
L['HB.2.1.3_O12']=()=>{const w=940,h=620;let q=A.duvar(w,h,370,'#F1E8DA','#B7A48C',{desen:'badana',zemin:'karo'})+A.pencere(60,50,180,150,{dis:'yaz'})+RS(330,120,520,16,'#A8733F',2)+RS(360,136,14,24,'#8A5A34',1)+RS(806,136,14,24,'#8A5A34',1)+G(400,120,1,S('M-20,0C-40,-30 -20,-50 -12,-60L-16,-78H16L12,-60C20,-50 40,-30 20,0Z','#4F8FCB',-4,-3))+G(520,120,1,S('M-30,0C-44,-20 -30,-44 -22,-48H22C30,-44 44,-20 30,0Z','#6BAF5B',-4,-3)+ln('M-34,-24q8,-8 16,0t16,0t16,0t18,0',2.4,'#fff'))+G(640,120,1,S('M-26,0L-34,-54H34L26,0Z','#D94B45',-4,-3)+ln('M34,-44q22,4 18,20q-4,12 -22,10',6)+ln('M34,-44q22,4 18,20q-4,12 -22,10',2.6,'#D94B45'))+G(760,120,1,S('M-18,0C-34,-24 -10,-40 -10,-70H10C10,-40 34,-24 18,0Z','#F5C842',-4,-3));
 const a=kk('efe',{x:330,y:606,s:1.06,onluk:'#8A5A34',yuz:'mutlu',goz:'asagi',ly:.7,don:.1}),b=kk('defne',{x:690,y:606,s:1.06,onluk:'#8A5A34',yuz:'mutlu',bakis:[330,470]});
 const pa=parcalar({...a,sol:{hedef:[272,452],el:'kavra',aci:-40},sag:{hedef:[388,452],el:'kavra',aci:40}}),pb=parcalar({...b,sol:{hedef:[604,500],el:'normal',aci:0},sag:{hedef:[784,500],el:'normal',aci:0}});
 q+=pa.arka+pa.govde+pa.bas+pb.arka+pb.govde+pb.bas+A.masa(470,450,900,92,84,'#D9B98A');
 q+=E(330,506,74,14,'#9AA3AA',2.4)+kilKap(330,502,1.16)+kilKap(112,512,.82)+kilKap(206,530,.82);
 q+=go(692,520,60,7)+S('M632,514C620,496 640,480 656,478C662,456 690,452 704,464C726,456 744,472 744,490C762,500 756,518 738,518C716,526 654,526 632,514Z','#C98A5E',-7,-5)+ln('M660,488q10,6 22,2M704,474q8,10 20,8M676,506q14,4 24,-2',2.2,'#96623C');
 q+=N18.bardak(480,520,1,'#CFEAF7')+G(550,524,1,S('M-28,0C-34,-10 -30,-24 -20,-24H20C30,-24 34,-10 28,0Q0,6 -28,0Z','#F5C842',-4,-3)+[[-16,-14],[0,-8],[14,-16],[6,-18],[-6,-18],[20,-6]].map(([x,y])=>E(x,y,2.6,2,'#B98A1E',0)).join(''));
 return[w,h,q+pa.kol+pb.kol]};
const dilim=(x,y,z=1)=>G(x,y,z,S('M-26,-6L24,-22L24,2L-26,16Z','#7A4A2E',-1,-1)+D('M-26,-6L10,-30Q24,-32 24,-22Z','#5B3420')+ln('M-26,5L24,-10',4,'#F6E4CB')+O(12,-32,5.5,'#D94B45',2));
L['HB.2.1.3_O14']=()=>{const w=980,h=600;let q=A.bahce({w,h,zy:230,duzen:1,evR:'#DCEBF5',cati:'#5E7F9E'});const X0=[140,376,612,848],ad=['ece','mert','ela','can'];
 q+=ad.map((a,i)=>k(a,{x:X0[i],y:590,s:.98,yuz:['mutlu','mutlu','mutlu','uzgun'][i],...(i==1?{goz:'asagi',ly:.5}:i==3?{stil:'kivir',goz:'asagi',ly:.6}:{}),golge:false,...(a=='ela'?{giysi:'#6BAF5B',stil:'uzun',sac:'#C98A3E'}:{})})).join('');
 q+=A.masa(490,400,1000,130,60,'#E3BE86',{i:60});
 q+=X0.map((x,i)=>E(x,486,82,24,'#C9D2D9')+E(x,482,82,24,'#fff')+E(x,482,58,15,'#F1F4F6',2)+(i==1?dilim(x-30,476,1)+dilim(x+34,484,1):i==3?'':dilim(x,480,1.1))).join('');
 q+=G(494,452,1,go(0,2,40,6)+S('M-26,0Q-6,-8 -6,-30H6Q6,-8 26,0Z','#C3CAD0',-3,0)+E(0,-32,62,12,'#E3E9ED'));return[w,h,q]};
L['HB.2.1.3_T03']=()=>{const w=960,h=640;let q=A.duvar(w,h,360,'#E8ECEE','#CBB994',{desen:'lambri',ah:130,zemin:'karo'})+A.aski(30,110,4,2);
 q+=R(596,40,300,336,'#fff',2)+clip('M612,56H880V376H612Z',A.koridor({w:900,h:620,zy:250,duzen:2,renk:'mavi'})+k('efe',{x:770,y:330,s:.46,arkadan:1,stil:'yan',gozluk:0,ayak:[[-14,0],[16,-26]],ayakAci:[0,50],sol:{yer:[-50,30],el:'tut'},sag:{yer:[50,-4],el:'tut'}})+ln('M728,200l-16,-6M726,230h-18M820,200l14,-6M822,230h18',3))+D('M612,56H880V376H612Z');
 q+=D('M612,56L520,26V452L612,376Z','#5A9BD0')+D('M598,78L534,58V404L598,356Z','#DDF1FA',2.4)+ln('M546,150l38,-40M546,200l30,-32',3.4,'#fff')+RS(524,232,8,50,'#8D949B',3);
 q+=k('kerem',{x:470,y:520,s:.84,yuz:'mutlu',don:-.4,sag:{hedef:[528,320],el:'kavra',aci:-40}});
 q+=X.degnekli(kk('elif',{x:320,y:606,s:.98,yuz:'normal',don:.3}),{alci:'sag'});
 q+=k('mor',{x:110,y:600,s:.94,yuz:'guler',don:.5,sag:{yer:[52,-70],el:'acik',aci:180}});return[w,h,q]};
L['HB.2.1.3_T04']=()=>{const w=940,h=640;let q=A.park({w,h,zy:300,duzen:2,yok:['yol','cicek'],cim:'#B2DB95'})+D('M60,560Q440,500 900,570V625Q440,650 60,610Z','#EAD9B4',2.4);
 // büyük kaydırak
 q+=k('yusuf',{x:608,y:240+4,s:.6,yuz:'uzgun',don:-.6,golge:false}).replace('','');
 q+=ln('M560,560V246M660,560V246',13)+ln('M560,560V246M660,560V246',8,'#4F8FCB');
 q+=ln('M664,246L724,566M704,246L770,566',13)+ln('M664,246L724,566M704,246L770,566',8,'#4F8FCB')+[0,1,2,3,4,5].map(i=>RS(672+i*10.4,274+i*49,46,10,'#C9CDD1',2)).join('');
 q+=RS(540,240,170,16,'#4F8FCB',3)+ln('M546,240V186H700V240',10)+ln('M546,240V186H700V240',5.5,'#4F8FCB');
 const y1='M552,242C470,280 380,500 214,540L130,546V566L220,564C400,530 500,320 560,282Z',y2='M552,214C462,250 372,470 210,512L130,518V538L216,534C390,500 490,280 556,244Z';
 const c=kk('kerem',{x:372,y:470,s:.78,durus:'yerdenAl',yon:1,eg:62,yuz:'guler',golge:false,ayak:[[-54,16],[-6,-10]],ayakAci:[-30,-34],yakin:{hedef:[452,352],el:'normal',aci:-120},uzak:{hedef:[468,336],el:'normal',aci:-120}});
 q+=S(y1,'#F5C842',-4,-5)+rot(-34,kisi({...c,x:0,y:0,eg:undefined,ayak:undefined,ayakAci:undefined,yakin:{hedef:[70,-4],el:'normal'},uzak:{hedef:[86,-6],el:'normal'}}),372,454)+S(y2,'#FBD85A',0,-4);
 q+=k('ece',{x:830,y:584,s:.86,yuz:'normal',don:-.6,ly:-.3});return[w,h+44,R(0,0,w,60,'#CDEBFA',0,0)+`<g transform="translate(0,44)">${q}</g>`]};
if(require.main==module)X.kos(L,'s4');module.exports=L;
