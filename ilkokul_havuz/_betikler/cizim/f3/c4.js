const f=require('./f.js');const{A,N2,K,C,st,pat,R,O,E,D,G,T,ln,yuz,gen,blok,tablo,sutun,ok,etk,poly,F}=f;
const EV=(x,y,t1)=>etk(x,y,t1,29,t1=='Evet'?'#D8EDCB':'#F8D9D2',14);
const kum='#E6C98A',tuz='#fff',un='#FBF6EA';
const A2={
taluscivi:()=>D('M-50,34Q-20,-20 0,-22Q22,-20 50,34Z','#E2B878')+[[-24,18,20],[-6,0,-30],[12,14,50],[0,26,10],[28,26,-20]].map(([x,y,a])=>ln(`M${x-6},${y}l12,${a/5}`,3,'#8A5A33')).join('')+G(-14,2,.62,A.civi())+G(22,0,.62,A.civi()),
unkepek:()=>A.yigin(un,'#A8733F',3.6),
kumlusu:()=>D('M-30,-44H30L24,44H-24Z','#F4FAFD')+D('M-28,-20H28L24,42H-24Z',pat('nokta','#D9D3B8','#9C7A3E',11),2)+D('M-25,22H25L24,42H-24Z','#C9A565',2),
el:()=>f.S.el,
};
// eğik şişe: yerel eksende taban (0,100), ağız (0,-120); açı 45 sağa
const sise=(mod)=>{const icP='M-48,100Q-54,100 -54,92V-50Q-54,-70 -22,-86V-112H22V-86Q54,-70 54,-50V92Q54,100 48,100Z';
 const ici=(x,y)=>{if(y>100||y<-112)return 0;if(y>-50)return Math.abs(x)<=54;if(y>-86)return Math.abs(x)<=22+32*(y+86)/36;return Math.abs(x)<=22};
 const c=Math.SQRT1_2,fn={1:(x,y)=>y,2:(x,y)=>c*x+c*y,3:(x,y)=>-y}[mod];const v=[];for(let x=-54;x<=54;x+=2)for(let y=-112;y<=100;y+=2)if(ici(x,y))v.push(fn(x,y));v.sort((a,b)=>b-a);const L=v[Math.floor(v.length/2)];
 const id='s'+mod;const yarim={1:`M-200,${L}H200V300H-200Z`,3:`M-200,${-L}H200V-300H-200Z`,2:(()=>{// c(x+y)>=L
  const k=L/c;return `M${k+300},-300L${k-300},300L${k+300},600L${k+900},-300Z`})()}[mod];
 return `<g transform="rotate(45)"><clipPath id="${id}"><path d="${icP}"/></clipPath>`+D(icP,'#F4FAFD',4)+`<g clip-path="url(#${id})">`+D(yarim,'#6DB9E8',3.5)+'</g>'+D(icP,'none',4.5)+R(-27,-134,54,26,C.kir,4,4)+ln('M-14,-134V-108M0,-134V-108M14,-134V-108',2)+'</g>'};
