import sys
from PIL import Image,ImageDraw
W=530;ks=sys.argv[2:];n=3 if len(ks)>4 else 2
H=365;o=Image.new('RGB',(W*n,H*((len(ks)+n-1)//n)),'white');d=ImageDraw.Draw(o)
for i,k in enumerate(ks):
  w=Image.open(f'/tmp/w/ciz/b3/png/{k}.png').convert('RGB');w.thumbnail((W-8,H-8));o.paste(w,(i%n*W,i//n*H));d.text((i%n*W+5,i//n*H+3),k,fill='red')
o.save(f'/tmp/w/ciz/b3/k/{sys.argv[1]}.jpg',quality=85)
