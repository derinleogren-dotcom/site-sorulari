const K='#3d3d3d';
const c={r:'#D9432F',b:'#2F74B8',lb:'#8CC3EA',y:'#F7CB45',g:'#55A65A',lg:'#BFE0A8',m:'#8A5FB0',o:'#F28C3A',br:'#A06F45',lbr:'#D9B083',gr:'#D8D8D8',dg:'#8b8b8b',w:'#fff',k:'#222',pk:'#F2A0B5',sk:'#F3C9A0'};
const S=(f,x='')=>`fill="${f}" stroke="${K}" ${x.includes('stroke-width')?'':'stroke-width="2.5"'} stroke-linejoin="round" stroke-linecap="round" ${x}`;
const R=(x,y,w,h,f='#fff',rx=0,x2='')=>`<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="${rx}" ${S(f,x2)}/>`;
const C=(x,y,r,f='#fff',x2='')=>`<circle cx="${x}" cy="${y}" r="${r}" ${S(f,x2)}/>`;
const E=(x,y,a,b,f='#fff',x2='')=>`<ellipse cx="${x}" cy="${y}" rx="${a}" ry="${b}" ${S(f,x2)}/>`;
const L=(x1,y1,x2,y2,w=2.5,s=K,x='')=>`<line x1="${x1}" y1="${y1}" x2="${x2}" y2="${y2}" stroke="${s}" stroke-width="${w}" stroke-linecap="round" ${x}/>`;
const P=(d,f='none',x='')=>`<path d="${d}" ${S(f,x)}/>`;
const Q=(d,w=3,s=K,x='')=>`<path d="${d}" fill="none" stroke="${s}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round" ${x}/>`;
const T=(x,y,s,z=30,o={})=>`<text x="${x}" y="${y+z*.36}" font-size="${z}" font-family="DejaVu Sans" font-weight="${o.w||'bold'}" text-anchor="${o.a||'middle'}" fill="${o.f||'#222'}">${s}</text>`;
const G=(x,y,s,b,ro=0)=>`<g transform="translate(${x} ${y}) rotate(${ro}) scale(${s})">${b}</g>`;
const N=(n,f)=>Array.from({length:n},(_,i)=>f(i)).join('');
// yaylı ok
const arc=(x1,y1,x2,y2,h,col,w=4)=>{const mx=(x1+x2)/2,cy=(y1+y2)/2-h*2; // karesel
 const a=Math.atan2(y2-cy,x2-mx),s=w*3.6;const bx=x2-s*.8*Math.cos(a),by=y2-s*.8*Math.sin(a);
 return Q(`M${x1} ${y1}Q${mx} ${cy} ${bx} ${by}`,w,col)+head(x2,y2,a,s,col)};
const head=(x,y,a,s,col)=>`<path d="M${x} ${y}L${x-s*Math.cos(a-.45)} ${y-s*Math.sin(a-.45)}L${x-s*Math.cos(a+.45)} ${y-s*Math.sin(a+.45)}Z" fill="${col}"/>`;
const arr=(x1,y1,x2,y2,col=K,w=4,d='')=>{const a=Math.atan2(y2-y1,x2-x1),s=w*3.6;return L(x1,y1,x2-s*.8*Math.cos(a),y2-s*.8*Math.sin(a),w,col,d)+head(x2,y2,a,s,col)};
const eye=(x,y,r=3)=>`<circle cx="${x}" cy="${y}" r="${r}" fill="#222"/>`;
// hayvanlar: taban y=0, orta x=0
const frog=()=>E(-34,-16,20,15,c.g)+E(34,-16,20,15,c.g)+E(0,-32,34,31,c.g)+E(0,-24,20,20,c.lg)+E(-14,-3,13,5,c.g)+E(14,-3,13,5,c.g)+C(-19,-86,12,c.g)+C(19,-86,12,c.g)+E(0,-66,36,23,c.g)+C(-19,-87,7)+C(19,-87,7)+eye(-19,-87,3.5)+eye(19,-87,3.5)+Q('M-20 -62Q0 -48 20 -62',3);
const rabbit=()=>E(-12,-104,8,28,'#E7D9C8')+E(12,-104,8,28,'#E7D9C8')+E(-12,-102,3.5,18,c.pk,'stroke-width="0"')+E(12,-102,3.5,18,c.pk)+E(0,-28,28,28,'#E7D9C8')+E(0,-22,16,18)+E(-14,-4,14,6,'#E7D9C8')+E(14,-4,14,6,'#E7D9C8')+C(0,-68,24,'#E7D9C8')+eye(-9,-72)+eye(9,-72)+E(0,-63,4,3,c.pk)+Q('M0 -60V-55M-6 -53Q-3 -50 0 -55Q3 -50 6 -53',2)+Q('M-12 -61H-30M-12 -58L-29 -53M12 -61H30M12 -58L29 -53',1.5);
const hopper=()=>Q('M-6 -22L-12 0M16 -22L20 0M28 -24L36 0',4,'#3F7D43')+E(0,-32,46,13,'#7CC05A','transform="rotate(-6 0 -32)"')+P('M-52 -32Q-20 -58 22 -42Q-10 -26 -52 -32Z','#A8D98A')+Q('M-8 -30L-34 -66L-50 0H-40',6,'#3F7D43')+C(46,-42,15,'#7CC05A')+C(50,-46,5)+eye(51,-46,2.5)+Q('M48 -57Q52 -84 74 -86M54 -55Q64 -74 84 -72',2.5)+Q('M49 -34Q54 -32 58 -36',2);
const turtle=()=>E(-30,-7,12,8,c.lg)+E(28,-7,12,8,c.lg)+P('M-58 -14L-74 -8L-56 -24Z',c.lg)+E(66,-34,19,16,c.lg)+P('M-58 -16Q-56 -70 0 -72Q54 -70 58 -16Z',c.g)+P('M-58 -16H58L50 -8H-50Z','#E9D98F')+P('M-14 -58H14L22 -38L10 -20H-10L-22 -38Z','#8CC77D')+Q('M-14 -58L-24 -66M14 -58L24 -66M22 -38L52 -40M-22 -38L-52 -40')+eye(72,-38,3.5)+Q('M68 -27Q76 -24 81 -30',2.5);
const bee=()=>E(-6,-20,10,17,'#DDEFFA','transform="rotate(-20 -6 -20)"')+E(8,-20,9,16,'#DDEFFA','transform="rotate(15 8 -20)"')+E(0,0,24,15,c.y)+Q('M-9 -13V13M1 -14V14',6,'#222')+C(20,-3,10,c.y)+eye(23,-5,2.5)+Q('M22 -12Q26 -22 33 -20',2)+P('M-24 0L-32 1L-23 5Z','#222');
const flower=(col=c.pk,r=11,m=c.y)=>N(5,i=>{const a=-Math.PI/2+i*2*Math.PI/5;return C((r*1.05*Math.cos(a)).toFixed(1),(r*1.05*Math.sin(a)).toFixed(1),r*.82,col)})+C(0,0,r*.6,m);
// küp (ön yüz + üst + yan)
const cube=(x,y,s,f,top,side)=>P(`M${x} ${y}l${s*.25} ${-s*.25}h${s}l${-s*.25} ${s*.25}Z`,top||f)+P(`M${x+s} ${y}l${s*.25} ${-s*.25}v${s}l${-s*.25} ${s*.25}Z`,side||f)+R(x,y,s,s,f);
const seg=(x,y,w,h,s,col,t=w*.2)=>{const M={0:'abcdef',1:'bc',2:'abged',3:'abgcd',4:'fgbc',5:'afgcd',6:'afgedc',7:'abc',8:'abcdefg',9:'abcfgd'};const g=t*.35;
 return [...String(s)].map((d,i)=>{const X=x+i*(w+t*1.6),m=h/2;const p={a:[g,0,w-g,0],b:[w,g,w,m-g],c:[w,m+g,w,h-g],d:[g,h,w-g,h],e:[0,m+g,0,h-g],f:[0,g,0,m-g],g:[g,m,w-g,m]};
 return [...M[d]].map(k=>L(X+p[k][0],y+p[k][1],X+p[k][2],y+p[k][3],t*.8,col)).join('')}).join('')};
