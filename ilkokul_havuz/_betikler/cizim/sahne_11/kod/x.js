const OG=require('./og.js'),OT=require('./ortak.js');const{K,C,st,pat,R,O,E,D,G,T,poly,ypts,yildiz,ln,S,fs}=OG;
const {gen,sar,blok,tik,car,igne}=OT;
let u=0;const kes=(x,y,w,h,s)=>{const i='k'+(++u);return `<clipPath id="${i}"><rect x="${x}" y="${y}" width="${w}" height="${h}"/></clipPath><g clip-path="url(#${i})">${s}</g>`};
const rot=(a,s,x=0,y=0)=>`<g transform="translate(${x},${y}) rotate(${a})">${s}</g>`;
// ---- bayraklar: resmî oran (boy/en) ve renk; b(x,y,h)
const ORAN={de:5/3,jp:1.5,pk:1.5,us:1.9,gb:2,ru:1.5};
const by=(k,x,y,h,sw=2)=>{const w=h*ORAN[k],r=(a,b,c,d,f)=>`<rect x="${a}" y="${b}" width="${c}" height="${d}" fill="${f}"/>`;let s='';
 if(k=='de')s=r(0,0,w,h,'#FFCC00')+r(0,0,w,h*2/3,'#DD0000')+r(0,0,w,h/3,'#000');
 if(k=='ru')s=r(0,0,w,h,'#D52B1E')+r(0,0,w,h*2/3,'#0039A6')+r(0,0,w,h/3,'#fff');
 if(k=='jp')s=r(0,0,w,h,'#fff')+O(w/2,h/2,.3*h,'#BC002D',0);
 if(k=='pk'){ // yeşil alan 3/4; P merkezli .3h, Q merkezli 11/40h; yıldız 1/10h
  const W=1.5,gx=W/4,P=[gx+(W-gx)/2,.5],dl=Math.hypot(W-gx,1),d=[(W-gx)/dl,-1/dl],Q=[W-.65*d[0],-.65*d[1]],t=.275-.1,Z=[Q[0]+t*d[0],Q[1]+t*d[1]],m=p=>p.map(v=>v*h);
  s=r(0,0,w,h,'#fff')+r(gx*h,0,w-gx*h,h,'#01411C')+O(...m(P),.3*h,'#fff',0)+O(...m(Q),.275*h,'#01411C',0)+D(poly(ypts(...m(Z),.1*h,Math.atan2(d[1],d[0])*180/Math.PI)),'#fff',0)}
 if(k=='us'){for(let i=0;i<13;i++)s+=r(0,i*h/13,w,h/13+.3,i%2?'#fff':'#B31942');s+=r(0,0,.76*h,h*7/13,'#0A3161');for(let i=0;i<9;i++)for(let j=0;j<(i%2?5:6);j++)s+=D(poly(ypts(h*.76/12*(1+2*j+(i%2)),h*7/13/10*(i+1),.0308*h)),'#fff',0)}
 if(k=='gb'){const q=h/30,i='g'+(++u);s=`<clipPath id="${i}"><path d="M30,15h30v15zv15h-30zh-30v-15zv-15h30z"/></clipPath><g transform="scale(${q})"><rect width="60" height="30" fill="#012169"/><path d="M0,0L60,30M60,0L0,30" stroke="#fff" stroke-width="6"/><path d="M0,0L60,30M60,0L0,30" stroke="#C8102E" stroke-width="4" clip-path="url(#${i})"/><path d="M30,0V30M0,15H60" stroke="#fff" stroke-width="10"/><path d="M30,0V30M0,15H60" stroke="#C8102E" stroke-width="6"/></g>`}
 return G(x,y,1,kes(0,0,w,h,s)+R(0,0,w,h,'none',0,sw))};
