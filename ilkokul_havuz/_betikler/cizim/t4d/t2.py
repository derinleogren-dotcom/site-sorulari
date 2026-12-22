import sys,glob,os
from PIL import Image,ImageDraw,ImageFont
F=ImageFont.load_default(20);k=sys.argv[1];n=12;L=sorted(glob.glob(f'/tmp/w/ciz/{k}/*.png'));c=3
if len(sys.argv)>2: L=[g for g in L if any(a in g for a in sys.argv[2].split(','))]
os.makedirs('/tmp/w/ciz/t4d/tem',exist_ok=True)
for s in range(0,len(L),n):
    S=[Image.open(g).convert('RGB') for g in L[s:s+n]]
    for m in S:m.thumbnail((640,760))
    cols=[0]*c;P=Image.new('RGB',(c*655,4000),'#ccc');D=ImageDraw.Draw(P)
    for i,m in enumerate(S):
        j=cols.index(min(cols));P.paste(m,(j*655+5,cols[j]+26));D.text((j*655+5,cols[j]+2),os.path.basename(L[s+i]),fill='black',font=F);cols[j]+=m.size[1]+34
    p=f'/tmp/w/ciz/t4d/tem/{k}_{s//n+1}.png';P.crop((0,0,c*655,max(cols))).save(p);print(p)
