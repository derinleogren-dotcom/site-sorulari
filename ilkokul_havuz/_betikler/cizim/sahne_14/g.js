const B='/home/user/site-sorulari/ilkokul_havuz/_betikler/cizim/sahne_06/kod/';
const k=require(B+'s.js');const{C,R,O,E,D,G,T,ln,rot,koy,clip,S,rr,el,RS,ES,P,s,TEN,TK,n,K}=k;
const g={},CM='#E3F3FA';
const say=(m,f)=>[...Array(m)].map((_,i)=>f(i)).join('');
// ---- saydam dönel kap. pts:[[yarıçap,yükseklik]..] alttan üste; o.l:[[üst seviye,renk,yüzey rengi]..]
g.kap=(x,y,pts,o={})=>{const q=o.k??.17,r0=pts[0][0],eb=r0*q,H=pts[pts.length-1][1],aT=pts[pts.length-1][0],tb=o.tb??7;
 const hw=z=>{for(let i=1;i<pts.length;i++)if(z<=pts[i][1]){const[a,b]=pts[i-1],[c,d]=pts[i];return a+(c-a)*(z-b)/((d-b)||1)}return aT};
 const kes=(z0,z1,d=0)=>{const L=[],zs=[z0,...pts.map(p=>p[1]).filter(z=>z>z0&&z<z1),z1];const sol=zs.slice().reverse().map(z=>`${-(hw(z)-d)},${-z}`),sag=zs.map(z=>`${hw(z)-d},${-z}`);const a=hw(z0)-d,c=hw(z1)-d;return`M${sol.join('L')}A${a},${a*q} 0 0 0 ${sag[0]}L${sag.join('L')}A${c},${c*q} 0 0 0 ${-c},${-z1}Z`};
 const kont=kes(0,H);let t=E(0,-H,aT,aT*q,CM,0,'fill-opacity=".55"')+D(kont,CM,0,K,`fill-opacity="${o.op??.6}"`);
 if(o.arka)t+=o.arka;
 let z0=tb,ls='';for(const[z1,f,yf]of o.l||[]){const w=hw(z1)-3;ls+=D(kes(z0,z1,3),f,0)+clip(kes(z0,z1,3),`<path d="M${w*.62},${-H}V20H400V${-H}Z" fill="${koy(f,.92)}"/>`)+E(0,-z1,w,w*q,yf||koy(f,1.12),1.8);z0=z1}
 t+=ls;if(o.ic)t+=clip(kont.replace(/^/,el(0,-H,aT,aT*q)),o.ic);
 t+=D(kont.slice(0,-1).replace(/A[^A]*$/,''),'none',2.6);t+=(tb>3?ln(`M${-(hw(tb)-3)},${-tb}A${hw(tb)-3},${(hw(tb)-3)*q} 0 0 0 ${hw(tb)-3},${-tb}`,1.6,'#8FA9B5'):'')+E(0,-H,aT,aT*q,'none',2.6)+(o.agiz?E(0,-H,aT-5,(aT-5)*q,'none',1.5):'');
 if(o.par!==0){const a=H*.3,b=H*.72;t+=ln(`M${-hw(b)+12},${-b}L${-hw(a)+12},${-a}`,4,'#fff')}
 return `<g transform="translate(${x},${y-eb})">${t}${o.ust||''}</g>`};
