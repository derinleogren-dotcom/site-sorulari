const D0='/home/user/site-sorulari/ilkokul_havuz/_betikler/cizim/';const Q=require(D0+'kisi.js'),A=require(D0+'arkaplan.js');
const{K,W,D,R,E,O,G,T,ln,rot,mir,koy,clip,S,rr,el,RS,ES,limb,ik,scal,kisi,nokta}=Q;const parcalar=o=>{const p=Q.parcalar(o);p.bas+=o.onunde||'';return p};
const N1=require(D0+'sahne_01/nes.js'),H2=require(D0+'sahne_02/h.js'),N2=require(D0+'sahne_05/lib.js').N2,N3=require(D0+'sahne_03/n.js').n;
const go=(x,y,a,b=a*.14)=>E(x,y,a,b,'#000',0,'opacity=".14"');
const bas=(h)=>R(0,0,900,h,'#fff',0,0);
const et=(L,i)=>L=='r'?`${i+1}. resim`:L=='n'?`${i+1}`:'';
const X={};
// paneller: f=(w,h)=>svg
X.P4=(fs,L,H=290)=>{const w=440,g=L?44:10,t=6;const y=[t,t+H+g];return[900,y[1]+H+(L?g:6),bas(2000)+fs.map((f,i)=>{const x=i%2?454:6,yy=y[i>>1];return A.panel(x,yy,w,H,f(w,H))+(L?T(x+w/2,yy+H+33,et(L,i),28):'')}).join('')]};
X.P3=(fs,L,H=430)=>{const w=290;return[900,6+H+(L?46:6),bas(2000)+fs.map((f,i)=>{const x=6+i*299;return A.panel(x,6,w,H,f(w,H))+(L?T(x+w/2,6+H+35,et(L,i),28):'')}).join('')]};
X.P2=(fs,L,H=460)=>{const w=440;return[900,6+H+(L?46:6),bas(2000)+fs.map((f,i)=>{const x=i?454:6;return A.panel(x,6,w,H,f(w,H))+(L?T(x+w/2,6+H+35,et(L,i),28):'')}).join('')]};
// 900 genişlikte fonu küçültüp kaydır: fon('oda',{..},w,H,k,dx, zy)
X.fon=(ad,o,w,H,k=.6,dx=0,zy)=>G(-Math.min(dx,900-w/k)*k,0,k,A[ad]({w:900,h:H/k,...(zy?{zy:zy/k}:{}),...o}));
X.go=go;
// köpek yandan sağa, ayakta; y=zemin
X.kopek=(x,y,k=1,c='#A9713A',o={})=>{const d=koy(c,.7);const leg=(a,b,f)=>S(`M${a-7},-36L${b-7},-6Q${b-7},0 ${b},0H${b+10}Q${b+13},-6 ${b+7},-9L${a+8},-36Z`,f,-2,0,2.4);const kos=o.kos;return `<g transform="translate(${x},${y}) scale(${(o.yon||1)*k},${k})">`+(o.golge===false?'':go(0,1,56,7))+(kos?leg(-34,-56,d)+leg(26,48,d):leg(-24,-24,d)+leg(36,36,d))+ln('M-42,-62C-60,-66 -62,-86 -56,-96',12)+ln('M-42,-62C-60,-66 -62,-86 -56,-96',7.4,c)
 +S('M-46,-52C-48,-72 -30,-76 -8,-74C14,-74 34,-84 42,-70C48,-52 44,-34 28,-30C6,-26 -20,-26 -34,-30C-42,-34 -46,-42 -46,-52Z',c,-4,-5)+(kos?leg(-36,-48,c)+leg(32,58,c):leg(-36,-38,c)+leg(26,24,c))
 +S('M30,-84C26,-108 44,-120 62,-116C76,-114 80,-102 92,-98C104,-94 104,-80 92,-78C80,-74 70,-70 58,-68C42,-66 32,-72 30,-84Z',c,-3,-4)+D('M80,-95C90,-100 102,-94 102,-88C100,-78 88,-78 80,-80Z','#F3E2C4',1.8)+E(100,-93,5,4.4,'#33291f',0)+(o.uzgun?ln('M82,-82Q90,-86 96,-82',2):ln('M80,-84Q90,-78 97,-84',2))+E(68,-100,3.4,4.4,'#222',0)+O(69,-102,1.3,'#fff',0)
 +S('M44,-112C28,-114 22,-96 26,-78C30,-66 44,-70 46,-84C48,-94 52,-104 44,-112Z',d,-2,-2,2.4)+D('M34,-74Q42,-62 54,-66L52,-60Q40,-56 32,-68Z','#D94B45',1.8)+'</g>'};
