const D0='/home/user/site-sorulari/ilkokul_havuz/_betikler/cizim/',Q=require(D0+'kisi.js');const{G,T,R}=Q;
process.on('unhandledRejection',e=>console.log(e.message));
const src={k03:['sahne_k03/h.js','H'],k04:['sahne_k04/b/o.js'],k05:['sahne_k05/o.js'],k06:['sahne_k06/o.js','N'],k07:['sahne_k07/o7.js'],k09:['sahne_k09/o.js','Z'],k10:['sahne_k10/h.js'],k11:['sahne_k11/o.js'],k15:['sahne_k15/o.js'],k18:['sahne_k18/o.js','N'],k20:['sahne_k20/kod/o.js'],s24:['sahne_24/kod/o.js'],s1:['sahne_01/nes.js'],o2:['sahne_02/o.js'],n3:['sahne_03/n.js']};
const temel=new Set([...Object.keys(Q),...Object.keys(require(D0+'arkaplan.js'))]);const L={};
const it=[];const ad=(p,o,d)=>{for(const k of Object.keys(o||{})){if(temel.has(k)||k=='L'||k=='Q')continue;const v=o[k];if(typeof v=='object'&&v&&!Array.isArray(v)&&d<1){ad(p+'.'+k,v,d+1);continue}
 let s=typeof v=='string'?v:null;if(typeof v=='function'){for(const a of [[0,0,1],[]]){try{const r=v(...a);if(typeof r=='string'&&/</.test(r)&&!/NaN|undefined/.test(r)){s=r;break}}catch(e){}}}
 if(typeof s=='string'&&/</.test(s))it.push([p+'.'+k,s]);else console.log(p+'.'+k,typeof v,String(v).slice(0,110))}};
for(const[p,[f]]of Object.entries(src)){try{ad(p,require(D0+f),0)}catch(e){console.log('ERR',f,e.message.slice(0,90))}}
const n=48;for(let i=0;i*n<it.length;i++)L['kat'+i]=()=>[1600,1200,R(0,0,1600,1200,'#fff',0,0)+it.slice(i*n,i*n+n).map(([k,s],j)=>`<svg x="${j%8*200}" y="${(j/8|0)*200}" width="196" height="172" viewBox="-160 -170 320 280">${s}</svg>`+T(j%8*200+98,(j/8|0)*200+188,k,15)).join('')];
console.log(it.length);Q.baski(L,'/tmp/w/ciz/n04/kat').then(()=>process.exit());
