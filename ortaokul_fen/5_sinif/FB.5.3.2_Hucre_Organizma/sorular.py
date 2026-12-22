from ciz import *
import textwrap as _tw
from matplotlib.patches import FancyBboxPatch, Ellipse, Polygon
def Q(tip,kalip,kurgu,z,k,s,cel,coz,g=None,islev=None,dogru=None,baglam=True):
    """dogru verilmezse s[0] doğrudur; verilirse şık sırası sabittir. cel: yalnız üç çeldiricinin gerekçesi."""
    d=s.index(dogru) if dogru else 0; c=list(cel); c.insert(d,None)
    q=dict(tip=tip,kalip=kalip,kurgu=kurgu,z=z,k=k,s=s,cel=c,coz=coz,baglam=baglam)
    if dogru: q.update(sira=True,dogru=dogru)
    if g: q.update(g=g,islev=islev)
    return q
def A(tip,z,k,p,g=None):
    q=dict(tip=tip,z=z,k=k,p=p)
    if g: q["g"]=g
    return q
# ---- çizim yardımcıları (1 birim ≈ 1 inç)
def _tuv(ax,W,H): ax.set_xlim(0,W); ax.set_ylim(0,H); ax.set_aspect("equal"); ax.axis("off")
def _sar(t,w,fs=9.5): return "\n".join("\n".join(_tw.wrap(p,max(4,int(w*(108/fs))))) for p in str(t).split("\n"))
def _kutu(ax,x,y,w,h,t="",fc="#fff",ec="#333",fs=9.5,b=False,r=.06,ha="center",lw=1.2):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle=f"round,pad=0,rounding_size={r}",fc=fc,ec=ec,lw=lw))
    if t: ax.text(x+w/2 if ha=="center" else x+.1,y+h/2,_sar(t,w-.16,fs),ha=ha,va="center",fontsize=fs,weight="bold" if b else "normal",linespacing=1.25)
def tb(bas,sat,w,fs=9.5,baslik=None):
    """veri tablosu: w sütun genişlikleri (inç)"""
    W=sum(w); al=lambda r:max(len(_sar(c,ww-.12,fs).split("\n")) for c,ww in zip(r,w))
    hs=[.17+.165*al(r) for r in [bas]+sat]; H=sum(hs)+(.3 if baslik else 0)
    def f(ax):
        _tuv(ax,W,H); y=H
        if baslik: ax.text(W/2,H-.13,baslik,ha="center",va="center",fontsize=fs+.5,weight="bold"); y-=.3
        for i,(r,h) in enumerate(zip([bas]+sat,hs)):
            x=0; y-=h
            for c,ww in zip(r,w):
                ax.add_patch(Rectangle((x,y),ww,h,fc="#dbe8f5" if i==0 else ("#fff" if i%2 else "#f6f8fa"),ec="#555",lw=.9))
                ax.text(x+ww/2,y+h/2,_sar(c,ww-.12,fs),ha="center",va="center",fontsize=fs,weight="bold" if i==0 else "normal",linespacing=1.2); x+=ww
    return (f,(W+.15,H+.15))
