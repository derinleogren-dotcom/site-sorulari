"""Setin eldeki görsellerini numaralı temas sayfalarında toplar: python3 temas.py <ders>/<n>_sinif/<kod>"""
import os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from is_listesi import B,yukle,gyol
from PIL import Image,ImageDraw,ImageFont
kz=sys.argv[1].strip('/');U={}
for t in ('test','OYSS'):
    f=f'{B}/{kz}/{t}/sorular.json'
    for q in yukle(f)[1]:
        g=gyol(f,q)
        if g and os.path.exists(g) and not g.endswith('.svg'): U.setdefault(g,[]).append(f"{t[0]}{q['no']}")
d='/tmp/w/temas';os.makedirs(d,exist_ok=True);L=sorted(U.items());F=ImageFont.load_default(20)
for s in range(0,len(L),12):
    P=Image.new('RGB',(1560,1480),'white');D=ImageDraw.Draw(P)
    for i,(g,n) in enumerate(L[s:s+12]):
        m=Image.open(g).convert('RGBA');m.thumbnail((500,320));z=Image.new('RGBA',m.size,'white');z.alpha_composite(m)
        x,y=10+i%3*520,10+i//3*368;P.paste(z.convert('RGB'),(x,y+28));D.text((x,y),os.path.basename(g)+'  '+' '.join(n),fill='black',font=F)
    p=f"{d}/{kz.split('/')[-1]}_{s//12+1}.jpg";P.save(p,quality=82);print(p)