const bym=(k,cx,cy,h,sw)=>by(k,cx-h*ORAN[k]/2,cy-h/2,h,sw);
// ---- harita (Natural Earth 1:50m)
const UL=JSON.parse(fs.readFileSync('/mnt/project-files/gorseller/sosyal/_harita_veri/ulke50.json')).features;
const harita=({x,y,w,h,lo0,lo1,la1,renk={},gri='#E3E4E2',deniz='#CFE6F4',yalniz})=>{const sx=w/(lo1-lo0),sy=sx/Math.cos(39*Math.PI/180),X=a=>x+(a-lo0)*sx,Y=b=>y+(la1-b)*sy;let a='',b='';
 for(const f of UL){const g=f.geometry,ps=g.type=='Polygon'?[g.coordinates]:g.coordinates,k=f.properties.ADM0_A3;let d='';
  for(const p of ps){const q=p[0];if(!q.some(c=>c[0]>lo0-1&&c[0]<lo1+1&&c[1]<la1+1&&c[1]>la1-h/sy-1))continue;for(const r of p)d+='M'+r.map(c=>X(c[0]).toFixed(1)+','+Y(c[1]).toFixed(1)).join('L')+'Z'}
  if(d){const t=k in renk;(t?b+=D(d,renk[k],3.2):a+=D(d,gri,1.6,'#9AA0A3'))}}
 return{X,Y,S:kes(x,y,w,h,R(x,y,w,h,deniz,0,0)+a+b)+R(x,y,w,h,'none',6,4)}};
