const z=require('./z.js');const{o,G,kos,T}=z;const l=Object.keys(o).filter(k=>!['kulak','zarfsim','uygul','manzara'].includes(k));
kos({_g:()=>[1700,1500,l.map((k,i)=>G(120+(i%8)*210,255+(i/8|0)*300,.95,typeof o[k]=='function'?o[k]():o[k])+T(120+(i%8)*210,285+(i/8|0)*300,k,18,'middle','#222')).join('')]});
