import sys,glob
from PIL import Image,ImageDraw
k=sys.argv[1];n=int(sys.argv[2]) if len(sys.argv)>2 else 3
fs=sorted(glob.glob(f'/tmp/w/ciz/{k}/*.png'));W=700
for b in range(0,len(fs),n*4):
    cols=[[] for _ in range(n)];hs=[0]*n
    for f in fs[b:b+n*4]:
        i=Image.open(f).convert('RGB');i=i.resize((W-16,int(i.height*(W-16)/i.width)));c=hs.index(min(hs));cols[c].append((hs[c],i,f));hs[c]+=i.height+34
    S=Image.new('RGB',(W*n,max(hs)),'#888');d=ImageDraw.Draw(S)
    for c,l in enumerate(cols):
        for y,i,f in l: d.text((c*W+8,y+4),f.split('/')[-1],fill='yellow',font_size=22);S.paste(i,(c*W+8,y+30))
    S.save(f'/tmp/w/t4c_temas/{k}_{b//(n*4)}.png');print(k,b//(n*4),S.size)
