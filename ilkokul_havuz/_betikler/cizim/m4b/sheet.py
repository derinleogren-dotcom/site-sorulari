import sys,glob,math
from PIL import Image,ImageDraw
k,n0,n1=sys.argv[1],int(sys.argv[2]),int(sys.argv[3])
f=sorted(glob.glob(f'/tmp/w/ciz/{k}/*.png'))[n0:n1];W=560;c=3;ims=[]
for p in f:
    i=Image.open(p).convert('RGB');s=min((W-10)/i.width,480/i.height);ims.append((p,i.resize((int(i.width*s),int(i.height*s)))))
rows=[ims[i:i+c] for i in range(0,len(ims),c)];hs=[max(i.height for _,i in r)+34 for r in rows]
o=Image.new('RGB',(W*c,sum(hs)),'#bbb');d=ImageDraw.Draw(o);y=0
for r,h in zip(rows,hs):
    for j,(p,i) in enumerate(r): o.paste(i,(j*W+5,y+28));d.text((j*W+8,y+4),p.split('/')[-1][:-4],fill='red',font_size=20)
    y+=h
o.save(f'/tmp/w/ciz/m4b/t_{k}_{n0}.png')
