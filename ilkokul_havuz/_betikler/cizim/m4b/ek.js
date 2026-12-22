const l=require('./lib.js');const {K,c,S,R,C,E,L,P,Q,T,G,N,H,wood,unit}=l;
const X={};
X.yuz=(x,y,s,f)=>R(x,y,10*s,10*s,f)+N(9,i=>L(x+(i+1)*s,y,x+(i+1)*s,y+10*s,1.5)+L(x,y+(i+1)*s,x+10*s,y+(i+1)*s,1.5));
// 3 çubuklu abaküs: x orta çubuk, y taban üstü
X.ab3=(x,y,n,cl,o={})=>{const d=o.d||140,bh=o.bh||28,h=o.h||9*bh+22,bw=o.bw||88,f=o.f||wood;return (o.arch?R(x-d-70,y-h-26,2*d+140,26,f,8)+R(x-d-70,y-h,22,h,f)+R(x+d+48,y-h,22,h,f):'')+[0,1,2].map(i=>{const X0=x+(i-1)*d;return R(X0-5,y-h,10,h,'#CFCFCF',o.arch?0:5)+N(n[i],j=>R(X0-bw/2,y-(j+1)*bh,bw,bh,cl[i],bh/2)+Q(`M${X0-bw/2+14} ${y-(j+1)*bh+8}h${bw*.25}`,2.5,'#fff'))}).join('')+R(x-d-80,y,2*d+160,34,f,8)+Q(`M${x-d-50} ${y+13}h90M${x-20} ${y+23}h110M${x+60} ${y+11}h70`,2,'#8a5a2c')+R(x-d-60,y+34,34,14,f,3)+R(x+d+26,y+34,34,14,f,3)};
// üç sütunlu pul tablosu
X.pul=(x,y,w,h,n,f,hd,o={})=>{const r=o.r||20,g=o.g||48,hh=o.hh||54,per=o.per||[3,3,3];return hd.map((q,i)=>R(x+i*w,y,w,hh,q)+R(x+i*w,y+hh,w,h-hh,o.bg||'#fff')+N(n[i],j=>{const p=per[i],rows=Math.ceil(n[i]/p),row=Math.floor(j/p),k=Math.min(p,n[i]-row*p);const cx=x+i*w+w/2+(j%p-(k-1)/2)*g,cy=y+hh+(h-hh)/2+(row-(rows-1)/2)*g;return C(cx,cy,r,f)+C(cx,cy,r*.6,'none','stroke-width="1.5"')})).join('')};
X.simit=(x,y,r,bg='#fff')=>C(x,y,r,'#D08A3C')+C(x,y,r*.38,bg)+N(8,i=>{const a=i*Math.PI/4+.3;return `<circle cx="${x+r*.7*Math.cos(a)}" cy="${y+r*.7*Math.sin(a)}" r="1.6" fill="#FFF3D0"/>`});
X.koli=(x,y,w,h,s='',o={})=>{const f=o.f||'#D2A56D',d=o.d||18;return P(`M${x} ${y}l${d} ${-d}h${w-2*d}l${d} ${d}Z`,o.t||'#E3BF8E')+R(x,y,w,h,f)+R(x+w/2-10,y,20,h*.2,'#F0DDBB')+(s?R(x+w/2-(o.lw||w*.36),y+h*.3,2*(o.lw||w*.36),h*.5,'#fff',4)+T(x+w/2,y+h*.55,s,o.z||38):'')};
X.pak=(x,y,w,h,s,f=c.lb,z=28)=>R(x,y,w,h,f,5)+L(x,y+8,x+w,y+8,1.8)+T(x+w/2,y+h*.57,s,z);
X.BT=(x,y,s,z,f,o={})=>`<text x="${x}" y="${y+z*.36}" font-size="${z}" font-family="DejaVu Sans" font-weight="bold" text-anchor="${o.a||'middle'}" fill="${f}" stroke="${o.s||K}" stroke-width="${o.w||3}" stroke-linejoin="round" ${o.x||''}>${s}</text>`;
X.leke=(x,y,s,f)=>G(x,y,s,P('M-40 -8Q-50 -40 -20 -38Q-6 -58 14 -40Q46 -46 42 -14Q58 6 38 20Q34 46 8 38Q-12 52 -26 34Q-54 32 -40 -8Z',f)+C(54,34,7,f)+C(-52,-40,6,f));
X.bill=(x,y,s,w=190,h=96)=>{const [f,q]=s=='100'?['#7FB2DD','#DCEBF7']:['#EE9A8E','#FBE6E1'];return R(x,y,w,h,f,6)+R(x+9,y+9,w-18,h-18,q,3)+C(x+w/2,y+h/2,h*.34,'#fff','stroke-width="1.6"')+T(x+w/2,y+h/2,s,h*.3)+Q(`M${x+20} ${y+h-22}q8 -14 16 0t16 0M${x+w-52} ${y+24}q8 -14 16 0t16 0`,2.5,f)};
X.agac=(x,y,s,f=c.g)=>G(x,y,s,R(-8,-40,16,40,c.br)+C(0,-78,46,f)+Q('M-22 -84q8 -12 16 0M4 -62q8 -12 16 0M2 -100q7 -10 14 0',2.5));
X.cam=(x,y,s,f=c.g)=>G(x,y,s,R(-7,-22,14,22,c.br)+P('M0 -130L34 -76H18L46 -22H-46L-18 -76H-34Z',f));
X.dalga=(x,y,w,n=3,f='#2F74B8',a=6)=>Q(`M${x} ${y}`+N(n,i=>`q${w/n/4} ${-a*2} ${w/n/2} 0t${w/n/2} 0`),2.5,f);
X.balon=(x,y,f,s=1)=>G(x,y,s,P('M0 30L-7 40H7Z',f)+E(0,0,25,31,f)+Q('M-13 -8Q-12 -18 -4 -21',3,'#fff')+Q('M0 40q-8 14 2 26t0 22',2));
X.lines=(x,y,a,z,lh=1.4,o={})=>a.map((s,i)=>T(x,y+i*z*lh,s,z,{a:'start',w:'normal',...o})).join('');
module.exports={...l,...X};
