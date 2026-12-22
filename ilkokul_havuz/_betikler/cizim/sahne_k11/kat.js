const B='/home/user/site-sorulari/ilkokul_havuz/_betikler/cizim/';const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1500,height:1100}});
for(const [f,pick] of [['s4a/nes.js',m=>m.M||m],['sahne_01/nes.js',m=>m.N||m],['sahne_05/hay.js',m=>m.H||m],['sahne_02/h.js',m=>m.H||m],['sahne_02/o.js',m=>m.O||m],['sahne_04/f.js',m=>m.A||m],['sahne_03/n.js',m=>m.n||m]]){
let m;try{m=pick(require(B+f))}catch(e){console.log(f,e.message);continue}
const it=[];for(const k in m){try{const s=typeof m[k]=='function'?m[k]():null;if(typeof s=='string'&&s.includes('<')&&!s.includes('NaN'))it.push([k,s])}catch(e){}}
const h='<body style="margin:0;display:flex;flex-wrap:wrap;font:14px sans-serif">'+it.map(([k,s])=>`<div style="width:125px;height:132px"><svg width="120" height="110" data-k="${k}"><g>${s}</g></svg><br>${k}</div>`).join('');
await p.setContent(h);const bb=await p.evaluate(()=>[...document.querySelectorAll('svg')].map(s=>{const b=s.firstChild.getBBox();s.setAttribute('viewBox',[b.x-5,b.y-5,b.width+10,b.height+10].join(' '));return [s.dataset.k,b.x,b.y,b.width,b.height].map(v=>typeof v=='number'?Math.round(v):v).join(',')}));
console.log(f,bb.join(' ; '));await p.screenshot({path:'/tmp/w/ciz/k11/kat_'+f.replace(/\W/g,'_')+'.png',fullPage:true})}
await b.close()})()
