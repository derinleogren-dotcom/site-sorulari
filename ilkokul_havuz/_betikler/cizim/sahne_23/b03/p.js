const L=require('./ortak.js');const{K,C,R,O,E,D,G,T,N,pat,defs}=L;
let id=0;
const ell=(x,y,a,b=a)=>`M${x-a},${y}A${a},${b} 0 1 1 ${x+a},${y}A${a},${b} 0 1 1 ${x-a},${y}Z`;
// iki ton: ana renk + kenarda koyu hilal
const ton=(d,f,f2,dx=-8,dy=-6,sw=3)=>{const k='t'+(++id);return `<clipPath id="${k}"><path d="${d}"/></clipPath><path d="${d}" fill="${f2}"/><g clip-path="url(#${k})"><path d="${d}" fill="${f}" transform="translate(${dx},${dy})"/></g>`+D(d,'none',sw)};
const kirp=(d,s)=>{const k='t'+(++id);return `<clipPath id="${k}"><path d="${d}"/></clipPath><g clip-path="url(#${k})">${s}</g>`};
const gl=(x,y,a,b=a*.22,o=.17)=>`<ellipse cx="${x}" cy="${y}" rx="${a}" ry="${b}" fill="#2a2a2a" fill-opacity="${o}"/>`;
const ro=(x,y,a,s,c)=>`<g transform="translate(${x},${y}) rotate(${a}) scale(${s})">${c}</g>`;
const ay=(x,y,s,c)=>`<g transform="translate(${x},${y}) scale(${-s},${s})">${c}</g>`;
const ln=(d,w=3,c=K)=>D(d,'none',w,c);
const limb=(d,w,c)=>ln(d,w+5.5,K)+ln(d,w,c);
const rnd=s=>()=>(s=(s*16807)%2147483647)/2147483647;
const dizi=(n,f)=>{const s=[...Array(n)].map((_,i)=>f(i)).join('');return Object.assign(new String(s),{join:()=>s})};
// ---------- zeminler
const tutam=(n,x0,y0,x1,y1,c='#6FA653',sd=7)=>{const r=rnd(sd);return dizi(n,()=>{const x=x0+r()*(x1-x0),y=y0+r()*(y1-y0);return ln(`M${x|0},${y|0}l-5,-11m5,11l1,-14m-1,14l7,-10`,2.4,c)})};
const cimen=(W,H,y,c='#BFE0A2',c2='#A6D084')=>D(`M-5,${y}Q${W*.3},${y-16} ${W*.6},${y}T${W+5},${y-6}V${H+5}H-5Z`,c,2.5)+D(`M-5,${y+(H-y)*.55}Q${W*.4},${y+(H-y)*.4} ${W+5},${y+(H-y)*.62}V${H+5}H-5Z`,c2,0);
const bulut=(x,y,s=1)=>G(x,y,s,D('M-60,20 C-86,18 -82,-14 -54,-12 C-48,-42 -4,-44 6,-22 C26,-38 58,-22 52,-4 C78,-4 80,20 56,20Z','#fff',2.5));
const gunes=(x,y,r=34)=>dizi(12,i=>{const a=i*Math.PI/6;return ln(`M${x+Math.cos(a)*(r+9)},${y+Math.sin(a)*(r+9)}L${x+Math.cos(a)*(r+22)},${y+Math.sin(a)*(r+22)}`,4,'#E0A21F')})+O(x,y,r,'#F9D65B');
const gok=(W,H,c='#D6EDF8')=>R(0,0,W,H,c,0,0);
const tahta=(x,y,w,h,n,f='#E3BF8C',c='#C49A62',sd=3)=>{const r=rnd(sd),a=h/n;let s=R(x,y,w,h,f,0,0);for(let i=0;i<n;i++){if(i)s+=ln(`M${x},${y+i*a}H${x+w}`,2.5,c);for(let j=0;j<3;j++){const q=x+r()*w*.8,z=y+i*a+a*(.25+.5*r()),l=60+r()*120;s+=ln(`M${q|0},${z|0}q${l/2|0},${r()>.5?-5:5} ${l|0},0`,1.8,c)}}return s};
const tahtaDik=(x,y,w,h,n,f,c)=>{let s=R(x,y,w,h,f,0,0);for(let i=1;i<n;i++)s+=ln(`M${x+i*w/n},${y}V${y+h}`,2.5,c);return s};
const kum=(W,H,f='#F6DFA4',sd=5)=>{const r=rnd(sd);return R(0,0,W,H,f,0,0)+dizi(110,()=>O((r()*W)|0,(r()*H)|0,1.4+r()*1.6,'#D9B869',0))};
// yandan-üstten masa: üst yüz y1..y2, ön kenar
const masa=(W,H,y1,y2,f='#DDB27A',f2='#B98A52',pay=50,ek=1)=>{const d=`M${pay},${y1}H${W-pay}L${W-6},${y2}H6Z`;let s='';if(ek)s+=R(40,y2+24,34,H,f2,0)+R(W-74,y2+24,34,H,f2,0);s+=D(d,f)+[.25,.5,.75].map(k=>ln(`M${pay-(pay-6)*k},${y1+(y2-y1)*k}H${W-pay+(pay-6)*k}`,2,f2)).join('')+R(4,y2,W-8,28,f2,3);return s};
// ---------- kişi: yüz merkezi 0,0; ayak y=345 (yetişkin +bo)
const TEN='#F3CBA3',TEN2='#E3B086';
function bas(o){const h=o.sac||'#4A352A',s=o.stil||'kisa',[bx,by]=o.bak||[0,0];let a='',b='';
 if(s=='uzun')a+=ton('M-50,-20 C-52,-78 52,-78 50,-20 C54,20 62,50 56,84 Q0,96 -56,84 C-62,50 -54,20 -50,-20Z',h,h);
 if(s=='kut')a+=D('M-50,-20 C-52,-76 52,-76 50,-20 L56,32 C40,44 -40,44 -56,32Z',h);
 if(s=='topuz')a+=O(0,-62,20,h);
 if(s=='kuyruk')a+=D('M30,-40 C70,-60 88,-20 74,30 C70,44 58,40 58,26 C60,0 50,-10 34,-16Z',h)+D('M34,-40l12,-10l4,18Z',o.toka||C.kir,2.5);
 if(s=='orgu')for(const k of[-1,1]){for(const y of[14,34,54])a+=E(k*54,y,12,13,h,2.5);a+=O(k*54,69,7,o.toka||C.kir,2)}
 b+=D('M-16,34V64Q0,76 16,64V34Z',TEN2,2.5);
 if(s=='yemeni'){b+=ton('M-52,6 C-66,-78 66,-78 52,6 C50,44 28,66 0,68 C-28,66 -50,44 -52,6Z',o.sapka,o.sapka2,-6,-5);
  b+=[[-34,-38],[-12,-54],[14,-54],[36,-36],[-45,-10],[46,-8],[-42,22],[42,22],[-24,50],[24,50]].map(([x,y])=>dizi(5,i=>O(x+5.5*Math.cos(i*1.257),y+5.5*Math.sin(i*1.257),3.6,'#fff',0))+O(x,y,3,C.sar,0)).join('')+D('M-14,64L-30,92L-4,74L14,94L12,64Z',o.sapka2,2.5)+E(0,4,35,41,TEN)}
 else{b+=E(-43,2,8,11,TEN,2.5)+E(43,2,8,11,TEN,2.5)+D('M0,-52 C30,-52 44,-28 43,-2 C42,28 22,46 0,46 C-22,46 -42,28 -43,-2 C-44,-28 -30,-52 0,-52Z',TEN);
 if(s=='kasket')b+=D('M-45,6 L-44,-22 L-34,-22 L-37,4Z M45,6 L44,-22 L34,-22 L37,4Z',h,2)+ton('M-48,-22 C-52,-74 52,-74 48,-22Z',o.sapka,o.sapka2)+D('M-54,-20 C-30,-34 30,-34 54,-20 C36,-8 -36,-8 -54,-20Z',o.sapka2);
 else if(s=='hasir')b+=D('M-45,8 L-45,-22 L-34,-22 L-37,6Z M45,8 L45,-22 L34,-22 L37,6Z',h,2)+E(0,-26,80,17,'#EBCB7C')+ton('M-40,-28 C-42,-80 42,-80 40,-28 Q0,-16 -40,-28Z','#F2D88F','#DDB85F')+D('M-40,-38Q0,-25 40,-38L40,-28Q0,-15 -40,-28Z',o.serit||C.kir,2.5)+ln('M-70,-26Q-50,-18 -30,-16M70,-26Q50,-18 30,-16',2,'#B98F3A');
 else if(s=='uzun'||s=='kut'||s=='orgu'||s=='kuyruk'||s=='topuz')b+=D('M-46,2 C-56,-74 56,-74 46,2 C40,-10 34,-26 26,-34 C8,-20 -20,-22 -30,-30 C-36,-18 -42,-8 -46,2Z',h);
 else b+=D('M-46,0 C-56,-46 -34,-66 -8,-62 C4,-72 50,-68 46,0 C42,-10 40,-22 32,-32 C16,-24 -8,-28 -20,-36 C-26,-24 -40,-18 -46,0Z',h);
 if(o.toka&&s!='orgu'&&s!='kuyruk')b+=O(32,-38,7,o.toka,2.5)}
 let y=O(-16,0,4.6,'#222',0)+O(16,0,4.6,'#222',0)+ln('M-23,-13q7,-6 14,-1M23,-13q-7,-6 -14,-1',2.6,o.kas||'#4A352A')+ln('M-2,9q3,3 5,-1',2.3,'#B9805A')+E(-27,14,7,4.5,'#EFA98D',0)+E(27,14,7,4.5,'#EFA98D',0);
 y+=o.biyik?D('M-24,21 C-14,11 -4,13 0,16 C4,13 14,11 24,21 C12,26 4,23 0,21 C-4,23 -12,26 -24,21Z',h,2)+ln('M-8,29Q0,34 8,29',2.5):D('M-13,19Q0,25 13,19Q8,33 0,33Q-8,33 -13,19Z','#fff',2.5);
 return[a,b+G(bx,by,1,y)]}
