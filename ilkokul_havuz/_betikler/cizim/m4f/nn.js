const e=require('./e.js');const{G,T}=e;const sh=o=>{let s='',i=0;for(const n in o){let v;try{v=typeof o[n]=='function'?o[n]():o[n]}catch(q){continue}if(typeof v!='string')continue;s+=G(70+(i%12)*140,75+(i/12|0)*160,.9,v)+T(70+(i%12)*140,152+(i/12|0)*160,n,17);i++}return[1690,160*Math.ceil(i/12)+10,s]};
e.calis('m4f_nes',()=>({X:sh(e.X),N:sh({...e.N,...e.S})}));
