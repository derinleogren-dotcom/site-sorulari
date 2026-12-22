const f=require('./f.js');const{A,N2,K,C,st,pat,R,O,E,D,G,T,ln,yuz,gen,blok,tablo,sutun,ok,etk}=f;
const FZ='#F4ECD8';
// fosiller, ~200 birim
const yaprakF=D('M0,70C-60,50 -84,-10 -52,-52L-36,-34L-24,-72L0,-94L24,-72L36,-34L52,-52C84,-10 60,50 0,70Z','#C08A3E',3.5)+ln('M0,96V-80M0,40L-46,4M0,40L46,4M0,6L-36,-32M0,6L36,-32M0,-30L-16,-56M0,-30L16,-56',3.5,'#6b4320');
const yaprakG=D('M0,92C-52,60 -56,-40 0,-94C56,-40 52,60 0,92Z','#B5803A',3.5)+ln('M0,112V-84M0,60L-32,34M0,60L32,34M0,28L-37,0M0,28L37,0M0,-6L-34,-32M0,-6L34,-32M0,-38L-20,-58M0,-38L20,-58',3.5,'#6b4320');
const kozalak=()=>{let s=D('M0,80C-60,70 -62,-10 -30,-60Q0,-100 30,-60C62,-10 60,70 0,80Z','#8A5A33',3.5);for(let r=0;r<6;r++){const y=56-r*24,n=[3,4,4,4,3,2][r],w=[24,23,23,20,18,16][r];for(let i=0;i<n;i++){const x=(i-(n-1)/2)*w;s+=D(`M${x-w*.56},${y-9}Q${x},${y+22} ${x+w*.56},${y-9}Q${x},${y-20} ${x-w*.56},${y-9}Z`,r%2?'#B07A48':'#9C6A3C',2.5)}}return s+ln('M0,-84V-98',7,'#6b4320')};
const kem=(d,w=7)=>ln(d,w+5)+ln(d,w,FZ);
const kurbagaI=kem('M0,-44V40',8)+kem('M-26,-22H26',6)+kem('M-26,-22L-60,4L-44,34M26,-22L60,4L44,34',6)+kem('M-44,34l-14,10M-44,34l-2,16M-44,34l10,13M44,34l14,10M44,34l2,16M44,34l-10,13',3.5)+kem('M0,34L-14,52M0,34L14,52',6)+kem('M-14,52L-66,34L-28,78L-74,92M14,52L66,34L28,78L74,92',6)+kem('M-74,92l-18,-6M-74,92l-20,6M-74,92l-12,14M74,92l18,-6M74,92l20,6M74,92l12,14',3.5)+kem('M-14,-6H14M-12,8H12M-10,22H10',4)+D('M-42,-54C-40,-92 -16,-104 0,-104C16,-104 40,-92 42,-54Q0,-34 -42,-54Z',FZ,3.5)+E(-19,-72,10,12,'#6E737A',3)+E(19,-72,10,12,'#6E737A',3)+O(-5,-92,2,'#333',0)+O(5,-92,2,'#333',0)+ln('M-34,-56Q0,-42 34,-56',2.5);
const balikI=kem('M-52,0H78',7)+[-36,-20,-4,12,28,44,58].map((x,i)=>{const h=[34,40,40,36,28,20,13][i];return kem(`M${x},0Q${x+8},${-h*.6} ${x+18},${-h}M${x},0Q${x+8},${h*.6} ${x+18},${h}`,4)}).join('')+D('M76,0L112,-36L102,0L112,36Z',FZ,3.5)+ln('M82,0L108,-24M82,0H100M82,0L108,24',2.5)+D('M-114,6C-100,-30 -70,-42 -48,-34Q-38,0 -48,34C-70,40 -100,30 -114,6Z',FZ,3.5)+O(-80,-10,8,'#6E737A',3)+ln('M-112,8L-90,10M-60,-28Q-50,0 -60,28',3)+ln('M-14,-44Q14,-62 40,-40',4);
const yildizD=()=>{let p='';for(let i=0;i<5;i++){const a=(-90+i*72)/57.29578,b=a+36/57.29578,q=(r,t)=>`${(r*Math.cos(t)).toFixed(1)},${(r*Math.sin(t)).toFixed(1)}`;p+=(i?'L':'M')+q(82,a-.1)+`Q${q(98,a)} ${q(82,a+.1)}L${q(34,b)}`}let s=D(p+'Z','#E0A872',3.5);for(let i=0;i<5;i++){const a=(-90+i*72)/57.29578;for(const r of[0,16,30,44,58,72])s+=O(r*Math.cos(a),r*Math.sin(a),r>50?3:4,'#8a5a33',0)}return s};
const ammonit=()=>{let L1=[],L2=[],rb='';const N=150,T0=2.6*2*Math.PI;const rr=t=>88*Math.pow(.40,(T0-t)/(2*Math.PI));for(let i=0;i<=N;i++){const t=T0*i/N,r=rr(t);L1.push([r*Math.cos(t),r*Math.sin(t)])}
 let s=D(f.poly(L1.slice(-Math.round(N/2.6)-1)),'#C9BBA0',3.5);for(let t=T0-2*Math.PI*1.9;t<=T0+.01;t+=.23){const r=rr(t),q=r*.42;rb+=`M${q*Math.cos(t-.12)},${q*Math.sin(t-.12)}Q${r*.72*Math.cos(t-.02)},${r*.72*Math.sin(t-.02)} ${r*.98*Math.cos(t)},${r*.98*Math.sin(t)}`}
 return s+ln(rb,2.6,'#7d6d50')+ln('M'+L1.map(p=>p.map(v=>v.toFixed(1)).join(',')).join('L'),4)};
