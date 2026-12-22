const n=require('./ort.js');const{G,T,M,N,N2,A,yuz,F,TIP}=n;
n.kos(async()=>{const all=[];for(const [p,o] of Object.entries({M,N,N2,A}))for(const k in o)all.push([p+'.'+k,o[k]]);let s='',i=0;for(const[k,f]of all){let v='';try{v=typeof f=='function'?f():f}catch(e){v=''}if(typeof v!='string')v='';s+=G(60+(i%18)*105,60+(i/18|0)*125,.8,v)+T(60+(i%18)*105,118+(i/18|0)*125,k,13);i++}
let y=125*Math.ceil(i/18)+80;[...Object.entries(F),...Object.entries(TIP)].forEach(([k,o],j)=>{s+=yuz(60+(j%18)*105,y+(j/18|0)*130,46,o)+T(60+(j%18)*105,y+66+(j/18|0)*130,k,14)});
await n.uret('y4a/den',{x:[1900,y+280,s]})})
