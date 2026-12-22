const n=require('./ky.js');const{K,C,st,pat,R,O,E,D,G,T,ln,poly,yildiz,yuz,kafa,gen,sar,blok,M,N,N2,A,B,ok,H,pin,kagit,metin,tablo,sutun,defter,ev,okul,park,firin,Y,yz,X,sorK,akisX,akisY,kartlar,konus,liste,elyaz,duy,cerc,hepsi}=n;
hepsi(['Y.4.1.4',()=>{const o={};
{const z=520,p=2.5;let s=R(0,0,1040,z,'#EAF6FC',0,0)+R(0,z,1040,460,'#D9C7A3',0,0);
 const hav=(x,w,d)=>R(x-14,z,w+28,d+14,'#F4F8FA',0,3.5)+R(x,z,w,d,'#8FD0F2',0,3)+[.2,.5,.8].map(q=>ln(`M${x+w*q-34},${z+24}q9,-8 17,0t17,0t17,0t17,0`,3.5,'#fff')).join('');
 s+=ln(`M0,${z}H1040`,5)+hav(40,290,60*p)+hav(640,360,160*p);
 const olcu=(x,y1,y2,t,sg)=>ln(`M${x-14},${y1}H${x+14}M${x-14},${y2}H${x+14}`,4)+ok(x,(y1+y2)/2,x,y1+3,4)+ok(x,(y1+y2)/2,x,y2-3,4)+R(x+(sg?20:-20-gen(t,32)-24),(y1+y2)/2-27,gen(t,32)+24,54,'#fff',8,3)+T(x+(sg?32:-32),(y1+y2)/2+12,t,32,sg?'start':'end');
 s+=olcu(90,z+42,z+60*p,'60 cm',1).replace('',''); 
 o.x=1;delete o.x;
 s=s.replace(olcu(90,z+42,z+60*p,'60 cm',1),olcu(90,z,z+60*p,'60 cm',1))+olcu(720,z,z+160*p,'160 cm',1);
 const lev=(cx,w,b,t)=>{const l=t?sar(t,28,w-30,400):[],h=70+l.length*38+(t?14:0);const y=z-150-h;return ln(`M${cx-w/2+40},${z}V${y+h}M${cx+w/2-40},${z}V${y+h}`,10,'#8A5A2B')+R(cx-w/2,y,w,h,'#fff',12,4)+R(cx-w/2+3,y+3,w-6,60,C.mav,9,0)+T(cx,y+45,b,32,'middle','#fff')+l.map((q,i)=>T(cx,y+100+i*38,q,28,'middle','#222',400)).join('')};
 s+=lev(180,310,'ÇOCUK HAVUZU')+lev(820,380,'BÜYÜK HAVUZ','12 yaşından küçükler yanında bir yetişkinle girer.');
 // Ece: ayak z, tepe z-320
 const[a,b]=kafa({stil:'at',sac:C.kes,toka:C.sar});const cx=530,t=z-320;
 const bac=D(`M${cx-24},${z-165}L${cx-22},${z-14}H${cx-4}L${cx-1},${z-150}H${cx+1}L${cx+4},${z-14}H${cx+22}L${cx+24},${z-165}Z`,C.ten,3)+D(`M${cx-24},${z-14}H${cx-4}V${z-2}H${cx-34}Q${cx-34},${z-12} ${cx-24},${z-14}ZM${cx+24},${z-14}H${cx+4}V${z-2}H${cx+34}Q${cx+34},${z-12} ${cx+24},${z-14}Z`,C.ten,3);
 const kol=[-1,1].map(k=>D(`M${cx+k*24},${t+88}Q${cx+k*40},${t+92} ${cx+k*44},${t+120}L${cx+k*48},${t+178}Q${cx+k*46},${t+192} ${cx+k*37},${t+186}L${cx+k*31},${t+124}Z`,C.ten,3)).join('');
 s+=kol+bac+D(`M${cx-28},${t+92}Q${cx},${t+84} ${cx+28},${t+92}L${cx+22},${t+128}L${cx+29},${t+176}Q${cx+14},${t+182} ${cx+3},${t+194}H${cx-3}Q${cx-14},${t+182} ${cx-29},${t+176}L${cx-22},${t+128}Z`,'#F28DB2',3)+ln(`M${cx-23},${t+128}Q${cx},${t+136} ${cx+23},${t+128}`,3,'#fff')+ln(`M${cx-16},${t+90}Q${cx},${t+108} ${cx+16},${t+90}`,2.5)+G(cx,t+42,.72,a+b);
 s+=T(cx,t-16,'Ece',34)+olcu(418,t,z,'',0).replace(/<rect[^>]*>/,'')+R(346-20,z-196,150-20,0,'none',0,0);
 s+=R(350-40,z-118,132-24,54,'#fff',0,0).replace(/.*/,'');
 // etiket oku solunda
 s+=R(352,z-108,136,50,'#fff',8,3).replace(/.*/,'')+R(338,t+92,0,0,'none',0,0);
 s+=G(0,0,1,R(552,z-120,0,0,'none',0,0));
 const lw=gen('128 cm',32)+20;s+=R(418-lw/2,z-90,lw,52,'#fff',8,3)+T(418,z-53,'128 cm',32);
 o.O01=[1040,850,G(0,-105,1,s)]}
{const t=tablo({w:[290,160,150],x:30,bas:['Yaş','Bir kez','Günde'],sat:[['6-11 yaş','5 mL','3 kez'],['12 yaş ve üstü','10 mL','3 kez']],rh:100,s:32,hf:'#FCE3C9'});
 let s=T(450,58,'Ateş şurubu – kullanım bilgisi',38)+G(0,66,1,t[2]);const y=66+t[1]+10;
 s+=G(725,230,1.9,R(-20,-62,40,24,'#fff',4,2)+ln('M-12,-60V-40M-4,-60V-40M4,-60V-40M12,-60V-40',1.4,'#999')+D('M-14,-38H14V-28Q34,-22 34,-6V52Q34,60 26,60H-26Q-34,60 -34,52V-6Q-34,-22 -14,-28Z','#C9782E',2)+R(-34,0,68,40,'#fff',0,1.8)+D('M0,6C6,14 12,18 12,25A12,10 0 0 1 -12,25C-12,18 -6,14 0,6Z',C.tur,1.6));
 s+=G(842,250,1,ln('M0,-20V96',17)+ln('M0,-20V96',11,'#EAF1F5')+E(0,-46,26,36,'#EAF1F5',3)+E(0,-46,17,26,'#fff',2.5));
 s+=R(30,y,840,86,'#FFF1A8',12,4)+D(`M84,${y+14}L116,${y+68}H52Z`,C.sar,3.5)+T(84,y+62,'!',36)+T(140,y+55,'İlacı çocuğa bir yetişkin verir.',34,'start');o.T23=[900,y+108,s]}
return o}],
['Y.4.2.1',()=>{const o={};
{let s='';const ku=(x,b,ac,lt)=>{let q=R(x,20,430,790,'#fff',14,4)+R(x+3,23,424,66,ac?'#CFE3F5':'#E6F3DF',12,0)+ln(`M${x},90H${x+430}`,3)+T(x+215,67,b,32)+R(x+3,92,424,670,pat('tugla','#F4F8FA','#CBD8E0',56),0,0);
 const cx=x+225,yb=760,yt=430,px=(yb-yt-24)/12,hw=105;
 // musluk
 q+=R(x+70,190,26,60,'#AEB4BA',4)+D(`M${x+96},205H${cx-4}Q${cx+22},205 ${cx+22},232V262H${cx-10}V240Q${cx-10},236 ${cx-16},236H${x+96}Z`,'#C9D0D6',3.5)+R(cx-14,260,40,12,'#AEB4BA',3)+R(cx-62,178,20,28,'#AEB4BA',2)+(ac?`<g transform="rotate(-35 ${cx-52} 172)">`+R(cx-90,162,76,18,C.kir,8)+'</g>':R(cx-90,162,76,18,C.kir,8));
 if(ac)q+=D(`M${cx-6},273V${yb-12*px}H${cx+18}V273Z`,'#8FD0F2',2.5,'#3E8FC4')+ln(`M${cx+6},285V${yb-12*px-10}`,3,'#fff');
 // tezgâh
 q+=R(x+3,yb+4,424,40,'#D9C7A3',0,0)+ln(`M${x},${yb+4}H${x+430}`,4);
 q+=R(cx-hw,yt,hw*2,yb-yt+2,'#FAFDFF',6,0)+R(cx-hw,yb-lt*px,hw*2,lt*px,'#8FD0F2',0,0)+ln(`M${cx-hw},${yb-lt*px}H${cx+hw}`,3.5,'#2F7FB5');
 for(let v=0;v<=12;v++)q+=ln(`M${cx-hw},${yb-v*px}h${v%2?22:40}`,v%2?2:3.5);for(let v=0;v<=12;v+=2)q+=T(cx-hw-12,yb-v*px+(v?10:0),v,28,'end');
 q+=T(cx-hw-58,yt+2,'litre',28,'middle','#222',400).replace(`x="${cx-hw-58}"`,`x="${cx-hw-46}"`).replace(`y="${yt+2}"`,`y="${yt-8}"`);
 q+=ln(`M${cx-hw},${yt}V${yb}H${cx+hw}V${yt}`,5)+ln(`M${cx-hw-8},${yt}H${cx-hw+6}M${cx+hw-6},${yt}H${cx+hw+8}`,6)+ln(`M${cx+hw},${yt+30}Q${cx+hw+70},${yt+90} ${cx+hw},${yt+200}`,6,'#777');return q};
 s+=ku(20,'1. gün, musluk açık',1,12)+ku(470,'2. gün, musluk kapalı',0,1);o.T31=[920,830,s]}
return o}],
['Y.4.2.2',()=>{const o={};
{const it=[['Battaniye',30,X.battaniye()],['Kışlık bot',25,M.bot()],['Defter',20,A.defter()],['Kalem kutusu',10,X.kalemkutu()]];o.O03=liste({ad:'İhtiyaçlarımız',hf:'#FCE3C9',rh:98,sat:it.map(([a,b,i])=>(x,y,w)=>G(x+90,y,.78,i)+T(x+170,y+13,a,36,'start','#222',400)+`<path d="M${x+190+gen(a,36,400)},${y+10}H${x+w-140}" ${st(3,'#999')} stroke-dasharray="1 12"/>`+T(x+w-60,y+14,b,40,'end')),alt:'Lütfen temiz ve sağlam olsun.'})}
o.O07=konus([['Zeynep','zeynep','Danışmaya verelim, sahibi arıyordur.'],['Mert','mert','Kimse görmedi, içindeki para artık senin.']],{karsi:1,s:36,r:80});
o.O08=sutun({ad:'Bir Haftalık Atıklarımız',k:['Kâğıt','Plastik','Cam','Metal'],v:[9,6,4,3],mx:10,adim:1,ek:'Kilogram',f:[C.mav,pat('cizgi',C.sar,'#7a5a00',16),C.yes,pat('nokta','#C9D0D6','#555',14)]});
{const kt=(x,f,t,ic)=>D(`M${x-108},150H${x+108}L${x+92},430H${x-92}Z`,f,4)+R(x-120,112,240,42,f,8,4)+R(x-58,122,116,16,'#333',7,0)+R(x-88,215,176,58,'#fff',8,3)+T(x,256,t,34)+ic(x,350);const don=(x,y)=>[0,120,240].map(a=>`<g transform="translate(${x},${y}) rotate(${a})">`+ok(-26,-20,24,-20,8,'#fff')+'</g>').join('');
 let s=kt(140,C.mav,'Kâğıt',don)+kt(390,C.yes,'Cam',don)+kt(640,C.sar,'Plastik',(x,y)=>don(x,y).replaceAll('#fff','#333'));
 s+=D('M800,232C806,120 984,120 990,232','none',6,'#777')+D('M790,230H1000L972,430H818Z','#C97B4A',4)+E(895,230,105,26,'#6B4A2F',4)+[[850,226],[885,236],[925,224],[950,234]].map(a=>O(...a,5,'#A8733F',0)).join('')+R(812,276,166,96,'#fff',8,3)+T(895,316,'Bitki',32)+T(895,356,'artıkları',32)+ln('M10,433H1030',5);o.O10=[1040,455,s]}
o.O13=tablo({ad:'Kışa Hazırlık',ik:N.kus===0?'':G(0,0,.62,N2.kedi('#EE9F4F','#A5561A')),w:[350,230,220],bas:['İş','Ne zaman','Kim yapabilir'],sat:[[{i:A.kase('#fff','#B7713A'),t:'Mama vermek',yan:1},'Her gün','Herkes'],[{i:X.battaniye(),t:'Battaniye toplamak',yan:1},'Hafta sonu','Herkes'],[{i:A.kutuCop?D('M-40,40V-4L0,-40L40,-4V40Z',C.kah)+ln('M-50,2L0,-44L50,2',6,C.kir)+D('M-15,40V14Q0,-6 15,14V40Z','#3b2a20'):'',t:'Kulübe boyamak',yan:1},'Hafta sonu','Herkes'],[{i:'<g transform="rotate(45)">'+R(-10,-34,20,50,'#EAF6FD',3)+R(-10,-8,20,24,C.su,2,2)+ln('M0,16V44',3)+ln('M0,-34V-50M-10,-50H10',5)+'</g>',t:'Aşı yapmak',yan:1},'Hafta sonu','Veteriner']],tem:'pano',s:29});
o.T05=tablo({ad:'Ben Ne Yapabilirim',w:[290,540],bas:['Ad','İyi yaptığı iş'],sat:[['efe','Efe','Ağır eşya taşır.'],['ayse','Ayşe','Güzel resim yapar.'],['kerem','Kerem','Bahçe işinden anlar.'],['defne','Defne','Tane tane, anlaşılır okur.']].map(r=>[{i:yz(r[0],50),t:r[1],yan:1,k:.82},r[2]]),s:32,rh:100,tem:'kagit'});
{const el=X.pazar=()=>'';const a=akisX([{i:N.elma,t:'Yusuf pazardan elma aldı.'},{i:G(-20,6,.75,N.sikke)+G(24,-8,.6,N.sikke)+G(20,26,.5,N.sikke),t:'Para üstünü sayınca fazla olduğunu gördü.'},'?',{i:yz('satici',54),t:'Satıcı, “Dürüstlüğün için teşekkür ederim.” dedi.'}],{no:1,ih:140,f:['#FFF7DC','#E6F1FB','#fff','#E6F3DF']});o.T09=[a.W,a.y1+20,a.S]}
o.T14=sutun({ad:'Topladığımız Giysiler',k:['Mont','Bere','Atkı','Eldiven'],v:[6,9,7,4],mx:10,adim:1,ek:'Giysi sayısı',f:[C.kir,pat('nokta',C.mav,'#fff',16),pat('dik',C.sar,C.tur,16),C.mor],ik:M.mont()});
o.T15=tablo({ad:'Evimizde Bir Günde Harcanan Su',w:[370,220,250],bas:['İş','Şimdi','Dikkat edersek'],sat:[[{i:X.dus(),t:'Duş',yan:1},'80 litre','40 litre'],[{i:X.bulasik(),t:'Bulaşık yıkama',yan:1},'90 litre','70 litre'],[{i:X.disfirca(),t:'Diş fırçalama',yan:1},'12 litre','2 litre'],[{i:n.S.sulacicek,k:.6,t:'Çiçek sulama',yan:1},'10 litre','5 litre']],s:30,hf:'#BFE3F7',alt:'#F1F9FD'});
o.T21=tablo({ad:'Verilen Sözler',w:[170,340,340],bas:['Ad','Verdiği söz','Olan'],sat:[['Elif','Kitabını cuma getiririm.','Cuma getirdi.'],['Efe','Topunu salı getiririm.','Perşembe getirdi.'],['Zeynep','Çarşamba provaya gelirim.','Gelmedi, çok istediğini söyledi.'],['Can','Afişin tamamını boyarım.','Yarısını boyadı.']],s:30,tem:'defter',hf:'#E3D5EF',rh:100});
{let s=T(450,120,'Kan Bağışı Günü',58,'middle','#B3231E')+ln('M180,148H720',5,C.kir);['18-65 yaş arasındaysan','Bugün kendini sağlıklı hissediyorsan','Gel, birine umut ol.'].forEach((q,i)=>s+=T(450,226+i*70,q,i==2?42:36,'middle','#222',i==2?700:400));
 s+=n.damla(385,490,1.7,C.kir)+G(520,486,1.35,D('M0,38C-54,4 -44,-38 -20,-36C-8,-35 -2,-26 0,-20C2,-26 8,-35 20,-36C44,-38 54,4 0,38Z',C.kir));o.T26=[900,600,cerc(900,600,C.kir,s)]}
{const e=elyaz(30,20,840,'Sevgili arkadaşım, sana beş kitap gönderiyorum. Kitaplardan üçü masal, ikisi bilim kitabı. Ben en çok uzayla ilgili olanı sevdim. Bizim okulun bahçesi çok büyük. Okuyunca bana yaz. Yanına boş zarf ve pul koydum, belki bulamazsın.',{imza:'Zeynep',s:40});o.T31=[900,e.h+40,e.S]}
o.T33=liste({ad:'Ayşe’nin Bir Günü',hf:'#FFF1A8',rh:104,x:50,w:800,sat:[['08.00','Kahvaltı yaptım.',N.kahvalti],['17.00','Bahçede ip atladım.',N.ipat],['19.00','Ödevimi bitirdim.',N.odev],['23.00','Yatakta tablete baktım.',N.tablet]].map(([a,b,i])=>(x,y)=>R(x+26,y-32,144,64,'#E6F1FB',10,3)+T(x+98,y+13,a,36)+G(x+240,y,.8,i)+T(x+310,y+13,b,35,'start','#222',400))});
{const yol='#8d97a3';let s=R(0,0,1100,800,'#E3F0D6',0,0)+R(40,330,1020,84,yol,0,3)+R(210,410,84,300,yol,0,3)+R(210,640,850,84,yol,0,3)+R(213,400,78,20,yol,0,0)+R(213,643,40,78,yol,0,0)+R(280,643,30,78,yol,0,0);
 const kes=d=>`<path d="${d}" fill="none" stroke="#fff" stroke-width="5" stroke-dasharray="24 18"/>`;s+=kes('M54,372H1050')+kes('M252,430V670')+kes('M310,682H1050');
 s+=ev(130,318,110,80,pat('tugla',C.kir,'#8E1F1B',16))+G(340,318,1,X.eczane())+G(545,316,.72,park(0,0))+G(495,316,.9,n.agac(0,0))+G(765,318,.95,firin(0,0))+ev(965,318,120,86,C.mor,{duv:'#F6EDFB'})+G(700,632,1,B.market);
 const e=(x,y,t)=>{const w=gen(t,29)+24;return R(x-w/2,y,w,46,'#fff',8,3)+T(x,y+33,t,29)};s+=e(130,140,'Elif’in evi')+e(340,140,'Eczane')+e(550,140,'Park')+e(765,140,'Fırın')+R(862,100,206,86,'#fff',8,3)+T(965,134,'Hatice',29)+T(965,170,'Nine’nin evi',29)+e(700,488,'Market');o.T35=[1100,760,s]}
{const a=akisY([{i:X.ates(),t:'Piknikte yakılan ateş söndürülmedi.'},{i:X.ruzgar(),t:'Rüzgâr kıvılcımları otlara taşıdı.'},{i:X.yanan(),t:'Ağaçların bir bölümü yandı.'},'?'],{f:['#FFF7DC','#E6F1FB','#FCE9E4']});o.T36=[900,a.y+20,a.S]}
{const e=elyaz(40,30,560,'Nuri Amca, çocuklarınız bu yıl uzakta kaldı. Öğlen soframızda size bir sandalye ayırdık. Bekliyoruz.',{imza:'3 numara',f:'#FFF7B8',duz:1,s:38});o.T37=[900,e.h+60,e.S+G(745,e.h-60,2,X.baklava())]}
{const a=kartlar([['efe','Efe','Bana yardım edene ben de yardım ederim.'],['defne','Defne','Öğretmenim görürse yardım ederim.'],['mert','Mert','Yapacak başka işim yoksa yardım ederim.'],['kerem','Kerem','Birinin ihtiyacını görürsem yardım ederim.']].map(q=>({i:yz(q[0],56),bas:q[1],t:q[2]})),{pin:1,x0:56,y:60,ih:128,g:34});o.T39=[900,a.y+58,R(8,8,884,a.y+42,C.kah,10,4)+R(28,28,844,a.y+2,'#E9CFA3',4,2.5)+a.S]}
o.T41=sutun({ad:'Açık Unutulan Lambalar',k:['Pazartesi','Salı','Çarşamba','Perşembe','Cuma'],v:[7,8,5,3,2],mx:9,adim:1,ek:'Lamba sayısı',f:C.sar,s:26,ik:M.ampul(),H:420,W:1000});
{const r=[430,328,222,116],f=['#CFE8BE','#CFE3F5','#FFF1A8','#F9CFC6'];let s='';const cy=r.map(q=>890-q-(430-q)*.06);r.forEach((q,i)=>s+=O(450,cy[i],q,f[i],4));const t=[['Bütün canlılar','ve doğa'],['Çevremdeki insanlar','(komşum, sınıfım)'],['Ailem','(ev işlerine yardım)'],['Kendim','(odam, sağlığım)']];
 t.forEach((l,i)=>{const top=cy[i]-r[i],alt=i<3?cy[i+1]-r[i+1]:cy[i]+r[i],m=(top+alt)/2+(i<3?14:0);s+=T(450,m-6,l[0],i==3?32:31)+T(450,m+32,l[1],i==0?31:i==3?25:27,'middle','#222',i==0?700:400)});o.T43=[900,910,s]}
{const d=defter(20,40,860,{bas:'Ziyaretçi Defteri',s:32,ar:56,sp:1,ek:0,t:['Nisan, Selma Nine: Zeynep beni bir saat dinledi, günüm aydınlandı.','Mayıs, Hasan Dede: Yusuf’la dama oynadık, yine gelin.','Haziran, Yusuf: Hasan Dede bana eski oyunları öğretti.']});o.T45=[900,d.h+60,d.S]}
o.T49=tablo({ad:'Neye Özen Gösterdik',w:[110,470,260],bas:['Satır','Davranış','Kime ya da neye özen'],sat:[['1',{i:N2.sayfa(),k:1.1,t:'Kâğıdın iki yüzüne de yazdık.',yan:1},'Doğaya'],['2',{i:G(-4,0,.42,N2.kedi('#B9BEC4','#777')),k:1,t:'Kartondan kedi evi yaptık.',yan:1},'Hayvanlara'],['3',{i:ln('M-26,42L20,-34Q26,-44 36,-36',7,K)+ln('M-26,42L20,-34',3.5,'#fff')+ln('M-26,42L-18,28',4,C.kir),t:'Görme engelli birine yolu tarif ettik.',yan:1},'Doğaya'],['4',{i:M.cevirmeli(),t:'Yalnız yaşayan komşuyu aradık.',yan:1},'İnsanlara']],s:29,hf:'#D6EBC4'});
{// salon planı
 let s=R(20,20,960,830,'#FBF6EA',4,8)+D('M150,28H850V190Q500,250 150,190Z','#D9A25F',4)+T(540,120,'Sahne',44);
 s+=O(242,118,80,'#fff',4)+T(242,111,'İşaret dili',26,'middle','#222',400)+T(242,143,'çevirmeni',26,'middle','#222',400);
 const kol=(x,y,f='#C9D3DB',a=0)=>`<g transform="translate(${x},${y}) rotate(${a})">`+R(-32,-26,64,52,f,8,3)+R(-36,16,72,18,f,7,3)+'</g>';
 for(const y of[300,390,520,640,770])for(let i=0;i<8;i++){const x=150+i*90;if(x==150&&y==300)continue;s+=kol(x+0,y)}
 const no=(x,y,t,a=0)=>kol(x,y,C.sar,a)+O(x,y,23,'#fff',3)+T(x,y+12,t,33);
 s=s.replace(kol(240,300),no(240,300,1));s=s.replace(kol(510,520),no(510,520,2));
 s+=O(510,452,38,pat('cizgi','#8d97a3','#333',12),5);
 s=s.replace(kol(510,390),'').replace(kol(510,520),'');
 s=s.replace(kol(780,770),no(780,770,3));
 s+=R(832,838,116,22,C.kah,2,4)+T(890,815,'Kapı',30);
 s+=no(912,480,4,-90)+R(930,290,44,76,'#444',5)+O(952,312,10,'#B9BEC4',2)+O(952,342,14,'#B9BEC4',2)+T(966,272,'Hoparlör',28,'end');o.T50=[1000,872,s]}
return o}]);
