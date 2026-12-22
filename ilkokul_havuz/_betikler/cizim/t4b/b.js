const L=require('./lib.js'),OG=require('./og.js'),OT=require('./ortak.js');const fs=require('fs');
const{K,C,st,pat,R,O,E,D,G,T,poly,ypts,yildiz,yuz,kafa,S:SS,agac,ev}=L;const ln=OG.ln,N={...OT.N,...OG.N};
const FD=__dirname+'/font/';let css='';
const ff=(n,dir,pre,w,s='normal',dw=w)=>{for(const e of['latin','latin-ext']){const f=`${FD}${dir}/package/files/${pre}-${e}-${w}-${s}.woff2`;if(!fs.existsSync(f))continue;
 css+=`@font-face{font-family:${n};font-weight:${dw};font-style:${s};src:url(data:font/woff2;base64,${fs.readFileSync(f).toString('base64')});unicode-range:${!fs.existsSync(f.replace('latin-ext','latin').replace('-latin-','-latin-ext-'))?'U+0000-FFFF':e=='latin-ext'?'U+0100-0130,U+0132-02BA,U+1E00-1EFF':'U+0000-00FF,U+0131,U+2000-206F,U+2190-2193'}}`}};
const nu='x_fontsource-nunito-5.3.1';for(const w of[300,400,700,800,900])for(const s of['normal','italic'])ff('N',nu,'nunito',w,s);
ff('EL','pw_hr','playwrite-hr',400);ff('SUS','x_fontsource-great-vibes-5.3.1','great-vibes',400);ff('DAN','x_fontsource-dancing-script-5.3.1','dancing-script',700,'normal','400 700');
ff('DAK','x_fontsource-courier-prime-5.3.1','courier-prime',400);ff('DAK','x_fontsource-courier-prime-5.3.1','courier-prime',700);
// html yardımcıları
const B=(s,...c)=>`<div style="${s}">${c.join('')}</div>`;
const S=(w,h,c,vb,s='')=>`<svg width="${w}" height="${h}" viewBox="${vb||`0 0 ${w} ${h}`}" style="${s}">${c}</svg>`;
const ic=(c,w=120,s='',b=60)=>S(w,w,c,`${-b} ${-b} ${2*b} ${2*b}`,s);
const abs=(p,c)=>`<div style="position:absolute;${p}">${c}</div>`;
const nb=(n,f=C.sar,r=46,s='')=>`<span style="display:inline-block;flex:none;width:${r}px;height:${r}px;line-height:${r-6}px;border-radius:50%;border:3px solid ${K};background:${f};text-align:center;font:800 ${r*.6}px/${r-7}px N;color:#111;${s}">${n}</span>`;
const kr=(f='#fff',r=16,p='26px 34px')=>`background:${f};border:3px solid ${K};border-radius:${r}px;padding:${p};position:relative;`;
const sat='display:flex;align-items:center;';
const X={};
const ekle=(kod,o)=>{X[kod]={...(X[kod]||{}),...o}};
async function bas(){const {chromium}=require('/opt/node-tools/node_modules/playwright');const b=await chromium.launch(),p=await b.newPage({viewport:{width:1100,height:1200},deviceScaleFactor:2});const sec=process.argv[2];
 for(const kod in X){fs.mkdirSync('/tmp/w/ciz/'+kod,{recursive:true});for(const ad in X[kod]){if(sec&&!`${kod}_${ad}`.includes(sec))continue;let h=X[kod][ad],w=900;if(Array.isArray(h))[w,h]=h;
  await p.setContent(`<style>${css}*{margin:0;box-sizing:border-box}body{background:#fff;font-family:N,'DejaVu Sans';color:#222;font-weight:400}svg{overflow:visible;font-family:N,'DejaVu Sans';flex:none;display:block}b{font-weight:800}</style><svg width="0" height="0" style="position:absolute"><defs>${L.defsAl()}</defs></svg><div id="k" style="width:${w}px;padding:20px;background:#fff;position:relative;overflow:hidden">${h}</div>`);
  await p.evaluate(()=>document.fonts.ready);
  const t=await p.evaluate(()=>{const o=[];for(const e of document.querySelectorAll('#k,#k div')){if(e.scrollWidth>e.clientWidth+7&&!e.querySelector('svg'))o.push(e.textContent.slice(0,30)+' '+e.scrollWidth+'>'+e.clientWidth)}return o});if(t.length)console.log(kod,ad,'TAŞMA',t);
  await (await p.$('#k')).screenshot({path:`/tmp/w/ciz/${kod}/${kod}_${ad}_y.png`})}}
 await b.close()}
