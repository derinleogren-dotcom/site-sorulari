# Gemini PNG + vektör etiket (GS4) -> SVG (görsel gömülü JPEG)
import sys,io,base64,json
from PIL import Image,ImageFont
M="#7d140f"
FB="/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"; FR="/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
def tw(t,s,b): return ImageFont.truetype(FB if b else FR,int(s)).getlength(t)
def fit(t,s,b,maxw):
    while s>8 and tw(t,s,b)>maxw: s-=1
    return s
def esc(t): return t.replace('&','&amp;').replace('<','&lt;')
def kutu(x,y,w,h,lines,renk=M,hiza='middle',pad=None):
    # lines: [(metin, kalın, oran)]
    pad=pad or 0.06*w; n=len(lines); out=''
    base=h/(n+0.6)
    sizes=[fit(t,min(base*o,h*0.62),b,w-2*pad) for t,b,o in lines]
    s0=min(sizes) if len(set(o for _,_,o in lines))==1 else None
    tot=sum((s0 or s) for s in sizes)*1.18; cy=y+(h-tot)/2
    for (t,b,o),s in zip(lines,sizes):
        s=s0 or s; cy+=s*1.0
        X=x+w/2 if hiza=='middle' else x+pad
        out+=f'<text x="{X:.0f}" y="{cy:.0f}" font-family="Arial, Liberation Sans, sans-serif" font-size="{s}" font-weight="{"bold" if b else "normal"}" fill="{renk}" text-anchor="{"middle" if hiza=="middle" else "start"}">{esc(t)}</text>'
        cy+=s*0.18
    return out
def yap(png,etiketler,cikti,en=1400):
    im=Image.open(png).convert('RGB'); W,H=im.size
    k=en/W; im2=im.resize((en,int(H*k))); buf=io.BytesIO(); im2.save(buf,'JPEG',quality=86)
    s=f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 {W} {H}" width="{W}" height="{H}">'
    s+=f'<image x="0" y="0" width="{W}" height="{H}" xlink:href="data:image/jpeg;base64,{base64.b64encode(buf.getvalue()).decode()}"/>'
    for e in etiketler: s+=kutu(*e['kutu'],[tuple(l) for l in e['satirlar']],e.get('renk',M),e.get('hiza','middle'))
    open(cikti,'w').write(s+'</svg>')
