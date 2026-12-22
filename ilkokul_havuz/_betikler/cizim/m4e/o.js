const Q=require('./ortak.js');const{K,C,pat,R,O,E,D,G,T,poly,ln,F,rot}=Q;
const X={};
X.H=(x,y,s,z=50,o={})=>`<text x="${x}" y="${y}" font-size="${z}" font-family="Cav" font-weight="700" text-anchor="${o.a||'middle'}" fill="${o.f||'#26417a'}">${s}</text>`;
X.CV='font-family:Cav;font-weight:700;color:#26417a;line-height:1.1;';
// tablo: ws sütun genişlikleri; hücre dize ya da (cx,cy)=>svg
X.tab=(x,y,ws,h,rows,o={})=>{let b='';const W=ws.reduce((a,v)=>a+v,0);rows.forEach((r,i)=>{let xx=x;r.forEach((s,j)=>{const hd=i==0&&!o.bassiz;b+=R(xx,y+i*h,ws[j],h,hd?(o.hd||'#CFE3F5'):(j==0&&o.c0)||(i%2?'#fff':o.zb||'#fff'),0,2.5);if(typeof s=='function')b+=s(xx,y+i*h+h/2,ws[j]);else if(s!=='')b+=T(xx+ws[j]/2,y+i*h+h/2+(hd?(o.hz||30):(o.z||34))*.36,s,hd?(o.hz||30):(o.z||34),'middle','#222',hd||j==0?700:(o.b||700));xx+=ws[j]})});return b+R(x,y,W,h*rows.length,'none',0,5)};
// sütun grafiği (orantılı)
X.bar=(o)=>{const n=o.k.length,x0=o.x0||60,x1=o.x1||840,yT=o.yT||150,g=o.g||330,y0=yT+g,a=(x1-x0)/n,w=o.w||110;let s=T((x0+x1)/2,o.by||58,o.bas,36);for(let v=o.ad;v<=o.mx;v+=o.ad)s+=ln(`M${x0},${y0-g*v/o.mx}H${x1}`,1.6,'#D3D9DE');
 o.k.forEach((k,i)=>{const cx=x0+a*(i+.5),h=g*o.v[i]/o.mx;s+=R(cx-w/2,y0-h,w,h,o.f[i],0,3)+R(cx-62,y0-h-46,124,38,'#fff',4,0)+T(cx,y0-h-16,o.v[i],34)+T(cx,y0+44,k,30)});
 return s+ln(`M${x0},${yT-20}V${y0}H${x1}`,5)};
// hesap makinesi: sol üst x,y, genişlik w (oran 1:1.45)
X.hm=(x,y,w,ek,f='#5B7C99',z)=>{const k=w/300,t=['7','8','9','÷','4','5','6','×','1','2','3','−','0',',','=','+'];return G(x,y,k,R(0,0,300,435,f,24,4)+R(24,24,252,84,'#DDEBCB',8,4)+`<text x="264" y="${66+(z||56)*.36}" font-size="${z||56}" font-family="DejaVu Sans Mono" font-weight="700" text-anchor="end" fill="#1d2b1d">${ek}</text>`+t.map((q,i)=>{const X0=24+(i%4)*66,Y=130+Math.floor(i/4)*73;return R(X0,Y,54,58,i%4==3||q=='='?C.tur:'#fff',9,3)+(w>250?T(X0+27,Y+42,q,34):O(X0+27,Y+29,6,'#999',0))}).join(''))};
// alt alta işlem: rows [{s:'306',k:0 kaydırma,op,f:renk,cz:altına çizgi}], sağ kenar x, hücre c, satır h
X.alt=(x,y,c,h,z,rows,o={})=>{let s='',yy=y;rows.forEach(r=>{[...r.s].reverse().forEach((q,i)=>{const cx=x-c*(i+(r.k||0)+.5);s+=typeof(r.ic||{})[q]=='function'?r.ic[q](cx,yy+h/2):(o.el?X.H(cx,yy+h/2+z*.3,q,z,{f:r.f}):T(cx,yy+h/2+z*.36,q,z,'middle',r.f||'#222'))});if(r.op)s+=o.el?X.H(x-c*r.opk-c/2,yy+h/2+z*.3,r.op,z):T(x-c*(r.opk+.5),yy+h/2+z*.36,r.op,z);yy+=h;if(r.cz)s+=ln(`M${x-c*r.cz},${yy}H${x+c*.1}`,5)});return s};
X.kareli=(x,y,w,h,c,f='#fff')=>{let s=R(x,y,w,h,f,6,3);for(let i=c;i<w;i+=c)s+=ln(`M${x+i},${y+2}V${y+h-2}`,1.6,'#BBD6EA');for(let i=c;i<h;i+=c)s+=ln(`M${x+2},${y+i}H${x+w-2}`,1.6,'#BBD6EA');return s};
X.leke=(x,y,s,f)=>G(x,y,s,D('M-40,-8Q-50,-40 -20,-38Q-6,-58 14,-40Q46,-46 42,-14Q58,6 38,20Q34,46 8,38Q-12,52 -26,34Q-54,32 -40,-8Z',f)+O(56,34,7,f)+O(-52,-42,6,f));
X.kasa=(x,y,w,h,ic='',f='#D9A866')=>ic+R(x,y,w,h,f,3,3)+[1,2].map(i=>ln(`M${x},${y+h*i/3}H${x+w}`,3)).join('')+R(x+6,y,12,h,'#B9854A',0,2)+R(x+w-18,y,12,h,'#B9854A',0,2);
X.cimen=(y,h,f='#CFE6B5')=>R(-5,y,910,h+5,f,0,0)+ln(`M0,${y}H900`,3);
X.ok=(x1,y1,x2,y2,w=6,f=K)=>{const a=Math.atan2(y2-y1,x2-x1),s=w*3.4,q=(b)=>`${x2-s*Math.cos(a+b)},${y2-s*Math.sin(a+b)}`;return ln(`M${x1},${y1}L${x2-s*.7*Math.cos(a)},${y2-s*.7*Math.sin(a)}`,w,f)+D(`M${x2},${y2}L${q(.45)}L${q(-.45)}Z`,f,1.5,f)};
X.teker=(x,y,r)=>O(x,y,r,'#444',3)+O(x,y,r*.45,'#ddd',2);
X.etk=(x,y,t,f)=>T(x,y,t,30,'middle',f||'#222');
X.bis=(f)=>Q.S;
X.agacD=(x,y,s,f=C.yes)=>Q.agac(x,y,s,f);
X.tl=(x,y,w,h,t,z=30,f='#FFF3C4')=>R(x,y,w,h,f,8,3)+T(x+w/2,y+h/2+z*.36,t,z);
module.exports={...Q,OBJ:require('./og.js').S,...X};
