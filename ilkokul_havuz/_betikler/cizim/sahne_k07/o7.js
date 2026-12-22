const D0='/home/user/site-sorulari/ilkokul_havuz/_betikler/cizim/';const Q=require(D0+'kisi.js'),A=require(D0+'arkaplan.js');
const{K,D,R,E,O,G,T,ln,rot,mir,koy,clip,S,rr,el,RS,ES,limb,ik,scal,kisi,parcalar,nokta}=Q;
let un=0;const uz=s=>{const p='z'+(++un)+'_';return s.replace(/id="([^"]+)"/g,(_,a)=>`id="${p}${a}"`).replace(/url\(#([^)]+)\)/g,(_,a)=>`url(#${p}${a})`)};
const sar=m=>new Proxy(m,{get:(t,k)=>typeof t[k]=='function'?(...a)=>uz(t[k](...a)):t[k]});
const N=sar(require(D0+'sahne_01/nes.js')),O2=sar(require(D0+'sahne_02/o.js')),H2=sar(require(D0+'sahne_02/h.js')),H5=sar(require(D0+'sahne_05/hay.js')),B=sar(require(D0+'sahne_12/kod/o_.js'));
const go=(x,y,a,b=a*.14)=>E(x,y,a,b,'#000',0,'opacity=".14"');
const pan=(x,y,w,h,k,ic)=>A.panel(x,y,w,h,`<g transform="scale(${k})">${ic}</g>`);
// yan yana n panel; f(i)->svg sanal ölçüde (w/k,h/k)
const yan=(n,h,k,f,o={})=>{const g=o.g||14,W=o.W||900,w=(W-g*(n-1)-8)/n,et=o.et;const H=h+8+(et?50:0);return[W,H,R(0,0,W,H,'#fff',0,0)+[...Array(n)].map((_,i)=>pan(4+i*(w+g),4,w,h,k,f(i,w/k,h/k))+(et?T(4+i*(w+g)+w/2,h+44,et[i],o.pt||30):'')).join('')]};
const flip=(x,y,s)=>`<g transform="translate(${x},${y}) scale(-1,1)">${s}</g>`;
const dal=(w,y,n,sd=3,c='#fff')=>{const r=A.rast(sd);let q='';for(let i=0;i<n;i++){const x=r()*w,b=y[0]+r()*(y[1]-y[0]),l=16+r()*22;q+=ln(`M${x},${b}q${l/2},-7 ${l},0t${l},0`,2.4,c)}return q};
// plaj: gök, deniz, kumsal
const plaj=(w,h,o={})=>{const u=o.ufuk||h*.3,k=o.kum||h*.52,s=o.s||'#5FB0DA',f=o.f||'#F3DDA5';return R(0,0,w,h,o.gok||'#CDEBFA',0,0)+(o.bulut||[[w*.25,u*.4,.7],[w*.8,u*.6,.5]]).map(b=>A.bulut(...b)).join('')+R(-5,u,w+10,h,s,0,2.4)+dal(w,[u+14,k-14],o.n||9,o.sd||3)+D(`M-5,${k}C${w*.2},${k-16} ${w*.35},${k+14} ${w*.55},${k}S${w*.85},${k-14} ${w+5},${k+4}V${h+5}H-5Z`,f,0)+ln(`M-5,${k}C${w*.2},${k-16} ${w*.35},${k+14} ${w*.55},${k}S${w*.85},${k-14} ${w+5},${k+4}`,11,'#fff')+ln(`M-5,${k+7}C${w*.2},${k-9} ${w*.35},${k+21} ${w*.55},${k+7}S${w*.85},${k-7} ${w+5},${k+11}`,2.2,'#B99C5F')+(()=>{const r=A.rast(o.sd||5);let q='';for(let i=0;i<34;i++)q+=O(r()*w,k+24+r()*(h-k-24),1.6,koy(f,.78),0);return q})()};
const kapiAcik=(x,y,w,h,o={})=>{const f=o.f||'#B97F48',yn=o.yon||1,d=w*.55;return R(x-9,y-h-9,w+18,h+9,'#fff',2)+R(x,y-h,w,h,o.ic||'#8FA6B5',1)+(o.icSvg?clip(rr(x,y-h,w,h,1),o.icSvg):'')+(yn>0?D(`M${x+w},${y-h}L${x+w+d},${y-h+16}V${y+22}L${x+w},${y}Z`,f)+D(`M${x+w+d*.2},${y-h*.88}L${x+w+d*.8},${y-h*.86}V${y-h*.52}L${x+w+d*.2},${y-h*.54}ZM${x+w+d*.2},${y-h*.42}L${x+w+d*.8},${y-h*.4}V${y-h*.02}L${x+w+d*.2},${y-h*.08}Z`,koy(f,.9),2)+O(x+w+d*.88,y-h*.45,4.5,'#F5C842',2):D(`M${x},${y-h}L${x-d},${y-h+16}V${y+22}L${x},${y}Z`,f)+D(`M${x-d*.2},${y-h*.88}L${x-d*.8},${y-h*.86}V${y-h*.52}L${x-d*.2},${y-h*.54}ZM${x-d*.2},${y-h*.42}L${x-d*.8},${y-h*.4}V${y-h*.02}L${x-d*.2},${y-h*.08}Z`,koy(f,.9),2)+O(x-d*.88,y-h*.45,4.5,'#F5C842',2))};
// tavan lambası: x, sarkma uzunluğu
const avize=(x,y,yan_,k=1)=>ln(`M${x},0V${y}`,3.4)+(yan_?[...Array(7)].map((_,i)=>{const a=(-75+i*25)/57.3;return ln(`M${x+Math.sin(a)*58*k},${y+34*k+Math.cos(a)*46*k}L${x+Math.sin(a)*86*k},${y+34*k+Math.cos(a)*74*k}`,5,'#F2A93B')}).join(''):'')+G(x,y,k,O(0,42,17,yan_?'#FFE46B':'#D5DADF')+S('M-14,0H14L46,38Q0,50 -46,38Z','#D94B45'));
// kedi yavrusu: oturan, gri. 0,0 taban
const kedicik=(f='#A9B1B8',k=1,g='acik')=>G(0,0,k,S('M22,-4C46,-2 54,-24 46,-40C42,-46 34,-42 36,-34C40,-24 32,-16 20,-18Z',f,-2,-2,2.2)+S('M-24,0C-32,-26 -20,-48 0,-48C20,-48 32,-26 24,0Z',f,-4,-2,2.4)+D('M-9,0C-14,-18 -8,-34 0,-34C8,-34 14,-18 9,0Z','#fff',0)+S('M-26,-58L-28,-86L-12,-76Q0,-80 12,-76L28,-86L26,-58C26,-42 12,-36 0,-36C-12,-36 -26,-42 -26,-58Z',f,-3,-2,2.4)+D('M-24,-78L-22,-68L-15,-73ZM24,-78L22,-68L15,-73Z','#F0B3B3',0)+(g=='kapa'?ln('M-15,-59q5,5 10,0M5,-59q5,5 10,0',2.4):O(-10,-60,4.4,'#2a2a2a',0)+O(10,-60,4.4,'#2a2a2a',0)+O(-8.6,-61.8,1.5,'#fff',0)+O(11.4,-61.8,1.5,'#fff',0))+D('M-3,-52H3L0,-49Z','#E0857C',1.4)+ln('M0,-49V-46M0,-46q-4,4 -7,1M0,-46q4,4 7,1M-18,-52l-16,-3M-18,-49l-15,3M18,-52l16,-3M18,-49l15,3',1.7)+ln('M-5,-76v8M0,-77v9M5,-76v8',2,koy(f,.7))+ES(-10,-3,9,6,f,-1,-1,2)+ES(10,-3,9,6,f,-1,-1,2));
const kova=(x,y,k=1,f='#4F8FCB',d='')=>G(x,y,k,ln('M-30,-58C-34,-96 34,-96 30,-58',4)+S('M-32,-58H32L24,0Q0,8 -24,0Z',f)+E(0,-58,32,9,koy(f,.65))+d+ln('M-28,-34Q0,-26 28,-34',2,koy(f,.7)));
const bardak=(x,y,k=1,su,c='#8CCBEE')=>G(x,y,k,D('M-20,-62H20L15,0Q0,5 -15,0Z','#EAF6FB')+(su?D(`M${-20+5*(1-su)},${-62*su}H${20-5*(1-su)}L15,0Q0,5 -15,0Z`,c,0):'')+D('M-20,-62H20L15,0Q0,5 -15,0Z')+E(0,-62,20,4.5,'#fff',2)+ln('M-11,-50L-8,-12',2.4,'#fff'));
const surahi=(x,y,k=1,su=.7,c='#8CCBEE')=>{const d='M-26,-104H26L30,-88C40,-60 42,-20 32,0Q0,8 -32,0C-42,-20 -40,-60 -30,-88Z';return G(x,y,k,ln('M34,-80C72,-84 70,-18 38,-20',11)+ln('M34,-80C72,-84 70,-18 38,-20',6,'#DDF0F7')+D(d,'#EAF6FB')+clip(d,R(-60,-100*su,120,110,c,0,0)+ln(`M-60,${-100*su}H60`,2,koy(c,.8)))+D(d)+D('M-26,-104L-38,-112L-24,-94Z','#EAF6FB')+ln('M-22,-74C-28,-54 -28,-34 -24,-18',3,'#fff'))};
const top_=(x,y,r,c='#EE8F3F')=>go(x,y+r,r)+G(x,y,1,uz(N.topr(r,c)));
const kagit=(w,h,ic='',f='#fff')=>R(-w/2,-h/2,w,h,f,2)+ic;
const satir=(w,n,y0,a,c='#8E979F')=>ln([...Array(n)].map((_,i)=>`M${-w/2},${y0+i*a}h${w*(.72+.28*((i*7%5)/4))}`).join(''),2.4,c);
const kalemy=(L=90,f='#F5C842')=>D(`M-5,0L0,-13L5,0V${L}H-5Z`,f,2)+D('M-5,0L0,-13L5,0Z','#F3D9B1',1.6)+R(-5,L,10,9,'#EE9AA8',2,1.8);
const sweat=(x,y,k=1)=>G(x,y,k,D('M0,-10Q-8,2 0,6Q8,2 0,-10Z','#8FCBEA',1.7));
const kitapAcik=(x,y,k=1,c='#D94B45',o={})=>G(x,y,k,D('M-62,8L-52,-24Q-26,-34 0,-22Q26,-34 52,-24L62,8Q30,0 0,10Q-30,0 -62,8Z',c)+D('M-56,3L-48,-24Q-24,-32 0,-20V6Q-28,-4 -56,3ZM56,3L48,-24Q24,-32 0,-20V6Q28,-4 56,3Z','#fff',2)+ln('M-42,-16q18,-6 34,0M-44,-7q20,-6 36,1M8,-16q18,-6 34,0M8,-6q18,-6 36,-1',1.8,'#8E979F'));
const kitap=(w,h,f)=>RS(-w/2,-h/2,w,h,f,3,-3,-3)+ln(`M${-w/2+9},${-h/2}V${h/2}`,2.2,koy(f,.65))+R(-w/2+17,-h/2+10,w-26,h*.26,'#fff',2,1.8);
const cetvel=(L=170,w=24)=>RS(-L/2,-w/2,L,w,'#F5C842',2,0,-4)+ln([...Array(Math.floor(L/10)-1)].map((_,i)=>`M${-L/2+10+i*10},${-w/2}v${i%5==4?12:7}`).join(''),1.7);
const kalemtras=(k=1,f='#D94B45')=>G(0,0,k,D('M-20,-10L-12,-20H22L14,-10Z',koy(f,1.2),2.2)+RS(-20,-10,34,20,f,2,-2,-2,2.2)+D('M14,-10L22,-20V0L14,10Z',koy(f,.8),2.2)+O(18,-5,4.4,'#3a3a3a',0)+D('M-13,-17H7L3,-12H-16Z','#DDE3E8',1.8)+O(-4,-14.5,1.6,'#555',0));
const silgi=(f='#EE9AA8',k=1)=>G(0,0,k,D('M-22,-6L-14,-15H24L17,-6Z',koy(f,1.12),2.2)+RS(-22,-6,39,14,f,3,-2,-2,2.2)+D('M17,-6L24,-15V0L17,8Z',koy(f,.8),2.2));
const kalemlik=(f='#4F8FCB',w=92)=>RS(-w/2,-34,w,34,f,14,-4,-4)+ln(`M${-w/2+10},-22H${w/2-14}`,5)+ln(`M${-w/2+10},-22H${w/2-14}`,2,'#F5E9B8')+RS(w/2-22,-26,14,9,'#F5C842',2,-1,-1,1.8);
const boyaKal=(L=90,f='#4FA34A',kirik)=>D(`M-6,0V${L}H6V0Z`,f,2)+R(-6,L-6,12,6,koy(f,.7),1,1.6)+(kirik?D('M-6,0L-4,-7L-1,-3L2,-9L4,-3L6,0Z','#F3D9B1',1.8):D('M-6,0L0,-16L6,0Z','#F3D9B1',1.8)+D('M-2,-11L0,-16L2,-11Z',f,1));
// yandan insan boyu masaya oturtma: yandan masa
const masaYan=(x0,x1,y,h,f='#D9A265',o={})=>go((x0+x1)/2,y+2,(x1-x0)/2,7)+[x0+14,x1-28].map(a=>RS(a,y-h+10,14,h-10,koy(f,.86),1,-3,0)).join('')+RS(x0,y-h,x1-x0,16,f,3,0,-5);
// öğrenci sırası (öne bakan) + arkada çocuk: o kişi, sx sıra ortası
const siradaki=(x,y,o,w=150,H=92,ust='')=>{const p=parcalar({x,y:y-14,s:.74,durus:'otur',otur:92,golge:false,dirsek:'asagi',...o});return p.arka+p.govde+p.bas+A.sira(x,y,w,H,o.siraR)+ust+p.kol};
const top5=(r)=>uz(N.top(r));
const kova2=kova;
const bisikletR=(f,s)=>B.bisiklet(f,s);
const kelebekler=0;
const ucurtma=(k=1,f='#F5C842',g='#D94B45',o={})=>G(0,0,k,D('M0,-62L44,-8L0,70L-44,-8Z',f)+D('M0,-62L44,-8H0ZM0,70L-44,-8H0Z',o.duz?koy(f,.86):g,0)+D('M0,-62L44,-8L0,70L-44,-8Z')+ln('M0,-62V70M-44,-8H44',2.2)+ln('M0,70C-18,92 16,108 -4,130C-14,146 10,158 2,172',2.6)+[[-4,96,20],[6,122,-20],[-4,150,30]].map(([x,y,a])=>rot(a,D('M0,0L-13,-8V8ZM0,0L13,-8V8Z',g,1.8),x,y)).join(''));
const TVkedi=(w,h)=>R(0,0,w,h,'#BFE5F7',0,0)+D(`M0,${h*.78}H${w}V${h}H0Z`,'#8CC56C',2)+G(w/2,h*.93,h/110,kedicik('#EE8F3F',1));
const tv=(x,y,w,h,ic)=>RS(x-w/2-w*.18+w*.18,y-54,w,54,'#A8733F',3)+ln(`M${x},${y-54}V${y}`)+O(x-10,y-27,3.5,'#F5C842',1.6)+O(x+10,y-27,3.5,'#F5C842',1.6)+R(x-24,y-66,48,12,'#33393e',2)+RS(x-w/2+6,y-66-h,w-12,h,'#33393e',5)+`<g transform="translate(${x-w/2+16},${y-56-h})">${clip(rr(0,0,w-32,h-20,3),ic(w-32,h-20))}${D(rr(0,0,w-32,h-20,3))}</g>`;
const saha=(w,h)=>R(0,0,w,h,'#5FB356',0,0)+[0,2,4].map(i=>R(i*w/6,0,w/6,h,'#6DC163',0,0)).join('')+ln(`M${w/2},0V${h}M${w*.05},${h*.06}H${w*.95}V${h*.94}H${w*.05}ZM${w*.05},${h*.28}h${w*.14}V${h*.72}h${-w*.14}M${w*.95},${h*.28}h${-w*.14}V${h*.72}h${w*.14}`,2.4,'#fff')+O(w/2,h/2,h*.17,'none',0)+`<circle cx="${w/2}" cy="${h/2}" r="${h*.17}" fill="none" stroke="#fff" stroke-width="2.4"/>`+[[.3,.35,'#D94B45'],[.4,.65,'#D94B45'],[.62,.3,'#F5C842'],[.7,.6,'#F5C842'],[.22,.6,'#D94B45'],[.55,.75,'#F5C842']].map(([a,b,c])=>O(w*a,h*b-8,3.4,'#F3C9A5',1.2)+R(w*a-4,h*b-5,8,9,c,2,1.2)).join('')+O(w*.5,h*.5,2.6,'#fff',1.2);
const domates=(x,y,k=1)=>G(x,y,k,uz(B.domates()));
const sepetO=(x,y,k,ic)=>G(x,y,k,ln('M-52,-46C-46,-124 46,-124 52,-46',8)+ln('M-52,-46C-46,-124 46,-124 52,-46',4,'#C99655')+E(0,-46,56,14,'#8A5F35')+(ic||'')+S('M-58,-46Q0,-26 58,-46L46,2Q0,12 -46,2Z','#C99655')+ln('M-54,-28Q0,-8 54,-28M-50,-12Q0,8 50,-12M-36,-38L-30,6M-14,-34L-12,8M14,-34L12,8M36,-38L30,6',2,'#8A5F35'));
module.exports={D0,Q,A,N,O2,H2,H5,B,uz,go,pan,yan,flip,dal,plaj,kapiAcik,avize,kedicik,kova,bardak,surahi,top_,kagit,satir,kalemy,sweat,kitapAcik,kitap,cetvel,kalemtras,silgi,kalemlik,boyaKal,masaYan,siradaki,top5,ucurtma,TVkedi,tv,saha,sepetO,bos:()=>({})};
