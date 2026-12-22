const n=require('./nes.js');const{G,T,M}=n;const ks=Object.keys(M).filter(k=>k!='ek');
n.basla(async()=>{let s='';ks.forEach((k,i)=>{let v='';try{v=M[k]()}catch(e){console.log(k,e.message)}s+=G(80+(i%12)*145,85+(i/12|0)*165,1,v)+T(80+(i%12)*145,160+(i/12|0)*165,k,16)});await n.uret('s4a/den',{x:[1760,165*Math.ceil(ks.length/12)+10,s]})})
