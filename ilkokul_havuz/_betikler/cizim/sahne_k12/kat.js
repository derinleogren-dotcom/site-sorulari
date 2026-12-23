process.on('unhandledRejection',()=>{});
const D='/home/user/site-sorulari/ilkokul_havuz/_betikler/cizim/',Q=require(D+'kisi.js');
const L={};
for(const f of process.argv.slice(2)){let m;try{m=require(D+f)}catch(e){console.log(f,e.message.slice(0,90));continue}
 const items=[];const rec=(o,p,d)=>{for(const k in o){const v=o[k];if(typeof v=='function')items.push([p+k,v]);else if(v&&typeof v=='object'&&!Array.isArray(v)&&d<2)rec(v,p+k+'.',d+1)}};rec(m,'',0);
 let q='',i=0;for(const[k,v]of items){if(/uret|baski|kaydet/.test(k))continue;if(v.length>0&&/^\((x|w|a|d|s|t|i)\b/.test(v.toString())&&!/x, ?y/.test(v.toString().slice(0,14)))continue;let s;try{s=/^\(x, ?y/.test(v.toString())?v(0,0):v();if(typeof s!='string'||!s.includes('<')||/NaN|undefined/.test(s))continue}catch(e){continue}
  const x=(i%10)*150,y=(i/10|0)*170;q+=`<svg x="${x}" y="${y}" width="150" height="150" viewBox="-110 -130 220 220">${s}</svg>`+Q.T(x+75,y+164,k,13);i++}
 L[f.replace(/\W/g,'_')]=()=>[1500,Math.ceil(i/10)*170,q];console.log(f,i)}
Q.baski(L,'kat').catch(e=>console.log(e.message));
