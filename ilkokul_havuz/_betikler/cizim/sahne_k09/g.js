const D0='/home/user/site-sorulari/ilkokul_havuz/_betikler/cizim/';const Q=require(D0+'kisi.js');
const H=require(D0+'sahne_02/h.js'),Y=require(D0+'sahne_05/hay.js'),N1=require(D0+'sahne_01/nes.js'),p=require(D0+'sahne_02/p.js');
const L={};const g=(x,y,s,f)=>{let r='';try{r=f()}catch(e){r=Q.T(0,0,e.message.slice(0,20),14)}return Q.G(x,y,s,r)};
L.gal=()=>[1300,900,g(150,200,1,()=>p.N2.kedi('#EE8F3F','#C76A25'))+g(400,200,1,()=>H.kuzu())+g(650,300,.8,()=>Y.zurafa())+g(900,200,1,()=>N1.kelebek())+g(1100,200,1,()=>N1.kardan(0,0,60))+g(1100,350,1,()=>N1.havuc())
+Q.kisi({x:100,y:850,yas:'cocuk',s:1})+Q.kisi({x:320,y:850,yas:'yetiskin',s:.85,meslek:'hemsire',stil:'topuz'})+Q.kisi({x:560,y:850,yas:'yetiskin',s:.85,kaptan:'#fff',stil:'kisa',giysi:'#2F4A7A',yaka:'gomlek'})+Q.kisi({x:800,y:850,yas:'yetiskin',s:.85,onluk:'#8A5A34',ekose:'#fff',giysi:'#D94B45',sakal:1})+Q.kisi({x:1000,y:850,durus:'oturYan',yon:1,giysi:'#5FAE55'})+Q.kisi({x:1180,y:850,durus:'otur',yon:1,alt:'elbise',giysi:'#D9728A',stil:'kuyruk'})];
Q.baski(L,'/tmp/w/ciz/k09/t');
