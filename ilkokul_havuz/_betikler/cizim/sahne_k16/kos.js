const Q=require('./c.js');const a=process.argv.slice(2);const f=a[0],sec=a.slice(1);const L=require('./'+f+'.js');
const P=Object.fromEntries(Object.entries(L).filter(([k])=>!sec.length||sec.some(s=>k.includes(s))));
Q.baski(P,__dirname+'/png').then(()=>require('child_process').execFileSync('python3',['-c',`
import sys
from PIL import Image
W=[Image.open('/tmp/w/ciz/k16/png/'+k+'.png').convert('RGB') for k in sys.argv[1:]]
W=[w.resize((900,int(w.height*900/w.width))) for w in W]
n=(len(W)+1)//2
rows=[W[i*2:i*2+2] for i in range(n)]
hs=[max(w.height for w in r)+8 for r in rows]
o=Image.new('RGB',(1808 if len(W)>1 else 900,sum(hs)),'#888')
y=0
for r,h in zip(rows,hs):
  for i,w in enumerate(r): o.paste(w,(i*908,y))
  y+=h
o.save('/tmp/w/ciz/k16/t_${f}.jpg',quality=88)`,...Object.keys(P)]));
