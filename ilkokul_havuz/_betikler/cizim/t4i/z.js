// ortak: defter, kart, yeni nesneler
const n=require('./y.js');const{K,C,st,pat,R,O,E,D,G,T,ln,poly,yildiz,yuz,F,gen,sar,blok,M,N,N2,A,S,P,B,LV,YZ,rot,ok,X,pin}=n;
const Z={};
Z.dag=G(0,46,.95,D('M-78,0L-30,-76L-8,-44L22,-106L78,0Z','#97A6B3')+D('M22,-106L3,-68L13,-74L22,-62L32,-74L41,-70ZM-30,-76L-43,-55L-32,-60L-22,-52L-17,-57Z','#fff',2.5));
Z.baykus=D('M-30,-34L-26,-50L-10,-40H10L26,-50L30,-34Q40,20 22,40Q0,52 -22,40Q-40,20 -30,-34Z','#A8733F')+E(0,16,18,24,'#E9D0A8',2.5)+ln('M-8,6l4,5l4,-5l4,5l4,-5M-8,20l4,5l4,-5l4,5l4,-5',2.2)+O(-13,-18,13,'#fff')+O(13,-18,13,'#fff')+O(-12,-18,5.5,'#111',0)+O(12,-18,5.5,'#111',0)+D('M-5,-8H5L0,3Z',C.tur,2.5)+ln('M-10,46v6M10,46v6',4,'#D98A2B');
Z.deve=(()=>{const f='#D9A25F';return G(-10,0,.62,ln('M-72,-8Q-90,10 -84,36',5)+[-46,46].map(x=>D(`M${x-7},8L${x-4},84H${x+8}L${x+9},8Z`,'#B98343')).join('')+[-64,28].map(x=>D(`M${x-8},8L${x-5},92H${x+9}L${x+12},8Z`,f)).join('')+D('M-74,-8 C-66,-30 -44,-32 -32,-40 C-22,-82 16,-82 26,-38 C38,-34 48,-26 56,-20 C70,-14 76,-38 78,-64 C80,-84 90,-92 102,-88 L122,-78 C130,-70 122,-62 110,-62 L100,-60 C102,-26 92,16 58,20 L-58,20 C-76,18 -80,4 -74,-8Z',f)+D('M82,-84L74,-98L90,-92Z',f)+O(100,-78,4,'#222',0)+ln('M112,-68L124,-70',2.5)+ln('M-18,-56q14,-14 30,0',3,'#8A5A2B'))})();
Z.zurafa=G(0,14,.95,ln('M-24,10V54M-10,14V54M16,14V54M30,10V54',9,K)+ln('M-24,10V53M-10,14V53M16,14V53M30,10V53',4.5,'#F3CF73')+D('M-32,18Q-34,-10 -4,-10L20,-64L34,-60L28,-8Q38,4 34,22Z','#F3CF73')+D('M20,-64L24,-80H34L52,-70L50,-60H32Z','#F3CF73')+ln('M26,-80V-92M34,-80V-90',4)+O(26,-93,3.5,C.kes,0)+O(34,-92,3.5,C.kes,0)+O(36,-72,3,'#222',0)+[[-18,4],[0,8],[16,-6],[16,12],[20,-28],[25,-46]].map(a=>D(`M${a[0]-6},${a[1]-3}l7,-4l6,5l-3,7l-8,0Z`,'#B9722F',0)).join('')+ln('M-32,8Q-44,14 -42,28',3.5));
Z.devekusu=ln('M-8,18L-14,42L-6,66M10,18L18,42L8,66',6,'#D9A07A')+ln('M-6,66h-12M8,66h12',5,'#D9A07A')+D('M20,-4C36,-10 30,-44 34,-62L42,-62C46,-34 46,4 24,14Z','#E3B498')+E(-2,2,36,24,'#3f3b3a')+D('M-34,-6C-56,-16 -58,4 -48,8C-58,16 -44,26 -30,14Z','#fff',2.5)+D('M-16,4C-6,18 14,14 22,2C10,-2 -6,-4 -16,4Z','#fff',2.5)+E(40,-66,11,9,'#E3B498')+D('M49,-70L66,-64L49,-60Z',C.tur,2.5)+O(42,-68,3,'#111',0)+ln('M34,-75l-3,-7M39,-76v-8',2.5);
Z.denizyil=D(poly([...Array(10)].map((_,i)=>{const a=(-90+i*36)/57.2958,q=i%2?22:50;return[q*Math.cos(a),q*Math.sin(a)]})),C.tur,8,K)+D(poly([...Array(10)].map((_,i)=>{const a=(-90+i*36)/57.2958,q=i%2?22:50;return[q*Math.cos(a),q*Math.sin(a)]})),C.tur,3,C.tur)+[0,1,2,3,4].flatMap(i=>[14,27,39].map(q=>{const a=(-90+i*72)/57.2958;return O(q*Math.cos(a),q*Math.sin(a),3,'#FBE3A2',1.5)})).join('')+O(0,0,4,'#FBE3A2',1.5);
Z.tuz=D('M-52,36Q-22,-24 -4,-34Q2,-38 8,-32Q30,-12 54,36Z','#fff')+D('M8,-32Q30,-12 54,36H18Q20,0 8,-32Z','#DCE7EE',0)+D('M-52,36Q-22,-24 -4,-34Q2,-38 8,-32Q30,-12 54,36Z')+[[-24,18],[-10,-2],[2,16],[-2,-18],[12,4],[-34,28],[26,22]].map(a=>R(a[0],a[1],6,6,'#fff',0,1.5)).join('')+ln('M-62,46q10,-7 20,0t20,0t20,0t20,0t20,0t20,0',4,C.mav);
Z.ayakkabi=(f=C.kir)=>D('M-50,-24L-16,-30L6,-4Q24,4 46,8Q54,14 52,26H-52Q-54,0 -50,-24Z',f)+R(-54,24,108,13,'#fff',5)+ln('M-14,-20L2,-28M-5,-9L11,-17M6,-1L20,-10',4,'#fff')+D('M-44,-2Q-24,14 6,10L4,18Q-26,22 -46,8Z','#fff',2.5)+D('M-50,-24L-16,-30L-14,-24L-48,-17Z','#333',2.5);
Z.yali=D('M-14,30L-34,52L-26,54L-20,48L-16,56L4,34Z','#2F6FB0')+D('M-22,34C-26,0 -14,-30 8,-34C34,-36 40,-10 32,10C26,30 4,46 -22,34Z',C.tur)+D('M-22,34C-34,2 -18,-32 8,-38C24,-40 34,-30 34,-20C20,-20 8,-10 6,8C2,24 -6,32 -22,34Z','#3E8FD0')+D('M32,-26L78,-18L32,-12Z','#444')+O(22,-24,4.5,'#111',0)+D('M6,-12Q14,-16 20,-10Q14,0 6,-2Z','#fff',2)+ln('M-14,10q6,8 14,4M-18,20q6,6 12,3',2.5)+ln('M8,38v12M18,34v12',4,C.kir)+ln('M-6,52H44',8,C.kes);
Z.ip=ln('M-60,-24Q0,-10 60,-24',4)+[-30,18].map(x=>G(x,0,1,R(-7,-40,14,52,'#E5BE85',4)+ln('M-7,-17H7M0,-8V10',2.5,'#777'))).join('');
Z.kasik=(a=30)=>rot(a,E(0,-32,17,24,'#D6DCE1')+R(-4.5,-8,9,62,'#D6DCE1',4)+E(-3,-34,9,15,'#EEF2F5',0));
Z.cinar=D('M0,30L-10,28L-34,34L-28,20L-50,8L-38,2L-46,-18L-26,-16L-22,-30L-10,-18L0,-48L10,-18L22,-30L26,-16L46,-18L38,2L50,8L28,20L34,34L10,28Z',C.tur)+ln('M0,52V-30M0,20L-32,2M0,20L32,2M0,6L-18,-18M0,6L18,-18',3,'#8A5A2B');
Z.kuyu=ln('M-34,8V-46M34,8V-46',7,C.kah)+D('M-46,-44L0,-70L46,-44Z',C.kir)+ln('M-34,-32H34M4,-32V-12',5,'#7A4B2A')+G(4,2,.34,N2.kova())+D('M-42,8H42V48H-42Z',pat('tugla','#C9CDD1','#8A9096',20))+R(-47,2,94,13,'#AEB4BA',4);
Z.maske=D('M-44,-40Q0,-26 44,-40Q48,20 0,48Q-48,20 -44,-40Z','#fff')+D('M-30,-12Q-19,-26 -8,-12Q-19,-18 -30,-12ZM8,-12Q19,-26 30,-12Q19,-18 8,-12Z','#222',2)+D('M-24,10Q0,20 24,10Q16,36 0,36Q-16,36 -24,10Z',C.kir)+D('M-44,-40Q-62,-30 -66,-12M44,-40Q62,-30 66,-12','none',4,C.mor);
Z.corap=(f=C.kir)=>D('M-22,-50H18V4Q22,14 42,24Q54,34 44,46Q36,52 18,48Q-8,42 -20,26Q-24,18 -22,0Z',pat('yatay',f,'#fff',16))+R(-26,-54,48,14,'#fff',5)+D('M-21,14Q-6,14 -4,38Q-20,32 -21,14Z','#fff',2.5)+D('M42,24Q26,28 26,49Q38,52 44,46Q54,34 42,24Z','#fff',2.5);
Z.delgec=D('M-46,24H46V34H-46Z','#555')+D('M-42,-10L36,-30Q48,-30 46,-18L40,4L-42,8Z',C.mav)+R(-38,6,16,18,'#AEB4BA',2)+O(-30,-2,5,'#fff',2.5);
Z.makas=D('M-6,2L34,-44L40,-38L4,8Z','#D3D8DD')+D('M6,2L-34,-44L-40,-38L-4,8Z','#D3D8DD')+O(0,2,3.5,'#555',1.5)+E(-16,28,12,17,'none',0,`stroke="${K}" stroke-width="11" transform="rotate(25 -16 28)"`)+E(16,28,12,17,'none',0,`stroke="${K}" stroke-width="11" transform="rotate(-25 16 28)"`)+E(-16,28,12,17,'none',0,`stroke="${C.kir}" stroke-width="5.5" transform="rotate(25 -16 28)"`)+E(16,28,12,17,'none',0,`stroke="${C.kir}" stroke-width="5.5" transform="rotate(-25 16 28)"`);
Z.ipR=ln('M-40,22C-50,-30 10,-46 12,-6C14,26 -26,18 -18,-6C-8,-36 46,-26 40,20q-2,16 8,20',9)+ln('M-40,22C-50,-30 10,-46 12,-6C14,26 -26,18 -18,-6C-8,-36 46,-26 40,20q-2,16 8,20',4.5,C.mor);
Z.bulasik=E(-6,6,46,40,'#fff')+E(-6,6,29,25,'#E4EEF5',2.5)+R(10,6,48,30,C.sar,7)+[[20,16],[34,24],[46,14]].map(a=>O(...a,2.5,'#C9A227',0)).join('')+[[14,-4,8],[30,-8,11],[48,-2,7]].map(a=>O(...a,'#EAF6FD',2.5)).join('');
// defter sayfası: o{bas,t[],s,ic,ick,icp:'sag'|'alt',imza,stil,f,W}
function df(o){const s=o.s||34,ar=o.ar||Math.round(s*1.78),x=20,y=o.stil=='spiral'?40:20,w=860,sx=x+(o.sol??92),pw=o.ic&&o.icp!='alt'?(o.pw||180):0,tw=x+w-28-sx-pw,ls=[];
 o.t.forEach(q=>{const m=q.match(/^(\(\d\)|\d\.|-|•|✓) /),hg=m?gen(m[0],s,/\d/.test(m[0])?700:400)+3:0;const l=sar(m?q.slice(m[0].length):q,s,tw-hg,400);l.forEach((k,i)=>ls.push([k,hg,i==0&&m?m[1]:'']))});
 const alt=o.imza||o.icp=='alt',nb=o.bas?1:0,ny=nb+ls.length+(o.icp=='alt'?2:o.imza?1:0);let n=ny+(o.ek||0);const h=Math.max(n*ar+36,pw?(o.icy||nb*ar+20)+150:0);
 const f=o.f||'#FFFEF6';let Q=R(x,y,w,h,f,o.stil=='yirtik'?2:10,3.5);
 if(o.stil=='kareli'){const a=ar/2;let d='';for(let k=y+12+a;k<y+h-4;k+=a)d+=`M${x+3},${k}H${x+w-3}`;for(let k=x+a;k<x+w-4;k+=a)d+=`M${k},${y+3}V${y+h-3}`;Q+=ln(d,1.3,'#C9DDEB')}
 else for(let k=y+12+ar;k<y+h-8;k+=ar)Q+=ln(`M${x+3},${k}H${x+w-3}`,1.8,'#B5D2EA');
 if((o.sol??92)>70)Q+=ln(`M${sx-20},${y+2}V${y+h-2}`,2.5,'#E08A86');
 if(o.stil=='delik')for(let k=0;k<4;k++)Q+=O(x+34,y+h*(k+.5)/4,11,'#fff',2.5);

 const Y=i=>y+12+ar*(i+1)-Math.round(ar*.2);
 if(o.bas){const cx=sx+(x+w-28-sx-(o.bs2?0:pw))/2;if(/^\.+/.test(o.bas))Q+=`<path d="M${cx-190},${Y(0)+2}H${cx+190}" ${st(4,'#555')} stroke-dasharray="1 13"/>`+(o.bas.includes('?')?T(cx+212,Y(0)+4,'?',s+8,'middle','#1d2b53'):'');else Q+=T(cx,Y(0),o.bas,s+5,'middle',o.bc||'#B0322C')}
 ls.forEach(([k,hg,m],i)=>{const yy=Y(i+nb);if(m)Q+=T(sx,yy,m,s,'start','#1d2b53',m[0]=='('||/\d/.test(m)?700:400);Q+=T(sx+hg,yy,k,s,'start','#1d2b53',400)});
 if(o.imza)Q+=T(x+w-46-(o.imx||0),Y(ny-1),o.imza,s+3,'end','#1d2b53');
 if(o.ic){const k=o.ick||1.25;const[ix,iy]=pw?[x+w-pw/2-14,y+(o.icy||nb*ar+20)+72]:[sx+90,Y(ny-1)-ar*.42];Q+=(pw?O(ix,iy,78,f,0):'')+G(ix,iy,pw?k:(o.ick||.95),o.ic)}
 return[900,y+h+20,Q+(o.stil=='spiral'?spir(x+20,y,w-40):'')]}