const kart=(cx,y,t1,w=330)=>R(cx-w/2,y,w,84,'#FBF3DF',12,3.5)+T(cx,y+54,t1,36);
f.calis('',()=>({
'FB.3.3.1':{
O06:tablo({ad:'Yusuf’un Taşları',bas:['','Yapısı','Ağırlığı','Suda'],w:[330,200,170,150],hf:'#E3D7C6',rh:112,s:31,sat:[[{i:A.tas('granit','#D2CBC6'),k:.86,t:'Granit',yan:1},'benekli','ağır','battı'],[{i:A.tas('delik','#CFC8BE'),k:.86,t:'Sünger taşı',yan:1},'delikli','hafif','yüzdü'],[{i:A.tas('kum','#E2B878'),k:.86,t:'Kumtaşı',yan:1},'kum taneli','ağır','battı'],[{i:A.tas('delik','#B9A79C'),k:.86,t:'Bilinmeyen taş',yan:1},'delikli','hafif','?']]}),
T23:sutun({ad:'Okul Müzesindeki Örnekler',kutu:1,k:['Granit','Bakır','Mermer','Altın'],v:[4,2,3,1],mx:5,H:400,bw:130,f:'#8FBF9F',s:32,not:'Her kutu 1 örnektir.'}),
T31:tablo({tem:'defter',ad:'Çizme Deneyi',ik:A.civi(),bas:['','Tırnakla','Çiviyle'],w:[240,260,260],s:34,rh:92,hf:'#FBE6A8',sat:[['Kalsit','çizilmedi','çizildi'],['Kuvars','çizilmedi','çizilmedi'],['Talk','çizildi','çizildi']]}),
T34:tablo({tem:'kagit',zf:'#F1EBDD',ad:'Kayaçların Özellikleri',bas:['','Parlatılabilir','Çiviyle çizilir'],w:[290,250,250],s:32,rh:108,hf:'#E3D7C6',sat:[[{i:A.tas('granit','#D2CBC6'),k:.85,t:'Granit',yan:1},'✓','✗'],[{i:A.tas()&&D('M-48,20C-56,-6 -34,-32 -6,-32C26,-36 50,-14 48,14C44,34 -36,38 -48,20Z','#F4F4F2')+ln('M-40,-8Q-20,4 -8,-10T22,-6T44,-8M-30,22Q-8,8 8,18T38,12',2.5,'#9AA3AA'),k:.85,t:'Mermer',yan:1},'✓','✓'],[{i:A.tas('kum','#E2B878'),k:.85,t:'Kumtaşı',yan:1},'✗','✓']]}),
T47:(()=>{let s=R(8,8,884,560,C.kah,8,4)+R(26,26,848,524,'#D9E7D2',3,3)+ln('M450,40V536',3.5);[['Kayaçlar',['Granit','Bakır','Kumtaşı']],['Madenler',['Demir','Altın','Kömür']]].forEach(([a,l],i)=>{const cx=238+i*424;s+=T(cx,88,a,40)+ln(`M${cx-120},106H${cx+120}`,4);l.forEach((q,j)=>s+=kart(cx,142+j*128,q)+O(cx,144+j*128,10,C.kir,3))});return[900,576,s]})(),
T48:sutun({ad:'Ocakta Kalan Bakır (vagon)',ikk:.95,ik:A.vagon(),kutu:1,k:['1. yıl','2. yıl','3. yıl','4. yıl'],v:[8,6,4,0],soru:[3],mx:9,H:470,bw:130,f:'#D9854F',s:32,not:'Her kutu 1 vagon bakırdır.'}),
},
'FB.3.3.2':{
O11:tablo({tem:'klip',ad:'Üç Hayvan, Üç Yer',bas:['Yer','Ne oldu?'],w:[290,470],s:32,rh:100,hf:'#CFE3F5',sat:[['Göl dibi','Hemen çamurla örtüldü'],['Orman yolu','Açıkta kaldı, tilkiler buldu'],['Dere yatağı','Hızlı su sürükledi']]}),
O14:(()=>{const w=940;let s=R(0,0,w,960,'#D3EBF7',0,0)+G(850,46,.7,A.gunes())+D('M130,44q14,-24 38,-14q16,-20 36,0q26,-4 26,16q0,14 -18,14H140q-20,-2 -10,-16Z','#fff',2.5);
 s+=D('M0,372Q230,352 470,374T940,364V100H0Z','#F3DD96',3.5)+D('M0,372Q230,352 470,374T940,364V720H0Z','#AEB4BA',3.5)+D('M0,658Q240,680 470,668T940,664V960H0Z','#6E4A30',3.5);
 for(let i=0;i<34;i++){const x=(i*137)%920+10,y=(i*71)%230+130;s+=O(x,y,2.6,'#B99A3E',0)}for(let i=0;i<16;i++){const x=(i*173)%900+10,y=(i*59)%220+400;s+=ln(`M${x},${y}h24`,2.5,'#8a9198')}for(let i=0;i<20;i++){const x=(i*191)%900+20,y=(i*83)%240+700;s+=D(`M${x},${y}l7,-6l8,5l-4,7z`,'#8A6244',1.5)}
 s+=D('M0,86Q240,98 470,88T940,92V112Q700,122 470,112T0,114Z','#7DB765',3.5)+[...Array(47)].map((_,i)=>ln(`M${10+i*20},92l-4,-16M${10+i*20},92l5,-13`,3,'#4D8A40')).join('');
 const e=(x,y,k,c,a,yy)=>`<g transform="translate(${x},${y}) scale(${k})">${c}</g>`+etk(x,yy,a,31,'#FFFDF3',14);
 s+=e(170,212,.92,yaprakF,'yaprak',334)+e(470,206,1,'<g transform="scale(1.2,.86)">'+yaprakG+'</g>','yaprak',334)+e(770,216,1.0,kozalak(),'kozalak',334);
 s+=e(250,498,1.08,kurbagaI,'kurbağa',634)+e(660,494,1.35,balikI,'göl balığı',614);
 s+=e(260,792,1.1,yildizD(),'deniz yıldızı',922)+e(670,784,1.02,ammonit(),'ammonit',922);
 return[w,960,s+R(2,2,w-4,956,'none',0,4)]})(),
T15:tablo({ad:'Bulunan Fosiller',bas:['',{i:A.kabuk(),k:.8,t:'Deniz kabuğu'},{i:G(0,0,.45,yaprakG),k:.95,t:'Ağaç yaprağı'}],w:[280,280,280],s:33,rh:100,hf:'#F6F1E4',sat:[['Üst katman','0','6'],['Orta katman','3','2'],['Alt katman','7','0']]}),
T29:tablo({tem:'pano',ad:'Model ve Gerçek',bas:['','Kerem’in modeli','Gerçek fosil'],w:[260,280,280],s:32,rh:92,hf:'#D9CFEA',sat:[['İzi alan','hamur','çamur'],['İzi bırakan','kabuk','canlı'],['Geçen süre','birkaç dakika','?']]}),
T37:sutun({ad:'Müzedeki Fosiller',kutu:1,k:['Balık iskeleti','Yaprak izi','Deniz kabuğu'],v:[3,5,4],mx:6,H:420,bw:150,f:'#C9B2E0',s:32,not:'Her kutu 1 fosildir.'}),
}}));