// ---- tam boy çocuk: baş merkezi 0,0; ayak tabanı y=250
const kalin=(d,w,f)=>ln(d,w+6)+ln(d,w,f);
const kisi=(o,q={})=>{const[a,b]=kafa(o),g=o.giysi,p=o.pant||'#4A5F86';
 const kol=q.kol||['M-34,80Q-50,110 -46,140','M34,80Q50,110 46,140'],el=q.el||[[-46,148],[46,148]];
 return a+(q.arka||'')+(q.bacak||(kalin('M-16,150V228',22,p)+kalin('M16,150V228',22,p)+E(-20,240,20,10,o.ayak||C.kir)+E(20,240,20,10,o.ayak||C.kir)))+(q.kolust?'':kol.map(d=>kalin(d,18,g)).join('')+el.map(e=>O(e[0],e[1],11,C.ten)).join(''))
 +D('M-38,160V86Q-38,58 -14,56H14Q38,58 38,86V160Z',g)+(q.on||'')+b+(q.kolust?kol.map(d=>kalin(d,18,g)).join('')+el.map(e=>O(e[0],e[1],11,C.ten)).join(''):'')};
const cta=f=>R(-52,62,104,92,f,18);const aski=f=>ln('M-24,60V120M24,60V120',11)+ln('M-24,60V120M24,60V120',6,f);
// ---- süsler (~100 birim, merkez 0,0)
const Z={
topac:(a=C.kir,b=C.sar)=>D('M-6,-34H6V-52H-6Z',C.kah)+D('M-44,-20Q0,-46 44,-20Q34,18 0,48Q-34,18 -44,-20Z',a)+D('M-44,-20Q0,2 44,-20L36,0Q0,20 -36,0Z',b)+D('M-5,46L0,60L5,46Z','#777'),
mik:(f=C.kir)=>ln('M-26,-14V0Q-26,26 0,26Q26,26 26,0V-14',5,'#555')+R(-16,-52,32,62,f,16)+ln('M-14,-34H14M-14,-20H14M-14,-6H14',3)+ln('M0,26V48M-20,50H20',7,'#555'),
hop:()=>D('M-46,-14H-18L34,-46V46L-18,14H-46Z','#9FB0B8')+E(34,0,10,46,'#DDE5E9')+D('M-34,14V40H-20V14Z','#6B7780')+ln('M54,-20Q66,0 54,20M68,-34Q90,0 68,34',5),
uc:(a=C.kir,b=C.sar)=>'<g transform="rotate(20)">'+D('M0,-52L36,-8L0,40L-36,-8Z',a,3.5)+D('M0,-52L36,-8H0ZM0,40L-36,-8H0Z',b,3)+ln('M0,40q-18,14 0,28t0,28',3)+D('M0,62l-13,-7v14l26,-14v14Z',C.mav,2)+D('M2,90l-13,-7v14l26,-14v14Z',C.yes,2)+'</g>',
tren:()=>D('M-54,20V-22H-8V-34H28Q52,-30 54,2V20Z',C.kir,3.5)+R(-46,-14,14,16,'#DFF1FB',2,2.5)+R(-26,-14,14,16,'#DFF1FB',2,2.5)+D('M6,-24H26Q38,-20 42,-6H6Z','#DFF1FB',2.5)+R(-54,8,108,7,C.sar,0,2)+[-38,-14,14,38].map(a=>O(a,24,9,'#555',3)).join('')+ln('M-66,35H66',4),
lok:()=>ln('M-90,46H90M-70,46v10M-40,46v10M-10,46v10M20,46v10M50,46v10M80,46v10',5,'#6B5A45')+D('M-60,20V-44H-12V-10H46Q58,-10 58,6V20Z',C.mav,3.5)+R(-68,-54,64,12,C.kir,3)+R(-48,-34,24,20,'#DFF1FB',2)+D('M26,-10V-34H20V-44H46V-34H40V-10Z','#555')+D('M58,20L74,38H50Z','#555')+R(-62,18,122,9,C.sar,0,2.5)+O(-38,32,14,'#555')+O(-38,32,5,'#ddd',0)+O(0,34,12,'#555')+O(0,34,4,'#ddd',0)+O(32,34,12,'#555')+O(32,34,4,'#ddd',0),
zarf:(f='#FBE9C0')=>R(-52,-34,104,70,f,3)+ln('M-52,36L-10,2M52,36L10,2',3)+D('M-52,-34L0,12L52,-34Z','#F7DB9B')+O(0,6,11,C.kir),
kule:()=>R(-20,-70,40,130,'#D9C39A',0)+D('M-26,-70L0,-112L26,-70Z',C.kir)+R(-28,-74,56,9,'#B99C6A',0)+O(0,-44,14,'#fff')+ln('M0,-44V-53M0,-44L6,-40',3)+D('M-9,60V34Q0,22 9,34V60Z',C.kah)+D('M-6,6V-10Q0,-17 6,-10V6Z','#555',2)+R(-34,58,68,10,'#B99C6A',0),
kaplan:'',
kasik:()=>'<g transform="rotate(24)">'+E(0,-36,17,24,'#C98F52')+E(0,-34,9,15,'#A8733F',2)+R(-5,-13,10,72,'#C98F52',5)+'</g>',
onluk:(f=C.kir)=>ln('M-18,-40Q-18,-62 0,-62Q18,-62 18,-40M-44,4L-62,16M44,4L62,16',5,'#555')+D('M-20,-42H20V-14Q24,2 46,4V56H-46V4Q-24,2 -20,-14Z',pat('nokta',f,'#fff',16))+D('M-22,18H22V38Q0,50 -22,38Z','#fff'),
koli:(f='#D9A668')=>D('M-46,-22H46V44H-46Z',f)+D('M-46,-22L-60,-42H-4L0,-22ZM46,-22L60,-42H4L0,-22Z','#C48E4E')+R(-9,-22,18,28,'#F1E0BD',0,2.5)+ln('M18,30h20M28,14v10m-5,-6l5,-5l5,5',3),
makara:(f=C.kir)=>R(-26,-34,52,68,f,2)+ln('M-26,-22L26,-28M-26,-10L26,-16M-26,2L26,-4M-26,14L26,8M-26,26L26,20',2.5)+E(0,-38,36,11,'#D9B27C')+E(0,-38,8,3,'#555',0)+D('M-36,34Q0,50 36,34V42Q0,58 -36,42Z','#D9B27C')+ln('M26,20Q60,30 58,-10Q56,-40 84,-34',3.5,f),
yaprak:(a=0,k=1,f=C.yes)=>`<g transform="rotate(${a}) scale(${k})">`+D('M0,46C-34,24 -30,-24 0,-46C30,-24 34,24 0,46Z',f)+ln('M0,60V-32M0,-10L-14,-20M0,-10L14,-20M0,10L-18,-2M0,10L18,-2M0,28L-14,18M0,28L14,18',2.8)+'</g>',
cali:()=>D('M-80,30C-104,10 -88,-24 -62,-20C-60,-50 -20,-58 -6,-38C10,-62 52,-52 52,-24C82,-28 98,6 80,30Z',C.yes)+ln('M-50,8q8,-14 18,0M-10,-8q8,-14 18,0M30,6q8,-14 18,0M-26,20q8,-12 16,0M8,18q8,-12 16,0',3,'#3E7A35')+ln('M-94,32H96',4,'#7A5B36'),
kitap:()=>OT.N.kitap(C.mav),
ayva:()=>D('M-4,-40C8,-46 18,-38 20,-28C24,-16 46,-10 48,12C50,36 26,50 8,45L2,38L-6,46C-30,50 -50,34 -48,10C-46,-10 -24,-14 -20,-28C-18,-36 -12,-40 -4,-40Z',C.sar,3.5)+ln('M0,-40Q-3,-50 4,-60',5,C.kes)+D('M3,-50Q22,-68 42,-54Q28,-40 3,-50Z',C.yes,2.5)+ln('M-32,4Q-36,20 -26,32',4,'#fff')+ln('M-6,46l3,-12M2,38l1,-9M8,45l-2,-11',3,C.kes)+[[14,-6],[26,10],[10,14],[-8,-8],[-10,16],[30,26],[2,-22],[18,28]].map(a=>O(a[0],a[1],1.8,'#B08A1C',0)).join(''),
radyo:()=>ln('M30,-34L56,-66',4,'#666')+R(-56,-34,112,74,C.kah,10)+R(-46,-24,50,54,pat('yatay','#F1E0BD',C.kes,10),4,2.5)+R(12,-24,36,14,'#fff',2,2.5)+ln('M30,-24V-10',3,C.kir)+O(20,12,9,'#F1E0BD')+O(42,12,9,'#F1E0BD')+ln('M20,12V5M42,12L47,7',2.5)+ln('M-40,40V48M40,40V48',7),
pusula:()=>O(0,0,48,C.sar,3.5)+O(0,0,38,'#fff',3)+ln('M0,-34V-28M0,34V28M-34,0H-28M34,0H28',3)+'<g transform="rotate(28)">'+D('M0,-28L9,0H-9Z',C.kir,2.5)+D('M0,28L9,0H-9Z','#fff',2.5)+'</g>'+O(0,0,3.5,K,0)+O(0,-55,7,'none',4),
canta:(f=C.mav)=>ln('M-14,-44Q-14,-60 0,-60Q14,-60 14,-44',6)+D('M-40,50V-18Q-40,-46 -12,-46H12Q40,-46 40,-18V50Z',f)+R(-28,4,56,36,C.sar,6)+ln('M-28,16H28M0,16V24',3)+ln('M-40,-12H40',3)+R(-50,6,12,36,f,4)+R(38,6,12,36,f,4),
kuyu:()=>D('M-58,-50L0,-92L58,-50Z',C.kir)+ln('M-44,-50V8M44,-50V8',9,C.kes)+ln('M-44,-34H44',7,C.kah)+ln('M0,-34V-8',3)+E(0,8,54,14,'#3b4650')+D('M-54,8V56Q0,78 54,56V8Q0,34 -54,8Z',pat('tugla','#C9CDD1','#8A9096',24)),
tabak:()=>O(0,0,52,'#fff',3.5)+O(0,0,44,'none',2.5)+[0,60,120,180,240,300].map(a=>`<g transform="rotate(${a})">`+D('M0,-12C-12,-20 -10,-34 0,-40C10,-34 12,-20 0,-12Z',C.mav,2)+D('M0,-46l0,0',0)+'</g>'+`<g transform="rotate(${a+30})">`+O(0,-34,4.5,C.kir,1.5)+ln('M0,-28V-14',2,C.mav)+'</g>').join('')+O(0,0,10,C.kir,2.5),
firca:()=>'<g transform="rotate(35)">'+R(-4,-60,8,66,C.kah,3,2.5)+R(-6,4,12,14,'#C9D0D6',0,2.5)+D('M-6,18H6Q8,32 0,46Q-8,32 -6,18Z',C.mav,2.5)+'</g>',
zeytin:()=>ln('M-70,30Q-10,20 66,-30',5,C.kes)+[[-46,24,-30],[-18,16,-22],[12,4,-28],[40,-12,-34],[-34,24,150],[-4,14,150],[26,0,142]].map(([x,y,a])=>`<g transform="translate(${x},${y}) rotate(${a})">`+D('M0,0C-9,-14 -8,-34 0,-46C8,-34 9,-14 0,0Z','#8FAE6B',2.5)+ln('M0,-4V-36',1.8)+'</g>').join('')+E(-22,34,10,13,'#4b4a3a',2.5)+E(14,24,10,13,'#6E8B3D',2.5)+E(44,4,10,13,'#4b4a3a',2.5)+E(66,-38,7,16,'#8FAE6B',2.5,'transform="rotate(50 66 -38)"'),
kukla:()=>ln('M-30,-70H30M0,-82V-58M-26,-70L-34,14M26,-70L34,14M0,-60V-40',2.5,'#666')+ln('M-32,-70H32M0,-82V-58',6,C.kah)+kalin('M-14,-2L-34,18',8,C.kir)+kalin('M14,-2L34,18',8,C.kir)+kalin('M-8,34V58',8,C.mav)+kalin('M8,34V58',8,C.mav)+D('M-16,-8H16L20,38H-20Z',C.kir)+D('M-16,-8L0,8L16,-8Z',C.sar,2.5)+O(0,-26,17,C.ten)+D('M-20,-32L0,-58L20,-32Z',C.sar)+O(-6,-26,2.4,K,0)+O(6,-26,2.4,K,0)+O(0,-20,3.5,C.kir,1.5)+ln('M-6,-14Q0,-10 6,-14',2.4)+E(-10,64,10,5,C.kes,2.5)+E(10,64,10,5,C.kes,2.5),
yazici:()=>D('M-44,-18V-76H44V-18Z','#fff')+[-68,-56,-44,-32].map(y=>O(-37,y,2.5,K,0)+O(37,y,2.5,K,0)).join('')+D('M-70,34V-14Q-70,-26 -58,-26H58Q70,-26 70,-14V34Z','#D8D3C4')+R(-50,-18,100,10,'#555',3,2.5)+R(-70,14,140,24,'#BDB7A5',4)+O(48,26,5,C.yes,2)+O(32,26,5,C.kir,2)+ln('M-54,26H0',3.5,'#777')+R(-60,38,18,8,'#777',2,2.5)+R(42,38,18,8,'#777',2,2.5),
cicek:(f=C.mor)=>N.cicek(f),
kapali:(f=C.tur)=>D('M-50,-6H50V46H-50Z',f)+D('M-56,-28H56V-4H-56Z','#C9702A')+R(-9,-28,18,74,C.sar,0,2.5)+O(0,-2,8,'#fff',2.5),
kaza:'',
};
const dalga=(w,y,c='#3E7FB5',sw=5,a=9,p=60)=>{let d=`M0,${y}`;for(let x=0;x<w;x+=p)d+=`q${p/4},${-a} ${p/2},0t${p/2},0`;return ln(d,sw,c)};
const cim=(w,y,p=22)=>{let s='';for(let x=10;x<w;x+=p)s+=ln(`M${x},${y}l-5,-12M${x},${y}l1,-16M${x},${y}l7,-11`,3,'#4D8A40');return s};
// yırtık/yıpranmış kâğıt: hangi kenarlar pürüzlü
const kagit=(w,h,ken,f,ic,pd='0')=>{const r=(i)=>(Math.sin(i*12.9898+w)*43758.5%1);const p=[];const s=22;const J=(k,i)=>ken.includes(k)?r(i)*9:0;
 for(let x=0;x<w;x+=s)p.push([x,(ken.includes('u')?8:2)+J('u',x+1)]);for(let y=8;y<h-8;y+=s)p.push([w-(ken.includes('g')?8:2)+J('g',y+2),y]);for(let x=w-3;x>0;x-=s)p.push([x,h-(ken.includes('a')?8:2)+J('a',x+3)]);for(let y=h-8;y>8;y-=s)p.push([(ken.includes('s')?8:2)+J('s',y+4),y]);
 return B(`position:relative;width:${w}px;height:${h}px;`,S(w,h,D(poly(p),f,3),0,'position:absolute;left:0;top:0'),B(`position:absolute;inset:0;padding:${pd};`,ic))};
