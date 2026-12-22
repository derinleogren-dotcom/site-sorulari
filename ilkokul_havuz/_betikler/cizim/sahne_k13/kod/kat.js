const D0='/home/user/site-sorulari/ilkokul_havuz/_betikler/cizim/';const Q=require(D0+'kisi.js'),A=require(D0+'arkaplan.js');
const L={};const grid=(o,sc,c,n)=>{const ks=Object.keys(o);let i=0,s='';for(const k of ks){let v='';try{v=typeof o[k]=='function'?o[k]():o[k]}catch(e){}if(typeof v!='string'||!/^\s*</.test(v)||/NaN|undefined/.test(v))continue;s+=Q.G((i%n+.5)*c,((i/n|0)+.5)*c,sc,v)+Q.T((i%n+.5)*c,((i/n|0)+1)*c-4,k,13);i++}return[n*c,Math.ceil(i/n)*c,s]};
const t=(k,f)=>{try{const o=f();L[k]=()=>grid(o,k[0]=='h'?.6:.75,k[0]=='h'?230:125,k[0]=='h'?6:12)}catch(e){console.log(k,e.message)}};
t('h5',()=>require(D0+'sahne_05/hay.js'));t('h2',()=>require(D0+'sahne_02/h.js'));t('n1',()=>require(D0+'sahne_01/nes.js'));t('o2',()=>require(D0+'sahne_02/o.js'));
Q.baski(L,'/tmp/w/ciz/k13/tmp');
