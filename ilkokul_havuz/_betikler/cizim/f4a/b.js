const h=require('./h.js');const{A,N,N2,K,C,st,pat,R,O,E,D,G,T,ln,yuz,gen,blok,tablo,sutun,ok,etk,poly,F,kure,golge,gunes,uc}=h;
const i=(ic,t,k=.8)=>({i:ic,k,t,yan:1});
const rr=Math.PI/180;
const yild=(w,H,m,t=5)=>{let s='',q=t;const rn=()=>(q=(q*16807)%2147483647)/2147483647;for(let j=0;j<9;j++)rn();for(let j=0;j<m;j++)s+=O(rn()*w,rn()*H,1.4+rn()*1.6,'#fff',0);return s};
// yörünge ok ucu: elips, açı t (matematik, ekranda saat yönü tersi artar)
const EL=(cx,cy,a,b)=>({p:t=>[cx+a*Math.cos(t*rr),cy-b*Math.sin(t*rr)],yon:t=>Math.atan2(-b*Math.cos(t*rr),-a*Math.sin(t*rr))/rr,
 yol(t0,t1){let o=[];for(let t=t0;t<=t1;t+=2)o.push(this.p(t).map(v=>v.toFixed(1)).join(','));return 'M'+o.join('L')}});
const dn=(x,y,r,L0,a)=>kure(x,y,r,L0,0,{ic:a==null?'':golge(r,a),sw:1});
const kam=(n,cs,w)=>{const r=n==4?108:142,ad=w/n;let s=R(0,0,w,2*r+90,'#10131f',0,0)+yild(w,2*r+90,50);cs.forEach((c,j)=>{const x=ad*(j+.5),y=r+42;s+=kure(x,y,r,c,0,{af:'#E9B949',eks:18,ec:'#fff',cw:3});
 const l=(15-c)*rr,z=Math.cos(l);if(z>-.01)s+=O(x+Math.sin(l)*r*.985,y-6,11,'#E02020',3,'')+T(0,0,'',1);s+=O(x,2*r+136,32,'#fff',4)+T(x,2*r+149,j+1,38)});return[w,2*r+184,s]};