const spir=(x,y,w)=>{const m=Math.round(w/54);return[...Array(m)].map((_,i)=>{const a=x+w*(i+.5)/m;return O(a,y+16,6,'#555',0)+ln(`M${a},${y+16}C${a-14},${y-22} ${a+12},${y-26} ${a+2},${y+10}`,4,'#777')}).join('')};
// zengin metin: "Görünüşü: |iri gözlü" → | öncesi kalın
function zen(x,y,t,s,w,o={}){const[a,b]=t.includes('|')?t.split('|'):['',t];const ws=[...a.trim().split(' ').filter(Boolean).map(q=>[q,700]),...b.trim().split(' ').filter(Boolean).map(q=>[q,400])];let l=[[]],cx=0;const sp=gen(' ',s,400);
 for(const[q,b]of ws){const g=gen(q,s,b);if(cx&&cx+g>w){l.push([]);cx=0}l[l.length-1].push([cx,q,b]);cx+=g+sp}
 return{n:l.length,h:l.length*s*1.36,S:l.map((r,i)=>r.reduce((a,q)=>{const z=a[a.length-1];if(z&&z[2]==q[2])z[1]+=' '+q[1];else a.push([...q]);return a},[]).map(([dx,q,b])=>T(x+dx,y+s*.95+i*s*1.36,q,s,'start',b==700?(o.kc||'#222'):'#222',b)).join('')).join('')}}
