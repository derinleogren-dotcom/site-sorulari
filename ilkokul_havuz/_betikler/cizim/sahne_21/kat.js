const B='/home/user/site-sorulari/ilkokul_havuz/_betikler/cizim/';const k=require('./k.js');const all={};
const add=(p,o)=>{for(const q in o||{})all[p+'.'+q]=o[q]};
const tr=(p,f)=>{try{add(p,f())}catch(e){console.log(p,e.message)}};
tr('n3',()=>require(B+'sahne_03/n.js').n);tr('n1',()=>require(B+'sahne_01/nes.js'));tr('h5',()=>require(B+'sahne_05/hay.js'));tr('h2',()=>require(B+'sahne_02/h.js'));tr('o2',()=>require(B+'sahne_02/o.js'));
const o=require('./obj.js');for(const g of['W','PM','Z','X2','I3','xI','X'])tr(g,()=>o[g]);
let s='',i=0;for(const q in all){let v='';try{v=typeof all[q]=='function'?all[q]():all[q]}catch(e){}if(typeof v!='string'||!/^\s*</.test(v)||/NaN|undefined/.test(v))continue;const x=i%16*110+55,y=(i/16|0)*125+55;s+=k.G(x,y,.5,v)+`<text x="${x}" y="${y+62}" font-size="13" text-anchor="middle">${q}</text>`;i++}
k.kos({_kat:()=>[1760,Math.ceil(i/16)*125+20,s]});
