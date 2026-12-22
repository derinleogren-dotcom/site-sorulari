const s0=require('/home/user/site-sorulari/ilkokul_havuz/_betikler/cizim/sahne_06/kod/s.js');
const{C,K,R,O,E,D,G,T,ln,rot,koy,clip,S,rr,el,RS,ES,P,s,n}=s0;const e={};
e.golge=(x,y,a,b=a*.16,o=.15)=>E(x,y,a,b,'#000',0,`opacity="${o}"`);
// karton kesme şekil
e.kes=(d,f,k=5)=>`<path d="${d}" transform="translate(${k},${k+1})" fill="#000" opacity=".17"/>`+S(d,f,-4,-4);
e.kare=(x,y,a,f)=>e.kes(rr(x,y,a,a,1.5),f);
e.dik=(x,y,w,h,f)=>e.kes(rr(x,y,w,h,1.5),f);
e.dai=(x,y,r,f)=>e.kes(el(x,y,r,r),f);
e.uc=(p,f)=>e.kes('M'+p.map(q=>q.join(',')).join('L')+'Z',f);
// yapıştırma kâğıdı: masa üstünde
e.kagit=(w,h,f,masa,a,m=26,ic='')=>s.ahsap(w,h,masa,5,Math.round(w+h+a*10))+rot(a,`<rect x="${m-w/2+7}" y="${m-h/2+9}" width="${w-2*m}" height="${h-2*m}" fill="#000" opacity=".2"/>`+D(rr(m-w/2,m-h/2,w-2*m,h-2*m,2),f),w/2,h/2)+rot(a,`<g transform="translate(${-w/2},${-h/2})">${ic}</g>`,w/2,h/2);
// dikdörtgenler prizması: ön yüz sol alt x,y
e.kutu=(x,y,w,h,d,f,o={})=>{const a=o.a??d*.55,b=o.b??d*.5;return D(`M${x},${y-h}L${x+a},${y-h-b}H${x+w+a}L${x+w},${y-h}Z`,koy(f,1.1))+D(`M${x+w},${y-h}L${x+w+a},${y-h-b}V${y-b}L${x+w},${y}Z`,koy(f,.78))+R(x,y-h,w,h,f)};
// silindir dik (taban ortası)
e.sil=(x,y,r,h,f,u='#fff',o={})=>{const b=o.b||r*.26,d=`M${x-r},${y-h}V${y-b*0}A${r},${b} 0 0 0 ${x+r},${y}V${y-h}Z`;return S(d,f,-r*.35,0)+(o.ek?clip(d,o.ek):'')+E(x,y-h,r,b,u)+(o.ic?E(x,y-h,r*.84,b*.8,o.ic,2.2):'')};
// yatık silindir: sol ucu bize dönük
e.yat=(x,y,r,L,f,u,o={})=>{const b=o.b||r*.42;const d=`M${x},${y-2*r}H${x+L}A${b},${r} 0 0 1 ${x+L},${y}H${x}Z`;return S(d,f,0,-r*.5)+(o.ek?clip(d,o.ek):'')+E(x,y-r,b,r,u)+(o.ic?E(x,y-r,b*.8,r*.82,o.ic,2.2):'')};
e.koni=(x,y,r,h,f)=>S(`M${x-r},${y}L${x-3},${y-h}Q${x},${y-h-4} ${x+3},${y-h}L${x+r},${y}Q${x},${y+r*.32} ${x-r},${y}Z`,f,-r*.28,0);
// su bardağı
e.bar=(x,y,w,h,t,su='#8CCBEA')=>{const a=w/2,b=a*.76,q=a*.24;let z=D(`M${-a},${-h}L${-b},0Q0,${q*1.3} ${b},0L${a},${-h}Z`,'#EAF7FC',2.6,K,'fill-opacity=".78"');if(t){const hw=b+(a-b)*t,Y=-h*t;z+=D(`M${-hw},${Y}L${-b},-3Q0,${q*1.1-3} ${b},-3L${hw},${Y}Z`,su,0)+D(`M${hw*.5},${Y}L${b*.5},${q*.5}L${b},-3L${hw},${Y}Z`,koy(su,.88),0)+E(0,Y,hw,q*hw/a,koy(su,1.12),2)}
 z+=D(`M${-a},${-h}L${-b},0Q0,${q*1.3} ${b},0L${a},${-h}`)+E(0,-h,a,q,'none')+ln(`M${-a*.66},${-h*.72}L${-b*.68},${-h*.22}`,3.4,'#fff');return G(x,y,1,z)};