g.bar=(x,y,a,b,h,o)=>g.kap(x,y,[[b,0],[a,h]],o);
g.kaseP=(a,b,h)=>say(0,()=>'')||[...Array(17)].map((_,i)=>{const t=i/16;return[b+(a-b)*Math.sin(t*Math.PI/2)**.9,h*(1-Math.cos(t*Math.PI/2))*.75+h*.25*t]});
g.kase=(x,y,a,b,h,o)=>g.kap(x,y,g.kaseP(a,b,h),{k:.24,...o});
g.kavP=(r,h)=>[[r-7,0],[r,8],[r,h-26],[r-4,h-14],[r-14,h-4],[r-14,h]];
g.kapak=(x,y,r,f='#D94B45')=>D(`M${x-r},${y-22}V${y}A${r},${r*.17} 0 0 0 ${x+r},${y}V${y-22}Z`,koy(f))+say(9,i=>ln(`M${x-r*.9+i*r*.225},${y-10+Math.sqrt(1-((i-4)*.225)**2)*r*.15}v8`,1.6,koy(f,.6)))+E(x,y-22,r,r*.17,f);
g.golge=(x,y,a,b=9,f='#000')=>`<ellipse cx="${x}" cy="${y}" rx="${a}" ry="${b}" fill="${f}" fill-opacity=".14"/>`;
// malzeme
g.pir=(m,f,t=5,ry=2.4)=>{const r=s.rast(t);return[...Array(m)].map(()=>f(r)).sort((a,b)=>a[1]-b[1]).map(([x,y])=>`<ellipse cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" rx="6.5" ry="${ry}" fill="#fff" stroke="#A89D7C" stroke-width="1.2" transform="rotate(${(r()*180)|0} ${x.toFixed(1)} ${y.toFixed(1)})"/>`).join('')};
g.nok=(m,x0,y0,x1,y1,f,t=5,q=2)=>{const r=s.rast(t);return say(m,()=>O((x0+r()*(x1-x0)).toFixed(1),(y0+r()*(y1-y0)).toFixed(1),(q*(.6+r()*.8)).toFixed(1),f,0))};
g.tas=(x,y,sc=1,a=0,f='#A3AAB1',i=0)=>G(x,y,sc,rot(a,S(['M-26,6C-30,-10 -14,-22 2,-20C18,-22 30,-8 26,6C24,18 8,18 -4,17C-16,18 -24,16 -26,6Z','M-28,8C-24,-8 -18,-18 -4,-18L14,-14C26,-8 28,4 24,12C10,20 -16,20 -28,8Z','M-22,4C-22,-12 -10,-24 4,-22C20,-18 24,-2 22,8C14,20 -14,20 -22,4Z'][i%3],f,-5,-5,2.4/sc)+ln('M-8,-8q6,-5 12,-3',2/sc,'#fff')));
g.mik=(x,y,sc=1,a=0,f='#D94B45')=>G(x,y,sc,rot(a,ln('M-42,60V0A42,42 0 0 1 42,0V60',43).replace('stroke-linecap="round"','stroke-linecap="butt"')+D('M-63,60h42M21,60h42','none',2.6)+D('M-60.4,58.7V0A60.4,60.4 0 0 1 60.4,0V58.7H23.6V0A23.6,23.6 0 0 0 -23.6,0V58.7Z',f,0)+D('M60.4,58.7V0A60.4,60.4 0 0 0 38,-47C50,-32 48,-14 48,0V58.7ZM-23.6,58.7V0A23.6,23.6 0 0 1 0,-23.6V-32A36,34 0 0 0 -33,0V58.7Z',koy(f),0)+R(-62,28,40.6,32,'#D9DEE3',0,2.4)+R(22,28,40.6,32,'#D9DEE3',0,2.4)+ln('M-50,-2C-49,-24 -36,-42 -18,-48',4,'#fff')));
g.atac=(x,y,a=0,sc=1)=>rot(a,ln('M8,-14V20A9,9 0 0 1 -10,20V-22A7,7 0 0 1 4,-22V14A3.6,3.6 0 0 1 -4,14V-12',5.6)+ln('M8,-14V20A9,9 0 0 1 -10,20V-22A7,7 0 0 1 4,-22V14A3.6,3.6 0 0 1 -4,14V-12',2.4,'#DCE2E8'),x,y,sc);
g.civi=(x,y,a=0,sc=1,f='#9099A3')=>rot(a,S('M-5,-34H5V30L0,46L-5,30Z',f,-3,0,2.3)+S('M-14,-42H14V-34H-14Z',f,-3,-2,2.3)+ln('M-5,-26H5M-5,-20H5',1.6),x,y,sc);
g.dug=(x,y,r,f,b=1)=>G(x,y,1,ES(0,3,r,r*b,koy(f,.7),0,0,2.3)+ES(0,0,r,r*b,f,-2,-2,2.3)+E(0,0,r*.72,r*.72*b,koy(f,.93),1.6)+[[-1,-1],[1,-1],[-1,1],[1,1]].map(([a,c])=>E(a*r*.22,c*r*.22*b,r*.11,r*.11*b,K,0)).join(''));
g.yap=(x,y,a=0,sc=1,f='#E9B73E')=>rot(a,ln('M0,30V46',5)+ln('M0,30V46',2,koy(f,.6))+S('M0,34C-16,30 -28,22 -26,8C-34,4 -30,-8 -22,-8C-24,-20 -12,-24 -8,-20C-8,-32 -2,-38 0,-44C2,-38 8,-32 8,-20C12,-24 24,-20 22,-8C30,-8 34,4 26,8C28,22 16,30 0,34Z',f,-5,-3,2.3)+ln('M0,32V-32M0,18L-16,8M0,18L16,8M0,0L-13,-8M0,0L13,-8',1.8,koy(f,.6)),x,y,sc);
g.yigin=(x,y,w,h,f,o={})=>{const d=o.d||`M${-w},0C${-w*.72},${-h*.12} ${-w*.42},${-h*1} 0,${-h}C${w*.42},${-h} ${w*.72},${-h*.12} ${w},0Q0,${o.a??w*.12} ${-w},0Z`;return G(x,y,1,S(d,f,-w*.12,-h*.08)+clip(d,g.nok(o.n||90,-w,-h,w,w*.1,koy(f,.72),o.t||3,2)+g.nok((o.n||90)/2|0,-w,-h,w,w*.1,koy(f,1.2),(o.t||3)+4,1.8))+D(d)+(o.ic||''))};
// süzgeç kâğıtlı/kâğıtsız huni; ağız merkezi x,y
g.huni=(x,y,sc=1,o={})=>G(x,y,sc,E(0,0,84,17,CM,0)+(o.kagit?D('M-76,0L-4,96H4L76,0Q0,20 -76,0Z','#FFFFFF',2.2)+ln('M-40,6L-3,92M0,10V92M40,6L3,92',1.6,'#A9B4BC'):'')+D('M-84,0L-13,104V168L13,156V104L84,0A84,17 0 0 1 -84,0Z',CM,2.6,K,'fill-opacity=".45"')+(o.kagit?S('M-76,-3L-70,-16L70,-16L76,-3Q0,18 -76,-3Z','#fff',0,0,2.2)+E(0,-12,70,11,'#EDF1F3',2):'')+(o.ic||'')+E(0,0,84,17,'none',2.6)+ln('M-13,104Q0,109 13,104',2)+ln('M-58,24L-20,80',4,'#fff')+D('M82,-6q16,-4 18,6t-16,8',CM,2.4));
// tahta kasnaklı elek. ağız merkezi x,y
g.elek=(x,y,a,b,h,o={})=>{const f=o.f||'#D9A265',d=`M${-a},0V${h}A${a},${b} 0 0 0 ${a},${h}V0Z`,ic=el(0,h*.32,a-9,b-7),u=el(0,0,a-8,b-6),t=o.t||9;let m='';for(let i=-a;i<a;i+=t)m+=`M${i},${-b}V${b+h}`;for(let i=-b;i<b+h;i+=t*.62)m+=`M${-a},${i}H${a}`;
 return G(x,y,1,S(d,f,-a*.16,0)+D(el(0,0,a,b),f)+D(u,koy(f,.72),2.2)+clip(u,D(ic,'#EEF0F0',2)+clip(ic,ln(m,1.2,'#7D868D')+(o.ic||''))+D(ic,'none',2))+D(u,'none',2.2)+ln(`M${-a*.7},${h*.62+b*.7}Q0,${h*.62+b} ${a*.5},${h*.62+b*.86}`,2,koy(f,.72)))};
