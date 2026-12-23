const k=require('./k.js');const{G,T}=k;const C='/home/user/site-sorulari/ilkokul_havuz/_betikler/cizim/';
const S={O:C+'sahne_02/o.js',H:C+'sahne_02/h.js',Y:C+'sahne_05/hay.js',N1:C+'sahne_01/nes.js',N3:C+'sahne_03/n.js'};
const L={};for(const nm in S){let q=require(S[nm]);if(nm=='N3')q=q.n;let s='',i=0;for(const a in q){let v='';try{v=typeof q[a]=='function'?q[a]():q[a]}catch(e){continue}if(typeof v!='string'||!v.startsWith('<')||/NaN|undefined/.test(v))continue;s+=G(80+i%14*140,80+(i/14|0)*170,nm=='Y'?.5:.8,v)+T(80+i%14*140,160+(i/14|0)*170,a,16);i++}L['_g'+nm]=()=>[1960,170*Math.ceil(i/14)+10,s];console.log(nm,i)}
k.kos(L);
