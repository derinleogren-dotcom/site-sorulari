const {P,kos,s,G,T,M,N,A,N2}=require('./s.js');const H=require('./h5_hay.js'),O=require('./s2_o.js'),H2=require('./s2_h.js');
const g=(q,sc,args={})=>()=>{let z='',i=0;for(const k of Object.keys(q)){let v='';try{v=typeof q[k]=='function'?(args[k]?q[k](...args[k]):q[k]()):q[k]}catch(e){continue}if(typeof v!='string'||/NaN|undefined/.test(v))continue;z+=G(100+(i%9)*180,120+(i/9|0)*180,sc,v)+T(100+(i%9)*180,195+(i/9|0)*180,k,16);i++}return[1640,180*Math.ceil(i/9)+30,z]};
kos({_N:g(N,.9),_M:g(M,.9),_A:g(A,.9),_N2:g(N2,.9),_H5:g(H,.6),_O:g(O,.8),_H2:g(H2,.6)})