const koyu={};
function kisi(x,yf,h,o={}){const bo=o.bo||0,tot=400+bo,s=h/tot,g=o.ust||C.mav,g2=o.ust2||'#3E76AC',[a,b]=bas(o),alt=o.alt||'#5A6C8C',al2=o.alt2||alt,ay=o.ay||'#5B4636';
 const kl=o.kol||{},P=k=>k=='l'?(kl.l||[-64,142,-60,198]):(kl.r||[64,142,60,198]);
 const kol=k=>{const m=k=='l'?-1:1,[ex,ey,hx,hy]=P(k),d=`M${m*42},84Q${ex},${ey} ${hx},${hy}`;const t=o.uzunkol?.86:.42;
  // kısa kol: eğrinin ilk bölümü
  const q=(t)=>{const X=(1-t)**2*m*42+2*t*(1-t)*ex+t*t*hx,Y=(1-t)**2*84+2*t*(1-t)*ey+t*t*hy;return[X,Y]};const c=[(1-t)*m*42+t*ex,(1-t)*84+t*ey],e=q(t);
  const d2=`M${m*42},84Q${c} ${e}`;const u=Math.atan2(hy-ey,hx-ex);
  return ln(d,23.5,K)+O(hx+5*Math.cos(u),hy+5*Math.sin(u),12.5,o.eldiven||TEN,2.8)+ln(d,18,TEN)+(ln(d2,31,K)+ln(d2,25.5,g))+(o.uzunkol?'':ln('M0,0',0))};
 let bac='',govde='';
 const yb=335+bo;
 if(o.bacak=='zip')bac+=[-1,1].map(m=>limb(`M${m*25},225Q${m*52},262 ${m*34},300`,19,TEN)+D(`M${m*24},296L${m*46},300L${m*50},318Q${m*34},326 ${m*20},316Z`,ay)).join('')+D('M-46,176 H46 L56,246 H8 L0,216 L-8,246 H-56Z',alt);
 else if(!o.otur){
  if(o.etek){bac+=limb(`M-22,240V${yb-8}`,17,TEN)+limb(`M22,240V${yb-8}`,17,TEN)}
  else if(o.sort){bac+=limb(`M-25,230V${yb-8}`,19,TEN)+limb(`M25,230V${yb-8}`,19,TEN)+D('M-46,176 H46 L52,256 H5 L0,218 L-5,256 H-52Z',alt)}
  else bac+=D(`M-46,176 H46 L46,${yb} H7 L0,222 L-7,${yb} H-46Z`,alt)+ln('M0,222V196',2.2);
  bac+=[-1,1].map(m=>D(`M${m*10},${yb+10}V${yb-8}H${m*38}Q${m*42},${yb-4} ${m*50},${yb-2}Q${m*56},${yb+10} ${m*50},${yb+10}Z`,ay)).join('')}
 if(o.otur=='bagdas'){bac+=limb('M34,196Q92,214 62,232L-30,238',30,alt)+limb('M-34,196Q-92,214 -62,232L30,238',30,alt)+E(40,244,21,11,ay)+E(-40,244,21,11,ay)}
 if(o.otur=='diz'){bac+=D('M-50,170H50Q62,206 54,222H8L0,206L-8,222H-54Q-62,206 -50,170Z',alt)+ton('M-54,214 H-6 Q-2,246 -30,248 Q-58,246 -54,214Z',TEN,TEN2)+ton('M54,214 H6 Q2,246 30,248 Q58,246 54,214Z',TEN,TEN2)}
 const gd='M-18,56 C-42,58 -54,70 -56,92 L-48,196 Q0,204 48,196 L56,92 C54,70 42,58 18,56 Q0,72 -18,56Z';
 govde+=ton(gd,g,g2,-10,-2);
 if(o.cizgi)govde+=kirp(gd,dizi(5,i=>R(-60,84+i*24,120,9,o.cizgi,0,0)))+D(gd,'none');
 if(o.kare)govde+=kirp(gd,dizi(6,i=>R(-60,66+i*24,120,7,o.kare,0,0)+R(-56+i*22,50,6,160,o.kare,0,0)))+D(gd,'none');
 if(o.etek)govde+=ton(o.otur?'M-47,150 C-60,190 -100,210 -92,246 Q0,262 92,246 C100,210 60,190 47,150Z':'M-47,150 L-70,262 Q0,276 70,262 L47,150Z',o.etek,o.etek2||g2,-10,-3)+ln(o.otur?'M-20,190Q-36,220 -38,246M20,190Q36,220 38,246':'M-16,190L-24,256M16,190L24,256',2.2);
 if(o.yelek)govde+=D('M-30,57 C-46,60 -54,72 -56,92 L-48,196 Q-26,200 -12,200 V120Z M30,57 C46,60 54,72 56,92 L48,196 Q26,200 12,200 V120Z',o.yelek);
 if(o.tulum)govde+=D('M-30,196V122H30V196Z',o.tulum)+ln('M-30,124L-34,62M30,124L34,62',12,K)+ln('M-30,124L-34,62M30,124L34,62',7,o.tulum)+O(-28,126,4,C.sar,2)+O(28,126,4,C.sar,2)+R(-14,140,28,24,o.tulum,3,2.5);
 if(o.yaka)govde+=D('M-18,56L-4,82L0,68L4,82L18,56Q0,70 -18,56Z',o.yaka,2.5);
 if(o.onluk)govde+=D('M-34,196 L-30,96 H30 L34,196Z',o.onluk)+ln('M-30,98L-24,62M30,98L24,62',5,o.onluk);
 return G(x,yf-(o.otur?250:345+bo)*s,s,a+(o.arka||'')+bac+govde+b+(o.kolsuz?'':kol('l')+kol('r'))+(o.on||''))}
module.exports={...L,ell,ton,kirp,gl,ro,ay,ln,limb,rnd,dizi,tutam,cimen,bulut,gunes,gok,tahta,tahtaDik,kum,masa,kisi,TEN,TEN2};
