import sys,glob
from PIL import Image,ImageDraw,ImageFont
k=sys.argv[1];sec=sys.argv[2:];F=sorted(glob.glob(f'/tmp/w/ciz/{k}/*.png'))
if sec:F=[f for f in F if any(s+'_y' in f for s in sec)]
n=0
for a in range(0,len(F),9):
    S=Image.new('RGB',(1950,1500),'#888');d=ImageDraw.Draw(S);t=ImageFont.truetype('DejaVuSans-Bold.ttf',22)
    for i,f in enumerate(F[a:a+9]):
        m=Image.open(f).convert('RGB');m.thumbnail((636,466),Image.LANCZOS);x,y=(i%3)*650+7,(i//3)*500+28;S.paste(m,(x,y));d.text((x,y-26),f.split('_')[-2],fill='white',font=t)
    p=f'/tmp/w/ciz/m4c/t_{k}_{n}.png';S.crop((0,0,1950,500*((len(F[a:a+9])+2)//3))).save(p);print(p);n+=1
