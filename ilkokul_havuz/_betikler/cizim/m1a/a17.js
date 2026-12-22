const L=require('./lib');const{K,R,B,G,Y,O,P,Pk,Br,Gr,W,S,LG,LB,Sand,Tan,NS,c,e,r,p,l,st,t,g,rep,rng,dugme}=L;const D={},N=k=>'MAT.1.1.7_'+k;
function dagit(n,x,y,w,h,min,seed){const q=rng(seed),A=[];while(A.length<n){let best=null,bd=-1;for(let i=0;i<14;i++){const X=x+q()*w,Yy=y+q()*h;const d=Math.min(1e9,...A.map(([a,b])=>Math.hypot(a-X,b-Yy)));if(d>bd){bd=d;best=[X,Yy]}}if(bd<min)throw'sık';A.push(best)}return A}
// O04
D[N('O04')]=[900,560,r(20,20,860,500,'#EFD9B4',26)+r(20,520,860,22,'#C99B62',6)+[90,190,330,430].map((y,i)=>p(`M${60+i*70} ${y} q120 -16 240 0 t240 0`,'none',st('#DDC193',2.5))).join('')+dagit(17,75,75,750,390,85,7).map(([x,y])=>c(x,y,30,G)+c(x,y,7,'#2f6b35',NS)+p(`M${x-18} ${y-8} q4 -12 14 -14`,'none',st('#D8F0D2',4))).join('')];
// O05
const car=(f)=>r(-27,-34,7,18,K,3)+r(20,-34,7,18,K,3)+r(-27,20,7,18,K,3)+r(20,20,7,18,K,3)+r(-24,-52,48,104,f,15)+p('M-18 -22 Q0 -32 18 -22 L14 -8 H-14Z',LB)+p('M-15 28 H15 L18 38 Q0 44 -18 38Z',LB)+r(-14,-4,28,28,'none',4,st(K,1.6))+c(-15,-46,4,W,st(K,1.5))+c(15,-46,4,W,st(K,1.5));
const CC=[R,B,Y,W,G,O,P,Gr,Pk,'#6FC5C0'];const C2=[G,W,R,P,Y];
D[N('O05')]=[900,480,r(10,10,880,460,'#C9CDD2',12)+[30,310].map((y,s)=>rep(11,i=>l(30+i*84,y,30+i*84,y+140,st(W,6)))+l(30,s?y+140:y,870,s?y+140:y,st(W,6))+rep(s?5:10,i=>g(72+i*84,y+70,car((s?C2:CC)[i]),1,s?180:0))).join('')+rep(9,i=>r(50+i*92,236,54,8,W,2,NS))];
// O06
{const u=80,x0=20,ry=300,wy=212;const vag=x=>r(x+1,wy,u-2,62,B,6)+r(x+12,wy+12,22,22,LB,3)+r(x+46,wy+12,22,22,LB,3)+c(x+20,wy+72,14,Gr)+c(x+60,wy+72,14,Gr);
let b=r(0,0,1110,300,'#EAF4FB',0,NS)+r(0,ry,1110,90,LG,0,NS)+rep(28,i=>r(4+i*40,ry+6,22,14,Br,2))+r(0,ry-2,1110,8,Gr);
b+=rep(3,i=>vag(x0+i*u));const tx=x0+3*u;b+=rep(4,i=>vag(tx+(5+i)*u));const lx=tx+9*u;
b+=r(lx+2,wy-30,44,92,R,6)+r(lx+10,wy-20,28,28,LB,3)+p(`M${lx+46} ${wy+4} H${lx+94} Q${lx+106} ${wy+30} ${lx+106} ${wy+62} H${lx+46}Z`,R)+r(lx+68,wy-26,18,30,K,2)+c(lx+97,wy+26,7,Y)+c(lx+24,wy+70,17,Gr)+c(lx+66,wy+72,14,Gr)+c(lx+94,wy+72,13,Gr);
b+=p(`M${tx} ${ry+4} V150 Q${tx+200} 40 ${tx+400} 150 V${ry+4}Z`,'#B9B2A6');const q=rng(3);
b+=rep(4,j=>{const y=ry+4-(j+1)*36;return l(tx,y,tx+400,y,st('#7d776c',2))+rep(j%2?5:4,i=>l(tx+(j%2?40:80)+i*80,y,tx+(j%2?40:80)+i*80,y+36,st('#7d776c',2)))})+p(`M${tx} 160 V150 Q${tx+200} 40 ${tx+400} 150 V160 Q${tx+200} 84 ${tx} 160Z`,G);
D[N('O06')]=[1110,390,b]}
// O12
{const x=50,y=50,s=100;let z=`M${x+400} ${y-6}`;[8,-7,9,-6,7,-9,8,-5].forEach((d,i)=>z+=` L${x+400+d} ${y-6+(i+.6)*26.5}`);z+=` L${x+400} ${y+206} H${x+800} V${y-6}Z`;
D[N('O12')]=[900,300,r(x,y,415,200,'#8A5530')+rep(4,i=>rep(2,j=>r(x+i*s+4,y+j*s+4,92,92,'#8A5530',6)+r(x+i*s+18,y+j*s+18,64,64,'#A2683E',6,st('#5d3517',2))))+p(z,R)+p(`M${x+770} ${y-6} V${y+206}`,'none',st('#A93A31',2.5))+p(`M${x+440} ${y+30} L${x+470} ${y+70} M${x+735} ${y+165} L${x+752} ${y+140} M${x+730} ${y+24} L${x+750} ${y+48}`,'none',st('#A93A31',2.5))]}
// sayı doğrusu
const dogru=(x0,u,y)=>l(x0-22,y,x0+20*u+30,y,st(K,4))+p(`M${x0+20*u+20} ${y-10} l14 10 l-14 10`,'none',st(K,4))+rep(21,i=>l(x0+i*u,y-(i%10?11:18),x0+i*u,y+(i%10?11:18),st(K,i%10?3:4.5)))+[0,10,20].map(n=>t(x0+n*u,y+60,n,36)).join('');
const yildiz=(x,y,R1,f)=>{let d='';for(let i=0;i<10;i++){const q=i%2?R1*.45:R1,A=-Math.PI/2+i*Math.PI/5;d+=(i?'L':'M')+(x+q*Math.cos(A)).toFixed(1)+' '+(y+q*Math.sin(A)).toFixed(1)}return p(d+'Z',f)};
D[N('O14')]=[900,200,dogru(45,40,110)+yildiz(45+8*40,62,30,B)];
{const x0=210,u=40,y=150;const bay=(n,f,k)=>{const x=x0+n*u;return l(x,y-14,x,y-104,st(K,4))+p([`M${x+2} ${y-104} L${x+52} ${y-86} L${x+2} ${y-66}Z`,`M${x+2} ${y-104} H${x+52} V${y-66} H${x+2}Z`,`M${x+2} ${y-104} H${x+54} L${x+40} ${y-85} L${x+54} ${y-66} H${x+2}Z`][k],f)};
D[N('T22')]=[1070,240,r(0,y-12,1070,24,'#F3E3C3',0,NS)+dogru(x0,u,y)+bay(2,R,0)+bay(9,B,1)+bay(18,G,2)+t(x0-36,y+10,'Başlangıç',27,'end')]}
D[N('T09')]=[900,290,rep(6,i=>dugme(65+i*154,85,36,R))+rep(9,i=>dugme(65+i*75,205,36,R))];
// T23
{const kv=(x,y,cl,n)=>r(x-20,y-24,40,50,'#EAF5FB',8)+r(x-17,y-33,34,10,Gr,3)+[[-9,16],[2,17],[11,14],[-4,7],[7,5]].slice(0,n).map(([i,j])=>c(x+i,y+j,5.5,cl,st(K,1.5))).join('');
const X=[30,370,620,870],rows=[['Ece',10,13,R],['Kerem',15,16,B],['Ayşe',20,15,G]];
D[N('T23')]=[900,400,r(30,25,840,350,W)+r(30,25,840,86,'#FBE3A6')+['Çocuk','Tahmin','Sayınca'].map((s,i)=>t((X[i]+X[i+1])/2,80,s,34)).join('')+rows.map((q,i)=>{const y=111+i*88;return l(30,y,870,y)+kv(80,y+48,q[3],5)+t(125,y+56,q[0],34,'start')+t(495,y+56,q[1],38,'middle','normal')+t(745,y+56,q[2],38,'middle','normal')}).join('')+l(370,25,370,375)+l(620,25,620,375)+r(30,25,840,350)]}
// T27
{const F=[15,310,605],w=280,y=15;const z=[[0,0],[-31,-31],[31,-31],[-31,31],[31,31]];const q=rng(12);const rr=14;
const b1=dagit(15,F[0]+26,y+26,w-52,w-52,33,5);const b2=[[65,68],[215,68],[140,212]].flatMap(([a,b])=>z.map(([i,j])=>[F[1]+a+i,y+b+j]));const b3=[];for(let i=0;i<15;i++){const A=i*2.4,d=6+i*1.9;b3.push([F[2]+140+d*Math.cos(A),y+140+d*.8*Math.sin(A)])}b3.reverse();
D[N('T27')]=[900,350,F.map((x,i)=>r(x,y,w,w,'#FFF9EA',10)+t(x+w/2,y+w+42,(i+1)+'. resim',30)).join('')+[...b1,...b2,...b3].map(([x,y])=>dugme(x,y,rr,B)).join('')]}
// T29
{const y0=510;let b=l(20,y0,880,y0,st(K,4))+rep(10,i=>{const y=y0-(i+1)*46;return r(140,y,250,46,Tan)+r(250,y,30,46,'#EBCB98',0,st(K,1.5))});
b+=p(`M510 ${y0} V${y0-230} H760 V${y0}Z`,Gr)+[545,590,640,690,730].map((x,i)=>p(`M${x} ${y0-222+i%2*20} Q${x+(i%2?8:-8)} ${y0-110} ${x} ${y0-4}`,'none',st('#737c86',2))).join('');
D[N('T29')]=[900,535,b]}
// T32
{const y0=510;const zey=(x,y)=>e(x,y,33,24,'#8FAF3C')+c(x+18,y-4,5,R,st(K,1.5));const cam=(x,h)=>p(`M${x} ${y0-h} V${y0-12} Q${x} ${y0} ${x+12} ${y0} H${x+148} Q${x+160} ${y0} ${x+160} ${y0-12} V${y0-h}Z`,'#EAF5FB')+r(x-6,y0-h-1,172,12,'#CFE3EE',5);
let b=r(60,y0,780,22,Br,4)+cam(210,226)+rep(4,j=>rep(2,i=>zey(252+i*76,y0-30-j*50)));
b+=cam(530,452)+p(`M530 ${y0-440} H690 V${y0-12} Q690 ${y0} 678 ${y0} H542 Q530 ${y0} 530 ${y0-12}Z`,B)+l(660,y0-440,660,y0-1,st('#2f6aa8',2.5))+p(`M550 ${y0-425} V${y0-300} M550 ${y0-275} V${y0-255}`,'none',st('#7FB4E6',6));
D[N('T32')]=[900,550,b]}
{const s=80;D[N('T38')]=[900,210,[25,475].map((x,k)=>r(x,20,400,160,'#EAF2FB')+rep(5,i=>rep(2,j=>r(x+i*s,20+j*s,s,s)+((k==0||j==0||i==0)?c(x+i*s+40,60+j*s,29,R)+c(x+i*s+40,60+j*s,18,'none',st('#A93A31',2)):'')))+r(x,20,400,160,'none',0,st(K,5))).join('')]}
{const f=(x,y)=>p(`M${x} ${y-23} Q${x+24} ${y-12} ${x+20} ${y+8} Q${x+10} ${y+23} ${x} ${y+23} Q${x-10} ${y+23} ${x-20} ${y+8} Q${x-24} ${y-12} ${x} ${y-23}Z`,Br)+p(`M${x-20} ${y+7} Q${x} ${y+15} ${x+20} ${y+7} Q${x+10} ${y+23} ${x} ${y+23} Q${x-10} ${y+23} ${x-20} ${y+7}Z`,'#E2BE8C');
D[N('T41')]=[900,270,[[25,4],[325,2],[625,1]].map(([x,n])=>p(`M${x} 38 V238 Q${x} 250 ${x+12} 250 H${x+238} Q${x+250} 250 ${x+250} 238 V38Z`,'#EAF5FB')+r(x-6,26,262,14,'#CFE3EE',6)+rep(n,j=>rep(5,i=>f(x+33+i*46,221-j*50)))).join('')]}
L.run(D);
