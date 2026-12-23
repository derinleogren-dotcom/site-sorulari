const fs=require('fs');let L={},Q;for(const f of ['s1','s2','s3'])if(fs.existsSync(__dirname+'/'+f+'.js')){const m=require('./'+f+'.js');Q=m.Q||Q;Object.assign(L,m.L)}
const sec=process.argv.slice(2);const P=Object.fromEntries(Object.entries(L).filter(([k])=>!sec.length||sec.some(s=>k.includes(s))));
Q.baski(P,__dirname+'/png').then(()=>{require('child_process').execFileSync('python3',['-c',`
import sys
from PIL import Image
W=[Image.open('${__dirname}/png/'+k+'.png').convert('RGB') for k in sys.argv[1:]]
W=[w.resize((950,int(w.height*950/w.width))) for w in W]
h=max(w.height for w in W);n=(len(W)+1)//2
o=Image.new('RGB',(1900 if len(W)>1 else 950,h*n))
for i,w in enumerate(W): o.paste(w,(i%2*950,i//2*h))
o.save('${__dirname}/t/son.jpg')`,...Object.keys(P)])});
