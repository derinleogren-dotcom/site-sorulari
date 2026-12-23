const g=require('./og.js'),t=require('./tortak.js'),tl=require('./tlib.js');const{G,T}=g;
g.basla(async()=>{let s='',i=0;for(const k in t.N){let v=t.N[k];try{v=typeof v=='function'?v():v}catch(e){console.log(k,e.message);continue}s+=G(75+(i%10)*145,85+(i/10|0)*190,.75,v||'')+T(75+(i%10)*145,170+(i/10|0)*190,k,16);i++}
await g.uret('f3/d',{x:[1480,190*Math.ceil(i/10)+10,s]})})
