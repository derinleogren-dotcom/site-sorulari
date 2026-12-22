import sys,glob,os
from PIL import Image,ImageDraw
k,a,b=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);fs=sorted(glob.glob(f'/tmp/w/ciz/{k}/*.png'))[a:b]
W=640;c=3;rows=[];ims=[]
for f in fs:
    i=Image.open(f).convert('RGB');s=min(W/i.width,620/i.height);ims.append((os.path.basename(f)[len(k)+1:-6],i.resize((int(i.width*s),int(i.height*s)))))
S=Image.new('RGB',(W*c+40,4000),'#999');d=ImageDraw.Draw(S);y=0
for r in range(0,len(ims),c):
    h=max(i.height for _,i in ims[r:r+c])
    for j,(n,i) in enumerate(ims[r:r+c]): S.paste(i,(j*(W+20),y+16));d.text((j*(W+20)+4,y+2),n,fill='black')
    y+=h+24
S.crop((0,0,W*c+40,y)).save('/tmp/w/ciz/m4h/t.png')