// yönerge / bilgi kartı: o{bas,m[],no,ic,ick,renk,hf,bic,W}
function kart(o){const W=o.W||900,s=o.s||32,x=20,y0=o.ust||20,w=W-40,pw=o.ic?(o.pw||190):0,b=o.bic||'bant';const rn=o.renk||C.mav,hf=o.hf||'#CFE3F5';let Q='',y=y0;
 const bh=o.bas===''||o.bas?86:20,tw=w-pw-56-(o.no?62:0);let it='';y+=bh+22;
 if(o.on){const z=zen(x+30,y,o.on,s,w-pw-60);it+=z.S;y+=z.h+14;it+=ln(`M${x+30},${y}H${x+w-30-pw}`,2.5,'#999');y+=18}
 o.m.forEach((t,i)=>{const z=zen(x+30+(o.no?62:0),y+6,t,s,tw,{kc:o.kc});if(o.no){const cy=y+6+s*.6;it+=(o.no=='kare'?R(x+30,cy-22,44,44,hf,6):o.no=='bay'?D(`M${x+26},${cy-22}H${x+66}L${x+82},${cy}L${x+66},${cy+22}H${x+26}Z`,hf):O(x+52,cy,23,hf))+T(x+(o.no=='bay'?48:52),cy+11,i+1,29)}else if(o.mad)it+=O(x+36,y+6+s*.6,0,'#222',0);
  y+=z.h+(o.ara??22);it+=z.S;if(o.cizgi&&i<o.m.length-1)it+=ln(`M${x+24},${y-6}H${x+w-24-pw}`,2,'#C9CED3')});
 let H=y-y0+8;H=Math.max(H,pw?bh+190:0,o.minh||0);
 let Bg=R(x,y0,w,H,o.f||'#fff',b=='kagit'?2:18,4);
 if(o.bas||o.bas===''){const ti=o.bas===''?`<path d="M${W/2-220},${y0+60}H${W/2+220}" ${st(3.5,'#555')}/>`:T(b=='etiket'?W/2:W/2,y0+56,o.bas,o.bs||37);
  if(b=='bant')Bg+=D(`M${x+2},${y0+bh}V${y0+18}Q${x+2},${y0+2} ${x+18},${y0+2}H${x+w-18}Q${x+w-2},${y0+2} ${x+w-2},${y0+18}V${y0+bh}Z`,hf,0)+ln(`M${x},${y0+bh}H${x+w}`,3.5)+ti+R(x,y0,w,H,'none',18,4);
  else if(b=='etiket'){const g=gen(o.bas,37)+80;Bg+=D(`M${W/2-g/2},${y0+14}H${W/2+g/2}L${W/2+g/2-18},${y0+43}L${W/2+g/2},${y0+72}H${W/2-g/2}L${W/2-g/2+18},${y0+43}Z`,hf)+ti}
  else Bg+=ti+(o.bas===''?'':1)&&ti+(o.bas===''?'':ln(`M${W/2-gen(o.bas||'xxxxxxxxxxxxxxxx',37)/2-14},${y0+74}H${W/2+gen(o.bas||'xxxxxxxxxxxxxxxx',37)/2+14}`,5,rn))}
 if(b=='kagit')Bg+=`<rect x="${W/2-60}" y="${y0-14}" width="120" height="30" fill="#EADFB4" ${st(2)} transform="rotate(-2 ${W/2} ${y0})"/>`;
 const ic=o.ic?G(x+w-pw/2-8,y0+bh+(o.icy||(H-bh)/2),o.ick||1.3,o.ic):'';
 return[W,y0+H+20,Bg+it+ic]}
const nok=(x,y,w)=>`<path d="M${x},${y}H${x+w}" ${st(4,'#555')} stroke-dasharray="1 13"/>`;
// tablo satırı: iki sütun, bas'lı
module.exports={...n,Z,df,kart,zen,nok,spir,cal:(kod,f)=>n.kos(async()=>{await n.uret(kod,f())})};
