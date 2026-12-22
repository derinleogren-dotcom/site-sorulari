const fs=require('fs');const[dosya,...sec]=process.argv.slice(2);const{Q,L}=(()=>{const m=require('./'+dosya+'.js');return{Q:require('./h.js').Q,L:m}})();
const P=Object.fromEntries(Object.entries(L).filter(([k])=>!sec.length||sec.some(s=>k.includes(s))));
const out=dosya=='deneme'?__dirname+'/t':__dirname+'/png';
Q.baski(P,out).then(()=>{const ks=Object.keys(P);for(let i=0;i<ks.length;i+=6)require('child_process').execFileSync('python3',['-c',`
import sys
from PIL import Image
W=[Image.open('${out}/'+k+'.png').convert('RGB') for k in sys.argv[1:]]
W=[w.resize((950,int(w.height*950/w.width))) for w in W]
h=max(w.height for w in W);n=(len(W)+1)//2
o=Image.new('RGB',(1910 if len(W)>1 else 950,(h+8)*n),(120,120,120))
for i,w in enumerate(W): o.paste(w,(i%2*960,i//2*(h+8)))
o.save('${__dirname}/t/s${i/6}.jpg')`,...ks.slice(i,i+6)]);console.log(ks.join(' '))});
