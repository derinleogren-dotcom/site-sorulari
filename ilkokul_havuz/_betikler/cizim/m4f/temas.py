import sys,glob,os
from PIL import Image,ImageDraw
k,p,n=sys.argv[1],int(sys.argv[2]),int(sys.argv[3])
f=sorted(glob.glob(f'/tmp/w/ciz/{k}/*.png'))
if len(sys.argv)>4:f=[x for x in f if any(s in x for s in sys.argv[4].split(','))]
f=f[p*n:p*n+n];W=620;im=[]
for x in f:
    i=Image.open(x).convert('RGB');i=i.resize((W-20,int(i.height*(W-20)/i.width)));im.append(i)
c=3;ys=[0]*c;pos=[]
for i in im:
    j=ys.index(min(ys));pos.append((j*W,ys[j]));ys[j]+=i.height+34
b=Image.new('RGB',(W*c,max(ys)),'#888');d=ImageDraw.Draw(b)
for i,q,x in zip(im,pos,f):b.paste(i,(q[0]+10,q[1]+24));d.text((q[0]+12,q[1]+5),os.path.basename(x),fill='yellow')
b.save('/tmp/m4f_t.png')
