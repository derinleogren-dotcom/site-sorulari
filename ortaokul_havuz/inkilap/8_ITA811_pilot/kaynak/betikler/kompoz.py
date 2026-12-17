import base64,io,sys
from PIL import Image
SRC="/mnt/project-files/gemini_kuyruk/inkilap/"
OUT="/home/claude/fw/ortaokul/inkilap/8_ITA811_LGS/gorseller/"
def img(name,W):
    im=Image.open(SRC+name).convert("RGB"); r=W/im.width; im=im.resize((1600,round(im.height*1600/im.width)))
    b=io.BytesIO(); im.save(b,"JPEG",quality=86); return base64.b64encode(b.getvalue()).decode(), round(im.height*W/1600)
H='paint-order="stroke" stroke="#fff" stroke-width="7" stroke-linejoin="round"'
def t(x,y,s,f=30,c="#1d2a33",b=False,a="middle",it=False,rot=None,halo=True):
    r=f' transform="rotate({rot} {x} {y})"' if rot else ""
    return f'<text x="{x}" y="{y}" font-size="{f}" fill="{c}" text-anchor="{a}"{" font-weight=%sbold%s"%(chr(34),chr(34)) if b else ""}{" font-style=%sitalic%s"%(chr(34),chr(34)) if it else ""} {H if halo else ""}{r}>{s}</text>'
def svg(W,Hh,b64,ih,body,iw=None):
    return f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 {W} {Hh}" font-family="Arial, Helvetica, sans-serif"><rect width="{W}" height="{Hh}" fill="#fff"/><image href="data:image/jpeg;base64,{b64}" x="0" y="0" width="{iw or W}" height="{ih}"/>{body}</svg>'
# 10
b,ih=img("ITA811_LGS_10.png",1000)
body="".join([
 '<rect x="10" y="10" width="470" height="70" rx="8" fill="#fff" stroke="#7d140f" stroke-width="2.5"/>',
 t(245,58,"Osmanlı Devleti (1908)",42,"#7d140f",True,halo=False),
 t(330,262,"AVRUPA",50,"#444",True),t(800,160,"RUSYA",46,"#333",True),
 t(885,452,"ASYA",50,"#444",True),t(225,650,"AFRİKA",50,"#444",True),
 t(690,325,"Karadeniz",38,"#1f4e8c",it=True),t(575,482,"Akdeniz",38,"#1f4e8c",it=True),
 t(718,622,"Kızıldeniz",34,"#1f4e8c",it=True,rot=58),
 '<path d="M832 560 L900 610" stroke="#1f4e8c" stroke-width="2.5"/>',t(992,640,"Basra Körfezi",34,"#1f4e8c",it=True,a="end"),
 '<rect x="10" y="666" width="350" height="72" rx="6" fill="#fff" stroke="#888" stroke-width="2"/><rect x="24" y="682" width="40" height="38" fill="#9b1c1c"/>',
 t(76,714,"Osmanlı Devleti",38,a="start",halo=False)])
open(OUT+"10.svg","w").write(svg(1000,ih,b,ih,body))
# 11
b,ih=img("ITA811_LGS_11.png",750)
L=[("#f4a6a6","İngiltere"),("#9cc3f0","Fransa"),("#c8b8a0","Almanya"),("#f6c08a","Belçika"),("#a8d8a0","Portekiz"),("#c9b3e6","İtalya"),("#f3e38a","İspanya"),("#ffffff","Bağımsız devlet")]
leg=''
for i,(c,n) in enumerate(L):
    y=560+i*52
    leg+=f'<rect x="770" y="{y}" width="40" height="34" fill="{c}" stroke="#333" stroke-width="{3.5 if n.startswith("Bağ") else 1.2}"/>'+t(822,y+28,n,34,a="start",halo=False)
body="".join([
 '<rect x="785" y="20" width="290" height="70" rx="8" fill="#fff" stroke="#7d140f" stroke-width="2.5"/>',t(930,68,"Afrika (1914)",42,"#7d140f",True,halo=False),
 leg, t(598,472,"Etiyopya",36,b=True),
 '<path d="M108 496 L90 540" stroke="#333" stroke-width="2.5"/>',t(95,575,"Liberya",36,b=True),
 t(250,160,"Akdeniz",36,"#1f4e8c",it=True),t(150,665,"Atlas",36,"#1f4e8c",it=True),t(150,705,"Okyanusu",36,"#1f4e8c",it=True),t(690,610,"Hint",36,"#1f4e8c",it=True),t(690,650,"Okyanusu",36,"#1f4e8c",it=True)])
open(OUT+"11.svg","w").write(svg(1110,ih,b,ih,body,iw=750))
# 02
b,ih=img("ITA811_LGS_02.png",1000)
body=t(250,ih+40,"I. Görsel",32,b=True,halo=False)+t(750,ih+40,"II. Görsel",32,b=True,halo=False)
open(OUT+"2.svg","w").write(svg(1000,ih+56,b,ih,body))
print("ok")
