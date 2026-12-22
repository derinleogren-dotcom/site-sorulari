import sys,glob,os
from PIL import Image,ImageDraw
k,a,b=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);f=sorted(glob.glob(f'/tmp/w/ciz/{k}/*.png'))[a:b]
W=640;c=3;H=450;o=Image.new('RGB',((W+10)*c,H*((len(f)+c-1)//c)),'#888');d=ImageDraw.Draw(o)
for n,p in enumerate(f):
    i=Image.open(p).convert('RGB');s=min(W/i.width,424/i.height);i=i.resize((int(i.width*s),int(i.height*s)),3)
    x,y=n%c*(W+10),n//c*H;o.paste(i,(x,y+20));d.text((x+4,y+4),os.path.basename(p),fill='white')
o.save(f'/tmp/w/ciz/m4d/t_{k}_{a}.png')