def kartlar(liste,n,w=1.85,h=1.0,fs=9.5,renk=("#fff7e0",),baslik=None):
    """liste: (başlık, metin) kartları, n sütun"""
    h=max([h]+[.42*bool(b)+.12+.165*len(_sar(t,w-.16,fs).split("\n")) for b,t in liste]); m=-(-len(liste)//n); W=n*(w+.12)-.12; H=m*(h+.12)-.12+(.32 if baslik else 0)
    def f(ax):
        _tuv(ax,W,H)
        if baslik: ax.text(W/2,H-.13,baslik,ha="center",va="center",fontsize=fs+.5,weight="bold")
        for i,(b,t) in enumerate(liste):
            x=(i%n)*(w+.12); y=H-(.32 if baslik else 0)-(i//n+1)*(h+.12)+.12
            _kutu(ax,x,y,w,h,fc=renk[i%len(renk)])
            if b: ax.text(x+w/2,y+h-.14,b,ha="center",va="center",fontsize=fs+.5,weight="bold"); ax.plot([x+.08,x+w-.08],[y+h-.27]*2,c="#999",lw=.7)
            ax.text(x+w/2,y+(h-(.27 if b else 0))/2,_sar(t,w-.16,fs),ha="center",va="center",fontsize=fs,linespacing=1.25)
    return (f,(W+.15,H+.15))
def zincir(kut,no=None,w=1.0,h=.62,ara=.36,fs=9.5,renk="#eaf3ea",baslik=None):
    W=len(kut)*w+(len(kut)-1)*ara; H=h+.3+(.3 if baslik else 0)
    def f(ax):
        _tuv(ax,W,H)
        if baslik: ax.text(W/2,H-.13,baslik,ha="center",va="center",fontsize=fs+.5,weight="bold")
        for i,t in enumerate(kut):
            x=i*(w+ara); _kutu(ax,x,0,w,h,t,fc=renk,fs=fs)
            if i<len(kut)-1:
                ok(ax,(x+w+.02,h/2),(x+w+ara-.02,h/2))
                if no: ax.text(x+w+ara/2,h/2+.17,no[i],ha="center",fontsize=fs,weight="bold",color="#b00")
    return (f,(W+.15,H+.15))
def _virgul(ax):
    import matplotlib.ticker as mt; ax.yaxis.set_major_locator(mt.MaxNLocator(8,steps=[1,2,5,10])); ax.yaxis.set_major_formatter(mt.FuncFormatter(lambda v,_:f"{round(v,3):g}".replace(".",",")))
def cb(ad,seri,yl,etk=None,xl=None,renk=("#5b8fc9","#f0b357","#8dbb77"),gen=(5.4,2.9),ust=None,birim="",yaz=True):
    """çubuk grafik; seri: tek liste ya da listeler"""
    if not isinstance(seri[0],(list,tuple)): seri=[seri]
    def f(ax):
        n=len(seri); g=.72/n; hat=("","//","..")
        for j,s in enumerate(seri):
            xs=[i+(j-(n-1)/2)*g for i in range(len(ad))]
            ax.bar(xs,s,g,color=renk[j],ec="#333",hatch=hat[j],label=etk[j] if etk else None)
            if yaz:
                for x,v in zip(xs,s): ax.text(x,v+max(map(max,seri))*.02,f"{v:g}".replace(".",",")+birim,ha="center",va="bottom",fontsize=9)
        ax.set_xticks(range(len(ad))); ax.set_xticklabels(ad,fontsize=9.5); ax.set_ylabel(yl,fontsize=9.5); ax.tick_params(axis="y",labelsize=9)
        ax.set_ylim(0,ust or max(map(max,seri))*1.18); ax.spines[["top","right"]].set_visible(False); ax.grid(axis="y",alpha=.3); ax.set_axisbelow(True)
        _virgul(ax)
        if xl: ax.set_xlabel(xl,fontsize=9.5)
        if etk: ax.legend(fontsize=9,frameon=False,loc="upper center",bbox_to_anchor=(.5,1.2),ncol=n)
    return (f,gen)
def cz(x,seri,xl,yl,etk=None,gen=(5.2,2.9),ust=None,alt=0):
    if not isinstance(seri[0],(list,tuple)): seri=[seri]
    def f(ax):
        for s,st,c,i in zip(seri,("-o","--s",":^"),("#1f5fa8","#b5531c","#3a7d34"),range(9)): ax.plot(x,s,st,c=c,clip_on=False,zorder=5,label=etk[i] if etk else None)
        ax.set_xticks(x); _virgul(ax); ax.set_ylim(alt,ust or max(map(max,seri))*1.12); ax.tick_params(labelsize=9); ax.set_xlabel(xl,fontsize=9.5); ax.set_ylabel(yl,fontsize=9.5); ax.grid(alpha=.35); ax.spines[["top","right"]].set_visible(False)
        if etk: ax.legend(fontsize=9,frameon=False,loc="upper center",bbox_to_anchor=(.5,1.2),ncol=len(seri))
    return (f,gen)
def pasta(ad,de,gen=(4.6,2.6),baslik=None,birim="%"):
    def f(ax):
        w,_=ax.pie(de,startangle=90,counterclock=False,colors=["#bcd4ec","#f6d59b","#c9e0bd","#e8c6d6","#ddd"],wedgeprops=dict(ec="#333"))
        for p,a,v in zip(w,ad,de):
            t=np.radians((p.theta1+p.theta2)/2); ax.text(.62*np.cos(t),.62*np.sin(t),f"%{v}" if birim=="%" else f"{v}{birim}",ha="center",va="center",fontsize=9.5,weight="bold")
            ax.annotate(a,(np.cos(t),np.sin(t)),(1.22*np.cos(t),1.18*np.sin(t)),ha="left" if np.cos(t)>0 else "right",va="center",fontsize=9.5)
        if baslik: ax.set_title(baslik,fontsize=10,weight="bold")
    return (f,gen)
def defter(bas,sat,W=4.6,fs=10,no=False):
    """çizgili defter sayfası; sat satır listesi"""
    H=.55+.3*len(sat)
    def f(ax):
        _tuv(ax,W,H); ax.add_patch(Rectangle((0,0),W,H,fc="#fffdf4",ec="#888")); ax.plot([.42,.42],[0,H],c="#e08080",lw=1)
        ax.text(W/2+.2,H-.23,bas,ha="center",va="center",fontsize=fs+.5,weight="bold")
        for i,t in enumerate(sat):
            y=H-.62-.3*i; ax.plot([0,W],[y-.12]*2,c="#a9c4de",lw=.7); ax.text(.52,y,t,va="center",fontsize=fs)
            if no: ax.text(.22,y,f"{i+1}.",ha="center",va="center",fontsize=fs,weight="bold")
    return (f,(W+.15,H+.15))
def konusma(liste,W=5.4,fs=9.5,baslik=None):
    """mesajlaşma ekranı: (ad, metin)"""
    sr=[_sar(t,W-1.75,fs) for _,t in liste]; hs=[.2+.165*len(s.split("\n")) for s in sr]; H=sum(hs)+.1*len(hs)+(.32 if baslik else 0)
    def f(ax):
        _tuv(ax,W,H); y=H
        if baslik: ax.add_patch(Rectangle((0,H-.28),W,.28,fc="#2f6f62",ec="none")); ax.text(W/2,H-.14,baslik,ha="center",va="center",fontsize=fs+.5,weight="bold",color="w"); y-=.36
        for i,((a,_),s,h) in enumerate(zip(liste,sr,hs)):
            y-=h; x=.85; ax.add_patch(Circle((.36,y+h/2+.06),.12,fc="#ccd9e8",ec="#456")); ax.text(.36,y+h/2-.14,a,ha="center",va="center",fontsize=9,weight="bold")
            _kutu(ax,x,y,W-x-.05,h,fc="#fff",ec="#8a9",r=.1); ax.text(x+.12,y+h/2,s,va="center",fontsize=fs,linespacing=1.2); y-=.1
    return (f,(W+.15,H+.15))
def agac(d,W=5.6,H=2.9,fs=9.5):
    """d: soru düğümleri/çıkışlar (x,y,w,metin,tür) ve d[1] bağlar (i,j,etiket)"""
    nod,bag=d
    def f(ax):
        _tuv(ax,W,H)
        for i,j,e in bag:
            a,b=nod[i],nod[j]; ax.plot([a[0],b[0]],[a[1],b[1]],c="#555",lw=1.2,zorder=0)
            if e: ax.text((a[0]+b[0])/2,(a[1]+b[1])/2,e,ha="center",va="center",fontsize=9,weight="bold",color="#b00",bbox=dict(fc="w",ec="none",pad=1.2))
        for x,y,w,t,c in nod:
            s=_sar(t,w-.12,fs); h=.18+.165*len(s.split("\n")); _kutu(ax,x-w/2,y-h/2,w,h,fc="#ffe9b8" if c else "#e6f0fa"); ax.text(x,y,s,ha="center",va="center",fontsize=fs,weight="bold" if c else "normal",linespacing=1.2)
    return (f,(W+.15,H+.15))
KOD="FB.5.3.2"; AD="Hücre-doku-organ-sistem-organizma kavramlarını yapılandırabilme"
# ---- bu kazanıma özgü çizimler
def _topluluk(ax,x,y,tur,s=1):
    R=np.random.RandomState(4)
    def sek(i,a,b,r=.075):
        if i==0: ax.add_patch(Circle((a,b),r,fc="#5b8fc9",ec="#222",lw=.8))
        elif i==1: ax.add_patch(Rectangle((a-r,b-r),2*r,2*r,fc="#fff",ec="#222",lw=1.2))
        else: ax.add_patch(Polygon([(a-r,b-r),(a+r,b-r),(a,b+r*1.1)],fc="#666",ec="#222",lw=.8))
    def grup(i,cx,cy,n=5,r=.2):
        for t in np.linspace(0,2*np.pi,n,endpoint=False)+.3: sek(i,cx+r*np.cos(t),cy+r*np.sin(t))
    if tur=="tek": sek(0,x,y,.1)
    if tur=="ayni":
        for a in range(4):
            for b in range(3): sek(0,x-.33+a*.22,y-.22+b*.22)
    if tur in("uclu","ikikume"):
        for k in ((0,) if tur=="uclu" else (-.33,.33)):
            f=.95 if tur=="uclu" else .56
            ax.add_patch(Circle((x+k,y),.52 if tur=="uclu" else .31,fc="none",ec="#444",lw=1.2,ls="--"))
            for i,t in enumerate((90,210,330)):
                a=np.radians(t); cx,cy=x+k+.27*f*np.cos(a),y+.27*f*np.sin(a)
                for t2 in (0,120,240): sek(i,cx+.1*f*np.cos(np.radians(t2)),cy+.1*f*np.sin(np.radians(t2)),.075*f)
        if tur=="ikikume": ax.add_patch(Ellipse((x,y),1.45,1.05,fc="none",ec="#111",lw=1.8))
def topluluklar(ax):
    _tuv(ax,5.8,1.65)
    for i,(t,e) in enumerate(zip(("ikikume","ayni","tek","uclu"),"KLMN")): _topluluk(ax,.75+i*1.44,.95,t); ax.text(.75+i*1.44,.1,e,ha="center",fontsize=11,weight="bold")
def harita(ax):
    _tuv(ax,5.0,3.0); ax.add_patch(Rectangle((.05,.05),4.9,2.9,fc="#eef3f8",ec="#111",lw=2.4)); ax.text(4.8,2.72,"ülke",ha="right",va="center",fontsize=10)
    ax.add_patch(Rectangle((.25,.2),3.6,2.5,fc="#dce9d5",ec="#222",lw=1.8)); ax.text(3.7,2.48,"il",ha="right",va="center",fontsize=10)
    ax.add_patch(Rectangle((.45,.35),2.55,1.9,fc="#f7e7bd",ec="#333",lw=1.4)); ax.text(2.9,2.05,"ilçe",ha="right",va="center",fontsize=10)
    ax.add_patch(Rectangle((.65,.5),1.6,1.25,fc="#fff",ec="#333",lw=1.2)); ax.text(2.17,1.57,"mahalle",ha="right",va="center",fontsize=9.5)
    for i in range(4):
        for j in range(2): ax.add_patch(Rectangle((.75+i*.36,.6+j*.4),.22,.2,fc="#d9776a",ec="#333",lw=.8)); ax.add_patch(Polygon([(.72+i*.36,.8+j*.4),(1+i*.36,.8+j*.4),(.86+i*.36,.93+j*.4)],fc="#a33",ec="#333",lw=.8))
    ax.annotate("ev",(1.93,.72),(2.6,.75),fontsize=10,va="center",arrowprops=dict(arrowstyle="-",lw=.9))
def merdiven(ax):
    _tuv(ax,5.4,2.7)
    for i in range(5): ax.add_patch(Rectangle((.1+i*1.04,.1),1.04,.42*(i+1),fc="#e3d3b8",ec="#444")); ax.text(.62+i*1.04,.1+.42*(i+1)-.2,str(i+1),ha="center",va="center",fontsize=11,weight="bold")
    ax.text(.62,.68,"HÜCRE",ha="center",fontsize=9.5,weight="bold"); ax.text(4.78,2.36,"ORGANİZMA",ha="center",fontsize=9.5,weight="bold")
def venn(ax):
    _tuv(ax,5.0,2.3)
    for x,c,t in ((1.85,"#bcd4ec","DOKU"),(3.15,"#f6d59b","ORGAN")): ax.add_patch(Circle((x,1.05),1.02,fc=c,ec="#333",alpha=.6)); ax.text(x+(-.5 if x<2.5 else .5),2.16,t,ha="center",va="center",fontsize=10,weight="bold")
    for x,t in ((1.4,"I"),(2.5,"II"),(3.6,"III")): ax.text(x,1.05,t,ha="center",va="center",fontsize=13,weight="bold")
    ax.text(4.65,.2,"IV",fontsize=13,weight="bold",ha="center"); ax.add_patch(Rectangle((.05,.02),4.9,2.26,fc="none",ec="#333"))
def elipsler(ax):
    _tuv(ax,5.0,2.5)
    for i,(w,h,e) in enumerate(((4.9,2.4,"P"),(3.95,1.95,"N"),(3.0,1.5,"M"),(2.05,1.05,"L"),(1.05,.58,"K"))):
        cx=w/2+.05; ax.add_patch(Ellipse((cx,1.25),w,h,fc=("#eef3f8","#dfe9f3","#f7efd9","#f3dfc6","#e6c3b0")[i],ec="#333")); ax.text(cx+w/2-(.24 if i<4 else .52),1.25,e,ha="center",va="center",fontsize=11,weight="bold")
CIZ={
"P02":agac(([(2.8,2.65,2.3,"Tek bir hücreden mi oluşur?",0),(.75,1.95,.9,"1. çıkış",1),(3.3,1.95,2.5,"Yalnız benzer hücrelerden mi oluşur?",0),(1.5,1.1,.9,"2. çıkış",1),(4.0,1.1,2.5,"Birden çok organdan mı oluşur?",0),(2.8,.25,.9,"3. çıkış",1),(5.05,.25,.9,"4. çıkış",1)],[(0,1,"Evet"),(0,2,"Hayır"),(2,3,"Evet"),(2,4,"Hayır"),(4,5,"Evet"),(4,6,"Hayır")])),
"P03":(harita,(5,3.0)),
"P06":zincir(["Kas hücresi","Kas dokusu","Dolaşım sistemi","Kalp","İnsan"],w=.88,h=.62,ara=.3,baslik="Poyraz'ın zinciri (basitten karmaşığa)"),
"P07":tb(["Doku çeşidi","Mide","Kalp","Kol kasından alınan lif demeti"],[["Örtü dokusu","var","var","yok"],["Kas dokusu","var","var","var"],["Sinir dokusu","var","var","yok"]],[1.4,.9,.9,2.1]),
"P09":kartlar([("K kartı","sinir hücresi\nsinir dokusu\nbeyin\nsinir sistemi"),("L kartı","kas hücresi\nkas dokusu\nmide\nsindirim sistemi"),("M kartı","kemik hücresi\nkas dokusu\nkalp\ndolaşım sistemi"),("N kartı","kemik hücresi\nkemik dokusu\nuyluk kemiği\ndestek ve hareket sistemi")],4,w=1.32,h=1.3),
"P11":(topluluklar,(5.8,1.65)),
"P12":(venn,(5.0,2.3)),
"P13":pasta(["Kas dokusu","Örtü dokusu","Bağ dokusu","Sinir dokusu"],[50,25,15,10],baslik="Midenin yapısı (temsilî)"),
"P14":kartlar([("1","kalp"),("2","kas dokusu"),("3","solunum sistemi"),("4","çam ağacı"),("5","mide"),("6","sinir hücresi"),("7","kedi"),("8","kemik dokusu"),("9","yaprak")],3,w=1.5,h=.58),
"P20":cb(["Dinlenirken","Yürürken","Koşarken"],[[18,26,40],[78,105,150]],"Bir dakikadaki sayı",etk=["Nefes sayısı","Nabız"]),
"P21":tb(["Canlı","Hücresi var mı?","Dokusu var mı?","Organı var mı?"],[["Çam ağacı","var","var","var"],["Kedi","var","var","var"],["Amip","var (1 tane)","yok","yok"]],[1.2,1.4,1.4,1.4]),
"P25":agac(([(2.8,2.6,1.1,"İNSAN",1),(.95,1.75,1.7,"Sindirim sistemi",0),(2.8,1.75,1.7,"Solunum sistemi",0),(4.65,1.75,1.7,"Dolaşım sistemi",0),(.95,.6,1.4,"yemek borusu\nmide\nbağırsaklar",0),(2.8,.6,1.4,"burun\nsoluk borusu\nakciğerler",0),(4.65,.6,1.4,"kalp\ndamarlar",0)],[(0,1,""),(0,2,""),(0,3,""),(1,4,""),(2,5,""),(3,6,"")])),
"P26":tb(["Saksı","Fasulye fidesi","Kesilen yaprak","Günlük su","Yer"],[["K","10 cm","yok","50 mL","pencere önü"],["L","10 cm","yarısı","50 mL","pencere önü"],["M","10 cm","yarısı","20 mL","pencere önü"],["N","20 cm","yok","50 mL","dolap içi"]],[.8,1.3,1.3,1.0,1.2]),
"P29":tb(["İncelenen yapı","Yaklaşık uzunluğu"],[["Karınca","5 mm"],["Filin uyluk kemiği","1 m"],["Serçenin kalbi","1 cm"],["Fil","6 m"]],[2.2,1.8]),
"P31":cz([0,2,4,6,8,10],[12,11,8,5,2,0],"Gün","Yaranın genişliği (mm)"),
"P35":tb(["Satır","Yapı","Düzey","Gerekçe"],[["1","Deri","organ","Örtü, bağ ve sinir dokusu gibi farklı dokular içerir."],["2","Kas demeti","doku","Benzer kas hücrelerinden oluşur."],["3","Böbrek","sistem","Farklı dokular içerir ve kanı süzer."],["4","Papatya","organizma","Kök, gövde, yaprak ve çiçeğiyle canlının tümüdür."]],[.6,1.1,1.1,2.7]),
"P38":(merdiven,(5.4,2.7)),
"P39":konusma([("Oya","Organizma demek, çok hücreli canlı demektir."),("Rüzgâr","Tek hücresi olan bir canlı da organizmadır."),("Suna","Organizmanın sistemleri birbirinden habersiz çalışır.")],baslik="Fen grubu"),
"P41":tb(["Oyuncu","1. kart","2. kart","3. kart"],[["Tuna","kalp","kas dokusu","sinir hücresi"],["Lara","solunum sistemi","kan hücresi","kemik dokusu"],["Emre","akciğer","mide","kas dokusu"],["Yaz","kelebek","kas hücresi","sinir hücresi"]],[.9,1.6,1.4,1.4]),
"P42":(elipsler,(5.0,2.5)),
"P48":tb(["Organ","Sindirimde görevi var mı?","Solunumda görevi var mı?"],[["Mide","var","yok"],["Yutak","var","var"],["Akciğer","yok","var"],["Yemek borusu","var","yok"]],[1.4,2.0,2.0]),
"P51":tb(["Örnek","Kaç çeşit hücre görüldü?","Kaç çeşit doku görüldü?"],[["K","1 (yalnız bir hücre)","0"],["L","1 (yüzlerce benzer hücre)","1"],["M","6","4"]],[.9,2.4,2.1]),
"P55":zincir(["Hücre","Organ","Doku","Sistem","Organizma"],w=.99,h=.55,ara=.22,baslik="Alperen'in pano şeması"),
"P57":tb(["Olay","Görev alan organ","Organın sistemi"],[["Lokma çiğnenir.","dişler, dil","sindirim"],["Lokma mideye iner.","yemek borusu","sindirim"],["Besin kana geçer.","ince bağırsak","sindirim"],["Kan bacak kasına ulaşır.","kalp, damarlar","dolaşım"],["Kas kasılır, Ezgi pedal çevirir.","bacak kası","destek ve hareket"]],[2.3,1.6,1.6]),
"P61":kartlar([("1. ipucu","Yapım tek çeşit dokudan oluşmaz."),("2. ipucu","Göğüs boşluğunda, iki akciğerin arasındayım."),("3. ipucu","Tek başıma bir sistem değilim; damarlarla birlikte çalışırım.")],3,w=1.75,h=1.15),
"P63":agac(([(2.8,2.6,2.6,"1. SORU:\nTek bir hücre midir?",0),(.8,1.75,1.1,"sinir hücresi",1),(3.7,1.6,2.4,"2. SORU: ...................",0),(2.2,.75,1.1,"kas dokusu",1),(4.6,.75,1.2,"beyin",1)],[(0,1,"Evet"),(0,2,"Hayır"),(2,3,"Evet"),(2,4,"Hayır")])),
"P65":cb(["Bütün küp","Dörde bölünmüş","Toz hâlinde"],[90,50,20],"Suda çözünme süresi (s)",xl="Aynı kütledeki şekerin durumu",gen=(5,2.8)),
}
GEM={
"P01":("Four separate panels in one horizontal row, equal size, white background. Panel 1: a whole human heart in textbook style with the main vessels cut short. Panel 2: one single heart muscle cell alone, a short branched cylindrical cell with one oval nucleus, highly magnified. Panel 3: a simple outlined standing human figure (plain grey silhouette) in which the heart and a branching network of red and blue blood vessels reaching arms and legs are visible. Panel 4: a flat sheet made of about twenty identical branched heart muscle cells joined together, same drawing style as the cell in panel 2. No arrows, no numbers, no text anywhere.",["K","L","M","N"]),
"P05":("One textbook illustration of a child's upper body as a plain grey outline from the front, digestive organs drawn in colour inside: mouth, oesophagus, stomach, liver, small intestine, large intestine. A small solid black star marker is placed next to the stomach with a thin pointer line touching only the stomach. A small solid black triangle marker is placed at the right side beside a tall bracket that spans the whole digestive tract from mouth to the end of the large intestine. No lungs, no heart, no bones, no text.",[]),
"P10":("Three circular microscope fields side by side, equal size, dark ring around each. Field 1: onion skin: about twenty nearly identical brick-shaped transparent cells fitted tightly together like a wall, each with one small nucleus. Field 2: a cross-section of a green leaf showing clearly different layers: a thin flat clear cell layer on top, tall column-shaped green cells beneath, loosely spaced round green cells, one round vein bundle with thick-walled cells, a flat clear layer at the bottom. Field 3: only one single isolated slipper-shaped cell with a nucleus on an empty pale background. No text, no scale bars.",["1","2","3"]),
"P16":("A school orchestra on a concert stage seen from the audience side slightly from above. Left front: a group of eight students all playing identical violins, enclosed by a thin dashed oval line; a small solid black star marker sits beside the oval. Right front: four students all playing identical flutes. Back: three students with identical drums. A large solid rectangular frame encloses the entire orchestra including all groups; a small solid black triangle marker sits on the frame's top right corner. One violinist at the front of the violin group has a small solid black circle marker above the head. Conductor not shown. No text, no letters.",[]),
"P17":("One green maple leaf drawn whole on the left. A large round magnifier inset on the right, connected to the leaf by two thin lines, showing a cut-through slice of the same leaf: three clearly different cell groups in different colours: (a) flat, colourless, brick-like cells covering the top and bottom surfaces, (b) tall green cells packed with green dots in the middle, (c) a round bundle of narrow pipe-like cells. Each group visibly contains many similar cells. No person, no tree, no text.",[]),
"P19":("One panel: a pupil's model on a desk: a heart shape about 20 cm tall built only from many identical small round blue clay balls stuck together, every ball the same size and the same blue colour, no other colour or shape anywhere on the model. Two short clay tubes on top are also made of the same blue balls. Beside it stands a plain blank label card. Background plain light. No text.",[]),
"P23":("Five wooden nesting dolls standing in a row from smallest on the left to largest on the right, each about 1.4 times taller than the previous one. Every doll except the smallest is opened: its upper half lies beside it, and inside its lower half exactly ONE smaller doll is visible. All five are painted with the same simple flower pattern, no faces detailed. Plain white background. No numbers, no text.",[]),
"P24":("Two panels side by side. Panel 1: a drop of pond water inside a circular microscope field, containing one large slipper-shaped single-celled organism with a clear nucleus and tiny hairs around its edge, a small food particle entering it. Panel 2: a goldfish swimming in a round glass bowl, side view, with fins, eye and gills clearly visible. No other living things, no plants, no text.",["1. canlı","2. canlı"]),
"P28":("A herbarium preparation scene seen from directly above: on a white sheet, one uprooted poppy plant has been separated into four parts laid out with gaps between them: the root with fine side roots, the green stem, three green leaves in one group, and the red flower. Next to them a single intact poppy plant of the same kind lies complete with all parts attached. No hands, no tools, no text.",[]),
"P37":("Two panels side by side, same white table, same clear glass filled to the same level with red coloured water. Panel 1: a freshly placed white carnation with a long green stem standing in the glass, petals completely white. Panel 2: the same carnation in the same glass, water level slightly lower, petals now with clear red edges and thin red lines, stem still green and unharmed. The flower head is far above the water in both panels and never touches it. No clock, no text.",["Başlangıç","Bir gün sonra"]),
"P40":("Four separate panels in one horizontal row, equal size, white background, textbook style. Panel 1: a human brain, side view. Panel 2: a pair of human lungs with windpipe. Panel 3: a magnified flat patch consisting only of about twenty-five identical flat polygon-shaped cells with nuclei, nothing else. Panel 4: a human eye ball, side view, with the muscles attached. No text.",["K","L","M","N"]),
"P43":("Two panels side by side: the same potted geranium shown with the pot and soil cut open so the roots are visible. Panel 1: damp crumbly soil, many firm white roots, upright stem, all leaves green. Panel 2: soil completely waterlogged with water standing on top and in the saucer, roots brown, thin and mushy, the leaves yellow and drooping; the leaves have no holes, bites or cuts. Same window behind both plants with the same daylight. No text.",["1. saksı","2. saksı"]),
"P47":("Three transparent acetate sheets lying side by side, each the same size with the same faint grey outline of a human torso printed in the same position. Sheet 1 shows only the oesophagus as a coloured tube. Sheet 2 shows only the stomach in its natural position. Sheet 3 shows only the small and large intestines in the lower belly. Each sheet has two punched holes at the top so that they can be stacked. No other organs, no numbers, no text.",["1. yaprak","2. yaprak","3. yaprak"]),
"P52":("Four panels in one horizontal row that zoom step by step into the same plant. Panel 1: a whole apple tree with roots partly visible, trunk, green leaves and red apples. Panel 2: one single apple leaf. Panel 3: a small patch of many similar green box-shaped cells from inside the leaf. Panel 4: one of these green cells alone, enlarged. A small round magnifier icon sits between neighbouring panels. No text.",["K","L","M","N"]),
"P54":("Model-building materials arranged neatly on a wooden school desk seen from above: a bowl with about forty identical round red beads, a bowl with about forty identical green cube beads, a bowl with about forty identical yellow star-shaped beads, several small transparent zip bags, three medium transparent boxes with lids and one large transparent box. No finished model, no hands, no labels, no text.",[]),
"P56":("A school gym seen from above at an angle: twelve children standing in positions. Four children in plain red T-shirts hold hands in one small circle; four children in plain blue T-shirts hold hands in a second small circle; four children in plain yellow T-shirts hold hands in a third small circle. The three circles stand close together inside one large loop of white rope lying on the floor. Outside the rope the floor is empty. No teacher, no text, no numbers.",[]),
"P58":("Two panels side by side. Panel 1: microscope field with one irregular blob-shaped amoeba: one single cell with a visible nucleus, extending two arm-like projections around a small food particle. Panel 2: a honeybee on a daisy, enlarged side view, with eyes, antennae, wings, legs and hairy body clearly visible. No other organisms, no text.",["1. canlı","2. canlı"]),
"P60":("A carrot plant in side view: feathery green leaves above the ground line, orange carrot root below in the soil. To the right, one round slice cut from the carrot root is enlarged: its outer ring and its central core clearly differ in colour and texture, and a small magnifier inset over the outer ring shows many similar box-shaped cells. No knife, no text.",[]),
"P64":("Cutaway illustration of a human index finger in side view, textbook style, layers peeled back in steps from left to right: outermost skin, beneath it red muscle and pale tendon bands, innermost pale yellow finger bones. A small solid black star marker points to the skin, a small solid black triangle marker points to the muscle, a small solid black circle marker points to the bone. No blood, no nails detail, no text.",[]),
}
T=[
Q("siralama","görselli","KG17","kolay","Bir bilim müzesinin deposunda, yapı merdiveni sergisine ait dört resim karışmıştır. Görevli Nil, resimleri duvara en basit yapıdan en karmaşık yapıya doğru asacaktır.\n\n**Nil resimleri hangi sırayla asmalıdır?**",
 ["L, N, K, M","L, K, N, M","N, L, K, M","M, K, N, L"],["Tek hücreden hemen sonra organı koyar; aradaki doku basamağını atlar.","Hücrelerin oluşturduğu tabakayı tek hücreden daha basit sanır.","Sıralamayı ters kurar; en karmaşık yapıdan başlar."],
 "L'de tek bir kalp kası hücresi, N'de bu hücrelerin oluşturduğu doku, K'de kalp, M'de kalp ve damarlardan oluşan dolaşım sistemi vardır. Hücreler dokuyu, dokular organı, organlar sistemi oluşturur. Bu yüzden sıra L, N, K, M'dir.","P01","Öğrenci hangi harfin hangi yapıyı gösterdiğini yalnız resimlerden belirler."),
Q("dallanmis_agac","görselli","KG8","orta","Biyoloji kulübü, bir yapının düzeyini bulmaya yarayan soru ağacı hazırlıyor. Öğrenciler ağacı denemek için en üstteki sorudan başlayıp cevaplarına göre bir çıkışa ulaşıyor.\n\n**Hangi yapıyı inceleyen öğrenci 4. çıkışa ulaşır?**",
 ["Böbrek","Kas dokusu","Sinir hücresi","Solunum sistemi"],["İkinci soruya 'Evet' denir; kas dokusu benzer hücrelerden oluştuğu için 2. çıkışa gider.","İlk soruya 'Evet' denir; tek hücre olduğu için 1. çıkışa gider.","Üçüncü soruya 'Evet' denir; birden çok organ içerdiği için 3. çıkışa gider."],
 "4. çıkışa ulaşmak için üç soruya da 'Hayır' denmelidir. Böbrek tek hücre değildir, farklı dokular içerir ve kendisi tek bir organdır. Solunum sistemi ise birden çok organdan oluştuğu için 3. çıkışa gider.","P02","Çıkışlara götüren sorular yalnız ağaçta yazar."),
Q("model_benzetme","görselli","KG12","orta","Sosyal bilgiler dersinde Ilgaz, yaşadığı yeri iç içe alanlarla çiziyor. Fen dersinde aynı çizimi canlılara uyarlıyor ve evi hücreye benzeterek başlıyor.\n\n**Ilgaz'ın çiziminde ilçelerin birleşmesiyle oluşan alan canlıdaki hangi yapıya benzetilebilir?**",
 ["Sindirim sistemi","Kas dokusu","Mide","Kedi"],["Kas dokusu mahalleye karşılık gelir; mahalle evlerin birleşmesiyle oluşur.","Mide ilçeye karşılık gelir; soruda ilçenin kendisi değil, ilçelerin oluşturduğu alan istenir.","Kedi bir organizmadır ve en dıştaki ülkeye karşılık gelir."],
 "Çizimde evler mahalleyi, mahalleler ilçeyi, ilçeler ili, iller ülkeyi oluşturur. Ev hücreye benzetilirse mahalle doku, ilçe organ, il sistem, ülke organizma olur. İlçelerin birleşmesiyle il oluştuğu için karşılığı bir sistemdir.","P03","Alanların iç içe sırası yalnız çizimden okunur."),
Q("karsilastirma","tablolu","KG9","kolay","Laboratuvarda bir yapı inceleyen Asel, onun doku mu yoksa organ mı olduğuna karar veremiyor. Öğretmeni, karar vermek için tek bir sorunun cevabını bulmasının yeterli olacağını söylüyor.\n\n**Asel hangi sorunun cevabını aramalıdır?**",
 ["Yapıda bir çeşit doku mu, birden çok çeşit doku mu var?","Yapıda az sayıda hücre mi, çok sayıda hücre mi var?","Yapı canlının iç kısmında mı, dış kısmında mı bulunuyor?","Yapı açık renkli mi, koyu renkli mi görünüyor?"],["Hücre sayısı ayırt etmez; dokuda da organda da çok sayıda hücre bulunur.","Bulunduğu yer ayırt etmez; deri dışta, mide içte olduğu hâlde ikisi de organdır.","Renk yapının düzeyini göstermez; aynı renkte doku da organ da olabilir."],
 "Doku, benzer hücrelerin oluşturduğu topluluktur. Organ ise farklı dokuların bir araya gelmesiyle oluşur. Bu yüzden yapıda kaç çeşit doku bulunduğunu bilmek karar vermek için yeterlidir; hücre sayısı ikisinde de çok olabilir."),
Q("gorus_degerlendirme","görselli","KG18","kolay","Çizim atölyesinde üç arkadaş, aynı vücut resminde yıldız ve üçgenle işaretlenen yerleri konuşuyor.\nBade: \"Yıldızlı yapı bir organdır.\"\nCem: \"Üçgenli bölüm bir dokudur, çünkü parçaları yan yanadır.\"\nDoruk: \"Yıldızlı yapı, üçgenli bölümün bir parçasıdır.\"\n\n**Kimlerin sözü resme uygundur?**",
 ["Bade ve Doruk","Yalnız Bade","Bade ve Cem","Cem ve Doruk"],["Doruk'un sözünü eler; oysa yıldızlı mide, üçgenle gösterilen sindirim sisteminin içindedir.","Yan yana duran organları doku sanır; üçgenli bölüm birden çok organdan oluşur.","Yıldızlı midenin organ olduğunu kaçırır ve sistemi doku sayar."],
 "Yıldız mideyi, üçgen ağızdan bağırsaklara kadar bütün sindirim sistemini gösterir. Mide bir organdır ve bu sistemin parçasıdır. Üçgenli bölüm farklı organlardan oluştuğu için doku değil sistemdir; Cem yanılır.","P05","Yıldız ve üçgenin neyi gösterdiği yalnız resimdedir."),
Q("hata_bulma","görselli","KG4","orta","Sınıf panosu için kalple ilgili bir yapı zinciri hazırlayan Poyraz, kutuları yapıştırdıktan sonra sıralamada bir yanlış olduğunu fark ediyor.\n\n**Zincirin doğru olması için Poyraz ne yapmalıdır?**",
 ["Üçüncü ve dördüncü kutuların yerini değiştirmelidir.","Birinci ve ikinci kutuların yerini değiştirmelidir.","İkinci ve üçüncü kutuların yerini değiştirmelidir.","Dördüncü ve beşinci kutuların yerini değiştirmelidir."],["Kas dokusunu kas hücresinden basit sayar; oysa hücreler dokuyu oluşturur.","Sistemi dokudan önceye alır; sistem ile kalbin ters durması yine düzelmez.","İnsanı kalpten önceye alır; organizma en karmaşık düzeydir, sonda kalmalıdır."],
 "Kas hücreleri kas dokusunu, dokular kalbi, kalp ve damarlar dolaşım sistemini oluşturur. Zincirde dolaşım sistemi kalpten önce yazılmıştır. Üçüncü ve dördüncü kutular yer değiştirince sıra doğru olur.","P06","Kutuların yanlış sırası yalnız zincirde görülür."),
Q("oncullu","öncüllü","KG3","zor","Bir üniversitenin tanıtım gününde Mira'ya üç örnek gösterilir. Mira, örneklerde gördüğü doku çeşitlerini çizelgeye yazar.\n\nI. Aynı doku çeşidi farklı organlarda bulunabilir.\nII. Doku çeşitleri aynı olan iki yapı, aynı organdır.\nIII. Lif demeti, çizelgeye göre organ değil doku düzeyindedir.\n\n**Çizelgeden bu sonuçların hangilerine ulaşılabilir?**",
 ["Yalnız I","I ve II","I ve III","II ve III"],["Lif demetinde yalnız kas dokusu bulunduğunu gözden kaçırır; III de doğrudur.","Mide ile kalbin aynı dokuları içerdiği hâlde farklı organlar olduğunu görmez.","II'yi doğru sayar; oysa mide ve kalp bu cümleyi çürütür."],
 "Kas dokusu hem midede hem kalpte vardır; I doğrudur. Mide ile kalpte aynı üç doku çeşidi bulunur ama bunlar ayrı organlardır; II yanlıştır. Lif demetinde tek çeşit doku vardır, bu yüzden doku düzeyindedir; III doğrudur.","P07","Hangi örnekte hangi dokunun bulunduğu yalnız çizelgede yazar.",dogru="I ve III"),
Q("neden_sonuc","bağlam","KG17","kolay","Böbrekler kandaki zararlı maddeleri süzer. Hastanedeki bir tanıtım yazısında, böbrekleri görevini yapamayan kişilerin zamanla hâlsizleştiği, kalbinin ve kaslarının da zorlandığı anlatılıyor.\n\n**Yazıda anlatılan durum neyi gösterir?**",
 ["Bir organdaki sorun, organizmanın bütününü etkileyebilir.","Bir organdaki sorun, yalnız o organın hücrelerini etkiler.","Böbrekler, kalp ve kaslarla aynı dokudan oluşur.","Kalp, çalışmayan böbreğin yerine geçerek kanı süzer."],["Yazıda kalp ve kasların da zorlandığı söylenir; sorun böbrekte kalmamıştır.","Birlikte etkilenmek aynı dokudan oluşmak demek değildir; yazıda böyle bir bilgi yoktur.","Kalbin görevi kanı pompalamaktır; yazıda kalbin kanı süzdüğü söylenmez."],
 "Böbrekler kanı süzemeyince zararlı maddeler kanla bütün vücuda gider. Bu yüzden kalp ve kaslar da zorlanır. Demek ki organlar birbirine bağlı çalışır ve birindeki sorun organizmanın bütününü etkileyebilir."),
Q("hata_bulma","tablolu","KG10","orta","Kart oyunu hazırlayan bir grup, her karta küçükten büyüğe birbirini oluşturan dört yapı yazmak istiyor. Oyunu deneyen öğretmen, kartlardan birinin kurala uymadığını söylüyor.\n\n**Kurala uymayan kart hangisidir?**",
 ["M kartı","K kartı","L kartı","N kartı"],["Sinir hücreleri sinir dokusunu, bu doku beyni, beyin de sinir sistemini oluşturur; kart kurala uyar.","Midenin yapısında kas dokusu vardır; kas dokusunun yalnız kolda bulunduğunu sanan bu kartı seçer.","Kemik bir organdır ve destek ve hareket sistemindedir; kemiği organ saymayan bu kartı seçer."],
 "Bir dokuyu o dokuya ait benzer hücreler oluşturur. M kartında kemik hücresinden sonra kas dokusu yazılmıştır; kemik hücreleri kas dokusunu değil kemik dokusunu oluşturur. Öteki üç kartta her yapı bir sonrakinin parçasıdır.","P09","Kartlardaki yapı adları yalnız görseldedir."),
Q("siniflandirma","uzun şıklı","KG3","orta","Mikroskop kulübünde üç hazır örnek inceleniyor. Kerem, gördüklerini çizmeden önce hangi örnekte tek bir doku bulunduğuna karar vermek istiyor.\n\n**Kerem'in kararı ve gerekçesi hangisi olmalıdır?**",
 ["1. örnek; birbirine benzeyen hücreler bir arada olduğu için doku görülür.","2. örnek; farklı biçimde hücre grupları bir arada olduğu için tek doku görülür.","3. örnek; yalnız bir hücre bulunduğu için tek doku görülür.","1. ve 2. örnekler; ikisinde de çok sayıda hücre olduğu için tek doku görülür."],["2. örnekte farklı hücre grupları, yani birden çok doku vardır; bu bir organ kesitidir.","Tek hücre doku değildir; doku benzer hücrelerin topluluğudur.","Hücre sayısına bakar; 2. örnekteki hücrelerin birbirinden farklı olduğunu dikkate almaz."],
 "Doku, benzer hücrelerin bir araya gelmesiyle oluşur. 1. örnekte hücrelerin hepsi birbirine benzer ve yan yanadır. 2. örnekte farklı hücre grupları vardır; bu, birden çok doku demektir. 3. örnekte ise tek hücre görülür.","P10","Hücrelerin benzer ya da farklı olduğu yalnız mikroskop görüntülerinden anlaşılır."),
Q("model_benzetme","görselli","KG7","kolay","Drama dersinde her öğrenci bir hücreyi canlandırıyor. Aynı çeşit hücreyi oynayanlar aynı şekli taşıyor, birlikte görev yapan gruplar kesikli çizginin içinde toplanıyor.\n\n**Hangi topluluk tek bir organı canlandırmaktadır?**",
 ["N","K","L","M"],["K'de iki ayrı organ büyük bir çizgiyle birleştirilmiştir; bu bir sistemi canlandırır.","L'de bütün şekiller aynıdır; benzer hücreler dokuyu canlandırır.","M'de tek şekil vardır; bu bir hücreyi canlandırır."],
 "Organ, farklı dokuların birlikte görev yapmasıyla oluşur. N'de üç farklı şekil grubu, yani üç doku tek çizginin içindedir. K'de böyle iki küme bir araya geldiği için sistem, L'de doku, M'de hücre canlandırılmıştır.","P11","Şekillerin nasıl gruplandığı yalnız çizimde görülür."),
Q("karsilastirma","görselli","KG1","orta","Yağmur, doku ile organı karşılaştırmak için iki daireli bir şema çiziyor. Ortak özellikleri ortadaki bölüme, iki kavrama da uymayanları dairelerin dışına yazacaktır.\n\n**\"Yapısında birden çok doku çeşidi bulunur.\" cümlesi şemanın hangi bölümüne yazılmalıdır?**",
 ["I","II","III","IV"],["Bu bölüm yalnız dokuya aittir; doku tek çeşit hücre topluluğudur, içinde başka dokular bulunmaz.","Cümleyi iki kavramın ortak özelliği sanır; doku için doğru değildir.","Cümlenin ikisine de uymadığını düşünür; oysa organ farklı dokulardan oluşur."],
 "Organ, farklı dokuların bir araya gelmesiyle oluşur; doku ise benzer hücrelerden oluşur. Cümle yalnız organ için doğrudur. Şemada yalnız organa ait bölüm III ile gösterilmiştir.","P12","Bölümlerin numaraları ve hangi daireye ait olduğu yalnız şemadadır.",dogru="III"),
Q("veri_yorumlama","grafikli","KG3","kolay","Bir bilim dergisinde midenin hangi dokulardan oluştuğunu anlatan daire grafiği yayımlanıyor. Bartu grafiğe bakarak mide hakkında bir cümle yazacaktır.\n\n**Bartu'nun yazacağı cümlelerden hangisi grafiğe uygundur?**",
 ["Mide farklı dokuların bir araya gelmesiyle oluşur.","Mide yalnız kas dokusundan oluşur.","Midede en az bulunan doku örtü dokusudur.","Midede dört farklı organ bulunur."],["En büyük dilime bakıp öteki üç dilimi yok sayar.","Dilimleri karşılaştırmaz; en küçük pay yüzde 10 ile sinir dokusunundur.","Grafikteki dilimler organ değil dokudur; düzeyleri karıştırır."],
 "Grafikte kas, örtü, bağ ve sinir dokusu olmak üzere dört dilim vardır. Demek ki mide farklı dokulardan oluşan bir organdır. Kas dokusunun payı en büyüktür ama tek doku o değildir.","P13","Midedeki doku çeşitleri ve payları yalnız grafiktedir."),
Q("siniflandirma","tablolu","KG8","orta","Bir etkinlikte öğrenciler dokuz kutunun içinden yalnız organ olanları boyayacaktır. Doğru boyayan öğrenci bir çıkartma kazanacaktır.\n\n**Çıkartma kazanan öğrenci hangi kutuları boyamıştır?**",
 ["1, 5 ve 9","1, 3 ve 5","2, 5 ve 8","4, 7 ve 9"],["3 numaralı solunum sistemini organ sayar; ayrıca yaprağın bir organ olduğunu atlar.","2 ve 8 numaralı kutularda doku vardır; doku ile organı karıştırır.","4 ve 7 numaralı kutularda organizma vardır; canlının tümünü organ sayar."],
 "Kalp, mide ve yaprak farklı dokulardan oluşan organlardır; bunlar 1, 5 ve 9 numaralı kutulardadır. Solunum sistemi sistemdir. Çam ağacı ile kedi organizma, kas ve kemik dokusu doku, sinir hücresi ise hücredir.","P14","Kutulardaki yapılar ve numaraları yalnız görseldedir."),
Q("dy_dizisi","bağlam","KG3","orta","Bilgi yarışmasında sunucu, kalple ilgili dört cümle okuyor. Yarışmacı her cümle için doğruysa D, yanlışsa Y kartını kaldırıyor.\n1. Kalbin yapısında kas dokusu bulunur.\n2. Kalp bir sistemdir.\n3. Kalp ve damarlar aynı sistemde görev yapar.\n4. Kalp hücrelerden oluşmaz.\n\n**Bütün cümlelere doğru yanıt veren yarışmacının kartları hangi sıradadır?**",
 ["D - Y - D - Y","D - D - Y - Y","D - Y - Y - D","Y - Y - D - D"],["Kalbi sistem sayar ve damarların aynı sistemde olduğunu atlar.","Organların hücrelerden oluştuğunu unutur; dokular da hücrelerden oluştuğu için kalpte hücre vardır.","Kalpte kas dokusu olmadığını sanır; kalbin kasılması bu doku ile olur."],
 "Kalpte kas dokusu vardır; birinci cümle doğrudur. Kalp bir organdır, sistem değildir; ikinci cümle yanlıştır. Kalp ve damarlar dolaşım sistemindedir; üçüncü doğrudur. Bütün organlar hücrelerden oluşur; dördüncü yanlıştır."),
Q("model_benzetme","görselli","KG12","orta","Okul orkestrasını izleyen Defne, sahnedeki düzeni canlıların yapısına benzetiyor. Daireyle işaretli öğrenciyi hücre olarak düşünüyor.\n\n**Defne'nin benzetmesinde yıldızlı ve üçgenli bölümlerin karşılığı hangisidir?**",
 ["Yıldız: doku - Üçgen: organ","Yıldız: organ - Üçgen: doku","Yıldız: hücre - Üçgen: doku","Yıldız: sistem - Üçgen: organizma"],["İki bölümü ters eşler; aynı çalgıyı çalanlar benzer hücreler gibidir.","Hücreye benzetilen tek öğrencidir; yıldızlı bölümde ise sekiz öğrenci vardır.","Aynı çalgıyı çalan grubu organların birleşimi sanır; yıldızlı bölümde yalnız bir çeşit çalgı vardır."],
 "Yıldızlı bölümde hepsi keman çalan öğrenciler vardır; bu, benzer hücrelerin oluşturduğu dokuya benzer. Üçgenli çerçevede keman, flüt ve davul grupları birlikte çalar. Farklı grupların tek iş için birleşmesi organa benzer.","P16","İşaretlerin hangi grupları kapsadığı yalnız sahne resminden anlaşılır."),
Q("kanit","görselli","KG18","zor","\"Yaprak yassı ve yeşil olduğu için bir dokudur.\" diyen arkadaşına itiraz eden Umay, akçaağaç yaprağından alınan ince kesitin büyütülmüş görüntüsünü gösteriyor.\n\n**Umay'ın itirazını en iyi destekleyen gözlem hangisidir?**",
 ["Kesitte birbirinden farklı üç hücre grubunun bulunması","Kesitteki hücrelerin bir bölümünün yeşil renkli olması","Kesitte çok sayıda hücrenin yan yana dizilmesi","Kesitin, yaprağın yalnız küçük bir bölümünden alınması"],["Yeşil renk yalnız bir hücre grubunu anlatır; yaprağın organ olduğunu göstermez.","Dokularda da çok sayıda hücre yan yana durur; bu gözlem doku ile organı ayırmaz.","Kesitin nereden alındığı yapının düzeyini göstermez."],
 "Doku, benzer hücrelerden oluşur. Görüntüde ise yassı renksiz, uzun yeşil ve boru biçimli olmak üzere üç farklı hücre grubu, yani üç doku vardır. Birden çok dokudan oluşan yaprak doku değil organdır.","P17","Kesitteki hücre grupları yalnız büyütülmüş görüntüde görülür."),
Q("siralama","bağlam","KG6","zor","Aynı canlıya ait dört yapı K, L, M ve N harfleriyle gösteriliyor. Ayaz bu yapılarla ilgili şu notları alıyor:\n• K'nin yapısında L'ler bulunur ama K, N'nin yalnız bir parçasıdır.\n• M'ler bir araya gelince L oluşur.\n• N, birkaç organdan oluşur.\n\n**Ayaz'ın notlarına göre M ve K hangi düzeydedir?**",
 ["M: hücre - K: organ","M: doku - K: sistem","M: organ - K: hücre","M: hücre - K: doku"],["N'yi organizma sanır; oysa birkaç organdan oluşan yapı sistemdir.","Notlardaki oluşturma sırasını ters izler; M en basit yapıdır.","L'yi hücre sayar; M'ler L'yi oluşturduğuna göre L hücre olamaz."],
 "N birkaç organdan oluştuğu için sistemdir. K, N'nin parçası olduğuna göre organdır. K'nin yapısında bulunan L doku, L'yi oluşturan M ise hücredir. Küçükten büyüğe sıra M, L, K, N olur."),
Q("hata_bulma","görselli","KG12","orta","Fen şenliği için kalp modeli yapan Zehra, oyun hamurundan toplar hazırlayıp bunları yapıştırıyor. Her top bir hücreyi göstermektedir. Jüri, modelin bir organı tam anlatmadığını söylüyor.\n\n**Zehra modelini düzeltmek için ne yapmalıdır?**",
 ["Farklı dokuları göstermek için farklı renk ve biçimde toplar da kullanmalıdır.","Hücre sayısını artırmak için aynı mavi toplardan daha çok kullanmalıdır.","Kalbi büyük göstermek için topların her birini daha iri yapmalıdır.","Dokuları göstermek için topların yerine tek parça hamur kullanmalıdır."],["Top sayısı artsa da hepsi aynı çeşit kalır; model yine tek dokuyu gösterir.","Topların irileşmesi yalnız ölçüyü değiştirir; doku çeşidi yine tek kalır.","Tek parça hamurda hücreler görünmez; farklı dokular da anlatılmış olmaz."],
 "Modelde bütün toplar aynı biçimde ve mavidir; yani tek çeşit hücre, tek doku gösterilmiştir. Kalp ise farklı dokulardan oluşan bir organdır. Farklı renk ve biçimde top grupları eklenirse farklı dokular anlatılmış olur.","P19","Modeldeki topların hepsinin aynı olduğu yalnız görselden anlaşılır."),
Q("veri_yorumlama","grafikli","KG3","kolay","Beden eğitimi dersinde Kuzey'in nefes sayısı ve nabzı üç durumda ölçülüyor. Nabız, kalbin bir dakikada kaç kez attığını gösterir.\n\n**Ölçümlerin birlikte gösterdiği sonuç hangisidir?**",
 ["Hareket artınca solunum ve dolaşım sistemleri birlikte hızlanır.","Hareket artınca solunum sistemi hızlanır, dolaşım sistemi yavaşlar.","Hareket artınca yalnız dolaşım sistemi hızlanır, solunum aynı kalır.","Solunum ve dolaşım sistemleri hareketten hiç etkilenmez."],["Nabız çubukları okunmaz; nabız 78'den 150'ye çıkmıştır.","Nefes çubukları okunmaz; nefes sayısı 18'den 40'a çıkmıştır.","İki ölçüm de üç durumda farklıdır; değerlerin arttığı gözden kaçırılmıştır."],
 "Grafikte dinlenmeden koşmaya geçerken nefes sayısı 18'den 40'a, nabız 78'den 150'ye çıkar. Nefes solunum sistemiyle, nabız dolaşım sistemiyle ilgilidir. İkisinin birlikte artması, organizmada sistemlerin uyum içinde çalıştığını gösterir.","P20","Nefes sayısı ve nabız değerleri yalnız grafiktedir."),
Q("oncullu","öncüllü","KG2","zor","Bir doğa kampında üç canlı inceleniyor ve bulgular çizelgeye yazılıyor. Kamp sorumlusu, çizelgeden bütün organizmalar için geçerli olabilecek bir sonuç çıkarılmasını istiyor.\n\nI. İncelenen organizmaların hepsinde hücre vardır.\nII. İncelenen organizmaların hepsinde organ vardır.\nIII. Tek hücreden oluşan bir canlı organizma sayılmaz.\n\n**Çizelgedeki bulgular bu cümlelerden hangilerini destekler?**",
 ["Yalnız I","Yalnız III","I ve II","I ve III"],["Organizmanın çok hücreli olması gerektiğini sanır; amip tek hücresiyle yaşayan bir organizmadır.","Amibin satırında organın bulunmadığını okumaz.","I doğrudur ama amip de bir canlı, yani organizmadır; III desteklenmez."],
 "Üç canlının üçünde de hücre bulunduğu için I desteklenir. Amipte organ yoktur; II yanlıştır. Amip tek hücresiyle beslenip yaşamını sürdüren bir canlıdır, bu yüzden organizmadır; III de yanlıştır.","P21","Canlılarda hangi yapıların bulunduğu yalnız çizelgede yazar.",dogru="Yalnız I"),
Q("karar","uzun şıklı","KG8","kolay","Okul gazetesine \"Vücudumuz uyumlu bir bütündür\" başlıklı bir yazı hazırlanıyor. Yazının altına, başlığı en iyi açıklayan tek bir cümle konacaktır.\n\n**Hangi cümle seçilmelidir?**",
 ["Sistemlerimiz birlikte ve düzen içinde çalıştığı için yaşamımızı sürdürürüz.","Her organımız ötekilerden bağımsız çalıştığı için yaşamımızı sürdürürüz.","Bütün hücrelerimiz aynı işi yaptığı için yaşamımızı sürdürürüz.","Vücudumuz tek bir sistemden oluştuğu için yaşamımızı sürdürürüz."],["Uyumlu bütün olmak birlikte çalışmayı gerektirir; bağımsız çalışma başlıkla çelişir.","Hücreler farklı görevler yapar; hepsinin aynı işi yapması iş bölümünü yok sayar.","İnsan vücudunda sindirim, solunum, dolaşım gibi birden çok sistem vardır."],
 "Organizma, sistemlerin birlikte çalışmasıyla oluşur. Başlıktaki 'uyumlu bir bütün' sözü bu birlikteliği anlatır. Organların bağımsız çalıştığını söyleyen cümle ise başlığın tam tersidir."),
Q("model_benzetme","görselli","KG12","zor","Ninesinin oyuncak bebek takımını sıraya dizen Elvan, en küçük bebeği hücreye, en büyüğünü organizmaya benzetiyor. Her bebeğin içinden çıkanları da yanında gösteriyor.\n\n**Bu bebekler canlıların yapısındaki hangi durumu gösteremez?**",
 ["Bir dokunun içinde çok sayıda hücre bulunmasını","Hücrenin, dokuya göre daha basit bir yapı olmasını","Bir yapının, kendinden karmaşık yapının içinde yer almasını","Hücreden organizmaya kadar beş düzeyin sıralanmasını"],["Bebekler küçükten büyüğe sıralandığı için hücrenin en basit yapı olduğu gösterilebilir.","Her bebek bir büyüğün içinden çıkar; yapıların iç içe olması gösterilebilir.","Beş bebek vardır; hücre, doku, organ, sistem ve organizma sırayla gösterilebilir."],
 "Beş bebek beş düzeyi ve bunların iç içe olduğunu gösterebilir. Ama her bebeğin içinde yalnız bir bebek vardır. Canlılarda ise bir dokuda çok sayıda hücre, bir organda birden çok doku bulunur. Model bunu gösteremez.","P23","Bebeklerin sayısı ve her birinin içinde tek bebek bulunduğu yalnız görselden anlaşılır."),
Q("karsilastirma","görselli","KG2","kolay","Gölet gezisinden dönen sınıf, mikroskopta gördüğü bir canlı ile sınıfın akvaryumundaki canlıyı karşılaştırıyor.\n\n**Hangi cümle bu iki canlının ikisi için de doğrudur?**",
 ["Tek başına yaşayan bir organizmadır.","Farklı dokulardan oluşan organları vardır.","Vücudu çok sayıda hücreden oluşur.","Bütün yaşamsal olayları tek hücrede yapar."],["Yalnız 2. canlı için doğrudur; mikroskoptaki canlı tek hücreden oluşur, organı yoktur.","1. canlının tek hücreli olduğu gözden kaçırılmıştır.","Yalnız 1. canlı için doğrudur; balığın vücudunda çok sayıda hücre vardır."],
 "1. canlı tek hücreden, 2. canlı olan balık çok sayıda hücreden oluşur. İkisi de beslenen ve yaşamını sürdüren canlılardır, yani organizmadır. Doku ve organ yalnız balıkta bulunur.","P24","1. canlının tek hücreli olduğu yalnız mikroskop görüntüsünden anlaşılır."),
Q("olumsuz_kok","görselli","KG3","zor","Nehir, vücudumuzla ilgili bir kavram haritası hazırlayıp arkadaşlarına soruyor. Arkadaşları cevap verirken yalnız haritadaki bilgileri kullanacaktır.\n\n**Nehir'in haritasından hangi sonuç <u>çıkarılamaz</u>?**",
 ["Organlar farklı dokuların birleşmesiyle oluşur.","Bir sistemde birden çok organ görev alır.","İnsan vücudunda birden çok sistem vardır.","Akciğerler ile mide farklı sistemlerde yer alır."],["Her sistemin altında en az iki organ yazar; bu sonuç haritadan çıkar.","İnsan kutusundan üç sisteme çizgi gider; bu sonuç haritadan çıkar.","Akciğerler solunum, mide sindirim sisteminin altındadır; bu sonuç haritadan çıkar."],
 "Haritada organizma, sistemler ve organlar gösterilmiş, dokular yazılmamıştır. Bu yüzden organların dokulardan oluştuğu doğru bir bilgi olsa da bu haritadan çıkarılamaz. Öteki sonuçların hepsi haritadaki çizgilerden okunur.","P25","Haritada hangi düzeylerin bulunduğu yalnız görselden belirlenir."),
Q("deney_tasarimi","tablolu","KG11","zor","\"Yaprakların bir bölümü kesilirse bitkinin tümünün büyümesi etkilenir mi?\" sorusunu merak eden Toprak, dört saksı hazırlıyor. Bu soruyu cevaplamak için iki saksıyı karşılaştıracaktır.\n\n**Toprak hangi saksıları karşılaştırmalıdır?**",
 ["K ve L","L ve M","K ve N","M ve N"],["İkisinin de yaprakları kesilmiştir; aralarındaki fark verilen sudur.","İkisinde de yaprak kesilmemiştir; ayrıca fidelerin boyu ve yeri farklıdır.","Kesilen yaprak dışında boy, su ve yer de farklıdır; neyin etkili olduğu anlaşılmaz."],
 "Yaprağın etkisini görmek için yalnız yaprak durumu farklı olmalı, öteki koşullar aynı kalmalıdır. K ve L'de fidelerin boyu, su miktarı ve yer aynıdır; yalnız L'nin yaprakları kesilmiştir. Öteki ikililerde bu koşul sağlanmaz.","P26","Saksıların koşulları yalnız çizelgede yazar."),
Q("dy_dizisi","bağlam","KG15","zor","Hazine avında oyuncular her durakta bir cümle okuyor. Cümle doğruysa sağa, yanlışsa sola dönüyor.\n1. durak: Kas hücreleri birleşerek kas dokusunu oluşturur.\n2. durak: Bir sistem tek bir organdan oluşur.\n3. durak: Kök, bitkinin bir organıdır.\n\n**Hiç yanılmayan bir oyuncu duraklarda sırasıyla hangi yönlere döner?**",
 ["Sağ - sol - sağ","Sağ - sağ - sol","Sol - sol - sağ","Sağ - sol - sol"],["Sistemin birden çok organdan oluştuğunu ve bitkilerde organ bulunduğunu bilmez.","İlk cümleyi yanlış sayar; benzer kas hücreleri kas dokusunu oluşturur.","Organların yalnız hayvanlarda bulunduğunu sanır; kök farklı dokulardan oluşan bir organdır."],
 "Birinci cümle doğrudur; oyuncu sağa döner. Sistem birden çok organdan oluşur, bu yüzden ikinci cümle yanlıştır; oyuncu sola döner. Kök, gövde ve yaprak bitkinin organlarıdır; üçüncü cümle doğrudur ve yine sağa dönülür."),
Q("siniflandirma","görselli","KG14","kolay","Kurutulmuş bitki defteri hazırlayan Gökçe, bir gelinciği parçalarına ayırıp kâğıda diziyor. Yanına da aynı bitkinin ayrılmamış olanını koyuyor.\n\n**Ayrılan parçaların her biri ile yanındaki bütün bitki hangi düzeydedir?**",
 ["Parçalar: organ - Bütün bitki: organizma","Parçalar: doku - Bütün bitki: organ","Parçalar: hücre - Bütün bitki: organizma","Parçalar: organ - Bütün bitki: doku"],["Kök ya da yaprağın tek çeşit hücreden oluştuğunu sanır; bunlar farklı dokular içerir.","Gözle görülen bir yaprak ya da kök tek hücre değildir; çok sayıda hücreden oluşur.","Bütün bitkiyi en basit düzeylerden biri sanır; bitki, canlının tümüdür."],
 "Kâğıtta kök, gövde, yaprak ve çiçek ayrı ayrı durmaktadır. Bunların her biri farklı dokulardan oluşan bir organdır. Yandaki gelincik ise canlının tümüdür, yani organizmadır.","P28","Bitkinin hangi parçalara ayrıldığı yalnız görselde görülür."),
Q("kanit","tablolu","KG10","zor","\"Boyu daha uzun olan yapı her zaman daha karmaşık düzeydedir.\" diyen Yekta'ya arkadaşı bir çizelge gösteriyor. Yekta çizelgedeki iki satırı karşılaştırınca yanıldığını anlıyor.\n\n**Yekta'nın sözünü çürüten iki satır hangisidir?**",
 ["Karınca ile filin uyluk kemiği","Fil ile filin uyluk kemiği","Fil ile serçenin kalbi","Karınca ile fil"],["Fil hem daha uzun hem daha karmaşık düzeydedir; bu ikili Yekta'nın sözüne uyar.","Fil hem daha uzun hem organizmadır; kalp ise kısa ve organdır, söz çürümez.","İkisi de organizmadır; düzeyleri aynı olduğu için sözün sınanmasını sağlamaz."],
 "Filin uyluk kemiği 1 metredir ve bir organdır. Karınca yalnız 5 milimetredir ama bir organizmadır. Daha kısa olan karınca daha karmaşık düzeyde olduğu için boy ile düzey arasında böyle bir kural yoktur.","P29","Yapıların uzunlukları yalnız çizelgede yazar."),
Q("siralama","bağlam","KG17","kolay","Bir öğrenme uygulaması vücudu adım adım yakınlaştırıyor. Ekranda sırasıyla insan, sindirim sistemi, ince bağırsak ve ince bağırsağın tek bir hücresi görünüyor. Pelin, uygulamanın bir basamağı atladığını düşünüyor.\n\n**Uygulama hangi basamağı atlamıştır?**",
 ["Bağırsaktaki bir doku","Bağırsağın bulunduğu sistem","Sindirim sistemindeki bir organ","İnsanın içinde bulunduğu sınıf"],["Sindirim sistemi ekranda gösterilmiştir; atlanan basamak bu değildir.","İnce bağırsak bir organdır ve gösterilmiştir; atlanan basamak organ değildir.","Sınıf, bir organizmanın yapısındaki düzeylerden biri değildir."],
 "Karmaşıktan basite sıra organizma, sistem, organ, doku ve hücredir. Uygulama ince bağırsaktan, yani organdan doğrudan hücreye geçmiştir. Aradaki doku basamağı atlanmıştır."),
Q("veri_yorumlama","grafikli","KG17","zor","Bahçede düşen Atlas'ın dizindeki yaranın genişliği iki günde bir ölçülüyor. Hemşire, yaralanan yerde vücudun yeni deri hücreleri oluşturduğunu söylüyor.\n\n**Ölçümleri ve hemşirenin sözünü birlikte açıklayan cümle hangisidir?**",
 ["Yeni hücreler dokuyu onardığı için yara küçülmüş ve deri yeniden bütünleşmiştir.","Yeni hücreler dokuyu etkilemediği için yaranın genişliği on gün aynı kalmıştır.","Deri hücreleri azaldığı için yara küçülmüş ve onuncu günde kapanmıştır.","Yeni hücreler ayrı bir organ oluşturduğu için yara her gün genişlemiştir."],["Grafikte genişlik aynı kalmamış, 12 mm'den 0'a inmiştir.","Hemşire yeni hücrelerin oluştuğunu söyler; hücrelerin azalması bu bilgiyle çelişir.","Grafikte yara genişlemez, daralır; yeni hücreler de var olan dokuyu tamamlar."],
 "Grafikte yaranın genişliği 12 mm'den onuncu günde 0'a inmiştir. Yeni deri hücreleri zarar gören dokuyu tamamlamıştır. Doku onarılınca bir organ olan deri de yeniden bütün hâle gelmiştir.","P31","Yaranın günlere göre değişimi yalnız grafikten okunur."),
Q("karar","uzun şıklı","KG8","orta","Öğrenciler \"Hücreden organizmaya\" konulu afişe bir cümle seçecektir. Cümlede düzeyler doğru sırayla geçmeli ve her düzeyin bir sonrakini nasıl oluşturduğu anlaşılmalıdır.\n\n**Afişe hangi cümle yazılmalıdır?**",
 ["Benzer hücreler dokuyu, dokular organı, organlar sistemi, sistemler organizmayı oluşturur.","Benzer hücreler organı, organlar dokuyu, dokular sistemi, sistemler organizmayı oluşturur.","Benzer dokular hücreyi, hücreler organı, organlar sistemi, sistemler organizmayı oluşturur.","Benzer hücreler dokuyu, dokular sistemi, sistemler organı, organlar organizmayı oluşturur."],["Doku ile organın yerini değiştirir; organ dokulardan oluşur.","Hücre ile dokunun yerini değiştirir; en basit düzey hücredir.","Organ ile sistemin yerini değiştirir; sistem organlardan oluşur."],
 "En basit düzey hücredir. Benzer hücreler dokuyu, farklı dokular organı, organlar sistemi, sistemler de organizmayı oluşturur. Bu sırayı eksiksiz anlatan tek cümlede doku ikinci, organ üçüncü sıradadır."),
Q("kanit","uzun şıklı","KG18","zor","Bir deniz dergisinden alınan parçada cümleler numaralanmıştır.\n(1) Mavi balinanın kalbi küçük bir otomobil kadar olabilir. (2) Bu kalpte kas, sinir ve bağ dokusu birlikte görev yapar. (3) Balina derine dalınca kalbi yavaşlar. (4) Bilim insanları kalbin sesini özel aletlerle dinler.\n\n**Balina kalbinin organ düzeyinde olduğunu hangi cümle kanıtlar?**",
 ["2. cümle, çünkü farklı dokuların birlikte görev yaptığını söyler.","1. cümle, çünkü kalbin çok büyük olduğunu söyler.","3. cümle, çünkü kalbin yavaşlayabildiğini söyler.","4. cümle, çünkü kalbin sesinin dinlendiğini söyler."],["Büyüklük düzeyi göstermez; küçücük bir serçe kalbi de organdır.","Kalbin hızının değişmesi kaç dokudan oluştuğunu anlatmaz.","Kalbin dinlenmesi bilim insanlarının çalışmasıdır; kalbin yapısını anlatmaz."],
 "Bir yapının organ olması için farklı dokuların birlikte görev yapması gerekir. Bu bilgi yalnız 2. cümlede vardır; kalpte kas, sinir ve bağ dokusu bulunduğu söylenir. Kalbin büyüklüğü düzeyini belirlemez."),
Q("oncullu","öncüllü","KG2","orta","Masa tenisi oynayan Ece topu görür, topun geleceği yeri düşünür, raketini kaldırıp topa vurur. Maç ilerledikçe nefesi hızlanır ve terler.\n\nI. Vuruş sırasında birden çok sistem birlikte çalışır.\nII. Vuruşu yalnız kol kasının hücreleri gerçekleştirir.\nIII. Ece'nin vücudu, uyum içinde çalışan bir organizmadır.\n\n**Ece'nin maçı bu cümlelerden hangilerine örnek olur?**",
 ["Yalnız I","I ve II","I ve III","II ve III"],["III de doğrudur; sistemlerin birlikte çalıştığı vücut bir organizmadır.","Topu görme ve hızlı nefes alma kol kasının işi değildir; II yanlıştır.","II'yi doğru sayar ve birden çok sistemin çalıştığını atlar."],
 "Ece topu görür, düşünür, kolunu hareket ettirir ve hızlı nefes alır. Bunlar farklı sistemlerin işidir; I doğrudur. Yalnız kol kası yeterli olmadığı için II yanlıştır. Sistemlerin uyumu organizmayı oluşturur; III doğrudur.",dogru="I ve III"),
Q("hata_bulma","tablolu","KG4","orta","Efsun, dört yapının düzeyini gerekçesiyle birlikte ödev çizelgesine yazıyor. Kontrol ederken satırlardan birinde düzeyin yanlış yazıldığını buluyor.\n\n**Efsun hangi satırdaki düzeyi düzeltmelidir?**",
 ["3. satır; doğrusu organ olmalıdır.","1. satır; doğrusu doku olmalıdır.","2. satır; doğrusu hücre olmalıdır.","4. satır; doğrusu sistem olmalıdır."],["Deri farklı dokular içerdiği için organdır; satır doğrudur.","Kas demeti çok sayıda benzer hücreden oluşur; tek hücre değildir, satır doğrudur.","Papatya canlının tümüdür; organizma yazılması doğrudur."],
 "Böbrek farklı dokulardan oluşur ve kanı süzer; bu gerekçe onun organ olduğunu gösterir. Çizelgede ise düzeyi sistem yazılmıştır. Böbrek, bir sistemin içindeki organlardan yalnız biridir. Öteki satırlarda düzey ile gerekçe uyumludur.","P35","Satırlardaki düzey ve gerekçeler yalnız çizelgede yazar."),
Q("model_benzetme","bağlam","KG14","kolay","Türkçe dersinde metnin yapısını öğrenen Aras, harfi hücreye benzetiyor: harfler sözcüğü, sözcükler cümleyi, cümleler paragrafı, paragraflar da hikâyeyi oluşturuyor.\n\n**Aras'ın benzetmesinde cümlenin karşılığı hangisidir?**",
 ["Organ","Doku","Sistem","Organizma"],["Doku ikinci basamaktır; karşılığı harflerin oluşturduğu sözcüktür.","Sistem dördüncü basamaktır; karşılığı cümlelerin oluşturduğu paragraftır.","Organizma son basamaktır; karşılığı hikâyenin tümüdür."],
 "Harf hücreye benzetilince sıra hücre-doku-organ-sistem-organizma ile eşleşir: harf hücre, sözcük doku, cümle organ, paragraf sistem, hikâye organizma olur. Cümle üçüncü basamakta olduğu için organa karşılık gelir."),
Q("deney_yorumlama","görselli","KG3","zor","Beyaz bir karanfili kırmızı suya koyan Naz, çiçeği iki kez çiziyor. Taç yapraklar suya hiç değmediği hâlde bir gün sonra değişiklik görüyor.\n\n**Naz'ın gözlemi hangi sonucu destekler?**",
 ["Gövde ve çiçek gibi farklı organlar bitkide birbirine bağlı çalışır.","Çiçek, gövdeye ihtiyaç duymadan suyu doğrudan havadan alır.","Gövde tek bir hücredir ve suyu yalnız kendisi için kullanır.","Taç yapraklar kendi hücrelerinde kırmızı su üretir."],["Suya yalnız gövde değer; renk çiçeğe havadan değil gövdeden ulaşmıştır.","Kırmızı renk taç yapraklara ulaştığına göre gövde suyu yalnız kendisi için kullanmaz.","Başlangıçta taç yapraklar beyazdır; renk bardaktaki sudan gelmiştir."],
 "Resimlerde yalnız gövde suyun içindedir. Bir gün sonra taç yaprakların kenarları kırmızı olmuştur. Demek ki gövde suyu çiçeğe taşımıştır. Bu gözlem, bitkinin organlarının birbirine bağlı çalıştığını destekler.","P37","Taç yapraklardaki renk değişimi yalnız iki resmin karşılaştırılmasıyla görülür."),
Q("siralama","görselli","KG16","kolay","Okulun merdivenine canlıların yapı düzeyleri basamak basamak yazılacak, şimdilik yalnız iki basamak tamamlanmıştır. Tarık 4. basamaktan 2. basamağa iniyor.\n\n**Tarık hangi yapıdan hangi yapıya geçmiş olur?**",
 ["Sindirim sisteminden kas dokusuna","Mideden kas dokusuna","Sindirim sisteminden kas hücresine","Kediden mideye"],["4. basamak organ değil sistemdir; mide 3. basamakta yer alır.","2. basamak hücre değil dokudur; hücre 1. basamaktadır.","Kedi organizmadır ve 5. basamaktadır; mide de 3. basamaktadır."],
 "Merdivende 1. basamak hücre, 5. basamak organizmadır. Aradaki basamaklar sırasıyla doku, organ ve sistemdir. 4. basamak sistem, 2. basamak dokudur. Sindirim sistemi bir sistem, kas dokusu bir dokudur.","P38","Hangi basamağın hücre, hangisinin organizma olduğu yalnız çizimde yazar."),
Q("gorus_degerlendirme","görselli","KG18","orta","Fen ödevini konuşan üç arkadaşın mesajları telefonda görünüyor. Ödevde \"organizma\" kavramının doğru açıklanması isteniyor.\n\n**Ödeve kimin mesajı yazılabilir?**",
 ["Yalnız Rüzgâr","Yalnız Suna","Oya ve Rüzgâr","Oya ve Suna"],["Sistemlerin birbirinden habersiz çalıştığını kabul eder; organizmada sistemler uyum içindedir.","Oya tek hücreli canlıları dışarıda bırakır; onun tanımı eksiktir.","İki mesaj da yanlıştır; biri tek hücrelileri, öteki sistemlerin uyumunu yok sayar."],
 "Rüzgâr'ın mesajı doğrudur; amip gibi tek hücreli canlılar da organizmadır. Oya yalnız çok hücrelileri organizma saydığı için yanılır. Suna'nın sözü de yanlıştır; sistemler birlikte ve uyumlu çalışır.","P39","Kimin ne yazdığı yalnız telefon ekranında görülür."),
Q("olumsuz_kok","görselli","KG8","kolay","Sağlık müzesinin \"Organlarımız\" salonuna dört resim gönderiliyor. Salon görevlisi, resimlerden birinin yanlışlıkla gönderildiğini fark ediyor.\n\n**Bu salona <u>ait olmayan</u> resim hangisidir?**",
 ["M","K","L","N"],["K'de beyin vardır; beyin farklı dokulardan oluşan bir organdır.","L'de akciğerler vardır; akciğer solunum sisteminin organıdır.","N'de göz vardır; göz küçük olsa da bir organdır."],
 "K'de beyin, L'de akciğerler, N'de göz görülür; bunlar organdır. M'de ise yalnız birbirine benzeyen hücreler yan yanadır. Benzer hücrelerin topluluğu doku olduğu için M bu salona ait değildir.","P40","Resimlerin neyi gösterdiği yalnız görselden anlaşılır."),
Q("veri_yorumlama","tablolu","KG13","zor","Bir kart oyununda hücre kartı 1, doku kartı 2, organ kartı 3, sistem kartı 4, organizma kartı 5 puandır. Üç kartının toplamı en yüksek olan oyuncu kazanır.\n\n**Oyunu kim kazanır?**",
 ["Emre","Tuna","Lara","Yaz"],["Yalnız bir organ kartı vardır; toplamı 3 + 2 + 1 = 6 puandır.","Sistem kartını görünce en yüksek sanılır; öteki kartlarla toplam 4 + 1 + 2 = 7 puanda kalır.","Organizma kartına bakılıp öteki kartlar unutulur; toplam 5 + 1 + 1 = 7 puandır."],
 "Emre'nin toplamı 3 + 3 + 2 = 8 puandır. Lara 4 + 1 + 2 = 7, Yaz 5 + 1 + 1 = 7, Tuna 3 + 2 + 1 = 6 puan alır. En değerli tek kart Yaz'dadır ama sorulan üç kartın toplamıdır; bu yüzden Emre kazanır.","P41","Oyuncuların kartları yalnız çizelgede yazar."),
Q("dy_dizisi","görselli","KG7","orta","Ela, beş yapı düzeyini iç içe geçmiş beş alanla gösteriyor. En içteki alana hücreyi yazıyor ve arkadaşından cümleleri doğru (D) ya da yanlış (Y) olarak işaretlemesini istiyor.\n1. M, organ düzeyidir.\n2. L, K'den daha basittir.\n3. N'yi organlar oluşturur.\n\n**Doğru işaretleme hangisidir?**",
 ["D - Y - D","D - D - Y","Y - Y - D","Y - D - Y"],["İçteki alanın daha basit olduğunu ters düşünür; L, K'yi içine alır ve daha karmaşıktır.","M'yi sistem sanır; içten dışa üçüncü alan organdır.","Sıralamayı dıştan içe kurar; en içteki K hücredir."],
 "İçten dışa K hücre, L doku, M organ, N sistem, P organizmadır. Birinci cümle doğrudur. L doku olduğu için K'den karmaşıktır; ikinci cümle yanlıştır. N sistemdir ve organlardan oluşur; üçüncü cümle doğrudur.","P42","Alanların iç içe sırası ve harfleri yalnız çizimdedir."),
Q("neden_sonuc","görselli","KG17","orta","Tatile giderken sardunyalarını komşusuna bırakan Hale, döndüğünde saksılardan birinin yapraklarını sararmış buluyor. İki saksı da aynı pencerenin önündedir ve yapraklarda böcek yoktur.\n\n**2. saksıdaki yaprakların sararmasının nedeni hangisidir?**",
 ["Kökler zarar görünce yapraklara yeterli su ve mineral ulaşmamıştır.","Yapraklar zarar görünce köklerin rengi değişmiştir.","Bitki daha az ışık aldığı için kökleri çürümüştür.","Yapraklar kökten bağımsız olduğu için kendi kendine sararmıştır."],["Neden ile sonucu ters çevirir; yapraklarda ısırık ya da kesik yoktur, sorun köktedir.","İki saksı aynı pencerenin önündedir; ışık farkı yoktur.","Organların bağlı çalıştığını yok sayar; çürüyen kök yaprağı etkilemiştir."],
 "2. saksıda toprak su içindedir ve kökler kahverengi, yumuşak görünür. Kök bir organdır ve bitkinin öteki organlarına su ve mineral gönderir. Kök zarar görünce yapraklar sararmıştır; bitki bütün olarak etkilenmiştir.","P43","Köklerin ve toprağın durumu yalnız saksı kesitlerinde görülür."),
Q("siniflandirma","bağlam","KG15","zor","Müze deposunda maketlere kod veriliyor. Harf, yapının düzeyini gösterir: H hücre, D doku, O organ, S sistem. Sayı, yapının ait olduğu sistemi gösterir: 1 sindirim, 2 solunum, 3 dolaşım.\n\n**O-3 kodlu rafa hangi maket konur?**",
 ["Kalp maketi","Akciğer maketi","Kan hücresi maketi","Damarlar ve kalbi birlikte gösteren maket"],["Akciğer organdır ama solunum sistemindedir; kodu O-2 olur.","Kan hücresi dolaşımla ilgilidir ama düzeyi hücredir; kodu H-3 olur.","Kalp ve damarlar birlikte dolaşım sistemini oluşturur; kodu S-3 olur."],
 "O harfi organı, 3 sayısı dolaşım sistemini gösterir. Rafa dolaşım sisteminin bir organı konmalıdır. Kalp bu iki koşulu birlikte sağlar; akciğer yalnız organ olma koşulunu, kan hücresi yalnız sistem koşulunu sağlar."),
Q("kanit","bağlam","KG9","zor","Derin denizden alınan su örneğinde yeni bir canlı bulunuyor. Araştırmacı Selma, bu canlının tek hücreli bir organizma olduğunu düşünüyor ama önce kanıt toplamak istiyor.\n\n**Hangi gözlem Selma'nın düşüncesini en çok destekler?**",
 ["Tek hücresiyle beslenip yaşamını sürdürmesi","Gözle görülemeyecek kadar küçük olması","Hücresinde çekirdek bulunması","Suyun içinde hareket edebilmesi"],["Küçük olmak yetmez; çok hücreli olup gözle görülemeyen canlılar da vardır.","Çok hücreli canlıların hücrelerinde de çekirdek bulunur; bu gözlem ayırt etmez.","Balık gibi çok hücreli canlılar da suda hareket eder."],
 "Organizma, yaşamını sürdüren bir canlının tümüdür. Canlının tek hücresi varsa ve bu hücre beslenme gibi yaşamsal olayları yapıyorsa hücre aynı zamanda organizmadır. Küçüklük ve hareket çok hücrelilerde de görülebilir."),
Q("karar","bağlam","KG13","zor","Koray, birbirini oluşturan yapılardan beş basamaklı bir zincir kurmak istiyor. Elinde \"kas dokusu\", \"mide\", \"kalp\" ve \"insan\" kartları vardır. Aynı zincirde her düzeyden yalnız bir kart kullanabilecektir.\n\n**Koray zinciri tamamlamak için en az hangi kartları istemelidir?**",
 ["Kas hücresi ve sindirim sistemi","Yalnız kas hücresi","Kas hücresi, akciğer ve sindirim sistemi","Sinir hücresi ve solunum sistemi"],["Sistem basamağı boş kalır; mide ve kalp organdır, sistem yerine geçmez.","Elinde zaten organ vardır; akciğer kartı fazladan istenmiş olur.","Sinir hücresi kas dokusunu oluşturmaz; mide ya da kalp de solunum sisteminde değildir."],
 "Eldeki kartlarda doku, organ (mide ve kalp) ve organizma vardır; hücre ile sistem eksiktir. Kas dokusunu kas hücresi oluşturur. Mide kullanılırsa sistem kartı sindirim sistemi olmalıdır. Böylece kas hücresi, kas dokusu, mide, sindirim sistemi, insan zinciri kurulur."),
Q("varsayim","görselli","KG16","kolay","Üç saydam yaprağa birer yapı çizen Yaren, delikleri aynı hizaya gelecek biçimde yaprakları üst üste koymayı planlıyor.\n\n**Yapraklar üst üste konunca ortaya çıkan bütün hangi düzeydedir?**",
 ["Sistem","Hücre","Doku","Organ"],["Her yaprakta gözle görülen bir organ çizilidir; tek hücre çizilmemiştir.","Doku benzer hücrelerden oluşur; yapraklarda birbirinden farklı organlar vardır.","Her yaprakta tek başına bir organ vardır; üçü birleşince organdan karmaşık bir yapı oluşur."],
 "1. yaprakta yemek borusu, 2. yaprakta mide, 3. yaprakta bağırsaklar vardır; bunların her biri organdır. Yapraklar üst üste gelince organlar birleşir ve sindirim sistemi ortaya çıkar. Birlikte çalışan organların oluşturduğu düzey sistemdir.","P47","Her yaprakta hangi organın çizili olduğu yalnız görselde görülür."),
Q("karsilastirma","tablolu","KG10","orta","\"Bir organ yalnız bir sistemde görev yapar.\" diye not alan Ceren, ansiklopediden çıkardığı çizelgeyi inceledikten sonra notunu silmeye karar veriyor.\n\n**Ceren'in notunu silmesine hangi organ neden olmuştur?**",
 ["Yutak","Mide","Akciğer","Yemek borusu"],["Mide yalnız sindirimde görevlidir; Ceren'in notuyla çelişmez.","Akciğer yalnız solunumda görevlidir; notla çelişmez.","Yemek borusunun solunumda görevi yoktur; adı yutakla karıştırılmış olabilir."],
 "Notu çürütmek için iki sistemde birden görev yapan bir organ gerekir. Çizelgede yutağın hem sindirimde hem solunumda görevi vardır. Öteki organların yalnız bir sütununda 'var' yazar.","P48","Organların hangi sistemde görevli olduğu yalnız çizelgede yazar."),
Q("varsayim","uzun şıklı","KG5","orta","Bir pastanede hamuru yoğuran, pişiren ve satan kişiler farklıdır. Sokaktaki simitçi ise bütün işleri tek başına yapar. Melis, bu iki iş yerini canlılara benzetiyor.\n\n**Pastanede hamur yoğuran kişi işi bıraksa bu durum çok hücreli canlıdaki hangi duruma benzer?**",
 ["Bir hücre grubu görevini yapamadığı için öteki yapıların da etkilenmesine","Bir hücre grubu görevini yapamadığı hâlde hiçbir yapının etkilenmemesine","Canlının tek hücreye dönüşmesine ve bütün işleri tek hücrenin yapmasına","Bütün hücrelerin aynı işi yaptığı için eksikliğin hiç fark edilmemesine"],["Hamur yoğrulmazsa pişirme ve satış da durur; etkilenmemesi benzetmeye uymaz.","Tek başına çalışan simitçi tek hücreliye benzer; pastane bir kişinin ayrılmasıyla simitçiye dönüşmez.","Pastanede herkes farklı iş yapar; hepsinin aynı işi yaptığı düşüncesi iş bölümüne aykırıdır."],
 "Pastanede iş bölümü vardır; çok hücreli canlılarda da hücre grupları farklı görevler yapar. Hamur yoğrulmazsa pişirecek ve satacak ürün kalmaz. Aynı biçimde bir hücre grubu çalışmazsa öteki yapılar da etkilenir."),
Q("olumsuz_kok","bağlam","KG6","kolay","Seracılık yapan dedesine yardım eden Arin, defterine şu yapıları yazıyor: domates yaprağı, sera, domates bitkisi, yaprak hücresi, yaprağın örtü dokusu.\n\n**Bir canlının yapı düzeylerini sıralamak isteyen Arin hangisini listeden <u>çıkarmalıdır</u>?**",
 ["Sera","Domates bitkisi","Yaprak hücresi","Yaprağın örtü dokusu"],["Domates bitkisi canlının tümüdür; organizma düzeyinde sıralamada yer alır.","Yaprak hücresi en basit düzeydir; sıralamanın başında yer alır.","Örtü dokusu benzer hücrelerden oluşur; doku düzeyinde sıralamada yer alır."],
 "Yaprak hücresi hücre, örtü dokusu doku, domates yaprağı organ, domates bitkisi organizmadır. Sera ise bitkilerin yetiştirildiği bir yapıdır; canlının parçası olmadığı için bu sıralamada yer almaz.",baglam=True),
]
O=[
A("siniflandirma","kolay","Laboratuvarda üç hazır örneği inceleyen Berfin, her örnekte gördüğü hücre ve doku çeşidi sayısını çizelgeye yazıyor.",[
 ("**K, L ve M örneklerinin hangi düzeyde olduğunu yazınız.**","K hücre, L doku, M organdır.",3,"Doğru yazılan her örnek için 1 puan verilir; L'ye 'hücre topluluğu' yazan cevap L için puan alır."),
 ("**M örneğini L'den ayıran özelliği çizelgedeki bir sayıyı kullanarak açıklayınız.**","L'de 1 çeşit doku, M'de 4 çeşit doku vardır. Farklı dokuların birleşmesi organı oluşturur.",2,"Yalnız 'M'de daha çok hücre var' diyen cevap 1 puan; 4 doku çeşidini söyleyip organla ilişki kurmayan cevap 1 puan alır.")],"P51"),
A("siralama","orta","Bir belgesel ekibi, elma ağacını adım adım yakınlaştırarak dört kare hazırlıyor.",[
 ("**Karelerdeki yapıların düzeylerini K'den N'ye doğru yazınız.**","K organizma, L organ, M doku, N hücredir.",4,"Her doğru düzey 1 puandır; L ile M'nin yerini değiştiren cevap yalnız K ve N için 2 puan alır."),
 ("**N'deki yapının M'yi nasıl oluşturduğunu bir cümleyle açıklayınız.**","N'deki hücreye benzeyen çok sayıda hücre bir araya gelerek M'deki dokuyu oluşturur.",2,"'Hücreler dokuyu oluşturur' deyip hücrelerin benzer olduğunu belirtmeyen cevap 1 puan alır.")],"P52"),
A("gorus_degerlendirme","orta","Kemik hakkında konuşan iki kardeşten İlke, \"Kemik yalnız kemik hücrelerinden oluşan bir dokudur.\" diyor. Ağabeyi Sarp ise \"Uyluk kemiğinin içinde kemik dokusu, kan ve başka dokular vardır; o bir organdır.\" diye karşılık veriyor.",[
 ("**Uyluk kemiğinin düzeyi konusunda hangi kardeşin haklı olduğunu gerekçesiyle belirleyiniz.**","Sarp haklıdır. Uyluk kemiğinde birden çok doku bulunur; farklı dokulardan oluşan yapı organdır.",3,"Yalnız 'Sarp' yazan cevap 1 puan; gerekçede 'farklı dokular' yerine 'büyük olduğu için' diyen cevap da 1 puan alır."),
 ("**Uyluk kemiğinden organizmaya kadar olan düzeyleri birer örnekle sıralayınız.**","Uyluk kemiği (organ), destek ve hareket sistemi (sistem), insan (organizma).",2,"Yalnız sistem örneğini ya da yalnız organizma örneğini doğru veren cevap 1 puan alır.")]),
A("model_tasarimi","zor","Bilim şenliğinde standı olan bir grup, masadaki malzemelerle ziyaretçilere hücreden sisteme kadar olan düzeyleri anlatan bir model kuracaktır.",[
 ("**Hücreyi, dokuyu, organı ve sistemi göstermek için malzemeleri nasıl kullanacağınızı yazınız.**","Her boncuk bir hücre olur. Aynı çeşit boncuklar bir küçük poşete konur, bu dokudur. Kırmızı, yeşil ve sarı poşetler orta boy bir kutuya konur, bu organdır. Üç orta kutu büyük kutuya konur, bu sistemdir.",4,"Dört düzeyin her biri için 1 puan verilir; bir poşete farklı çeşit boncukları karıştıran cevap doku puanını alamaz."),
 ("**Modelinizin gerçek bir canlıya benzemeyen bir yönünü yazınız.**","Boncuklar cansızdır ve görev yapmaz; gerçek dokuda çok daha fazla hücre vardır. (Biri yeterlidir.)",2,"Yalnız 'renkleri farklı' ya da 'küçük' diyerek canlıyla bağ kurmayan cevap 1 puan alır.")],"P54"),
A("hata_duzeltme","kolay","Alperen, sınıf panosu için bir yapı şeması hazırlıyor. Panoyu inceleyen arkadaşı, kutulardan ikisinin yer değiştirmesi gerektiğini söylüyor.",[
 ("**Yer değiştirmesi gereken iki kutuyu belirleyiniz.**","Organ ve doku kutuları yer değiştirmelidir.",2,"İki kutudan yalnız birini doğru yazan cevap 1 puan alır."),
 ("**Şemayı hücreden organizmaya doğru yeniden düzenleyiniz ve mide örneğinin hangi kutuya ait olduğunu belirtiniz.**","Hücre, doku, organ, sistem, organizma. Mide organ kutusuna aittir.",3,"Sıralama tam doğruysa 2 puan, midenin organ olduğu yazılmışsa 1 puan verilir; sıralamada iki komşu düzey ters yazılmışsa sıralama için 1 puan verilir.")],"P55"),
A("model_yorumlama","orta","Spor salonunda on iki öğrenci, her biri bir hücre olacak biçimde yer alıyor. Aynı renk giyenler aynı çeşit hücreyi canlandırıyor.",[
 ("**El ele tutuşan bir renk grubunun ve ipin içindeki bütün grubun hangi düzeyi canlandırdığını yazınız.**","Bir renk grubu dokuyu, ipin içindeki bütün grup organı canlandırır.",2,"İki düzeyden yalnız biri doğruysa 1 puan verilir."),
 ("**Öğrencilerin bir sistemi canlandırması için düzende yapılacak değişikliği açıklayınız.**","İpin içindeki gibi, farklı renk gruplarından oluşan başka topluluklar da kurulmalı ve hepsi birlikte görev yapacak biçimde yan yana gelmelidir.",3,"'Daha çok öğrenci eklenir' deyip yeni bir organ kurulduğunu belirtmeyen cevap 1 puan; ikinci organı söyleyip birlikte görev yapmayı yazmayan cevap 2 puan alır.")],"P56"),
A("kanit_kullanma","orta","Kahvaltıdan sonra bisiklete binen Ezgi'nin yediği lokmanın vücudundaki yolculuğu aşamalar hâlinde yazılmıştır.",[
 ("**Bu yolculukta görev alan üç sistemi yazınız.**","Sindirim sistemi, dolaşım sistemi, destek ve hareket sistemi.",3,"Doğru yazılan her sistem 1 puandır; mide ya da kalp gibi organ adı yazılan yere puan verilmez."),
 ("**Ezgi'nin vücudunun uyumlu bir bütün olduğunu çizelgedeki iki aşamayı kullanarak açıklayınız.**","İnce bağırsakta kana geçen besini kalp ve damarlar bacak kasına ulaştırır. Bacak kası bu sayede çalışır. Sistemler birbirinin işini tamamlar.",3,"İki aşama yazıp aralarında bağ kurmayan cevap 2 puan; yalnız 'sistemler birlikte çalışır' diyen cevap 1 puan alır.")],"P57"),
A("karsilastirma","kolay","Doğa defteri tutan Işıl, biri mikroskopta biri papatyanın üzerinde gördüğü iki canlının resmini yan yana koyuyor.",[
 ("**İki canlının ortak bir özelliğini ve yapılarındaki bir farkı yazınız.**","İkisi de organizmadır. 1. canlı tek hücreden, 2. canlı çok sayıda hücreden oluşur.",2,"Ortak özellik 1 puan, fark 1 puandır; fark olarak yalnız renk ya da büyüklük yazan cevap o puanı alamaz."),
 ("**1. canlıda organ bulunup bulunmadığını gerekçesiyle açıklayınız.**","Bulunmaz. Organ dokulardan, doku da çok sayıda hücreden oluşur; bu canlı ise tek hücrelidir.",2,"Yalnız 'bulunmaz' yazan ya da gerekçe olarak 'çok küçük' diyen cevap 1 puan alır.")],"P58"),
A("model_degerlendirme","orta","Sosyal bilgiler öğretmeni, ülkeyi bir organizmaya benzeterek dersine başlıyor. Benzetmede ev hücre, mahalle doku, ilçe organ, il sistem oluyor.",[
 ("**Büyük bir ilde sel olup yollar kapandığında öteki illerde neler yaşanabileceğini bir örnekle açıklayınız.**","O ilde üretilen yiyecek öteki illere ulaşamaz; bu illerde yiyecek azalabilir. (Benzer örnekler kabul edilir.)",2,"Yalnız selin olduğu ildeki sorunu anlatan cevap 1 puan alır."),
 ("**Bu örneği bir sistemin görevini yapamadığı organizmayla karşılaştırınız.**","Bir sistem görevini yapamazsa öteki sistemler de etkilenir. Örneğin solunum sistemi yeterli oksijen alamazsa kaslar ve kalp de zorlanır. İl ile sistem bu yönden benzer.",3,"Sistemlerin birbirini etkilediğini yazıp vücuttan örnek vermeyen cevap 2 puan; yalnız 'ikisi de bozulur' diyen cevap 1 puan alır.")]),
A("kanit_kullanma","zor","Havuç kökünden yuvarlak bir dilim kesen aşçı Mahir, dilimin ortasının ve kenarının farklı göründüğünü fark ediyor. Kızı da kenardaki bölümü büyüteçle inceliyor.",[
 ("**Havuç kökünün organ olduğunu dilimdeki bir gözlemi kullanarak kanıtlayınız.**","Dilimin ortası ile kenarı renk ve yapı olarak farklıdır; demek ki kökte farklı dokular vardır. Farklı dokulardan oluşan yapı organdır.",3,"Orta ve kenar farkını yazıp dokuyla ilişkilendirmeyen cevap 1 puan; farklı dokular olduğunu söyleyip organ tanımına bağlamayan cevap 2 puan alır."),
 ("**Kök ile yaprakların birbirine nasıl yardım ettiğini açıklayınız.**","Kök topraktan su ve mineral alır, bunlar yapraklara ulaşır. Yapraklar ürettiği besini köke gönderir.",2,"Yalnız kökün ya da yalnız yaprağın görevini yazan cevap 1 puan alır.")],"P60"),
A("cikarim","orta","Bilmece kutusundan çıkan üç ipucu aynı yapıyı anlatıyor. Oyuncular yapıyı bulduktan sonra kendi bilmecelerini yazacaktır.",[
 ("**İpuçlarının anlattığı yapıyı ve düzeyini yazınız.**","Kalp; organ düzeyindedir.",2,"Yapıyı doğru yazıp düzeyini yazmayan ya da 'sistem' yazan cevap 1 puan alır."),
 ("**Yanıtı \"mide\" olan ve içinde düzey bilgisi geçen iki ipucu yazınız.**","Örnek: 'Farklı dokulardan oluşurum.' 'Yemek borusu ve bağırsaklarla aynı sistemde görev yaparım.'",3,"İki ipucu mideye uyuyor ama hiçbiri düzey bilgisi içermiyorsa 1 puan; düzey bilgisi içeren tek ipucu varsa 2 puan verilir.")],"P61"),
A("cikarim","zor","Bir araştırma gemisinin raporunda şu bilgiler yer alıyor: \"Kayaların üzerinde ince bir tabaka bulduk. Tabakada birbirinin aynı yüzlerce hücre var. Hücrelerden birini ayırıp temiz suya koyduğumuzda tek başına beslenip yaşamaya devam etti.\"",[
 ("**Ayrılan hücrenin organizma sayılıp sayılamayacağını rapordaki bir bilgiyle değerlendiriniz.**","Sayılır. Hücre tek başına beslenip yaşamını sürdürmüştür; tek hücreli bir organizma gibi davranmaktadır.",3,"'Sayılır' deyip rapordaki beslenme ve yaşama bilgisini kullanmayan cevap 1 puan alır."),
 ("**İnsanın kas dokusundan ayrılan bir hücre için de aynı sonuca varılıp varılamayacağını açıklayınız.**","Varılamaz. Kas hücresi, vücudun öteki yapılarıyla birlikte çalışır; besin ve oksijeni kanla gelir, tek başına bir canlı değildir.",2,"'Varılamaz' deyip gerekçede öteki yapılara bağlı olduğunu yazmayan cevap 1 puan alır.")]),
A("arac_tasarimi","orta","Kulüp öğrencileri, üç yapıyı ayırmak için soru ağacı hazırlıyor. Ağacın ikinci sorusu henüz yazılmamıştır.",[
 ("**Ağacın doğru çalışması için ikinci soruyu yazınız.**","\"Yalnız benzer hücrelerden mi oluşur?\" ya da \"Tek çeşit doku mudur?\"",2,"Kas dokusu ile beyni ayıran ama düzeyle ilgili olmayan soru (örneğin 'Kasılır mı?') 1 puan alır."),
 ("**Sinir sistemini de ayırabilmek için beyin çıkışının yerine konacak soruyu yazınız ve cevaplara göre çıkışları belirtiniz.**","\"Birden çok organdan mı oluşur?\" Evet ise sinir sistemi, hayır ise beyin.",3,"Uygun soruyu yazan cevap 2 puan, çıkışları doğru yerleştiren cevap 1 puan alır; çıkışlar ters yazılmışsa yalnız soru puanı verilir.")],"P63"),
A("gorsel_yorumlama","kolay","Kütüphanedeki bir kitapta parmağın katmanları açılarak gösterilmiş, üç katman yıldız, üçgen ve daireyle işaretlenmiştir.",[
 ("**Üç işaretin gösterdiği yapıları yazınız.**","Yıldız deri, üçgen kas, daire kemiktir.",3,"Doğru yazılan her yapı 1 puandır."),
 ("**Parmağı bükerken bu yapılardan ikisinin nasıl birlikte çalıştığını açıklayınız.**","Kas kasılınca kemiği çeker ve parmak bükülür.",2,"Yalnız 'kas kasılır' yazıp kemiğin hareket ettiğini belirtmeyen cevap 1 puan alır.")],"P64"),
A("deney_tasarimi","zor","Dişçi Vildan Hanım, \"İyi çiğnenen lokma midenin işini kolaylaştırır.\" diyor. Bir grup öğrenci bu sözü sınamak için lokma yerine küp şeker, mide yerine su dolu bardak kullanıyor ve şekerin suda dağılma süresini ölçüyor.",[
 ("**Ölçümlerin Vildan Hanım'ın sözünü destekleyip desteklemediğini iki süreyi karşılaştırarak belirleyiniz.**","Destekler. Bütün küp 90 saniyede, toz şeker 20 saniyede çözünmüştür. Küçük parçalar daha çabuk çözündüğü için iyi çiğnenen lokma da daha kolay işlenir.",3,"'Destekler' deyip iki süreyi yazmayan cevap 1 puan; süreleri karşılaştırıp çiğnemeyle ilişki kurmayan cevap 2 puan alır."),
 ("**Deneyin adil olması için bardaklarda aynı tutulması gereken iki koşulu yazınız.**","Suyun miktarı ve suyun sıcaklığı aynı olmalıdır. (Şekerin kütlesi ve karıştırma da kabul edilir.)",2,"Her doğru koşul 1 puandır; şekerin parça büyüklüğünü yazan cevap o koşuldan puan alamaz.")],"P65"),
]
