const D0='/home/user/site-sorulari/ilkokul_havuz/_betikler/cizim/';const Q=require(D0+'kisi.js');
const src={h2:'sahne_02/h.js',o2:'sahne_02/o.js',h5:'sahne_05/hay.js',n1:'sahne_01/nes.js',n3:'sahne_03/n.js',l13:'sahne_13/l.js'};
const L={};for(const[k,f]of Object.entries(src)){let m;try{m=require(D0+f)}catch(e){console.log(k,e.message);continue}
let c=m.H||m.O||m.N||m.n||m;if(k=='n1')c=m.N||m;let i=0,q='';for(const[a,fn]of Object.entries(c)){let s;try{s=typeof fn=='function'?(a.length>1?fn():''):fn}catch(e){continue}if(typeof s!='string'||!/</.test(s))continue;const x=70+(i%10)*140,y=70+Math.floor(i/10)*150;q+=`<g transform="translate(${x},${y}) scale(.5)">${s}</g><text x="${x}" y="${y+70}" font-size="15" text-anchor="middle">${a}</text>`;i++}
L[k]=()=>[1400,Math.ceil(i/10)*150+20,q.replace(/undefined|NaN/g,'0')];console.log(k,i)}
Q.baski(L,'/tmp/w/ciz/k14/gal');
