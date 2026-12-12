# Gemini resimlerinden kırpılan parçalar + vektör yazı ve çerçeve (GS4). Ölçü: 1000 birim ≈ sütun eni (~80 mm); yazı ≥ 31 birim (≈7 pt).
import sys,io,base64
from PIL import Image,ImageFont
G='/mnt/project-files/gemini_kuyruk/sosyal/SB.5.1.1_'; T=sys.argv[1]; Y=sys.argv[2]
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
k=2048/700; P=[(28,28),(358,28),(28,358),(358,358)]; cap=['Sabah','Okulda (nöbet günü)','Öğleden sonra','Hafta sonu']
b=''
for i,((px,py),c) in enumerate(zip(P,cap)):
    x=(i%2)*505; y=(i//2)*450
    b+=f'<rect x="{x}" y="{y}" width="495" height="440" rx="10" fill="{BG}" stroke="{L}" stroke-width="3"/>'
    b+=txt(x+247,y+42,c,36,True,M,'middle',470)
    b+=kirp('T01',(sc(px,k),sc(py+60,k),sc(px+312,k),sc(py+312,k)),475,380,x+10,y+54)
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
b+=f'<circle cx="500" cy="300" r="98" fill="{M}"/>'+kirp('T02',(sc(270,k),sc(178,k),sc(430,k),sc(338,k)),184,184,408,208,'c0')
b+=f'<rect x="420" y="405" width="160" height="50" rx="10" fill="#fff" stroke="{M}" stroke-width="4"/>'+txt(500,442,'Kerem',34,True,M,'middle')
for i,(cx,cy) in enumerate([(55,112),(645,112),(52,417),(645,417)],1):
    X,Yc=[(50,95),(950,95),(50,510),(950,510)][i-1]
    b+=f'<circle cx="{X}" cy="{Yc}" r="47" fill="#fff" stroke="{M}" stroke-width="3"/>'+kirp('T02',(sc(cx-31,k),sc(cy-31,k),sc(cx+31,k),sc(cy+31,k)),88,88,X-44,Yc-44,f'c{i}')
open(T+'/SB.5.1.1_T02.svg','w').write(svg(1000,580,b,defs))
# ---------- T03: tahta (orijinal + büyük yazı)
im=img('T03'); Wd,Hd=im.size; s=1000/Wd
b=kirp('T03',(0,0,Wd,Hd),1000,Hd*s,0,0)
xs=[364,1072,1780]; ys=[308,824]; words=['Torun','İzci grubu','Kaleci','Aile','Okul meclisi','Nöbetçi öğrenci']
for i,wd in enumerate(words):
    x,y=xs[i%3]*s,ys[i//3]*s
    parts=wd.split(' ') if ' ' in wd else [wd]
    b+=txt(x+18,y+75,str(i+1),34,True,M)
    cy=y+(120 if len(parts)==1 else 100)
    for pp in parts: b+=txt(x+580*s/2,cy,pp,38,True,'#222','middle',580*s-20); cy+=42
open(T+'/SB.5.1.1_T03.svg','w').write(svg(1000,int(Hd*s),b))
# ---------- T04: yaka kartları (resim kırp + yazı)
k=2048/700
cards=[('1','Kütüphane Görevlisi','Okul Kütüphanesi',122,120),('2','Takım Kaptanı','Mahalle Futbol Takımı',403,120),('3','Gönüllü','Yeşil Doğa Derneği',122,455),('4','Koro Üyesi','Okul Korosu',403,455)]
b=''
for i,(n,r,g,px,py) in enumerate(cards):
    x=(i%2)*505; y=(i//2)*400
    b+=f'<rect x="{x}" y="{y}" width="495" height="390" rx="16" fill="#fff" stroke="#999" stroke-width="3"/><rect x="{x+215}" y="{y+8}" width="65" height="18" rx="5" fill="#9a9a9a"/>'
    b+=kirp('T04',(sc(px,k),sc(py,k),sc(px+175,k),sc(py+145,k)),300,230,x+97,y+38)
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
ev=[('2022','İlkokula başladı','öğrenci',100),('2024','Kardeşi doğdu','abla',238),('Eylül 2026','Ortaokula başladı','5/C öğrencisi',375),('Ekim 2026','Okul gazetesi kulübüne girdi','muhabir',513)]
b=f'<line x1="45" y1="10" x2="45" y2="860" stroke="{M}" stroke-width="10"/><polygon points="20,850 45,900 70,850" fill="{M}"/>'
for i,(t,o,r,py) in enumerate(ev):
    y=20+i*215
    b+=f'<circle cx="45" cy="{y+90}" r="20" fill="{M}" stroke="#fff" stroke-width="5"/><line x1="65" y1="{y+90}" x2="100" y2="{y+90}" stroke="{M}" stroke-width="5"/>'
    b+=f'<rect x="100" y="{y}" width="895" height="180" rx="16" fill="#fff" stroke="{M}" stroke-width="4"/>'
    b+=txt(125,y+55,t,40,True,M,maxw=600)+txt(125,y+105,o,36,False,'#222',maxw=640)+txt(125,y+155,'Rol: '+r,38,True,M,maxw=640)
    b+=kirp('T08',(sc(384,k),sc(py,k),sc(463,k),sc(py+85,k)),170,165,815,y+8)
open(T+'/SB.5.1.1_T08.svg','w').write(svg(1000,910,b))
# ---------- T09: pano (mantar doku + not kartları)
k=2336/700
cork=img('T09').crop((sc(80,k),sc(600,k),sc(440,k),sc(640,k))).resize((1000,110))
bb=io.BytesIO(); cork.save(bb,'JPEG',quality=80); cb=base64.b64encode(bb.getvalue()).decode()
b=f'<rect x="0" y="0" width="1000" height="760" rx="14" fill="#c8a06a"/>'
for yy in range(0,760,110): b+=f'<image x="0" y="{yy}" width="1000" height="110" preserveAspectRatio="none" xlink:href="data:image/jpeg;base64,{cb}"/>'
b+=f'<rect x="0" y="0" width="1000" height="760" rx="14" fill="none" stroke="#b07a3c" stroke-width="18"/>'
b+=f'<rect x="60" y="35" width="880" height="110" rx="6" fill="{M}"/>'+txt(500,105,'5/B SINIFI GÖREV ÇİZELGESİ',44,True,'#fff','middle',840)
notes=[('Sınıf başkanı','Ece','İstek ve önerileri','öğretmene iletir.',258),('Nöbetçiler','Can, Mina','Teneffüste pencereyi','açar, tahtayı siler.',352),('Kütüphane','sorumlusu: Arda','Kitapların kaydını','tutar.',447),('Geri dönüşüm','sorumlusu: Selin','Atık kutularını haftada','bir boşaltır.',537)]
for i,(a,a2,c,d,py) in enumerate(notes):
    x=35+(i%2)*475; y=175+(i//2)*285
    b+=f'<rect x="{x}" y="{y}" width="455" height="260" rx="10" fill="#fff" stroke="{L}" stroke-width="3"/><circle cx="{x+30}" cy="{y+22}" r="10" fill="#c0392b"/><circle cx="{x+425}" cy="{y+22}" r="10" fill="#2e6fb5"/>'
    b+=kirp('T09',(sc(105,k),sc(py-22,k),sc(165,k),sc(py+22,k)),95,70,x+20,y+45)
    b+=txt(x+130,y+75,a,34,True,M,maxw=310)+txt(x+130,y+117,a2,34,True,M,maxw=310)+txt(x+25,y+180,c,33,False,'#222',maxw=410)+txt(x+25,y+225,d,33,False,'#222',maxw=410)
open(T+'/SB.5.1.1_T09.svg','w').write(svg(1000,760,b))
# ---------- Y03: önce–sonra
k=2720/700
b=''
for i,(hd,lines,(a,c)) in enumerate([('İlkokulda (4. sınıf)',[('Grup:',True),('4/A sınıfı',False),('Rol:',True),('nöbetçi öğrenci',False)],(50,302)),
                                     ('Ortaokulda (5. sınıf)',[('Gruplar:',True),('5/C sınıfı, satranç kulübü',False),('Roller:',True),('sınıf temsilcisi, kulüp üyesi',False)],(398,650))]):
    x=i*540
    b+=f'<rect x="{x}" y="0" width="460" height="560" rx="16" fill="#fff" stroke="{M}" stroke-width="4"/><rect x="{x}" y="0" width="460" height="60" rx="16" fill="{M}"/><rect x="{x}" y="40" width="460" height="20" fill="{M}"/>'
    b+=txt(x+230,43,hd,34,True,'#fff','middle',430)
    b+=kirp('Y03',(sc(a,k),sc(78,k),sc(c,k),sc(248,k)),436,260,x+12,72)
    yy=380
    for t,bo in lines: b+=txt(x+22,yy,t,37,bo,M if bo else '#222',maxw=420); yy+=46
b+=f'<polygon points="470,270 525,300 470,330" fill="{M}"/><rect x="462" y="288" width="15" height="24" fill="{M}"/>'
open(Y+'/SB.5.1.1_Y03.svg','w').write(svg(1000,560,b))
print('ok')
