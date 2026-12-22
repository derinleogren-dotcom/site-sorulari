const B=require('./base.js');const {K,c,S,R,C,E,L,P,Q,T,G,N,arr,arc,eye}=B;const fs=require('fs');
const H=(x,y,s,z=50,o={})=>`<text x="${x}" y="${y+z*.3}" font-size="${z}" font-family="Cav" font-weight="700" text-anchor="${o.a||'middle'}" fill="${o.f||'#26417a'}">${s}</text>`;
const wood='#DDB27F',wood2='#C79A63',navy='#2F74B8';
const rodV=(x,y,s,f=navy)=>N(10,i=>R(x,y+i*s,s,s,f));           // dik onluk
const rodH=(x,y,s,f=navy)=>N(10,i=>R(x+i*s,y,s,s,f));
const unit=(x,y,s,f=c.y)=>R(x,y,s,s,f)+Q(`M${x+s*.25} ${y+s*.45}V${y+s*.25}H${x+s*.45}`,1.8);
const units=(x,y,s,n,per,g=6)=>N(n,i=>unit(x+(i%per)*(s+g),y-Math.floor(i/per)*(s+g),s));
const abacus=(x,y,nl,nr,cl,cr,base,o={})=>{const d=o.d||140,h=o.h||270,bh=o.bh||26;const sp=(cx)=>R(cx-5,y-h,10,h,'#CFCFCF',5);
 const bd=(cx,n,f,k)=>N(n,i=>R(cx-38,y-(i+1)*bh,76,bh,f,bh/2)+(k?L(cx-16,y-(i+.5)*bh,cx+16,y-(i+.5)*bh,2.2):''));
 return sp(x-d/2)+sp(x+d/2)+bd(x-d/2,nl,cl,0)+bd(x+d/2,nr,cr,1)+R(x-d/2-70,y,d+140,34,base,8)+(o.wood?Q(`M${x-d/2-50} ${y+12}h60M${x} ${y+23}h70M${x+30} ${y+11}h50`,2,'#8a5a2c'):'')+R(x-d/2-55,y+34,26,14,base,3)+R(x+d/2+29,y+34,26,14,base,3)};
const page=(x,y,w,h,o={})=>R(x,y,w,h,'#FFFEF8',8)+N(Math.floor((h-30)/(o.g||50)),i=>L(x+6,y+(o.t||50)+i*(o.g||50),x+w-6,y+(o.t||50)+i*(o.g||50),1.6,'#A9CBE8'))+L(x+58,y+4,x+58,y+h-4,2,'#E9A0A0')+N(Math.floor(h/44),i=>C(x+24,y+28+i*44,7,'#fff'));
const cell=(x,y,w,h,s,f='#fff',z=46)=>R(x,y,w,h,f)+(s!==''?T(x+w/2,y+h/2,s,z):'');
const table=(x,y,ws,h,rows,o={})=>{let b='';rows.forEach((r,i)=>{let X=x;r.forEach((s,j)=>{const hd=i==0;b+=R(X,y+i*h,ws[j],h,hd?(o.hd||c.lb):(j==0&&o.c0)||'#fff');if(s!=='')b+=(o.box&&s=='□')?R(X+ws[j]/2-32,y+i*h+h/2-28,64,56,'#fff',4,'stroke-dasharray="8 7"'):T(X+ws[j]/2,y+i*h+h/2,s,hd?(o.hz||32):(o.z||38));X+=ws[j]})});return b+R(x,y,ws.reduce((a,v)=>a+v,0),h*rows.length,'none',0)};
const bill=(x,y,w=150,h=80,f='#F2B9B0')=>R(x,y,w,h,f,6)+R(x+8,y+8,w-16,h-16,'#FBE6E1',3)+T(x+w/2,y+h/2,'10',38);
const coin=(x,y,r=27)=>C(x,y,r,'#F2CF63')+C(x,y,r-6,'#FBE9B0')+T(x,y,'1',28);
const pencil=()=>P('M0 -11H150V11H0Z',c.y)+L(0,-3,150,-3,1.8)+L(0,4,150,4,1.8)+P('M150 -11L182 0L150 11Z',c.sk)+P('M172 -4L182 0L172 4Z','#333')+R(-14,-11,14,22,c.gr)+R(-32,-11,18,22,c.pk,5);
// yapboz parçası: kenarlar 1 çıkıntı, -1 girinti, 0 düz ; w,h ızgara nx,ny
const edge=(x1,y1,x2,y2,k,r=13)=>{if(!k)return `L${x2} ${y2}`;const dx=x2-x1,dy=y2-y1,l=Math.hypot(dx,dy),ux=dx/l,uy=dy/l,nx=uy*k,ny=-ux*k,mx=(x1+x2)/2,my=(y1+y2)/2,p=(a,b)=>`${(mx+ux*a+nx*b).toFixed(1)} ${(my+uy*a+ny*b).toFixed(1)}`;
 return `L${p(-r*.55,0)}C${p(-r*.4,r*.5)} ${p(-r*1.3,r*.7)} ${p(-r*1.1,r*1.4)}C${p(-r*.8,r*2.3)} ${p(r*.8,r*2.3)} ${p(r*1.1,r*1.4)}C${p(r*1.3,r*.7)} ${p(r*.4,r*.5)} ${p(r*.55,0)}L${x2} ${y2}`};
