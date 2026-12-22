import sys
from PIL import Image,ImageDraw
import glob
k,cols=sys.argv[1],int(sys.argv[2]);sel=sys.argv[3:]
fs=[f for f in sorted(glob.glob(f'/tmp/w/ciz/{k}/{k}_*.png')) if not sel or any(s in f for s in sel)]
W=1900//cols;im=[]
for f in fs:
    a=Image.open(f).convert('RGB');a=a.resize((W-12,int(a.height*(W-12)/a.width)));im.append((f[-9:-4],a))
rows=[im[i:i+cols] for i in range(0,len(im),cols)];H=sum(max(a.height for _,a in r)+30 for r in rows)
s=Image.new('RGB',(1900,H),'#999');d=ImageDraw.Draw(s);y=0
for r in rows:
    for i,(n,a) in enumerate(r): d.text((i*W+4,y+4),n,fill='black');s.paste(a,(i*W+4,y+22))
    y+=max(a.height for _,a in r)+30
s.save('/tmp/w/ciz/t4b/_t.png')
