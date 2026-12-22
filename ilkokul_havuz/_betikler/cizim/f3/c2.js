const f=require('./f.js');const{A,N2,K,C,st,pat,R,O,E,D,G,T,ln,yuz,gen,blok,tablo,sutun,cizgi,ok,etk,defter,yaprak,F}=f;
const ses=(x,y,n,c,s=1,ad=26,r0=24,dr=9)=>[...Array(n)].map((_,i)=>{const r=r0+i*dr,X=x+s*i*ad;return ln(`M${X},${y-r}Q${X+s*r*.8},${y} ${X},${y+r}`,6,c)}).join('');
const soru=(cx,cy,w,h,t1,fz)=>R(cx-w/2,cy-h/2,w,h,fz,16,4)+blok(cx,cy,t1,32,w-24);
const EV=(x,y,t1)=>etk(x,y,t1,28,t1=='Evet'?'#D8EDCB':'#F8D9D2',14);
// karton kutu: iç koyu, dış kahverengi, kesit
const kutuK=(x,y,w,h,b=16)=>R(x,y,w,h,C.kah,4,3.5)+R(x+b,y+b,w-2*b,h-2*b,'#4A4550',0,3);
const saksiK=(x,y,k)=>G(x,y,k,f.saksi('#C97B4A'));
const gov=(d,w=8)=>ln(d,w+5)+ln(d,w,'#8CC97B');
const yy=(x,y,a,k)=>`<g transform="translate(${x},${y}) rotate(${a}) scale(${k})">${D('M0,0C-20,-14 -18,-40 0,-52C18,-40 20,-14 0,0Z','#8CC97B',3)}</g>`;
const oda=(cx,cy,n)=>R(cx-85,cy-72,170,144,'#F6EFD9',4,4)+R(cx-85,cy-72,170,20,'#B98B5E',4,4)+R(cx-34,cy-22,68,94,C.kah,2,3)+O(cx+22,cy+28,4.5,C.sar,2)+etk(cx,cy+106,n+'. oda',32);
f.calis('',()=>({
'FB.3.2.1':{
T18:tablo({tem:'defter',ad:'Bir Damla Sütteki Mikroskobik Canlılar',ik:A.buyutec(),ikk:.85,bas:['Sütün yeri','İlk gün','Ertesi gün'],w:[360,200,220],s:33,rh:90,hf:'#CFE3F5',sat:[['Tezgâh','10','90'],['Buzdolabı','10','20']]}),
T22:(()=>{let s='';[[20,'#FDF0D6','Süt + 1 kaşık yoğurt','Sabah: yoğurt oldu',1],[480,'#E3F0FA','Yalnız süt','Sabah: süt olarak kaldı',0]].forEach(([x,fz,a,b,y])=>{const c=x+200;s+=R(x,20,400,520,fz,18,4)+etk(c,68,'Ilık yer, bir gece',30,'#FBD9A0')+blok(c,136,a,32,370)+G(c,320,2.5,A.kase('#fff',y?'#FFFFFF':'#F4FAFF',y?pat('dik','#fff',C.kir,18):pat('nokta','#fff',C.mav,18)));
 if(y)s+='<g transform="translate('+(c+62)+',235) rotate(28)">'+R(-7,-62,14,90,'#D3D8DD',6,3)+E(0,40,20,27,'#D3D8DD')+E(0,38,15,19,'#fff',2)+'</g>';
 s+=R(x+14,434,372,92,'#fff',10,3)+blok(c,480,b,30,350)});return[900,560,s]})(),
T25:(()=>{let s=ok(340,122,205,196)+ok(560,122,650,196)+ok(560,300,440,372)+ok(740,300,800,372)+EV(645,152,'Evet')+EV(236,152,'Hayır')+EV(462,326,'Evet')+EV(806,326,'Hayır');
 s+=soru(450,74,470,92,'Gözle görülebilir mi?','#FCE9B8')+R(500,204,300,96,'#fff',16,4,'stroke-dasharray="13 9"')+T(650,264,'…',52);
 s+=O(180,300,96,'#E3F0FA',4)+G(180,300,1.6,A.mikrop())+blok(180,440,'mikroskobik canlı',31,240)+G(420,455,1.0,N2.kopek('#D9A25F','#8A5A2B'))+T(420,580,'köpek',31)+G(720,478,1.12,A.kirazagac())+T(720,580,'ağaç',31)+G(870,490,1,A.mantar())+blok(870,592,'şapkalı\nmantar',31,190);return[980,646,s]})(),
T43:(()=>{const M=[['Balık',5,()=>A.balik(C.tur)],['Kurbağa',3,()=>A.kurbaga()],['Nilüfer',4,()=>A.nilufer()],['Saz',2,()=>A.saz()]];let s=T(450,56,'Göletteki Canlılar',38);M.forEach(([a,n,d],i)=>{const y=90+i*118;s+=R(20,y,200,118,'#D8EEF6',0,3)+T(120,y+70,a,34)+R(220,y,660,118,i%2?'#fff':'#F4FAFC',0,3);for(let j=0;j<n;j++)s+=G(286+j*128,y+60,a=='Saz'?.8:.92,d())});s+=R(20,90,860,472,'none',0,5)+T(450,612,'Her resim 1 canlıyı gösterir.',30,'middle','#222',400);return[900,634,s]})(),
T47:(()=>{let s=ok(330,124,190,214)+ok(570,124,650,196)+ok(570,300,480,392)+ok(740,300,800,392)+EV(224,156,'Evet')+EV(652,152,'Hayır')+EV(478,332,'Evet')+EV(816,332,'Hayır')+soru(450,74,500,96,'Yeşil yaprağı var mı?','#D8EDCB')+soru(655,250,470,96,'Yer değiştirebilir mi?','#FCE9B8')+oda(175,294,1)+oda(470,472,2)+oda(810,472,3);return[920,620,s]})(),
},
'FB.3.2.2':{
O01:tablo({bas:['Duyu','Organ','Ne öğreniriz?'],w:[220,250,390],hf:'#FBE6A8',rh:104,s:31,sat:[['Görme',{i:A.goz(),k:.78,t:'göz',yan:1},'gökkuşağının renkleri'],['[1]',{i:A.kulak(),k:.8,t:'kulak',yan:1},'zilin çaldığı'],['Koklama','[2]','çiçeğin kokusu'],['Tatma','[3]','limonun ekşi olduğu'],['[4]',{i:A.deri(),k:.72,t:'deri',yan:1},'buzun soğuk olduğu']]}),
O07:(()=>{let s='';[0,1,2].forEach(i=>{const x=12+i*326,y=16;s+=R(x,y,310,300,'#8DB08A',10,4)+D(`M${x+2},${y+34}q26,-16 51,0t51,0t51,0t51,0t51,0t51,0V${y+10}Q${x+308},${y+2} ${x+300},${y+2}H${x+10}Q${x+2},${y+2} ${x+2},${y+10}Z`,'#DDEEF5',2.5)+[[40,90],[120,70],[200,250],[260,90],[90,240],[160,215],[280,220],[30,200],[230,60],[60,275],[250,275]].map(([a,b])=>O(x+a,y+b,3.5,'#6E9270',0)).join('')+D(`M${x+2},${y+282}Q${x+90},${y+262} ${x+160},${y+278}T${x+308},${y+272}V${y+290}Q${x+308},${y+298} ${x+300},${y+298}H${x+10}Q${x+2},${y+298} ${x+2},${y+290}Z`,'#C9B27C',2.5);
 s+=G(x+82,y+155,.72,A.yunus())+G(x+268,y+160,.62,A.balik(C.tur));
 if(i==0)s+=ses(x+150,y+158,2,'#1F4E8C',1,24,16,9);if(i==1)s+=ses(x+148,y+158,4,'#1F4E8C',1,22,14,8);if(i==2)s+=ses(x+224,y+158,4,'#C22F27',-1,20,12,7);
 s+=(i<2?ok(x+150,y+224,x+(i?232:196),y+224,5,'#1F4E8C'):ok(x+230,y+224,x+150,y+224,5,'#C22F27'))+O(x+155,356,26,'#fff',3.5)+T(x+155,368,i+1,34)});return[990,394,s]})(),
O08:sutun({ad:"Ece'nin Bir Günü",k:['Görme','İşitme','Koklama','Tatma','Dokunma'],v:[9,6,2,3,5],mx:10,adim:1,H:470,s:28,bw:92,f:[C.mav,pat('cizgi',C.sar,'#B98A12',16),C.mor,pat('nokta',C.kir,'#fff',18),pat('yatay',C.yes,'#fff',14)]}),
O11:(()=>{let s=R(0,0,720,700,'#EEF4F8',0,0)+kutuK(60,60,560,610,20)+R(80,440,320,20,'#D9A86B',0,3)+R(290,250,310,20,'#D9A86B',0,3);
 s+=R(540,56,54,28,'#FFF2B8',0,0)+ln('M540,58V82M594,58V82',4);
 s+=saksiK(190,650,1.15);s+=gov('M190,580C195,515 330,520 420,510C500,495 480,400 400,370C300,345 160,375 175,280C185,190 330,215 430,200C520,190 555,150 566,98',9);
 s+=[[250,522,-10,.8],[330,513,170,.7],[452,480,80,.8],[455,405,-60,.7],[330,358,-10,.8],[225,350,190,.7],[172,300,-90,.8],[215,218,-30,.8],[330,210,175,.7],[430,200,5,.8],[520,160,110,.75],[560,120,-60,.7],[566,104,20,.65]].map(a=>yy(...a)).join('');
 s+=ok(608,6,585,70,12,'#E0A416');return[720,690,s+R(2,2,716,686,'none',0,3)]})(),
T02:tablo({tem:'tahta',ad:'Yarasa ve İpler',ikx:26,ik:A.yarasa('#9A8AA6'),bas:['Yarasanın durumu','Sonuç'],w:[390,380],s:33,rh:96,hf:'#D9CFEA',sat:[['Gözleri kapalı','İplere çarpmadı'],['Kulakları kapalı','İplere çarptı']]}),
T08:sutun({ad:'Kokuyu Alma Süresi (saniye)',k:['Ön sıra','Orta sıra','Arka sıra'],v:[5,15,30],mx:30,adim:5,bw:140,H:440,f:pat('nokta','#C7B2E0','#7A56A6',20)}),
T35:(()=>{let s='';[0,1,2].forEach(i=>{const x=[20,384,714][i],y=90,w=212,h=320,c=x+w/2;s+=kutuK(x,y,w,h,14)+saksiK(c,y+h-16,.85);const L1=(a,b,e,g1)=>ok(a,b,e,g1,10,'#E0A416');
 if(i<2){const m=i?-1:1,ex=c+m*(w/2-14),dy=y+92;s+=R(m>0?ex-2:ex-14,dy-24,16,48,'#FFF2B8',0,0)+ln(`M${ex},${dy-24}h${m*14}M${ex},${dy+24}h${m*14}`,3.5)+gov(`M${c},${y+h-68}C${c},${y+170} ${c+m*10},${y+110} ${c+m*76},${y+94}`,7)+[[c+m*1,y+200,-m*60,.65],[c+m*4,y+165,m*70,.65],[c+m*20,y+130,-m*40,.6],[c+m*50,y+100,m*150,.55],[c+m*76,y+94,m*80,.6]].map(a=>yy(...a)).join('')+L1(ex+m*62,dy-34,ex+m*8,dy-4)}
 else s+=R(c-24,y-2,48,18,'#FFF2B8',0,0)+ln(`M${c-24},${y}v14M${c+24},${y}v14`,3.5)+gov(`M${c},${y+h-68}V${y+h-96}`,7)+yy(c,y+h-94,-50,.6)+yy(c,y+h-94,50,.6)+T(c,y+160,'…',72,'middle','#fff')+L1(c,14,c,y+22);
 s+=T(c,462,`${i+1}. kutu`,34)});return[946,486,s]})(),
T43:(()=>{const c=68,x0=130,y=210,yb=390;let s=R(0,0,900,520,'#2B3560',0,0)+[[60,50],[180,90],[290,40],[420,80],[560,36],[650,100],[480,130],[230,140]].map(([a,b])=>O(a,b,3,'#FFF2B8',0)).join('')+O(800,80,40,'#FFF2B8',0)+O(782,70,36,'#2B3560',0)+R(0,yb+34,900,96,'#39483A',0,0);
 for(let i=0;i<9;i++)s+=R(x0+i*c,yb-c/2+34,c,c/2+0,i%2?'#C9D6EA':'#fff',0,2.5);
 for(const v of[0,3,9])s+=ln(`M${x0+v*c},${yb+34}V${v?y+34:y+58}`,2.5,'#C9D6EA');
 s+=`<g transform="translate(${x0-8},${y}) scale(1.35)">${A.yarasa('#9A8AA6')}</g>`+G(x0+3*c,y,1.25,A.bocek('#B5D58A'))+G(x0+9*c,y,1.25,A.bocek('#B5D58A'));
 s+=ses(x0+88,y,2,'#F5C842',1,26,20,9)+ses(x0+3*c+70,y,3,'#F5C842',1,30,38,9);
 s+=etk(x0+3*c,466,'1. böcek',32)+etk(x0+9*c,466,'2. böcek',32);return[900,520,s]})(),
T49:tablo({bas:['Hayvan','Yaşadığı ya da avlandığı yer','En güçlü duyusu'],w:[330,300,240],hf:'#CDE6CF',rh:112,sat:[[{i:A.kostebek(),k:.72,t:'Köstebek',yan:1},'Karanlık tüneller','Dokunma'],[{i:A.kartal(),k:.58,t:'Kartal',yan:1},'Açık gökyüzü','Görme'],[{i:A.yarasa(),k:.66,t:'Yarasa',yan:1},'Karanlık gece','İşitme']]}),
},
'FB.3.2.3':{
O05:(()=>{const d=defter(30,30,840,{bas:'Kümes Günlüğüm',bs:40,sp:1,s:32,ar:60,sol:92,f:'#FFFDF0',t:['1. Tavuk yumurtaların üzerinde 21 gün oturdu.','','2. Yumurtalar çatladı, civcivler çıktı.','','3. Altı ay sonra bir civciv tavuk oldu ve yumurtladı.']});const b=D('M24,20C18,30 28,34 22,44H-22C-28,34 -18,30 -24,20Z','#D9B36A');return[900,d.h+50+150,R(30,d.h+40,840,142,'#D6EBC4',8,3.5)+ln(`M34,${d.h+134}H866`,3,'#7DA765')+d.S+G(170,d.h+108,.8,N2.tavuk())+G(390,d.h+110,1.05,A.yumurtalar())+G(560,d.h+106,.8,A.civciv())+G(660,d.h+106,.8,A.civciv())+G(760,d.h+106,.8,A.civciv())]})(),
O07:(()=>{const M=[['Ekim','Buğday tanelerini ektim.'],['Kasım','Yeşil filizler çıktı.'],['Mayıs','Başaklar oluştu.'],['Temmuz','Hasat ettim. Bir çuval taneyi ekmek için ayırdım.']],fz=['#EE8F3F','#B9A07A','#7DB765','#F5C842'];let s=T(500,58,'Tarlamda Bir Yıl',40);
 M.forEach(([a,b],i)=>{const x=20+i*240,w=240,c=x+w/2;s+=R(x,90,w,440,'#fff',0,3.5)+R(x,90,w,60,fz[i],0,3.5)+T(c,132,a,34)+R(x,150,w,180,i==1?'#E4EDF2':'#DCEEF8',0,3)+R(x,i?286:240,w,i?44:90,'#9C6B3F',0,3)+blok(c,430,b,28,w-22,'middle',400);
 if(i==0)s+=[-80,-48,-16,16,48,80].map((q,j)=>`<g transform="translate(${c+q},${272+(j%2)*26}) rotate(${j*40})">`+E(0,0,7,11,'#E0AE3A',2.5)+ln('M0,-9V9',1.5,'#8a5a1a')+'</g>').join('');
 if(i==1)s+=[-84,-56,-28,0,28,56,84].map(q=>ln(`M${c+q},286V262M${c+q},276Q${c+q-12},264 ${c+q-14},250M${c+q},276Q${c+q+12},262 ${c+q+13},246M${c+q},266V238`,4.5,'#4D8A40')).join('');
 if(i==2)s+=[-84,-42,0,42,84].map(q=>G(c+q,242,.78,A.bugday('#9CC46B','#4D8A40'))).join('');
 if(i==3)s+=[-96,-68,-40,-12].map(q=>ln(`M${c+q},286V268`,5,'#C9973A')).join('')+G(c+48,240,1,A.cuval())});return[1000,550,s]})(),
O08:cizgi({ad:'Ayçiçeğinin Boyu',ik:A.aycicek(),ikk:.78,xs:[2,4,6,8,10,12],x0:0,x1:12.4,mx:160,ince:10,yaz:20,H:580,n:[[2,10],[4,30],[6,70],[8,120],[10,150],[12,150]],c:'#C97A12',xl:'Hafta',yl:'Boy (cm)'}),
O11:tablo({bas:['Canlı','Yaşama nasıl başlar?','Büyür mü?','Nasıl çoğalır?'],w:[280,260,140,240],hf:'#F6D0C8',rh:112,s:29,sat:[[{i:N2.kedi('#EE9F4F','#A5561A'),k:.55,t:'Kedi',yan:1},'Doğarak','Evet','Doğurarak'],[{i:N2.tavuk(),k:.62,t:'Tavuk',yan:1},'Yumurtadan çıkarak','Evet','Yumurtlayarak'],[{i:A.aycicek(),k:.78,t:'Ayçiçeği',yan:1},'Tohumdan çimlenerek','Evet','Tohumla'],[{i:N2.kelebek(),k:.58,t:'Kelebek',yan:1},'Yumurtadan çıkarak','Evet','Yumurtlayarak']]}),
T01:cizgi({ad:'Fasulyenin Boyu',ik:A.fasulye(),ikk:.72,xs:[0,2,4,6,8,10],x0:0,x1:10.3,mx:16,ince:2,yaz:2,H:520,n:[[0,0],[2,1],[4,3],[6,6],[8,10],[10,15]],c:'#3E8E41',xl:'Gün',yl:'Boy (cm)'}),
T09:(()=>{const cx=450,cy=385,r=262,rr=82,ad=['Çekirdek','','Ağaç','Çiçek','Kiraz'],d=[G(0,0,1.7,A.cekirdek()),'',G(0,0,1.18,A.kirazagac()),G(0,0,1.45,A.kirazcicek()),G(0,2,1.35,A.kiraz())];let s='';
 for(let i=0;i<5;i++){const a=(-90+i*72)/57.29578,b=(-90+(i+1)*72)/57.29578,k=.37,p=q=>[cx+r*Math.cos(q)*1.12,cy+r*Math.sin(q)],[x1,y1]=p(a+k),[x2,y2]=p(b-k);const m=[cx+r*1.16*Math.cos((a+b)/2)*1.06,cy+r*1.1*Math.sin((a+b)/2)];
 const X=x2,Y=y2,dx=X-m[0],dy=Y-m[1],an=Math.atan2(dy,dx);s+=ln(`M${x1},${y1}Q${m} ${X-12*Math.cos(an)},${Y-12*Math.sin(an)}`,7,'#4D8A40')+D(f.poly([[X,Y],[X-26*Math.cos(an-.45),Y-26*Math.sin(an-.45)],[X-26*Math.cos(an+.45),Y-26*Math.sin(an+.45)]]),'#4D8A40',1,'#4D8A40')}
 for(let i=0;i<5;i++){const a=(-90+i*72)/57.29578,x=cx+r*Math.cos(a)*1.12,y=cy+r*Math.sin(a);s+=O(x,y,rr,i==1?'#fff':'#F6FAEF',4,i==1?'stroke-dasharray="13 9"':'')+(d[i]?`<g transform="translate(${x},${y})">${d[i]}</g>`+etk(x,y+rr+12,ad[i],30):T(x,y+18,'…',62))}return[900,740,s]})(),
T24:sutun({ad:'Civcivin Ağırlığı (gram)',ik:A.civciv(),k:['Yumurtadan çıkınca','4. hafta','8. hafta','12. hafta'],v:[40,250,700,1200],mx:1300,adim:0,eksen:false,deger:1,H:460,bw:120,f:pat('cizgi','#F8D76B','#D09A1E',18)}),
T37:tablo({tem:'pano',ad:'Fasulyelerin Boyu',ik:A.cetvel(),ikk:.8,bas:['Saksı','4. gün','8. gün'],w:[250,220,220],s:36,rh:96,hf:'#CDE6CF',sat:[['A','3 cm','10 cm'],['B','6 cm','11 cm']]}),
T48:tablo({tem:'kagit',zf:'#DDEFF5',ad:'İribaş Gözlemi',ikx:24,ik:A.iribas(),bas:['Hafta','Bacak','Kuyruk'],w:[230,320,220],s:32,hf:'#BFE0EA',sat:[['3. hafta','yok','uzun'],['6. hafta','iki arka bacak','uzun'],['9. hafta','dört bacak','kısa'],['12. hafta','dört bacak','yok']]}),
}}));