const jig=(x,y,w,h,nx,ny,t,rr,b,l,f,r=13)=>{let d=`M${x} ${y}`;const W=w/nx,Hh=h/ny;for(let i=0;i<nx;i++)d+=edge(x+i*W,y,x+(i+1)*W,y,t[i],r);for(let i=0;i<ny;i++)d+=edge(x+w,y+i*Hh,x+w,y+(i+1)*Hh,rr[i],r);for(let i=nx;i>0;i--)d+=edge(x+i*W,y+h,x+(i-1)*W,y+h,b[nx-i],r);for(let i=ny;i>0;i--)d+=edge(x,y+i*Hh,x,y+(i-1)*Hh,l[ny-i],r);return P(d+'Z',f)};
const star=(x,y,r,f=c.y)=>P('M'+Array.from({length:10},(_,i)=>{const a=-Math.PI/2+i*Math.PI/5,q=i%2?r*.45:r;return `${(x+q*Math.cos(a)).toFixed(1)} ${(y+q*Math.sin(a)).toFixed(1)}`}).join('L')+'Z',f);
const table_=(y,w=900,h=60,f=wood)=>R(-5,y,w+10,h,f)+Q(`M30 ${y+18}H${w*.3}M${w*.4} ${y+34}H${w*.75}M${w*.65} ${y+15}H${w*.95}M${w*.1} ${y+44}H${w*.28}`,2,'#B98B55');
const wheel=(x,y,r)=>C(x,y,r,'#555')+C(x,y,r*.45,'#ddd');
const loco=(x,y,w,h,f=c.r)=>P(`M${x} ${y+h*.45}Q${x} ${y+h*.38} ${x+14} ${y+h*.38}H${x+w*.55}V${y+h*.88}H${x}Z`,f)+R(x+w*.55,y,w*.45,h*.88,f,4)+R(x+w*.63,y+h*.13,w*.27,h*.3,'#DDEFFA',4)+P(`M${x+w*.13} ${y+h*.38}L${x+w*.09} ${y+h*.06}H${x+w*.33}L${x+w*.29} ${y+h*.38}Z`,'#444')+E(x+w*.45,y+h*.38,w*.06,h*.09,c.y)+R(x+w*.53,y-10,w*.47,12,'#444',4)+C(x+8,y+h*.55,8,c.y);
const run=async(set,only)=>{const {chromium}=require('/opt/node-tools/node_modules/playwright');const b=await chromium.launch();const p=await b.newPage({deviceScaleFactor:2,viewport:{width:1200,height:1000}});const F=fs.readFileSync(__dirname+'/caveat.ttf').toString('base64');let n=0;
 for(const [k,v] of Object.entries(set)){if(only&&only.length&&!only.some(o=>k.endsWith(o)))continue;const d=`/tmp/w/ciz/${k.split('_')[0]}`;fs.mkdirSync(d,{recursive:true});if(/undefined|NaN/.test(v[2]))console.log('BOZUK',k);
 await p.setContent(`<style>@font-face{font-family:Cav;src:url(data:font/ttf;base64,${F});font-weight:400 700}</style><body style="margin:0"><span style="font-family:Cav;position:absolute;top:-99px">a</span><svg xmlns="http://www.w3.org/2000/svg" width="${v[0]}" height="${v[1]}" style="display:block;background:#fff">${v[2]}</svg>`);await p.evaluate(()=>document.fonts.ready);
 await p.locator('body > svg').screenshot({path:`${d}/${k}_y.png`});n++}
 await b.close();console.log(n)};
module.exports={...B,H,wood,wood2,navy,rodV,rodH,unit,units,abacus,page,cell,table,bill,coin,pencil,jig,star,table_,wheel,loco,run};
