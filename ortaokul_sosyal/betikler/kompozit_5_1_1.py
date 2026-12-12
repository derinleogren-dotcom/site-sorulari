# Gemini resimlerinden kırpılan parçalar + vektör yazı ve çerçeve (GS4). Ölçü: 1000 birim ≈ sütun eni (~80 mm); yazı ≥ 31 birim (≈7 pt).
import sys,io,base64
from PIL import Image,ImageFont
G='/home/claude/anim/SB.5.1.1_'; T=sys.argv[1]; Y=sys.argv[2]
M="#7d140f"; L="#b5574f"; BG="#fffaf7"; FONT='font-family="Arial, Liberation Sans, sans-serif"'
FB="/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"; FR="/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
_c={}
def img(k):
    if k not in _c: _c[k]=Image.open(G+k+'.png').convert('RGB')
    return _c[k]
def kirp(k,box,w,h,x,y,clip=None):
    im=img(k).crop(box).resize((int(w*2),int(h*2)))
    b=io.BytesIO(); im.save(b,'JPEG',quality=85)
    cp=f' clip-path="url(#{clip})"' if clip else ''
    return f'<image x="{x}" y="{y}" width="{w}" height="{h}" preserveAspectRatio="xMidYMid slice"{cp} xlink:href="data:image/jpeg;base64,{base64.b64encode(b.getvalue()).decode()}"/>'
def W(t,s,b): return ImageFont.truetype(FB if b else FR,int(s)).getlength(t)*1.04
def txt(x,y,t,s,b=False,renk=M,anc='start',maxw=None):
    if maxw:
        while s>31 and W(t,s,b)>maxw: s-=1
        if W(t,s,b)>maxw: print('⚠ sığmadı:',t,s)
    t=t.replace('&','&amp;')
    return f'<text x="{x}" y="{y}" {FONT} font-size="{s}" font-weight="{"bold" if b else "normal"}" fill="{renk}" text-anchor="{anc}">{t}</text>'
def svg(w,h,body,defs=''):
    return f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 {w} {h}" width="{w}" height="{h}"><defs>{defs}</defs><rect width="{w}" height="{h}" fill="#fff"/>{body}</svg>'