const hal=(x,y,t,s=30,a='middle',c='#222')=>T(x,y,t,s,a,c).replace('<text','<text paint-order="stroke" stroke="#fff" stroke-width="6" stroke-linejoin="round"');
// harfsiz pusula: kırmızı uç kuzey
const pusula=(x,y,r)=>G(x,y,r/50,O(0,0,50,'#fff',3.5)+[0,90,180,270].map(a=>rot(a,ln('M0,-46V-38',3))).join('')+D('M0,-36L11,0H-11Z',C.kir,2.5)+D('M0,36L11,0H-11Z','#fff',2.5)+O(0,0,3.5,K,0));
// ---- simgeler (~100 birim)
const I={
yuzen:(c=C.kir)=>O(26,-14,13,C.ten,3)+D('M13,-18C12,-36 40,-36 39,-18Z',c,3)+ln('M-34,10L6,-4',19)+ln('M-34,10L6,-4',13,C.ten)+ln('M4,-6L-8,-30L16,-38',13)+ln('M4,-6L-8,-30L16,-38',7.5,C.ten)+D('M-36,17L-22,11L-18,0L-32,4Z',c,2.5)+O(31,-13,2.2,'#222',0)+ln('M-50,20q8,-10 17,0t17,0t17,0t17,0t17,0t17,0M-50,36q8,-10 17,0t17,0t17,0t17,0t17,0t17,0',5,C.mav),
gitar:()=>rot(38,R(-5,-62,10,58,C.kes,1,2.5)+D('M-9,-80H9L7,-60H-7Z','#5a3a20',2.5)+[-75,-67].map(y=>O(-11,y,3,'#ddd',1.5)+O(11,y,3,'#ddd',1.5)).join('')+D('M0,52C-32,52 -36,22 -22,10C-14,2 -24,-20 0,-20C24,-20 14,2 22,10C36,22 32,52 0,52Z',C.tur,3.5)+O(0,8,10,'#3b2a20',2.5)+R(-12,30,24,6,'#3b2a20',1,1.5)+ln('M-2.5,-60V32M2.5,-60V32',1.5,'#fff'),0,6),
piyano:()=>D('M-46,-40H46V-6H-46Z',C.kes,3.5)+R(-52,-48,104,10,C.kah,2,3)+R(-20,-34,40,22,'#fff',2,2.5)+ln('M-12,-28H12M-12,-20H12',2.5,'#888')+R(-52,-6,104,24,'#fff',2,3.5)+[1,2,3,4,5,6,7].map(i=>ln(`M${-52+i*13},-6V18`,2)).join('')+[1,2,4,5,6].map(i=>R(-56+i*13,-6,8,13,'#222',0,1)).join('')+D('M-52,18H52V26H-52Z',C.kah,3)+R(-46,26,10,24,C.kes,1,3)+R(36,26,10,24,C.kes,1,3),
kanat:()=>[1,-1].map(k=>`<g transform="scale(${k},1)">`+D('M4,12C8,-20 22,-42 54,-42C52,-32 50,-28 46,-24C50,-22 48,-14 42,-10C46,-6 40,2 34,4C36,10 24,18 4,24Z','#fff',3.5)+ln('M14,0Q22,-22 46,-24M16,8Q26,-8 42,-10M16,15Q24,6 34,4',2.5)+'</g>').join(''),
ucurtma:(a=C.kir,b=C.sar)=>rot(20,D('M0,-52L36,-8L0,40L-36,-8Z',a,3.5)+D('M0,-52L36,-8H0ZM0,40L-36,-8H0Z',b,3)+ln('M0,40q-16,12 0,24',3)+D('M-1,52l-13,-7v14l26,-14v14Z',C.mav,2)),
bis:()=>G(0,2,1.05,S.bisiklet),kitap:()=>OG.N.kitap,foto:()=>OG.N.foto,
at:(f='#fff',w=K)=>D('M-26,46H28Q26,28 16,18C30,-4 26,-34 4,-42L0,-54L-8,-42C-20,-38 -28,-22 -36,-8C-38,2 -30,8 -22,2L-6,-4C-6,8 -20,14 -20,32Z',f,4)+R(-34,44,70,11,f,3,4)+O(-9,-22,3.6,K,0)+ln('M6,-36C18,-22 16,-4 8,8',3),
cadir:(f=C.yes,k='#3E7A35')=>D('M-52,40L0,-42L52,40Z',f,3.5)+D('M0,-42L-18,40H18Z',k,3)+D('M0,-20L0,40H18Z','#F6E7B8',2.5)+ln('M0,-42L-6,-52M0,-42L6,-52M-52,40L-62,46M52,40L62,46',3.5),
balon:(f=C.sar)=>D('M-46,-38H46Q54,-38 54,-30V12Q54,20 46,20H-8L-28,42L-24,20H-46Q-54,20 -54,12V-30Q-54,-38 -46,-38Z',f,3.5)+[-24,0,24].map(a=>O(a,-9,5.5,K,0)).join(''),
sepet:()=>D('M-56,-34H-44L-26,28H36L48,-18H-39','none',6)+D('M-39,-18H48L36,24H-27Z',pat('tugla','#fff','#8d97a3',16),3)+O(-16,42,8,'#555')+O(28,42,8,'#555'),
sepetdolu:()=>D('M4,-22V-52L12,-56L26,-52L34,-56V-22Z','#fff',2.5)+R(7,-44,24,12,C.mav,0,2)+E(-8,-36,8,24,'#D99A4E',2.5,'transform="rotate(-14 -8 -36)"')+ln('M-14,-48l8,-3M-13,-38l9,-3',2)+O(-24,-26,11,C.kir,2.5)+ln('M-24,-37l4,-8',3,'#3E7A35')+O(38,-28,9,C.tur,2.5)+I.sepet(),
gunes:(r=22)=>O(0,0,r,C.sar,3)+[0,45,90,135,180,225,270,315].map(a=>rot(a,ln(`M0,${-r*1.35}V${-r*1.8}`,5,'#D98E12'))).join(''),
ay:()=>D('M8,-34A34,34 0 1 0 34,14A27,27 0 0 1 8,-34Z',C.sar,3),
yil:(r=8)=>D(poly(ypts(0,0,r)),C.sar,1.5),
bilet:(w=40,h=56,f='#F9D77E')=>R(0,0,w,h,f,2,2.5)+D(poly(ypts(w/2,h/2,11)),C.kir,1.5),
ucak:(f='#fff')=>D('M-58,0C-50,-12 -30,-12 -20,-12H34L46,-30H58L52,-6C54,4 48,10 40,10H-40C-52,10 -58,6 -58,0Z',f,3.5)+D('M-6,-2H16L34,28H22Z',C.mav,3)+[-28,-16,-4,8,20].map(a=>O(a,-5,3,C.mav,1.2)).join('')+ln('M-50,-3L-42,-6',4),
tren:()=>D('M-54,20V-22H-8V-34H28Q52,-30 54,2V20Z',C.kir,3.5)+R(-46,-14,14,16,'#DFF1FB',2,2.5)+R(-26,-14,14,16,'#DFF1FB',2,2.5)+D('M6,-24H26Q38,-20 42,-6H6Z','#DFF1FB',2.5)+R(-54,8,108,7,C.sar,0,2)+[-38,-14,14,38].map(a=>O(a,24,9,'#555',3)).join('')+ln('M-64,36H64',4),
soru:(x=0)=>O(0,0,40,'#FCEBC4',4)+T(0,20,'?',56),
cicek:()=>G(0,-8,.95,OT.N.cicek(C.mor)),
gulen:()=>S&&OT.yuzN(C.sar,1)(0,0),uzgun:()=>OT.yuzN('#A9CFEA',-1)(0,0),
kalkan:()=>R(-60,-34,10,76,C.kah,3)+R(52,-6,10,48,C.kah,3)+R(-50,10,102,24,'#fff',3)+E(-36,4,14,9,'#fff',2.5)+D('M-30,10V-8Q-20,-18 -8,-8V10Z',C.kir,3)+ln('M-24,-10L-42,-30L-36,-48M-12,-10L6,-28L2,-48',10)+ln('M-24,-10L-42,-30L-36,-48M-12,-10L6,-28L2,-48',5.5,C.ten)+O(-18,-28,15,C.ten,3)+D('M-34,-26C-38,-52 2,-52 -2,-26C-8,-36 -26,-38 -34,-26Z',C.kes,3)+O(-23,-26,2,'#222',0)+O(-13,-26,2,'#222',0)+O(-18,-19,3.4,'#8E2F2F',1.5)+D('M-14,-2H52V28H-14Z',pat('nokta',C.mav,'#fff',14),3),
sandvic:()=>D('M-40,22L4,-26L34,22Z','#F6DDB0',3.5)+D('M-42,22H36L32,30L20,27L8,33L-6,27L-20,33L-36,28Z',C.yes,2.5)+D('M-40,32H34V42H-40Z','#E5BE80',3)+E(-3,47,56,8,'#fff',3),
ayran:()=>G(0,0,1,D('M-22,-36H22L16,46H-16Z','#fff',3.5)+D('M-21,-24H21L20,-10H-20Z','#DDEBF8',0)+R(-25,-42,50,9,C.mav,3,3)+ln('M4,-42L12,-62',5,C.kir)+ln('M-18,8Q-8,0 0,8T18,8',3.5,C.mav)),
park:()=>G(0,44,.95,OG.park(0,0)),
};
// ---- grafik: adımlı eksen
const graf=o=>{const{k,v,f,mx,ad}=o,h=o.h||400,W=o.W||900,x0=o.ek?130:96,x1=W-30,yT=100,y0=yT+h,Y=n=>y0-n*h/mx,a=(x1-x0)/k.length;let s=T((x0+x1)/2,54,ad,36)+R(x0,yT-10,x1-x0,h+10,o.z||'#F8FAFC',0,0);
 for(let n=0;n<=mx;n+=o.st)s+=D(`M${x0-8},${Y(n)}H${x1}`,'none',n?1.8:4,n?'#B0B7BE':K)+T(x0-16,Y(n)+10,n,27,'end','#222',400);
 k.forEach((t,i)=>{const w=o.bw||100;s+=R(x0+a*(i+.5)-w/2,Y(v[i]),w,v[i]*h/mx,f[i],0,3.5)+T(x0+a*(i+.5),y0+42,t,o.s||30)});
 s+=ln(`M${x0},${yT-12}V${y0}H${x1}`,4.5);if(o.ek)s+=`<text transform="translate(40,${(yT+y0)/2}) rotate(-90)" font-size="29" text-anchor="middle" font-weight="700" fill="#222">${o.ek}</text>`;return[W,y0+66,s]};
