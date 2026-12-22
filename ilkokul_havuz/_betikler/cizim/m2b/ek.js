const L=require('./lib.js');Object.assign(globalThis,L);
const X=globalThis;
X.D='#2b2f36';
X.tx=(x,y,s,z=30,f=D,an='middle')=>`<text x="${x}" y="${y}" font-size="${z}" font-weight="bold" text-anchor="${an}" fill="${f}" stroke="none">${s}</text>`;
X.box=(x,y,w,h,s,z=34,f=W,rx=6)=>r(x,y,w,h,f,rx)+(s===''?'':t(x+w/2,y+h/2+z*.36,s,z));
X.dash=(x,y,w,h,rx=8)=>r(x,y,w,h,W,rx,'stroke-dasharray="12 9" stroke-width="3"');
X.head=(x,y,an,s,col)=>`<path d="M${x} ${y}L${x-s*Math.cos(an-.45)} ${y-s*Math.sin(an-.45)}L${x-s*Math.cos(an+.45)} ${y-s*Math.sin(an+.45)}Z" fill="${col}" stroke="none"/>`;
X.arr=(x1,y1,x2,y2,col=K,w=5)=>{const q=Math.atan2(y2-y1,x2-x1),s=w*3.6;return l(x1,y1,x2-s*.8*Math.cos(q),y2-s*.8*Math.sin(q),st(col,w))+head(x2,y2,q,s,col)};
X.arc=(x1,y1,x2,y2,h,col,w=4.5,z='')=>{const mx=(x1+x2)/2,cy=(y1+y2)/2-h*2,q=Math.atan2(y2-cy,x2-mx),s=w*3.6;return p(`M${x1} ${y1}Q${mx} ${cy} ${x2-s*.8*Math.cos(q)} ${y2-s*.8*Math.sin(q)}`,'none',st(col,w)+' '+z)+head(x2,y2,q,s,col)};
X.table=(x,y,cw,rh,rows,o={})=>rows.map((R0,j)=>{let xx=x;return R0.map((v,i)=>{const w=cw[i],s=box(xx,y+j*rh,w,rh,v,o.z||34,i==0?(o.h||LB):j==0?(o.h2||'#EEF3F8'):W,0);xx+=w;return s}).join('')}).join('');
// n nokta: ic(x,y) içinde, en az d aralıkla. ys: y ölçeği
X.sac=(n,bb,ic,d,seed,ys=1)=>{for(let tr=0;tr<60;tr++){const R0=rng(seed+tr*977);for(let i=0;i<5;i++)R0();const P0=[];let gu=0;while(P0.length<n&&gu++<99999){const q=[bb[0]+R0()*bb[2],bb[1]+R0()*bb[3]];if(ic(...q))P0.push(q)}
 for(let it=0;it<900;it++){let mn=1e9;for(let i=0;i<n;i++){let fx=0,fy=0;for(let j=0;j<n;j++)if(i!=j){const dx=P0[i][0]-P0[j][0],dy=(P0[i][1]-P0[j][1])*ys,u=Math.hypot(dx,dy)||.01;mn=Math.min(mn,u);if(u<d*1.12){const k=(d*1.14-u)*.4/u;fx+=dx*k;fy+=dy*k/ys}}const a1=P0[i][0]+fx,b1=P0[i][1]+fy;if(ic(a1,b1))P0[i]=[a1,b1];else if(ic(a1,P0[i][1]))P0[i][0]=a1;else if(ic(P0[i][0],b1))P0[i][1]=b1;}
 if(mn>=d)return P0.sort((a,b)=>a[1]-b[1])}}throw Error('sac sigmadi '+n+' '+d+' '+seed)};