// kedi: dur (koklar, sağa), uyu (kıvrılmış), 
X.kedi=(x,y,k=1,c='#A7AEB6',o={})=>{const d=koy(c,.68);if(o.uyu)return G(x,y,k,S('M-62,-18C-66,-56 -28,-70 6,-68C44,-66 66,-44 62,-18C58,2 -56,4 -62,-18Z',c,-5,-5)+ln('M-10,-66l4,12M8,-67l2,12M26,-63l0,11',4,d)+S('M60,-30C70,-2 34,8 -4,2C-16,0 -14,-14 -2,-14C22,-10 40,-14 44,-30Z',koy(c,.9),-2,-3,2.4)+S('M-66,-26C-70,-46 -56,-54 -40,-54C-22,-54 -10,-42 -14,-24C-18,-8 -58,-6 -66,-26Z',c,-3,-3)+S('M-62,-42L-64,-62L-46,-54Z',c,-1,-1,2.4)+S('M-32,-54L-16,-62L-16,-40Z',c,-1,-1,2.4)+ln('M-56,-30q5,5 10,0M-34,-30q5,5 10,0',2.4)+D('M-43,-24h6l-3,4Z','#E58A9A',1.4)+ln('M-64,-22l-14,-2M-64,-18l-13,3M-16,-22l13,-2M-16,-18l12,3',1.5));
 const leg=(a,f)=>S(`M${a-8},-34L${a-7},-6Q${a-8},0 ${a},0H${a+10}Q${a+12},-7 ${a+7},-8V-34Z`,f,-2,0,2.4);return `<g transform="translate(${x},${y}) scale(${(o.yon||1)*k},${k})">`+go(0,1,56,7)+ln('M-42,-50C-66,-56 -64,-90 -52,-106',14)+ln('M-42,-50C-66,-56 -64,-90 -52,-106',9,c)+leg(-26,koy(c,.84))+leg(34,koy(c,.84))+S('M-48,-44C-46,-68 -20,-72 4,-70C30,-70 46,-62 44,-42C36,-26 -36,-24 -48,-44Z',c,-4,-5)+ln('M-22,-68v14M-6,-70v15M10,-70v14',3.6,d)+leg(-38,c)+leg(24,c)+S('M30,-66C28,-88 46,-94 60,-92C76,-90 84,-76 80,-62C76,-48 38,-46 30,-66Z',c,-3,-3)+S('M36,-82L36,-104L52,-92Z',c,-1,0,2.4)+S('M62,-92L76,-102L76,-80Z',c,-1,0,2.4)+E(56,-72,3.6,5,'#222',0)+E(72,-72,3.2,5,'#222',0)+D('M64,-65h7l-3.5,5Z','#E58A9A',1.4)+ln('M67,-60v4q-5,4 -8,0M67,-56q4,4 7,0M78,-62l15,-3M78,-58l14,3M50,-62l-14,-1M50,-58l-13,4',1.6)+'</g>'};
