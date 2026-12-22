const o_=require('/home/user/site-sorulari/ilkokul_havuz/_betikler/cizim/t4f/obj.js');
const {chromium}=require('/opt/node-tools/node_modules/playwright');const fs=require('fs');
const {R,O,E,D,G,T,ln,C,rot}=o_;const K='#3a3a3a';
const TEN='#F6CFA8',TENK='#E9B68B';
const ton=(c,k=.84)=>(c.length==4&&(c='#'+c[1]+c[1]+c[2]+c[2]+c[3]+c[3]),'#'+[1,3,5].map(i=>Math.max(0,Math.min(255,Math.round((k>1?255-(255-parseInt(c.substr(i,2),16))/k:parseInt(c.substr(i,2),16)*k)))).toString(16).padStart(2,'0')).join(''));
let cid=0;
// iki tonlu biçim: yol, renk, gölge kayması
const D2=(d,c,dx=-7,dy=-5,sw=2.6,k=.84)=>{const i='k'+(++cid);return `<clipPath id="${i}"><path d="${d}"/></clipPath><g clip-path="url(#${i})"><path d="${d}" fill="${ton(c,k)}"/><path d="${d}" fill="${c}" transform="translate(${dx},${dy})"/></g>`+D(d,'none',sw)};
const kirp=(d,ic)=>{const i='k'+(++cid);return `<clipPath id="${i}"><path d="${d}"/></clipPath><g clip-path="url(#${i})">${ic}</g>`};
const el=(x,y,a,b)=>`M${x-a},${y}A${a},${b} 0 1 1 ${x+a},${y}A${a},${b} 0 1 1 ${x-a},${y}Z`;
const dk=(x,y,w,h)=>`M${x},${y}h${w}v${h}h${-w}Z`;
const E2=(x,y,a,b,c,dx,dy,sw)=>D2(el(x,y,a,b),c,dx,dy,sw);
const R2=(x,y,w,h,c,dx,dy,sw)=>D2(dk(x,y,w,h),c,dx,dy,sw);
const F=(s)=>`<g transform="scale(-1,1)">${s}</g>`;
const X=(x,y,s,c,a=0)=>`<g transform="translate(${x},${y}) rotate(${a}) scale(${Array.isArray(s)?s.join(','):s})">${c}</g>`;
// uzuv: kalın çizgi, konturlu
const uz=(p,w,c)=>ln(p,w+5,K)+ln(p,w,c);
// --- KAFA merkez 0,0; çene y=36
function kafa(o={}){const h=o.sac||'#5A3A26',s=o.stil||'kisa',[bx,by]=o.bak||[0,0],y=o.yuz||'mutlu',hk=ton(h,.78);let a='',b='';
 if(s=='kuyruk')a+=D2('M20,-24C50,-40 66,-14 58,14C56,32 46,42 42,44C44,28 34,4 20,-8Z',h,-6,-4);
 if(s=='uzun')a+=D2('M-37,-10C-42,-52 42,-52 37,-10C38,18 44,34 42,52C20,58 -20,58 -42,52C-44,34 -38,18 -37,-10Z',h);
 if(s=='kut')a+=D2('M-37,-10C-42,-54 42,-54 37,-10C38,8 42,20 41,30C24,38 -24,38 -41,30C-42,20 -38,8 -37,-10Z',h);
 if(s=='topuz')a+=D2(el(0,-46,15,14),h);
 if(s=='orgu')a+=[-1,1].map(k=>[8,22,36].map(q=>E(k*40,q,9,10,h,2.4)).join('')+O(k*40,48,5,C.kir,2)).join('');
 if(o.arka){ // arkadan
  b+=E(-34,4,6,9,TEN,2.4)+E(34,4,6,9,TEN,2.4);
  b+=D2(s=='kut'?'M-37,-8C-42,-54 42,-54 37,-8C40,8 42,20 40,30C24,38 -24,38 -40,30C-42,20 -40,8 -37,-8Z':s=='uzun'?'M-37,-8C-42,-54 42,-54 37,-8C40,20 46,40 42,56C20,64 -20,64 -42,56C-46,40 -40,20 -37,-8Z':'M-35,-2C-42,-52 42,-52 35,-2C34,16 26,30 12,32Q0,36 -12,32C-26,30 -34,16 -35,-2Z',h)+D(s=='kisa'?'M-14,-34Q-20,-20 -16,-8M4,-38Q12,-24 8,-10M-4,18Q0,24 6,18':'M-16,-34Q-24,-6 -20,20M0,-40Q2,-10 0,24M16,-34Q24,-6 20,20','none',2,hk);
  if(s=='kuyruk')b+=D2('M-7,-22C-20,0 -16,34 0,48C16,34 20,0 7,-22Z',h)+R(-9,-27,18,8,o.toka||C.kir,3,2.2);
  return a+b+(o.sapka||'')}
 b+=E(-34+bx*.15,4,6,9,TEN,2.4)+E(34+bx*.15,4,6,9,TEN,2.4);
 b+=D('M-34,-4C-36,-44 36,-44 34,-4C34,22 18,36 0,36C-18,36 -34,22 -34,-4Z',TEN,2.6);
 b+=E(-20+bx,14+by,6,4,'#F0A890',0)+E(20+bx,14+by,6,4,'#F0A890',0);
 const gx=13,gy=2+by;
 if(y=='uyku'||y=='gulus')b+=D(y=='uyku'?`M${-gx-6+bx},${gy}q6,5 12,0M${gx-6+bx},${gy}q6,5 12,0`:`M${-gx-6+bx},${gy+2}q6,-7 12,0M${gx-6+bx},${gy+2}q6,-7 12,0`,'none',2.6);
 else if(y=='aci')b+=D(`M${-gx-7+bx},${gy-4}l11,5l-11,4M${gx+7+bx},${gy-4}l-11,5l11,4`,'none',2.6);
 else b+=[-1,1].map(k=>E(k*gx+bx,gy,y=='saskin'?5.6:4.6,y=='saskin'?7:6,y=='saskin'?'#fff':'#2a2a2a',y=='saskin'?2:0)+(y=='saskin'?O(k*gx+bx,gy,3,'#2a2a2a',0):O(k*gx+bx+1.4,gy-2,1.5,'#fff',0))).join('');
 const ky=gy-13-(y=='saskin'?4:0);
 b+=y=='uzgun'||y=='aci'||y=='kaygi'?D(`M${-gx-7+bx},${ky+3}q6,-6 13,-5M${gx+7+bx},${ky+3}q-6,-6 -13,-5`,'none',2.4,hk):D(`M${-gx-6+bx},${ky+2}q6,-4 12,-1M${gx+6+bx},${ky+2}q-6,-4 -12,-1`,'none',2.4,hk);
 b+=D(`M${bx*1.2-1},${8+by}q${bx<0?-4:4},4 0,5`,'none',2,'#C98A5E');
 b+={mutlu:D(`M${-9+bx},${18+by}Q${bx},${28+by} ${9+bx},${18+by}`,'none',2.6),gulus:D(`M${-10+bx},${17+by}Q${bx},${34+by} ${10+bx},${17+by}Z`,'#B8433E',2.2),saskin:E(bx,23+by,4.5,6,'#B8433E',2.2),kaygi:D(`M${-7+bx},${23+by}Q${bx},${17+by} ${7+bx},${23+by}`,'none',2.6),uzgun:D(`M${-8+bx},${25+by}Q${bx},${17+by} ${8+bx},${25+by}`,'none',2.6),aci:D(`M${-8+bx},${22+by}q4,-5 8,0t8,0`,'none',2.6),konus:E(bx,22+by,7,5.5,'#B8433E',2.2),uyku:D(`M${-6+bx},${20+by}Q${bx},${25+by} ${6+bx},${20+by}`,'none',2.4)}[y]||'';
 if(o.biyik)b+=D(`M${bx},${15+by}C-8,9 -18,14 -22,22C-12,24 -4,22 ${bx},${19+by}C4,22 12,24 22,22C18,14 8,9 ${bx},${15+by}Z`,h,2);
 // saç önü
 if(s=='kel')b+=D('M-35,6C-40,-10 -36,-22 -28,-26Q-32,-10 -29,2ZM35,6C40,-10 36,-22 28,-26Q32,-10 29,2Z',h,2.4);
 else if(s=='yandan')b+=D2('M-36,2C-44,-54 42,-56 36,0C34,-12 28,-20 18,-24C4,-18 -14,-18 -24,-24C-30,-18 -34,-10 -36,2Z',h,-5,-3);
 else if(s=='kisa'||s=='erkek')b+=D2('M-36,2C-46,-38 -26,-50 -8,-48C2,-54 14,-52 18,-47C38,-44 42,-20 36,2C34,-8 32,-14 26,-20L18,-14L12,-22L2,-14L-6,-22L-16,-14L-24,-20C-30,-14 -34,-8 -36,2Z',h,-5,-3);
 else b+=D2('M-37,4C-46,-54 46,-54 37,4C35,-8 30,-16 24,-20C10,-14 -10,-14 -24,-20C-30,-14 -35,-8 -37,4Z',h,-5,-3);
 if(s=='kuyruk')b+=R(20,-30,9,12,o.toka||C.kir,3,2.2);
 if(o.gozluk)b+=O(-13+bx,gy,10,'none',2.2)+O(13+bx,gy,10,'none',2.2)+ln(`M${-3+bx},${gy}h6`,2.2);
 if(o.tac)b+=o.tac;
 return a+b+(o.sapka||'')}