// metal kevgir (iki kulplu), ağız merkezi
g.kevgir=(x,y,a,h,o={})=>{const b=a*(o.k||.2),f=o.f||'#C3CBD2',d=`M${-a},0C${-a},${h*.7} ${-a*.6},${h} ${-a*.38},${h}H${a*.38}C${a*.6},${h} ${a},${h*.7} ${a},0A${a},${b} 0 0 1 ${-a},0Z`;let q='';for(const z of[-1,1])q+=ln(`M${z*(a-4)},6C${z*(a+38)},-8 ${z*(a+38)},34 ${z*(a-10)},30`,12)+ln(`M${z*(a-4)},6C${z*(a+38)},-8 ${z*(a+38)},34 ${z*(a-10)},30`,6.5,'#8D969E');
 let del='';const R0=o.r||4.6;for(let j=0;j<(o.sat||5);j++){const t=(j+.75)/((o.sat||5)+.6),yy=b*.7+(h-b*.9)*t,w=a*Math.sqrt(Math.max(0,1-(t*.86)**2.4)),m=Math.max(3,Math.round(w*2/(R0*(o.ar||4.2))));for(let i=0;i<m;i++){const u=(i+.5+(j%2?.0:.25)-.12)/m*2-1;const vx=Math.sin(u*1.35)/Math.sin(1.35);if(Math.abs(vx)<.93)del+=E(vx*w*.96,yy+Math.sqrt(1-vx*vx)*b*.5-b*.2,R0*Math.sqrt(1-vx*vx*.7),R0,'#5B6670',R0>8?2.2:0)}}
 q+=(o.ayak===0?'':D(`M${-a*.42},${h-4}L${-a*.46},${h+12}H${a*.46}L${a*.42},${h-4}Z`,koy(f)))+S(d,f,-a*.13,-3)+del+E(0,0,a,b,koy(f,.86),2.6)+E(0,2,a-10,b-6,koy(f,.72),1.8)+(o.ic||'');return G(x,y,1,q+(o.icu||'')+D(`M${-a},0A${a},${b} 0 0 0 ${a},0`,'none',2.6))};