// bisiklet boş; x tekerlek ortası, y zemin
X.bisiklet=(x,y,k=1,c='#D94B45',o={})=>{const tk=a=>O(a,-36,34,'none',6)+O(a,-36,34,'none',1.6,'')+ln([0,45,90,135].map(g=>{const u=Math.cos(g/57.3)*31,v=Math.sin(g/57.3)*31;return`M${a-u},${-36-v}L${a+u},${-36+v}`}).join(''),1.4,'#8d969e')+O(a,-36,5,'#C9CDD1',2);const b=(d)=>ln(d,9.5)+ln(d,5.5,c);return `<g transform="translate(${x},${y}) ${o.don||''} scale(${k*(o.yon||1)},${k})">`+(o.don?'':go(0,1,96,7))+tk(-58)+tk(60)+ln('M-58,-36L-24,-96L36,-92L0,-34L-24,-96M-58,-36L0,-34M60,-36L34,-112',9.5)+ln('M-58,-36L-24,-96L36,-92L0,-34L-24,-96M-58,-36L0,-34M60,-36L34,-112',5.5,c)+ln('M-24,-96L-28,-108',6)+S('M-46,-112Q-28,-120 -8,-110Q-26,-102 -46,-106Z','#4b3a2c',-1,-1)+ln('M34,-112L20,-120M34,-112L46,-122',6)+O(0,-34,8,'#C9CDD1',2.4)+ln('M0,-34L10,-20M4,-20h14',4)+'</g>'};
// mavi araba yandan (sağa); y zemin
X.araba=(x,y,k=1,c='#4F8FCB',o={})=>`<g transform="translate(${x},${y}) scale(${k*(o.yon||1)},${k})">`+go(0,0,140,9)+S('M-134,-22C-138,-52 -128,-62 -92,-66C-76,-98 -62,-110 -28,-112H20C50,-110 62,-92 80,-68C116,-64 134,-56 134,-24Q134,-16 126,-16H-126Q-134,-16 -134,-22Z',c,-6,-8)+D('M-74,-66C-62,-92 -54,-98 -30,-99H-10V-66Z','#CDEBFA',2.2)+D('M2,-99H18C40,-98 48,-86 62,-66H2Z','#CDEBFA',2.2)+ln('M-4,-66V-20M-2,-54h14',2.2)+ln('M-58,-72l14,-20M20,-72l14,-20',3,'#fff')+D('M122,-52q12,2 11,14h-12Z','#FBE28A',2)+D('M-132,-50h12v12h-13Z','#D94B45',2)+[-78,80].map(a=>O(a,-20,22,'#3b4248')+O(a,-20,10,'#C9CDD1',2.2)).join('')+'</g>';
// yolcu gemisi yandan; x orta, y su çizgisi; el: el sallayanlar
X.gemi=(x,y,k=1,o={})=>{const r=A.rast(4);let p='';const kis=(a,b,c)=>ln(`M${a},${b-6}l${r()>.5?7:-7},-9`,3)+S(`M${a-5},${b}V${b-9}q5,-5 10,0V${b}Z`,c,-1,0,1.6)+O(a,b-15,4.6,'#F8D3AE',1.5);if(o.el)for(let i=0;i<9;i++)p+=kis(-112+i*26,-62,['#D94B45','#4F8FCB','#F5C842','#6BAF5B','#EE8F3F'][i%5]);return `<g transform="translate(${x},${y}) scale(${k*(o.yon||1)},${k})">`+S('M10,-128L16,-168H46L52,-128Z','#D94B45',-4,0)+R(14,-156,35,9,'#fff',0,2)+D('M30,-172C22,-190 -2,-184 -8,-200C-30,-196 -36,-214 -56,-208C-40,-190 -10,-178 8,-172Z','#D5DBE0',2)+RS(-60,-130,150,30,'#fff',4)+[0,1,2,3,4].map(i=>R(-46+i*27,-122,16,13,'#BFE5F7',2,2)).join('')+RS(-104,-102,226,42,'#fff',4)+p+(o.el?'':[0,1,2,3,4,5,6].map(i=>R(-90+i*30,-92,18,16,'#BFE5F7',2,2)).join(''))+ln('M-140,-62V-76H140V-62M-110,-76v14M-80,-76v14M-50,-76v14M-20,-76v14M10,-76v14M40,-76v14M70,-76v14M100,-76v14',2)+S('M-158,-62H176C170,-36 158,-14 140,2H-134C-148,-18 -156,-40 -158,-62Z','#fff',-6,-6,2.6,'#CBD5DC')+D('M-148,-24H160L152,-10H-142Z','#4F8FCB',1.8)+[-110,-70,-30,10,50,90].map(a=>O(a,-42,6,'#BFE5F7',2)).join('')+'</g>'};
X.dalga=(w,y0,h,n,c='#fff',t=3)=>{const r=A.rast(t);let q='';for(let i=0;i<n;i++){const x=r()*w,y=y0+r()*(h-y0);q+=`M${x|0},${y|0}q10,-7 20,0t20,0`}return ln(q,2.2,c)};
X.tasDuvar=(x,y,w,h,t=3,ust)=>{const r=A.rast(t);let q='',n=Math.max(1,Math.round(h/24));const bh=h/n;for(let j=0;j<n;j++){let a=x-(j%2?12:0),e=x+w-(ust?j*(ust):0);while(a<e-6){const b=Math.min(26+r()*22,e-a);const x0=Math.max(a,x);q+=S(rr(x0,y-(j+1)*bh,Math.max(8,a+b-x0),bh,8),['#B9B2A6','#A9A397','#C6BFB2','#9C968C'][(r()*4)|0],-3,-3,2.2);a+=b}}return q};
X.tas=(x,y,k=1,c='#A9A397')=>G(x,y,k,S('M-26,2C-34,-14 -22,-30 -4,-30C16,-34 30,-18 26,0Q0,8 -26,2Z',c,-5,-5));
X.kapsi=(f='#D94B45')=>'';
// eldeki şeyler (0,0 avuç)
X.telefon=(k=1)=>G(0,0,k,RS(-11,-34,22,40,'#33393e',4,-2,0)+R(-8,-30,16,31,'#BFE5F7',1,1.4));
X.elma=(x,y,k=1,c='#D94B45')=>G(x,y,k,S('M0,-15C10,-24 26,-16 24,2C22,18 10,24 0,20C-10,24 -22,18 -24,2C-26,-16 -10,-24 0,-15Z',c,-4,-4,2.2)+ln('M0,-14q1,-8 5,-11',2.6,'#6b4526')+D('M4,-20q8,-9 16,-4q-5,8 -16,4Z','#6DB35A',1.6)+D('M-14,-6q2,-6 7,-6',"none",2.4,'#fff'));
X.bavul=(k,c='#5FA552')=>G(0,0,k,ln('M-14,8V-4Q-14,-8 -10,-8H10Q14,-8 14,-4V8',7)+ln('M-14,8V-4Q-14,-8 -10,-8H10Q14,-8 14,-4V8',3.4,koy(c,.6))+RS(-40,8,80,56,c,8)+ln('M-24,8V64M24,8V64',4,koy(c,.65))+R(-6,14,12,8,'#F5C842',1,1.6));
X.cayB=(x,y,k=1)=>G(x,y,k,E(0,0,17,5,'#fff',2)+S('M-9,-34H9C10,-24 4,-20 5,-14C7,-8 9,-6 7,-2H-7C-9,-6 -7,-8 -5,-14C-4,-20 -10,-24 -9,-34Z','#C8542B',-2,0,2)+D('M-9,-34H9L8.6,-28H-8.6Z','#EEF6FA',1.6));
X.masaAlcak=(x,y,w,h,f='#A8733F')=>go(x,y,w/2,9)+RS(x-w/2+14,y-h+8,12,h-8,koy(f,.85),1)+RS(x+w/2-26,y-h+8,12,h-8,koy(f,.85),1)+D(`M${x-w/2+18},${y-h-26}H${x+w/2-18}L${x+w/2},${y-h}H${x-w/2}Z`,f)+R(x-w/2,y-h,w,12,koy(f,.86),2);
X.ter=(x,y,k=1,a=0)=>rot(a,D('M0,-9Q-7,2 0,6Q7,2 0,-9Z','#8FCBEA',1.8,'#4F9CC8'),x,y,k);
X.dilim=(k=1)=>G(0,0,k,S('M-8,16L40,-30L40,24Z','#C98F52',0,0,2.2)+S('M-8,8L40,-42L40,8Z','#FBE9C9',-2,-3,2.2,'#E8BE84')+D('M-8,8q6,8 12,2t12,1t12,-1t12,-1V14H-8Z','#6DB35A',1.8)+D('M-6,14H40V19H-8Z','#D94B45',1.6));
X.lamba=(x,y,sc=1,c='#EE8F3F')=>ln(`M${x},0V${y-40*sc}`,4)+G(x,y,sc,E(0,16,120,46,'#FFF1A6',0,'opacity=".5"')+E(0,2,20,10,'#FBE28A',2)+S('M-18,-44H18L62,2H-62Z',c,-6,-2));
X.sepet=(x,y,w,h,f='#C98F52',ic='',sap=1)=>{const a=w/2;let q=sap?ln(`M${x-a+8},${y-h}C${x-a+6},${y-h-w*.72} ${x+a-6},${y-h-w*.72} ${x+a-8},${y-h}`,12)+ln(`M${x-a+8},${y-h}C${x-a+6},${y-h-w*.72} ${x+a-6},${y-h-w*.72} ${x+a-8},${y-h}`,7.4,f):'';q+=E(x,y-h,a,h*.16,koy(f,.6))+ic;const d=`M${x-a},${y-h}L${x-a*.8},${y-4}Q${x},${y+6} ${x+a*.8},${y-4}L${x+a},${y-h}Q${x},${y-h+h*.32} ${x-a},${y-h}Z`;let c='';for(let j=0;j<5;j++)for(let i=0;i<Math.ceil(w/22)+1;i++)c+=ln(`M${x-a+i*22-(j%2?11:0)},${y-h+16+j*(h-10)/5}q11,8 22,0`,2,koy(f,.68));return q+S(d,f,-6,-2)+clip(d,c)+D(d)+ln(`M${x-a},${y-h}Q${x},${y-h+h*.32} ${x+a},${y-h}`,7)+ln(`M${x-a},${y-h}Q${x},${y-h+h*.32} ${x+a},${y-h}`,3.6,koy(f,1.1))};
X.oturan=(o,sn)=>{const p=parcalar(o);return p.arka+p.govde+p.bas+p.kol};
// kapalı şapkalı dede ön ayar
X.dede={yas:'yasli',sac:'#C9CDD1',kas:'#aaa'};X.nine={yas:'yasli',sac:'#D5D8DB',kas:'#aaa',stil:'topuz'};X.ad={yas:'yetiskin'};
// boş gökyüzü + zemin
X.cayir=(w,h,zy,o={})=>R(0,0,w,h,o.gok||'#CDEBFA',0,0)+(o.bulut===0?'':A.bulut(w*.25,h*.14,w/900+.1)+A.bulut(w*.8,h*.2,w/900))+A.tepe(w,zy,h,o.c1||'#9BCB80',18)+D(`M-5,${zy+14}H${w+5}V${h+5}H-5Z`,o.c||'#A5D286',2.2)+A.cim(w,zy+20,h,o.n||14,o.c||'#A5D286',o.t||4);
X.sise='';
X.L={};
X.kosu=(L)=>{const sec=process.argv.slice(2);const P=Object.fromEntries(Object.entries(L).filter(([k])=>!sec.length||sec.some(s=>k.includes(s))));
 Q.baski(P,__dirname+'/png').then(()=>{require('child_process').execFileSync('python3',['-I','-c',`
import sys
from PIL import Image
W=[Image.open('${__dirname}/png/'+k+'.png').convert('RGB') for k in sys.argv[1:]]
W=[w.resize((800,int(w.height*800/w.width))) for w in W]
rows=[W[i:i+2] for i in range(0,len(W),2)]
H=sum(max(w.height for w in r)+12 for r in rows)
o=Image.new('RGB',(1612 if len(W)>1 else 800,H),(255,0,255));y=0
for r in rows:
  for i,w in enumerate(r): o.paste(w,(i*812,y))
  y+=max(w.height for w in r)+12
o.save('${__dirname}/t/son.jpg',quality=88)`,...Object.keys(P)]);console.log(Object.keys(P).join(' | '))})};
// aletler
X.cekic=(k=1)=>G(0,0,k,RS(-5,-60,10,84,'#C98F52',3,-2,0)+S('M-26,-74H14L26,-66V-58H-26Z','#7A828A',-2,-3));
X.testere=(x,y,k=1,a=0)=>rot(a,S('M-60,-14L70,-6V10L-60,16Z','#C9CDD1',0,-4)+ln('M-52,16'+[...Array(14)].map((_,i)=>`l5,7l4,-7.5`).join(''),2)+S('M-60,-20H-88C-108,-20 -108,24 -88,24H-58Z','#B9713A',-3,-3)+E(-82,2,10,10,'#fff',2),x,y,k);
X.rende=(x,y,k=1)=>G(x,y,k,go(0,2,64,7)+S('M-62,0V-24H46Q62,-24 62,-8V0Z','#C98F52',-4,-4)+S('M-12,-24L4,-56L16,-52L10,-24Z','#9AA3AB',-2,0)+S('M-52,-24C-56,-44 -48,-54 -36,-52C-34,-42 -38,-34 -34,-24Z','#8E5A34',-2,-2)+ES(38,-30,9,9,'#8E5A34'));
X.kup=(x,y,w,f)=>D(`M${x-w/2},${y}V${y-w}L${x-w/2+w*.3},${y-w*1.3}H${x+w/2+w*.3}V${y-w*.3}L${x+w/2},${y}Z`,koy(f,.8))+D(`M${x-w/2},${y-w}L${x-w/2+w*.3},${y-w*1.3}H${x+w/2+w*.3}L${x+w/2},${y-w}Z`,koy(f,1.12))+R(x-w/2,y-w,w,w,f,1);
X.kagit=(k=1,o={})=>G(0,0,k,S('M-24,-34L22,-36L26,28L-20,30Z','#fff',-2,-2)+ln('M-16,-24L16,-25M-15,-14L17,-15M-14,-4L17,-5M-14,6L10,5',2,'#A9B4BE'));
X.dukkan=(w,h,zy,d,z,ic='')=>A.duvar(w,h,zy,d,z,{desen:'nokta'})+ic;
X.tabure=(x,y,k=1,h=96)=>G(x,y,k,go(0,2,50,7)+ln(`M-30,0L-22,${-h}M30,0L22,${-h}`,11)+ln(`M-30,0L-22,${-h}M30,0L22,${-h}`,6.5,'#A8733F')+ln(`M-26,${-h*.4}H26`,8)+ln(`M-26,${-h*.4}H26`,4,'#A8733F')+RS(-44,-h-8,88,14,'#C08A50',5));
X.gozluk=(k,sc)=>{const n=nokta(k).burun;return G(n[0],n[1]-2*sc,sc,O(-17,0,12.5,'none',3)+O(17,0,12.5,'none',3)+ln('M-5,0H5M-29,-2L-44,-14M29,-2L44,-14',3))};
X.yagmur=(w,h,t=3,n=34,c='#7FA6C0')=>{const r=A.rast(t);let q='';for(let i=0;i<n;i++)q+=`M${(r()*w)|0},${(r()*h)|0}l-5,16`;return ln(q,2.2,c)};
X.top=(x,y,k=1,a=0)=>rot(a,ES(0,0,20,20,'#fff',-3,-3)+D('M0,-8L8,-2L5,7H-5L-8,-2Z','#33393e',1.6)+ln('M0,-8V-19M8,-2L18,-6M5,7L11,16M-5,7L-11,16M-8,-2L-18,-6',1.8)+D('M-6,-19Q0,-14 6,-19ZM17,-8Q13,0 19,4ZM-17,-8Q-13,0 -19,4ZM8,18L11,13L16,12ZM-8,18L-11,13L-16,12Z','#33393e',1.4),x,y,k);
X.begen=(k=1)=>G(0,0,k,S('M-10,-8C-14,-22 -12,-42 -3,-46C7,-48 9,-34 8,-18V0H-10Z','#F8D3AE',-2,-1)+S(rr(-16,-14,32,36,10),'#F8D3AE',-3,-2)+ln('M0,-4H15M0,5H15M0,14H14',1.8,'#B97E55'));
const Mo=require('module'),m_=new Mo(D0+'kisi_.js');m_.filename=D0+'kisi_.js';m_.paths=[];m_._compile(require('fs').readFileSync(D0+'kisi.js','utf8').replace('module.exports={','module.exports={EL_CIZ,'),D0+'kisi_.js');X.EL=m_.exports.EL_CIZ;
// büyük el: (x,y) bilek; a parmak yönü (0 aşağı); kol: kol rengi, L kol boyu
X.el=(tip,x,y,a,k,o={})=>{const ten=o.ten||'#F8D3AE',L=o.L||160,c=o.kol;return rot(a,D(`M-11,4V${-L}H11V4Z`,ten,2.2)+D(`M-10,2H10`,ten,0)+(c?RS(-17,-L,34,L-24,c,3,-2,0,2.2):''),x,y,k)+`<g transform="translate(${x},${y}) rotate(${a}) scale(${k*(o.bp||1)},${k})">${X.EL[tip](ten)}</g>`};
X.semsiye=(x,y,k=1,c='#F5C842',L=0)=>rot(0,ln(`M0,0V${-150-L}M0,0Q0,16 -14,14`,9)+ln(`M0,0V${-150-L}M0,0Q0,16 -14,14`,4.6,'#8E5A34')+G(0,-L,1,S('M-120,-120C-116,-200 -50,-226 0,-226C50,-226 116,-200 120,-120Q100,-138 80,-120Q60,-138 40,-120Q20,-138 0,-120Q-20,-138 -40,-120Q-60,-138 -80,-120Q-100,-138 -120,-120Z',c,-8,-5)+ln('M-40,-120C-36,-180 -18,-214 0,-226C18,-214 36,-180 40,-120M-80,-120C-72,-180 -40,-214 0,-226C40,-214 72,-180 80,-120',2,koy(c,.7))+ln('M0,-226V-238',5)),x,y,k);
module.exports={...Q,parcalar,A,X,go,D0,N1,H2,N2,N3};
