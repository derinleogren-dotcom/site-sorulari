require('./ek.js');const X=globalThis;X.g=require('./f/k.js');
X.EM='style="stroke-width:4"';X.c=require('./base.js').c;
X.set=(kaz)=>{const A={};const k=(s,w,h,b)=>A[kaz+'_'+s]=[w,h,b];return[A,k]};
X.MF=(x,y,w,a,b,z=44,f='#222')=>{const u=z*1.45;return T(x-z*.5,y,w,u,{f})+F(x+u*.55,y,a,b,z*.86,f)};
X.HF=(x,y,a,b,z=60)=>{const w=Math.max((''+a).length,(''+b).length)*z*.45+z*.35;return H(x,y-z*.52,a,z)+Q(`M${x-w/2} ${y+2}Q${x} ${y-3} ${x+w/2} ${y}`,4,'#26417a')+H(x,y+z*.56,b,z)};
X.fx=(x,y,s,z,f)=>Array.isArray(s)?(s.length==3?MF(x,y,...s,z*1.05,f):F(x,y,s[0],s[1],z,f)):T(x,y,s,z,{f});
X.tab=(x,y,ws,h,rows,o={})=>{const hh=o.hh||h;let b='',Y=y;rows.forEach((r,i)=>{let X0=x;const H0=i?h:hh;r.forEach((s,j)=>{b+=R(X0,Y,ws[j],H0,i?(j==0?(o.c0||'#fff'):'#fff'):(o.hd||c.lb))+fx(X0+ws[j]/2,Y+H0/2,s,i?(o.z||34):(o.hz||31));X0+=ws[j]});Y+=H0});return b+R(x,y,ws.reduce((a,v)=>a+v,0),Y-y,'none',0,EM)};
X.brc=(x1,x2,y,t,z=36)=>{const m=(x1+x2)/2;return Q(`M${x1} ${y}q0 18 18 18H${m-18}q18 0 18 18q0 -18 18 -18H${x2-18}q18 0 18 -18`,3.5)+T(m,y+62,t,z)};
X.kart=(x,y,w,h,s,f='#fff',z=44,o={})=>G(x+w/2,y+h/2,1,R(-w/2,-h/2,w,h,'#fff',14,EM)+R(-w/2+9,-h/2+9,w-18,h-18,f,9)+(s===''?'':fx(0,0,s,z)),o.a||0);
X.kutucuk=(x,y,s=70,o='')=>R(x-s/2,y-s/2,s,s,'#fff',8,o||'style="stroke-width:4"');
X.halka=(x,y,r,q,a,b,f,e='')=>{const A=pt(x,y,r,a),B=pt(x,y,r,b),D=pt(x,y,q,b),E0=pt(x,y,q,a),l=b-a>180?1:0;return P(`M${n1(A[0])} ${n1(A[1])}A${r} ${r} 0 ${l} 1 ${n1(B[0])} ${n1(B[1])}L${n1(D[0])} ${n1(D[1])}A${q} ${q} 0 ${l} 0 ${n1(E0[0])} ${n1(E0[1])}Z`,f,e)};
X.susam=(x,y,r,a,b,n)=>N(n,i=>{const t=a+(i+.5)*(b-a)/n,p=pt(x,y,r+(i%3-1)*9,t);return `<ellipse cx="${n1(p[0])}" cy="${n1(p[1])}" rx="4.5" ry="2.6" fill="#FFF1C9" stroke="#8a5a2c" stroke-width="1" transform="rotate(${t+i*50} ${n1(p[0])} ${n1(p[1])})"/>`});
X.cil=(x,y,s=1,a=0)=>G(x,y,s,P('M0 26C-26 12 -28 -16 -12 -18Q0 -20 0 -14Q0 -20 12 -18C28 -16 26 12 0 26Z',c.r)+[[-10,-4],[2,-6],[12,-3],[-4,6],[7,6],[0,16]].map(q=>`<circle cx="${q[0]}" cy="${q[1]}" r="1.8" fill="#FBE9B0"/>`).join('')+P('M0 -15L-15 -24L-4 -23L0 -32L4 -23L15 -24Z',c.g,'style="stroke-width:2"'),a);
X.tabak=(x,y,r,f='#EEF3F8',q=.86)=>C(x,y,r,f)+C(x,y,r*q,'#fff','style="stroke-width:1.5"');
// dilimli yiyecek: n dilim, g(i) dolu mu
X.dil=(x,y,r,n,dolu,tip,a0=-90)=>N(n,i=>{const a=a0+i*360/n,b=a+360/n,m=(a+b)/2;if(!dolu(i))return sec(x,y,r,a,b,'#fff',DS);const TP={
 cilek:()=>sec(x,y,r,a,b,'#F6C3CF')+(()=>{const q=pt(x,y,r*(n>7?.76:.62),m);return cil(n1(q[0]),n1(q[1]),r/150*(n>7?.8:1))})()+(n<8?(()=>{const q=pt(x,y,r*.88,a+360/n*.2),w=pt(x,y,r*.88,b-360/n*.2);return C(n1(q[0]),n1(q[1]),r*.05)+C(n1(w[0]),n1(w[1]),r*.05)})():''),
 pide:()=>sec(x,y,r,a,b,'#D59A55')+sec(x,y,r*.88,a,b,'#F8E3A0')+[[.42,.5],[.68,.27],[.68,.74]].map(([k,t],j)=>{const q=pt(x,y,r*k,a+(b-a)*t);return R(n1(q[0]-r*.04),n1(q[1]-r*.04),n1(r*.085),n1(r*.085),'#fff',2,'style="stroke-width:1.5"')}).join(''),
 pizza:()=>sec(x,y,r,a,b,'#D59A55')+sec(x,y,r*.88,a,b,'#F7CB45')+[[.66,.35],[.42,.6]].map(([k,t],j)=>{const q=pt(x,y,r*k,a+(b-a)*t);return C(n1(q[0]),n1(q[1]),n1(r*.075),c.r)}).join('')+(()=>{const q=pt(x,y,r*.74,a+(b-a)*.75);return E(n1(q[0]),n1(q[1]),r*.055,r*.035,c.g)})(),
 cikolata:()=>sec(x,y,r,a,b,'#A9714A')+(()=>{const q=pt(x,y,r*.78,m);return C(n1(q[0]),n1(q[1]),r*.085,'#fff')+C(n1(q[0]),n1(q[1]),r*.04,c.r,'style="stroke-width:1.5"')})()};return TP[tip]()})+C(x,y,r,'none',N(n,i=>dolu(i)?'':'x')?'style="stroke:none"':EM);
