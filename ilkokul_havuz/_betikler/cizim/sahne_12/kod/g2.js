const{kos,G,T,R}=require('./s.js');const H=require('./h_.js');let q='',i=0;for(const k in H){if(['goz','F'].includes(k)||!H[k])continue;const v=H[k]();if(!v)continue;const x=150+(i%6)*290,y=200+(i/6|0)*250;q+=G(x,y,.72,v)+T(x,y+38,k,16);i++}
kos({_hh:()=>[1750,250*Math.ceil(i/6),R(0,0,1750,2000,'#eef6ea',0,0)+q]});
