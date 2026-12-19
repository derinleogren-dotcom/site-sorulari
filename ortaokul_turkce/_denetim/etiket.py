"""Kullanım: python3 etiket.py <png> "1,2,3" [--sira 0,2,1] [--dene]
Görseldeki boş numara kutularını/dairelerini bulur (okuma sırası: yukarıdan aşağı, soldan sağa) ve etiketleri yazar.
--dene: yazmadan kutuları listeler. --sira: kutu indekslerinin etiket sırası."""
import sys,argparse
sys.path.insert(0,'/home/user/arac')
from kutu import kutular
from PIL import Image,ImageDraw,ImageFont
F="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
ap=argparse.ArgumentParser(); ap.add_argument('png'); ap.add_argument('etiket',nargs='?',default=''); ap.add_argument('--sira'); ap.add_argument('--dene',action='store_true')
a=ap.parse_args()
k=kutular(a.png)
k.sort(key=lambda o:(round(o[1]/max(1,o[3]*0.6)),o[0]))
for i,o in enumerate(k): print(i,o)
if a.dene or not a.etiket: sys.exit()
et=[e.strip() for e in a.etiket.split(',')]
sira=[int(x) for x in a.sira.split(',')] if a.sira else list(range(len(et)))
im=Image.open(a.png).convert('RGB'); d=ImageDraw.Draw(im)
for e,i in zip(et,sira):
    x,y,w,h,_=k[i]; s=int(min(w,h)*(.62 if len(e)<2 else .5))
    d.text((x+w/2,y+h/2),e,font=ImageFont.truetype(F,s),fill='black',anchor='mm')
im.save(a.png,optimize=True); print('yazıldı',a.png)
