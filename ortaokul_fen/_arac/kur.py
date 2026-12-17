# Ortaokul Fen kazanım havuzu kurucu: python3 kur.py <kazanim_klasoru>
# klasörde sorular.py: KOD, AD, T (test listesi), O (OYSS listesi), ve isteğe bağlı cizimler (fn(ax) sözlüğü CIZ)
import sys, os, json, random, importlib.util, re
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image, Table, KeepTogether, PageBreak
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics; from reportlab.pdfbase.ttfonts import TTFont
F="/usr/share/fonts/truetype/dejavu/"
pdfmetrics.registerFont(TTFont("D",F+"DejaVuSans.ttf")); pdfmetrics.registerFont(TTFont("DB",F+"DejaVuSans-Bold.ttf"))
from reportlab.lib.fonts import addMapping; addMapping("D",0,0,"D"); addMapping("D",1,0,"DB"); addMapping("D",0,1,"D"); addMapping("D",1,1,"DB")
plt.rcParams["font.family"]="DejaVu Sans"
d=sys.argv[1]; spec=importlib.util.spec_from_file_location("s",os.path.join(d,"sorular.py")); S=importlib.util.module_from_spec(spec); spec.loader.exec_module(S)
L="ABCD"; os.makedirs(f"{d}/gorseller",exist_ok=True)
def harfler(n,seed,sabit={}):
    r=random.Random(seed)
    while True:
        h=list("ABCD"*(n//4+1))[:n]
        for v in sabit.values(): h.remove(v)
        r.shuffle(h)
        for i in sorted(sabit): h.insert(i,sabit[i])
        if all(not(h[i]==h[i-1]==h[i-2]) for i in range(2,n)): return h
def ciz(ad):
    p=f"{d}/gorseller/{ad}.png"
    if not os.path.exists(p):
        fig,ax=plt.subplots(figsize=S.CIZ[ad][1] if isinstance(S.CIZ[ad],tuple) else (5,3)); fn=S.CIZ[ad][0] if isinstance(S.CIZ[ad],tuple) else S.CIZ[ad]
        fn(ax); fig.tight_layout(); fig.savefig(p,dpi=200); plt.close(fig)
    return f"gorseller/{ad}.png"
T=[]; H=harfler(len(S.T),S.KOD,{i:L[x["s"].index(x["dogru"])] for i,x in enumerate(S.T) if x.get("sira")})
for i,(x,h) in enumerate(zip(S.T,H),1):
    s=x["s"]
    if x.get("sira"):  # sıralı şıklar: doğru şık yerinde kalır, harf ona göre
        h=L[s.index(x["dogru"])]; sec=s
    else:
        sec=[None]*4; sec[L.index(h)]=s[0]; kal=iter(s[1:])
        for j in range(4):
            if sec[j] is None: sec[j]=next(kal)
    cel={}
    for j,t in enumerate(sec):
        if L[j]!=h:
            k=s.index(t); cel[L[j]]=x.get("cel",[None,None,None,None])[k] if k<len(x.get("cel",[]))+1 and x.get("cel") else None
    q=dict(no=i,kazanim=S.KOD,kaynak=x.get("kaynak","özgün (FeWrite, Maarif tarzı)"),kalip=x["kalip"],tip=x["tip"],zorluk=x["z"],
           baglam=x.get("baglam",True),kok=x["k"],secenekler=sec,cevap=h,cozum=x["coz"],celdiriciler=cel)
    if x.get("g"): q["gorsel"]=ciz(x["g"])
    T.append(q)
# ardışık kontrolü (sıralı şıklar sonrası)
seq=[q["cevap"] for q in T]
for i in range(2,len(seq)):
    if seq[i]==seq[i-1]==seq[i-2]: print("UYARI 3 ardışık:",i+1)
O=[]
for i,x in enumerate(S.O,1):
    parts=[]
    for j,p in enumerate(x["p"]):
        parts.append(dict(label="abcd"[j],kok=p[0],beklenen=p[1],puan=p[2],oy_no=f"{i}.{j+1}.",puanlama=dict(
            tam=f"{i}.{j+1}. TAM PUAN ({p[2]} PUAN)",tam_cevap=p[1],kismi=p[3],
            sifir="Yetersiz, yanlış, belirsiz cevaplar veya sorunun boş bırakılması sıfır puandır.")))
    q=dict(no=i,kazanim=S.KOD,kaynak="özgün (FeWrite, OYSS tarzı)",tur="açık uçlu",tip=x["tip"],zorluk=x["z"],kok=x["k"],parts=parts)
    if x.get("g"): q["gorsel"]=ciz(x["g"])
    O.append(q)
json.dump(dict(kazanim=S.KOD,ad=S.AD,sorular=T),open(f"{d}/site.json","w"),ensure_ascii=False,indent=1)
json.dump(dict(kazanim=S.KOD,ad=S.AD,sorular=O),open(f"{d}/oyss.json","w"),ensure_ascii=False,indent=1)
# istatistik
from collections import Counter
g=sum(1 for q in T if "gorsel" in q); print(S.KOD,"test",len(T),"oyss",len(O),"görselli %",round(100*g/len(T)),Counter(seq),Counter(q["zorluk"] for q in T),"kalıp",Counter(q["kalip"] for q in T),"mantık maks",Counter(q["tip"] for q in T).most_common(2))
# PDF
st=ParagraphStyle("n",fontName="D",fontSize=9.5,leading=13); sb=ParagraphStyle("b",parent=st,fontName="DB",fontSize=12,leading=16)
def P(t): t=t.replace("&","&amp;").replace("<","&lt;"); t=re.sub(r"\*\*(.+?)\*\*",r"<b>\1</b>",t,flags=re.S); return Paragraph(t.replace("\n","<br/>"),st)
def pdf(ad,coz):
    el=[Paragraph(f"{S.KOD} · {S.AD} — {'Çözümlü' if coz else 'Öğrenci'}",sb),Spacer(1,6)]
    for q in T:
        b=[P(f"**{q['no']}.** "+q["kok"])]
        if "gorsel" in q:
            from PIL import Image as PI; w,h=PI.open(f"{d}/{q['gorsel']}").size; W=min(300,w); b.append(Image(f"{d}/{q['gorsel']}",W,W*h/w))
        b+= [P(f"{L[j]}) {t}") for j,t in enumerate(q["secenekler"])]
        if coz: b.append(P(f"**Cevap {q['cevap']}.** {q['cozum']}"))
        el.append(KeepTogether(b+[Spacer(1,8)]))
    el+=[PageBreak(),Paragraph("OYSS (açık uçlu)",sb)]
    for q in O:
        b=[P(f"**{q['no']}.** "+q["kok"])]
        if "gorsel" in q:
            from PIL import Image as PI; w,h=PI.open(f"{d}/{q['gorsel']}").size; W=min(300,w); b.append(Image(f"{d}/{q['gorsel']}",W,W*h/w))
        for p in q["parts"]:
            b.append(P(f"{p['label']}) {p['kok']} ({p['puan']} puan)"))
            if coz: pu=p["puanlama"]; b.append(P(f"**{pu['tam']}:** {pu['tam_cevap']}<br/>**KISMİ PUAN:** {pu['kismi']}<br/>**SIFIR PUAN:** {pu['sifir']}"))
        el.append(KeepTogether(b+[Spacer(1,8)]))
    SimpleDocTemplate(f"{d}/{ad}",pagesize=A4,leftMargin=40,rightMargin=40,topMargin=36,bottomMargin=36).build(el)
pdf("ogrenci.pdf",False); pdf("cozumlu.pdf",True)
