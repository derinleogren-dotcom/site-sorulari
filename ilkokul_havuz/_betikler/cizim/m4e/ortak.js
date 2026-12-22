const L=require('./og.js');const fs=require('fs');const{chromium}=require('/opt/node-tools/node_modules/playwright');
const CAV=fs.readFileSync(__dirname+'/caveat.ttf').toString('base64');
const{K,C,st,pat,R,O,E,D,G,T,poly,yildiz,ln,N}=L;
const NAVY='#1d2b53';
// 900 genişlikli svg
const S=(h,ic,w=900)=>`<svg xmlns="http://www.w3.org/2000/svg" width="${w}" height="${h}" viewBox="0 0 ${w} ${h}" style="display:block">${ic}</svg>`;
// kutu içine sarılan yazı
const NB=t=>String(t).replace(/(^|[\s>“])([^\s<>“]*'l-[^\s<>”]*)/g,'$1<span style="white-space:nowrap">$2</span>');
const F=(x,y,w,h,t0,s=30,o='',t=NB(t0))=>`<foreignObject x="${x}" y="${y}" width="${w}" height="${h}"><div xmlns="http://www.w3.org/1999/xhtml" class="fo" style="height:${h}px;font-size:${s}px;${o}"><div>${t}</div></div></foreignObject>`;
const SOL='justify-content:flex-start;text-align:left;',EL='font-family:Carlito;font-style:italic;font-weight:700;color:'+NAVY+';',NR='font-weight:400;',CR='font-family:Carlito;';
const no=(x,y,n,f=C.sar,r=26)=>O(x,y,r,f,3)+T(x,y+r*.42,n,r*1.2);
const rot=(a,x,y,c)=>`<g transform="rotate(${a} ${x} ${y})">${c}</g>`;
const kart=(x,y,w,h,t,s,f='#fff',o={})=>{const c=R(x,y,w,h,f,o.r??12,o.sw||3)+(o.ic||'')+F(x+(o.p??12),y+(o.ust||6),w-2*(o.p??12),h-(o.ust||6)-6,t,s,o.st||'');return o.a?rot(o.a,x+w/2,y+h/2,c):c};
const igne=(x,y,f=C.kir)=>ln(`M${x},${y}L${x-7},${y+20}`,3.5,'#666')+O(x,y,12,f,3)+O(x-4,y-4,3,'#fff',0);
const mik=(x,y,f=C.kir)=>O(x,y,17,f,3)+O(x,y,8,'#fff',0);
const bant=(x,y,w,a=0)=>rot(a,x,y,`<rect x="${x-w/2}" y="${y-14}" width="${w}" height="28" fill="#EADFB4" ${st(2)}/>`);
const tik=(x,y,s=1)=>L.tik(x-3*s,y+8*s,s*.8);
const car=(x,y,s=1)=>ln(`M${x-15*s},${y-15*s}l${30*s},${30*s}m0,${-30*s}l${-30*s},${30*s}`,8*s,'#CC332B');
const hc=(f)=>S(50,f,60);
const TIK=S(46,tik(28,22,1),56),CAR=S(46,car(28,23,.95),56);
// html tablo
function tb(o){const s=o.s||30,b=o.b||3,bc=o.bc||K;
 return `<table class="t" style="font-size:${s}px;border:${o.db||5}px solid ${bc};${o.ek||''}">`+(o.w?'<colgroup>'+o.w.map(w=>`<col style="width:${w}px">`).join('')+'</colgroup>':'')
 +(o.kol?`<tr>${o.kol.map(k=>`<th style="background:${o.hf||'#CFE3F5'};color:${o.hc||'#222'};border:${b}px solid ${bc};padding:${o.pd||'14px 16px'}">${k}</th>`).join('')}</tr>`:'')
 +o.sat.map((r,j)=>`<tr>${r.map((v,i)=>`<td style="border:${b}px solid ${bc};${o.kesik&&j?'border-top-style:dashed;':''}padding:${o.pd||'14px 16px'};text-align:${(o.al||[])[i]||'left'};font-weight:${i==(o.kal??0)?700:400};background:${(o.sut&&o.sut[i])||(o.zeb||['#fff','#F6F8FA'])[j%2]}">${v}</td>`).join('')}</tr>`).join('')+'</table>'}
const bas=(t,s=36,o='')=>`<div style="font-size:${s}px;font-weight:700;text-align:center;padding:4px 10px 16px;${o}">${t}</div>`;
const P=(ic,o='')=>`<div style="padding:20px;${o}">${ic}</div>`;
// panolar
const cerc=(ic,o={})=>P(`<div style="background:${o.z||'#E3C290'};border:14px solid ${o.c||'#8A5A2B'};outline:3px solid ${K};border-radius:${o.r??8}px;padding:${o.p||22}px">${ic}</div>`);
// grafik
function sutun(o){const n=o.k.length,g=o.g||330,x0=110,x1=870,yT=o.yT||(o.bas?110:40),y0=yT+g,Y=v=>y0-g*v/o.mx,a=(x1-x0)/n,w=o.bw||86;let s=o.bas?T(450,56,o.bas,o.bs||36):'';
 for(let v=0;v<=o.mx;v+=o.ad)s+=ln(`M${x0},${Y(v)}H${x1}`,v?1.8:4,v?'#B4BBC2':K)+T(x0-14,Y(v)+10,v,28,'end','#222',400);
 o.k.forEach((k,i)=>{const cx=x0+a*(i+.5);s+=R(cx-w/2,Y(o.v[i]),w,y0-Y(o.v[i]),o.f[i%o.f.length],0,3)+(o.dg?T(cx,Y(o.v[i])-12,o.v[i],30):'')+F(cx-a/2+2,y0+8,a-4,o.eh||44,k,o.ks||28,'font-weight:700;align-items:flex-start;')});
 return[y0+8+(o.eh||44)+14,s+ln(`M${x0},${yT-12}V${y0}H${x1}`,4)+(o.ex||'')]}
// ---- nesneler ----
const hilal=(x,y,r,f=C.sar,w=2.5)=>D(`M${x+r*.35},${y-r*.94}A${r},${r} 0 1 0 ${x+r*.35},${y+r*.94}A${r*.8},${r*.8} 0 1 1 ${x+r*.35},${y-r*.94}Z`,f,w);
const alem=(x,y,k=1)=>ln(`M${x},${y}V${y-18*k}`,3.5*k,'#8A6A12')+O(x,y-8*k,4*k,C.sar,2)+G(x,y-26*k,k,rot(-50,0,0,hilal(0,0,9,C.sar,2)));
const minare=(x,y,h,w=24)=>R(x-w/2,y-h,w,h,'#F4EEDF')+R(x-w/2-3,y-22,w+6,22,'#E2D8C2')+R(x-w/2-8,y-h*.66,w+16,12,'#E2D8C2',2)+ln(`M${x-w/2-6},${y-h*.66-9}H${x+w/2+6}`,3)+D(`M${x-w/2-4},${y-h}L${x},${y-h-w*2}L${x+w/2+4},${y-h}Z`,'#5C8496')+R(x-4,y-h*.45,8,20,'#6B7C86',4,2)+alem(x,y-h-w*2,.8);
// cami: taban ortası 0,0; genişlik ~260
const cami=(x,y,s=1,m=2)=>G(x,y,s,(m>1?minare(-146,0,230):'')+minare(146,0,230)
 +R(-118,-92,236,92,'#F4EEDF')+D('M-118,-92Q-114,-124 -84,-124Q-54,-124 -50,-92ZM50,-92Q54,-124 84,-124Q114,-124 118,-92Z','#7FA5B3')+R(-66,-122,132,30,'#EADFC8')+[-46,-23,0,23,46].map(a=>D(`M${a-6},-98V-108Q${a},-118 ${a+6},-108V-98Z`,'#6FB2D6',2)).join('')
 +D('M-70,-122Q-68,-196 0,-200Q68,-196 70,-122Z','#7FA5B3')+ln('M-34,-184Q-46,-156 -46,-124M34,-184Q46,-156 46,-124M0,-198V-124',2,'#4d7484')+alem(0,-200,1.1)
 +D('M-24,0V-46Q-24,-60 0,-76Q24,-60 24,-46V0Z','#8A5A2B')+ln('M0,-74V0',2.5)+[-88,-54,54,88].map(a=>D(`M${a-11},-26V-54Q${a},-70 ${a+11},-54V-26Z`,'#6FB2D6',2.5)).join('')+R(-124,-6,248,8,'#D8CDB6',0,2.5));
const sadirvan=(x,y,s=1)=>G(x,y,s,D('M-78,-92L0,-140L78,-92Z','#7FA5B3')+alem(0,-140,.8)+R(-72,-94,144,10,'#EADFC8',2)+[-62,-22,22,62].map(a=>R(a-4,-84,8,84,'#EADFC8',0,2.5)).join('')+R(-44,-50,88,40,'#DCE4E8',4)+E(0,-50,44,9,C.su,2.5)+[-26,0,26].map(a=>ln(`M${a},-34v7h5`,4,'#8A6A12')+ln(`M${a+5},-24v12`,3,C.mav)).join('')+R(-60,-10,120,10,'#B9C3C9',2));
const kabe=(x,y,s=1)=>G(x,y,s,D('M-44,-34L8,-48L48,-32V34L-4,50L-44,32Z','#2b2b2b')+ln('M-44,-34L-4,-20L48,-32M-4,-20V50',2.5,'#777')+D('M-44,-16L-4,-2L48,-14V-4L-4,8L-44,-6Z','#D9A93C',2)+D('M14,42V14L32,9V37Z','#D9A93C',2));
const rahle=(x,y,w=220)=>{const h=w*.38;return D(`M${x-w/2},${y-h}H${x+w/2}V${y-h+20}H${x-w/2}Z`,'#A8733F')+D(`M${x-w*.44},${y-h+20}H${x+w*.44}V${y}H${x+w*.3}Q${x+w*.26},${y-h*.55} ${x},${y-h*.55}Q${x-w*.26},${y-h*.55} ${x-w*.3},${y}H${x-w*.44}Z`,'#C08A4E')+D(`M${x-26},${y-h*.72}l26,-9l26,9l-26,9Z`,'#FBE3A2',2)};
// kapalı Mushaf, hafif eğik bakış; üst merkez
const mushaf=(x,y,s=1,f='#2F7D5B')=>G(x,y,s,D('M-84,8L-60,-44H78L96,8Z',f)+D('M-68,0L-49,-36H69L82,0Z','none',2.5,'#F0CE6B')+D('M-22,-18Q-6,-20 8,-30Q20,-20 36,-18Q22,-16 6,-6Q-6,-16 -22,-18Z','#F0CE6B',2)+D('M-84,8H96V30H-84Z','#FBF6E4')+ln('M-78,15H92M-78,22H92',1.6,'#b5a98a')+D('M-88,6Q-96,20 -88,34H98V28H-82Q-86,20 -82,8Z',f,2.5));
const tespih=(x,y,s=1,f='#B5572F')=>{let o='';for(let i=0;i<22;i++){const a=i/22*6.283+1.57+.143;o+=O(58*Math.cos(a),30*Math.sin(a),7,f,2)}return G(x,y,s,o+O(0,34,8,C.sar,2)+ln('M0,42V62',4,'#7a3b1d')+D('M-6,60H6L10,84H-10Z',f,2.5)+ln('M-4,66L-5,82M4,66L5,82',1.5))};
const gunes=(x,y,r,f=C.sar)=>{let o='';for(let i=0;i<12;i++){const a=i*30/57.29578;o+=`M${x+r*1.25*Math.cos(a)},${y+r*1.25*Math.sin(a)}L${x+r*1.6*Math.cos(a)},${y+r*1.6*Math.sin(a)}`}return ln(o,4,'#D9861F')+O(x,y,r,f,3)};
const kalem=(x,y,a=0,s=1)=>G(x,y,s,rot(a,0,0,N.kalem));
const buyutec=(x,y,r,a=45,ic='')=>rot(a,x,y,R(x+r+4,y-9,r*.35,18,'#999',2)+R(x+r*1.3,y-13,r*1.25,26,C.kes,10))+O(x,y,r,'#F2FAFE',9)+ic+O(x,y,r,'none',9,'')+O(x,y,r,'none',0);
const makas=(x,y,a=0,s=1)=>G(x,y,s,rot(a,0,0,D('M-6,0L12,-78L16,-76L6,6Z','#D3D8DD',2.5)+D('M6,0L-12,-78L-16,-76L-6,6Z','#B9C3C9',2.5)+O(-17,24,15,'none',0,`stroke="${K}" stroke-width="13"`)+O(17,24,15,'none',0,`stroke="${K}" stroke-width="13"`)+O(-17,24,15,'none',0,`stroke="${C.kir}" stroke-width="7"`)+O(17,24,15,'none',0,`stroke="${C.kir}" stroke-width="7"`)+O(0,-4,4,'#555',2)));
const koli=(x,y,s=1)=>G(x,y,s,D('M-40,-22L0,-36L40,-22V26L0,42L-40,26Z','#D9A25F')+ln('M-40,-22L0,-8L40,-22M0,-8V42',3)+D('M-26,-27L14,-13V-1L20,-3V-15L-20,-29Z','#F1DDB0',2));
const mantar=(w,h,ic,x=14,y=14)=>R(x,y,w-28,h-28,'#8A5A2B',8,3)+R(x+16,y+16,w-60,h-60,'#E3C290',2,3)+[...Array(40)].map((_,i)=>O(x+40+(i*197)%(w-110),y+36+(i*131)%(h-100),2.4,'#C39A5E',0)).join('')+ic;
const ahsap=(w,h,f='#DDB37C',y0=0)=>R(6,y0+6,w-12,h-12,f,14,3)+[.2,.42,.64,.86].map((k,i)=>ln(`M${12},${y0+h*k}Q${w*.3},${y0+h*k-10} ${w*.55},${y0+h*k}T${w-12},${y0+h*k-4}`,2,'#B98B52')).join('');
const defter=(x,y,w,h,ar,o={})=>{let s=R(x,y,w,h,o.f||'#FFFEF8',8,3);for(let k=y+(o.ilk||ar);k<y+h-8;k+=ar)s+=ln(`M${x+3},${k}H${x+w-3}`,2,'#A9CBE8');return s+(o.m===0?'':ln(`M${x+56},${y+2}V${y+h-2}`,3,'#E08A86'))};
const spiral=(x,y,w,n)=>L.spiral(x,y,w,n);
const ayet=(x,y,n,r=24)=>[...Array(8)].map((_,i)=>O(x+r*.92*Math.cos(i*.7854),y+r*.92*Math.sin(i*.7854),r*.32,'#E9C35A',2)).join('')+O(x,y,r,'#FFF8E0',2.5)+(n===undefined||n===''?'':T(x,y+r*.4,n,r*1.15));
const sus=(x,y,w,h,f='#2F7D5B',g='#F0CE6B')=>{let s=R(x,y,w,h,f,6,3)+R(x+7,y+7,w-14,h-14,'none',4,0,`stroke="${g}" stroke-width="3"`);for(const k of[x+h*.5,x+w-h*.5])s+=yildiz(k,y+h/2,h*.26,g,2);return s};
const kose=(x,y,w,h,g='#D9A93C')=>[[x,y,1,1],[x+w,y,-1,1],[x,y+h,1,-1],[x+w,y+h,-1,-1]].map(([a,b,p,q])=>`<g transform="translate(${a},${b}) scale(${p},${q})">`+D('M10,60Q10,10 60,10Q34,18 32,32Q18,34 10,60Z',g,2.5)+O(40,40,6,g,2)+'</g>').join('');
// ağaç tarifi: beş elma
const satirlar=(x,y,w,n,ar,f='#C4C9CE',son={})=>[...Array(n)].map((_,i)=>{const e=son[i]!==undefined;return R(x,y+i*ar,w-(e?62:0),12,f,6,0)+(e?ayet(x+w-26,y+i*ar+6,son[i],19):'')}).join('');
const CZ={};
async function calis(){const KODLAR=(process.argv[2]||'').split(',').filter(Boolean);const b=await chromium.launch();const pg=await b.newPage({viewport:{width:1000,height:1200},deviceScaleFactor:2});
 const LST={};let kd='';for(const l of fs.readFileSync('/tmp/m4e.txt','utf8').split('\n')){if(l.startsWith('### '))kd=l.slice(4);else if(l.startsWith('TARİF: '))LST[kd]=l.slice(7)}
 const nrm=t=>t.replace(/[\s\u00a0]+/g,'').replace(/’/g,"'");
 for(const[k,h]of Object.entries(CZ)){const kod=k+'_y';if(!LST[kod])console.log('LİSTEDE YOK',kod);if(KODLAR.length&&!KODLAR.some(q=>kod.includes(q)))continue;
  const ic=typeof h=='function'?h():h;
  await pg.setContent(`<style>@font-face{font-family:Cav;src:url(data:font/ttf;base64,${CAV});font-weight:400 700}*{margin:0;box-sizing:border-box}body{background:#fff;font-family:'DejaVu Sans';color:#222}svg{font-family:'DejaVu Sans'}#k{width:900px;background:#fff;overflow:hidden}.fo{display:flex;align-items:center;justify-content:center;text-align:center;line-height:1.28;font-weight:700}.fo>div{max-width:100%}.t{border-collapse:collapse;width:100%;line-height:1.28;table-layout:fixed;border-radius:6px}.t svg{margin:auto}b{font-weight:700}</style><svg width="0" height="0" style="position:absolute"><defs>${L.DEFS()}</defs></svg><div id="k">${ic}</div>`);
  const u=await pg.evaluate(()=>{const o=[];for(const e of document.querySelectorAll('.fo,td,th')){const i=e.classList.contains('fo')?e.firstChild:e;if(i.scrollWidth>e.clientWidth+1||(i!=e&&i.offsetHeight>e.clientHeight+2))o.push('TAŞMA:'+e.textContent.slice(0,40)+` ${i.scrollWidth}/${e.clientWidth} ${i.offsetHeight}/${e.clientHeight}`)}
   for(const e of document.querySelectorAll('#k text,#k .fo,#k td,#k th')){const f=parseFloat(getComputedStyle(e).fontSize);const g=e.getScreenCTM?e.getScreenCTM().a:1;if(e.textContent.trim()&&f*Math.abs(g)<25.5)o.push('KÜÇÜK '+f+':'+e.textContent.slice(0,30))}return[o,document.getElementById('k').textContent]});
  const eks=[...(LST[kod]||'').matchAll(/“([^”]+)”/g)].map(m=>m[1]).filter(q=>!nrm(u[1]).includes(nrm(q)));
  if(u[0].length||eks.length)console.log(kod,u[0].join(' | '),eks.length?'EKSİK: '+eks.join(' || '):'');
  const d='/tmp/w/ciz/'+k.replace(/_[TO]\d+$/,'');fs.mkdirSync(d,{recursive:true});await(await pg.$('#k')).screenshot({path:`${d}/${kod}.png`})}
 await b.close()}
module.exports={...L,NAVY,S,F,SOL,EL,NR,CR,no,rot,kart,igne,mik,bant,tik,car,TIK,CAR,tb,bas,P,cerc,sutun,hilal,alem,minare,cami,sadirvan,kabe,rahle,mushaf,tespih,gunes,kalem,buyutec,makas,koli,mantar,ahsap,defter,spiral,ayet,sus,kose,satirlar,CZ,calis};
