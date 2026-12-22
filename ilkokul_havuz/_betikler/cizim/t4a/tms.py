import sys,glob,os
from PIL import Image,ImageDraw
out=sys.argv[1];W=int(sys.argv[2]);fs=[]
for a in sys.argv[3:]: fs+=sorted(glob.glob(f'/tmp/w/ciz/{a}/*.png'))
ims=[]
for f in fs:
    i=Image.open(f).convert('RGB');w=620;i=i.resize((w,i.height*w//i.width));ims.append((os.path.basename(f)[:-6],i))
c=W;cols=[0]*c;p=[]
for n,i in ims:
    k=cols.index(min(cols));p.append((k,cols[k],n,i));cols[k]+=i.height+34
C=Image.new('RGB',(c*640,max(cols)),'#888');d=ImageDraw.Draw(C)
for k,y,n,i in p: d.text((k*640+10,y+8),n,fill='white',font_size=18);C.paste(i,(k*640+10,y+30))
C.save(out);print(C.size)