// ince belli
e.cay=(x,y,k=1,t=1,f='#B5482A')=>{const d='M-22,-74C-23,-54 -13,-46 -13,-34C-13,-22 -22,-18 -20,-6Q0,4 20,-6C22,-18 13,-22 13,-34C13,-46 23,-54 22,-74Z';return G(x,y,k,ES(0,0,36,9,'#fff',-3,-2)+D(d,'#EDF7FB')+(t?clip(d,R(-30,-66,60,70,f,0,0)+R(6,-66,30,70,koy(f,.82),0,0))+E(0,-66,21.5,5,koy(f,1.18),2):'')+D(d)+E(0,-74,22,5.4,t?'none':'#F8FCFD')+ln('M-13,-60Q-13,-50 -8,-42',2.6,'#fff'))};
// sürahi: taban ortası, ağzı solda, kulp sağda
const JD='M-40,-168C-36,-128 -62,-100 -62,-48C-62,-12 -52,0 -40,0H40C52,0 62,-12 62,-48C62,-100 36,-128 40,-168Z';
e.sur=(x,y,k=1,t=0,a=0,o={})=>{let z=ln('M42,-140C104,-150 108,-44 60,-40',14)+ln('M42,-140C104,-150 108,-44 60,-40',8,'#DDEEF5')+D(JD,'#E6F5FB',2.6,K,'fill-opacity=".72"');if(t)z+=clip(JD,rot(-a,o.su||(R(-200,-168*t+(o.dy||0),400,400,'#8CCBEA',0,0)+ln(`M-200,${-168*t+(o.dy||0)}H200`,2.4))));
 z+=D(JD)+D('M-58,-176L-36,-168Q0,-158 40,-168Q20,-180 -10,-180Q-36,-184 -58,-176Z',t>=1&&!a?'#A9DBF2':'#F6FBFD')+ln('M-44,-84Q-50,-60 -46,-34',4,'#fff');return `<g transform="translate(${x},${y}) scale(${(o.f?-1:1)*k},${k}) rotate(${a})">${z}</g>`};
