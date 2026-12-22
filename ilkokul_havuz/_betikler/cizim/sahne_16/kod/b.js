const k=require('./s.js');const{C,R,O,E,D,G,T,ln,rot,mir,koy,clip,S,rr,el,RS,ES,P,kos,s,M,N,A,N2,scal,limb}=k;const fs=require('fs');
const src=(f,ps)=>{let on=0;return fs.readFileSync(__dirname+'/'+f,'utf8').split('\n').filter(l=>{if(/^(s\.|Z|const|kos|\/\/|module)/.test(l))on=ps.some(p=>l.startsWith(p));return on}).join('\n')};
eval(src('a4.js',['s.otobus','s.tek','s.dagN'])+'\n'+src('a2.js',['s.inek','s.koyun','s.tavuk','s.sira','s.telcit'])+'\n'+src('a5.js',['s.koltuk']));
const H=require('./h5_hay.js'),W=require('./s2_o.js'),H2=require('./s2_h.js');
const n3=require('/home/user/site-sorulari/ilkokul_havuz/_betikler/cizim/sahne_03/n.js');
module.exports={...k,H,W,H2,n3:n3.n};