// saplı süzgeç, içi görünür
g.suz=(x,y,a,b,o={})=>{const f='#C3CBD2',c=el(0,0,a-10,b-8);let m='';if(o.iri)m=[[0,-3,0],...[0,60,120,180,240,300].map(q=>[Math.cos(q/57.3)*(a*.56),Math.sin(q/57.3)*(b*.56)-1])].map(q=>E(q[0],q[1]+3,a*.18,b*.19,koy('#6A7680',.9),2.4)+D(`M${q[0]-a*.17},${q[1]+3}A${a*.18},${b*.19} 0 0 1 ${q[0]+a*.17},${q[1]+3}`,'none',4)).join('');else{let p='';for(let i=-a;i<a;i+=6.5)p+=`M${i},${-b}Q${i*1.0},0 ${i},${b}`;for(let i=-b;i<b;i+=5.5)p+=`M${-a},${i}H${a}`;m=ln(p,1.3,'#66727C')}
 const kul=o.kul??0,L=o.L||a*1.25;return G(x,y,1,rot(kul,ln(`M0,0H${L}`,17)+ln(`M0,0H${L}`,11.5,o.sr||'#8D969E')+O(L-6,0,3.4,'#fff',1.8),a*Math.cos((o.ka||0)/57.3)-4,b*Math.sin((o.ka||0)/57.3))+S(`M${-a},0C${-a},${b*1.5} ${-a*.5},${b*1.75} 0,${b*1.75}C${a*.5},${b*1.75} ${a},${b*1.5} ${a},0Z`,o.iri?f:'#AEB8C0',-a*.12,0)+(o.iri?'':clip(`M${-a},0C${-a},${b*1.5} ${-a*.5},${b*1.75} 0,${b*1.75}C${a*.5},${b*1.75} ${a},${b*1.5} ${a},0Z`,ln(say(40,i=>`M${-a+i*8},0V${b*2}M${-a},${i*8}Q0,${i*8+b*.6} ${a},${i*8}`),1.1,'#66727C')))+E(0,0,a,b,f)+D(c,o.iri?'#D9DEE3':'#F1F4F6',2)+clip(c,m+(o.ic||''))+D(c,'none',2))};