X.daire=(cx,cy,R0)=>[[cx-R0,cy-R0,2*R0,2*R0],(x,y)=>Math.hypot(x-cx,y-cy)<=R0];
X.dik=(x,y,w,h)=>[[x,y,w,h],(a1,b1)=>a1>=x&&a1<=x+w&&b1>=y&&b1<=y+h];
X.ceviz=(x,y,q=17,rot=20)=>g(x,y,c(0,0,17,'#C99A5B')+p('M0 -17 Q5 0 0 17','none',st('#7d5226',2.2))+p('M-6 -9 Q-12 -4 -7 2 Q-12 6 -7 10 M9 -8 Q13 -2 8 3 Q12 7 8 10','none',st('#7d5226',1.6)),q/17,rot);
X.kurb=(x,y,s,f,yon=1)=>g(x,y,e(-24,-14,14,13,f)+e(24,-14,14,13,f)+e(0,-22,26,21,f)+e(0,-15,15,13,'#EAF3D2')+e(-12,-3,11,4,f)+e(12,-3,11,4,f)+c(-14,-58,9,f)+c(14,-58,9,f)+e(0,-44,27,17,f)+c(-14,-59,5.5,W)+c(14,-59,5.5,W)+c(-13+0,-59,2.4,K)+c(15,-59,2.4,K)+p('M-14 -41Q0 -31 14 -41'),s,0,yon);
// sağa bakan yandan tavşan
X.tav=(x,y,s,f=W)=>g(x,y,c(-36,-24,9,W)+e(-8,-24,30,22,f)+e(-16,-8,17,8,f)+e(18,-6,10,6,f)+e(16,-78,7,24,f,'transform="rotate(-14 16 -78)"')+e(28,-78,7,24,f,'transform="rotate(8 28 -78)"')+e(28,-78,3,15,Pk,'transform="rotate(8 28 -78)" stroke="none"')+c(24,-46,18,f)+c(30,-50,2.8,K)+c(42,-44,3,Pk)+p('M32 -36Q37 -34 40 -38')+p('M38 -42L54 -46M38 -40L54 -38','none',st(K,1.3)),s);
X.araba=(x,y,s,f=R)=>g(x,y,p('M-46 -42L-28 -72H26L48 -42Z',f)+p('M-32 -44L-21 -64H-4V-44ZM4 -44V-64H22L35 -44Z',LB)+p('M-76 -14V-34Q-74 -44 -46 -44H50Q78 -40 80 -28V-14Z',f)+c(-42,-13,15,K)+c(-42,-13,6,W)+c(44,-13,15,K)+c(44,-13,6,W)+r(72,-34,8,9,Y,2)+l(0,-42,0,-16)+l(8,-34,18,-34),s);
X.agac=(x,y,s,f=G)=>g(x,y,p('M-12 0L-8 -70H8L12 0Z',Br)+p('M0 -190Q46 -196 50 -156Q82 -138 60 -106Q52 -72 0 -74Q-52 -72 -60 -106Q-82 -138 -50 -156Q-46 -196 0 -190Z',f),s);
X.cim=(x,y,f='#4E8F45')=>p(`M${x-8} ${y-12}L${x-3} ${y}L${x} ${y-16}L${x+4} ${y}L${x+10} ${y-11}`,'none',st(f,2.5));
X.papatya=(x,y,q=16)=>rep(8,i=>e(x+q*.62*Math.cos(i*Math.PI/4),y+q*.62*Math.sin(i*Math.PI/4),q*.42,q*.24,W,`transform="rotate(${i*45} ${x+q*.62*Math.cos(i*Math.PI/4)} ${y+q*.62*Math.sin(i*Math.PI/4)})" stroke-width="1.6"`))+c(x,y,q*.36,Y,st(K,1.6));
X.balon=(x,y,f,s=1)=>g(x,y,p('M0 30L-6 38H6Z',f)+e(0,0,24,30,f)+p('M-13 -8Q-12 -18 -4 -21','none',st(W,3)),s);
X.ahsap=(x,y,w,h,f=Tan,n=3)=>r(x,y,w,h,f)+rep(n-1,i=>l(x,y+(i+1)*h/n,x+w,y+(i+1)*h/n,st('#a97b40',2)));
X.saksi=(x,y,s,f=Y)=>g(x,y,p('M0 -60V-140','none',st('#3f8440',6))+p('M0 -90Q-34 -92 -40 -118Q-8 -120 0 -90ZM0 -80Q34 -82 40 -108Q8 -110 0 -80Z',G)+rep(7,i=>{const q=i*2*Math.PI/7;return c(24*Math.cos(q),-165+24*Math.sin(q),13,f)})+c(0,-165,15,Br)+p('M-38 -50H38L28 0H-28Z',O)+r(-44,-64,88,16,O,3),s);
X.cubuk=(x1,y1,x2,y2,f=O,k=6)=>{const q=Math.atan2(y2-y1,x2-x1)*180/Math.PI,u=Math.hypot(x2-x1,y2-y1);return g(x1,y1,r(k,-4.5,u-2*k,9,f,4.5,st(K,2)),1,q)};
