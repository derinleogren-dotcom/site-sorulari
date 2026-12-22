const B='/home/user/site-sorulari/ilkokul_havuz/_betikler/cizim/';const K=require(B+'kisi.js');
const src=[['h2',B+'sahne_02/h.js'],['hay',B+'sahne_05/hay.js'],['o2',B+'sahne_02/o.js'],['nes',B+'s4a/nes.js']];const L={};
for(const[n,f]of src){let m;try{m=require(f)}catch(e){console.log(n,e.message);continue}let s='',i=0;for(const k of Object.keys(m)){let g;try{g=typeof m[k]=='function'?(m[k].length>1&&n!='h2'&&n!='hay'?null:m[k]()):null}catch(e){g=null}if(typeof g!='string'||/NaN|undefined/.test(g))continue;const x=(i%14)*110+55,y=Math.floor(i/14)*120+55;i++;s+=K.G(x,y,.42,g)+K.T(x,y+60,k,13)}const H=Math.ceil(i/14)*120+20;console.log(n,i);L['kat_'+n]=()=>[1560,H,s]}
K.baski(L,'/tmp/w/ciz/k19/kat')
