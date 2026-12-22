const{s,O,T,G,kos,P,N,N2,M,A,B}=require('./s.js');const C='/home/user/site-sorulari/ilkokul_havuz/_betikler/cizim/';
const sets={h2:require(C+'sahne_02/h.js'),h5:require(C+'sahne_05/hay.js'),n1:require(C+'sahne_01/nes.js'),n3:require(C+'sahne_03/n.js').n,o2:require(C+'sahne_02/o.js'),N,N2,A,M};
const out={};for(const nm in sets){let q='',i=0;for(const k of Object.keys(sets[nm]||{})){let v;try{v=typeof sets[nm][k]=='function'?sets[nm][k]():sets[nm][k]}catch(e){continue}if(typeof v!='string'||/NaN|undefined/.test(v)){console.log(nm,k,'atla');continue}
const big=nm=='h2'||nm=='h5';q+=G(75+(i%12)*145,100+(i/12|0)*165,big?.55:.9,v)+T(75+(i%12)*145,165+(i/12|0)*165,k,16);i++}out['_'+nm]=()=>[1760,165*Math.ceil(i/12)+20,q]}
kos(out);
