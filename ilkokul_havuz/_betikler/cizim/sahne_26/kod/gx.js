const k=require('./k.js');const{G,T}=k;const L={h5:'../sahne_05/hay.js',n3:'../sahne_03/n.js',n1:'../sahne_01/nes.js',h2:'../sahne_02/h.js',o2:'../sahne_02/o.js'};
const o={};for(const[a,p]of Object.entries(L)){let m;try{m=require(p)}catch(e){console.log(a,e.message);continue}if(a=='n3')m=m.n;const ks=Object.keys(m);let s='',i=0;for(const q of ks){let v;try{v=typeof m[q]=='function'?m[q]():m[q]}catch(e){continue}if(typeof v!='string'||/NaN|undefined/.test(v))continue;s+=G(95+(i%10)*180,110+(i/10|0)*190,a=='h5'?.6:.8,v)+T(95+(i%10)*180,195+(i/10|0)*190,q,16);i++}
const I=i;o['_'+a]=()=>[1810,190*Math.ceil(I/10)+20,s]}
k.kos(o);