// 5x7 nokta yazı
const F5={A:'0E11111F111111',B:'1E11111E11111E',C:'0E11101010110E',D:'1E11111111111E',E:'1F10101E10101F',G:'0E11101713110F',I:'0E04040404040E',K:'11121418141211',L:'1010101010101F',N:'11191513111111',O:'0E11111111110E',P:'1E11111E101010',R:'1E11111E141211',S:'0F10100E01011E',T:'1F040404040404',U:'1111111111110E',V:'1111111111 0A04'.replace(' ',''),Y:'11110A04040404',Z:'1F01020408101F','.':'00000000000C0C',' ':'00000000000000',0:'0E11131519110E',1:'040C040404040E',2:'0E11010204081F',3:'1F02040201110E',4:'02060A121F0202',5:'1F101E0101110E'};
const nokta=(t,p,c,r=.42)=>{let s='',x=0;for(const h of t){const q={'İ':['I',1],'Ğ':['G',2],'Ş':['S',3]}[h],k=F5[q?q[0]:h];if(!k)throw h;for(let j=0;j<7;j++){const b=parseInt(k.substr(j*2,2),16);for(let i=0;i<5;i++)if(b>>(4-i)&1)s+=O((x+i+.5)*p,(j+.5)*p,p*r,c,0)}
 const ek=q?{1:[[2,-2]],2:[[1,-3],[2,-2],[3,-3]],3:[[2,7],[2,8],[1,8]]}[q[1]]:[];for(const[i,j]of ek)s+=O((x+i+.5)*p,(j+.5)*p,p*r,c,0);x+=6}return{s,w:(x-1)*p}};
module.exports={L,OG,OT,K,C,st,pat,R,O,E,D,G,T,poly,ypts,yildiz,yuz,kafa,SS,agac,ev,ln,N,Z,B,S,ic,abs,nb,kr,sat,ekle,bas,kisi,kalin,cta,aski,dalga,cim,kagit,nokta,F:OG.F};
