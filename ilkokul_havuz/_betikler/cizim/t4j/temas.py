import sys,glob
from PIL import Image,ImageDraw
k=sys.argv[1];sec=sys.argv[2:] 
f=sorted(glob.glob(f'/tmp/w/ciz/{k}/*.png'));N=9;W=560
for s in range(0,len(f),N):
  cols=[[],[],[]];hs=[0]*3
  for p in f[s:s+N]:
    i=Image.open(p).convert('RGB');i=i.resize((W,int(i.height*W/i.width)));c=hs.index(min(hs));cols[c].append((p,i,hs[c]));hs[c]+=i.height+36
  S=Image.new('RGB',(3*W+40,max(hs)+10),'#bbb');d=ImageDraw.Draw(S)
  for c in range(3):
    for p,i,y in cols[c]:
      d.text((c*(W+15)+5,y+6),p.split('_')[-2]+' '+p.split('/')[-1],fill='red',font_size=22);S.paste(i,(c*(W+15)+5,y+32))
  S.save(f'/tmp/w/ciz/t4j/s_{k}_{s//N}.png')