// termos: taban ortası
e.term=(x,y,k=1,kap=1,f='#B9C1C8',o={})=>G(x,y,k,S('M-42,-6V-168C-42,-186 -30,-190 -28,-200H28C30,-190 42,-186 42,-168V-6Q42,0 36,0H-36Q-42,0 -42,-6Z',f,-12,0)+R(-42,-36,84,11,koy(f,.7),0,2)+R(-42,-150,84,8,koy(f,.7),0,2)+ln('M-28,-136V-50',5,'#EEF2F4')+(o.kulp===0?'':ln('M42,-140C78,-140 78,-60 42,-60',13)+ln('M42,-140C78,-140 78,-60 42,-60',7,'#3C4654'))+(kap?RS(-31,-240,62,44,'#3C4654',7,-10,0)+ln('M-18,-232V-204M0,-232V-204M18,-232V-204',2,'#222B36'):RS(-28,-212,56,14,koy(f,.85),2)+E(0,-212,28,7,'#4b535b')));
// tencere: içi görünür
e.ten=(x,y,w,h,o={})=>{const f=o.f||'#B9C1C8',a=w/2,b=a*.24;return G(x,y,1,[-1,1].map(q=>ln(`M${q*(a-4)},${-h*.72}h${q*30}v${h*.2}h${-q*30}`,13)+ln(`M${q*(a-4)},${-h*.72}h${q*30}v${h*.2}h${-q*30}`,7,'#5B6670')).join('')+S(`M${-a},${-h}V-14Q${-a},${b*.5} 0,${b*.8}Q${a},${b*.5} ${a},-14V${-h}Z`,f,-a*.3,0)+ln(`M${-a*.72},${-h*.66}V${-h*.14}`,6,'#EEF2F4')+E(0,-h,a,b,koy(f,1.15))+E(0,-h+2,a*.9,b*.82,koy(f,.62),2.2)+(o.ic||''))};
e.kase=(x,y,r,dolu,k='#EE8F3F')=>G(x,y,1,e.golge(4,2,r*.8,r*.16)+R(-r*.34,-8,r*.68,10,'#D9DFE3',3)+S(`M${-r},${-r*.62}C${-r*.92},${-r*.1} ${-r*.5},-3 0,-3C${r*.5},-3 ${r*.92},${-r*.1} ${r},${-r*.62}Z`,'#fff',-r*.3,-3)+E(0,-r*.62,r,r*.3,'#fff')+(dolu?E(0,-r*.61,r*.93,r*.26,k,2.2)+ln(`M${-r*.5},${-r*.66}q${r*.2},-6 ${r*.4},0M${r*.1},${-r*.56}q${r*.2},-6 ${r*.36},0`,2.2,koy(k,.8)):E(0,-r*.59,r*.8,r*.2,'#E4E9EC',2)));
e.kasik=(k=1,f='#C3CAD0')=>G(0,0,k,S('M-6,-20C-4,-60 -9,-120 -7,-150Q0,-160 7,-150C9,-120 4,-60 6,-20Z',f,-3,0)+S(el(0,4,20,28),f,-4,-3)+E(0,4,13,20,koy(f,.86),0));
e.fincan=(x,y,k=1,f='#fff',dolu)=>G(x,y,k,ln('M26,-44C52,-48 50,-12 20,-12',12)+ln('M26,-44C52,-48 50,-12 20,-12',7,f)+S('M-32,-54C-32,-20 -24,0 -14,0H14C24,0 32,-20 32,-54Z',f,-9,0)+E(0,-54,32,8,f)+(dolu?E(0,-53,28,6,dolu,2):E(0,-53,27,5.5,koy(f,.85),2)));
e.kova=(x,y,k=1,f='#D94B45',su)=>G(x,y,k,ln('M-84,-150Q0,-270 84,-150',7)+ln('M-84,-150Q0,-270 84,-150',3,'#C3CAD0')+S('M-88,-150L-64,-6Q0,16 64,-6L88,-150Z',f,-24,0)+E(0,-150,88,20,koy(f,1.12))+(su?E(0,-148,80,15,'#8CCBEA',2.2):E(0,-148,80,15,koy(f,.6),2.2))+ln('M-56,-120L-44,-30',5,koy(f,1.25)));
e.pencil=(x,y,a,L=150,f='#F5C842')=>rot(a,`<rect x="${-L/2+4}" y="-3" width="${L}" height="18" fill="#000" opacity=".15"/>`+RS(-L/2,-9,L-28,18,f,0,0,-5)+ln(`M${-L/2+2},-2H${L/2-29}`,1.6,koy(f,.75))+D(`M${L/2-28},-9L${L/2},0L${L/2-28},9Z`,'#F3D9B4')+D(`M${L/2-9},-3L${L/2},0L${L/2-9},3Z`,'#333',1)+R(-L/2-8,-9,12,18,'#C3C9CE',0,2)+RS(-L/2-22,-9,15,18,'#E58A8A',5,-2,-3),x,y);
e.mic=e.et=0;
e.panelle=(w,h,l,lab,o={})=>{const g=o.g??20,m=o.m??12,p=(w-2*m-g*(l.length-1))/l.length;return l.map((ic,i)=>s.panel(m+i*(p+g),m,p,h,typeof ic=='function'?ic(p,h):ic)+(lab?s.et(m+i*(p+g)+p/2,h+m+46,lab[i],o.sz||30):'')).join('')};
// bağdaş: gövde altı 0,0 zemin; kisi 'ara'
e.bagdas=(alt,ak='#5A6470',w=1)=>{const f=q=>`<g transform="scale(${q},1)">`+S('M-6,-58C-50,-62 -92,-44 -96,-24C-98,-8 -76,0 -56,-6L10,-24L6,-48Z',alt,-4,-4)+'</g>';return f(1)+f(-1)+ES(-34,-4,24,10,ak)+ES(34,-4,24,10,ak)+S('M-46,-14C-20,-30 20,-30 46,-14C20,-6 -20,-6 -46,-14Z',koy(alt,.92),-2,-3)};
e.kos=async(l)=>{const sec=process.argv.slice(2);await n.basla(async()=>{for(const[k,v]of Object.entries(l)){if(sec.length&&!sec.some(q=>k.includes(q)))continue;const[w,h,c]=v();if(/NaN|undefined/.test(c))console.log('!!',k,c.match(/.{60}(NaN|undefined).{40}/)?.[0]);await global.pg.setContent(`<style>*{margin:0}body{background:#fff}svg{display:block;font-family:'DejaVu Sans'}</style><svg xmlns="http://www.w3.org/2000/svg" width="${w}" height="${h}" viewBox="0 0 ${w} ${h}">${c}</svg>`);await(await global.pg.$('svg')).screenshot({path:`/tmp/w/ciz/s09/${k[0]=='_'?'t':'png'}/${k}.png`})}})};
e.parmak=(x,y)=>s0.limb([[0,-3],[x,y]],6.5,s0.TEN);
module.exports={...s0,e};
