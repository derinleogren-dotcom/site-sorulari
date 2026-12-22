KOD="F.8.4.3.1"; AD="Bileşiklerin kimyasal tepkime sonucunda oluştuğunu bilir."
from ciz import *
import textwrap
import matplotlib.patches as mp, matplotlib.ticker

# ---------------------------------------------------------------- yardımcı çizimler (yalnız bu kazanım)
def tablo(baslik,satir,gen=(5.4,2.2),renk=None,fs=9):
    """Sütun genişliği içeriğe göre; uzun hücreler iki satıra kırılır; figüre sığar."""
    def f(ax):
        ax.axis("off"); n=len(baslik)
        sar=lambda t,w: textwrap.fill(str(t),w) if len(str(t))>w else str(t)
        ul=[max(min(len(str(baslik[j])),12),*(len(str(r[j])) for r in satir)) for j in range(n)]
        lim=[min(u,max(22,60//n)) for u in ul]
        B=[sar(b,max(l,len(str(b))//2+2)) for b,l in zip(baslik,lim)]; R=[[sar(c,l) for c,l in zip(r,lim)] for r in satir]
        w=[l+2 for l in lim]; w=[x/sum(w) for x in w]
        satirlar=[B]+R; ls=[max(str(c).count("\n")+1 for c in r)+.35 for r in satirlar]; U=sum(ls)
        ax.figure.set_size_inches(gen[0],max(gen[1]*.8,.24*U+.3))
        t=ax.table(cellText=R,colLabels=B,loc="center",cellLoc="center",colWidths=w,bbox=[0,0,1,1])
        for (i,j),c in t.get_celld().items(): c.set_height(ls[i]/U)
        t.auto_set_font_size(False); t.set_fontsize(fs)
        for (i,j),c in t.get_celld().items():
            if i==0: c.set_facecolor("#dbe8f5"); c.set_text_props(weight="bold")
    return (f,gen)
def _kutu(ax,x,y,t,fc="#e3f2fd",ec="#1565c0",fs=9,w=None,stil="round,pad=.35"):
    ax.text(x,y,t if w is None else textwrap.fill(t,w),ha="center",va="center",fontsize=fs,
            bbox=dict(boxstyle=stil,fc=fc,ec=ec,lw=1.2),zorder=3)

def agac(ifade):
    """Tanılayıcı dallanmış ağaç: 7 ifade (BFS sırası), 8 çıkış."""
    def f(ax):
        ax.set_xlim(-.2,12.4); ax.set_ylim(.2,7.8); ax.axis("off")
        X=[1.5,5.0,8.5]; ys=[[4],[6,2],[7,5,3,1]]; k=0
        for lv in range(3):
            for j,y in enumerate(ys[lv]):
                _kutu(ax,X[lv],y,ifade[k],w=17,fs=8.6); k+=1
                hed=[(X[lv+1]-1.05,yy) for yy in ys[lv+1][2*j:2*j+2]] if lv<2 else [(11.2,y+.42),(11.2,y-.42)]
                for n,((tx,ty),et) in enumerate(zip(hed,("D","Y"))):
                    a=(X[lv]+1.05,y); ax.annotate("",(tx,ty),a,arrowprops=dict(arrowstyle="-|>",lw=1.1,color="#555"))
                    ax.text((a[0]+tx)/2,(a[1]+ty)/2+(.2 if et=="D" else -.2),et,ha="center",va="center",fontsize=8.5,weight="bold",
                            color="#2e7d32" if et=="D" else "#c62828")
                    if lv==2: ax.text(tx+.45,ty,str(2*j+n+1),ha="center",va="center",fontsize=9,weight="bold",
                                      bbox=dict(boxstyle="circle,pad=.25",fc="#fff9c4",ec="#555"))
        ax.text(11.65,7.65,"Çıkış",ha="center",fontsize=8,weight="bold")
    return (f,(9.6,5.2))

# tanecik modelleri: atom renkleri (C siyah, O kırmızı, H beyaz, N mavi)
AT={"O":("#e53935",.19),"H":("#ffffff",.12),"C":("#424242",.19),"N":("#1e88e5",.18),"S":("#fdd835",.2),"Fe":("#8d6e63",.2)}
SAB={"H2O":[("O",0,0),("H",-.21,.17),("H",.21,.17)],"O2":[("O",-.17,0),("O",.17,0)],"H2":[("H",-.11,0),("H",.11,0)],
     "CO2":[("C",0,0),("O",-.32,0),("O",.32,0)],"CH4":[("C",0,0),("H",-.2,.2),("H",.2,.2),("H",-.2,-.2),("H",.2,-.2)],
     "C":[("C",0,0)],"N2":[("N",-.16,0),("N",.16,0)],"O":[("O",0,0)]}
def mol(ax,x,y,ad,a=0,s=1.0):
    ca,sa=np.cos(a),np.sin(a)
    for el,dx,dy in sorted(SAB[ad],key=lambda t:-AT[t[0]][1]):
        c,r=AT[el]; ax.add_patch(mp.Circle((x+s*(dx*ca-dy*sa),y+s*(dx*sa+dy*ca)),r*s,fc=c,ec="#333",lw=.9,zorder=3))
def dag(liste,seed=1,W=3,H=3,m=.45,g=None):
    """liste: [(ad, sayı)] -> düzensiz ama çakışmasız konumlar (sarsılmış ızgara)"""
    r=np.random.RandomState(seed); n=sum(k for _,k in liste)
    g=g or int(np.ceil(np.sqrt(n)))+(1 if n<=6 else 0)
    hucre=[(i,j) for i in range(g) for j in range(g)]; r.shuffle(hucre)
    adlar=[ad for ad,k in liste for _ in range(k)]; out=[]
    for ad,(i,j) in zip(adlar,hucre):
        cw,ch=W/g,H/g; jx=max(0,cw/2-.4)*r.uniform(-1,1); jy=max(0,ch/2-.36)*r.uniform(-1,1)
        uzun=ad in ("CO2","CH4")
        if uzun: jx*=.3; jy*=.3
        out.append((ad,(i+.5)*cw+jx,(j+.5)*ch+jy,r.uniform(-.35,.35) if uzun else r.uniform(0,np.pi)))
    return out
def dizi(ad,sat,sut,W=3,H=3,a=0,y0=None):
    out=[]
    for i in range(sat):
        for j in range(sut): out.append((ad,(j+.5)*W/sut,(y0 if y0 is not None else 0)+(i+.5)*(H if y0 is None else 1.2)/sat,a))
    return out
def model(paneller,ok_=True,lejant=None,gen=None,fs=10,ol=.75):
    """paneller: [(etiket, [(ad,x,y,a)], başlık)]"""
    def f(ax):
        x0=0
        for i,p in enumerate(paneller):
            et,ms=p[0],p[1]; bas=p[2] if len(p)>2 else ""
            ax.add_patch(Rectangle((x0,0),3,3,fc="#fafafa",ec="#333",lw=1.4))
            for ad,x,y,a in ms: mol(ax,x0+x,y,ad,a,ol)
            ax.text(x0+1.5,-.2,et,ha="center",va="top",fontsize=fs+1,weight="bold")
            if bas: ax.text(x0+1.5,3.15,bas,ha="center",va="bottom",fontsize=9)
            if ok_ and i<len(paneller)-1 and (ok_ is True or i in ok_):
                ax.annotate("",(x0+3.95,1.5),(x0+3.2,1.5),arrowprops=dict(arrowstyle="-|>",lw=2,color="#555"))
            x0+=4.2 if ok_ else 3.6
        yb=-.95
        if lejant:
            for i,(el,ad) in enumerate(lejant):
                c,r=AT[el]; ax.add_patch(mp.Circle((.3+i*2.6,yb-.2),.17,fc=c,ec="#333")); ax.text(.6+i*2.6,yb-.2,ad,va="center",fontsize=9)
        ax.set_xlim(-.2,x0-(1.0 if ok_ else .4)); ax.set_ylim(yb-.6 if lejant else -.8,3.6); ax.set_aspect("equal"); ax.axis("off")
    return (f,gen or (min(1.75*len(paneller)+.3,6),2.6))
def _cizgi_tek(x,y,xl,yl,renk="#6a1b9a",ylim=None,gen=(5,2.8)):
    def f(ax):
        ax.plot(x,y,"-o",c=renk); ax.set_xticks(x); ax.set_xticklabels([f"{v:g}".replace(".",",") for v in x]); ax.set_xlabel(xl); ax.set_ylabel(yl); ax.grid(alpha=.3)
        if ylim: ax.set_ylim(*ylim)
        ax.spines[["top","right"]].set_visible(False)
        ax.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v,_: f"{v:g}".replace(".",",")))
    return (f,gen)
AT.update({"X":("#42a5f5",.18),"Y":("#ffca28",.18),"Mg":("#b0bec5",.2)})
SAB.update({"X2":[("X",-.16,0),("X",.16,0)],"Y2":[("Y",-.16,0),("Y",.16,0)],"XY":[("X",-.17,0),("Y",.17,0)],
            "XY2":[("X",0,0),("Y",-.33,0),("Y",.33,0)],"X2Y":[("Y",0,0),("X",-.3,.12),("X",.3,.12)],"X":[("X",0,0)],"Y":[("Y",0,0)],
            "Fe":[("Fe",0,0)],"S":[("S",0,0)],"FeS":[("Fe",-.18,0),("S",.18,0)],"Mg":[("Mg",0,0)],"MgO":[("Mg",-.18,0),("O",.18,0)]})
LJ=[("H","Hidrojen"),("O","Oksijen"),("C","Karbon")]

def _erlen(ax,x,y,balon=None,kopuk=False,sivi="#e3f2fd",tipa=False,toz=False):
    P=[(x-.7,y),(x+.7,y),(x+.22,y+1.2),(x+.22,y+1.65),(x-.22,y+1.65),(x-.22,y+1.2)]
    ax.add_patch(mp.Polygon(P,fc="white",ec="#455a64",lw=1.4,zorder=3))
    ax.add_patch(mp.Polygon([(x-.7,y),(x+.7,y),(x+.45,y+.5),(x-.45,y+.5)],fc=sivi,ec="none",zorder=4))
    if kopuk:
        for dx,dy in [(-.3,.35),(.0,.45),(.25,.3),(-.1,.6),(.15,.7),(-.2,.8),(.05,.95)]: ax.add_patch(mp.Circle((x+dx,y+dy),.06,fc="white",ec="#90a4ae",zorder=5))
    if toz: ax.add_patch(mp.Ellipse((x,y+.08),.5,.12,fc="white",ec="#9e9e9e",zorder=5))
    if tipa: ax.add_patch(Rectangle((x-.26,y+1.6),.52,.25,fc="#8d6e63",ec="#333",zorder=5))
    if balon=="bos":
        ax.add_patch(Rectangle((x-.24,y+1.55),.48,.15,fc="#e53935",ec="#333",zorder=5))
        ax.add_patch(mp.Ellipse((x+.45,y+1.6),.55,.3,angle=-30,fc="#e53935",ec="#333",zorder=5))
        ax.add_patch(mp.Circle((x+.55,y+1.55),.08,fc="white",ec="#9e9e9e",zorder=6))
    elif balon=="sis":
        ax.add_patch(Rectangle((x-.24,y+1.55),.48,.2,fc="#e53935",ec="#333",zorder=5))
        ax.add_patch(mp.Circle((x,y+2.25),.55,fc="#e53935",ec="#333",zorder=5))
def tarti(paneller,gen=None):
    """panel: dict(kap='erlen'|'beher'|'fanus'|'tabak', okuma, et, balon, kopuk, mum='yanik'|'sonuk', yun='gri'|'kara', tipa, toz)"""
    def f(ax):
        x0=0
        for p in paneller:
            ax.add_patch(Rectangle((x0,0),3,.55,fc="#cfd8dc",ec="#333",lw=1.2,zorder=2))
            ax.add_patch(Rectangle((x0+.6,.1),1.8,.35,fc="#1b5e20",ec="#333",zorder=3))
            ax.text(x0+1.5,.275,p["okuma"],ha="center",va="center",fontsize=10,color="#b9f6ca",weight="bold",zorder=4,family="DejaVu Sans Mono")
            ax.add_patch(Rectangle((x0+.3,.55),2.4,.08,fc="#90a4ae",ec="#333",zorder=2))
            cx=x0+1.5; y=.63; k=p.get("kap","erlen")
            if k=="erlen": _erlen(ax,cx,y,p.get("balon"),p.get("kopuk",False),tipa=p.get("tipa",False),toz=p.get("toz",False))
            elif k=="beher":
                ax.add_patch(Rectangle((cx-.6,y),1.2,1.3,fc="white",ec="#455a64",lw=1.4,zorder=3))
                ax.add_patch(Rectangle((cx-.6,y),1.2,.6,fc="#e3f2fd",ec="none",zorder=4))
                if p.get("kopuk"):
                    for dx,dy in [(-.3,.3),(0,.45),(.3,.35),(-.15,.7),(.2,.8),(.0,1.0),(-.3,1.15),(.25,1.25)]: ax.add_patch(mp.Circle((cx+dx,y+dy),.06,fc="white",ec="#90a4ae",zorder=5))
                    for dx,dy in [(-.2,1.55),(.15,1.75),(-.05,1.95)]: ax.add_patch(mp.Circle((cx+dx,y+dy),.06,fc="white",ec="#90a4ae",zorder=5))
                if p.get("toz"): ax.add_patch(mp.Ellipse((cx+.95,y+.1),.4,.16,fc="white",ec="#9e9e9e",zorder=5)); ax.add_patch(Rectangle((cx+.7,y),.5,.06,fc="#eceff1",ec="#333",zorder=4))
            elif k=="fanus":
                ax.add_patch(Rectangle((cx-.12,y),.24,.7,fc="#fffde7",ec="#333",zorder=4))
                if p.get("mum")=="yanik": ax.add_patch(mp.Ellipse((cx,y+.9),.16,.32,fc="#ffb300",ec="#e65100",zorder=5))
                else: ax.plot([cx,cx+.05,cx-.03],[y+.75,y+1.0,y+1.2],c="#9e9e9e",lw=1.2,zorder=5)
                if p.get("kapali",True): ax.add_patch(mp.FancyBboxPatch((cx-.8,y),1.6,1.8,boxstyle="round,pad=0,rounding_size=.5",fc=(.88,.95,1,.35),ec="#455a64",lw=1.4,zorder=6))
            elif k=="tabak":
                ax.add_patch(mp.Ellipse((cx,y+.1),1.8,.25,fc="#eceff1",ec="#333",zorder=3))
                c="#9e9e9e" if p.get("yun")=="gri" else "#3e2723"
                r=np.random.RandomState(2); t=np.linspace(0,12*np.pi,300)
                ax.plot(cx+.55*np.cos(t)*np.cos(t/7)+r.normal(0,.03,300),y+.45+.25*np.sin(t*1.3)+r.normal(0,.02,300),c=c,lw=.8,zorder=4)
            ax.text(cx,-.15,p["et"],ha="center",va="top",fontsize=11,weight="bold")
            if p.get("ust"): ax.text(cx,3.15,p["ust"],ha="center",va="bottom",fontsize=9)
            x0+=3.5
        ax.set_xlim(-.2,x0-.3); ax.set_ylim(-.7,3.5); ax.set_aspect("equal"); ax.axis("off")
    return (f,gen or (min(1.9*len(paneller)+.3,6),2.8))

def anahtar(kutular,oklar,xl=(0,10),yl=(0,6),gen=(6,3.4)):
    """kutular: {ad:(x,y,yazi,renk)}; oklar: [(a,b,etiket)]"""
    def f(ax):
        for k,(x,y,t,c) in kutular.items(): _kutu(ax,x,y,t,fc=c,ec="#555",fs=9,w=22)
        for a,b,et in oklar:
            (x1,y1),(x2,y2)=kutular[a][:2],kutular[b][:2]
            ax.annotate("",(x2,y2+.42 if y2<y1 else y2),(x1,y1-.42 if y2<y1 else y1),arrowprops=dict(arrowstyle="-|>",lw=1.2,color="#555",shrinkA=6,shrinkB=6))
            ax.text((x1+x2)/2+.15,(y1+y2)/2,et,fontsize=9,weight="bold",color="#2e7d32" if et=="Evet" else "#c62828",ha="left",va="center",
                    bbox=dict(fc="white",ec="none",pad=.5))
        ax.set_xlim(*xl); ax.set_ylim(*yl); ax.axis("off")
    return (f,gen)

CIZ={}; GEM={}; T=[]; O=[]
def q(tip,kalip,z,k,s,cel,coz,g=None,**e):
    d=dict(tip=tip,kalip=kalip,z=z,k=k,s=s,cel=cel,coz=coz); d.update(e)
    if g: d["g"]=g
    T.append(d)

# ===================== TEST =====================
# 1
CIZ["P01"]=model([("1",dag([("O2",5)],seed=1),""),("2",dag([("H2O",5)],seed=2),""),("3",dag([("H2",3),("O2",2)],seed=3),"")],ok_=False,lejant=LJ[:2],gen=(5,2.5))
q("karsilastirma","görselli","kolay",
"Bir öğretmen, kapalı üç kaptaki maddelerin taneciklerini modelle tahtaya çiziyor. Beyaz küreler hidrojen, kırmızı küreler oksijen atomlarını göstermektedir.\n\n**Modellerden hangisi bir bileşiği gösterir?**",
["1","2","3","1 ve 3"],
["1. kaptaki moleküllerin hepsi aynı tür atomlardan (oksijen) oluşur; bu bir elementtir.",None,
 "3. kapta iki farklı tür molekül vardır ama her molekül tek tür atomdan oluşur; bu iki elementin karışımıdır.",
 "1 element, 3 ise iki elementin karışımıdır; ikisi de bileşik değildir."],
"Bileşik, farklı element atomlarının kimyasal olarak bağlanmasıyla oluşan moleküllerden meydana gelir. 2. kaptaki her molekülde iki hidrojen ve bir oksijen atomu birbirine bağlıdır; bu, su bileşiğidir. 3. kapta da iki tür atom vardır ama atomlar ayrı moleküllerdedir; hidrojen ve oksijen yalnızca karışmıştır, tepkimeye girmemiştir.","P01",sira=True,dogru="2")
# 2
CIZ["P02"]=model([("Girenler",dag([("H2",2),("O2",1)],seed=5,g=2),""),("Ürün",dizi("H2O",2,1),"")],ok_=True,lejant=LJ[:2],gen=(4.2,2.5))
q("model_benzetme","görselli","orta",
"Bir yayınevinin hazırladığı ders notunda, hidrojen ve oksijenden su oluşumu tanecik modeliyle gösterilmiştir.\n\n**Ders notundaki modele göre bu tepkime için aşağıdakilerden hangisi doğrudur?**",
["Girenlerdeki moleküllerin atomları arasındaki bağlar kopmuş, atomlar yeniden bağlanarak su molekülleri oluşmuştur.",
 "Hidrojen ve oksijen molekülleri hiç değişmeden yan yana gelerek su oluşturmuştur.",
 "Tepkime sonunda atom sayısı artmış, bu yüzden su molekülleri daha büyüktür.",
 "Oksijen atomları tepkimede hidrojen atomlarına dönüşmüştür."],
[None,"Ürün kutusunda hidrojen ya da oksijen molekülü kalmamıştır; moleküller bozulmuş, atomlar yeniden düzenlenmiştir.",
 "Girenlerde 4 hidrojen ve 2 oksijen, üründe de 4 hidrojen ve 2 oksijen atomu vardır; atom sayısı değişmez.",
 "Kimyasal tepkimede bir elementin atomları başka bir elementin atomlarına dönüşmez."],
"Girenler kutusunda iki hidrojen molekülü ve bir oksijen molekülü vardır. Ürün kutusunda bu moleküller kalmamış, her biri iki hidrojen ve bir oksijen atomundan oluşan iki su molekülü oluşmuştur. Tepkimede eski bağlar kopmuş, aynı atomlar yeni bağlarla düzenlenmiştir; atomların türü ve sayısı korunmuştur.","P02")
# 3
CIZ["P03"]=tarti([dict(kap="erlen",balon="bos",okuma="152,4 g",et="1"),dict(kap="erlen",balon="sis",kopuk=True,okuma="152,4 g",et="2")],gen=(4.4,2.9))
q("deney_yorumlama","görselli","kolay",
"Zeynep, erlendeki sirkenin üzerine ağzına balon geçirilmiş bir düzenek kuruyor; balonun içinde karbonat vardır. Düzeneği terazide tartıyor, ardından balonu kaldırıp karbonatı sirkeye döküyor ve tartıyı yeniden okuyor.\n\n**Terazinin iki okumasına göre Zeynep'in ulaşabileceği sonuç hangisidir?**",
["Ağzı kapalı kapta gerçekleşen tepkimede toplam kütle değişmemiştir.",
 "Tepkimede gaz oluşmadığı için kütle değişmemiştir.",
 "Balon şiştiği için düzeneğin kütlesi artmıştır.",
 "Tepkime gerçekleşmediği için kütle değişmemiştir."],
[None,"Balonun şişmesi gaz oluştuğunu gösterir; gaz balonda tutulduğu için kütle değişmemiştir.",
 "Terazide iki okuma da 152,4 g'dır; kütle artmamıştır.",
 "Köpürme ve balonun şişmesi tepkimenin gerçekleştiğini gösterir."],
"Terazi tepkimeden önce ve sonra 152,4 g göstermektedir. 2. düzenekte köpürme ve şişen balon, sirke ile karbonatın tepkimeye girip gaz oluşturduğunu gösterir. Oluşan gaz balonun içinde kaldığı için hiçbir madde düzenekten çıkmamış, toplam kütle korunmuştur. B seçeneği şişen balonu gözden kaçırır.","P03")
# 4
CIZ["P70"]=cift_cubuk(["Karbon","Oksijen","Karbondioksit"],[10,16,0],[4,0,22],"Kıvılcımdan önce","Ateş söndüğünde","Kütle (g)")
q("neden_sonuc","grafikli","kolay",
"Maden güvenliği eğitiminde Emir, kapalı bir çelik kaptaki kömür tozunun (karbonun) kıvılcımla tutuşturulduğu bir deneyi izliyor. Ateş kısa süre sonra kendiliğinden sönüyor. Kaptaki maddelerin kütleleri grafikte verilmiştir.\n\n**Ateşin sönmesine yol açan durum hangisidir?**",
["Oksijenin tamamının harcanması","Karbonun tamamının harcanması","Kaptaki toplam kütlenin azalması","Karbondioksitin yeniden ayrışması"],
[None,"Yanan maddenin bittiğini varsaymıştır; grafikte 4 g karbon hâlâ durmaktadır.",
 "Yalnız azalan çubuklara bakmıştır; önce de sonra da toplam 26 g madde vardır.",
 "Oluşan ürünü yeniden girenlere çevirmiştir; ürün kütlesi 22 g olarak kapta durmaktadır."],
"Bir tepkimenin sürmesi için tepkimeye giren maddelerin hepsi ortamda bulunmalıdır. Ateş söndüğünde 4 g karbon kalmış, oksijen ise 16 g'dan 0 g'a inmiştir. Karbonla birleşecek oksijen kalmadığı için yanma durmuştur. Toplam kütle iki durumda da 26 g'dır (10 + 16 = 4 + 22).","P70",kurgu="KG17",islev="Öğrenci maddelerin iki durumdaki kütlesi bilgisini yalnız görselden alır.")
# 5
CIZ["P05"]=_cizgi_tek([0,2,4,6,8,10],[120,118,116.5,116,116,116],"Zaman (dk)","Tartıda okunan kütle (g)",renk="#00897b",ylim=(110,122))
q("veri_yorumlama","grafikli","orta",
"Bir laboratuvar teknisyeni, ağzı açık bir kapta gaz çıkışı olan bir tepkime başlatıyor ve kabın kütlesini iki dakikada bir tartıp grafiğe geçiriyor.\n\n**Grafiğe göre tepkime boyunca kaptan çıkan gazın toplam kütlesi ve gaz çıkışının durduğu zaman hangi seçenekte doğru verilmiştir?**",
["4 g; 6. dakika","4 g; 10. dakika","116 g; 6. dakika","2 g; 2. dakika"],
[None,"Grafik 6. dakikadan sonra yatay seyreder; gaz çıkışı 6. dakikada durmuştur.",
 "116 g kabın son kütlesidir; çıkan gaz başlangıç ile son kütle arasındaki farktır.",
 "2 g yalnız ilk iki dakikada çıkan gazdır; çıkış 6. dakikaya kadar sürmüştür."],
"Kabın kütlesi 120 g'dan başlayıp 6. dakikada 116 g'a inmiş, sonra değişmemiştir. Açık kapta kütledeki azalma kaptan çıkan gazın kütlesine eşittir: 120 − 116 = 4 g. Grafiğin 6. dakikadan sonra yatay olması, gaz çıkışının ve tepkimenin bu sırada bittiğini gösterir.","P05")
# 6
q("hata_bulma","bağlam","orta",
"Kamp ateşinde 2 kg odun yakan Ozan, sabah ateşin yerinde yalnızca 0,1 kg kül bulunca not defterine şunu yazıyor: \"Odunun neredeyse tamamı yanarak yok oldu. Demek ki yanma tepkimelerinde kütle korunmuyor.\"\n\n**Ozan'ın çıkarımındaki hata aşağıdakilerden hangisidir?**",
["Yanmada oluşan karbondioksit ve su buharı gibi gazların havaya karıştığını hesaba katmamıştır.",
 "Külün odundan daha ağır olması gerektiğini gözden kaçırmıştır.",
 "Yanmanın fiziksel bir değişim olduğunu gözden kaçırmıştır.",
 "Odunun yanarken havaya kütle verdiğini değil, havadan kütle aldığını unutmuştur."],
[None,"Kül, odunun yalnızca küçük bir bölümünden oluşur; daha ağır olması beklenmez.",
 "Yanma, yeni maddelerin oluştuğu kimyasal bir değişimdir.",
 "Odun havadan oksijen alır ama oluşan gazlar havaya karıştığı için ateşin yerinde kalan kütle azalır."],
"Odun yanarken havadaki oksijenle tepkimeye girer; ürünlerin büyük bölümü karbondioksit ve su buharı gibi gazlardır. Bu gazlar açık havada dağıldığı için ateşin yerinde yalnızca kül kalır. Yanan odun ile tepkimeye giren oksijenin toplam kütlesi, oluşan kül ve gazların toplam kütlesine eşittir; kütle korunmuştur, yalnızca ölçülememiştir.")
# 7
CIZ["P06"]=tarti([dict(kap="tabak",yun="gri",okuma="40,0 g",et="Yakmadan önce"),dict(kap="tabak",yun="kara",okuma="41,6 g",et="Yaktıktan sonra")],gen=(4.6,2.6))
q("varsayim","görselli","zor",
"Bir kimya öğretmeni, porselen tabaktaki çelik yününü açık havada yakıyor. Yanma sonunda tartıda okunan değerin arttığını gösteriyor. Çelik yünü, demir tellerinden oluşur.\n\n**Aynı deney, tabak ve çelik yünü içinde yeterli hava bulunan ağzı kapalı bir cam kaba konarak yapılsaydı, kabın tartıda okunan kütlesi için ne söylenebilirdi?**",
["Değişmezdi; çünkü demirle birleşen oksijen de kabın içindeki havadan gelirdi.",
 "Artardı; çünkü demir oksijenle birleşip ağırlaşırdı.",
 "Azalırdı; çünkü yanmada gaz oluşup kaptan çıkardı.",
 "Artardı; çünkü kabın içindeki hava tartıya eklenmiş olurdu."],
[None,"Demirle birleşen oksijen kabın içindeki havadan gelir; dışarıdan madde girmediği için toplam kütle aynı kalır.",
 "Kap kapalı olduğundan hiçbir gaz dışarı çıkamaz; kütle azalmaz.",
 "Kabın içindeki hava tepkimeden önce de tartıda vardır; yeni bir kütle eklenmez."],
"Açık havadaki deneyde terazi 40,0 g'dan 41,6 g'a çıkmıştır; demir havadaki oksijenle birleşip yeni bir bileşik oluşturmuş, tabağa dışarıdan 1,6 g oksijen eklenmiştir. Kapalı kapta ise tepkimeye giren oksijen kabın içindeki havadandır; tepkimeden önce de tartılmıştır. Kaba madde girip çıkmadığı için toplam kütle değişmez; kütlenin korunumu yalnızca kapalı sistemde doğrudan gözlenir.","P06")
# 8
CIZ["P07"]=tablo(["Tepkime","Girenlerin toplam kütlesi (g)","Ürünlerin toplam kütlesi (g)"],
   [["K","20","20"],["L","35","35"],["M","48","52"],["N","12","12"]],gen=(5.4,1.9))
q("hata_bulma","tablolu","kolay",
"Ağzı kapalı kaplarda dört tepkime gerçekleştiren Nil, her tepkimede girenlerin ve ürünlerin toplam kütlelerini ölçüp tabloya yazıyor. Öğretmeni, ölçümlerden birinde hata yapıldığını söylüyor.\n\n**Tablodaki hangi tepkimenin ölçümünde hata yapılmış olabilir?**",
["M","K","L","N"],
[None,"K'de girenlerin ve ürünlerin kütleleri eşittir (20 g); kütlenin korunumuna uygundur.",
 "L'de iki değer de 35 g'dır; ölçüm korunuma uygundur.",
 "N'de iki değer de 12 g'dır; ölçüm korunuma uygundur."],
"Ağzı kapalı kapta hiçbir madde kaba girmez ya da kaptan çıkmaz; bu yüzden girenlerin toplam kütlesi ürünlerin toplam kütlesine eşit olmalıdır. K, L ve N'de bu eşitlik sağlanmıştır. M'de ürünler 52 g, girenler 48 g ölçülmüştür; kapalı kapta yoktan 4 g kütle oluşamayacağı için bu ölçümde hata vardır.","P07")
# 9
q("onculu","öncüllü","kolay",
"Bir fen kitabının bileşikler bölümünde üç bilgi kutusu bulunuyor.\n\nI. Bileşikler, farklı element atomlarının kimyasal tepkimeyle bir araya gelmesiyle oluşur.\nII. Bir bileşiğin özellikleri, onu oluşturan elementlerin özelliklerinden farklıdır.\nIII. Bir bileşik, onu oluşturan elementlere mıknatıs ya da süzme gibi fiziksel yöntemlerle kolayca ayrılabilir.\n\n**Kitaptaki bilgilerden hangileri doğrudur?**",
ONC,["II de doğrudur; örneğin su, onu oluşturan hidrojen ve oksijenden çok farklı özellikler taşır.",None,
 "III yanlıştır; bileşikler elementlerine ancak kimyasal yollarla ayrılabilir.","I doğrudur; bileşikler tepkimeyle oluşur. III ise yanlıştır."],
"Bileşikler, farklı element atomlarının kimyasal tepkimeyle bağlanmasıyla oluşur (I doğru). Oluşan bileşiğin özellikleri elementlerinkinden farklıdır; yanıcı hidrojen ile yakıcı oksijenden oluşan su yangın söndürmede kullanılır (II doğru). Bileşikler elementlerine mıknatıs ya da süzme gibi fiziksel yöntemlerle ayrılamaz; bunun için suyun elektrikle ayrıştırılması gibi kimyasal yollar gerekir (III yanlış).",sira=True,dogru="I ve II")
# 10
q("dy","bağlam","kolay",
"Bir öğretmen, kimyasal tepkimelerle ilgili dört ifadeyi tahtaya yazıyor ve öğrencilerinden doğru (D) ya da yanlış (Y) olarak değerlendirmelerini istiyor.\n\n• Kimyasal tepkimede atomların türü değişmez.\n• Kimyasal tepkimede atomların sayısı artabilir.\n• Ağzı kapalı kapta tepkimeden önceki ve sonraki toplam kütle eşittir.\n• Tepkimede oluşan maddelerin özellikleri girenlerinkiyle aynıdır.\n\n**İfadelerin yukarıdan aşağıya değerlendirilmesi hangi seçenekte doğru verilmiştir?**",
["D, Y, D, Y","D, D, D, Y","Y, Y, D, Y","D, Y, D, D"],
[None,"Tepkimede atom sayısı korunur; atom yoktan var olmaz. İkinci ifade yanlıştır.",
 "Atomların türü korunur; bir elementin atomu başka bir elementin atomuna dönüşmez.",
 "Tepkimede yeni maddeler oluşur ve bunların özellikleri girenlerinkinden farklıdır."],
"Kimyasal tepkimede atomlar yeniden düzenlenir; türleri (D) ve sayıları korunur, atom sayısı artmaz (Y). Hiçbir madde girip çıkmadığı için ağzı kapalı kapta toplam kütle değişmez (D). Tepkimede yeni maddeler oluştuğu için ürünlerin özellikleri girenlerinkinden farklıdır (Y).",sira=True,dogru="D, Y, D, Y")
# 11
CIZ["P08"]=sm_yanma()
T.append(dict(tip="neden_sonuc",kalip="görselli",z="orta",g="P08",kurgu="KG6",
 k="Bir kriminal laboratuvarda uzman Leman, ne olduğu bilinmeyen bir yakıtı tamamen yakıyor. Tepkimeye yalnız bu yakıt ile havadaki oksijen giriyor. Leman, tepkimeye giren oksijenin ve çıkan ürünlerin bütün taneciklerini modelle çiziyor.\n\n**Modeldeki atomlara göre bilinmeyen maddenin yapısında hangi elementler vardır?**",
 s=["Karbon ve hidrojen",
 "Karbon, hidrojen ve oksijen",
 "Hidrojen ve oksijen",
 "Yalnız karbon"],
 cel=[None,
 "Ürünlerde görülen oksijen atomları maddeye de yazılmıştır; oysa 8 oksijen atomunun tamamı havadaki 4 oksijen molekülünden gelir.",
 "Yalnız 2. ürüne bakılmıştır; karbondioksitteki karbon atomları da bilinmeyen maddeden gelmiştir.",
 "Yalnız 1. ürüne bakılmıştır; sudaki hidrojen atomları havadaki oksijenden gelemez."],
 coz="Kimyasal tepkimede atomların türü ve sayısı korunur. Ürünlerde 2 karbon, 8 hidrojen ve 4 + 4 = 8 oksijen atomu vardır. Havadan gelen 4 oksijen molekülünde de 8 oksijen atomu bulunur; ürünlerdeki oksijenin tamamı buradan gelir. Karbon ve hidrojen atomlarının kaynağı ise yalnız bilinmeyen madde olabilir. Madde karbon ve hidrojenden oluşur.",
 islev="Öğrenci girenleri ve ürünlerdeki atom türlerini yalnız modelden alır."))
# 12
q("gorus_degerlendirme","bağlam","orta",
"Hidrojen gazı yanıcı, oksijen gazı ise yanmayı destekleyen bir maddedir. Bu iki element tepkimeye girerek suyu oluşturur.\nAda: \"Su, hidrojen ve oksijenden oluştuğu için hem yanıcıdır hem yanmayı destekler.\"\nCan: \"Su, hidrojen ve oksijenden farklı özelliklere sahip yeni bir maddedir; bu yüzden yangın söndürmede kullanılabilir.\"\nEcem: \"Su, hidrojen ve oksijen gazlarının bir kapta karıştırılmasıyla kendiliğinden oluşur.\"\n\n**Hangi öğrencinin görüşü bilimsel olarak doğrudur?**",
["Yalnız Can","Yalnız Ada","Ada ve Can","Can ve Ecem"],
[None,"Bileşikler, onları oluşturan elementlerin özelliklerini taşımaz; su yanıcı değildir.",
 "Ada'nın görüşü yanlıştır; suyun özellikleri hidrojen ve oksijenden farklıdır.",
 "Ecem yanılır; gazların yalnızca karıştırılması karışım oluşturur, su oluşması için tepkime gerekir."],
"Su, hidrojen ve oksijenin kimyasal tepkimesiyle oluşan bir bileşiktir ve özellikleri bu elementlerden farklıdır: yanmaz, yanmayı da desteklemez; bu yüzden yangın söndürmede kullanılır (Can). Ada, bileşiğin elementlerinin özelliklerini taşıdığını sanmıştır. Ecem ise karışım ile bileşiği karıştırmıştır; iki gaz karıştırılınca tepkime başlatılmadıkça su oluşmaz.")
# 13
CIZ["P09"]=tarti([dict(kap="beher",toz=True,okuma="180,0 g",et="1"),dict(kap="erlen",balon="bos",okuma="152,4 g",et="2"),dict(kap="fanus",kapali=False,mum="yanik",okuma="95,0 g",et="3")],gen=(6,2.8))
q("deney_tasarimi","görselli","kolay",
"Bir öğretmen, \"Kimyasal tepkimelerde toplam kütle korunur.\" bilgisini terazi üzerinde göstermek için üç düzenek hazırlıyor: 1'de ağzı açık beherde sirke ve yanında karbonat, 2'de ağzı karbonatlı balonla kapatılmış sirkeli erlen, 3'te açıkta yanan bir mum vardır.\n\n**Öğretmenin bu amaç için kullanması gereken düzenek hangisidir?**",
["1","2","3","1 ve 3"],
["Beherin ağzı açıktır; oluşan gaz havaya karışır ve terazideki değer azalır.",None,
 "Mum açıkta yanar; oluşan gazlar havaya karışır, oksijen de dışarıdan gelir.",
 "İki düzenekte de gaz alışverişi olur; terazideki değer tepkimeden sonra değişir."],
"Kütlenin korunumunu terazide göstermek için hiçbir maddenin kaba girmemesi ve kaptan çıkmaması gerekir. 2. düzenekte erlenin ağzı balonla kapatılmıştır; oluşan gaz balonda tutulur ve terazideki değer değişmez. 1 ve 3'te kap açıktır: gazlar havaya karışır ya da havadan oksijen gelir, bu yüzden okunan değer değişir.","P09",sira=True,dogru="2")
# 14
q("karar","bağlam","orta",
"Bir atölyede demir ile kükürt ısıtılarak demir sülfür üretiliyor. 7 g demir, 4 g kükürtle hiçbiri artmadan tepkimeye giriyor. Usta, girenlerden artık kalmamasını ve bir seferde en az 40 g demir sülfür elde etmeyi istiyor.\n\n**Usta hangi karışımı hazırlamalıdır?**",
["28 g demir ve 16 g kükürt","21 g demir ve 12 g kükürt","35 g demir ve 16 g kükürt","28 g demir ve 20 g kükürt"],
[None,"Artık kalmama koşulunu sağlamış, ürünün 33 g'da kaldığını hesaplamamıştır.",
 "Yalnız toplam kütleye bakmıştır; 16 g kükürt 28 g demirle birleşir, 7 g demir artar.",
 "Yalnız toplam kütleye bakmıştır; 28 g demir 16 g kükürtle birleşir, 4 g kükürt artar."],
"Artık kalmaması için demir ve kükürt, 7 g'a 4 g olacak biçimde alınmalıdır. 28 g demir bunun 4 katıdır ve 4 × 4 = 16 g kükürt gerektirir; hiçbiri artmaz. Kütle korunduğu için 28 + 16 = 44 g demir sülfür oluşur, bu da 40 g sınırını geçer.",kurgu="KG8")
# 15
CIZ["P10"]=tablo(["Deney","Kap","Önce (g)","Sonra (g)"],
   [["1","açık, sirke + karbonat","210,0","206,5"],["2","kapalı, sirke + karbonat","152,4","152,4"],
    ["3","açık, çelik yünü yakılıyor","40,0","41,6"],["4","kapalı, mum yakılıyor","300,0","300,0"]],gen=(5.8,2.0))
q("hipotez_sinama","tablolu","zor",
"Oya, \"Kimyasal tepkimelerden sonra tartıda okunan değer her zaman azalır.\" hipotezini kuruyor. Arkadaşlarının yaptığı dört deneyin sonuçlarını tabloda topluyor.\n\n**Tablodaki hangi deneyler Oya'nın hipotezini çürütür?**",
["2, 3 ve 4","Yalnız 1","1 ve 3","Yalnız 3"],
[None,"1. deneyde değer azalmıştır; bu deney hipotezle uyumludur, çürütmez.",
 "1. deney hipotezi destekler; çürüten deneyler değerin azalmadığı deneylerdir.",
 "3. deneyde değer artmıştır ve hipotezi çürütür, ama 2 ve 4'te de değer azalmamıştır."],
"Hipotezi çürütmek için tepkimeden sonra okunan değerin azalmadığı bir deney yeterlidir. 2 ve 4. deneylerde kap kapalıdır, değer değişmemiştir; 3. deneyde çelik yünü havadaki oksijenle birleştiği için değer artmıştır. Yalnız 1. deneyde açık kaptan gaz çıktığı için değer azalmıştır. Okunan değerin artması, azalması ya da değişmemesi kabın açık ya da kapalı olmasına ve gazın kaba girip çıkmasına bağlıdır.","P10")
# 16
CIZ["P11"]=model([("K",[("H2O",.8,2.1,0),("H2O",2.2,2.1,0),("H2O",1.5,.9,0)][:2],""),
                  ("L",[("H2",.7,2.2,0),("H2",2.3,2.2,0),("O2",1.5,1.0,0)],""),
                  ("M",[("H",.55,2.3,0),("H",1.05,2.3,0),("H",1.95,2.3,0),("H",2.45,2.3,0),("O",1.1,1.0,0),("O",1.9,1.0,0)],"")],ok_=False,lejant=LJ[:2],gen=(5,2.5))
SAB.update({"H":[("H",0,0)]})
q("surec_siralama","görselli","zor",
"Bir öğrenci, hidrojen ve oksijenden su oluşumunu üç aşamada modelliyor; ancak kartları karışık sırayla masaya koyuyor. Kartlardan birinde moleküller, birinde serbest kalmış atomlar, birinde ise yeni oluşmuş moleküller görülmektedir.\n\n**Kartların tepkimenin gerçekleşme sırasına göre dizilişi hangisidir?**",
["L → M → K","K → M → L","M → L → K","L → K → M"],
[None,"Sıralama ters çevrilmiştir; su molekülleri tepkimenin başında değil sonunda bulunur.",
 "Serbest atomlar, girenlerdeki moleküllerin bağları koptuktan sonra oluşur; başlangıçta bulunmaz.",
 "Su molekülleri oluşmadan önce hidrojen ve oksijen moleküllerindeki bağların kopması gerekir."],
"Tepkimenin başında hidrojen ve oksijen molekülleri vardır (L). Ardından bu moleküllerdeki atomlar arasındaki bağlar kopar ve atomlar serbest kalır (M). Son aşamada atomlar yeni bağlarla düzenlenerek su moleküllerini oluşturur (K). Bu model, tepkimede bağların kopup yeniden oluştuğunu ve atomların korunduğunu gösterir.","P11")
# 17
q("olumsuz_kok","bağlam","kolay",
"Kimyasal tepkimeden önce ve sonra maddelerde nelerin değişip nelerin aynı kaldığı sınıfta tartışılıyor.\n\n**Bir kimyasal tepkimede aşağıdakilerden hangisi <u>değişmez</u>?**",
["Atomların türü ve sayısı","Maddelerin kimliği","Moleküllerin yapısı","Atomlar arasındaki bağlar"],
[None,"Tepkimede yeni maddeler oluşur; maddelerin kimliği değişir.",
 "Girenlerdeki moleküller bozulur ve farklı yapıda yeni moleküller oluşur.",
 "Eski bağlar kopar, yeni bağlar oluşur."],
"Kimyasal tepkimede girenlerin molekülleri bozulur, atomlar arasındaki bağlar kopar ve yeni bağlarla farklı moleküller oluşur; bu yüzden maddelerin kimliği değişir. Bu sırada hiçbir atom yok olmaz, yeni atom oluşmaz ve bir elementin atomu başka bir elementin atomuna dönüşmez. Atomların türü ve sayısı korunduğu için toplam kütle de korunur.")
# 18
GEM["P12"]=("""Three panels side by side in a school laboratory, straight side view, same scale. Panel 1: on a white watch glass, a loose mixture of fine grey iron filings and pale yellow sulfur powder; a red-and-silver horseshoe magnet held just above it (no hand, held by a stand) with many grey iron filings clinging to the magnet ends while the yellow powder stays on the glass. Panel 2: a test tube held by a wooden clamp over a small blue gas burner flame, containing the grey-yellow powder mixture, glowing red-orange inside. Panel 3: on a white watch glass, a lump of dull black-grey solid, with the same horseshoe magnet held above it and nothing attached to the magnet. No people, no text, no numbers.""",["1","2","3"])
q("olumsuz_kok","görselli","orta",
"Bir öğretmen, demir tozu ile kükürt tozunu karıştırıp karışıma mıknatıs yaklaştırıyor. Ardından karışımı deney tüpünde ısıtıyor ve oluşan katıya yeniden mıknatıs yaklaştırıyor.\n\n**Fotoğraflardaki gözlemlere göre aşağıdakilerden hangisi <u>söylenemez</u>?**",
["3. fotoğraftaki katıdan demir, mıknatısla ayrılabilir.","1. fotoğrafta demir ve kükürt özelliklerini korumaktadır.",
 "2. fotoğrafta demir ve kükürt tepkimeye girmiştir.","3. fotoğraftaki katı, demir ve kükürtten oluşan bir bileşiktir."],
[None,"1. fotoğrafta demir mıknatısa yapışmış, kükürt camda kalmıştır; karışımda maddeler özelliklerini korur.",
 "Isıtmada karışım kızarmış ve farklı görünüşte bir katı oluşmuştur; bu tepkimenin göstergesidir.",
 "Oluşan katı mıknatısa yapışmamaktadır; demir ve kükürt kimyasal olarak birleşerek bileşik oluşturmuştur."],
"1. fotoğrafta mıknatıs demiri çekmiş, kükürt camda kalmıştır; karışımdaki maddeler özelliklerini korur ve fiziksel yolla ayrılabilir. Isıtmayla demir ve kükürt tepkimeye girmiş, 3. fotoğraftaki siyah katı oluşmuştur. Bu katı mıknatısa yapışmaz; çünkü demir atomları artık kükürt atomlarıyla bağlanarak özellikleri farklı bir bileşik oluşturmuştur. Bileşikteki demir mıknatısla ayrılamaz.","P12")
# 19
CIZ["P13"]=tablo(["Özellik","Demir + kükürt karışımı","Demir sülfür bileşiği"],
   [["Oluşumu","tozlar karıştırılarak","karışım ısıtılıp tepkime ile"],["Mıknatısa davranışı","demir tanecikleri çekilir","çekilmez"],
    ["Görünüşü","gri ve sarı tanecikler seçilir","tek renkte siyah katı"],["Bileşenlerin oranı","istenen oranda karıştırılabilir","belirli bir oranda birleşir"]],gen=(6,2.4))
q("karsilastirma","tablolu","orta",
"Bir kimya kulübü, demir ve kükürtten elde edilen bir karışım ile bir bileşiği tabloda karşılaştırıyor.\n\n**Tabloya göre bileşiği karışımdan ayıran özellikler hangi seçenekte birlikte verilmiştir?**",
["Tepkimeyle oluşması, bileşenlerinin özelliklerini korumaması ve belirli oranda birleşmesi",
 "Fiziksel yolla ayrılabilmesi, bileşenlerinin seçilebilmesi ve istenen oranda hazırlanması",
 "Mıknatısa çekilmesi, gri ve sarı taneciklerden oluşması ve tepkimeyle oluşması",
 "Karıştırılarak oluşması, tek renkte olması ve belirli oranda birleşmesi"],
[None,"Bunlar tablodaki karışımın özellikleridir; bileşik fiziksel yolla ayrılamaz.",
 "Mıknatısa çekilme ve iki renkli tanecikler karışıma aittir; bileşik mıknatısa çekilmez.",
 "Bileşik karıştırılarak değil, tepkimeyle oluşur."],
"Tabloda karışım tozların karıştırılmasıyla oluşur, demir mıknatısla çekilir, iki renk tanecik seçilir ve bileşenler istenen oranda karıştırılabilir; yani her bileşen özelliğini korur. Bileşik ise ısıtılan karışımın tepkimesiyle oluşur, mıknatısa çekilmez, tek tip siyah bir katıdır ve elementler belirli bir oranda birleşir. Bileşiği ayıran özellikler tepkimeyle oluşması, yeni özellikler kazanması ve belirli oranda oluşmasıdır.","P13")
# 20
CIZ["P14"]=model([("Önce",dizi("H2O",2,2),""),("Sonra",dag([("H2",4),("O2",2)],seed=24,g=3),"")],ok_=True,lejant=LJ[:2],gen=(4.2,2.5))
q("model_benzetme","görselli","orta",
"Bir laboratuvarda su, elektrik akımı verilerek ayrıştırılıyor. Teknisyen olayı tanecik modeliyle gösteriyor.\n\n**Modeldeki olaydan aşağıdaki sonuçlardan hangisi çıkarılabilir?**",
["Su bileşiği tepkimeyle elementlerine ayrılmıştır.",
 "Su molekülleri elektrik akımıyla yok olmuştur.",
 "Su, hidrojen ve oksijen gazlarının bir karışımıdır.",
 "Ayrışma sonunda atom sayısı iki katına çıkmıştır."],
[None,"Atomlar yok olmaz; su moleküllerindeki atomlar hidrojen ve oksijen moleküllerinde yer almıştır.",
 "Önceki kutuda yalnız su molekülleri vardır; su, elementlerinin karışımı değil bileşiğidir.",
 "Önce 8 hidrojen ve 4 oksijen, sonra da 8 hidrojen ve 4 oksijen atomu vardır."],
"Önceki kutuda 4 su molekülü, sonraki kutuda 4 hidrojen ve 2 oksijen molekülü vardır. Su molekülündeki bağlar kopmuş, atomlar yeniden düzenlenerek elementlerin molekülleri oluşmuştur; atom sayısı korunmuştur. Bu, bir bileşiğin fiziksel yöntemlerle değil, elektrik akımı gibi kimyasal bir yolla elementlerine ayrılabildiğini gösterir.","P14")
# 21
GEM["P15"]=("""Three panels side by side, straight side view, same scale. Panel 1: a strip of shiny silver-grey magnesium ribbon held horizontally by metal tongs (tongs on a stand, no hands) above a white porcelain dish. Panel 2: the magnesium ribbon burning with a dazzling, very bright white light, a little white smoke rising. Panel 3: the porcelain dish now containing a small heap of fine white powder, the tongs empty. No people, no text, no numbers.""",["1","2","3"])
q("neden_sonuc","görselli","orta",
"Selin'in öğretmeni, maşayla tuttuğu magnezyum şeridi yakıyor; şerit göz alıcı bir ışıkla yanıyor ve tabakta beyaz bir toz kalıyor. Öğretmen, dökülen dumanı da toplayabilseydi beyaz tozun kütlesinin şeridin kütlesinden büyük olacağını söylüyor.\n\n**Beyaz tozun kütlesinin magnezyum şeridin kütlesinden büyük olmasının nedeni nedir?**",
["Magnezyum havadaki oksijenle birleşerek yeni bir bileşik oluşturmuştur.",
 "Yanma sırasında magnezyum atomlarının sayısı artmıştır.",
 "Beyaz toz, magnezyumun erimiş ve yeniden donmuş hâlidir.",
 "Işık enerjisi maddeye dönüşerek toza eklenmiştir."],
[None,"Tepkimede atom sayısı değişmez; artan kütle dışarıdan gelen oksijen atomlarına aittir.",
 "Erime ve donma kütleyi artırmaz; ayrıca beyaz toz magnezyumdan farklı bir maddedir.",
 "Işık açığa çıkmıştır; toza eklenen bir şey değildir."],
"Magnezyum yanarken havadaki oksijenle tepkimeye girer ve beyaz renkli magnezyum oksit bileşiği oluşur. Bu bileşikte magnezyum atomlarının yanında havadan gelen oksijen atomları da bulunur. Bu yüzden ürünün kütlesi magnezyumun kütlesinden büyüktür; tepkimeye giren magnezyum ve oksijenin toplam kütlesi ise ürünün kütlesine eşittir.","P15")
# 22
CIZ["P16"]=_cizgi_tek([0,3.5,7,10.5,14],[0,5.5,11,11,11],"Eklenen demir (g)","Oluşan demir sülfür (g)",renk="#5d4037",ylim=(0,13))
q("veri_yorumlama","grafikli","zor",
"Bir araştırmacı, her denemede 4 g kükürt alıp farklı kütlelerde demir tozuyla ağzı kapalı tüplerde ısıtıyor ve oluşan demir sülfürün kütlesini ölçüyor. Tepkimeye girmeyen madde tüpte kalmaktadır.\n\n**Grafiğe göre 10,5 g demir kullanılan denemede kaç gram demir tepkimeye girmeden kalmıştır?**",
["0","3,5","7","10,5"],
["Grafikte 7 g'dan sonra ürün kütlesi artmamaktadır; fazla demir tepkimeye girmez.",None,
 "7 g, tepkimeye giren demirin kütlesidir; kalan demir 10,5 − 7 = 3,5 g'dır.",
 "Demirin bir kısmı 4 g kükürtle tepkimeye girerek 11 g ürün oluşturmuştur."],
"Grafikte ürün kütlesi 7 g demirde 11 g'a ulaşmış, sonra demir artırılsa da 11 g'da kalmıştır; 4 g kükürdün tamamı 7 g demirle tepkimeye girer. Kütlenin korunumuna göre 7 g demir + 4 g kükürt = 11 g demir sülfür olur. 10,5 g demir kullanıldığında yine 7 g'ı tepkimeye girer; 10,5 − 7 = 3,5 g demir tüpte kalır.","P16",sira=True,dogru="3,5")
# 23
q("veri_yorumlama","bağlam","kolay",
"Ağzı kapalı bir kapta 12 g karbon, yeterli miktarda oksijenle tamamen tepkimeye girerek 44 g karbondioksit oluşturuyor.\n\n**Bu tepkimede harcanan oksijenin kütlesi kaç gramdır?**",
["12","32","44","56"],
["12 g karbonun kütlesidir; oksijenin kütlesi ürün ile karbonun kütle farkıdır.",None,
 "44 g ürünün kütlesidir; oksijen bunun yalnızca bir bölümünü oluşturur.",
 "Kütleler toplanmıştır; oysa ürünün kütlesi girenlerin toplamına eşittir, 12 + oksijen = 44 olmalıdır."],
"Kapalı kapta kütle korunduğu için tepkimeye girenlerin toplam kütlesi ürünün kütlesine eşittir. 12 g karbon + oksijen = 44 g karbondioksit olduğuna göre oksijenin kütlesi 44 − 12 = 32 g'dır. D seçeneğini seçen öğrenci kütleleri toplamış, ürünün kütlesinin zaten girenlerin toplamı olduğunu gözden kaçırmıştır.",sira=True,dogru="32")
# 24
CIZ["P17"]=tarti([dict(kap="fanus",mum="yanik",okuma="300,0 g",et="Yanarken"),dict(kap="fanus",mum="sonuk",okuma="300,0 g",et="Söndükten sonra")],gen=(4.6,2.7))
q("deney_yorumlama","görselli","kolay",
"Tuna, tartının üzerindeki bir tabağa mum koyup yakıyor ve mumu ağzı kapalı bir cam fanusla örtüyor. Bir süre sonra fanustaki oksijen azaldığı için mum sönüyor. Mumun boyu biraz kısalmıştır.\n\n**Tartıda okunan değerlerden hangi sonuç çıkarılır?**",
["Mumun yanan kısmı gazlara dönüşmüş ama gazlar fanusta kaldığı için toplam kütle değişmemiştir.",
 "Mum hiç yanmadığı için toplam kütle değişmemiştir.",
 "Mumun yanan kısmı yok olmuş, fakat tartı bu kadar küçük değişimi gösterememiştir.",
 "Fanus kapalı olduğu için mumda kimyasal değişim gerçekleşmemiştir."],
[None,"Mumun yandığı ve boyunun kısaldığı gözlenmiştir; tepkime gerçekleşmiştir.",
 "Madde yok olmaz; yanan mum karbondioksit ve su buharına dönüşmüştür.",
 "Kapalı kapta da tepkime olur; burada fanus yalnızca ürünlerin dışarı çıkmasını engellemiştir."],
"Tartı mum yanarken de söndükten sonra da 300,0 g göstermektedir. Mumun yanan kısmı fanustaki oksijenle tepkimeye girerek karbondioksit ve su buharına dönüşmüştür. Fanus kapalı olduğu için bu gazlar dışarı çıkmamış, oksijen de dışarıdan gelmemiştir; bu yüzden toplam kütle korunmuştur.","P17")
# 25
CIZ["P18"]=model([("1",[("C",1.5,1.5,0),("O2",1.5,.6,0)],"Önce"),("1'",[("CO2",1.5,1.5,0)],"Sonra"),("2",[("H2",.9,2.0,0),("H2",2.1,2.0,0),("O2",1.5,.8,0)],"Önce"),("2'",[("H2O",.9,1.5,0),("H2O",2.1,1.5,0),("H2",1.5,.6,0)],"Sonra")],
   ok_=[0,2],lejant=LJ,gen=(6,2.6))
q("hipotez_sinama","görselli","zor",
"Kuzey, \"Kimyasal tepkimelerde atomların sayısı korunur.\" hipotezini iki modelle sınıyor. Öğretmeni, modellerden birinin çiziminde hata olduğunu söylüyor.\n\n**Modellere göre hangi değerlendirme doğrudur?**",
["1 → 1' hipotezle uyumludur; 2 → 2' modelinde ürün tarafında fazladan hidrojen çizildiği için model hatalıdır.",
 "İki model de hipotezle uyumludur; atomların sayısı iki modelde de korunmuştur.",
 "1 → 1' hatalıdır; çünkü üründe molekül sayısı azalmıştır.",
 "2 → 2' hipotezi destekler; çünkü üründe molekül sayısı artmıştır."],
[None,"2'de 4, 2''de 6 hidrojen atomu vardır; ikinci modelde atom sayısı korunmamıştır.",
 "Molekül sayısı tepkimede değişebilir; ölçüt atom sayısının korunmasıdır. 1'de de 1''de de 1 karbon ve 2 oksijen vardır.",
 "Molekül sayısının artması hipotezi desteklemez; 2'' de atom sayısı artmıştır."],
"1'de 1 karbon ve 2 oksijen atomu, 1''de de 1 karbon ve 2 oksijen atomu vardır; atom sayısı korunmuştur. 2'de 4 hidrojen ve 2 oksijen atomu, 2''de ise 6 hidrojen ve 2 oksijen atomu vardır; ürün tarafına fazladan bir hidrojen molekülü çizilmiştir. Atomlar yoktan var olamayacağı için 2 → 2' modeli hatalıdır. Molekül sayısının değişmesi tek başına hata değildir.","P18")
# 26
q("surec_siralama","uzun şıklı","kolay",
"Nil, karıştırıldığında sarı bir katı oluşturan iki renksiz çözeltiyle tepkimede toplam kütlenin değişmediğini gösterecektir. Çözeltiler ayrı bardaklardadır. Yapacaklarını not kâğıtlarına yazmış ama kâğıtlar karışmıştır:\n(1) Sarı katının oluşması bitene kadar beklemek\n(2) İki dolu bardağı birlikte tartıya koyup değeri yazmak\n(3) Boşalan bardak da tartıdayken değeri yeniden okumak\n(4) Bir bardaktaki çözeltiyi ötekine boşaltmak\n\n**Nil'in not kâğıtları hangi sırayla uygulanmalıdır?**",
["4 → 2 → 1 → 3","2 → 3 → 4 → 1","2 → 4 → 1 → 3","4 → 1 → 2 → 3"],
["Tepkimeyi ilk tartımdan önce başlatmıştır; karşılaştırılacak başlangıç değeri elde edilemez.",
 "Boşalan bardağı içeren adımı, çözelti boşaltılmadan önceye koymuştur.",None,
 "Bardakları tepkime bittikten sonra ilk kez tartmıştır; girenlerin kütlesi bilinmez."],
"Kütlenin korunduğunu göstermek için girenler ve ürünler aynı eşyalarla birlikte tartılmalıdır. Önce iki dolu bardak tartılır (2), sonra çözeltiler birleştirilir (4) ve sarı katının oluşması beklenir (1). Boşalan bardak da tartıda bırakılarak ikinci değer okunur (3); iki değer eşit çıkar.",kurgu="KG11",sira=True,dogru="2 → 4 → 1 → 3")
# 27
q("varsayim","bağlam","orta",
"Bir öğrenci, kapalı bir kapta 4 g hidrojen gazını 32 g oksijen gazıyla tamamen tepkimeye sokarak su elde ediyor.\n\n**Aynı miktarlar tepkime başlatılmadan yalnızca aynı kapta karıştırılsaydı, kaptaki maddeler için hangisi söylenebilirdi?**",
["Kapta 36 g'lık hidrojen ve oksijen karışımı bulunurdu; su oluşmazdı.",
 "Kapta yine 36 g su oluşurdu, çünkü su hidrojen ve oksijenden oluşur.",
 "Kapta 36 g'dan daha az su oluşurdu.",
 "Kaptaki toplam kütle 4 g'a inerdi."],
[None,"Gazların karıştırılması karışım oluşturur; su oluşması için tepkime gerekir.",
 "Tepkime gerçekleşmediği için hiç su oluşmaz.",
 "Kapalı kapta kütle kaybolmaz; iki gazın toplam kütlesi 36 g'dır."],
"Su, hidrojen ve oksijenin kimyasal tepkimeye girmesiyle oluşan bir bileşiktir. İki gaz yalnızca karıştırıldığında atomlar arasında yeni bağlar kurulmaz; kapta hidrojen ve oksijen moleküllerinden oluşan bir karışım bulunur. Kap kapalı olduğu için karışımın kütlesi 4 + 32 = 36 g'dır.")
# 28
CIZ["P19"]=model([("Önce",dag([("X2",3),("Y2",3)],seed=28,g=3),""),("Sonra",dag([("XY",6)],seed=29,g=3),"")],ok_=True,gen=(4.2,2.3))
def _p19(c=CIZ["P19"]):
    fn,gen=c
    def f(ax):
        fn(ax)
        for i,(el,ad) in enumerate([("X","X atomu"),("Y","Y atomu")]):
            co,r=AT[el]; ax.add_patch(mp.Circle((.3+i*2.6,-1.15),.17,fc=co,ec="#333")); ax.text(.6+i*2.6,-1.15,ad,va="center",fontsize=9)
        ax.set_ylim(-1.5,3.6)
    return (f,(4.2,2.6))
CIZ["P19"]=_p19()
q("onculu","görselli","orta",
"Bir ders kitabında X ve Y elementleri arasındaki bir tepkime, tepkimeden önce ve sonra kaptaki taneciklerle modellenmiştir.\n\nI. Tepkimeden önceki maddeler elementtir.\nII. Tepkimeden sonra kapta bir bileşik vardır.\nIII. Tepkimede toplam atom sayısı azalmıştır.\n\n**Modele göre yukarıdaki ifadelerden hangileri doğrudur?**",
ONC,["II de doğrudur; sonraki kutudaki her molekülde bir X ve bir Y atomu bağlıdır.",None,
 "III yanlıştır; iki kutuda da 6 X ve 6 Y atomu vardır.","I doğrudur; önceki moleküller tek tür atomdan oluşur. III ise yanlıştır."],
"Önceki kutuda X2 ve Y2 molekülleri vardır; her molekül tek tür atomdan oluştuğu için bu maddeler elementtir (I doğru). Sonraki kutuda her molekül bir X ve bir Y atomundan oluşur; farklı atomların bağlanmasıyla oluşan bu madde bir bileşiktir (II doğru). İki kutuda da 6 X ve 6 Y atomu vardır; atom sayısı korunmuştur (III yanlış).","P19",sira=True,dogru="I ve II")
# 29
CIZ["P20"]=cift_cubuk(["1. deney","2. deney","3. deney"],[150,80,60],[150,76,63],"Tepkimeden önce","Tepkimeden sonra","Tartıda okunan (g)")
q("dy","grafikli","zor",
"Bir fen öğretmeni üç deneyde tepkimeden önce ve sonra tartıda okunan kütleleri grafikte gösteriyor. Deneylerden biri ağzı kapalı kapta, ikisi ağzı açık kapta yapılmıştır.\n• 1. deney ağzı kapalı kapta yapılmış olabilir.\n• 2. deneyde tepkime sırasında kaptan 4 g gaz çıkmıştır.\n• 3. deneyde kaptaki maddelerle havadan gelen bir gaz tepkimeye girmiş olabilir.\n• 3. deneyde kütlenin korunumu yasası geçerli değildir.\n\n**İfadelerin sırasıyla doğru (D) ya da yanlış (Y) olarak değerlendirilmesi hangisidir?**",
["D, D, D, Y","D, D, Y, Y","D, Y, D, Y","D, D, D, D"],
[None,"3. deneyde kütle 60 g'dan 63 g'a çıkmıştır; bu artış havadan kaba gaz katıldığını gösterir.",
 "2. deneyde kütle 80 g'dan 76 g'a inmiştir; 4 g gaz çıkmıştır.",
 "Kütle her tepkimede korunur; 3. deneydeki artış havadan gelen gazın da tartılmasından kaynaklanır."],
"1. deneyde değer değişmemiştir (150 g); kapalı kapta yapılmış olabilir (D). 2. deneyde değer 4 g azalmıştır; açık kaptan 4 g gaz çıkmıştır (D). 3. deneyde değer 3 g artmıştır; çelik yünü yanmasındaki gibi havadan bir gaz kaptaki maddeyle birleşmiş olabilir (D). Kütlenin korunumu her tepkimede geçerlidir; 3. deneyde havadan gelen gaz da hesaba katılırsa toplam kütle korunur (Y).","P20",sira=True,dogru="D, D, D, Y")
# 30
GEM["P21"]=("""Two panels side by side, school laboratory, side view, same scale. Panel 1: a digital kitchen scale with a blank dark display; on it a glass conical flask containing clear liquid and a small paper cup of white powder next to the flask on the same scale. Panel 2: the same scale with blank display; the white powder has been poured into the flask, the liquid is foaming strongly with bubbles rising and escaping from the open mouth of the flask; the empty paper cup still on the scale. No people, no text, no numbers on the display.""",["1 · Önce: 185,0 g","2 · Sonra: 181,8 g"])
q("deney_yorumlama","görselli","orta",
"Defne, tartının üzerindeki ağzı açık erlende bulunan sirkeye, yine tartıdaki kâğıt bardaktan karbonatı döküyor. Fotoğrafların altında tartıda okunan değerler yazılıdır.\n\n**Defne'nin ölçümlerine göre aşağıdakilerden hangisi doğrudur?**",
["Tepkimede oluşan gazın kütlesi en az 3,2 g'dır.","Tepkimede 3,2 g madde yok olmuştur.",
 "Tepkimeye girenlerin kütlesi ürünlerinkinden 3,2 g azdır.","Karbonatın kütlesi 3,2 g'dır."],
[None,"Madde yok olmaz; azalan 3,2 g, havaya karışan gazın kütlesidir.",
 "Girenlerin toplam kütlesi ürünlerinkine eşittir; fark yalnızca kaçan gazdır.",
 "Ölçümler karbonatın kütlesi hakkında bilgi vermez; 3,2 g yalnızca kaptan çıkan gazın kütlesidir."],
"Tartı önce 185,0 g, sonra 181,8 g göstermiştir; 3,2 g azalma vardır. Kap açık olduğu için tepkimede oluşan karbondioksitin kaptan çıkan kısmı tartılmamıştır. Gazın bir kısmı sıvıda kalmış olabileceği için oluşan toplam gaz en az 3,2 g'dır. Girenlerin ve ürünlerin toplam kütlesi yine eşittir.","P21")
# 31
q("neden_sonuc","bağlam","kolay",
"Bir belediyenin hidrojenle çalışan otobüslerinde egzozdan duman yerine su damladığını gören yolcular şaşırıyor. Şoför, depodaki hidrojenin araç çalışırken havadan alınan oksijenle tepkimeye girdiğini anlatıyor.\n\n**Egzozdan su çıkmasının nedeni hangisidir?**",
["Hidrojen ve oksijen atomlarının bağlanıp su moleküllerini oluşturması",
 "Depodaki hidrojenin soğuyarak sıvı suya dönüşmesi",
 "Hidrojen ve oksijen gazlarının egzozda birbirine karışması",
 "Hidrojen atomlarının oksijen atomlarına dönüşmesi"],
[None,"Yeni madde oluşumunu hâl değişimi sanmıştır; soğuyup sıvılaşan hidrojen yine hidrojendir.",
 "Karışımı bileşik sanmıştır; karışan gazlar tepkimeye girmezse su oluşmaz.",
 "Atom türünün değiştiğini düşünmüştür; tepkimede atomların türü korunur."],
"Kimyasal tepkimede atomlar arasındaki bazı bağlar kopar ve yeni bağlar kurulur. Araçta hidrojen ile oksijen moleküllerinin atomları ayrılıp birbirine bağlanır ve su molekülleri oluşur. Su, özellikleri iki gazdan da farklı bir bileşiktir; bu yüzden egzozdan su damlar.",kurgu="KG17")
# 32
CIZ["P22"]=cubuk(["Mg şerit","Beyaz toz"],[2.4,4.0],"Kütle (g)",renk="#90a4ae",ylim=(0,4.6))
q("veri_yorumlama","grafikli","kolay",
"Bir öğrenci 2,4 g magnezyum şeridi kapalı bir kapta oksijenle tamamen tepkimeye sokuyor ve oluşan beyaz tozu tartıyor. Sonuçları grafikte gösteriyor.\n\n**Grafiğe göre magnezyumla tepkimeye giren oksijenin kütlesi kaç gramdır?**",
["1,6","2,4","4,0","6,4"],
[None,"2,4 g magnezyumun kütlesidir.",
 "4,0 g ürünün kütlesidir; oksijenin kütlesi ürün ile magnezyum arasındaki farktır.",
 "Kütleler toplanmıştır; ürünün kütlesi zaten magnezyum ve oksijenin toplamıdır."],
"Grafikte magnezyum 2,4 g, oluşan beyaz toz 4,0 g'dır. Kütlenin korunumuna göre magnezyum + oksijen = beyaz toz olduğundan oksijen 4,0 − 2,4 = 1,6 g'dır. Beyaz tozun magnezyumdan ağır olması, havadaki oksijen atomlarının magnezyumla birleşip bileşiğe katılmasından kaynaklanır.","P22",sira=True,dogru="1,6")
# 33
q("gorus_degerlendirme","bağlam","zor",
"Demir bir çivinin paslandıktan sonra daha ağır geldiğini fark eden üç arkadaş tartışıyor.\nRüzgar: \"Paslanmada demir atomlarının sayısı artmıştır; bu yüzden çivi ağırlaşmıştır.\"\nNil: \"Demir, havadaki oksijen ve nemle birleşip pası oluşturmuştur; artan kütle bu maddelerden gelir.\"\nArda: \"Paslanma bir kimyasal tepkimedir ve bu tepkimede de kütle korunur.\"\n\n**Hangi arkadaşların görüşü bilimsel olarak doğrudur?**",
["Nil ve Arda","Yalnız Rüzgar","Rüzgar ve Arda","Yalnız Nil"],
[None,"Tepkimede atom sayısı değişmez; artış, dışarıdan gelen oksijen ve su taneciklerinden kaynaklanır.",
 "Arda doğru söyler ama Rüzgar'ın atom sayısının arttığı görüşü yanlıştır.",
 "Arda da doğrudur; paslanmada demir ile oksijen ve suyun toplam kütlesi, pasın kütlesine eşittir."],
"Paslanmada demir, havadaki oksijen ve nemle tepkimeye girerek pas adı verilen yeni bir madde oluşturur (Nil). Çivinin ağırlaşması, dışarıdan gelen bu maddelerin atomlarının pasa katılmasındandır; atom sayısı artmamıştır. Tepkimeye giren demir, oksijen ve suyun toplam kütlesi pasın kütlesine eşittir; yani kütle korunur (Arda).")
# 34
q("deney_tasarimi","öncüllü","zor",
"Mira, \"Ağzı kapalı kapta gerçekleşen tepkimede toplam kütle değişmez.\" hipotezini sirke ve karbonatla sınayacaktır. Planına şu maddeleri yazıyor:\n\nI. Sirke ve karbonatı birbirine değmeyecek biçimde aynı kapalı düzeneğe koyup tepkimeden önce tartmak\nII. Tepkime bitince düzeneği açmadan yeniden tartmak\nIII. Tepkime bitince balonu çıkarıp düzeneği öyle tartmak\n\n**Mira'nın hipotezini sınamak için planındaki maddelerden hangileri uygulanmalıdır?**",
["I ve II","Yalnız I","I ve III","I, II ve III"],
[None,"Yalnız önceki ölçüm, değişim olup olmadığını göstermez; tepkimeden sonra da tartmak gerekir.",
 "Balon çıkarılırsa oluşan gaz kaçar ve kütle azalır; kapalı düzenek bozulur.",
 "III düzeneği açar; II ile çelişir ve hipotezin sınanmasını bozar."],
"Hipotezi sınamak için aynı kapalı düzenek tepkimeden önce (I) ve sonra, hiçbir madde girip çıkmadan (II) tartılmalıdır; iki değer karşılaştırılır. Balonu çıkarıp tartmak (III) oluşan gazın kaçmasına izin verir; sistem artık kapalı olmadığı için okunan değer azalır ve hipotez yanlış sınanmış olur.",sira=True,dogru="I ve II")
# 35
q("model_benzetme","bağlam","kolay",
"Kantinde soğuk sandviç hazırlayan Selma Öğretmen, bileşik oluşumunu şöyle anlatıyor: \"İki dilim ekmek ile bir dilim peynir bir araya gelip bir sandviç oluşturur; atomlar da böyle bir araya gelip bileşik oluşturur.\" Bir öğrenci, benzetmenin bir yönüyle yetersiz kaldığını fark ediyor.\n\n**Benzetmeyi yetersiz kılan durum hangisidir?**",
["Ekmek ve peynirin sandviçte kendi özelliklerini koruması",
 "Ekmek ve peynirin belirli sayıda kullanılması",
 "Sandviçin kütlesinin dilimlerin toplamına eşit olması",
 "Sandviç yapılırken hiçbir dilimin yok olmaması"],
[None,"Benzeyen bir yönü seçmiştir; bir molekülde de atomlar belirli sayıda bulunur.",
 "Kütlenin korunmasını fark saymıştır; tepkimede de girenler ile ürünün kütlesi eşittir.",
 "Atomların korunmasına karşılık gelen yönü yetersizlik sanmıştır."],
"Bir benzetmenin sınırı, anlatılan olaya uymayan yönüdür. Bileşik oluşurken elementler tepkimeye girer ve bileşik onlardan farklı özellikler taşır; sandviçte ise ekmek yine ekmek, peynir yine peynirdir. Belirli sayıda birleşme, parçaların yok olmaması ve toplam kütlenin eşitliği tepkimeye uyan yönlerdir.",kurgu="KG12")
# 36
CIZ["P71"]=tablo(["Adım","Hesaplanan","Kerem'in işlemi"],[["1","Girenlerin toplam kütlesi","12 + 40 = 52 g"],["2","Kapta artan oksijen","8 g"],["3","Tepkimeye giren oksijen","40 + 8 = 48 g"],["4","Oluşan karbondioksit","12 + 48 = 60 g"]],gen=(5.2,2.1))
q("hata_bulma","tablolu","orta",
"Kerem, boş ve ağzı kapalı bir kaba 12 g karbon ile 40 g oksijen konulan bir deneyin sonucunu hesaplıyor. Karbonun tamamı harcanıyor, 8 g oksijen ise artıyor. Kerem'in bulduğu karbondioksit kütlesi, kaba konan maddelerin toplamından büyük çıkıyor.\n\n**Kerem'in ilk hatası ve karbondioksitin doğru kütlesi hangi seçenekte verilmiştir?**",
["3. adım; 44 g","4. adım; 52 g","1. adım; 28 g","3. adım; 32 g"],
[None,"4. adım kendi içinde doğrudur; ayrıca artan 8 g oksijen de ürüne eklenmiştir.",
 "1. adımdaki toplam doğrudur; kaba gerçekten 52 g madde konmuştur.",
 "Hatalı adımı bulmuş ama yalnız harcanan oksijeni ürünün kütlesi saymıştır."],
"Artan oksijen, tepkimeye girmeyen oksijendir; bu yüzden toplamdan çıkarılmalıdır: 40 − 8 = 32 g. Kerem 3. adımda 8 g'ı eklemiştir, 4. adımdaki sonuç da bu yüzden büyük çıkmıştır. Karbondioksitin kütlesi 12 + 32 = 44 g'dır; artan oksijenle birlikte kapta yine 52 g madde bulunur.","P71",kurgu="KG4",islev="Öğrenci hesaplama adımlarındaki işlem bilgisini yalnız görselden alır.")
# 37
q("varsayim","bağlam","zor",
"Bir öğrenci, ağzı balonla kapatılmış bir erlende sirke ile karbonatı tepkimeye sokuyor; tartıda okunan değer değişmiyor. Ardından balonu çıkarmadan iğneyle küçük bir delik açıyor.\n\n**Balon delindikten sonra tartıda okunan değer için ne söylenebilirdi?**",
["Balondaki gaz dışarı çıkacağı için okunan değer azalırdı.",
 "Kütle her zaman korunduğu için okunan değer değişmezdi.",
 "Dışarıdan hava gireceği için okunan değer artardı.",
 "Tepkime yeniden başlayacağı için okunan değer artardı."],
[None,"Kütle korunur ama tartı yalnızca düzenekte kalan maddeleri ölçer; dışarı çıkan gaz tartılmaz.",
 "Balondaki gaz basınçlı olduğu için dışarı çıkar; içeri hava girmesi beklenmez.",
 "Tepkime çoktan bitmiştir; deliğin açılması yeni bir tepkime başlatmaz."],
"Kapalı düzenekte oluşan karbondioksit balonda tutulduğu için okunan değer değişmemiştir. Balon delinince bu gaz düzenekten havaya çıkar ve artık tartılmaz; okunan değer, çıkan gazın kütlesi kadar azalır. Bu durum kütlenin yok olduğunu değil, ölçülen sistemin açık hâle geldiğini gösterir.")
# 38
q("onculu","öncüllü","zor",
"Bir ders kitabında suyun oluşumu ve elektrikle ayrışması karşılaştırılıyor.\n\nI. İki olayda da atomlar arasındaki bazı bağlar kopar, yeni bağlar oluşur.\nII. Suyun oluşumunda bir bileşik oluşur, ayrışmasında bir bileşik elementlerine ayrılır.\nIII. Ayrışma fiziksel, oluşum kimyasal bir değişimdir.\n\n**Kitaptaki ifadelerden hangileri doğrudur?**",
ONC,["II de doğrudur; oluşumda su bileşiği oluşur, ayrışmada su hidrojen ve oksijene ayrılır.",None,
 "III yanlıştır; ayrışmada da yeni maddeler oluşur, iki olay da kimyasaldır.","I doğrudur; iki olayda da bağlar kopar ve oluşur. III ise yanlıştır."],
"Suyun oluşumunda hidrojen ve oksijen moleküllerindeki bağlar kopar, su moleküllerindeki bağlar oluşur; ayrışmada ise su moleküllerindeki bağlar kopar, hidrojen ve oksijen molekülleri oluşur (I doğru). Oluşumda bir bileşik ortaya çıkar, ayrışmada bir bileşik elementlerine ayrılır (II doğru). İki olayda da yeni maddeler oluştuğu için ikisi de kimyasal değişimdir (III yanlış).",sira=True,dogru="I ve II")
# 39
q("dy","bağlam","orta",
"Bir gübre fabrikasında kapalı bir kaba 28 g azot ile 6 g hidrojen konuyor. Bu iki gaz kokusuzdur. Tepkime başlatıldığında gazların tamamı harcanıyor ve keskin kokulu amonyak oluşuyor.\n• Tepkime başlamadan önce kapta azot ve hidrojenin karışımı vardır.\n• Amonyağın keskin kokusu, içindeki hidrojenden gelir.\n• Tepkime bittiğinde kapta 34 g amonyak bulunur.\n• Azot ve hidrojen atomlarının sayısı tepkimede değişmez.\n\n**Cümleler doğru (D) ya da yanlış (Y) olarak işaretlenirse hangi sıra elde edilir?**",
["D, D, Y, D","D, Y, D, D","Y, Y, D, D","D, Y, D, Y"],
["Bileşiğin elementlerinin özelliğini taşıdığını sanmış, kapalı kaptaki kütleyi de korunmamış saymıştır.",None,
 "İki gazın yalnızca bir arada bulunmasını bileşik oluşumu saymıştır.",
 "Yeni madde oluşmasını atom sayısının değişmesiyle karıştırmıştır."],
"Tepkime başlamadan önce iki gaz yalnızca bir aradadır; bu bir karışımdır (D). Hidrojen kokusuzdur; keskin koku, yeni oluşan bileşiğin kendi özelliğidir (Y). Kap kapalı olduğu için 28 + 6 = 34 g amonyak oluşur (D). Tepkimede atomlar yeniden düzenlenir, sayıları değişmez (D).",kurgu="KG15",sira=True,dogru="D, Y, D, D")
# 40
def _p72(ax):
    ax.plot([0,2,4,6,8,10],[40,30,20,10,0,0],"-o",c="#1565c0",label="K kabı"); ax.plot([0,2,4,6,8,10],[40,30,20,10,10,10],"--s",c="#e65100",label="L kabı")
    ax.set_xlabel("Zaman (dk)"); ax.set_ylabel("Kalan girenlerin kütlesi (g)"); ax.set_xticks(range(0,11,2)); ax.set_ylim(-1,44); ax.grid(alpha=.3)
    ax.legend(fontsize=9,loc="lower center",bbox_to_anchor=(.5,1.0),ncol=2,frameon=False); ax.spines[["top","right"]].set_visible(False)
CIZ["P72"]=(_p72,(5,3))
q("karsilastirma","grafikli","zor",
"Bir ilaç fabrikasında ağzı kapalı iki kapta aynı tepkime başlatılıyor. Kaplara başta yalnız girenler konmuştur ve teknisyen, kaplarda henüz tepkimeye girmemiş maddelerin toplam kütlesini 10 dakika boyunca kaydetmiştir.\n\n**Kayıtlara göre 10. dakikada kapların durumu için ne söylenebilir?**",
["K'de 40 g, L'de 30 g ürün vardır; iki kaptaki toplam madde kütlesi eşittir.",
 "K'de hiç madde kalmamıştır; L'de toplam 10 g madde bulunmaktadır.",
 "K'de 40 g, L'de 30 g ürün vardır; L'deki toplam madde kütlesi daha azdır.",
 "İki kapta da 40 g ürün vardır; tepkime L'de daha erken bitmiştir."],
[None,"Kalan girenlerin kütlesini kaptaki bütün maddenin kütlesi sanmış, ürünü hesaba katmamıştır.",
 "Ürünleri doğru bulmuş ama L'de kalan 10 g gireni toplamda unutmuştur.",
 "L'de tepkimenin 6. dakikada durmasını tüm girenlerin harcanması saymıştır."],
"Kaplar kapalı olduğu için harcanan girenlerin kütlesi kadar ürün oluşur. K'de girenler 40 g'dan 0'a inmiştir, 40 g ürün oluşmuştur. L'de 10 g giren kalmış, 40 − 10 = 30 g ürün oluşmuştur. Toplam madde K'de 0 + 40, L'de 10 + 30 g'dır; ikisi de 40 g'dır.","P72",kurgu="KG7",islev="Öğrenci girenlerin kalan kütlesinin zamanla değişimi bilgisini yalnız görselden alır.")
# 41
CIZ["P25"]=agac(["Bileşikler fiziksel yolla elementlerine ayrılır.","Su ayrışınca hidrojen ve oksijen oluşur.","Tepkimede atomların türü korunur.",
  "Demir sülfürden demir mıknatısla ayrılır.","Açık kapta gaz çıkarsa tartı değeri azalır.","Bileşikler tek tür atomdan oluşur.","Tepkimede kütle korunur."])
q("agac","görselli","zor",
"İrem, tanılayıcı dallanmış ağaç etkinliğinde ilk kutudan başlayıp okları izliyor ve 2 numaralı çıkışa ulaşıyor. Öğretmeni, İrem'in yalnızca bir ifadeyi yanlış değerlendirdiğini söylüyor.\n\n**İrem'in yanlış değerlendirdiği ifade hangisidir?**",
["Bileşikler fiziksel yolla elementlerine ayrılır.","Su ayrışınca hidrojen ve oksijen oluşur.",
 "Tepkimede atomların türü korunur.","Demir sülfürden demir mıknatısla ayrılır."],
[None,"İrem bu ifadeyi D saymıştır; su ayrışınca gerçekten hidrojen ve oksijen oluştuğu için değerlendirme doğrudur.",
 "Bu ifade 2 numaralı çıkışa giden yolda değildir; İrem ilk kutuda D'yi seçtiği için bu kutuya uğramamıştır.",
 "İrem bu ifadeyi Y saymıştır; demir sülfürdeki demir mıknatısla ayrılamadığı için değerlendirme doğrudur."],
"2 numaralı çıkışa giden yol: \"Bileşikler fiziksel yolla elementlerine ayrılır.\" (D) → \"Su ayrışınca hidrojen ve oksijen oluşur.\" (D) → \"Demir sülfürden demir mıknatısla ayrılır.\" (Y). İkinci ve üçüncü değerlendirmeler doğrudur. İlk ifade ise yanlıştır: bileşikler elementlerine fiziksel yollarla ayrılamaz. İrem bu ifadeyi D saydığı için yolu sapmıştır; doğru değerlendirseydi ağacın alt yarısından ilerleyip 5 numaralı çıkışa varacaktı.","P25")
# 42
q("gorus_degerlendirme","bağlam","kolay",
"Şekerin bileşiminde siyah renkli karbon elementinin bulunduğunu okuyan dört arkadaş, şekerin neden beyaz olduğunu tartışıyor.\n\n**Hangi arkadaşın açıklaması bilime uygundur?**",
["Sena: \"Karbon atomları başka atomlara bağlanıp yeni bir madde oluşturmuştur.\"",
 "Berk: \"Karbon tozu şeker tanelerinin arasındadır; elenirse siyah toz ayrılır.\"",
 "Naz: \"Karbon atomları şeker oluşurken beyaz renkli atomlara dönüşmüştür.\"",
 "Ali: \"Karbon, şeker oluşurken yok olmuştur; şekerde yalnız adı kalmıştır.\""],
[None,"Bileşiği karışım gibi düşünmüştür; bileşiğin elementleri eleyerek ayrılamaz.",
 "Tepkimede atom türünün değiştiğini sanmıştır; karbon atomu karbon olarak kalır.",
 "Atomların yok olabileceğini düşünmüştür; tepkimede atomların sayısı korunur."],
"Şeker bir bileşiktir; karbon atomları hidrojen ve oksijen atomlarına bağlanmıştır. Bileşikler kendilerini oluşturan elementlerin özelliklerini taşımaz, bu yüzden karbonun siyah rengi şekerde görülmez. Karbon atomları yok olmaz, türü değişmez ve eleme gibi fiziksel bir yolla şekerden ayrılmaz.",kurgu="KG15",baglam=False)
# 43
CIZ["P73"]=tablo(["Plan","Birinci kap","İkinci kap"],[["1","8 g kalay, içinde hava var, 10 dakika","8 g kalay, havası boşaltılmış, 10 dakika"],["2","8 g kalay, içinde hava var, 10 dakika","4 g kalay, havası boşaltılmış, 10 dakika"],["3","8 g kalay, içinde hava var, 10 dakika","8 g kalay, içinde hava var, 20 dakika"],["4","8 g kalay, içinde hava var, 10 dakika","8 g demir, havası boşaltılmış, 10 dakika"]],gen=(6,2.6))
q("deney_tasarimi","tablolu","orta",
"Lehimcilik kursunda Elif, ısıtılan kalay tozunun ağırlaştığını fark ediyor. \"Kütle artışının nedeni kalayın havadaki bir maddeyle birleşmesidir.\" diye düşünüyor ve bunu iki kaplı bir deneyle sınamak için dört plan hazırlıyor. Her planda ısıtmadan sonra yalnız kaplardaki tozlar tartılacaktır.\n\n**Elif'in düşüncesini adil biçimde sınayan plan hangisidir?**",
["1. plan","2. plan","3. plan","4. plan"],
[None,"Havanın yanında kalay miktarını da değiştirmiştir; farkın hangisinden geldiği anlaşılmaz.",
 "Isıtma süresini değiştirmiştir; iki kapta da hava olduğundan havanın etkisi sınanmaz.",
 "Havanın yanında metalin türünü de değiştirmiştir; sonuçlar karşılaştırılamaz."],
"Sınanan etken havanın bulunup bulunmamasıdır; adil bir deneyde yalnız bu değiştirilir. 1. planda kalay miktarı ve ısıtma süresi aynıdır, yalnız ikinci kabın havası boşaltılmıştır. Havalı kaptaki toz ağırlaşır, havasız kaptaki aynı kalırsa artışın havadaki maddeyle birleşmeden geldiği anlaşılır.","P73",kurgu="KG11",islev="Öğrenci planlardaki madde, hava ve süre bilgisini yalnız görselden alır.")
# 44
CIZ["P27"]=tablo(["Kap","Ağzı","Tepkime","Tartıda gözlenen"],
   [["A","tıpalı","sirke + karbonat","değişmedi"],["B","açık","sirke + karbonat","azaldı"],["C","açık","çelik yünü yanması","arttı"],["D","tıpalı","mumun yanması","değişmedi"]],gen=(5.6,2.0))
q("karar","tablolu","zor",
"Bir müze, ziyaretçilere kütlenin korunumunu tek bir deneyle anlatmak istiyor. Müzenin eğitim görevlisi önceden denediği dört düzeneğin sonuçlarını tabloya yazıyor ve ziyaretçilerin \"madde kayboldu\" ya da \"madde arttı\" yanılgısına düşmemesini istiyor.\n\n**Görevlinin seçmesi gereken düzenek ve gerekçesi hangisidir?**",
["A; kap kapalı olduğundan madde girip çıkmaz ve okunan değer değişmez.",
 "B; okunan değerin azalması tepkimenin gerçekleştiğini en iyi gösterir.",
 "C; okunan değerin artması kütlenin korunduğunu kanıtlar.",
 "B ve C; okunan değerlerin değişmesi kütlenin korunduğunu gösterir."],
[None,"Açık kapta gaz kaçar; değerin azalması \"madde kayboldu\" yanılgısına yol açabilir.",
 "Değerin artması havadan oksijen alındığını gösterir; ziyaretçi \"madde arttı\" diye yanılabilir.",
 "Bu düzeneklerde okunan değer değişir; korunum doğrudan görülmez."],
"Kütlenin korunumunu yanılgıya yer bırakmadan göstermek için kaba madde girmemeli ve kaptan madde çıkmamalıdır. Tabloda A ve D tıpalıdır ve okunan değer değişmemiştir; A ayrıca güvenli ve kısa süreli bir tepkimedir. B'de gaz kaçtığı için değer azalmış, C'de havadan oksijen girdiği için artmıştır; bu düzenekler ziyaretçileri yanıltabilir.","P27")
# 45
q("karar","uzun şıklı","kolay",
"Okul dergisinin fen köşesini hazırlayan Mina, \"İki element birleşti, bambaşka bir madde doğdu!\" başlığının altına koyacağı deney notunu seçecektir. Elindeki dört not birer cümledir.\n\n**Başlığa uygun deney notu hangisidir?**",
["Kızgın bakır tel klor gazına sokulunca sarı-kahverengi bir toz oluştu.",
 "Demir ve bakır tozları karıştırıldı, mıknatıs yalnız demiri çekti.",
 "Altın eritilip kalıba döküldü, parlak sarı bir külçe elde edildi.",
 "Deniz suyu ısıtıldı, kabın dibinde beyaz tuz taneleri kaldı."],
[None,"İki elementin yan yana gelmesini yeterli saymıştır; demir özelliğini koruduğu için bu bir karışımdır.",
 "Biçim ve hâl değişimini yeni madde sanmıştır; külçe yine altındır.",
 "Ortaya katı çıkmasını yeni madde saymıştır; tuz deniz suyunda zaten çözünmüş hâldedir."],
"Başlık iki koşul ister: iki element tepkimeye girmeli ve onlardan farklı bir madde oluşmalıdır. Bakır kızıl renkli bir metal, klor sarı-yeşil bir gazdır; birleşince ikisine de benzemeyen katı bir bileşik oluşur. Demir ile bakır tozları yalnızca karışmıştır; altının erimesi ve suyun buharlaşması ise fiziksel değişimdir.",kurgu="KG18")
# 46
GEM["P28"]=("""Two panels side by side, straight side view, same scale. Panel 1: a balloon-shaped glass container filled with a pale yellow-green gas next to a small dish holding a shiny soft silver-grey metal lump being cut with a knife (no hands, knife on stand). Panel 2: a white ceramic salt shaker and a small heap of white cubic salt crystals on a dark plate beside a bowl of salad. No people, no text, no numbers.""",["1 · Klor ve sodyum","2 · Sofra tuzu"])
q("hipotez_sinama","görselli","orta",
"Bir öğrenci, \"Bir bileşik, onu oluşturan elementlerin özelliklerini taşır.\" hipotezini sınamak istiyor. Öğretmeni, zehirli bir gaz olan klor ile suyla şiddetle tepkimeye giren yumuşak bir metal olan sodyumun tepkimesinden sofra tuzunun oluştuğunu anlatıyor ve fotoğrafları gösteriyor.\n\n**Bu bilgiler hipotez için hangi sonucu destekler?**",
["Hipotez çürütülür; sofra tuzu zehirli değildir ve suyla şiddetli tepkime vermez.",
 "Hipotez desteklenir; sofra tuzu da klor gibi gaz hâlindedir.",
 "Hipotez desteklenir; sofra tuzu da sodyum gibi parlak bir metaldir.",
 "Hipotez sınanamaz; çünkü tuz bir bileşik değildir."],
[None,"Fotoğrafta tuz beyaz katı kristallerdir; klor gibi gaz değildir.",
 "Tuz parlak bir metal değil, beyaz kristalli bir katıdır.",
 "Sofra tuzu sodyum ve klorun tepkimesiyle oluşan bir bileşiktir."],
"1. fotoğrafta sarı-yeşil klor gazı ve gümüş renkli yumuşak sodyum, 2. fotoğrafta beyaz tuz kristalleri görülür. Sofra tuzu zehirli değildir, yemeklerde kullanılır ve suda tepkime vermeden çözünür; özellikleri onu oluşturan elementlerden çok farklıdır. Bu durum hipotezi çürütür: bileşikler, elementlerinin özelliklerini taşımaz.","P28")
# 47
q("surec_siralama","bağlam","kolay",
"Bilgisayar dersinde Tuna, hidrojen ile klordan hidrojen klorür oluşumunu anlatan bir animasyon hazırlıyor. Animasyonda dört sahne vardır:\n(K) Hidrojen ve klor molekülleri birbirine çarpıyor.\n(L) Hidrojen klorür molekülleri kapta dolaşıyor.\n(M) Moleküllerdeki bağlar kopuyor, atomlar ayrılıyor.\n(N) Her hidrojen atomu bir klor atomuna bağlanıyor.\nTuna yanlışlıkla animasyonu sondan başa doğru oynatıyor.\n\n**Ekranda sahneler hangi sırayla görülür?**",
["K → M → N → L","L → M → N → K","L → N → M → K","N → L → K → M"],
["Tepkimenin gerçek sırasını bulmuş, animasyonun tersten oynatıldığını unutmuştur.",
 "Sondaki ve baştaki sahneyi doğru koymuş, aradaki iki sahneyi ters çevirmemiştir.",None,
 "Bağ oluşumunu en sona koymuştur; oysa ürün molekülleri ancak bağlar kurulduktan sonra görülür."],
"Tepkimede önce moleküller çarpışır (K), bağlar kopup atomlar ayrılır (M), atomlar yeni bağlarla birleşir (N) ve ürün molekülleri oluşur (L). Gerçek sıra K → M → N → L'dir. Animasyon sondan başa oynatıldığında bu sıra ters çevrilir: L → N → M → K.",kurgu="KG16",sira=True,dogru="L → N → M → K")
# 48
q("olumsuz_kok","uzun şıklı","zor",
"Bir öğretmen, tepkime sonunda tartıda okunan değerin değiştiği deneylerle ilgili açıklamaları değerlendiriyor.\n\n**Aşağıdaki açıklamalardan hangisi bilimsel olarak <u>doğru değildir</u>?**",
["Açık havada çelik yünü yakılınca tartı değeri artar; çünkü tepkimede atom sayısı artar.",
 "Açık kapta sirke ile karbonat tepkimeye girince tartı değeri azalır; çünkü oluşan gaz havaya karışır.",
 "Kapalı kapta mum yakılınca tartı değeri değişmez; çünkü ürünler kaptan çıkamaz.",
 "Açık havada magnezyum yakılıp duman da toplanırsa ürünün kütlesi artar; çünkü havadan oksijen katılır."],
[None,"Açıklama doğrudur; açık kaptan çıkan gaz tartılmaz.",
 "Açıklama doğrudur; kapalı kapta madde girip çıkmaz.",
 "Açıklama doğrudur; magnezyum havadaki oksijenle birleşir."],
"Tepkimelerde atom sayısı hiçbir zaman artmaz; atomlar yalnızca yeniden düzenlenir. Çelik yünü yandığında tartı değerinin artması, demirin havadaki oksijenle birleşmesi ve bu oksijenin de tartılmaya başlanmasından kaynaklanır. Diğer açıklamalar madde girişi ve çıkışını doğru biçimde ilişkilendirir.")
# 49
CIZ["P29"]=tablo(["Tepkime","Giren 1","Giren 2","Ürün(ler)"],
   [["Karbonun yanması","karbon 3 g","oksijen 8 g","karbondioksit 11 g"],["Suyun oluşumu","hidrojen 2 g","oksijen 16 g","su 18 g"],
    ["Demir sülfür oluşumu","demir 14 g","kükürt 8 g","demir sülfür 22 g"],["Magnezyumun yanması","magnezyum 6 g","oksijen 4 g","magnezyum oksit 10 g"]],gen=(6,2.1))
q("veri_yorumlama","tablolu","zor",
"Bir araştırmacı, ağzı kapalı kaplarda girenlerin tamamen harcandığı dört tepkimenin ölçümlerini tabloya yazıyor.\n\n**Tablodaki verilerden aşağıdaki sonuçlardan hangisi çıkarılabilir?**",
["Her tepkimede girenlerin toplam kütlesi ürünlerin toplam kütlesine eşittir.",
 "Her tepkimede ürünün kütlesi girenlerden birinin kütlesine eşittir.",
 "Her tepkimede girenlerin kütleleri birbirine eşittir.",
 "Her tepkimede ürünün kütlesi girenlerin toplam kütlesinden azdır."],
[None,"Örneğin 11 g karbondioksit, ne 3 g karbona ne de 8 g oksijene eşittir.",
 "Giren kütleleri farklıdır: 3 ve 8 g, 2 ve 16 g, 14 ve 8 g, 6 ve 4 g.",
 "Kapalı kapta ürün kütlesi girenlerin toplamından az değil, ona eşittir."],
"Tablodaki her satırda iki girenin kütleleri toplanırsa ürünün kütlesi bulunur: 3 + 8 = 11 g, 2 + 16 = 18 g, 14 + 8 = 22 g, 6 + 4 = 10 g. Ağzı kapalı kaplarda gerçekleşen bu tepkimelerde girenlerin toplam kütlesi ürünlerin toplam kütlesine eşittir; bu, kütlenin korunumunu gösterir.","P29")
# 50
GEM["P30"]=("""Two panels side by side, side view, same scale. Panel 1: a glass laboratory apparatus for electrolysis of water: a glass container of water with two upside-down glass tubes standing in it, each tube over a metal electrode, wires connecting the electrodes to a battery; at this moment no gas in the tubes. Panel 2: the same apparatus after some time: gas bubbles rising from both electrodes, the left tube is filled with gas to about two thirds of its height, the right tube only to one third, the water level in the tubes pushed down accordingly. No people, no text, no numbers.""",["1 · Başlangıç","2 · Bir süre sonra"])
q("neden_sonuc","görselli","zor",
"Bir laboratuvarda suya elektrik akımı veriliyor; iki tüpte farklı gazlar toplanıyor. Bir su molekülünde iki hidrojen ve bir oksijen atomu bulunur; hidrojen ve oksijen gazları iki atomlu moleküllerden oluşur.\n\n**2. fotoğrafta sol tüpte toplanan gazın, sağ tüptekinin yaklaşık iki katı olmasının nedeni nedir?**",
["Su moleküllerinde hidrojen atomu sayısı oksijen atomu sayısının iki katı olduğu için sol tüpte hidrojen toplanmıştır.",
 "Sol tüpteki elektrot daha büyük olduğu için daha çok gaz toplanmıştır.",
 "Su ayrışırken bir miktar oksijen yok olduğu için sağ tüpte daha az gaz toplanmıştır.",
 "Sol tüpte toplanan gaz, suyun buharlaşmasıyla oluşan su buharıdır."],
[None,"Fotoğrafta elektrotlar özdeştir; fark suyun yapısından kaynaklanır.",
 "Tepkimede atomlar yok olmaz; oksijen atomları sağ tüpte oksijen molekülü olarak toplanır.",
 "Elektrikle ayrışma kimyasal bir değişimdir; toplanan gazlar hidrojen ve oksijendir, su buharı değildir."],
"Suyun elektrikle ayrışmasında su molekülleri bozulur ve atomları hidrojen ile oksijen moleküllerine düzenlenir. Her su molekülünde iki hidrojen ve bir oksijen atomu bulunduğundan oluşan hidrojen molekülü sayısı oksijen molekülü sayısının iki katıdır. Bu yüzden sol tüpte toplanan hidrojen gazının hacmi, sağ tüpteki oksijeninkinin yaklaşık iki katıdır.","P30")

# ===================== OYSS =====================
def o(tip,z,k,p,g=None):
    d=dict(tip=tip,z=z,k=k,p=p)
    if g: d["g"]=g
    O.append(d)
# O1 — deney tasarlatan
o("deney_tasarimi","orta",
"Kampçı Bora, demir tozu içeren el ısıtıcısının paketi açılınca ısındığını ve birkaç saat sonra ağırlaştığını fark ediyor. \"Demir tozu havadaki oksijenle birleştiği için ısıtıcı ağırlaşıyor.\" düşüncesini sınamak istiyor. Elinde iki özdeş el ısıtıcısı, hava geçirmeyen kilitli bir poşet, hassas bir tartı ve bir saat vardır.",
[("Bora'nın düşüncesini sınayacak iki düzeneği tarif ediniz.","1. düzenek: Paketi açılan ısıtıcı açık havada bırakılır. 2. düzenek: Paketi açılan özdeş ısıtıcı hemen havası çıkarılmış kilitli poşete konur, böylece havayla teması kesilir.",3,
  "İki düzeneği tarif edip poşetin havasının çıkarılması gerektiğini yazmayan cevap 2 puan; yalnız açık havadaki ısıtıcıyı anlatan cevap 1 puan."),
 ("Deneyin adil olması için iki düzenekte aynı tutulması gereken iki etkeni yazınız.","Isıtıcıların özdeş olması (demir tozu miktarı) ve bekleme süresi; ayrıca aynı tartının kullanılması, ortam sıcaklığının aynı olması.",2,
  "Bu etkenlerden yalnız birini yazan cevap 1 puan."),
 ("Düşünce doğruysa iki ısıtıcının kütlesinde beklenen değişimi nedeniyle açıklayınız.","Açık havadaki ısıtıcının kütlesi artar; demir havadaki oksijenle birleşip yeni bir bileşik oluşturur ve oksijen de tartılır. Poşetteki ısıtıcı oksijen alamadığı için kütlesi neredeyse değişmez.",2,
  "İki ısıtıcıdaki değişimi doğru yazıp oksijenin tartıya katılmasını belirtmeyen cevap 1 puan.")])
# O2
CIZ["P32"]=model([("Önce",dag([("X2",4),("Y2",2)],seed=61,g=3),""),("Sonra",dag([("X2Y",4)],seed=62,g=2),"")],ok_=True,gen=(4.2,2.3))
def _p32(c=CIZ["P32"]):
    fn,gen=c
    def f(ax):
        fn(ax)
        for i,(el,ad) in enumerate([("X","X atomu"),("Y","Y atomu")]):
            co,r=AT[el]; ax.add_patch(mp.Circle((.3+i*2.6,-1.15),.17,fc=co,ec="#333")); ax.text(.6+i*2.6,-1.15,ad,va="center",fontsize=9)
        ax.set_ylim(-1.5,3.6)
    return (f,(4.2,2.6))
CIZ["P32"]=_p32()
o("model_benzetme","orta",
"Modelde X ve Y elementleri arasında ağzı kapalı bir kapta gerçekleşen bir tepkime, tepkimeden önce ve sonra kaptaki taneciklerle gösterilmiştir.",
[("Tepkimeye girenler ve ürün element mi, bileşik mi? Modelden gerekçe göstererek yazınız.","Girenler elementtir; her molekül tek tür atomdan (X2, Y2) oluşur. Ürün bileşiktir; her molekülde iki X ve bir Y atomu birbirine bağlıdır.",2,
  "Sınıfları doğru verip gerekçe yazmayan cevap 1 puan."),
 ("Modeldeki X ve Y atomlarını tepkimeden önce ve sonra sayarak karşılaştırınız. Bu karşılaştırmadan hangi sonuca ulaşılır?","Önce 8 X ve 4 Y, sonra da 8 X ve 4 Y atomu vardır. Tepkimede atomların türü ve sayısı korunur; bu yüzden toplam kütle de korunur.",3,
  "Sayıları doğru verip sonucu kütleyle ilişkilendirmeyen cevap 2 puan; yalnız sayıları doğru veren ya da yalnız sonucu yazan cevap 1 puan."),
 ("Kaptaki maddelerin tepkimeden önceki kütlesi 36 g olduğuna göre tepkimeden sonraki kütleyi gerekçesiyle yazınız.","36 g; kap kapalıdır, madde girip çıkmaz ve atomlar korunur.",2,
  "36 g sonucunu gerekçesiz veren cevap 1 puan.")],"P32")
# O3
CIZ["P33"]=tarti([dict(kap="beher",toz=True,okuma="96,0 g",et="Önce"),dict(kap="beher",kopuk=True,okuma="93,8 g",et="Sonra")],gen=(4.6,2.8))
o("hata_bulma","orta",
"Bir öğrenci, ağzı açık beherdeki sirkeye yanındaki karbonatı ekleyip tepkimeden önce ve sonra tartıda okunan değerleri not ediyor. Ardından \"Kimyasal tepkimelerde kütle korunmaz.\" diye yazıyor.",
[("Tepkime sırasında kaptan çıkan gazın kütlesini hesaplayınız.","96,0 − 93,8 = 2,2 g.",1,
  "Bu madde tam ya da sıfır puanlanır."),
 ("Öğrencinin sonucundaki hatayı açıklayınız.","Kütle korunmuştur; tepkimede oluşan karbondioksit gazı açık beherden havaya karıştığı için tartılmamıştır. Girenlerin toplam kütlesi, sıvıda kalan ürünlerle havaya karışan gazın toplam kütlesine eşittir.",3,
  "Gazın kaçtığını yazıp kütlenin aslında korunduğunu açıkça belirtmeyen cevap 2 puan; yalnız \"gaz çıktı\" diyen cevap 1 puan."),
 ("Aynı deneyin kütlenin korunduğunu gösterecek biçimde nasıl düzenlenmesi gerektiğini açıklayınız.","Tepkimeyi ağzı balonla ya da tıpayla kapatılmış bir kapta yapmalı, karbonatı sirkeye kap kapalıyken katmalı ve düzeneği tepkimeden önce ve sonra tartmalıdır.",3,
  "Kabın kapatılmasını önerip tartma adımlarını yazmayan cevap 2 puan; yalnız \"kapalı kap\" diyen cevap 1 puan.")],"P33")
# O4
CIZ["P34"]=cizgi([0,2,4,6,8],[[250,250,250,250,250],[250,247,245,244,244]],["Ağzı kapalı kap","Ağzı açık kap"],"Zaman (dk)","Tartıda okunan (g)")
_f34,_g34=CIZ["P34"]
def _p34(ax):
    _f34(ax); ax.set_ylim(240,252); ax.legend(fontsize=8,loc="lower left")
CIZ["P34"]=(_p34,_g34)
o("veri_yorumlama","zor",
"Grafikte, aynı miktarda sirke ve karbonatın biri ağzı kapalı, diğeri ağzı açık iki özdeş kapta tepkimeye girmesi sırasında tartıda okunan değerler gösterilmiştir.",
[("Açık kapta tepkime kaçıncı dakikada sona ermiştir? Grafikten gerekçe gösteriniz.","6. dakikada; 6. dakikadan sonra tartıda okunan değer 244 g'da sabit kalmıştır, yani gaz çıkışı durmuştur.",2,
  "Doğru zamanı gerekçesiz veren cevap 1 puan."),
 ("Kapalı kapta tartıda okunan değerin değişmemesinin nedenini açıklayınız.","Kapalı kapta oluşan gaz kaptan çıkamaz; madde girip çıkmadığı için toplam kütle korunur ve tartı aynı değeri gösterir.",2,
  "Gazın çıkamadığını yazıp kütlenin korunmasıyla ilişkilendirmeyen cevap 1 puan."),
 ("Kapalı kapta oluşan gazın kütlesi kaç gramdır? Nasıl bulduğunuzu açıklayınız.","6 g. Aynı tepkime iki kapta aynı miktarda gaz oluşturur; açık kapta okunan değer 250 g'dan 244 g'a inmiştir, yani 6 g gaz oluşup kaçmıştır.",3,
  "6 g bulup iki kabın aynı tepkimeyi içerdiğini belirtmeyen cevap 2 puan; açık kaptaki azalmayı doğru hesaplayıp kapalı kapla ilişkilendirmeyen cevap 1 puan.")],"P34")
# O5
GEM["P35"]=("""Two panels side by side, straight side view, same scale. Panel 1: a shallow white porcelain dish on a tripod over a small blue gas flame, containing a thin layer of shiny reddish-orange copper powder. Panel 2: the same dish after long heating in open air, the powder has turned completely dull black, the flame turned off. No people, no text, no numbers.""",["1 · Isıtmadan önce: 8,0 g","2 · Isıttıktan sonra: 10,0 g"])
o("neden_sonuc","zor",
"Bir öğrenci, açık havada porselen kapta bakır tozunu uzun süre ısıtıyor. Tozun rengi kızıldan siyaha dönüyor. Kabın kütlesi çıkarıldığında tozun kütleleri fotoğrafların altında verilmiştir.",
[("Isıtma sırasında bakır tozunda hangi tür değişim olmuştur? Fotoğraftaki iki gözleme dayanarak açıklayınız.","Kimyasal değişim; tozun rengi kızıldan siyaha dönmüş ve kütlesi 8,0 g'dan 10,0 g'a çıkmıştır. Bakırdan farklı yeni bir madde oluşmuştur.",2,
  "Türü doğru verip yalnız bir gözlemi kullanan cevap 1 puan."),
 ("Tozun kütlesinin artmasını açıklayınız. Bakırla birleşen maddenin kütlesi kaç gramdır?","Bakır, havadaki oksijenle tepkimeye girerek siyah renkli bir bileşik oluşturmuştur; bileşikte bakırın yanında havadan gelen oksijen de vardır. Birleşen oksijen 10,0 − 8,0 = 2,0 g'dır.",3,
  "Oksijenle birleşmeyi açıklayıp kütleyi bulmayan ya da yalnız kütleyi doğru bulan cevap 2 puan; yalnız \"oksijen\" diyen cevap 1 puan."),
 ("Bu deney kütlenin korunumuyla çelişir mi? Açıklayınız.","Çelişmez; tepkimeye giren bakır (8,0 g) ile oksijenin (2,0 g) toplam kütlesi oluşan bileşiğin kütlesine (10,0 g) eşittir. Tartıdaki artış, havadan gelen oksijenin de tartılmasından kaynaklanır.",2,
  "\"Çelişmez\" deyip gerekçe yazmayan cevap 0 puan; gerekçeyi oksijenle ilişkilendirip kütle hesabı yapmayan cevap 1 puan.")],"P35")
# O6
CIZ["P36"]=tablo(["Deney","Kap","Girenler","Ürünler"],
   [["1","kapalı","karbon 6 g + oksijen 16 g","karbondioksit ..... g"],["2","kapalı","hidrojen 4 g + oksijen ..... g","su 36 g"],
    ["3","kapalı","demir 21 g + kükürt 12 g","demir sülfür ..... g"],["4","kapalı","magnezyum 12 g + oksijen 8 g","magnezyum oksit 20 g"]],gen=(6,2.1))
o("veri_yorumlama","kolay",
"Tabloda ağzı kapalı kaplarda girenlerin tamamen harcandığı dört tepkimenin ölçümleri verilmiş, bazı değerler noktalı bırakılmıştır.",
[("1 ve 3. deneylerde oluşan ürünlerin kütlelerini bulunuz.","1. deney: 6 + 16 = 22 g karbondioksit. 3. deney: 21 + 12 = 33 g demir sülfür.",2,
  "Yalnız birini doğru bulan cevap 1 puan."),
 ("2. deneyde tepkimeye giren oksijenin kütlesini bulunuz.","36 − 4 = 32 g.",1,
  "Bu madde tam ya da sıfır puanlanır."),
 ("Bu hesapların dayandığı ilkeyi yazınız ve 4. deneyin verilerinin ilkeyle uyumlu olup olmadığını belirtiniz.","Kütlenin korunumu: kapalı kapta girenlerin toplam kütlesi ürünlerin toplam kütlesine eşittir. 4. deney uyumludur: 12 + 8 = 20 g.",3,
  "Kütlenin korunumunu yazıp 4. deneyi kontrol etmeyen cevap 2 puan; yalnız 4. deneyin uyumlu olduğunu söyleyen cevap 1 puan.")],"P36")
# O7
o("gorus_degerlendirme","orta",
"Sofra tuzu, zehirli bir gaz olan klor ile suyla şiddetli tepkime veren bir metal olan sodyumun tepkimesiyle oluşur. Üç öğrenci tuz hakkında konuşuyor.\nEge: \"Tuz, klor ve sodyumun karışımıdır; bu yüzden azıcık zehirlidir.\"\nYaren: \"Tuz bir bileşiktir; özellikleri klor ve sodyumdan farklıdır.\"\nKaan: \"Tuz, sodyum ve klor atomlarının belirli bir oranda tepkimeyle birleşmesinden oluşur.\"",
[("Görüşü bilimsel olarak doğru olan öğrencileri yazınız.","Yaren ve Kaan.",2,
  "İkisinden yalnız birini doğru seçen cevap 1 puan."),
 ("Ege'nin görüşündeki yanlışı açıklayınız.","Tuz karışım değil bileşiktir; sodyum ve klor tepkimeye girerek yeni bir madde oluşturmuştur. Bileşik, elementlerinin zehirlilik gibi özelliklerini taşımaz.",3,
  "Tuzun bileşik olduğunu yazıp özelliklerin farklılaştığını belirtmeyen cevap 2 puan; yalnız \"tuz zehirli değildir\" diyen cevap 1 puan."),
 ("Karışım ile bileşiği ayırt eden bir özellik yazınız.","Karışımın bileşenleri fiziksel yollarla ayrılabilir ve özelliklerini korur; bileşik ise tepkimeyle oluşur, bileşenleri fiziksel yollarla ayrılamaz.",2,
  "Geçerli bir ayırt edici özelliği yazıp açıklamayan cevap 1 puan.")])
# O8
CIZ["P37"]=model([("Girenler",[("H2",.8,2.2,0),("H2",2.2,2.2,0),("O2",1.5,1.0,0)],""),("Ürünler",[("H2O",.8,2.0,0),("H2O",2.2,2.0,0),("H2O",1.5,.8,0)],"")],ok_=True,lejant=LJ[:2],gen=(4.2,2.5))
o("hata_bulma","orta",
"Bir öğrenci, hidrojen ve oksijenden su oluşumunu modelle çizmiştir. Öğretmeni modelde bir hata olduğunu söylüyor.",
[("Girenler ve ürünler kutusundaki hidrojen ve oksijen atomlarını sayınız.","Girenler: 4 hidrojen, 2 oksijen. Ürünler: 6 hidrojen, 3 oksijen.",2,
  "Kutulardan yalnız birindeki sayıları doğru veren cevap 1 puan."),
 ("Modeldeki hatayı açıklayınız.","Ürünlerde girenlerden daha fazla atom vardır; oysa kimyasal tepkimede atomlar yoktan var olmaz, türü ve sayısı korunur.",2,
  "Atom sayısının farklı olduğunu yazıp korunum ilkesini belirtmeyen cevap 1 puan."),
 ("Girenleri değiştirmeden modeli düzeltmek için ürünler kutusunda yapılması gereken değişikliği yazınız.","Ürünler kutusundaki su moleküllerinden biri silinmeli; ürünlerde 2 su molekülü (4 hidrojen, 2 oksijen atomu) bulunmalıdır.",3,
  "Bir su molekülünün silinmesi gerektiğini yazıp atom sayılarıyla doğrulamayan cevap 2 puan; \"ürünler azaltılmalı\" gibi belirsiz cevap 1 puan.")],"P37")
# O9 — deney tasarlatan
o("deney_tasarimi","zor",
"Bir öğrenci, demir tozu ve kükürt tozu kullanarak \"Bileşiklerin özellikleri, onları oluşturan elementlerin özelliklerinden farklıdır.\" bilgisini sınıfa göstermek istiyor. Elinde mıknatıs, deney tüpü, ispirto ocağı ve maşa vardır.",
[("Deneyin adımlarını sırasıyla yazınız.","1) Demir ve kükürt tozlarını tartıp karıştırmak. 2) Karışımın bir bölümüne mıknatıs yaklaştırıp demirin çekildiğini göstermek. 3) Karışımın kalan bölümünü deney tüpünde ısıtmak. 4) Soğuyan siyah katıya mıknatıs yaklaştırıp çekilmediğini göstermek.",3,
  "Isıtmadan önce ve sonra mıknatıs testini içeren ama karışımın hazırlanmasını yazmayan cevap 2 puan; yalnız ısıtma adımını yazan cevap 1 puan."),
 ("Isıtmadan önceki mıknatıs testinin deneydeki görevini açıklayınız.","Karışımda demirin özelliğini (mıknatısa çekilme) koruduğunu gösterir; sonraki sonuçla karşılaştırma yapılmasını sağlar.",2,
  "Karşılaştırma amacını belirtmeden yalnız \"demir çekilir\" diyen cevap 1 puan."),
 ("Beklenen sonucu ve bunun neyi gösterdiğini yazınız. Deneyde alınması gereken bir güvenlik önlemi ekleyiniz.","Isıtmadan sonra oluşan siyah katı mıknatısa çekilmez; demir kükürtle tepkimeye girip özellikleri farklı bir bileşik oluşturmuştur. Güvenlik: deney havalandırılan ortamda, koruyucu gözlükle ve tüp maşayla tutularak yapılmalıdır.",2,
  "Sonucu doğru yazıp güvenlik önlemi eklemeyen ya da yalnız güvenlik önlemi yazan cevap 1 puan.")])
# O10
GEM["P38"]=("""Two panels side by side, straight side view, same scale. Each shows an identical simple equal-arm balance (beam balance) on a stand. Panel 1: on the left pan a fluffy grey ball of steel wool, on the right pan a small brass weight; the beam is perfectly horizontal (balanced). Panel 2: the steel wool on the left pan has been burnt in open air and is now dark brown-black and slightly shrunken; the same brass weight on the right pan; the beam is clearly tilted with the LEFT pan lower. No people, no text, no numbers.""",["1 · Yakmadan önce","2 · Yaktıktan sonra"])
o("deney_yorumlama","orta",
"Eşit kollu bir terazinin sol kefesine çelik yünü, sağ kefesine bir ağırlık konuyor ve terazi dengeleniyor. Ardından çelik yünü kefede açık havada yakılıyor.",
[("2. fotoğrafta terazinin sola yatmasının neyi gösterdiğini yazınız.","Yanma sonunda sol kefedeki maddenin kütlesi artmıştır.",1,
  "Bu madde tam ya da sıfır puanlanır."),
 ("Çelik yünündeki kütle artışının nedenini açıklayınız.","Çelik yünündeki demir havadaki oksijenle tepkimeye girerek yeni bir bileşik oluşturmuştur; havadan gelen oksijen atomları da kefedeki maddeye katıldığı için kütle artmıştır.",3,
  "Oksijenle birleşmeyi yazıp yeni bileşik oluştuğunu belirtmeyen cevap 2 puan; yalnız \"oksijen eklendi\" diyen cevap 1 puan."),
 ("Aynı deney, çelik yünü içinde yeterli hava bulunan ağzı kapalı bir cam kapta yakılıp kap kefeye konarak yapılsaydı terazinin nasıl davranacağını nedeniyle açıklayınız.","Terazi dengede kalırdı; demirle birleşen oksijen kabın içindeki havadan gelir ve başlangıçta da tartılmıştır. Kaba madde girip çıkmadığı için toplam kütle değişmez.",3,
  "\"Dengede kalırdı\" deyip gerekçede yalnız \"kap kapalı\" diyen cevap 2 puan; gerekçesiz doğru cevap 1 puan.")],"P38")
# O11
CIZ["P39"]=model([("Önce",[("Mg",.8,2.2,0),("Mg",2.2,2.2,0),("O2",1.5,.9,0)],""),("Sonra",[("MgO",1.5,2.0,0),("MgO",1.5,1.0,0)],"")],ok_=True,gen=(4.2,2.3))
def _p39(c=CIZ["P39"]):
    fn,gen=c
    def f(ax):
        fn(ax)
        for i,(el,ad) in enumerate([("Mg","Magnezyum"),("O","Oksijen")]):
            co,r=AT[el]; ax.add_patch(mp.Circle((.3+i*2.8,-1.15),.17,fc=co,ec="#333")); ax.text(.6+i*2.8,-1.15,ad,va="center",fontsize=9)
        ax.set_ylim(-1.5,3.6)
    return (f,(4.2,2.6))
CIZ["P39"]=_p39()
o("model_benzetme","kolay",
"Modelde magnezyumun oksijenle tepkimesi tanecik düzeyinde gösterilmiştir.",
[("Tepkimeye girenleri ve ürünü yazınız. Ürün element mi bileşik mi?","Girenler: magnezyum ve oksijen. Ürün: magnezyum oksit; farklı element atomlarından oluştuğu için bileşiktir.",2,
  "Girenleri ve ürünü doğru yazıp ürünün sınıfını belirtmeyen cevap 1 puan."),
 ("Tepkimede kopan ve oluşan bağları yazınız.","Oksijen molekülündeki iki oksijen atomu arasındaki bağ kopmuş; magnezyum ve oksijen atomları arasında yeni bağlar oluşmuştur.",2,
  "Kopan ya da oluşan bağlardan yalnız birini doğru yazan cevap 1 puan."),
 ("24 g magnezyum 16 g oksijenle artan madde kalmadan tepkimeye girdiğinde oluşan magnezyum oksidin kütlesini hesaplayınız.","24 + 16 = 40 g.",1,
  "Bu madde tam ya da sıfır puanlanır.")],"P39")
# O12 — deney tasarlatan
GEM["P40"]=("""One panel: materials on a classroom table seen from slightly above: a small digital scale with a blank display, a short white candle on a small metal tray, a tall clear glass jar large enough to cover the candle and tray, a box of matches, and safety goggles. No people, no text, no numbers.""",["Malzemeler"])
o("deney_tasarimi","zor",
"Yanma tepkimesinde de kütlenin korunduğunu göstermek isteyen bir öğrenci, fotoğraftaki malzemeleri kullanacaktır.",
[("Deneyin adımlarını sırasıyla yazınız.","1) Tepsiyi, mumu ve cam kavanozu birlikte tartmak. 2) Mumu yakıp hemen kavanozla tepsinin üzerine kapatmak. 3) Mum sönene kadar beklemek. 4) Düzeneği açmadan yeniden tartmak ve iki değeri karşılaştırmak.",3,
  "Kapalı düzenekte önce ve sonra tartmayı içeren ama kavanozun da ilk tartıma katılmasını belirtmeyen cevap 2 puan; yalnız mumu yakıp tartmayı anlatan cevap 1 puan."),
 ("Deney kavanoz kullanılmadan yapılsaydı tartıda okunan değerin nasıl değişeceğini nedeniyle yazınız.","Azalırdı; mumun yanmasıyla oluşan karbondioksit ve su buharı havaya karışır ve tartılmaz.",2,
  "\"Azalırdı\" deyip gerekçe yazmayan cevap 1 puan."),
 ("Kavanozla yapılan deneyde mumun sönme nedenini yazınız ve bu durumun tartım sonucunu etkileyip etkilemediğini açıklayınız.","Kavanozdaki oksijen tükenmiştir; yanma için oksijen gerekir. Mumun sönmesi sonucu etkilemez; yanan kısım için girenlerin ve ürünlerin toplam kütlesi yine eşittir.",2,
  "Sönme nedenini doğru yazıp sonuca etkisini açıklamayan cevap 1 puan.")],"P40")
# O13
def _p74(ax):
    ad=["Çinko külçesi eritilir.","Sıvı çinko buhar hâline getirilir.","Çinko buharı havadaki oksijenle birleşir, beyaz toz oluşur.","Beyaz toz süzgeçlerde toplanır.","Toz, kreme karıştırılır."]
    for i,a in enumerate(ad):
        x=i*2.3; _kutu(ax,x,0,a,fc="#e8f5e9",ec="#2e7d32",fs=8.6,w=14)
        ax.text(x,1.15,str(i+1),ha="center",va="center",fontsize=10,weight="bold",bbox=dict(boxstyle="circle,pad=.25",fc="#c8e6c9",ec="#555"))
        if i<4: ax.annotate("",(x+1.38,0),(x+.92,0),arrowprops=dict(arrowstyle="-|>",lw=1.5))
    ax.set_xlim(-1.1,10.3); ax.set_ylim(-1.2,1.6); ax.axis("off")
CIZ["P74"]=(_p74,(6.2,2.0))
o("surec_siralama","kolay",
"Güneş kreminin içindeki beyaz tozun nasıl üretildiğini araştıran Lara, fabrikanın üretim şemasını inceliyor. Fabrika görevlisi, bir üretimde 130 g çinkonun tamamının harcandığını ve 162 g beyaz toz elde edildiğini söylüyor.",
[("Bileşiğin oluştuğu aşamayı şemadan bulup gerekçesiyle yazınız.","3. aşama; çinko ile oksijen elementleri tepkimeye girerek özellikleri ikisinden de farklı olan beyaz tozu (çinko oksidi) oluşturur.",3,
  "3. aşamayı bulup yalnız \"oksijenle birleşir\" diyen, yeni maddeden söz etmeyen cevap 2 puan; gerekçesiz 3. aşama 1 puan."),
 ("Çinkoyla birleşen oksijenin kütlesini hesaplayınız.","Kütle korunur: 162 − 130 = 32 g.",2,
  "Kütlenin korunumunu yazıp çıkarma işleminde hata yapan cevap 1 puan."),
 ("1 ve 2. aşamalarda yeni bir bileşik oluşmamasının nedenini açıklayınız.","Bu aşamalarda çinko yalnızca hâl değiştirir (katı, sıvı, gaz); çinko atomları başka bir elementin atomlarına bağlanmaz, madde çinko olarak kalır.",2,
  "\"Hâl değişimi\" deyip çinkonun aynı madde olarak kaldığını yazmayan cevap 1 puan.")],"P74")
# O14
o("varsayim","zor",
"Bir kireç ocağında ağzı açık fırına konan kireç taşı ısıtılınca kireç ve karbondioksit gazına ayrışıyor. 100 g kireç taşının tamamı ayrıştığında fırında 56 g kireç kalıyor. Kirecin üzerine su dökülünce karışım çok ısınıyor, kireç taşına su dökülünce ise ısınma olmuyor.",
[("100 g kireç taşı ayrıştığında havaya karışan karbondioksitin kütlesini hesaplayınız.","Kütle korunur: 100 − 56 = 44 g.",2,
  "Kütlenin korunduğunu yazıp sonucu yanlış hesaplayan cevap 1 puan."),
 ("Isıtma yarıda kesilseydi ve fırında 78 g katı kalsaydı ayrışan kireç taşının kaç gram olacağını hesaplayarak bulunuz.","Çıkan gaz 100 − 78 = 22 g'dır. 44 g gaz 100 g kireç taşından çıktığına göre 22 g gaz bunun yarısı olan 50 g kireç taşından çıkar.",3,
  "Çıkan gazı 22 g bulup kireç taşıyla orantı kuramayan cevap 2 puan; yalnız 78 g katının içinde iki madde bulunduğunu yazan cevap 1 puan."),
 ("Kireç ile kireç taşının farklı maddeler olduğunu gösteren gözlemi yazınız.","Su dökülünce kireç ısınır, kireç taşı ısınmaz; aynı işleme farklı davranmaları özelliklerinin, yani maddelerin farklı olduğunu gösterir.",2,
  "Gözlemi yazıp farklı madde sonucuna bağlamayan cevap 1 puan.")])
# O15
GEM["P42"]=("""Two panels side by side, straight side view, same scale. Each panel shows an identical small digital scale with a blank display with a single iron nail lying on it. Panel 1: a new shiny grey iron nail. Panel 2: the same type of nail after weeks outdoors in damp air, covered with a flaky orange-brown rust layer, some rust flakes on the scale pan beside it. No people, no text, no numbers.""",["1 · Yeni çivi: 5,00 g","2 · Paslanmış çivi: 5,12 g"])
o("karsilastirma","orta",
"Bir öğrenci, bahçede nemli ortamda haftalarca bekleyen bir çiviyi tartıyor ve yeni bir çiviyle karşılaştırıyor. İki çivi başlangıçta özdeştir; dökülen pas parçaları da tartıda kalmıştır.",
[("İki tartımı karşılaştırarak çivide hangi tür değişim olduğunu yazınız ve gerekçelendiriniz.","Kimyasal değişim; çivinin yüzeyinde turuncu-kahverengi, ufalanan yeni bir madde (pas) oluşmuş ve kütle 5,00 g'dan 5,12 g'a çıkmıştır.",2,
  "Türü doğru verip yalnız bir gözlemi kullanan cevap 1 puan."),
 ("Kütlenin 0,12 g artmasını açıklayınız.","Demir, havadaki oksijen ve nemle tepkimeye girerek pası oluşturmuştur; dışarıdan gelen oksijen ve su tanecikleri pasın yapısına katıldığı için tartıdaki kütle artmıştır.",3,
  "Oksijen ya da su ile birleşmeyi yazıp yeni madde oluştuğunu belirtmeyen cevap 2 puan; yalnız \"havadan bir şey eklendi\" diyen cevap 1 puan."),
 ("Bu sonuç kütlenin korunumuna aykırı mıdır? Açıklayınız.","Aykırı değildir; tepkimeye giren demir, oksijen ve suyun toplam kütlesi pasın ve kalan demirin toplam kütlesine eşittir. Artış, tartıya dışarıdan madde katılmasından kaynaklanır.",2,
  "\"Aykırı değildir\" deyip gerekçe yazmayan cevap 1 puan.")],"P42")