def sc(v,k): return int(v*k)
# ---------- T01: dört kare
k=2048/700; P=[(20,18),(359,18),(20,357),(359,357)]; cap=['Sabah','Okulda (nöbet günü)','Öğleden sonra','Hafta sonu']
b=''
for i,((px,py),c) in enumerate(zip(P,cap)):
    x=(i%2)*505; y=(i//2)*450
    b+=f'<rect x="{x}" y="{y}" width="495" height="440" rx="10" fill="{BG}" stroke="{L}" stroke-width="3"/>'
    b+=txt(x+247,y+42,c,36,True,M,'middle',470)
    b+=kirp('T01',(sc(px,k),sc(py+60,k),sc(px+322,k),sc(py+318,k)),475,380,x+10,y+54)
open(T+'/SB.5.1.1_T01.svg','w').write(svg(1000,890,b))
# ---------- T02: zihin haritası (vektör + kırpılmış resimler)
k=2336/700
defs=''.join(f'<clipPath id="c{i}"><circle cx="{cx}" cy="{cy}" r="{r}"/></clipPath>' for i,(cx,cy,r) in enumerate([(500,300,92),(50,95,44),(950,95,44),(50,510,44),(950,510,44)]))
b=''
br=[('Aile','Rol: ağabey',105,40),('5/B sınıfı','Rol: sınıf başkanı',555,40),('Basketbol takımı','Rol: kaptan',105,455),('Okul korosu','Rol: müzik kulübü',555,455)]
for g,r,x,y in br: b+=f'<line x1="500" y1="300" x2="{x+180}" y2="{y+52}" stroke="{M}" stroke-width="4"/>'
for g,r,x,y in br:
    b+=f'<rect x="{x}" y="{y}" width="340" height="110" rx="14" fill="#fff" stroke="{M}" stroke-width="4"/>'
    cx=x+170
    b+=txt(cx,y+48,g,38,True,M,'middle',315)+txt(cx,y+92,r,34,False,'#222','middle',315)
b+=f'<circle cx="500" cy="300" r="98" fill="{M}"/>'+kirp('T02',(sc(275,k),sc(180,k),sc(425,k),sc(330,k)),184,184,408,208,'c0')
b+=f'<rect x="420" y="405" width="160" height="50" rx="10" fill="#fff" stroke="{M}" stroke-width="4"/>'+txt(500,442,'Kerem',34,True,M,'middle')
for i,(cx,cy) in enumerate([(133,88),(565,88),(133,352),(565,340)],1):
    X,Yc=[(50,95),(950,95),(50,510),(950,510)][i-1]
    b+=f'<circle cx="{X}" cy="{Yc}" r="47" fill="#fff" stroke="{M}" stroke-width="3"/>'+kirp('T02',(sc(cx-46,k),sc(cy-46,k),sc(cx+46,k),sc(cy+46,k)),88,88,X-44,Yc-44,f'c{i}')
open(T+'/SB.5.1.1_T02.svg','w').write(svg(1000,580,b,defs))
# ---------- T03: tahta (orijinal + büyük yazı)
im=img('T03'); Wd,Hd=im.size; s=1000/Wd
b=kirp('T03',(0,0,Wd,Hd),1000,Hd*s,0,0)
xs=[400,1069,1741]; ys=[311,816]; words=['Torun','İzci grubu','Kaleci','Aile','Okul meclisi','Nöbetçi öğrenci']
for i,wd in enumerate(words):
    x,y=xs[i%3]*s,ys[i//3]*s
    parts=wd.split(' ') if ' ' in wd else [wd]
    b+=txt(x+14,y+62,str(i+1),34,True,M)
    cy=y+(108 if len(parts)==1 else 90)
    for pp in parts: b+=txt(x+580*s/2+12,cy,pp,38,True,'#222','middle',580*s-50); cy+=42
open(T+'/SB.5.1.1_T03.svg','w').write(svg(1000,int(Hd*s),b))
# ---------- T04: yaka kartları (resim kırp + yazı)
k=2048/700
cards=[('1','Kütüphane Görevlisi','Okul Kütüphanesi',120,138),('2','Takım Kaptanı','Mahalle Futbol Takımı',405,138),('3','Gönüllü','Yeşil Doğa Derneği',120,455),('4','Koro Üyesi','Okul Korosu',405,455)]
b=''
for i,(n,r,g,px,py) in enumerate(cards):
    x=(i%2)*505; y=(i//2)*400
    b+=f'<rect x="{x}" y="{y}" width="495" height="390" rx="16" fill="#fff" stroke="#999" stroke-width="3"/><rect x="{x+215}" y="{y+8}" width="65" height="18" rx="5" fill="#9a9a9a"/>'
    b+=kirp('T04',(sc(px,k),sc(py,k),sc(px+175,k),sc(py+135,k)),300,230,x+97,y+38)
    b+=f'<circle cx="{x+40}" cy="{y+60}" r="26" fill="{M}"/>'+txt(x+40,y+72,n,34,True,'#fff','middle')
    b+=f'<rect x="{x+20}" y="{y+280}" width="455" height="96" rx="10" fill="{BG}" stroke="{M}" stroke-width="3"/>'
    b+=txt(x+247,y+320,r,36,True,M,'middle',430)+txt(x+247,y+361,g,33,False,'#222','middle',430)
open(T+'/SB.5.1.1_T04.svg','w').write(svg(1000,790,b))
# ---------- T07: üç kare
k=3456/700; pan=[(10,222),(243,455),(477,688)]; cap=[('Evde:','ağabey'),('Okulda:','nöbetçi öğrenci'),('Mahallede:','kaleci')]
b=''
for i,((a,c),(l1,l2)) in enumerate(zip(pan,cap)):
    x=i*337
    b+=kirp('T07',(sc(a,k),sc(10,k),sc(c,k),sc(185,k)),327,270,x,0)
    b+=f'<rect x="{x}" y="278" width="327" height="92" rx="10" fill="{BG}" stroke="{M}" stroke-width="3"/>'
    b+=txt(x+163,y_:=318,l1,32,False,'#222','middle',310)+txt(x+163,358,l2,34,True,M,'middle',310)
open(T+'/SB.5.1.1_T07.svg','w').write(svg(1000,372,b))
# ---------- T08: zaman şeridi (vektör + küçük resimler)
k=2336/700
ev=[('2022','İlkokula başladı','öğrenci',(366,80,461,180)),('2024','Kardeşi doğdu','abla',(366,226,461,326)),('Eylül 2026','Ortaokula başladı','5/C öğrencisi',(345,380,461,476)),('Ekim 2026','Okul gazetesi kulübüne girdi','muhabir',(362,526,461,626))]
b=f'<line x1="45" y1="10" x2="45" y2="860" stroke="{M}" stroke-width="10"/><polygon points="20,850 45,900 70,850" fill="{M}"/>'
for i,(t,o,r,py) in enumerate(ev):
    y=20+i*215
    b+=f'<circle cx="45" cy="{y+90}" r="20" fill="{M}" stroke="#fff" stroke-width="5"/><line x1="65" y1="{y+90}" x2="100" y2="{y+90}" stroke="{M}" stroke-width="5"/>'
    b+=f'<rect x="100" y="{y}" width="895" height="180" rx="16" fill="#fff" stroke="{M}" stroke-width="4"/>'
    b+=txt(125,y+55,t,40,True,M,maxw=600)+txt(125,y+105,o,36,False,'#222',maxw=640)+txt(125,y+155,'Rol: '+r,38,True,M,maxw=640)
    b+=kirp('T08',tuple(sc(v,k) for v in py),170,165,815,y+8)
open(T+'/SB.5.1.1_T08.svg','w').write(svg(1000,910,b))
# ---------- T09: pano (mantar doku + not kartları)
k=2336/700
cork=img('T09').crop((sc(120,k),sc(138,k),sc(400,k),sc(163,k))).resize((1000,110))
bb=io.BytesIO(); cork.save(bb,'JPEG',quality=80); cb=base64.b64encode(bb.getvalue()).decode()
b=f'<rect x="0" y="0" width="1000" height="760" rx="14" fill="#c99a5b"/>'
b+=f'<rect x="0" y="0" width="1000" height="760" rx="14" fill="none" stroke="#b07a3c" stroke-width="18"/>'
b+=f'<rect x="60" y="35" width="880" height="110" rx="6" fill="{M}"/>'+txt(500,105,'5/B SINIFI GÖREV ÇİZELGESİ',44,True,'#fff','middle',840)
notes=[('Sınıf başkanı','Ece','İstek ve önerileri','öğretmene iletir.',(86,190,166,254)),('Nöbetçiler','Can, Mina','Teneffüste pencereyi','açar, tahtayı siler.',(93,304,167,378)),('Kütüphane','sorumlusu: Arda','Kitapların kaydını','tutar.',(90,424,164,498)),('Geri dönüşüm','sorumlusu: Selin','Atık kutularını haftada','bir boşaltır.',(92,538,160,614))]
for i,(a,a2,c,d,py) in enumerate(notes):
    x=35+(i%2)*475; y=175+(i//2)*285
    b+=f'<rect x="{x}" y="{y}" width="455" height="260" rx="10" fill="#fff" stroke="{L}" stroke-width="3"/><circle cx="{x+30}" cy="{y+22}" r="10" fill="#c0392b"/><circle cx="{x+425}" cy="{y+22}" r="10" fill="#2e6fb5"/>'
    b+=kirp('T09',tuple(sc(v,k) for v in py),95,int(95*(py[3]-py[1])/(py[2]-py[0])),x+20,y+40)
    b+=txt(x+130,y+75,a,34,True,M,maxw=310)+txt(x+130,y+117,a2,34,True,M,maxw=310)+txt(x+25,y+180,c,33,False,'#222',maxw=410)+txt(x+25,y+225,d,33,False,'#222',maxw=410)
open(T+'/SB.5.1.1_T09.svg','w').write(svg(1000,760,b))
# ---------- Y03: önce–sonra
k=2720/700
b=''
for i,(hd,lines,(a,c)) in enumerate([('İlkokulda (4. sınıf)',[('Grup:',True),('4/A sınıfı',False),('Rol:',True),('nöbetçi öğrenci',False)],(50,295)),
                                     ('Ortaokulda (5. sınıf)',[('Gruplar:',True),('5/C sınıfı, satranç kulübü',False),('Roller:',True),('sınıf temsilcisi, kulüp üyesi',False)],(405,650))]):
    x=i*540
    b+=f'<rect x="{x}" y="0" width="460" height="560" rx="16" fill="#fff" stroke="{M}" stroke-width="4"/><rect x="{x}" y="0" width="460" height="60" rx="16" fill="{M}"/><rect x="{x}" y="40" width="460" height="20" fill="{M}"/>'
    b+=txt(x+230,43,hd,34,True,'#fff','middle',430)
    b+=kirp('Y03',(sc(a,k),sc(92,k),sc(c,k),sc(238,k)),436,260,x+12,72)
    yy=380
    for t,bo in lines: b+=txt(x+22,yy,t,37,bo,M if bo else '#222',maxw=420); yy+=46
b+=f'<polygon points="470,270 525,300 470,330" fill="{M}"/><rect x="462" y="288" width="15" height="24" fill="{M}"/>'
open(Y+'/SB.5.1.1_Y03.svg','w').write(svg(1000,560,b))
print('ok')
