const B='/home/user/site-sorulari/ilkokul_havuz/_betikler/cizim/';const Q=require(B+'kisi.js'),A=require(B+'arkaplan.js');
const{K,TEN,D,R,E,O,G,T,ln,rot,mir,koy,clip,S,rr,el,RS,ES,limb}=Q;
const X={};
X.go=(x,y,a,b=a*.14)=>E(x,y,a,b,'#000',0,'opacity=".14"');
// panelli sahne: n panel, içleri (w,h)=>svg
X.pan=(H,fs,lb,o={})=>{const n=fs.length,b=o.b||14,w=(888-b*(n-1))/n;let q=R(0,0,900,H+(lb?64:12),'#fff',0,0);fs.forEach((f,i)=>{const x=6+i*(w+b);q+=A.panel(x,6,w,H,f(w,H));if(lb)q+=T(x+w/2,H+47,lb[i],30)});return[900,H+(lb?64:12),q]};
X.et=(y,xs,lb,H)=>R(0,y,900,H-y,'#fff',0,0)+ln(`M0,${y}H900`)+xs.map((x,i)=>T(x,y+42,lb[i],30)).join('');
X.kr=(s,dx=0,k=1,dy=0)=>`<g transform="translate(${-dx},${-dy}) scale(${k})">${s}</g>`;
X.semsiye=(c,h=190,r=120,x0=0)=>ln(`M0,16V${-h}`,7)+ln(`M0,16V${-h}`,3.4,'#C9CDD1')+ln('M0,14q0,16 12,14',6,'#7B4B2C')+G(x0,-h,r/100,S('M-100,30C-96,-30 -50,-62 0,-62C50,-62 96,-30 100,30Q84,14 66,28Q50,12 33,28Q16,12 0,28Q-16,12 -33,28Q-50,12 -66,28Q-84,14 -100,30Z',c,-10,-4)+ln('M0,-62V28M0,-62C-22,-40 -32,-6 -33,28M0,-62C22,-40 32,-6 33,28M0,-62C-46,-46 -62,-10 -66,28M0,-62C46,-46 62,-10 66,28',2,koy(c,.7))+ln('M0,-62V-72',5));
X.kitaplar=(x,y,cs=['#4F8FCB','#D94B45','#F5C842','#6BAF5B'],w=76)=>{let q='';cs.forEach((c,i)=>{const h=15,a=[0,5,-4,3][i%4],b=y-(i+1)*h;q+=RS(x-w/2+a,b,w-(i%2)*8,h,c,3,0,-3,2.2)+R(x+w/2+a-10-(i%2)*8,b+3,9,h-6,'#fff',0,1.4)+ln(`M${x-w/2+a+10},${b+2}v${h-4}`,2,koy(c,.7))});return q};
X.defter=(x,y,k=1,c='#fff')=>G(x,y,k,D('M-44,10L-30,-12Q-14,-16 0,-10Q14,-16 30,-12L44,10Q18,4 0,12Q-18,4 -44,10Z',c,2.2)+ln('M0,-10V11',1.8)+ln('M-28,-5Q-16,-9 -6,-5M-31,1Q-18,-3 -6,1M8,-5Q16,-9 27,-6',1.6,'#8FA9C2'));
X.damlaYag=(w,h,n=46,t=3,c='#6F93AE')=>{const r=A.rast(t);let d='';for(let i=0;i<n;i++){const x=r()*w,y=r()*h;d+=`M${x.toFixed(0)},${y.toFixed(0)}l-6,20`}return ln(d,2.4,c)};
X.birikinti=(x,y,a,b=a*.22,c='#9CC9E3')=>S(`M${x-a},${y}C${x-a},${y-b} ${x-a*.3},${y-b*.8} ${x},${y-b}C${x+a*.4},${y-b*1.2} ${x+a},${y-b*.7} ${x+a},${y}C${x+a},${y+b} ${x+a*.3},${y+b*.7} ${x},${y+b}C${x-a*.5},${y+b*1.2} ${x-a},${y+b*.7} ${x-a},${y}Z`,c,-3,-3,2)+ln(`M${x-a*.3},${y}q${a*.2},-4 ${a*.4},0M${x+a*.1},${y+b*.4}q${a*.12},-3 ${a*.25},0`,1.8,'#fff');
X.kar=(w,h,n=60,t=5)=>{const r=A.rast(t);let q='';for(let i=0;i<n;i++)q+=O(r()*w,r()*h,2.4+r()*3.4,'#fff',1.1,'');return q};
X.salon=(w=900,h=660,zy=400,o={})=>{const d=o.d||'#E3ECEF',z=o.z||'#D9A265';let q=R(0,0,w,h,d,0,0)+R(0,zy-150,w,150,koy(d,.9),0,0)+ln(`M0,${zy-150}H${w}`,2.2);q+=[.14,.38,.62,.86].map(a=>R(w*a-60,34,120,64,'#CDEBFA',2,2.4)+ln(`M${w*a},34v64`,2)).join('');
 q+=R(0,zy,w,h-zy,z,0,0)+ln([...Array(15)].map((_,i)=>`M${w/2+(i-7)*70},${zy}L${w/2+(i-7)*170},${h}`).join(''),1.6,koy(z,.88))+R(-5,zy-12,w+10,12,'#fff',0,2);
 q+=ln(`M-10,${zy+70}H${w+10}`,7,'#fff')+D(`M${w*.3},${zy}C${w*.28},${zy+60} ${w*.72},${zy+60} ${w*.7},${zy}`,'none',6,'#4F8FCB');return q};
// ribstol (duvar merdiveni)
X.rib=(x,y,w,h)=>RS(x,y-h,10,h,'#B97F48',1)+RS(x+w-10,y-h,10,h,'#B97F48',1)+[...Array(Math.floor(h/24))].map((_,i)=>RS(x-2,y-h+8+i*24,w+4,8,'#D9A265',3,0,-2,2)).join('');
X.miknatisU=(k=1,a=0)=>rot(a,S('M-46,52V-6C-46,-68 46,-68 46,-6V52H18V-4C18,-30 -18,-30 -18,-4V52Z','#D94B45',-5,-3)+D('M-46,52V26H-18V52ZM18,52V26H46V52Z','#DDE2E6'),0,0,k);
X.ayna=(w,s)=>mir(w,s);
module.exports={B,Q,A,X,...Q};
