const n=require('./z.js');const{K,C,st,pat,R,O,E,D,G,T,ln,poly,yildiz,yuz,F,gen,sar,blok,M,N,N2,A,S,B,YZ,rot,ok,X,pin,Z,df,kart,zen,nok,tablo}=n;
const kapali=X.kapi(0);
n.cal('T.4.4.3',()=>({
O04:(()=>{let Q='',y=20;const b=(t,h,f)=>{Q+=R(20,y,700,h,f,14,4);if(t)Q+=blok(370,y+h/2,t,33,640,'middle',400);else Q+=[52,102,152].map(q=>nok(60,y+q,620)).join('');y+=h;if(y<560)Q+=ok(370,y+4,370,y+40,7),y+=44};
 b('Bir sonbahar sabahı Elif, babası ve köpekleri Karabaş dağ yürüyüşüne çıktı.',160,'#FCEFD9');b('',190,'#fff');b('Akşam kulübeye vardıklarında hepsi Karabaş’a sarılıp teşekkür etti.',160,'#E3ECF7');
 Q+=G(810,120,1.05,Z.dag)+n.agac(772,560,.8)+n.agac(845,590,1,'#EE8F3F');return[900,y+20,Q]})(),
O05:df({bas:'İlk Oyunum',s:34,imza:'Yusuf',t:['(1) Oyun günü erkenden okula gittim.','(2) Perde açılınca sahneye çıktım.','(3) Aceleyle kostümümü giydim.','(4) Son sözümü söyleyince herkes alkışladı.']}),
T08:df({s:38,stil:'delik',imza:'Elif',imx:190,t:['Kapıyı açtım. Dedemi görünce boynuna sarıldım.'],ek:1,ic:kapali,icy:40,ick:1.4}),
T17:(()=>{let Q=rot(-1.5,D('M-330,-190H330V150L290,190H-330Z','#FFF3B8',3.5)+D('M330,150H290V190Z','#E9D27A',3),370,220)+pin(370,46);
 Q+=T(330,116,'Giriş cümlem',42)+ln('M190,132H470',4,C.tur);['Zamanı bildirsin.','Yeri bildirsin.','Sonucu söylemesin.'].forEach((t,i)=>Q+=n.tik(116,196+i*70,.75)+T(156,208+i*70,t,36,'start','#222',400));
 return[740,430,Q+G(610,120,.85,X.hilal)]})(),
T21:(()=>{const q=df({s:35,stil:'spiral',imza:'Ali',t:['O sabah diktiğimiz çınar fidanı dizime geliyordu.','.................... çınar, okulun çatısını aşmıştı.'],ic:Z.cinar,icy:30,ick:1.25});return q})(),
T23:tablo({ad:'Hikâye planım',w:[260,500],s:35,rh:84,sol:'#FBE8B0',tem:'kagit',zf:'#F3F7EA',ik:rot(-40,N2.kalem(C.mav)),sat:[['Kim?','Defne ve Can'],['Nerede?','müzede'],['Ne zaman?','yağmurlu bir pazar günü'],['Ne oldu?','Can kalabalıkta kayboldu.']]}),
T30:(()=>{let Q=R(20,20,860,170,'#EAF2FA',14,4)+blok(450,105,'Karlı bir akşam Deniz, dedesinin ahırına girdi. Samanların arasında yeni doğmuş bir tay gördü.',33,790,'middle',400);
 const k=[['Kim?','Deniz','#FBE8B0'],['Nerede?','Dedesinin ahırı','#D6EBC4'],['Ne zaman?','','#F6CFC9'],['Ne oldu?','Yeni doğmuş bir tay gördü.','#E3D6F0']];
 Q+=ln('M450,190V560M250,346H650M250,560H650',5,'#8D949B');
 k.forEach(([a,b,f],i)=>{const x=i%2?480:20,y=236+(i>>1)*214;Q+=R(x,y,400,184,'#fff',14,4)+D(`M${x+2},${y+62}V${y+16}Q${x+2},${y+2} ${x+16},${y+2}H${x+384}Q${x+398},${y+2} ${x+398},${y+16}V${y+62}Z`,f,0)+ln(`M${x},${y+62}H${x+400}`,3)+T(x+200,y+45,a,34)+(b?blok(x+200,y+122,b,33,360,'middle',400):nok(x+70,y+134,260))});
 return[900,654,Q+R(20,236,0,0,'none',0,0)]})(),
T34:df({bas:'Uçurtma Şenliği',bc:'#2F5F9E',s:33,stil:'kareli',imza:'Yusuf',t:['(1) Köyde herkes meydanda toplandı.','(2) Dedem kocaman uçurtmasını havaya kaldırdı.','(3) Köyümüzün evleri iki katlıdır.','(4) Birden rüzgâr uçurtmanın ipini kopardı.']}),
T38:(()=>{let Q='',y=20;[['GİRİŞ:','Yusuf, ninesine doğum günü için gizlice pasta yapmaya karar verdi.',C.mav,'#CFE3F5'],['GELİŞME:','',C.sar,'#FBE8B0'],['SONUÇ:','Ninesi yamuk pastayı görünce güldü ve Yusuf’a sarıldı.',C.yes,'#D6EBC4']].forEach(([a,b,c,f],i)=>{Q+=R(20,y,860,140,'#fff',12,4)+D(`M22,${y+2}H232L262,${y+70}L232,${y+138}H22Z`,f,3)+T(132,y+82,a,34)+(b?(z=>zen(286,y+68-z.h/2,b,32,580).S)(zen(0,0,b,32,580)):nok(290,y+82,550));y+=140;if(i<2){Q+=ok(450,y+3,450,y+36,7);y+=40}});return[900,y+20,Q]})(),
T43:df({s:36,imza:'Mert',f:'#FBFDF4',t:['Sonra kovayı aldım.','Sonra kuyuya gittim.','Sonra su çektim.'],ic:Z.kuyu,icy:50,ick:1.45,pw:230}),
T44:kart({bas:'KAHRAMAN: Karınca Mino',hf:'#F9D9C0',cizgi:1,s:35,ara:30,ic:N2.karinca(),ick:1.35,m:['ÖZELLİĞİ: |Çok çalışkandır.','YAPAMADIĞI: |Yüzemez.','SORUNU: |Derenin karşısına geçmesi gerekiyor.']}),
}));