const findik=(x,y,cap)=>G(x,y,cap/100,O(0,0,48.5,'#B9783C',0,`stroke="${K}" stroke-width="${3*100/cap}"`)+D('M-44,-20Q0,-6 44,-20Q30,-49 0,-49Q-30,-49 -44,-20Z','#E3C08C',0,'',`stroke="${K}" stroke-width="${2.5*100/cap}"`)+D('M-24,2Q-28,20 -16,34M0,4V40M24,2Q28,20 16,34','none',0,'',`stroke="#7a4a20" stroke-width="${2*100/cap}" stroke-linecap="round"`));
const mk=5; // px/mm (sütun genişliği)
f.calis('',()=>({
'FB.3.4.1':{
O12:tablo({tem:'pano',ad:'Mutfaktaki Maddeler',ik:A.tencere(),ikk:.85,bas:['Katı','Sıvı','Gaz'],w:[250,280,300],s:34,rh:86,kalin:1,hf:'#FBE6A8',sat:[['tabak','sirke','balondaki hava'],['ayran','zeytinyağı',''],['ekmek','toz şeker','']]}),
T02:tablo({tem:'defter',ad:'Maddelerin Hâlleri',bas:['Katı','Sıvı','Gaz'],w:[240,290,300],s:34,rh:90,kalin:1,hf:'#CDE6CF',sat:[['taş','su','balondaki hava'],['süt','zeytinyağı',''],['kalem','meyve suyu','']]}),
T15:tablo({ad:'Ece’nin Tablosu',bas:['Madde','Hâli','Nedeni'],w:[260,160,440],s:32,rh:108,hf:'#F6D0C8',sat:[[{i:N2.bal(),k:.72,t:'Bal',yan:1},'Sıvı','Yavaş da olsa akar'],[{i:A.kase(un,un,pat('nokta','#fff',C.yes,16)),k:.8,t:'Un',yan:1},'Sıvı','Kaptan kaba dökülür'],[{i:'<g transform="rotate(-20)">'+R(-44,-18,88,38,'#F1A7B5',7)+R(-10,-18,54,38,C.mav,5)+'</g>',k:.78,t:'Silgi',yan:1},'Katı','Belirli bir şekli vardır'],[{i:ln('M-44,-14H18Q34,-14 34,-28Q34,-40 22,-40Q12,-40 12,-30M-44,4H36Q50,4 50,18Q50,32 38,32Q28,32 28,22M-44,22H8',6,'#6F9FC4'),k:.75,t:'Hava',yan:1},'Gaz','Her yere yayılır']]}),
T23:(()=>{let s=G(92,112,1.55,A.yag())+T(92,232,'zeytinyağı',29)+ok(156,96,216,96,8);const B=(cx,cy,w,h,t1,fz)=>R(cx-w/2,cy-h/2,w,h,fz,16,4)+blok(cx,cy,t1,33,w-26);
 s+=ok(340,140,300,250)+ok(610,140,680,232)+ok(600,340,520,434)+ok(780,340,820,434)+EV(300,196,'Evet')+EV(662,184,'Hayır')+EV(536,386,'Evet')+EV(822,386,'Hayır');
 s+=B(460,94,476,92,'Belirli bir şekli var mı?','#FCE9B8')+B(290,300,190,88,'Katı','#E9DDF3')+B(690,288,400,108,'Akıp kabın dibinde toplanır mı?','#FCE9B8')+B(510,484,190,88,'Sıvı','#D3E8F7')+B(820,484,130,88,'Gaz','#F1F3F5');return[910,548,s]})(),
T37:tablo({tem:'kagit',zf:'#FBF0E0',ad:'Maddelerin Şekli',bas:['',{i:A.bardakSu('#F4FAFD',.99),k:.75,t:'Bardakta'},{i:A.kase('#fff','#fff'),k:.8,t:'Kâsede'}],w:[230,300,300],s:32,rh:100,hf:'#fff',sat:[['Bilye','yuvarlak','yuvarlak'],['Ayran','bardak biçiminde','kâse biçiminde']]}),
T39:tablo({tem:'tahta',ad:'Gizemli Maddeler',bas:['','Belirli bir şekli var','Kapalı kutunun her yanını doldurur'],w:[240,250,330],s:32,rh:100,hf:'#CFE3F5',sat:[['1. madde','✓','✗'],['2. madde','✗','✓'],['3. madde','✗','✗']]}),
T45:(()=>{let s='';const k=[['tuz','buz','demir'],['ayran','zeytinyağı','bal'],['hava','su buharı']],fz=['#D9A25F','#8DB6D9','#9CC48C'];k.forEach((l,i)=>{const x=20+i*300,w=260;s+=T(x+w/2,56,`${i+1}. kutu`,36)+D(`M${x-8},96L${x+20},80H${x+w-20}L${x+w+8},96Z`,'#8a7a66')+R(x,96,w,320,fz[i],4,4);l.forEach((q,j)=>s+=R(x+20,120+j*96,w-40,76,'#FFFDF3',8,3)+T(x+w/2,169+j*96,q,33))});
 s+=`<g transform="rotate(-3 450 500)">`+R(290,456,320,88,'#FCE9B8',10,4)+T(450,512,'pudra şekeri',38)+'</g>';return[900,574,s]})(),
T48:(()=>{let s='';[1,2,3].forEach((m,i)=>{const x=160+i*310;s+=G(x,160,.98,sise(m))+D(`M${x-140},${160+.98*152*Math.SQRT1_2}`+`H${x+140}`,'none',7,C.kes)+T(x,332,`${m}. çizim`,34)});return[940,356,s]})(),
},
'FB.3.4.2':{
O11:tablo({ad:'Mıknatıs Deneyi',ik:A.miknatis(),bas:['','Mıknatısa yapıştı','Yapışmadı'],w:[340,270,230],s:32,rh:102,hf:'#F6D0C8',sat:[[{i:A.civi(),k:.8,t:'Çivi',yan:1},'✓',''],[{i:A.yigin(tuz,'#9aa5ae',2.4),k:.75,t:'Tuz',yan:1},'','✓'],[{i:A.yigin(kum,'#8a6a2c',2.6),k:.75,t:'Kum',yan:1},'','✓'],[{i:A.igne(),k:.8,t:'Toplu iğne',yan:1},'✓',''],[{i:A.dugme(),k:.85,t:'Plastik düğme',yan:1},'','✓']]}),
O13:(()=>{let s='';[['Karışımlar','#FCE9B8',[['Kumlu su',A2.kumlusu()],['Talaş ve çivi',A2.taluscivi()],['Un ve kepek',A2.unkepek()],['Aynı boyda kırmızı ve sarı boncuk',A.boncuk()]]],['Araçlar','#D3E8F7',[['Elek',A.elek()],['El',A2.el()],['Süzgeç kâğıtlı huni',A.huni()],['Mıknatıs',A.miknatis()]]]].forEach(([b,fz,l],i)=>{const x=20+i*490,w=i?390:440;s+=T(x+w/2,54,b,38);l.forEach(([t1,ic],j)=>{const y=80+j*150;s+=R(x,y,w,132,fz,14,3.5)+R(x+10,y+10,112,112,'#fff',8,2.5)+G(x+66,y+66,.88,ic)+blok(x+138,y+66,t1,30,w-150,'start')})});return[920,684,s]})(),
T03:(()=>{const p=3.5,el=[[20,'1. elek'],[14,'2. elek'],[8,'3. elek']];let s='';el.forEach(([d,a],i)=>{const y=40+i*160,x=170,g1=d*p,b=13,n=[5,7,10][i],w=n*g1+(n+1)*b;const W=450,x0=x+(W-w)/2;s+=T(80,y+70,a,33)+R(x,y+8,W,76,'#FBF1DD',0,0);s+=R(x-14,y,14,112,'#C98F52',2,3.5)+R(x+W,y,14,112,'#C98F52',2,3.5)+[...Array(n+1)].map((_,j)=>R(x0+j*(g1+b),y+86,b,14,'#6f7a85',3,2.5)).join('')+(x0-x>2?R(x,y+86,x0-x+b,14,'#6f7a85',2,2.5)+R(x+W-(x0-x)-b,y+86,x0-x+b,14,'#6f7a85',2,2.5):'')});
 s+=ln('M650,40V480',3,'#B9BEC4');[[24,'büyük',100],[17,'orta',270],[11,'küçük',410]].forEach(([d,a,y])=>s+=findik(770,y,d*p)+T(770,y+d*p/2+38,a,32));return[900,500,s]})(),
T12:(()=>{const p=4,te=8;let s=O(300,84,3*p,kum,2.5)+T(300,176,'kum tanesi',32)+D(poly([...Array(24)].map((_,i)=>{const a=i*15/57.29578,r=12*p*(1+[0,-.05,0,-.03,-.07,0][i%6]);return[600+r*Math.cos(a),84+r*Math.sin(a)]})),'#A9A29A',3.5)+ln('M576,70q14,-10 28,-4M604,104l18,-6',3,'#6f675e')+T(600,176,'çakıl',32)+ln('M20,206H900',3,'#D3D8DD');
 [[3,13],[13,4],[32,2]].forEach(([d,n],i)=>{const g1=d*p,w=n*g1+(n+1)*te,cx=[160,460,762][i],x=cx-w/2,y=232;let q='';for(let a=0;a<n;a++)for(let b=0;b<n;b++)q+=`M${x+te+a*(g1+te)},${y+te+b*(g1+te)}h${g1}v${g1}h${-g1}Z`;s+=`<path fill-rule="evenodd" d="M${x},${y}h${w}v${w}h${-w}Z${q}" fill="#98A2AB" ${st(i?2.5:1.4)}/>`+T(cx,556,`${i+1}. elek`,34)});return[920,580,s]})(),
T19:tablo({tem:'klip',ad:'Kerem’in Mıknatıs Deneyi',ik:A.miknatis(),bas:['Madde','Mıknatısa yapıştı mı?'],w:[430,300],s:32,rh:104,hf:'#D9CFEA',sat:[[{i:A.civi(),k:.8,t:'Çivi',yan:1},'Evet'],[{i:A.tel(),k:.72,t:'Bakır tel',yan:1},'Hayır'],[{i:A.atas(),k:.85,t:'Ataş',yan:1},'Evet'],[{i:A.folyo(),k:.8,t:'Alüminyum folyo',yan:1},'Hayır']]}),
T25:tablo({tem:'defter',ad:'Ayşe’nin Deney Defteri',bas:['Karışım','Kullanılan araç','Sonuç'],w:[230,270,340],s:31,rh:110,hf:'#FBE6A8',sat:[['Kum ve çivi','Mıknatıs','Çiviler mıknatısa yapıştı'],['Kumlu su','Makarna süzgeci','Kumun hepsi süzgeçte kaldı'],['Un ve kepek','İnce elek','Kepek elekte kaldı']]}),
T41:tablo({tem:'pano',ad:'Bugün Mutfakta',ik:A.tencere(),ikk:.85,w:[760],s:33,rh:82,alt:'#FFF8E3',sat:[['Haşlanan makarnayı suyundan ayırdık'],['Unu kepeğinden ayırdık'],['Çayı yapraklarından ayırdık'],['Mercimeğin taşlarını ayıkladık'],['Limonatayı çekirdeklerinden ayırdık']]}),
T50:tablo({tem:'kagit',zf:'#E6EDF5',ad:'Gizemli Karışım',bas:['',{i:O(0,8,27,'#AEB4BA')+ln('M-12,0q4,-10 12,-11',4,'#fff'),k:1,t:'Bilye'},{i:O(0,8,27,'#AEB4BA')+O(0,8,8,'#fff',2.5),k:1,t:'Boncuk'}],w:[340,240,240],s:32,rh:88,hf:'#fff',sat:[['Hâli','katı','katı'],['Büyüklüğü','nohut kadar','nohut kadar'],['Rengi','gri','gri'],['Mıknatısa çekilir mi?','evet','hayır']]}),
},
'FB.3.4.3':{
O04:sutun({ad:'Toplanan Cam Atık (torba)',k:['1. hafta','2. hafta','3. hafta','4. hafta'],v:[2,3,7,8],mx:10,adim:1,H:460,f:'#5FAE5A'}),
T07:(()=>{let s=R(8,8,1004,534,'#D9EBC8',14,4)+R(8,330,1004,92,'#7C838A',0,3.5)+ln('M40,376H990',5,'#fff').replace('/>',' stroke-dasharray="34 24"/>');s+=f.ev(128,316,140,104,pat('tugla',C.kir,'#8E1F1B',16))+etk(128,466,'Elif’in evi',29);
 const RN={mavi:'#4F8FCB','sarı':'#F5C842','yeşil':'#5FAE5A',gri:'#A9AFB5',kahverengi:'#94602F'};const kt=(x,a)=>G(x,232,1.75,A.kutuCop(RN[a]))+etk(x,128,a,a=='kahverengi'?28:29,'#fff',9);
 s+=kt(312,'mavi')+kt(438,'sarı')+kt(592,'yeşil')+kt(718,'gri')+kt(896,'kahverengi')+etk(375,466,'1. nokta',32)+etk(655,466,'2. nokta',32)+etk(896,466,'3. nokta',32);
 s+=f.agac(236,90,.6)+f.agac(520,86,.55)+f.agac(800,88,.6)+f.agac(60,112,.7);return[1020,550,s]})(),
T15:tablo({tem:'klip',ad:'Bir Haftada Toplanan Atıklar',bas:['Atık türü','Torba sayısı'],w:[340,340],s:34,rh:100,hf:'#CDE6CF',sat:[[{i:R(-32,-40,64,80,'#fff',3)+ln('M-20,-22H20M-20,-6H20M-20,10H20M-20,26H4',4,'#8D949B'),k:.85,t:'Kâğıt',yan:1},'9'],[{i:f.N.sise,k:.8,t:'Plastik',yan:1},'6'],[{i:R(-26,-34,52,76,'#DCF0EE',9)+R(-30,-46,60,14,'#AEB4BA',4)+ln('M-14,-18V20',4,'#fff')+ln('M14,-22V26',2.5,'#7FB5AE'),k:.85,t:'Cam',yan:1},'2']]}),
T27:sutun({ad:'Gün Sonunda Sarı Kutudaki Torbalar',kutu:1,k:['Pazartesi','Salı','Çarşamba','Perşembe','Cuma'],v:[2,4,6,0,0],soru:[3,4],W:980,mx:10,H:470,bw:110,s:28,f:C.sar,not:'Her kare 1 torbadır.'}),
T36:tablo({tem:'defter',ad:'Bir Haftada Çıkan Atık (torba)',bas:['','Önce','Sonra'],w:[290,230,230],s:36,rh:92,hf:'#D9CFEA',sat:[['Plastik','10','4'],['Kâğıt','8','7'],['Cam','3','3']]}),
T49:tablo({ad:'Çözüm Önerileri',bas:['Çözüm','Atığı azaltır mı?','Kaç lira?'],w:[430,230,200],s:32,rh:112,hf:'#CFE3F5',sat:[[{i:A.kutuCop(),k:.85,t:'Yeni sarı kutu alma',yan:1},'Hayır','900'],[{i:A.matara(),k:.8,t:'Evden matara getirme',yan:1},'Evet','0'],[{i:A.makine(),k:.78,t:'Okula su makinesi alma',yan:1},'Evet','8000']]}),
T50:sutun({ad:'Bir Günde Boşaltılan Kutular',k:['Mavi','Sarı','Yeşil','Kahverengi'],v:[4,9,2,6],mx:10,adim:1,H:470,f:['#4F8FCB','#F5C842','#5FAE5A','#94602F']}),
}}));
