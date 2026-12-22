const e=require('./e.js');const{K,C,st,pat,R,O,E,D,G,T,ln,poly,agac,ev,N,B,Y,HV,TH,TT,etk,rot,kuz,uret,cam,M,pik,ser,tab,bul}=e;
const sr=n=>[...Array(n).keys()];const GN=['Pazartesi','Salı','Çarşamba','Perşembe','Cuma','Cumartesi','Pazar'];
const gu='gunes',ya='yagmur',bu='bulut',ka='kar',ru='ruzgar',si='sis';
// yağmur ölçer: 0..50 -> yk px/10mm, su mm
const olcer=(x,yb,w,yk,su,yaz=1)=>{const H=5*yk+36;let s=D(`M${x-w/2-14},${yb-H-22}H${x+w/2+14}L${x+w/2},${yb-H}V${yb}Q${x+w/2},${yb+14} ${x+w/2-14},${yb+14}H${x-w/2+14}Q${x-w/2},${yb+14} ${x-w/2},${yb}V${yb-H}Z`,'#F2FAFE',0);
 s+=D(`M${x-w/2},${yb-su/10*yk}H${x+w/2}V${yb}Q${x+w/2},${yb+14} ${x+w/2-14},${yb+14}H${x-w/2+14}Q${x-w/2},${yb+14} ${x-w/2},${yb}Z`,'#6FB7E6',2.5);
 s+=D(`M${x-w/2-14},${yb-H-22}H${x+w/2+14}L${x+w/2},${yb-H}V${yb}Q${x+w/2},${yb+14} ${x+w/2-14},${yb+14}H${x-w/2+14}Q${x-w/2},${yb+14} ${x-w/2},${yb}V${yb-H}Z`,'none',5);
 for(let i=0;i<=5;i++)s+=ln(`M${x+w/2-26},${yb-i*yk}H${x+w/2+18}`,4)+(yaz?T(x+w/2+28,yb-i*yk+11,i*10,34,'start'):'');for(let i=0;i<5;i++)s+=ln(`M${x+w/2-14},${yb-(i+.5)*yk}H${x+w/2+8}`,2.5);return s+(yaz?T(x+w/2+30,yb-5*yk-32,'mm',34,'start'):'')};
// termometre
const termo=(x,yt,b,mx,v,o={})=>{const yb=yt+mx*b,w=o.w||150;let s=o.duv?R(x-w/2,yt-46,w,mx*b+130,'#F6E3B4',18,4)+O(x,yt-28,5,'#fff',2):'';const tx=x-(o.ks??26);
 s+=R(tx-11,yt-18,22,mx*b+40,'#fff',11,3.5)+O(tx,yb+38,24,C.kir,3.5)+R(tx-6,yb-v*b,12,v*b+30,C.kir,0,0);
 for(let i=0;i<=mx;i++)s+=ln(`M${tx+14},${yb-i*b}H${tx+(i%5?24:34)}`,i%5?1.8:3.5)+(i%5||o.yazsiz?'':T(tx+42,yb-i*b+11,i,31,'start'));return s+(o.yazsiz?'':T(tx+36,yb+52,'°C',32,'start'))};
