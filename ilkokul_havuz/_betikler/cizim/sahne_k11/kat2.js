const B='/home/user/site-sorulari/ilkokul_havuz/_betikler/cizim/';const Q=require(B+'kisi.js');const L={};let i=0,q='';
for(const f of ['sahne_16/kod/m1.js','sahne_17/kod/c.js','sahne_18/kod/hv.js','sahne_19/h.js','sahne_20/b2.js','sahne_21/d.js','sahne_24/kod/o.js','sahne_13/l.js','s4b/sek.js','m4a/o.js']){let m;try{m=require(B+f)}catch(e){console.log(f,'ERR',e.message.slice(0,80));continue}
const roots=[m,...Object.values(m).filter(v=>v&&typeof v=='object')];const ks=new Set();roots.forEach(r=>Object.keys(r).forEach(k=>ks.add(k)));console.log(f,[...ks].join(' '));
for(const r of roots)for(const k of ['at','deve','kedi','kediUyur','kediUyku','kagni','gemi'])if(typeof r[k]=='function'){let s;try{s=k=='kedi'?r[k](0,0,1):r[k]()}catch(e){continue}if(typeof s!='string')continue;q+=Q.G(150+(i%5)*280,220+(i/5|0)*300,1,s)+Q.T(150+(i%5)*280,280+(i/5|0)*300,f.slice(0,9)+' '+k,18);i++}}
L.at=()=>[1400,900,q];Q.baski(L,'/tmp/w/ciz/k11/ref')