const note5=(x,y,v,w=190,h=96)=>{const [f,l]=v==5?['#C79A6B','#F0DCC2']:['#E0655A','#F9D5CF'];return R(x,y,w,h,f,6)+R(x+9,y+9,w-18,h-18,l,3)+(v==5?Q(`M${x+20} ${y+h-22}q8 -14 16 0t16 0M${x+w-52} ${y+h-22}q8 -14 16 0t16 0`,2.5,f):Q(`M${x+18} ${y+24}l14 24l-14 24M${x+w-18} ${y+24}l-14 24l14 24`,2.5,f))+C(x+w/2,y+h/2,33,'#fff')+T(x+w/2,y+h/2,v,40)};
// çocuk/yetişkin figürü, taban y=0, boy ~170
const person=(o)=>L(-10,-50,-12,-6,13,o.p)+L(10,-50,14,-6,13,o.p)+E(-8,-4,13,6,'#444')+E(19,-4,13,6,'#444')+(o.back||'')+P('M-24 -110Q0 -122 24 -110L22 -46H-22Z',o.s)+L(16,-102,36,-72,11,o.s)+C(38,-68,7,c.sk)+C(0,-138,24,c.sk)+o.hat+eye(8,-138)+eye(18,-138)+Q('M7 -127Q13 -122 18 -127',2.5)+(o.front||'');
const svg=(w,h,b)=>`<svg xmlns="http://www.w3.org/2000/svg" width="${w}" height="${h}" viewBox="0 0 ${w} ${h}" style="display:block;background:#fff"><defs><pattern id="ds" width="12" height="12" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="12" height="12" fill="#5FA8DE"/><rect width="4" height="12" fill="#fff"/></pattern><pattern id="dy" width="14" height="14" patternUnits="userSpaceOnUse"><rect width="14" height="14" fill="${c.y}"/><circle cx="7" cy="7" r="2.4" fill="#8a6a10"/></pattern></defs>${b}</svg>`;
async function run(set){const fs=require('fs');const {chromium}=require('/opt/node-tools/node_modules/playwright');const b=await chromium.launch();const p=await b.newPage({deviceScaleFactor:2,viewport:{width:1200,height:1000}});
 for(const [k,v] of Object.entries(set)){const kod=k.split('_')[0],d=`/tmp/w/ciz/${kod}`;fs.mkdirSync(d,{recursive:true});await p.setContent(`<body style="margin:0">${svg(...v)}`);await p.locator('svg').screenshot({path:`${d}/${k}_y.png`});}
 await b.close();console.log(Object.keys(set).length)}
module.exports={K,c,S,R,C,E,L,P,Q,T,G,N,arc,arr,head,eye,frog,rabbit,hopper,turtle,bee,flower,cube,seg,note5,person,run};