X.boy=(o={})=>person({p:c.b,s:c.r,hat:P('M-24 -138C-28 -172 28 -172 24 -142Q10 -152 -8 -150Q-14 -140 -24 -138Z','#5B3A22'),...o});
X.elma=(x,y,s=1,f=c.r)=>G(x,y,s,g.D('M0,-12C20,-24 37,-9 31,9C25,26 9,26 0,21C-9,26 -25,26 -31,9C-37,-9 -20,-24 0,-12Z',f)+Q('M0 -12Q0 -20 5 -25',4,'#7a4b2a')+P('M4 -18q8 -12 20 -8q-6 11 -20 8Z',c.g,'style="stroke-width:2"')+Q('M-20 -4q1 -7 8 -8',3,'#fff'));
X.ceyrek=(x,y,s=1,a=0)=>G(x,y,s,P('M-30 -12Q0 46 30 -12Q0 14 -30 -12Z',c.r)+P('M-30 -12Q0 28 30 -12Q14 -18 0 -16Q-14 -18 -30 -12Z','#FFF3D0')+E(-5,-5,3,5,'#5b3a22','style="stroke-width:1" transform="rotate(30 -5 -5)"')+E(7,-5,3,5,'#5b3a22','style="stroke-width:1" transform="rotate(-30 7 -5)"'),a);
X.graf=(o)=>{const x0=120,x1=870,yt=95,h=o.h||400,y0=yt+h,Y=v=>y0-v/o.mx*h,n=o.d.length,w=(x1-x0)/n;let b=T(490,36,o.bas,36);for(let v=0;v<=o.mx;v+=o.st)b+=L(x0,Y(v),x1,Y(v),v%o.lb?1.3:2,v%o.lb?'#c9c9c9':'#a5a5a5')+(v%o.lb?'':T(x0-16,Y(v),v,28,{a:'end'}));b+=T(x0-16,yt-34,o.ey,26,{a:'start',w:'normal'}).replace(`x="${x0-16}"`,`x="20"`);
 return b+o.d.map((q,i)=>R(x0+w*(i+.5)-(o.w||90)/2,Y(q[1]),o.w||90,y0-Y(q[1]),q[2])+T(x0+w*(i+.5),y0+30,q[0],30)).join('')+L(x0,yt-12,x0,y0,4)+L(x0,y0,x1,y0,4)};
X.bugday=(x,y,s=1)=>G(x,y,s,L(0,26,0,-8,3,'#8a6a10')+[[-7,0,-25],[7,0,25],[-7,-12,-25],[7,-12,25],[0,-22,0]].map(q=>E(q[0],q[1],4.5,8,'#F7D45A',`style="stroke-width:1.6" transform="rotate(${q[2]} ${q[0]} ${q[1]})"`)).join(''));
X.ust=(x,y,w,h,f)=>R(x,y,w,h,f)+Q(`M${x+20} ${y+20}h60M${x+w*.4} ${y+h*.5}h70M${x+w*.7} ${y+h*.8}h60`,2,'#B98B55');
X.tamsimit=(x,y,r,q)=>C(x,y,r,'#C98544')+C(x,y,q,'#fff')+susam(x,y,(r+q)/2,0,360,18);
