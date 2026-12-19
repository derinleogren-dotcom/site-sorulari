"""Gemini sahnesi + kodla çizilen okunaklı metin kartı(ları).
Kullanım: python3 kompoze.py <sahne.png|-> <kart.json> <cikti.png>
kart.json: {"yer": "sag"|"alt"|"yalniz", "kartlar": [{"baslik": "...", "satirlar": ["...", "..."], "etiket": "1"}]}
'yalniz' ya da sahne '-' ise yalnız kartlar çizilir (afiş, mesaj, gazete kupürü gibi)."""
import sys,json,textwrap
from PIL import Image,ImageDraw,ImageFont
FB="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"; FR="/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
def kart(k,w):
    fb=ImageFont.truetype(FB,40); fr=ImageFont.truetype(FR,34)
    sat=[]
    for s in k.get("satirlar",[]): sat+=textwrap.wrap(s,max(10,int(w/19))) or [""]
    bas=textwrap.wrap(k.get("baslik",""),max(10,int(w/23)))
    h=40+len(bas)*52+len(sat)*46+40+(10 if bas else 0)
    im=Image.new("RGB",(w,h),"white"); d=ImageDraw.Draw(im)
    d.rounded_rectangle((3,3,w-4,h-4),24,outline=(60,70,80),width=5,fill=(252,250,244))
    y=36; x=36
    if k.get("etiket"):
        d.rounded_rectangle((x,y-6,x+62,y+56),12,outline=(60,70,80),width=4,fill="white"); d.text((x+31,y+25),k["etiket"],font=fb,fill="black",anchor="mm"); x+=84
    for b in bas: d.text((x,y),b,font=fb,fill=(30,30,30)); y+=52
    if bas: y+=10
    for s in sat: d.text((36,y),s,font=fr,fill=(30,30,30)); y+=46
    return im
def main(sp,kp,op):
    K=json.load(open(kp)); yer=K.get("yer","sag")
    sahne=None if sp=="-" or yer=="yalniz" else Image.open(sp).convert("RGB")
    if sahne is not None and sahne.width<2400: sahne=sahne.resize((2400,int(sahne.height*2400/sahne.width)))
    kw=900 if (sahne is not None and yer=="sag") else (2400 if sahne is not None else 1400)
    n=len(K["kartlar"]); 
    if sahne is None and n>1: kw=int((2400-24*(n+1))/n) if n<=3 else 1100
    ks=[kart(k,kw) for k in K["kartlar"]]
    if sahne is None:
        if n<=3: W=sum(k.width for k in ks)+24*(n+1); H=max(k.height for k in ks)+48; out=Image.new("RGB",(W,H),"white"); x=24
        else: W=kw*2+72; rows=(n+1)//2; H=sum(max(k.height for k in ks[i:i+2]) for i in range(0,n,2))+24*(rows+1); out=Image.new("RGB",(W,H),"white")
        if n<=3:
            for k in ks: out.paste(k,(x,24)); x+=k.width+24
        else:
            y=24
            for i in range(0,n,2):
                for j,k in enumerate(ks[i:i+2]): out.paste(k,(24+j*(kw+24),y))
                y+=max(k.height for k in ks[i:i+2])+24
    elif yer=="sag":
        sw=sahne.width*1500//sahne.width; s2=sahne.resize((1500,int(sahne.height*1500/sahne.width)))
        H=max(s2.height,sum(k.height for k in ks)+24*(n-1)); out=Image.new("RGB",(1500+24+kw,H),"white"); out.paste(s2,(0,(H-s2.height)//2)); y=(H-(sum(k.height for k in ks)+24*(n-1)))//2
        for k in ks: out.paste(k,(1524,y)); y+=k.height+24
    else:
        H=sahne.height+24+sum(k.height+24 for k in ks); out=Image.new("RGB",(2400,H),"white"); out.paste(sahne,(0,0)); y=sahne.height+24
        for k in ks: out.paste(k,(0,y)); y+=k.height+24
    out.save(op,optimize=True); print(op,out.size)
if __name__=="__main__": main(*sys.argv[1:4])
