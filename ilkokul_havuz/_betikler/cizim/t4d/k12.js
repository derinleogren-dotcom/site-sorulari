const a=require('./a.js');const{K,C,R,O,E,D,G,T,ln,fit,tr,rot,pr,doc,alta,yana,yer,cim}=a;
a.kos('T.4.3.12',{
O11:()=>doc({cv:'eski',t:'Akşam birden sis bastırdı, {göz gözü görmüyordu}. Neyse ki kıyıdaki {fenerin} ışığı yanıp söndü. Işığı görünce kayalıklardan uzaklaştık.',res:['Z.pusula',120,140,'sag'],s:34}),
T03:()=>doc({r:C.yes,t:'*(1)*~Ninemin bahçesi çok {bereketliydi}. *(2)*~Bahçe evin arkasındaydı. *(3)*~Bir tek fideden üç sepet domates topladık. *(4)*~Akşam yorgun argın eve döndük. *(5)*~Yolda komşumuza rastladık.',s:34,res:['N.ev',190,170,'sag']}),
T16:()=>doc({cv:'levha',t:'Fidanlarımıza {ihtimam} gösterelim: Onları sulayalım, koruyalım, dallarını kırmayalım.',s:38,a:'middle',alt:190,arka:(W,H,B)=>cim(W,B-40,B),on:(W,H,B)=>fit('Z.fidan',220,H+6,120,160,{tb:1})+fit('Z.fidan',400,H+26,100,140,{tb:1})+fit('Z.fidan',560,H+6,120,160,{tb:1})}),
T19:()=>doc({cv:'afis',r:C.mav,bas:'Kitaplar Uyanıyor',bs:54,t:'Evinizde {atıl} duran kitapları getirin. Raflarda unutulmasınlar, tozlanmasınlar. Yeni okurlar bulsunlar!',s:36,a:'middle',ekle:(y,S,x,w)=>{S(fit('Y.kitdur',x+w/2-260,y+20,220,170)+fit('N.kitap',x+w/2+20,y+50,230,140));return y+200}}),
T20:()=>doc({cv:'bant',r:'#F6D9A8',bas:'{Göçebe} Bir Aile',t:'Bahar gelince çadırlarını söküp yaylaya çıkarlar. Yazı orada geçirirler. Havalar soğuyunca sürüleriyle ovaya iner, çadırlarını orada kurarlar. Her yıl bu yolculuk yinelenir.',res:['Y.cadir',290,190,'sag'],s:33}),
T21:()=>doc({cv:'spiral',t:'Kaptan {dümeni} çevirince gemi sağa döndü. Koyda {çapayı} suya attılar, gemi yerinden kıpırdamadı. Biz de {güverteye} çıkıp açık havada martıları izledik.',s:34,c:'#1d2b53',ekle:(y,S,x,w)=>{S(fit('Y.marti',x+w-190,y-30,170,100));return y+50}}),
T43:()=>doc({cv:'gazete',bas:'Dere Taştı',bs:58,t:'Dere kenarındaki bina {tahliye edildi}. İtfaiyeciler önce çocukları, sonra yaşlıları dışarı çıkardı. Akşam olduğunda içeride kimse kalmamıştı.',s:36}),
T45:()=>doc({cv:'bant',r:'#BFE3F5',f:'#F7FBFE',bas:'Kutup Ayısı',t:'Postu kar gibi beyazdır. Bu yüzden karların arasında zor fark edilir, avına sezdirmeden yaklaşır. Kutup ayısı böylece kamuflaj yapmış olur.',res:['Y.karayi',330,210,'sol'],s:34}),
T49:()=>doc({cv:'kart',r:C.mor,W:800,bas:'hafif',bs:54,ba:'start',bc:'#7A3FA0',t:'*1.* Tartıda az gelen.\n*2.* Yapılması kolay olan.\n*3.* Gücü, etkisi az olan.',s:36,pa:14,res:['M.ansik',170,170,'sag','bas']}),
});
