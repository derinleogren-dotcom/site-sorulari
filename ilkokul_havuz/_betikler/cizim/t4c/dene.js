const P=require('./p.js'),X=require('./sek.js');const{H,G,T,M}=P;
P.basla(async()=>{let i=0,s='';const W=150;const add=(p,o)=>{for(const k of Object.keys(o)){let v=o[k];try{if(typeof v=='function')v=v();}catch(e){v=''}if(typeof v!='string')continue;const x=75+(i%14)*W,y=70+Math.floor(i/14)*165;s+=G(x,y,.62,v)+T(x,y+85,p+k,17);i++}};
const Mm={...M};delete Mm.boy;delete Mm.balonB;delete Mm.masa;add('M.',Mm);add('Z.',X.Z);add('HN.',H.N);add('QN.',P.N);add('S.',P.S);
require('fs').mkdirSync('/tmp/w/t4c_temas',{recursive:true});
await P.pg_;await global.pg.setViewportSize({width:2120,height:1000});
await P.uret('T4CDENE',{n:[2110,Math.ceil(i/14)*165+20,s]})});