// ayakkabı (uç yönü k)
const ayk=(x,y,k,c,a=0)=>`<g transform="translate(${x},${y}) rotate(${a}) scale(${k},1)">`+D('M-10,-13H7Q9,-7 20,-5Q25,-2 24,5H-11Z',c,2.5)+D('M-11,5H24V8H-11Z','#fff',2)+'</g>';
// ÇOCUK: taban 0,0; boy ~300. o.kol=[[dirsek],[el]]x2 (sol ekran, sağ ekran), o.bacak=[[diz],[ayak]]x2
function cocuk(x,y,s,o={}){
 const u=o.ust||C.mav,al=o.alt||'#4A5F86',uk=ton(u,.84),uzun=o.uzun!==undefined?o.uzun:false;
 const eg=(o.egil||0)*Math.PI/180;const tr=([a,b])=>{if(!eg)return[a,b];const c=Math.cos(-eg),q=Math.sin(-eg),b1=b+112;return[a*c-b1*q,a*q+b1*c-112]};const kl=(o.kol||[[[-38,-168],[-40,-128]],[[38,-168],[40,-128]]]).map(k=>k.map(tr));const bc=o.bacak||[[[-14,-62],[-15,-10]],[[14,-62],[15,-10]]];
 const w=0,ex=[-26,26],ay=o.ayak||C.kir,yn=o.ayn||[-1,1];let L=[],S='';
 const bacak=i=>{const[d,f]=bc[i],kx=i?12:-12,p0=[kx,-112];const yol=`M${p0}Q${d} ${f}`;const orta=[d[0]*.5+p0[0]*.25+f[0]*.25,d[1]*.5+p0[1]*.25+f[1]*.25];
  const pc=o.elbise||o.sort?TEN:al;const f1=[f[0]-(f[0]-d[0])*.12,f[1]-(f[1]-d[1])*.12];let r=uz(`M${p0}L${d}L${f1}`,o.pw||17,pc);
  if(o.sort)r+=ln(`M${p0}L${p0[0]+(d[0]-p0[0])*.86},${p0[1]+(d[1]-p0[1])*.86}`,28,K)+ln(`M${p0}L${p0[0]+(d[0]-p0[0])*.86},${p0[1]+(d[1]-p0[1])*.86}`,23,al);
  if(o.cizme)r+=ln(`M${f[0]+(d[0]-f[0])*.55},${f[1]+(d[1]-f[1])*.55}L${f}`,25,K)+ln(`M${f[0]+(d[0]-f[0])*.55},${f[1]+(d[1]-f[1])*.55}L${f}`,20,o.cizme);
  if(o.corap)r+=ln(`M${f[0]+(d[0]-f[0])*.4},${f[1]+(d[1]-f[1])*.4}L${f}`,21,K)+ln(`M${f[0]+(d[0]-f[0])*.4},${f[1]+(d[1]-f[1])*.4}L${f}`,16,(Array.isArray(o.corap)?o.corap[i]:o.corap)||TEN);
  const an=o.aya?.[i]||0;const ac=Array.isArray(ay)?ay[i]:ay;r+=ac==='ciplak'?X(f[0],f[1],[yn[i],1],D('M-9,-9H7Q9,-4 19,-2Q24,3 21,7H-9Z',TEN,2.5)+ln('M16,3v4M12,2v4',1.6),an):ac&&ac[0]=='<'?X(f[0],f[1],[yn[i],1],ac,an):ayk(f[0],f[1],yn[i],o.cizme||ac,an);return r};
 const on2=o.kolon||[1,1];const kolc=i=>{const[d,h]=kl[i],p=[ex[i]*.86,-194],m=k=>[p[0]+(d[0]-p[0])*k,p[1]+(d[1]-p[1])*k];let r=uz(`M${p}L${d}L${h}`,14,uzun?u:TEN);
  if(uzun)r+='';else r+=ln(`M${p}L${m(.72)}`,24,K)+ln(`M${p}L${m(.72)}`,19,u);
  const ec=o.eldiven?.[i]||TEN;const a=Math.atan2(h[1]-d[1],h[0]-d[0]);const hx=h[0]+7*Math.cos(a),hy=h[1]+7*Math.sin(a);
  r+=O(hx+5*Math.cos(a-1.6*(i?1:-1)),hy+5*Math.sin(a-1.6*(i?1:-1)),5,ec,2.2)+O(hx,hy,10,ec,2.4)+O(hx+3*Math.cos(a-1.6*(i?1:-1)),hy+3*Math.sin(a-1.6*(i?1:-1)),4.4,ec,0);
  if(on2[i])r+=ln(`M${p}L${p[0]-(i?7:-7)},${p[1]+5}`,uzun?13:17,u);return r};
 const gv=o.elbise?D2('M-24,-206Q0,-212 24,-206Q32,-200 30,-186L26,-150L46,-84Q0,-72 -46,-84L-26,-150L-30,-186Q-32,-200 -24,-206Z',u,-8,-4)+D('M-26,-150Q0,-143 26,-150','none',2.4)
  :D2(o.mont?'M-26,-207Q0,-213 26,-207Q36,-200 35,-180L38,-88Q0,-80 -38,-88L-35,-180Q-36,-200 -26,-207Z':'M-25,-206Q0,-212 25,-206Q34,-200 32,-182L30,-104Q0,-97 -30,-104L-32,-182Q-34,-200 -25,-206Z',u,-8,-4);
 const kal=o.elbise||o.oturan?'':D('M-28,-122H28L27,-100H-27Z',al,2.5);
 const boyun=R(-9,-222,18,20,TEN,3,2.4)+(o.arka?'':D('M-14,-207Q0,-192 14,-207Z',TEN,2.4));
 const on=o.kolon||[1,1],bon=o.bacakon;
 const kf=X(o.kx||0,(o.ky||0)-248,o.ks||1.06,kafa(o.arka?{...o,arka:1}:o),o.egim||0);
 S+=(o.altta||'');
 if(!bon)S+=bacak(0)+bacak(1);const S0=S;S='';for(const i of[0,1])if(!on[i])S+=kolc(i);
 S+=o.arka?kal+gv+(o.sirt||'')+boyun:kal+boyun+gv+D('M-13,-207Q0,-193 13,-207L9,-214H-9Z',TEN,0)+D('M-13,-207Q0,-193 13,-207','none',2.4);
 S+=o.govde||'';
 S+=o.onkafa?'':kf;S+=o.arada||'';
 for(const i of[0,1])if(on[i])S+=kolc(i);
 S+=(o.onkafa?kf:'');if(eg)S=`<g transform="rotate(${o.egil} 0 -112)">${S}</g>`;S=S0+S+(bon?bacak(0)+bacak(1):'')+(o.onde||'');
 return X(x,y,Array.isArray(s)?s:s,S)}
