import sys,glob
from PIL import Image,ImageDraw
k=sys.argv[1];c=int(sys.argv[2]);f=sorted(glob.glob(f'/tmp/w/ciz/T.4.4.{k}/*.png'));n=int(sys.argv[3]) if len(sys.argv)>3 else 99
for pg in range(0,len(f),n):
    a=f[pg:pg+n];W=2000//c;cols=[0]*c;P=[]
    for x in a:
        i=Image.open(x).convert('RGB');i=i.resize((W-10,int(i.height*(W-10)/i.width)),Image.LANCZOS);j=cols.index(min(cols));P.append((i,j*W,cols[j],x));cols[j]+=i.height+34
    S=Image.new('RGB',(2000,max(cols)),'#999');d=ImageDraw.Draw(S)
    for i,x,y,nm in P:d.text((x+4,y+4),nm.split('_')[-2],fill='red',font_size=24);S.paste(i,(x,y+32))
    S.save(f'/tmp/w/ciz/t4k/temas_{k}_{pg//n}.png');print(S.size)
