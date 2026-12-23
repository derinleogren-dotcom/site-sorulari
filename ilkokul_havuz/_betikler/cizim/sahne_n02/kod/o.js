const C='/home/user/site-sorulari/ilkokul_havuz/_betikler/cizim/';const Q=require(C+'kisi.js'),A=require(C+'arkaplan.js'),P=require(C+'sahne_k02/p.js').P,o=require(C+'sahne_k20/kod/o.js').o;
const{K,TEN,D,R,E,O,G,T,ln,rot,mir,koy,clip,S,rr,el,RS,ES,limb,scal,kisi,parcalar,nokta}=Q;
let un=0;const uz=s=>{const p='z'+(++un)+'_';return s.replace(/id="([^"]+)"/g,(_,a)=>`id="${p}${a}"`).replace(/url\(#([^)]+)\)/g,(_,a)=>`url(#${p}${a})`)};
const go=(x,y,a,b=a*.14)=>E(x,y,a,b,'#000',0,'opacity=".14"');const X={};
X.kz=(o,mid='')=>{const p=parcalar(o);return p.arka+p.govde+p.bas+mid+p.kol};
X.mirg=(x,y,k,yon,c)=>`<g transform="translate(${x},${y}) scale(${k*yon},${k})">${c}</g>`;
// paneller: f(w,h)
X.pans=(h,fs,lab,o={})=>{const n=fs.length,g=12,tw=900-12-g*(n-1);let x=6,q=R(0,0,900,h+70,'#fff',0,0);fs.forEach((f,i)=>{const W=o.w?o.w[i]:tw/n;q+=A.panel(x,6,W,h,f(W,h))+(lab?T(x+W/2,h+44,lab[i],n>2?28:30):'');x+=W+g});return[900,lab?h+62:h+12,q]};
X.res=(n,a='resim')=>[...Array(n)].map((_,i)=>`${i+1}. ${a}`);
// düşünce balonu; ic merkez 0,0
X.dus=(x,y,rx,ry,tx,ty,ic)=>{const n=11,p=[...Array(n)].map((_,i)=>{const a=(i/n)*6.2832+.3;return[x+Math.cos(a)*rx*.9,y+Math.sin(a)*ry*.87]});p.push(p[0]);return O(tx,ty,6,'#fff',2.4)+O(tx+(x-tx)*.25,ty-(ty-y-ry)*.55,10,'#fff',2.4)+D(scal(p,rx*.31),'#fff',2.8)+G(x,y,1,ic)};
// konuşma balonu
X.kon=(x,y,w,h,tx,ty,ic='')=>{const l=x-w/2,r=x+w/2,b=y+h/2,m=Math.max(l+40,Math.min(r-40,tx+(x-tx)*.35));return D(`M${l+26},${y-h/2}H${r-26}Q${r},${y-h/2} ${r},${y-h/2+26}V${b-26}Q${r},${b} ${r-26},${b}H${m+16}L${tx},${ty}L${m-16},${b}H${l+26}Q${l},${b} ${l},${b-26}V${y-h/2+26}Q${l},${y-h/2} ${l+26},${y-h/2}Z`,'#fff',3)+G(x,y,1,ic)};
// tablet: ekran w×h, içerik 0,0..w,h; merkez 0,0
X.tb=(w,h,ic,f='#3b4248')=>RS(-w/2-10,-h/2-10,w+20,h+20,f,10,-2,-2)+`<g transform="translate(${-w/2},${-h/2})">`+clip(rr(0,0,w,h,3),ic)+D(rr(0,0,w,h,3),'none',2)+'</g>';
X.kilit=(k=1,ac=0)=>G(0,0,k,(ac?rot(0,ln('M20,-12V-34C20,-68 66,-68 66,-34V-22',17)+ln('M20,-12V-34C20,-68 66,-68 66,-34V-22',10,'#C9CDD1')):ln('M-23,-6V-30C-23,-62 23,-62 23,-30V-6',17)+ln('M-23,-6V-30C-23,-62 23,-62 23,-30V-6',10,'#C9CDD1'))+RS(-38,-10,76,60,'#F2B632',9,-5,-5)+O(0,14,8,'#3b3b3b',0)+D('M-4,16H4L7,34H-7Z','#3b3b3b',0));
X.okPota=(k=1)=>G(0,0,k,RS(-7,-20,14,92,'#8B949C',1,-3,0)+RS(-62,-78,124,82,'#fff',4)+R(-24,-48,48,34,'none',1,3)+D('M-26,-2H26L17,44H-17Z','#fff',1.8)+ln('M-20,-2L-6,44M-6,-2L8,44M8,-2L17,34M20,-2L6,44M6,-2L-8,44M-8,-2L-17,34M-23,14H23M-20,29H20',1.7)+E(0,-3,28,6,'none',7)+E(0,-3,28,6,'none',3.6).replace('#3b3b3b','#D94B45').replace(`stroke="${K}"`,'stroke="#E0622F"'));
X.kale=(k=1)=>G(0,0,k,D('M-86,54L-66,34V-38L-86,-54M86,54L66,34V-38L86,-54M-66,34H66M-66,-38H66','#EDF4F7',1.8)+ln([-60,-40,-20,0,20,40,60].map(x=>`M${x},-52V${40}`).join('')+[-36,-18,0,18,34].map(y=>`M-82,${y}H82`).join(''),1.6,'#8E979F')+ln('M-86,58V-54H86V58',11)+ln('M-86,58V-54H86V58',6,'#fff'));
X.balik=(x,y,k=1,f='#EE8F3F',yon=1)=>X.mirg(x,y,k,yon,S('M-24,0C-34,-16 -46,-16 -48,-13C-42,-4 -42,4 -48,13C-46,16 -34,16 -24,0Z',f,-2,-2,2.2)+D('M-8,-14Q4,-28 18,-14Z',koy(f,.8),2)+S('M-28,0C-16,-20 14,-22 32,0C14,20 -16,20 -28,0Z',f,-3,-4,2.4)+O(18,-4,4,'#fff',1.5)+O(19,-4,2,'#222',0)+ln('M8,-10q5,10 0,19M-6,-6q4,6 0,12',1.8,koy(f,.6)));
// akvaryum: x orta, y taban
X.akv=(x,y,w,h,ic='',o={})=>{const l=x-w/2,t=y-h,su=h*.16;return R(l,t,w,h,'#EAF6FB',5)+R(l,t+su,w,h-su,'#9ED5EE',4,2)+D(`M${l},${y-h*.14}Q${x-w*.2},${y-h*.22} ${x},${y-h*.14}T${l+w},${y-h*.16}V${y}H${l}Z`,'#E9C98C',2)+[[.12,.62],[.86,.7]].map(([a,b])=>{const bx=l+w*a,H=h*b;return ln(`M${bx},${y-h*.12}q-10,${-H*.3} 0,${-H*.5}t0,${-H*.42}`,8)+ln(`M${bx},${y-h*.12}q-10,${-H*.3} 0,${-H*.5}t0,${-H*.42}`,4.4,'#5FA552')+ln(`M${bx+14},${y-h*.12}q8,${-H*.2} 0,${-H*.34}t0,${-H*.2}`,8)+ln(`M${bx+14},${y-h*.12}q8,${-H*.2} 0,${-H*.34}t0,${-H*.2}`,4.4,'#6DB35A')}).join('')+ic+R(l,t,w,h,'none',5,3.4)+ln(`M${l+12},${t+su+16}v${h*.3}`,3.6,'#fff')+R(l-4,t-5,w+8,9,'#5B6670',3,2.2)+R(l-4,y-6,w+8,10,'#5B6670',3,2.2)};
X.saksiCicek=(x,y,k=1,c='#D94B45',p='#C97B4A')=>P.cicek(x,y-30*k,k,c)+G(x,y,k,S('M-18,-34H18L13,0H-13Z',p,-3,0)+RS(-22,-40,44,10,p,2,-2,-2));
X.solgun=(x,y,k=1)=>G(x,y,k,[['M0,-34C-4,-90 -34,-96 -46,-60',-46,-60,14],['M0,-34C2,-104 40,-104 50,-62',50,-62,-12],['M0,-34C-2,-84 -14,-112 -22,-86',-22,-86,20],['M0,-34C4,-76 20,-90 28,-66',28,-66,-14]].map(([d,a,b,r])=>ln(d,6)+ln(d,3,'#A9A24A')+rot(r,S('M0,-4C-14,8 -14,30 0,46C14,30 14,8 0,-4Z','#D9C45A',-3,-2,2.2)+ln('M0,0V36',1.6,'#A08B35'),a,b)).join('')+S('M-26,-40H26L19,0H-19Z','#C97B4A',-4,0)+RS(-31,-48,62,13,'#C97B4A',3));
X.minder=(x,y,k,c)=>G(x,y,k,S('M-50,-6C-54,-24 -40,-28 0,-28C40,-28 54,-24 50,-6C46,4 -46,4 -50,-6Z',c,-4,-5)+ln('M-40,-16Q0,-8 40,-16',2,koy(c,.7)));
X.balon=o.balon;
// kağıt pusula (perspektif)
X.pus=(x,y,k=1)=>G(x,y,k,D('M-28,-14H28L34,14H-34Z','#fff',2.4)+ln('M-34,14H34',3.4,'#AEB6BC')+D('M-28,-14H28L34,14H-34Z','none',2.4));
// oy kutusu yarıklı
X.kutu=(x,y,w,h,f='#D9A860',yar=1)=>D(`M${x-w/2+14},${y-h-26}H${x+w/2-14}L${x+w/2},${y-h}H${x-w/2}Z`,koy(f,1.12))+(yar?RS(x-w*.24,y-h-17,w*.48,8,'#3b3b3b',3,0,0,1.6):'')+RS(x-w/2,y-h,w,h,f,2,-8,0);
X.kutuAcik=(x,y,w,h,f='#C99655')=>D(`M${x-w/2+12},${y-h-22}H${x+w/2-12}L${x+w/2},${y-h}H${x-w/2}Z`,koy(f,.5))+D(`M${x-w/2+12},${y-h-22}L${x-w/2-16},${y-h-40}L${x-w/2-30},${y-h-14}L${x-w/2},${y-h}Z`,koy(f,1.08))+D(`M${x+w/2-12},${y-h-22}L${x+w/2+16},${y-h-40}L${x+w/2+30},${y-h-14}L${x+w/2},${y-h}Z`,koy(f,1.08))+RS(x-w/2,y-h,w,h,f,2,-8,0)+D(`M${x-w/2},${y-h}H${x+w/2}L${x+w/2+10},${y-h+24}H${x-w/2-10}Z`,koy(f,1.1));
X.kap=(x,y,k=1,c='#EE8F3F')=>G(x,y,k,RS(-11,-34,22,34,'#EAF6FB',3,-2,-2,2.2)+R(-9.5,-20,19,18,c,1,0)+RS(-13,-41,26,9,'#D94B45',2,-2,-1,2));
X.kumSaat=(x,y,k=1)=>G(x,y,k,go(0,2,52)+D('M-32,-14H32V-26C32,-50 8,-62 6,-76C8,-90 32,-102 32,-126V-138H-32V-126C-32,-102 -8,-90 -6,-76C-8,-62 -32,-50 -32,-26Z','#EAF6FB',3)+D('M-29,-15H29V-26C28,-38 18,-48 0,-52C-18,-48 -28,-38 -29,-26Z','#F5C233',2)+ln('M-20,-122Q-20,-108 -12,-100',3,'#fff')+[-1,1].map(a=>RS(a*42-5,-144,10,136,'#A9713A',2,-3,0,2.2)).join('')+RS(-54,-152,108,16,'#B97F48',4)+RS(-54,-14,108,16,'#B97F48',4));
// sıra + çocuk (öne bakan)
X.sirada=(x,y,o,w=200,H=104,ust='',r)=>{const s=o.s||.9;const p=parcalar({x,y:y+4*s,durus:'otur',otur:84,golge:false,dirsek:'asagi',...o,s});return A.sanOn(x,y-20,s*.95)+p.arka+p.govde+p.bas+A.sira(x,y,w,H,r)+ust+p.kol};
X.kag=(k=1,w=40,h=54)=>G(0,0,k,R(-w/2,-h/2,w,h,'#fff',2,2.4));
X.seksek=(x,y,k=1)=>{const kare=(i,j)=>{const f=t=>[1-t*.09,-t*26];const p=(u,t)=>{const[m,v]=f(t);return`${u*34*m},${v}`};return`M${p(i,j)}L${p(i+1,j)}L${p(i+1,j+1)}L${p(i,j+1)}Z`};const d=[[-.5,0],[-.5,1],[-1,2],[0,2],[-.5,3],[-1,4],[0,4]].map(a=>kare(...a)).join('');return G(x,y,k,ln(d,3.4,'#fff')+ln(d,1.3,'#6d747a'))};
X.pal={k:'#D94B45',m:'#4F8FCB',y:'#6BAF5B',s:'#F5C842',p:'#E98BB0',mor:'#9A78BE',t:'#EE8F3F',g:'#9BA3AA',b:'#FDFDFB'};
X.agacFidan=(x,y,k=1,sak=1)=>G(x,y,k,ln('M0,-20C-2,-60 2,-90 0,-122',8)+ln('M0,-20C-2,-60 2,-90 0,-122',4.4,'#9A6A3C')+[[0,-118,0],[0,-104,-58],[0,-98,58],[0,-80,-70],[0,-74,72]].map(([a,b,r])=>rot(r,S('M0,0C-15,-12 -14,-36 0,-50C14,-36 15,-12 0,0Z','#6DB35A',-3,-2,2.2)+ln('M0,-4V-38',1.6,'#3d7a35'),a,b)).join('')+(sak?S('M-24,-34H24L17,0H-17Z','#C97B4A',-4,0)+RS(-28,-42,56,12,'#C97B4A',3):''));
// başparmak eli: merkez yumruk; yuk 1 yukarı -1 aşağı
X.bas=(x,y,k,yuk,ten=TEN)=>`<g transform="translate(${x},${y}) scale(${k},${k*yuk})">`+S('M-20,-14C-20,-26 -14,-32 -12,-46C-12,-58 6,-60 6,-46C6,-34 5,-26 6,-18H18Q24,-18 24,-12V18Q24,26 14,26H-10Q-20,24 -20,12Z',ten,-3,-2,2.6,'#E8B48A')+ln('M4,-6H23M4,5H23M4,16H22M4,-17Q-2,-8 2,2',2.2,'#B97E55')+'</g>';
X.canta=(x,y,k=1,c='#D94B45')=>G(x,y,k,go(0,1,40)+ln('M-12,-84Q0,-104 12,-84',7)+ln('M-12,-84Q0,-104 12,-84',3.4,koy(c,.7))+S('M-34,-6V-58Q-34,-88 0,-88Q34,-88 34,-58V-6Q34,0 26,0H-26Q-34,0 -34,-6Z',c,-6,-4)+RS(-24,-38,48,30,koy(c,1.15),6)+ln('M-24,-30H24M-30,-54H30',2.2,koy(c,.65)));
X.masaYuv=(x,y,a,b,bk,f='#D9A265')=>go(x,y+bk+12,a*.5,10)+RS(x-14,y,28,bk,koy(f,.78),2)+S(`M${x-a*.4},${y+bk+12}Q${x-20},${y+bk-14} ${x},${y+bk-14}Q${x+20},${y+bk-14} ${x+a*.4},${y+bk+12}Z`,koy(f,.86),0,-3)+E(x,y+16,a,b,koy(f,.82))+E(x,y,a,b,f)+ln(`M${x-a*.6},${y-b*.3}q${a*.3},-6 ${a*.6},0t${a*.4},0M${x-a*.3},${y+b*.45}q${a*.3},-6 ${a*.6},0`,1.8,koy(f,.82));
X.sac={};
module.exports={...Q,...X,X,Q,A,P,o,go,uz,C,kos:(L,f)=>Q.baski(L,'/tmp/w/ciz/n02/png',process.argv[2])};
