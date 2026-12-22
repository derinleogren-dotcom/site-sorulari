import sys,glob,os
from PIL import Image,ImageDraw,ImageFont
k=sys.argv[1];sec=sys.argv[2:]
L=[f for f in sorted(glob.glob(f'/tmp/w/ciz/{k}/*.png')) if not sec or any(s+'_y' in f for s in sec)]
F=ImageFont.load_default(24)
for s in range(0,len(L),9):
    P=Image.new('RGB',(1950,1500),'#eee');D=ImageDraw.Draw(P)
    for i,g in enumerate(L[s:s+9]):
        m=Image.open(g).convert('RGB');m.thumbnail((635,460));x,y=8+i%3*648,4+i//3*498;P.paste(m,(x,y+30));D.text((x,y),os.path.basename(g),fill='black',font=F)
    p=f'/tmp/w/ciz/m4e/t_{k}_{s//9}.png';P.save(p);print(p)
