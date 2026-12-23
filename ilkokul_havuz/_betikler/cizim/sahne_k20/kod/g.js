// kullanım: node g.js a.js [süzgeç]  -> png + temas
const p=require('path');const f=process.argv[2],re=process.argv[3];const m=require('./'+f);const L={};for(const k in m.L)if(!re||new RegExp(re).test(k))L[k]=m.L[k];
m.Q.baski(L,process.env.OUT||'/tmp/w/ciz/k20/png/');