// ---- arka plan
const P={};
P.zemin=(w,h,c)=>`<rect width="${w}" height="${h}" fill="${c}"/>`;
P.gok=(w,h,c='#CDE9F7')=>P.zemin(w,h,c);
P.gunes=(x,y,r=34)=>[...Array(12)].map((_,i)=>{const a=i*Math.PI/6;return ln(`M${x+(r+9)*Math.cos(a)},${y+(r+9)*Math.sin(a)}L${x+(r+(i%2?18:25))*Math.cos(a)},${y+(r+(i%2?18:25))*Math.sin(a)}`,4.5,'#E8A92E')}).join('')+E2(x,y,r,r,'#F9D24E',-5,-5,2.6);
P.bulut=(x,y,s=1,c='#ffffff')=>X(x,y,s,D2('M-52,20C-74,20 -76,-10 -52,-12C-52,-36 -20,-42 -10,-24C2,-44 38,-38 38,-14C64,-16 70,20 44,20Z',c,-3,-6,2.4,.9));
P.tepe=(w,y,c='#A9D18E',h=70,b=0)=>D(`M-10,${y+30}V${y-h*.2+b}C${w*.12},${y-h} ${w*.28},${y-h*1.1} ${w*.42},${y-h*.25}C${w*.55},${y-h*.95} ${w*.78},${y-h*1.2} ${w+10},${y-h*.35-b}V${y+30}Z`,c,2.4);
P.cim=(w,h,y,c='#9CCB73',ot=1,tohum=3)=>{let s=D(`M-10,${y}Q${w*.3},${y-9} ${w*.55},${y}T${w+10},${y-2}V${h+10}H-10Z`,c,2.4);if(ot){let r=tohum*7919%9973;const rn=()=>(r=(r*7919+17)%9973)/9973;const n=Math.round((h-y)*w/9000);for(let i=0;i<n;i++){const q=y+16+rn()*(h-y-24),k=.6+(q-y)/(h-y)*.6;s+=X(rn()*w,q,k,D('M-7,0Q-8,-8 -11,-11M0,0Q0,-9 1,-14M7,0Q8,-7 12,-10','none',2.4,ton(c,.74)))}}return s};
P.agac=(x,y,s=1,c='#7DB85C',g='#9A6B42')=>X(x,y,s,D2('M-13,0C-8,-30 -8,-60 -12,-96L-34,-122L-28,-126L-6,-108L-4,-140H6L7,-108L26,-128L32,-124L12,-94C8,-60 9,-30 16,0Q8,4 0,0Q-6,5 -13,0Z',g,-4,0)+D2('M-20,-108C-52,-100 -74,-124 -62,-146C-84,-162 -70,-196 -44,-194C-40,-222 -2,-232 14,-212C40,-224 66,-204 60,-180C84,-168 78,-134 56,-130C48,-106 16,-102 4,-112C-4,-104 -12,-104 -20,-108Z',c,-8,-9)+D('M-40,-160q10,-10 20,-2M4,-186q10,-9 20,0M20,-146q9,-8 18,1M-14,-132q9,-7 18,1','none',2.3,ton(c,.68)));
P.cam=(x,y,s=1,c='#4E9A5B')=>X(x,y,s,D2('M-9,0V-44H9V0Z','#8A5B36',-3,0)+D2('M0,-196L30,-142L18,-144L44,-98L28,-101L60,-46L70,-22C30,-34 -30,-34 -70,-22L-60,-46L-28,-101L-44,-98L-18,-144L-30,-142Z',c,-9,-3)+D('M-16,-120q8,7 16,3M8,-80q12,8 22,2M-38,-56q12,9 24,3','none',2.2,ton(c,.68)));
P.cali=(x,y,s=1,c='#8CC168')=>X(x,y,s,D2('M-60,0C-76,-16 -62,-38 -44,-34C-40,-58 -10,-60 -2,-44C10,-62 42,-54 42,-34C64,-36 72,-12 58,0Z',c,-6,-7)+D('M-30,-18q7,-7 14,0M12,-26q7,-7 14,0','none',2.2,ton(c,.68)));
P.cicek=(x,y,s=1,c='#E0605A')=>X(x,y,s,ln('M0,0Q3,-18 0,-34',4,'#5B9A47')+D('M1,-8Q14,-20 18,-14Q14,-4 1,-6Z','#7DB85C',2)+[0,72,144,216,288].map(a=>`<ellipse cx="0" cy="-10" rx="6.5" ry="9" fill="${c}" stroke="${K}" stroke-width="2" transform="translate(0,-38) rotate(${a})"/>`).join('')+O(0,-38,5.5,'#F9D24E',2));
P.tas=(x,y,s=1,c='#B4B8BB')=>X(x,y,s,D2('M-46,0C-54,-22 -34,-44 -10,-44C14,-50 44,-30 46,0Z',c,-7,-8)+ln('M-24,-28q8,-7 18,-7M12,-14l8,6',2.2,ton(c,.7)));
P.parke=(w,h,y,c='#E2B988')=>{let s=`<rect y="${y}" width="${w}" height="${h-y}" fill="${c}"/>`+ln(`M0,${y}H${w}`,2.6);const n=Math.round((h-y)/42);for(let i=1;i<=n;i++){const q=y+(h-y)*Math.pow(i/n,1.3);if(i<n)s+=ln(`M0,${q}H${w}`,2,ton(c,.82));const q0=y+(h-y)*Math.pow((i-1)/n,1.3);for(let k=(i%2?90:200);k<w;k+=240)s+=ln(`M${k},${q0}V${q}`,2,ton(c,.82))}return s};
P.duvar=(w,y,c='#FBEBCB')=>`<rect width="${w}" height="${y}" fill="${c}"/>`+R(-5,y-16,w+10,16,'#fff',0,2.4);
P.pencere=(x,y,w,h,ic='',per='#E88E7D')=>R(x-9,y-9,w+18,h+18,'#fff',3,2.6)+kirp(dk(x,y,w,h),`<rect x="${x}" y="${y}" width="${w}" height="${h}" fill="#CDE9F7"/>`+ic)+R(x,y,w,h,'none',0,2.4)+ln(`M${x+w/2},${y}V${y+h}`,6,K)+ln(`M${x+w/2},${y}V${y+h}`,3,'#fff')+(per?[-1,1].map(k=>X(k<0?x-16:x+w+16,y-20,[k<0?1:-1,1],D2(`M0,0H${w*.36}Q${w*.3},${h*.5} ${w*.08},${h*.66}Q${w*.12},${h*.9} ${w*.14},${h+34}H-8Z`,per,-6,0)+ln(`M14,4Q18,${h*.4} 6,${h*.64}`,2,ton(per,.75)))).join('')+R(x-34,y-28,w+68,10,'#9A6B42',5,2.4):'');
P.kum=(w,h,y,c='#F6DFA6')=>{let s=D(`M-10,${y}Q${w*.35},${y-12} ${w*.6},${y+2}T${w+10},${y}V${h+10}H-10Z`,c,2.4),r=11;for(let i=0;i<46;i++){r=(r*7919+17)%9973;const a=r/9973*w;r=(r*7919+17)%9973;s+=O(a,y+14+r/9973*(h-y-18),1.8,ton(c,.78),0)}return s};
P.deniz=(w,y0,y1,c='#7FC4E6')=>{let s=`<rect y="${y0}" width="${w}" height="${y1-y0}" fill="${c}"/>`+ln(`M0,${y0}H${w}`,2.4);for(let j=0,q=y0+18;q<y1-6;q+=22,j++)for(let k=(j%2)*90+30;k<w;k+=190)s+=ln(`M${k},${q}q10,-8 20,0t20,0`,2.6,'#fff');return s};
P.ev=(x,y,w,h,duv='#FBE3B4',cat='#D9614C',o={})=>{let s=R2(x-w/2,y-h,w,h,duv,-8,0)+D2(`M${x-w/2-14},${y-h}L${x-w*.3},${y-h-w*.36}H${x+w*.3}L${x+w/2+14},${y-h}Z`,cat,-7,-6);for(let i=1;i<4;i++){const e=(w*.2+14)*i/4;s+=ln(`M${x-w/2-10+e},${y-h-w*.09*i}H${x+w/2+10-e}`,2,ton(cat,.72))}const pw=o.pw||w*.2,ph=pw*1.15;const pen=(a)=>R(a-pw/2,y-h*.74,pw,ph,'#CDE9F7',2,2.5)+ln(`M${a},${y-h*.74}v${ph}M${a-pw/2},${y-h*.74+ph/2}h${pw}`,2.2)+R(a-pw/2-5,y-h*.74+ph,pw+10,6,'#fff',1,2.2);s+=(o.tek?pen(x+w*.24):pen(x-w*.29)+pen(x+w*.29));const kx=o.tek?x-w*.2:x;s+=D2(`M${kx-w*.1},${y}V${y-h*.5}Q${kx},${y-h*.6} ${kx+w*.1},${y-h*.5}V${y}Z`,o.kapi||'#9A6B42',-5,0)+O(kx+w*.06,y-h*.25,3,'#F9D24E',1.6);return s};
P.cit=(x0,x1,y,h=60,c='#D7A46B',ad=34)=>{let s=R(x0,y-h*.76,x1-x0,9,ton(c,.86),0,2.3)+R(x0,y-h*.34,x1-x0,9,ton(c,.86),0,2.3);for(let x=x0+6;x<x1-12;x+=ad)s+=D(`M${x},${y}V${y-h+9}L${x+9},${y-h}L${x+18},${y-h+9}V${y}Z`,c,2.4);return s};
P.masa=(x,y,w,h=26,c='#C98F52',bacak=120)=>R(x+22,y+h-4,20,bacak,ton(c,.84),2,2.5)+R(x+w-42,y+h-4,20,bacak,ton(c,.84),2,2.5)+R2(x,y,w,h,c,0,-8);
// panel düzeni: [svg...] ; etiketler
function panel(pp,et,o={}){const n=pp.length,W=900,g=o.g||18,pw=(W-20-g*(n-1))/n,ph=o.h||(n>3?250:380),y0=12;let s=P.zemin(W,ph+90,'#fff');pp.forEach((f,i)=>{const x=10+i*(pw+g);s+=X(x,y0,1,kirp(`M10,0H${pw-10}Q${pw},0 ${pw},10V${ph-10}Q${pw},${ph} ${pw-10},${ph}H10Q0,${ph} 0,${ph-10}V10Q0,0 10,0Z`,f(pw,ph))+R(0,0,pw,ph,'none',10,3.2));if(et)s+=T(x+pw/2,y0+ph+46,et[i],et[i].length>9||n>3?30:34)});return [W,y0+ph+(et?66:12),s]}
const say=(k,n=3)=>[...Array(n)].map((_,i)=>`${i+1}. ${k}`);
async function bas(is){const sec=process.argv[2];const b=await chromium.launch();const pg=await b.newPage({viewport:{width:1000,height:1000},deviceScaleFactor:2});
 for(const[ad,f]of Object.entries(is)){if(sec&&sec!='hep'&&!sec.split(',').some(q=>ad.includes(q)))continue;const[w,h,s]=f();if(/undefined|NaN/.test(s))console.log('UYARI',ad,s.match(/.{40}(undefined|NaN).{20}/)[0]);
 await pg.setContent(`<style>*{margin:0}body{background:#fff}svg{display:block;font-family:'DejaVu Sans'}</style><svg xmlns="http://www.w3.org/2000/svg" width="${w}" height="${h}" viewBox="0 0 ${w} ${h}">${s}</svg>`);
 await (await pg.$('svg')).screenshot({path:`${__dirname}/${ad[0]=='_'?'':'png/'}${ad}.png`})}await b.close()}
module.exports={...o_,K,TEN,TENK,ton,D2,E2,R2,kirp,el,dk,FL:F,X,uz,kafa,ayk,cocuk,P,panel,say,bas,ob:o_};
