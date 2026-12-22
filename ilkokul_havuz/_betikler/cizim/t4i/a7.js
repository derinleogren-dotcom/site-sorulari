const n=require('./z.js');const{K,C,st,pat,R,O,E,D,G,T,ln,poly,yildiz,yuz,F,gen,sar,blok,M,N,N2,A,S,B,YZ,rot,ok,X,pin,Z,df,kart,zen,nok,tablo,notlar,etk}=n;
const saksi=(()=>{const y=(x,y,a,k)=>n.yaprak(x,y,a,k);return G(0,52,.78,ln('M0,-56C4,-80 -4,-96 0,-120',6,'#4D8A40')+y(0,-72,-70,.8)+y(0,-84,66,.85)+y(0,-104,-48,.75)+y(0,-112,40,.75)+y(0,-116,-4,.6)+n.saksi('#C97B4A'))})();
n.cal('T.4.4.7',()=>({
T02:df({bas:'....',s:34,imza:'Zeynep',t:['Diktiğim domates fidesi ilk hafta soldu. Vazgeçmedim, onu her gün sulayıp güneşe taşıdım. Yaz sonunda ilk domatesimi dedeme götürdüm.'],ic:saksi,icy:90,ick:1.3}),
T03:(()=>{let Q=R(40,32,680,550,'#EFF7F4',6,3.5)+R(54,46,652,522,'none',8,1.8)+nok(190,120,380);
 ['Köpük köpük gelir kıyıya,','Taş taşır, kabuk taşır.','Kumdan kaleme uzanır,','Sonra kaçar usulca,','Yine gelir, yine gelir.'].forEach((t,i)=>Q+=T(110,196+i*62,t,36,'start','#1d2b53',400));
 return[760,610,Q+T(560,530,'Ayşe',38,'middle','#1d2b53')+G(140,512,1,A.kabuk())+G(630,226,.62,rot(20,A.kabuk('#F4B7CC')))]})(),
T10:(()=>{let Q=R(20,20,600,760,'#1F2F5C',10,4)+R(20,20,34,760,'#16224A',4,3);
 Q+=[[110,300],[200,80],[330,60],[560,300],[90,130],[470,330],[250,330],[580,60],[390,300]].map((a,i)=>yildiz(a[0],a[1],i%2?6:9,'#FBE8B0',0)).join('')+G(530,120,.8,X.hilal);
 [['Gece Yarısı',200],['Öten Horoz',262]].forEach(([t,y])=>Q+=T(320,y,t,56,'middle','#FBE8B0'));Q+=T(330,382,'Yusuf',36,'middle','#fff');
 const ev=(x,y,w,h,c,p)=>R(x-w/2,y-h,w,h,'#E9D9C4',0,3)+D(`M${x-w/2-16},${y-h}L${x},${y-h-w*.42}L${x+w/2+16},${y-h}Z`,c)+R(x-w*.32,y-h*.7,w*.2,w*.2,p?C.sar:'#5B6B94',0,2.5)+R(x+w*.12,y-h*.7,w*.2,w*.2,'#5B6B94',0,2.5);
 Q+=ev(150,720,150,110,'#8E5A3A')+ev(500,725,160,120,'#7A4B5A')+ev(325,760,190,150,'#B5533C',1)+R(56,740,562,38,'#2F4A3E',0,0)+R(20,20,600,760,'none',10,4);
 Q+=G(325,516,.9,ln('M-8,18V34M8,18V34',4,'#D98A2B')+D('M-28,2C-60,-6 -62,-44 -44,-52C-44,-38 -34,-30 -26,-26C-34,-40 -30,-56 -20,-58C-22,-40 -14,-28 -4,-18Z','#2F7A6B')+D('M-32,-10C-30,14 -8,22 8,20C30,16 32,-6 28,-24L26,-48C22,-62 4,-60 4,-44C4,-26 -16,-14 -32,-10Z','#C9683A')+D('M6,-52C0,-66 10,-70 13,-62C15,-74 25,-72 24,-61C33,-66 35,-54 28,-48Z',C.kir,2.5)+D('M27,-50L48,-58L36,-46L46,-38L27,-40Z',C.sar,2.5)+D('M24,-36q8,8 2,14q-8,-6 -2,-14Z',C.kir,2)+O(18,-48,3,'#111',0)+D('M-14,-4C-8,10 10,10 16,-4C6,0 -4,0 -14,-4Z','#8E4A22',2.5));
 return[640,800,Q]})(),
T12:df({bas:'Son Anda Gelen Birincilik',bc:'#2F5F9E',s:34,imza:'Mert',icp:'alt',ic:Z.ayakkabi(C.mav),ick:1.15,t:['Koşu başlayınca ayakkabımın bağı çözüldü. Durup bağladım, herkes beni geçti.','................................................']}),
T27:(()=>{let Q=R(8,8,984,564,'#FBF7EC',12,4)+nok(290,84,420);const f=['#F9D9C0','#CFE3F5','#D6EBC4'];
 const ic=[D('M-34,-6C-34,-62 34,-62 34,-6','none',8,'#8A5A2B')+D('M-46,-6H46L38,42H-38Z',pat('tugla','#D9A25F','#8A5A2B',16)),S.tencere.split(C.kir).join('#D08A4E'),rot(28,E(0,-30,18,24,'#D9A25F')+E(0,-30,10,15,'#B98343',2)+R(-5,-8,10,60,'#D9A25F',4))];
 ['Sepetçi Hasan Usta, söğüt dallarını eliyle örer.','Bakırcı Ayla Usta, tencereyi çekiçle döve döve yapar.','Kaşıkçı Nuri Usta, tahta kaşıkları bıçağıyla oyar.'].forEach((t,i)=>{const x=34+i*318;Q+=R(x,140,296,400,'#fff',14,3.5)+R(x+18,158,260,140,f[i],10,2.5)+G(x+148,232,1.05,ic[i])+O(x+34,174,24,C.sar)+T(x+34,185,(i+1)+'.',28)+blok(x+148,420,t,30,268,'middle',400)});return[1000,580,Q]})(),
T29:(()=>{let Q=R(8,8,884,564,C.kah,10,4)+R(28,28,844,524,'#E3C08C',4,2.5)+rot(-1,R(-330,-220,660,440,'#FFFDF6',4,3.5),450,290)+pin(450,92)+nok(270,170,360)+blok(450,300,'Cumartesi saat 10.00’da sahilde buluşuyoruz. Eldiven ve çöp torbası getirmeyi unutmayın.',36,570,'middle',400);return[900,580,Q+G(690,440,.95,rot(-14,A.kabuk()))+G(610,462,.5,A.kabuk('#F4B7CC'))]})(),
T30:(()=>{let Q=R(20,20,860,510,'#FFFEF6',10,3.5);for(let y=100;y<520;y+=58)Q+=ln(`M23,${y}H877`,1.8,'#B5D2EA');Q+=ln('M100,22V528',2.5,'#E08A86')+T(420,86,'Yalıçapkını',42,'middle','#2F5F9E');
 const L=(y,t,b)=>{Q+=T(120,y,t,34,'start','#1d2b53',b)};
 L(148,'Görünüşü:',700);L(206,'Sırtı parlak mavi, karnı turuncudur.',400);Q+=nok(122,268,230)+T(362,264,':',34,'start','#1d2b53');L(322,'Suya dalıp yakaladığı küçük balıklarla',400);L(380,'karnını doyurur.',400);L(438,'Yuvası:',700);L(496,'Dere kıyısındaki toprağa oyuk açar.',400);
 return[900,550,Q+O(765,120,78,'#FFFEF6',0)+G(752,116,1.1,Z.yali)]})(),
T35:df({bas:'....',s:34,stil:'delik',imza:'Yusuf',icp:'alt',ic:G(0,14,1,Z.ip),ick:1.15,t:['Rüzgâr, ipteki çorabımı kapıp götürdü. Çorabım çınarın dalına takıldı. Bir hafta sonra içinde minik bir serçe yuvası vardı!']}),
T36:df({bas:'....?',s:34,stil:'spiral',f:'#F7FBF4',imza:'Deniz',ic:n.kedi(0,0,56),icy:90,ick:1.25,t:['Kediler bıyıklarıyla çevrelerini yoklar. Böylece dar bir yerden geçip geçemeyeceklerini anlarlar.']}),
T40:(()=>{const q=kart({bas:' ',bic:'bant',hf:'#D6EBC4',no:1,s:35,minh:440,ara:30,ic:Z.kasik(25),ick:1.5,m:['Elma, muz ve çileği yıkayın.','Küçük küçük doğrayın.','Kâsede karıştırıp üzerine portakal suyu dökün.']});return[q[0],q[1],q[2]+nok(260,76,380)+T(832,q[1]-44,'Can',38,'end','#1d2b53')]})(),
T43:(()=>{let Q='';[['A','Bulutlardaki küçük su damlaları birleşip ağırlaşınca yağmur olarak yere düşer.','#CFE3F5'],['B','Sağanak başlayınca aynı saçağın altına sığındık. Adını sordum. O günden beri Mina ile hiç ayrılmadık.','#FBE8B0']].forEach(([a,t,f],i)=>{const x=20+i*440;Q+=R(x,50,420,400,'#fff',14,4)+R(x+3,53,414,44,f,10,0)+O(x+210,54,36,f,4)+T(x+210,69,a,42)+zen(x+30,118,t,33,366).S});return[900,470,Q]})(),
}));
