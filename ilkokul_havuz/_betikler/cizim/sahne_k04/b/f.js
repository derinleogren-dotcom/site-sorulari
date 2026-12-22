const D0='/home/user/site-sorulari/ilkokul_havuz/_betikler/cizim/';const Q=require(D0+'kisi.js'),A=require(D0+'arkaplan.js');
const L={};
const f=[['sinif',1],['sinif',2],['sinif',3],['oda',1],['oda',2],['oda',3],['mutfak',1],['mutfak',2],['koridor',1],['koridor',2],['park',1],['park',2],['park',3],['bahce',1],['bahce',2],['okulBahcesi',1],['okulBahcesi',2],['sokak',1],['sokak',2],['orman',1]];
f.forEach(([n,d],i)=>L[n+d]=()=>[900,620,A[n]({duzen:d,yol:n=='sokak'?90:undefined})]);
Q.baski(L,'/tmp/w/ciz/k04/t/fon');
