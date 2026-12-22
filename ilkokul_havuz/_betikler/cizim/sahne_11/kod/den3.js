const n=require('./obj.js');const{G,T,W}=n;
n.kos(async()=>{const ks=Object.keys(W);let s='';ks.forEach((k,i)=>{if(k=='tekk')return;const v=typeof W[k]=='function'?W[k]():W[k];s+=G(130+(i%7)*250,130+(i/7|0)*270,.95,v)+T(130+(i%7)*250,265+(i/7|0)*270,k,18)});await n.uret('t4f/den3',{a:[1770,270*Math.ceil(ks.length/7)+10,s]})})
