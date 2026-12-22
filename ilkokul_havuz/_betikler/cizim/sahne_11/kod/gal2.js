const B='/home/user/site-sorulari/ilkokul_havuz/_betikler/cizim/';const k=require('./s.js');
const Q={H5:require(B+'sahne_05/hay.js'),H2:require(B+'sahne_02/h.js'),O2:require(B+'sahne_02/o.js'),N1:require(B+'sahne_01/nes.js'),n3:require(B+'sahne_03/n.js').n,Z4:require(B+'sahne_04/h.js').Z,A:k.A,N:k.N,N2:k.N2,W:require('./obj.js').W};
const L={};for(const[nm,q]of Object.entries(Q))L['_'+nm]=()=>{let s='',i=0;for(const a of Object.keys(q||{})){let v;try{v=typeof q[a]=='function'?q[a]():q[a]}catch(e){continue}if(typeof v!='string'||/NaN|undefined/.test(v))continue;s+=k.G(70+(i%11)*130,90+(i/11|0)*160,.6,v)+k.T(70+(i%11)*130,165+(i/11|0)*160,a,15);i++}return[1460,160*Math.ceil(i/11)+20,s]};
if(require.main===module)k.kos(L);
module.exports={Q};