// küçük simge gezegenler
const gz={'Dünya':kure(0,0,34,20,10,{sw:1}),Mars:O(0,0,30,'#D9734A')+E(-8,-10,9,5,'#A94F2E',0)+E(10,8,12,6,'#A94F2E',0)+D('M-9,-28Q0,-22 9,-28Z','#fff',0),'Merkür':O(0,0,24,'#B3A79B')+[[-8,-8,5],[8,2,6],[-6,10,4],[8,-13,3]].map(a=>O(...a,'#8f8378',1.5)).join(''),'Venüs':O(0,0,33,'#EBC98A')+ln('M-28,-10Q0,-20 28,-12M-32,4Q0,-6 32,2M-26,18Q0,8 26,16',4,'#C99A52'),'Jüpiter':`<clipPath id="jp"><circle r="40"/></clipPath>`+O(0,0,40,'#F0DDBE',0)+'<g clip-path="url(#jp)">'+R(-42,-26,84,9,'#C98F62',0,0)+R(-42,-8,84,11,'#B9764A',0,0)+R(-42,14,84,8,'#C98F62',0,0)+E(16,9,9,6,'#C2452F',1.5)+'</g>'+O(0,0,40,'none')};
const bos={i:'',k:1};
const saatI=(a,m)=>G(0,0,.36,h.saat?h.saat(0,0,90,a,m):'');
const baykus=D('M-30,-34L-26,-50L-10,-40H10L26,-50L30,-34Q40,20 22,40Q0,52 -22,40Q-40,20 -30,-34Z','#A8733F')+E(0,16,18,24,'#E9D0A8',2.5)+ln('M-8,6l4,5l4,-5l4,5l4,-5M-8,20l4,5l4,-5l4,5l4,-5',2.2)+O(-13,-18,13,'#fff')+O(13,-18,13,'#fff')+O(-12,-18,5.5,'#111',0)+O(12,-18,5.5,'#111',0)+D('M-5,-8H5L0,3Z',C.tur,2.5)+ln('M-10,46v6M10,46v6',4,'#D98A2B');
const lamba=(yan)=>'';
h.calis('',()=>({
'F.4.1.2.1':{
O07:(()=>{const e=EL(600,240,270,185);let s=ln(e.yol(0,360)+'Z',4,'#5b6b8a')+gunes(600,240,58);[45,90,135,225,270,315].forEach(t=>{const[x,y]=e.p(t);s+=uc(x,y,e.yon(t),19,'#2F6BA3')});
 s+=dn(330,240,62,20,180)+dn(870,240,62,20,0)+etk(150,240,'1 Ocak',36,'#FCE9B8')+etk(1080,240,'1 Temmuz',36,'#FCE9B8');return[1220,480,s]})(),
O09:tablo({tem:'klip',bas:['Gezegen','Bir dönme (yaklaşık)','Bir dolanma (yaklaşık)'],w:[270,240,270],s:33,rh:112,hf:'#CFE3F5',sat:[[i(gz['Dünya'],'Dünya',1),'24 saat','365 gün'],[i(gz.Mars,'Mars',1),'25 saat','687 gün']]}),
O12:kam(4,[105,15,-75,-165],1080),
T02:(()=>{const e=EL(470,280,320,200);let s=`<path d="${e.yol(0,360)}Z" fill="none" stroke="#5b6b8a" stroke-width="3" stroke-dasharray="12 10"/>`+gunes(470,280,56)+ln(e.yol(15,154),11,'#C8453B');const[x,y]=e.p(157);s+=uc(x,y,e.yon(157),27,'#C8453B')+dn(790,280,56,20,0)+dn(150,280,56,20,180);
 s+=T(884,293,'A',44)+T(56,293,'B',44);return[940,520,s]})(),
T16:tablo({ad:'',tem:'kagit',zf:'#E6EDF5',bas:['Hareket','Bir turun süresi'],w:[340,400],s:35,rh:120,hf:'#FBE6A8',sat:[[i(donI(),'Dönme',.95),'yaklaşık 24 saat'],[i(dolI(),'Dolanma',.74),'yaklaşık 365 gün']]}),
T19:tablo({bas:['Hareket','Nerenin çevresinde','Süresi','Sonucu'],w:[290,220,200,190],s:32,rh:118,hf:'#D9CFEA',sat:[[i(donI(),'Dönme',.9),'kendi ekseni','yaklaşık\n24 saat',{i:R(-74,-34,148,72,'#fff',8,4,'stroke-dasharray="11 8"'),k:1}],[i(dolI(),'Dolanma',.74),'Güneş','yaklaşık\n365 gün','bir yıl']]}),
T20:tablo({tem:'pano',bas:['Olay','Ne kadar zamanda bir yinelenir'],w:[480,290],s:32,rh:108,hf:'#CDE6CF',sat:[[i(D('M-24,20A24,24 0 0 1 24,20Z',C.sar)+[180,216,252,288,324,360].map(a=>ln(`M${31*Math.cos(a*rr)},${20+31*Math.sin(a*rr)}L${46*Math.cos(a*rr)},${20+46*Math.sin(a*rr)}`,5,'#D9A21B')).join('')+ln('M-50,21H50',5),"Güneş'in doğması",.85),'1 gün'],[i(E(0,38,48,9,'#fff')+R(-36,2,72,34,'#F1A7B5',6)+D('M-36,8V4Q-36,-4 -28,-4H28Q36,-4 36,4V8Q30,20 24,10Q18,22 12,10Q6,22 0,10Q-6,22 -12,10Q-18,22 -24,10Q-30,20 -36,8Z','#fff',2.5)+[-18,0,18].map(a=>R(a-3,-24,6,20,C.mav,1,2.5)+D(`M${a},-42q8,10 0,16q-8,-6 0,-16Z`,C.sar,2)).join(''),'Doğum günü',.8),'1 yıl'],[i(ln('M-18,48V-30Q-18,-46 0,-46H16',7,'#666')+R(-30,40,24,10,'#666',2,2.5)+D('M4,-44H32L38,-30H-2Z','#555')+D('M2,-28H34Q30,-14 18,-14Q6,-14 2,-28Z',C.sar,2.5),'Sokak lambasının yanması',.85),'1 gün'],[i(R(-36,-32,72,72,'#fff',5)+R(-36,-32,72,20,C.kir,5)+ln('M-20,-40V-26M20,-40V-26',6)+T(0,30,'1',40),'Yılbaşı',.85),'1 yıl']]}),
T25:tablo({tem:'defter',bas:['Hareket','Nerenin çevresinde','Süresi'],w:[230,290,330],s:34,rh:104,hf:'#F6D0C8',sat:[['Dönme','kendi ekseninin','yaklaşık 365 gün'],['Dolanma',"Güneş'in",'yaklaşık 24 saat']]}),
T35:kam(3,[75,15,-45],1000),
T42:tablo({tem:'kagit',zf:'#DDE3F2',bas:['Gezegen','Bir dönme (yaklaşık)','Bir dolanma (yaklaşık)'],w:[290,250,270],s:32,rh:102,hf:'#C9D4EE',sat:[['Dünya','24 saat','365 gün'],['Merkür','59 gün','88 gün'],['Venüs','243 gün','225 gün'],['Mars','25 saat','687 gün'],['Jüpiter','10 saat','12 yıl']].map(r=>[i(gz[r[0]],r[0],1),r[1],r[2]])}),
T46:tablo({tem:'tahta',bas:['Hareket','Bir turun süresi','Sonucu'],w:[230,330,200],s:34,rh:104,hf:'#CFE3F5',sat:[['Dönme','yaklaşık 24 saat','bir gün'],['Dolanma','yaklaşık 365 gün','bir yıl']]}),
},
'F.4.1.2.2':{
O08:tablo({tem:'klip',bas:['Meslek','Çalışma saatleri'],w:[380,350],s:34,rh:108,hf:'#FBE6A8',sat:[[i(G(0,30,.4,h.ekmek()),'Fırıncı',1),'01.00–06.00'],[i(N.tahta,'Öğretmen'),'08.30–15.30'],[i(N.fener,'Gece bekçisi',.66),'22.00–06.00']]}),
O11:tablo({tem:'kagit',zf:'#E3F0F5',bas:['Şehir','Saat (24 saatlik)'],w:[330,360],s:36,rh:92,hf:'#CDE6CF',sat:[['Ankara','12.00'],['Londra','09.00'],['New York','04.00']]}),
O14:(()=>{const y=230,X=[150,480,810];let s=R(40,y-16,850,32,'#CFE3F5',0,3.5)+D(`M890,${y-32}L932,${y}L890,${y+32}Z`,'#CFE3F5',3.5)+G(150,y-34,1.05,h.okul(0,0,1));X.forEach((x,j)=>{s+=ln(`M${x},${y-28}V${y+28}`,7,'#C8453B')+O(x,y,13,'#C8453B',3.5)+T(x,y+80,'1 Eylül',36)+T(x,y+126,2024+j,36)});return[950,380,s]})(),
T02:(()=>{const cx=560,cy=310,r=170;let s=`<clipPath id="ek"><rect x="0" y="0" width="940" height="620"/></clipPath><g clip-path="url(#ek)">`+gunes(40,cy,100,20)+'</g>';[-150,-75,0,75,150].forEach(d=>s+=ok(210,cy+d,330,cy+d,7,'#E0A416'));
 s+=kure(cx,cy,r,-90,90,{ic:R(0,-r-4,r+4,2*r+8,'#1E2A4A',0,0,'fill-opacity=".72"'),cw:4})+O(cx,cy,5,'#fff',2.5);
 const Q=r+92,p=t=>[cx+Q*Math.cos(t*rr),cy-Q*Math.sin(t*rr)];const[a,b]=p(-52),[c,d]=p(52);s+=ln(`M${a},${b}A${Q},${Q} 0 0 0 ${c},${d}`,9,'#2F6BA3')+uc(...p(54),-54-90,25,'#2F6BA3');
 [['A',-1,0],['B',0,1],['C',1,0],['D',0,-1]].forEach(([t,x,y])=>s+=O(cx+x*r,cy+y*r,12,'#E02020',3.5)+T(cx+x*(r+38),cy+y*(r+40)+15,t,42));return[900,620,s]})(),
T05:(()=>{const c=300,kon=(r,k,sw,f1,cl)=>{const o=[];for(let t=0;t<360;t+=5)o.push([c+r*(1+k*(.018*Math.sin(3*t*rr+.6)+.012*Math.sin(5*t*rr)))*Math.cos(t*rr),c+r*(1+k*(.018*Math.sin(3*t*rr+.6)+.012*Math.sin(5*t*rr)))*Math.sin(t*rr)]);return D(poly(o),f1,sw,cl)};
 let s=kon(272,1.3,5,'#5B3A22',K);for(let t=0;t<360;t+=9)s+=ln(`M${c+253*Math.cos(t*rr)},${c+253*Math.sin(t*rr)}L${c+(264+(t%2)*2)*Math.cos((t+3)*rr)},${c+264*Math.sin((t+3)*rr)}`,3,'#2f1c0f');s+=kon(242,1.3,0,'#EBCB97');for(let j=8;j>=1;j--)s+=kon(22+j*25.5,1.2,6.5,j%2?'#EBCB97':'#F3DDB4','#7A4B2A');return[600,600,s+O(c,c,8,'#5B3A22',0)]})(),
T26:tablo({tem:'pano',bas:['Hayvan','Besin aradığı saatler'],w:[340,400],s:34,rh:108,hf:'#CDE6CF',sat:[[i(N2.sincap(),'Sincap',.55),'07.00–18.00'],[i(baykus,'Baykuş',.82),'20.00–05.00'],[i(G(0,8,1,N2.ari()),'Arı',.62),'08.00–17.00'],[i(A.yarasa(),'Yarasa',.62),'20.00–04.00']]}),
T28:tablo({bas:['Çocuk','Doğum yılı'],w:[340,320],s:36,rh:112,hf:'#F6D0C8',sat:[['Ece','ece','2018'],['Can','can','2021'],['Defne','defne','2015'],['Efe','efe','2019']].map(([a,b,c])=>[i(yuz(0,0,44,F[b]),a,1),c])}),
T31:(()=>{const x=60,y=60,q=250,d=22;let s=R(x-d/2,y-d/2,2*q+d,2*q+d,'#FBF3DF',0,0);
 const duv=(a,b,w,H)=>R(a,b,w,H,'#6f6257',0,3),pen=(a,b,w,H)=>R(a,b,w,H,'#9FD8F5',0,3.5)+(w>H?ln(`M${a},${b+H/2}h${w}`,2.5):ln(`M${a+w/2},${b}v${H}`,2.5));
 s+=duv(x-d/2,y-d/2,2*q+d,d)+duv(x-d/2,y+2*q-d/2,2*q+d,d)+duv(x-d/2,y-d/2,d,2*q+d)+duv(x+2*q-d/2,y-d/2,d,2*q+d)+duv(x+q-8,y+d/2,16,2*q-d)+duv(x+d/2,y+q-8,2*q-d,16);
 // iç kapı boşlukları
 s+=R(x+q-10,y+q-86,20,56,'#FBF3DF',0,0)+R(x+q-10,y+q+30,20,56,'#FBF3DF',0,0);
 // 1 sol üst: kuzey; 2 sağ üst: doğu; 3 sağ alt: güney; 4 sol alt: batı
 s+=pen(x+75,y-d/2,100,d)+pen(x+2*q-d/2,y+75,d,100)+pen(x+q+75,y+2*q-d/2,100,d)+pen(x-d/2,y+q+75,d,100);
 [[0,0,1],[1,0,2],[1,1,3],[0,1,4]].forEach(([a,b,m])=>s+=T(x+q*(a+.5),y+q*(b+.5)+20,m,58));
 const cx=760,cy=310;s+=O(cx,cy,74,'#F4F7FA',3)+[0,90,180,270].map(a=>`<g transform="translate(${cx},${cy}) rotate(${a})">${D('M0,-70L15,-15L0,0Z','#C8453B',2.5)+D('M0,-70L-15,-15L0,0Z','#fff',2.5)}</g>`).join('')+[['K',0,-96],['D',102,14],['G',0,122],['B',-102,14]].map(([t,a,b])=>T(cx+a,cy+b,t,40)).join('');return[900,620,s]})(),
T33:tablo({tem:'kagit',zf:'#F3E9D8',bas:['Şehir','O andaki saat\n(24 saatlik)'],w:[320,380],s:34,rh:90,hf:'#FBD9A0',sat:[['Ankara','12.00'],['Londra','09.00'],['Yeni Delhi','14.30'],['New York','04.00']]}),
T36:(()=>{const cx=450,yb=440,a=330,b=340,e=EL(cx,yb,a,b);let s=R(0,0,900,yb,'#DDF0FA',0,0)+R(0,yb,900,100,'#BFDDA0',0,0)+ln(`M0,${yb}H900`,5)+`<path d="${e.yol(0,180)}" fill="none" stroke="#5b6b8a" stroke-width="4" stroke-dasharray="14 11"/>`;
 const g1=(t,n1)=>{const[x,y]=e.p(t);return gunes(x,y,34,14)+T(x,y+13,n1,36)};s+=g1(169,'1')+g1(90,'2')+g1(11,'3');
 // küçük oklar: soldan sağa
 for(const t of[130,50]){const[x,y]=e.p(t);s+=uc(x,y,e.yon(t)+180,17,'#2F6BA3')}
 s+=h.agac(cx,yb+34,1.2)+T(50,yb+68,'D',48)+T(850,yb+68,'B',48);return[900,540,s+R(2,2,896,536,'none',0,4)]})(),
T42:tablo({tem:'defter',bas:['Olay','Hareket'],w:[560,240],s:33,rh:96,hf:'#CFE3F5',sat:[['Gece ile gündüzün birbirini izlemesi','dönme'],['Bir yılın geçip yeni yılın gelmesi','dolanma'],['Gölgenin gün içinde uzayıp kısalması','dolanma'],["Güneş'in doğudan doğuyor görünmesi",'dönme']]}),
},
}));
function donI(){return kure(0,4,30,20,0,{sw:1,eks:12})+ln('M-22,-40A30,9 0 0 0 20,-40',3.5,'#C8453B')+uc(22,-41,-22,7,'#C8453B')}
function dolI(){return `<ellipse cx="0" cy="0" rx="42" ry="27" fill="none" stroke="#5b6b8a" stroke-width="3"/>`+O(0,0,11,C.sar,2.5)+kure(42,0,11,20,0,{sw:.5,cw:2})+uc(0,-27,180,8,'#C8453B')+uc(0,27,0,8,'#C8453B')}