g.tabak=(x,y,a,b,f='#fff',ic='')=>G(x,y,1,g.golge(4,b*.5,a*.95,b*.75)+S(`M${-a},0C${-a*.8},${b*.95} ${-a*.45},${b*1.18} 0,${b*1.18}C${a*.45},${b*1.18} ${a*.8},${b*.95} ${a},0Z`,koy(f,.9),-8,0)+E(0,0,a,b,f)+E(0,2,a*.76,b*.74,koy(f,.95),1.8)+ic);
// yumruk: kol yukarıdan (0,-) gelir, parmaklar altta
g.yum=(x,y,a,sc,kf='#6BAF5B',o={})=>rot(a,(o.kol===0?'':S(`M-25,${-(o.L||260)}H25L23,-40H-23Z`,kf,-8,0)+RS(-27,-50,54,18,koy(kf,1.08),5))+S('M-21,-34H21C25,-22 33,-16 33,-2V18H-33V-2C-33,-16 -25,-22 -21,-34Z',TEN,-5,0,2.6,TK)+[0,1,2,3].map(i=>RS(-33+i*16.5,4-(i==1||i==2?3:0),16.5,30+(i==1||i==2?4:0),TEN,8,-3,-3,2.4)).join('')+S('M33,-6C44,2 44,20 34,26C26,28 18,24 14,18C20,16 24,8 24,0Z',TEN,-3,-2,2.4),x,y,sc);
// eğik dökülen damla/ su
g.damla=(x,y,sc=1,f='#6DB9E4')=>G(x,y,sc,S('M0,-16C8,-4 11,2 11,8A11,11 0 0 1 -11,8C-11,2 -8,-4 0,-16Z',f,-3,-2,2.2/sc));
g.dalga=(x,y,w,c='#fff')=>ln(`M${x},${y}q${w/8},${-w/16} ${w/4},0t${w/4},0t${w/4},0t${w/4},0`,2.6,c);
g.fayans=(w,h,f='#EAF3F0',b=62)=>{let q=R(0,0,w,h,f,0,0),d='';for(let y=b;y<h;y+=b)d+=`M0,${y}H${w}`;for(let y=0,i=0;y<h;y+=b,i++)for(let x=(i%2)*b*.6+b*.6;x<w;x+=b*1.2)d+=`M${x},${y}V${Math.min(h,y+b)}`;return q+ln(d,1.8,koy(f,.87))};
g.tezgah=(w,h,y,d,f='#D9A265',a='#F2EBDD',o={})=>R(0,y,w,d,f,0,0)+g.nok(o.n??70,0,y+4,w,y+d,koy(f,.86),9,2.4)+ln(`M0,${y}H${w}`)+R(-5,y+d,w+10,18,koy(f,.82),0)+(y+d+18<h?R(0,y+d+18,w,h,a,0,0)+say(Math.ceil(w/(o.kw||225)),i=>RS(i*(o.kw||225)+12,y+d+32,(o.kw||225)-24,220,koy(a,.97),6)+R(i*(o.kw||225)+(o.kw||225)/2-26,y+d+46,52,9,'#9AA3AB',4,2)):'');
// baş üstü ekleri: kişiyle aynı x,y,s
const ALT={};g.bas=(x,y,sc,b,svg,f)=>`<g transform="translate(${x},${y}) scale(${(f?-1:1)*sc},${sc}) translate(0,${b?-504:-356})">${svg}</g>`;
g.baret=(f='#fff')=>S('M-52,-20C-54,-88 54,-88 52,-20Z',f)+S('M-10,-78H10L14,-22H-14Z',f,-3,0,2.2)+S('M-62,-16Q0,-40 62,-16Q58,-6 0,-14Q-58,-6 -62,-16Z',koy(f,.93));
g.asci=()=>S('M-44,-34V-66C-84,-78 -70,-122 -32,-112C-18,-140 20,-140 34,-112C72,-120 82,-78 44,-66V-34Q0,-50 -44,-34Z','#FFFFFF',-6,-5,2.6,'#DCE3E8')+ln('M-44,-54Q0,-70 44,-54M-18,-68V-88M12,-70V-92',2.2);
g.parti=(f='#EE8F3F')=>{const d='M-30,-50L4,-128L36,-48Q4,-62 -30,-50Z';return S(d,f)+clip(d,[[-4,-62],[14,-72],[2,-88],[20,-56],[-18,-52],[6,-108]].map((p,i)=>O(p[0],p[1],6,i%2?'#4F8FCB':'#fff',0)).join(''))+D(d)+S('M4,-116l-16,-10l12,-2l4,-14l5,14l13,1l-10,9Z','#F5C842',0,0,2.2)};
g.gol=(x,y,a,b,f='#A9DBF2',o={})=>G(x,y,1,D(`M${-a},${b*.1}C${-a*1.02},${-b*.7} ${-a*.5},${-b*.7} ${-a*.3},${-b*.86}C0,${-b*1.2} ${a*.3},${-b*.8} ${a*.55},${-b*.86}C${a*.95},${-b*.8} ${a*1.05},${-b*.1} ${a*.92},${b*.2}C${a*.95},${b*.8} ${a*.4},${b*.8} ${a*.15},${b}C${-a*.2},${b*1.05} ${-a*.4},${b*.7} ${-a*.65},${b*.75}C${-a*.95},${b*.7} ${-a},${b*.5} ${-a},${b*.1}Z`,f)+(o.par===0?'':ln(`M${-a*.6},${-b*.1}q${a*.2},${-b*.25} ${a*.45},${-b*.2}M${a*.2},${b*.4}q${a*.2},${b*.05} ${a*.4},${-b*.15}`,3,'#fff')));
const W=2.6;
const kos=async(l)=>{const q=process.argv[2];const L=Object.entries(l).filter(([a])=>!q||new RegExp(q).test(a));await n.basla(async()=>{for(const[a,v]of L){const[w,h,t]=v();if(/NaN|undefined/.test(t))console.log('!!',a,t.match(/.{80}(NaN|undefined).{40}/)?.[0]);await global.pg.setContent(`<style>*{margin:0}svg{display:block;font-family:'DejaVu Sans'}</style><svg xmlns="http://www.w3.org/2000/svg" width="${w}" height="${h}" viewBox="0 0 ${w} ${h}">${t}</svg>`);await(await global.pg.$('svg')).screenshot({path:`/tmp/w/ciz/s14/png/FB.3.4.${a}_y.png`})}})};
module.exports={...k,g,say,kos,CM};