// rüzgâr çorabı: a = yataydan aşağı derece
const corap=(x,y,a,h=250,L=150)=>ln(`M${x},${y+h}V${y-16}`,11,K)+ln(`M${x},${y+h}V${y-16}`,6,'#B9BEC4')+R(x-26,y+h-6,52,12,'#8D949B',3,3)+rot(x+4,y,a,sr(5).map(i=>{const l=L/5,p=t=>24-t*10/5;return D(`M${i*l},${-p(i)}L${(i+1)*l},${-p(i+1)}V${p(i+1)}L${i*l},${p(i)}Z`,i%2?'#fff':C.tur,3)}).join('')+E(0,0,6,24,'#C96A1E',3));
const LJ='1 simge = 1 gün',L2='1 simge = 2 gün';
e.basla(async()=>{
const k31=(x,y,n,q)=>{const lb=['Güneşli','Bulutlu','Yağmurlu','Karlı'],ic=[gu,bu,ya,ka];return T(x+210,y+30,n+'. grafik',34)+R(x,y+44,420,280,'#fff',8,4)+R(x+2,y+46,136,276,'#EAF2F8',6,0)+q.map((m,i)=>(i?ln(`M${x},${y+44+70*i}H${x+420}`,2):'')+T(x+68,y+44+70*i+46,lb[i],30)+sr(m).map(j=>G(x+185+j*78,y+44+70*i+35,.58,HV[ic[i]])).join('')).join('')+ln(`M${x+138},${y+44}V${y+324}`,3)+R(x,y+44,420,280,'none',8,4)};
await uret('SB.4.3.4',{
O05:(()=>{let d='M30,22';for(let i=0;i<22;i++)d+=`l20,${i%2?-9:9}l20,${i%2?7:-7}`;d='M24,26';for(let x=24;x<936;x+=24)d+=`L${x+12},${20+(x*7%5)*2}L${x+24},${26-(x%3)*3}`;d+='L932,396';for(let x=932;x>26;x-=24)d+=`L${x-12},${402-(x*5%4)*3}L${x-24},${396+(x%4)*2}`;return[960,420,D(d+'Z','#F3EFE2',3.5)+T(480,78,'HAVA TAHMİNİ',42)+ln('M60,94H900M60,100H900',2)+[['Cuma',gu,18],['Cumartesi',ya,12],['Pazar',ka,1],['Pazartesi',bu,9]].map(([a,k,t],i)=>{const x=56+i*214;return R(x,118,206,254,'#fff',4,3.5)+R(x,118,206,56,'#DAD5C6',4,3.5)+T(x+103,157,a,34)+G(x+103,240,1.08,HV[k])+T(x+103,350,t+' °C',42)}).join('')]})(),
O06:pik({bas:'Kasım Ayında Hava',rows:[[gu,'Güneşli',5],[bu,'Bulutlu',4],[ya,'Yağmurlu',6]],ar:104,is:.88,alt:L2}),
O09:(()=>{const l=[ya,ya,bu,gu,ru,ya,bu,gu,ya,ru],b=sr(10).map(i=>i+1);const a=ser({l:l.slice(0,5),b:b.slice(0,5),ts:34,ch:130}),c=ser({l:l.slice(5),b:b.slice(5),ts:34,ch:130,y:225});return[900,430,a[2]+c[2]]})(),
T01:pik({W:760,lw:200,ar:115,is:.88,rh:112,rows:[[gu,(x,cy)=>hd(x,cy,1,gu),4],[ru,(x,cy)=>hd(x,cy,2,ru),3],[si,(x,cy)=>hd(x,cy,3,si),2],[ka,(x,cy)=>hd(x,cy,4,ka),1]],x:20}),
T02:ser({l:[[ya,ru],gu,[gu,ru],ka,bu],b:GN.slice(0,5),ts:33,ch:150,W:940,is:.98}),
T04:tab({bas:'Gözlem Planları',w:[150,270,300,240],rh:92,ts:32,kol:['Öğrenci','Nerede','Ne zaman','Kaç gün'],rows:[['Ece','okul bahçesi','hep 12.00’de','her gün'],['Kerem','okul bahçesi','değişik saatlerde','her gün'],['Ayşe','her gün\nbaşka yerde','hep 12.00’de','her gün'],['Yusuf','okul bahçesi','hep 12.00’de','haftada\nbir gün']]}),
T07:(()=>{const t=tab({bas:'Gözlem Sonucu',w:[160,120],hh:.001,kol:['',''],rh:80,rows:[['Güneşli','4 gün'],['Yağmurlu','6 gün']]}),p=pik({x:0,bas:'Kerem’in Grafiği',W:690,lw:150,ar:79,is:.72,rh:100,rows:[[gu,'Güneşli',4],[ya,'Yağmurlu',6]],alt:L2});return[1005,390,G(0,20,1,t[2])+G(330,20,1,p[2])]})(),
T08:pik({bas:'Ocak Ayındaki Karlı Günler',lw:130,ar:88,is:.8,rows:[[ka,'1. yıl',8],[ka,'2. yıl',5],[ka,'3. yıl',2]],alt:LJ,renk:'#EDE9F6'}),
T10:(()=>{const p=pik({rh:210,W:900,lw:190,rows:[[gu,'Güneşli',0],[ya,'Yağmurlu',0]],alt:LJ});return[900,p[1],p[2]+sr(3).map(i=>G(322+i*222,125,1.95,HV.gunes)).join('')+sr(5).map(i=>G(245+i*64,335,.52,HV.yagmur)).join('')]})(),
T11:[900,330,[ya,ka,'karma','firtina'].map((k,i)=>R(20+i*218,20,206,230,'#F4F9FD',16,4.5)+G(123+i*218,135,1.6,HV[k])+T(123+i*218,304,i+1,46)).join('')],
T12:[900,560,[['Pazartesi',10,210],['Salı',30,650]].map(([a,v,x])=>R(x-190,470,380,14,'#7DBE6A',4,3)+olcer(x-30,454,150,66,v)+T(x,535,a,40)).join('')],
T13:(()=>{const p=(b,l,x,r)=>G(x,0,1,pik({x:0,W:625,bas:b,lw:148,ar:47,is:.44,rh:92,ts:34,renk:r,rows:[[gu,'Güneşli',l[0]],[bu,'Bulutlu',l[1]],[ya,'Yağmurlu',l[2]]]})[2]);return[1215,440,p('Kerem’in ilçesi',[4,3,8],15,'#EAF2F8')+p('Kuzeninin ilçesi',[9,3,3],615,'#FCEFD6')+R(445,376,310,52,'#FFF6D8',10,2.5)+T(600,413,LJ,36)]})(),
T15:ser({l:[si,gu,ya],b:['Sabah','Öğle','Akşam'],W:760,ts:38,ch:180,is:1.35,r:['#FCEBC4','#FBE0C4','#D9DDF2']}),
T17:[1000,440,[['Pazartesi',86],['Salı',45],['Çarşamba',0],['Perşembe',70]].map(([a,d],i)=>{const x=15+i*245;return R(x,20,235,340,'#EAF5FB',8,4)+corap(x+52,100,d,236,150)+T(x+117,410,a,38)}).join('')],
T19:pik({bas:'Nisan Ayında Hava',W:760,ar:125,is:.95,rh:108,lw:200,rows:[[gu,'Güneşli',4],[bu,'Bulutlu',3],[ya,'Yağmurlu',3]],alt:'1 simge = …'}),
T24:[900,560,[12,8,15,10].map((v,i)=>termo(122+i*219,76,17,20,v,{duv:1,w:176,ks:34})+T(122+i*219,535,GN[i],38)).join('')],
T29:(()=>{const p=pik({W:900,rh:124,lw:190,rows:[[gu,'Güneşli',0],[ru,'Rüzgârlı',0],[ya,'Yağmurlu',0]]});const cy=i=>20+124*(i+.5),d=(x,y,k)=>O(x,y,52,'#F4F9FD',3.5)+G(x,y,.7,HV[k]);let s=p[2];sr(5).forEach(i=>s+=d(285+i*124,cy(0),gu));sr(3).forEach(i=>s+=d(285+i*124,cy(1),ru));const X=285+3*124,Yy=cy(1);s+=`<clipPath id="yr"><rect x="${X-60}" y="${Yy-60}" width="60" height="120"/></clipPath><g clip-path="url(#yr)">${d(X,Yy,ru)}</g>`+ln(`M${X},${Yy-52}V${Yy+52}`,3.5);sr(4).forEach(i=>s+=d(285+i*124,cy(2),ya));return[900,480,s+R(150,410,600,54,'#FFF6D8',10,2.5)+T(450,448,'1 simge = 2 gün, yarım simge = 1 gün',34)]})(),
T31:(()=>{const c=ser({l:[gu,ya,ya,bu,gu,ya,ka],b:GN,ts:27,W:940,ch:104});return[940,900,c[2]+k31(35,200,1,[3,1,2,1])+k31(485,200,2,[2,1,3,1])+k31(35,545,3,[2,1,3,0])+k31(485,545,4,[2,2,3,1])]})(),
T33:(()=>{const t=tab({w:[160,215,190,235,190],rh:190,ts:32,kol:['','Pazartesi','Salı','Çarşamba','Perşembe'],rows:[['Günlüğüm','Çizmemle su\nbirikintilerine\nbastım.','Güneş\ngözlüğümü\ntaktım.','Beyaz perdeden\nkarşı apartmanı\ngöremedim.','Kardan adam\nyaptık.'],['Simge',...[ya,gu,ru,ka].map(k=>(x,y)=>G(x,y,1.3,HV[k]))]]});return t})(),
T34:pik({ar:91,is:.8,lw:200,rows:[[gu,'Güneşli',7],[ya,'Yağmurlu',6],[bu,'Bulutlu',4],[si,'Sisli',2]],alt:LJ,renk:'#E8F1E0'}),
T38:ser({l:[gu,ya,ya,bu,gu,gu,gu,ya,ya,bu,ya],b:sr(11).map(i=>i+1),W:1000,ts:36,ch:112,is:.74}),
T41:[940,820,D('M60,150C40,60 200,30 330,60C470,20 640,20 700,80C840,70 920,200 890,330C930,460 900,600 800,650C760,780 560,800 440,770C300,810 120,770 90,640C20,540 30,280 60,150Z','#E3F0D3',5)+D('M70,560C200,600 280,540 330,600S250,720 210,770','none',0)+ln('M320,300C250,330 210,290 60,330M620,320C700,280 760,330 890,300M330,560C300,640 230,650 150,730M630,560C700,620 740,620 800,650M320,300C360,250 330,160 330,60M620,320C590,250 640,160 640,45M320,300C300,400 340,480 330,560H630C650,480 600,400 620,320',3,'#7d8a68').replace('/>',' stroke-dasharray="14 10"/>')
 +[['Ortaköy',bu,470,400],['Yaylaköy',ka,480,150],['Taşköy',ya,770,430],['Kıyıköy',gu,475,630],['Ovaköy',ru,180,440]].map(([a,k,x,y])=>G(x,y,1.35,HV[k])+T(x,y+104,a,38)).join('')+kuz(885,115,1.2)],
T42:(()=>{const c=ser({l:[gu,ya,'?',gu,bu,gu,bu],b:GN,ts:27,W:940,ch:104});const p=pik({y:195,W:700,ar:135,is:.8,rh:88,rows:[[gu,'Güneşli',3],[bu,'Bulutlu',2],[ya,'Yağmurlu',2]],alt:LJ});return[940,p[1],c[2]+G(120,0,1,p[2])]})(),
T46:pik({bas:'Geçen Yıl Ocak Ayında Hava',W:1000,lw:160,ar:56,is:.51,rh:92,rows:[[gu,'Güneşli',4],[bu,'Bulutlu',5],[ya,'Yağmurlu',8],[ka,'Karlı',14]],alt:LJ,renk:'#E3EEF7',bs:42}),
T47:[900,500,[0,1,2].map(i=>R(20+i*292,20,276,390,['#EAF5FB','#FCF3DF','#E8F1E0'][i],14,4)+T(158+i*292,470,i+1,50)).join('')+olcer(148,360,120,52,15,0)+termo(450,86,11,20,14,{duv:1,w:120,ks:10,yazsiz:1})+corap(650,120,22,250,170)],
T48:[640,640,R(20,20,600,600,'#FFFDF6',18,5)+T(320,82,'Simgelerim',46)+ln('M50,104H590',3)+[[gu,'Güneşli'],[bu,'Bulutlu'],[ya,'Yağmurlu'],[ya,'Karlı']].map(([k,a],i)=>(i?ln(`M50,${104+i*126}H590`,1.8,'#bbb'):'')+G(170,167+i*126,1.08,HV[k])+T(300,180+i*126,a,42,'start')).join('')],
});
function hd(x,cy,n,k){return T(x-76,cy+13,n+'.',36)+G(x-20,cy,.72,HV[k])+`<rect x="${x+30}" y="${cy-22}" width="60" height="44" rx="6" fill="#fff" stroke="#777" stroke-width="2.5" stroke-dasharray="8 6"/>`}
});
