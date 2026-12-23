const{A,H,...Q}=require('./h.js');const{R,kisi,D}=Q;
const L={};L.d1=()=>[1500,900,R(0,0,1500,900,'#E8EFE4',0,0)+H.araba(260,260,1,'#4F8FCB')+H.araba(740,260,1,'#8A929A',{yon:-1,acik:1})+H.arabaOn(1080,250,1)+H.arabaOn(1320,250,1,'#6BAF5B',{arka:1})+H.isik(60,860,1,'k')+H.isik(160,860,1,'y')+H.isik(260,860,1,null)+H.kopek(380,860,1)+H.bis(600,860,1)+H.bis(860,860,1,'#D94B45',1,0)+H.kaydirak(1240,860,1)+H.cadir(860,600,1)+H.top(480,560,40)+H.duduk(560,560,1.5)
+kisi({x:1050,y:860,s:.8,durus:'diz',yon:1,eg:72,yakin:{hedef:[1160,850]},uzak:{hedef:[1140,845]}})];
L.d2=()=>[1500,900,H.cadde({w:1500,h:900,zy:300,y1:360,y2:640})+H.gecit(700,240,360,640)+['comel','bukul','dizOn','uzunOtur','topuk','diz','zipla','yat'].map((d,i)=>kisi({x:120+i*180,y:860,s:.7,durus:d,yon:1})).join('')];
module.exports=L;
