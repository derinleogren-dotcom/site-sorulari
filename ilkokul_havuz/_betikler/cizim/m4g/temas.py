import sys,glob
from PIL import Image,ImageDraw
kod=sys.argv[1];fs=sorted(glob.glob(f'/tmp/w/ciz/{kod}/*.png'));sec=sys.argv[2:]
if sec: fs=[f for f in fs if any('_'+s+'_' in f for s in sec)]
P=int(9)
for p in range(0,len(fs),P):
    W=Image.new('RGB',(1890,1500),'#888');d=ImageDraw.Draw(W);y=0;rows=fs[p:p+P]
    for r in range(0,len(rows),3):
        mh=0
        for c,f in enumerate(rows[r:r+3]):
            im=Image.open(f).convert('RGB');k=min(620/im.width,470/im.height);im=im.resize((int(im.width*k),int(im.height*k)));W.paste(im,(c*630+5,y+22));d.text((c*630+8,y+4),f.split('/')[-1],fill='white');mh=max(mh,im.height)
        y+=mh+28
    W.crop((0,0,1890,y)).save(f'/tmp/w/ciz/m4g/t_{kod}_{p}.png')
