import sys,glob,os
from PIL import Image,ImageDraw,ImageFont
F=ImageFont.load_default(20);k=sys.argv[1];n=int(sys.argv[2]) if len(sys.argv)>2 else 9
L=sorted(glob.glob(f'/tmp/w/ciz/{k}/*.png'));c=3
if len(sys.argv)>3: L=[g for g in L if any(a in g for a in sys.argv[3].split(','))]
for s in range(0,len(L),n):
    S=[Image.open(g).convert('RGB') for g in L[s:s+n]]
    for m in S:m.thumbnail((640,640))
    y=0;Y=[]
    for i in range(0,len(S),c):h=max(m.size[1] for m in S[i:i+c]);Y.append(y);y+=h+36
    P=Image.new('RGB',(c*655,y),'#ccc');D=ImageDraw.Draw(P)
    for i,m in enumerate(S):
        P.paste(m,(i%c*655+5,Y[i//c]+28));D.text((i%c*655+5,Y[i//c]+2),os.path.basename(L[s+i]),fill='black',font=F)
    p=f'/tmp/w/ciz/t4f/tem/v{sys.argv[4]}_{k}_{s//n+1}.png';P.save(p);print(p,P.size)
