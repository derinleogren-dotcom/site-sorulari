import sys,glob,os
from PIL import Image,ImageDraw,ImageFont
k=sys.argv[1];V=sorted(glob.glob(f'/tmp/w/ciz/{k}/*.png'))
if len(sys.argv)>2:V=[v for v in V if any(a in v for a in sys.argv[2:])]
F=ImageFont.load_default(20)
for s in range(0,len(V),9):
    P=Image.new('RGB',(1590,1350),'#bbb');D=ImageDraw.Draw(P)
    for i,v in enumerate(V[s:s+9]):
        m=Image.open(v).convert('RGB');m.thumbnail((515,405));x,y=10+i%3*527,10+i//3*445;P.paste(m,(x,y+26));D.text((x,y),os.path.basename(v),fill='black',font=F)
    P.save(f'/tmp/w/ciz/m4i/t_{k}_{s//9+1}.jpg',quality=85);print(s//9+1)