// ---- saat: r kadran; kolsuz için h=null
const saat=(x,y,r,h,m=0,o={})=>{let s=(o.dis??1?O(x,y,r+(o.k||12),o.f||C.mav,4):'')+O(x,y,r,o.z||'#fff',3.5);const tr=o.t||.235,p=(a,l)=>[x+l*Math.sin(a*Math.PI/180),y-l*Math.cos(a*Math.PI/180)];
 for(let i=0;i<60;i++){if(i%5&&r<90)continue;const a=p(i*6,r*(i%5?.95:.92)),b=p(i*6,r*.985);s+=ln(`M${a}L${b}`,i%5?1.5:3.5)}for(let i=1;i<=12;i++){const c=p(i*30,r*.76);s+=T(c[0],c[1]+r*tr*.36,i,r*tr)}
 if(h!=null){const a=p(h%12*30+m/2,r*.4),b=p(m*6,r*.6);s+=ln(`M${x},${y}L${b}`,r*.045,o.uz||C.kir)+ln(`M${x},${y}L${a}`,r*.085,'#222')}return s+O(x,y,r*.06,'#222',0)};
const mantar=(w,h)=>R(8,8,w-16,h-16,C.kah,10,4)+R(28,28,w-56,h-56,pat('nokta','#E3C08C','#CFA466',26),4,2.5);
module.exports={...OG,OT,gen,sar,blok,tik,car,igne,kes,rot,by,bym,ORAN,harita,hal,pusula,I,graf,saat,mantar};
