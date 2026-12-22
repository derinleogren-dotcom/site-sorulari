const B='/home/user/site-sorulari/ilkokul_havuz/_betikler/cizim/';const fs=require('fs');const Q=require(B+'kisi.js'),A=require(B+'arkaplan.js');
const cp=require('child_process');
const {chromium}=require('/opt/node-tools/node_modules/playwright');
const src={k18:'sahne_k18/o.js',k15:'sahne_k15/o.js',k06:'sahne_k06/o.js',k07:'sahne_k07/o7.js',k05:'sahne_k05/o.js',k03:'sahne_k03/h.js',k09:'sahne_k09/o.js',k10:'sahne_k10/h.js',k20:'sahne_k20/kod/o.js',k04:'sahne_k04/b/o.js',k11:'sahne_k11/o.js',s24:'sahne_24/kod/o.js'};
(async()=>{let it=[];for(const[k,f]of Object.entries(src)){let m;try{m=require(B+f)}catch(e){console.log(k,e.message);continue}
 const base=new Set([...Object.keys(Q),...Object.keys(A)]);let P=m.N&&k!='k07'?m.N:m.X&&k=='k15'?m.X:m.H&&k=='k03'?m.H:m.h&&k=='k10'?m.h:m.o&&k=='s24'?m.o:m;
 for(const[n,fn]of Object.entries(P)){if(typeof fn!='function'||base.has(n))continue;const a=String(fn).split('=>')[0];const xy=/^\(x,y/.test(a);if(!xy&&k!='s24')continue;let s;try{const l=(a.match(/,/g)||[]).length;const kk=/\(x,y,(r|h|H|w)/.test(a);s=kk?fn(0,0,60,60):fn(0,0)}catch(e){continue}
  if(Array.isArray(s))s=s.join('');if(s&&typeof s=='object'){s=Object.values(s).join('')}if(typeof s!='string'||/NaN|undefined/.test(s))continue;it.push([k+':'+n,s])}}
 console.log(it.length);const b=await chromium.launch();const p=await b.newPage({viewport:{width:1500,height:1000}});
 const N=60;for(let i=0;i<it.length;i+=N){await p.setContent('<body style="margin:0;display:grid;grid-template-columns:repeat(10,150px)">'+it.slice(i,i+N).map(([n,s])=>`<div style="font:12px sans-serif;height:160px;overflow:hidden;border:1px solid #ccc">${n}<br><svg width="146" height="138"><g>${s}</g></svg></div>`).join('')+'</body>');
 await p.evaluate(()=>document.querySelectorAll('svg').forEach(s=>{const b=s.querySelector('g').getBBox();s.setAttribute('viewBox',`${b.x-6} ${b.y-6} ${b.width+12} ${b.height+12}`)}));await p.screenshot({path:`g1_${i/N}.png`})}await b.close()})()
