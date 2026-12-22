import sys,glob
from PIL import Image,ImageDraw
k,n=sys.argv[1],int(sys.argv[2]);f=sorted(glob.glob(f'/tmp/w/ciz/{k}/*.png'))
if len(sys.argv)>3:f=[x for x in f if any(x.endswith(a+'_y.png') for a in sys.argv[3:])]
for p in range(0,len(f),n):
    g=f[p:p+n];W,H=640,430;r=(len(g)+2)//3;S=Image.new('RGB',(3*W,r*H),'#889');d=ImageDraw.Draw(S)
    for i,x in enumerate(g):
        m=Image.open(x).convert('RGB');m.thumbnail((W-10,H-30));X,Y=i%3*W,i//3*H;S.paste(m,(X+5,Y+24));d.text((X+8,Y+6),x[-10:-6],fill='white')
    S.save(f'/tmp/w/ciz/m4j/s_{k}_{p//n}.png')
