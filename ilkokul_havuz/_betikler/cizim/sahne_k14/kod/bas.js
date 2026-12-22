// node bas.js s1.js [süzgeç]  -> png + temas
const{baski}=require('./a.js');const fs=require('fs');const f=process.argv[2],z=process.argv[3];const L=require('./'+f);
const out=z?Object.fromEntries(Object.entries(L).filter(([k])=>z.split(',').some(q=>k.includes(q)))):L;
baski(out,'/tmp/w/ciz/k14/png').then(()=>{require('child_process').execSync(`python3 tem.py ${f.replace('.js','')} ${Object.keys(out).join(' ')}`,{stdio:'inherit'})});
