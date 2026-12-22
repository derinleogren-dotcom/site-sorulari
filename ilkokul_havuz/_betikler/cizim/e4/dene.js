const x=require('./x.js');const{I,G,T,by,pusula,basla,uret}=x;
basla(async()=>{let s='',i=0;for(const k in I){s+=G(80+(i%8)*140,90+(i/8|0)*170,1.1,I[k]())+T(80+(i%8)*140,175+(i/8|0)*170,k,20);i++}
let X=20;for(const k in x.ORAN){s+=by(k,X,720,130);X+=130*x.ORAN[k]+15}
await x.uret('e4/_d',{});await global.pg.setContent(`<style>*{margin:0}</style><svg xmlns="http://www.w3.org/2000/svg" width="1400" height="880" font-family="DejaVu Sans"><defs>${x.defsAl()}</defs>${s}</svg>`);await (await global.pg.$('svg')).screenshot({path:'/tmp/w/ciz/e4/_d.png'})});
