const L=require('./lib.js');const n=require('./ky.js'),p=require('./p.js'),z=require('./sek.js');
const gr={N:n.N,N2:n.N2,X:n.X,A:n.A,M:n.M,P:p.M,Z:z.Z,S:L.S};
L.basla(async()=>{await require('./tortak.js').hazirla();
let all=[];for(const g in gr)for(const k in gr[g]){let v=gr[g][k],s;try{s=typeof v=='function'?v():v}catch(e){continue}if(typeof s!='string'||!s||/undefined|NaN/.test(s)&&0)continue;all.push([g+'.'+k,s])}
const c=11,w=170;for(let pg=0;pg*99<all.length;pg++){const a=all.slice(pg*99,pg*99+99);let S='';a.forEach(([k,s],i)=>{const x=(i%c)*w,y=Math.floor(i/c)*w;S+=`<svg x="${x}" y="${y}" width="${w}" height="${w}" viewBox="-110 -110 220 220"><rect x="-110" y="-110" width="220" height="220" fill="#fff" stroke="#bbb"/>${s}<text x="-104" y="-90" font-size="22" fill="#c00">${k}</text></svg>`});
await L.uret('_kat_t4k',{['s'+pg]:[c*w,Math.ceil(a.length/c)*w,S]})}});
