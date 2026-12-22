KOD="F.8.4.2.1"; AD="Fiziksel ve kimyasal değişim arasındaki farkları, çeşitli olayları gözlemleyerek açıklar."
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
def iki_sutun(sol,sag,b1,b2,gen=(5.4,2.4)):
    def f(ax):
        n=max(len(sol),len(sag)); ax.set_xlim(0,10); ax.set_ylim(-n-.3,1.2); ax.axis("off")
        for x,b,L_,c in ((0,b1,sol,"#e3f2fd"),(5.1,b2,sag,"#fce4ec")):
            ax.add_patch(Rectangle((x,0),4.9,1,fc=c,ec="#555")); ax.text(x+2.45,.5,b,ha="center",va="center",fontsize=10,weight="bold")
            for i,t in enumerate(L_):
                ax.add_patch(Rectangle((x,-i-1),4.9,1,fc="white",ec="#555")); ax.text(x+2.45,-i-.5,t,ha="center",va="center",fontsize=9)
    return (f,gen)
def akis2(adim,gen=(6,1.9)):
    """numaralı akış kutuları"""
    def f(ax):
        n=len(adim); w=1.75; g=.45
        for i,a in enumerate(adim):
            x=i*(w+g); _kutu(ax,x+w/2,0,a,fc="#fff8e1",ec="#8d6e63",fs=8.6,w=13)
            ax.text(x+w/2,.95,str(i+1),ha="center",va="center",fontsize=10,weight="bold",bbox=dict(boxstyle="circle,pad=.25",fc="#ffe0b2",ec="#555"))
            if i<n-1: ax.annotate("",(x+w+g-.02,0),(x+w+.02,0),arrowprops=dict(arrowstyle="-|>",lw=1.5))
        ax.set_xlim(-.2,n*(w+g)-g+.2); ax.set_ylim(-1,1.35); ax.axis("off")
    return (f,gen)
def buharlastirma():
    def f(ax):
        ax.set_xlim(0,10); ax.set_ylim(0,6); ax.set_aspect("equal"); ax.axis("off")
        ax.add_patch(Rectangle((3.6,0),2.8,.3,fc="#90a4ae",ec="#333"))
        ax.add_patch(mp.Polygon([(4.4,.3),(5.6,.3),(5.3,1.4),(4.7,1.4)],fc="#cfd8dc",ec="#333"))
        ax.add_patch(mp.Polygon([(4.85,1.4),(5.15,1.4),(5.1,1.9),(4.9,1.9)],fc="#fff",ec="#333"))
        ax.add_patch(mp.Polygon([(4.88,1.95),(5.12,1.95),(5,2.6)],fc="#ffb74d",ec="#ef6c00"))
        for x in (3.8,6.2): ax.plot([x,x],[.3,3.0],c="#555",lw=2)
        ax.plot([3.6,6.4],[3.0,3.0],c="#555",lw=2)
        ax.add_patch(mp.Wedge((5,3.35),1.5,180,360,fc="#e3f2fd",ec="#333",lw=1.3))
        ax.add_patch(mp.Wedge((5,3.35),1.25,200,340,fc="#bbdefb",ec="none"))
        for x in (4.4,5,5.6):
            ax.plot([x,x+.15,x-.1,x+.1],[3.6,4.1,4.5,5.0],c="#90a4ae",lw=1.4)
        ax.text(7.2,3.0,"Tuzlu su",fontsize=9); ax.plot([6.3,7.1],[3.0,3.0],c="#555",lw=.8)
        ax.text(7.2,1.8,"İspirto ocağı",fontsize=9); ax.plot([5.4,7.1],[1.6,1.8],c="#555",lw=.8)
        ax.text(1.0,4.7,"Buhar",fontsize=9); ax.plot([2.0,4.3],[4.75,4.6],c="#555",lw=.8)
    return (f,(4.6,2.8))

CIZ={}; GEM={}; T=[]; O=[]
def q(tip,kalip,z,k,s,cel,coz,g=None,**e):
    d=dict(tip=tip,kalip=kalip,z=z,k=k,s=s,cel=cel,coz=coz); d.update(e)
    if g: d["g"]=g
    T.append(d)
LJ=[("H","Hidrojen"),("O","Oksijen"),("C","Karbon")]

# ===================== TEST =====================
# 1
GEM["P01"]=("""Four square panels side by side, each showing one everyday event, straight side view, same scale, white background. Panel 1: an ice cube on a small white plate, half melted, with a clear puddle of water around it. Panel 2: a sheet of white paper burning on a metal tray, with orange flames, black curled charred edges and grey ash flakes. Panel 3: a drinking glass that has fallen on a tiled floor and broken into several clear sharp pieces. Panel 4: a glass of tea with a spoon, white sugar cubes dissolving at the bottom, the sugar half gone. No people, no text, no numbers.""",["1","2","3","4"])
q("karsilastirma","görselli","kolay",
"Okulun fen panosuna, öğrencilerin evde fotoğrafladığı dört olay asılmıştır. Pano sorumlusu Ece, olayları maddelerin kimliğinin korunup korunmadığına göre iki gruba ayırınca bir olay tek başına kalıyor.\n\n**Fotoğraflanan olaylardan hangisi, türü bakımından diğer üçünden farklıdır?**",
["2. olay","1. olay","3. olay","4. olay"],
[None,"Buz eriyince yine su elde edilir; maddenin yalnızca hâli değişmiştir.",
 "Kırılan bardağın parçaları yine camdır; geri döndürülemese de bu bir fiziksel değişimdir.",
 "Şeker suda çözünür ama şeker olarak kalır; su buharlaşınca şeker geri elde edilir."],
"Fiziksel değişimde maddenin görünüşü, hâli ya da büyüklüğü değişir ama kimliği aynı kalır. Erime (1), kırılma (3) ve çözünme (4) bu türdendir. 2. fotoğrafta kâğıt yanarak kül, duman ve gazlara dönüşmüştür; ortaya kâğıttan farklı yeni maddeler çıktığı için bu bir kimyasal değişimdir. Kırılan bardağın geri döndürülemeyişi onu kimyasal yapmaz; ölçüt yeni madde oluşup oluşmadığıdır.","P01")
# 2
CIZ["P02"]=model([("K",dizi("H2O",3,3),"Önce"),("K'",dag([("H2O",9)],seed=3),"Sonra"),("L",dag([("H2",4),("O2",2)],seed=5),"Önce"),("L'",dag([("H2O",4)],seed=7),"Sonra")],
   ok_=[0,2],lejant=LJ[:2],gen=(6,2.6))
q("model_benzetme","görselli","orta",
"Melis, iki olayı tanecik modelleriyle gösteren bir poster hazırlıyor. K → K' ve L → L' modellerinde olaydan önceki ve sonraki tanecikler çizilmiştir.\n\n**Melis'in modellerinden hangisi kimyasal değişimi gösterir ve bunun kanıtı nedir?**",
["L → L'; çünkü olaydan sonra öncekinden farklı yapıda moleküller oluşmuştur.",
 "K → K'; çünkü olaydan sonra moleküllerin dizilişi düzensiz hâle gelmiştir.",
 "L → L'; çünkü olaydan sonra molekül sayısı azalmıştır.",
 "K → K'; çünkü moleküller arasındaki uzaklık artmıştır."],
[None,"Dizilişin bozulması ve aralıkların açılması hâl değişiminde görülür; K'deki moleküller hâlâ aynı su molekülleridir.",
 "Seçilen model doğrudur ama kanıt yanlıştır: molekül sayısı fiziksel değişimlerde de değişebilir, ölçüt yeni tür molekül oluşmasıdır.",
 "Moleküllerin birbirinden uzaklaşması erime ya da buharlaşma gibi fiziksel değişimlerin göstergesidir."],
"K modelinde önce düzenli dizilmiş su molekülleri sonra dağınık hâle gelmiştir; moleküllerin yapısı aynıdır, yalnızca dizilişleri değişmiştir. Bu bir hâl değişimidir, yani fiziksel değişimdir. L modelinde önce hidrojen ve oksijen molekülleri vardır; sonra atomlar yeniden düzenlenmiş ve su molekülleri oluşmuştur. Yeni tür moleküllerin oluşması kimyasal değişimin kanıtıdır.","P02")
# 3
CIZ["P03"]=tablo(["Deney","Yapılan işlem","Gözlem"],
   [["1","Mum ısıtıldı, sonra soğutuldu.","Eridi; soğuyunca yeniden katılaştı."],["2","Süt sıcak yerde iki gün bekletildi.","Ekşi kokulu, topaklı bir sıvı oluştu."],
    ["3","Tuzlu su kaynatıldı.","Su buharlaştı, kapta beyaz tuz kaldı."],["4","Demir yünü nemli havada bekletildi.","Üzeri kızıl-kahverengi tozla kaplandı."]],gen=(6,2.2))
q("veri_yorumlama","tablolu","kolay",
"Fen kulübündeki öğrenciler, dört deneyde yaptıkları işlemleri ve gözlemlerini tabloya yazıyor.\n\n**Tablodaki deneylerin hangilerinde yeni bir madde oluşmuştur?**",
["2 ve 4","1 ve 3","1 ve 2","3 ve 4"],
[None,"Mumun erimesi ve suyun buharlaşması hâl değişimidir; maddelerin kimliği değişmez.",
 "Mum eriyip yeniden katılaşmıştır, yani yine mumdur; yalnız 2. deneyde yeni madde oluşur.",
 "3. deneyde kalan tuz, başta suda çözünmüş olan tuzun kendisidir; yeni madde değildir."],
"1. deneyde mum yalnızca hâl değiştirmiş, 3. deneyde su buharlaşmış ve çözünmüş tuz geri kalmıştır; bu iki deneyde fiziksel değişim olmuştur. 2. deneyde süt ekşi kokulu ve topaklı yeni bir maddeye, 4. deneyde demir kızıl-kahverengi pasa dönüşmüştür. Yeni madde oluşan bu iki deney kimyasal değişimdir.","P03")
# 4
q("hata_bulma","bağlam","orta",
"Çaydanlıkta su ısıtan Kaan, kaynamaya başlayan suyun içinden büyük kabarcıkların yükseldiğini görüyor ve defterine şunu yazıyor: \"Kaynayan suyun içinden gaz kabarcıkları çıkıyor. Gaz çıkışı yeni madde oluştuğunu gösterir; o hâlde suyun kaynaması kimyasal bir değişimdir.\"\n\n**Kaan'ın akıl yürütmesindeki hata aşağıdakilerden hangisidir?**",
["Kabarcıkların su buharı olduğunu, yani maddenin yalnızca hâl değiştirdiğini gözden kaçırmıştır.",
 "Kaynamanın bir kimyasal değişim değil, bir çözünme olduğunu gözden kaçırmıştır.",
 "Kaynayan suyun soğuyunca buza dönüştüğünü gözden kaçırmıştır.",
 "Kabarcıkların havadaki oksijenle tepkimeden oluştuğunu gözden kaçırmıştır."],
[None,"Kaynama bir hâl değişimidir (sıvıdan gaza geçiş); çözünme değildir.",
 "Kaynayan su soğuyunca buza değil sıvı suya döner; asıl hata kabarcıkların ne olduğudur.",
 "Kabarcıklar bir tepkimeden değil, sıvı suyun gaz hâline geçmesinden oluşur."],
"Kaynama sırasında sıvı su gaz hâline geçer; kabarcıkların içinde su buharı vardır. Buhar soğuk bir yüzeyde yoğunlaşınca yeniden su damlaları elde edilir; maddenin kimliği değişmemiştir. Gaz çıkışı bazen kimyasal değişimin ipucudur ama tek başına kanıt değildir; çıkan gazın yeni bir madde olup olmadığına bakılmalıdır.")
# 5
GEM["P04"]=("""Two panels side by side showing the same red apple cut in half on a white plate, same angle, same scale. Panel 1: the freshly cut white-cream flesh, bright and clean. Panel 2: the same cut surface thirty minutes later, the flesh has turned clearly light brown with darker brown patches, slightly dry-looking. A small kitchen knife lies beside the plate in both panels. No people, no text, no numbers, no clocks.""",["1 · Kesildiği an","2 · 30 dakika sonra"])
q("neden_sonuc","görselli","kolay",
"Cansu, okul gezisi için hazırladığı elmayı ikiye kesiyor ve yarım saat sonra kesik yüzeyin değiştiğini fark ediyor.\n\n**Fotoğraflardaki değişim hangi türdendir ve bunun nedeni nedir?**",
["Kimyasal; elmanın kesik yüzeyi havadaki oksijenle tepkimeye girerek yeni maddeler oluşturmuştur.",
 "Fiziksel; elmanın kesik yüzeyi yalnızca kurumuş ve rengi koyulaşmıştır.",
 "Kimyasal; elma ikiye kesildiği için kimliği değişmiştir.",
 "Fiziksel; kahverengi renk, elmanın kabuğundaki boyanın yüzeye yayılmasıdır."],
[None,"Renk, havayla temas sonucu oluşan yeni maddelerden kaynaklanır; olay yalnızca kuruma değildir.",
 "Kesme işlemi fiziksel değişimdir; kahverengileşme kesmeden değil, havayla tepkimeden kaynaklanır.",
 "Elmanın kabuğu kırmızıdır; kesik yüzeydeki kahverengi renk yeni oluşan maddelerden gelir."],
"1. fotoğrafta elmanın içi açık renkli, 2. fotoğrafta aynı yüzey kahverengidir. Kesik yüzey havadaki oksijenle tepkimeye girer ve elmanın içinde olmayan kahverengi maddeler oluşur; bu bir kimyasal değişimdir. C seçeneğindeki kesme işlemi tek başına fiziksel bir değişimdir; elmanın kararmasına yol açan, kesikten sonraki tepkimedir.","P04")
# 6
GEM["P05"]=("""Three identical glass test tubes standing in a wooden rack, side view, each containing one identical shiny new iron nail. Tube 1: dry, contains a small layer of white granular drying crystals at the bottom under a cotton wool plug, the nail sits on the cotton, tube closed with a rubber stopper. Tube 2: the nail is fully covered with clear water, and a thin yellow layer of cooking oil floats on top of the water, sealing it from the air; tube closed with a stopper. Tube 3: the nail is half covered with clear water, the upper half of the nail in air, tube open with no stopper. All nails still shiny and identical. No text, no numbers.""",["1 · Kuru hava","2 · Kaynatılmış su ve yağ","3 · Su ve hava"])
q("deney_tasarimi","görselli","orta",
"Çağan, demirin paslanmasını hangi etkenlerin sağladığını araştırıyor. Özdeş demir çivileri üç tüpe yerleştirip bir hafta bekleyecektir. 1. tüpteki beyaz kristaller havadaki nemi çekmektedir; 2. tüpteki su kaynatılarak içindeki hava uzaklaştırılmış, üzerine yağ dökülmüştür.\n\n**Çağan, paslanmada suyun etkisini görmek için hangi iki tüpü karşılaştırmalıdır?**",
["1 ve 3","1 ve 2","2 ve 3","1, 2 ve 3"],
[None,"1'de hava var su yok, 2'de su var hava yok; iki etken birlikte değişmiştir.",
 "2 ile 3 arasında farklı olan, çivinin hava ile temas edip etmemesidir; bu çift havanın etkisini gösterir.",
 "Üç tüp birlikte karşılaştırılırsa hangi farkın hangi etkenden kaynaklandığı ayrılamaz."],
"Suyun etkisini görmek için iki tüpte de hava bulunmalı, yalnızca su farklı olmalıdır. 1. tüpte çivi kuru havadadır, 3. tüpte ise hem havaya hem suya değer; bu çiftte değişen tek etken sudur. 2. tüpte kaynatılmış su ve yağ katmanı çiviyi havadan yalıtır; 2 ile 3'ü karşılaştırmak havanın etkisini gösterir. Bir hafta sonra yalnız 3. tüpteki çivinin paslanması beklenir.","P05")
# 7
q("olumsuz_kok","bağlam","kolay",
"Antakya'daki bir sabunhanede çalışan Halil Usta, üretim defterine dört aşamayı şöyle yazmıştır:\n• Zeytinyağı, içindeki posa kalmayana dek bezden geçirildi.\n• Yağ ile küllü su kaynatıldı; yağa da küllü suya da benzemeyen, köpüren koyu bir kıvam elde edildi.\n• Koyu kıvamlı sabun tepsiye yayılıp katılaşması beklendi.\n• Katılaşan sabun telle küçük kalıplara bölündü.\n\n**Hangi aşamanın sonunda elde edilen madde, o aşamaya giren maddelerle aynı kimlikte <u>değildir</u>?**",
["Yağ ile küllü suyun kaynatılması","Yağın bezden geçirilmesi","Sabunun tepside katılaşması","Sabunun telle bölünmesi"],
[None,"Süzme yağı yalnızca posadan ayırır; bezin altına geçen madde yine zeytinyağıdır.",
 "Katılaşmayı yeni madde oluşumu sanmıştır; tepsiye dökülen de katılaşan da sabundur.",
 "Biçim ve büyüklük değişimini kimlik değişimi saymıştır; her kalıp yine sabundur."],
"Maddenin kimliği, özellikleri başlangıçtakinden farklı yeni bir madde oluştuğunda değişir. Defterde yağ ile küllü su kaynatılınca ikisine de benzemeyen ve köpüren bir madde elde edildiği yazılıdır; sabun bu aşamada oluşmuştur. Süzme, katılaşma ve bölme aşamalarında ise giren madde ile çıkan madde aynıdır.",kurgu="KG18")
# 8
GEM["P06"]=("""One close-up panel of a lit white candle standing in a small metal holder on a table, straight side view. Clearly visible: the bright yellow flame on top of a black wick, a shallow pool of clear melted wax around the base of the wick, a few drops of melted wax running down the side of the candle and solidified white wax drips collected on the holder, a thin wisp of grey smoke above the flame. No people, no text, no numbers.""",[])
q("onculu","öncüllü","orta",
"Zeynep, yanan bir mumu dikkatle gözlemliyor ve fotoğraflıyor. Ardından gözlemleriyle ilgili üç çıkarım yazıyor.\n\nI. Fitilin çevresindeki mumun erimesi fiziksel değişimdir.\nII. Alevde mumun yanması kimyasal değişimdir.\nIII. Kenardan akan erimiş mumun tutucuda donması kimyasal değişimdir.\n\n**Zeynep'in fotoğrafına göre bu çıkarımlardan hangileri doğrudur?**",
ONC,["II de doğrudur; alevde mum havadaki oksijenle tepkimeye girerek yeni maddeler oluşturur.",None,
 "III yanlıştır; erimiş mumun donması hâl değişimidir, yine mum elde edilir.","I doğrudur; erime hâl değişimidir. III ise yanlıştır."],
"Fotoğrafta fitilin çevresinde eriyen mum, kenardan akıp tutucuda yeniden katılaşmıştır; erime (I) ve donma (III) hâl değişimidir, yani fizikseldir. Alevde ise mum buharı havadaki oksijenle tepkimeye girer; ısı, ışık ve duman gibi yeni maddeler açığa çıkar (II, kimyasal). Yanan bir mumda fiziksel ve kimyasal değişimler birlikte gerçekleşir.","P06",sira=True,dogru="I ve II")
# 9
CIZ["P07"]=sm_anahtar([("Rengi değişti mi?","Evet","Kimyasal\ndeğişim"),("Gaz çıktı mı?","Evet","Kimyasal\ndeğişim")],"Fiziksel değişim",gen=(5.8,3.4),basla="Gözlenen olay")
T.append(dict(tip="hipotez_sinama",kalip="görselli",z="orta",g="P07",kurgu="KG10",
 k="Robot yarışmasına hazırlanan Alp, kamerayla izlediği olayları türüne göre ayıran bir program yazıyor. Programın kullandığı karar şeması yalnız iki belirtiye bakıyor. Takım arkadaşı, şemanın yanlış kutuya göndereceği bir olay arıyor.\n\n**Aşağıdaki olaylardan hangisi şemada yanlış kutuya gider?**",
 s=["Açıkta kalan sütün ekşimesi",
 "Pencere camının kırılması",
 "Karbonatın sirkede köpürmesi",
 "Odunun yanıp kül olması"],
 cel=[None,
 "Renk değişmez ve gaz çıkmaz; olay fiziksel değişim kutusuna gider, türü de gerçekten fizikseldir.",
 "Köpürme gaz çıktığını gösterir; olay kimyasal değişim kutusuna doğru olarak gider.",
 "Renk değişimi ilk soruda \"Evet\" yanıtını verir; yanma kimyasal olduğu için kutu doğrudur."],
 coz="Ekşiyen sütün rengi belirgin biçimde değişmez ve gaz çıktığı görülmez; şema bu olayı fiziksel değişim kutusuna gönderir. Oysa ekşimede yeni maddeler oluşur, sütün tadı ve kokusu değişir; olay kimyasaldır. Camın kırılması, karbonat ile sirkenin tepkimesi ve yanma şemada doğru kutulara gider.",
 islev="Öğrenci şemanın hangi belirtilere baktığını ve okların nereye gittiğini yalnız görselden alır."))
# 10
q("gorus_degerlendirme","bağlam","kolay",
"Bir bardak suya bir kaşık şeker atılıp karıştırılıyor; bir süre sonra şeker kristalleri görünmez oluyor.\nAras: \"Şeker gözden kaybolduğuna göre yeni bir maddeye dönüşmüştür; bu kimyasal değişimdir.\"\nDuru: \"Şeker suyun tanecikleri arasına dağılmıştır; su buharlaştırılırsa şeker geri elde edilir.\"\nBerk: \"Suyun tadı tatlı olduğuna göre şeker hâlâ ortamdadır; bu fiziksel değişimdir.\"\n\n**Hangi öğrencilerin görüşü bilimsel olarak doğrudur?**",
["Duru ve Berk","Yalnız Aras","Aras ve Berk","Yalnız Duru"],
[None,"Gözden kaybolmak yeni madde oluşması demek değildir; şeker taneciklerine ayrılıp suya dağılmıştır.",
 "Aras'ın görüşü yanlıştır; Berk'in tat gözlemi şekerin kimliğini koruduğunu gösterir.",
 "Berk de doğru söyler; çözeltinin tatlı olması şekerin değişmeden ortamda bulunduğunu gösterir."],
"Çözünmede şeker tanecikleri su tanecikleri arasına dağılır; şeker yeni bir maddeye dönüşmez. Su buharlaştırılınca şeker yeniden elde edilir (Duru), çözeltinin tatlı olması da şekerin kimliğini koruduğunu gösterir (Berk). Aras, maddenin görünmez olmasını kimlik değişimi sanmıştır; bu yaygın bir yanılgıdır. Not: laboratuvarda maddelerin tadına bakılmaz; burada ev mutfağındaki bir gözlem anlatılmaktadır.")
# 11
CIZ["P08"]=akis2(["Un, su ve maya karıştırılır.","Hamur bekletilir, kabarır.","Hamura şekil verilir.","Fırında pişirilir, kabuk kızarır.","Ekmek dilimlenir."])
q("surec_siralama","görselli","orta",
"Bir fırıncı, ekmek yapımının basamaklarını çırağına numaralı bir şemayla anlatıyor. Hamurun kabarması, mayanın hamurdaki şekeri parçalayarak karbondioksit gazı oluşturmasından kaynaklanır.\n\n**Şemadaki basamaklardan hangilerinde kimyasal değişim gerçekleşir?**",
["2 ve 4","1 ve 3","1, 3 ve 5","2, 4 ve 5"],
[None,"Karıştırma ve şekil verme maddelerin kimliğini değiştirmez; bu basamaklar fizikseldir.",
 "Bu üç basamakta yalnızca karıştırma, şekil verme ve kesme yapılır; hepsi fiziksel değişimdir.",
 "Dilimleme ekmeği küçük parçalara ayırır ama yeni madde oluşturmaz."],
"Şemada 1. basamakta malzemeler karıştırılır, 3. basamakta hamura şekil verilir, 5. basamakta ekmek dilimlenir; bunlarda yeni madde oluşmaz. 2. basamakta maya şekeri parçalayıp karbondioksit oluşturur; 4. basamakta pişme sırasında kabuk kızarır ve yeni maddeler oluşur. Bu iki basamak kimyasal değişimdir.","P08")
# 12
CIZ["P70"]=tablo(["Etkinlik","Gözlenen sonuç","Alev","Süre"],[["Magnezyum şeridin tutuşturulması","Şeride benzemeyen beyaz toz kalıyor","Var","1 dakika"],["Suya mürekkep damlatılması","Su mavi renk alıyor","Yok","2 dakika"],["Oksijenli suya patates dilimi atılması","Sıvıda bulunmayan oksijen gazı çıkıyor","Yok","2 dakika"],["Demir çivinin ıslak pamukta bekletilmesi","Kızıl kahverengi pas oluşuyor","Yok","3 gün"]],gen=(6,2.6))
q("karar","tablolu","kolay",
"Bilim şenliğinde görev alan Zehra, ziyaretçilere bir kimyasal değişim gösterecektir. Şenlik kuralına göre stantta alev kullanılamaz ve her gösteri en çok 10 dakika sürebilir. Zehra dört etkinliğin deneme sonuçlarını tabloya yazmıştır.\n\n**Tablodaki sonuçlara göre Zehra hangi etkinliği seçmelidir?**",
["Oksijenli suya patates dilimi atılması","Magnezyum şeridin tutuşturulması","Suya mürekkep damlatılması","Demir çivinin ıslak pamukta bekletilmesi"],
[None,"Yeni madde oluşmasına ve süreye bakıp alev yasağını gözden kaçırmıştır.",
 "Renk değişimini yeni madde sanmıştır; mürekkep suda yalnızca dağılmıştır.",
 "Yeni madde ve alev koşullarını denetlemiş, 10 dakikalık süre sınırını atlamıştır."],
"Etkinlik üç koşulu birlikte sağlamalıdır: yeni madde oluşmalı, alev kullanılmamalı ve süre 10 dakikayı aşmamalıdır. Oksijenli suya patates atıldığında 2 dakikada, alev olmadan yeni bir madde olan oksijen gazı çıkar. Magnezyum alev, çivi süre koşuluna uymaz; mürekkepli suda ise yeni madde oluşmaz.","P70",kurgu="KG8",islev="Öğrenci etkinliklerin sonuç, alev ve süre bilgisini yalnız görselden alır.")
# 13
q("varsayim","bağlam","zor",
"Kerem bir kâğıdı tamamen yakıyor; geriye bir avuç kül kalıyor. Kardeşi, külü suyla karıştırıp kurutursa yeniden kâğıt elde edebileceğini söylüyor.\n\n**Kerem'in kardeşi bu işlemi yapsaydı ne olurdu ve bunun nedeni ne olurdu?**",
["Kâğıt elde edilemezdi; çünkü yanmada kâğıt, özellikleri ondan farklı yeni maddelere dönüşmüştür.",
 "Kâğıt elde edilirdi; çünkü kül, kâğıdın ufalanmış parçalarıdır.",
 "Kâğıt elde edilirdi; çünkü yanma bir hâl değişimidir.",
 "Kâğıt elde edilemezdi; çünkü yanma sırasında kâğıdın atomları yok olmuştur."],
[None,"Kül kâğıt parçası değildir; yanma sırasında oluşan, kâğıttan farklı bir maddedir.",
 "Yanma bir hâl değişimi değildir; maddenin kimliği değişir.",
 "Atomlar yok olmaz; kâğıttaki atomlar kül, duman ve gazlarda farklı biçimde düzenlenmiştir."],
"Kâğıt yanarken havadaki oksijenle tepkimeye girer; kül, duman, su buharı ve karbondioksit gibi yeni maddeler oluşur. Bu maddeler kâğıdın özelliklerini taşımadığı için külü suyla karıştırmak kâğıdı geri getirmez. D seçeneği sonucu doğru verse de gerekçesi yanlıştır: kimyasal değişimde atomlar yok olmaz, yeniden düzenlenir.")
# 14
GEM["P09"]=("""Two panels side by side, side view, school laboratory table. Panel 1: a glass conical flask (Erlenmeyer) containing clear colourless vinegar up to one third, its mouth covered by a deflated red balloon whose bottom hangs to the side and visibly contains white powder. Panel 2: the same flask after the balloon has been lifted upright so the white powder has fallen into the vinegar: the liquid is foaming strongly with many bubbles, and the red balloon on the mouth is inflated round and upright. No people, no text, no numbers.""",["1 · Önce","2 · Sonra"])
q("deney_yorumlama","görselli","kolay",
"Nehir, balonun içine karbonat koyup balonu sirke bulunan bir erlenin ağzına geçiriyor. Ardından balonu kaldırarak karbonatı sirkeye döküyor.\n\n**Görsellerdeki gözlemlerden hangisi erlende kimyasal bir değişim olduğunu gösterir?**",
["Sirke köpürürken çıkan gazın balonu şişirmesi",
 "Karbonatın balonun içinden sirkeye dökülmesi",
 "Erlenin cam olması ve içinin görülebilmesi",
 "Sirkenin başlangıçta renksiz bir sıvı olması"],
[None,"Karbonatın dökülmesi yalnızca yer değiştirmedir; yeni madde oluşturmaz.",
 "Kabın özellikleri, içindeki maddelerde değişim olup olmadığını göstermez.",
 "Başlangıçtaki renk bir değişimi değil, sirkenin özelliğini anlatır."],
"1. görselde balon sönük ve sirke durgundur; 2. görselde sirke köpürmüş, balon şişmiştir. Balonu şişiren gaz (karbondioksit), sirke ile karbonat karşılaşınca oluşan yeni bir maddedir. Önceden olmayan bir gazın oluşması kimyasal değişimin kanıtıdır; diğer seçenekler değişimi değil, düzeneği ya da başlangıç durumunu anlatır.","P09")
# 15
CIZ["P10"]=tablo(["Olay","Gözlenen renk değişimi","Yeni madde oluştu mu?"],
   [["Sarı ve mavi boyanın karıştırılması","yeşil renk","hayır"],["Muzun bekletilmesi","sarıdan kahverengiye","evet"],
    ["Suya mürekkep damlatılması","su maviye boyandı","hayır"],["Bakır levhanın yıllarca açıkta kalması","kızıldan yeşile","evet"]],gen=(6,2.3))
q("hipotez_sinama","tablolu","zor",
"İrem, \"Rengin değiştiği her olay kimyasal değişimdir.\" hipotezini sınamak için dört olayla ilgili bilgileri kaynaklardan derleyip tabloya yazıyor.\n\n**Tablodaki olaylardan hangileri İrem'in hipotezini çürütür?**",
["Boyaların karıştırılması ve suya mürekkep damlatılması","Muzun bekletilmesi ve bakır levhanın açıkta kalması",
 "Yalnız muzun bekletilmesi","Boyaların karıştırılması ve bakır levhanın açıkta kalması"],
[None,"Bu iki olayda hem renk değişmiş hem yeni madde oluşmuştur; hipotezle uyumludur.",
 "Muzun kararması hipotezi destekler; çürüten olay rengin değiştiği ama yeni madde oluşmadığı olaydır.",
 "Bakır levhada yeni madde oluşmuştur; bu olay hipotezi çürütmez."],
"Hipotezi çürütmek için rengin değiştiği ama yeni madde oluşmadığı bir olay gerekir. Tabloda boyaların karıştırılmasında ve suya mürekkep damlatılmasında renk değişmiştir ama yeni madde oluşmamıştır; bunlar fiziksel değişimdir. Muzun ve bakırın renk değiştirmesinde ise yeni madde oluşur. Renk değişimi kimyasal değişimin ipucu olabilir ama tek başına kanıt değildir.","P10")
# 16
def _cizgi_tek(x,y,xl,yl,renk="#6a1b9a",ylim=None,gen=(5,2.8)):
    def f(ax):
        ax.plot(x,y,"-o",c=renk); ax.set_xticks(x); ax.set_xlabel(xl); ax.set_ylabel(yl); ax.grid(alpha=.3)
        if ylim: ax.set_ylim(*ylim)
        ax.spines[["top","right"]].set_visible(False)
        ax.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v,_: f"{v:g}".replace(".",",")))
    return (f,gen)
CIZ["P11"]=_cizgi_tek([0,1,2,3,4],[10,8.5,7,5.5,4],"Hafta","Naftalin topunun kütlesi (g)",ylim=(0,11))
q("veri_yorumlama","grafikli","zor",
"Bir öğrenci, dolaba konan bir naftalin topunun kütlesini dört hafta boyunca her hafta tartıyor. Topun hiç sıvılaşmadan küçüldüğünü, dolabın soğuk metal tavanında ise naftalin kokan beyaz kristaller biriktiğini gözlüyor.\n\n**Grafik ve gözlemler birlikte değerlendirildiğinde hangi sonuca ulaşılır?**",
["Naftalin katıdan doğrudan gaza geçmiş, kimliği değişmediği için fiziksel değişim olmuştur.",
 "Naftalin her hafta yanarak yeni maddelere dönüşmüş, kimyasal değişim olmuştur.",
 "Naftalin önce erimiş sonra buharlaşmış, kütlesi bu yüzden artmıştır.",
 "Naftalinin kütlesi azaldığına göre naftalin yok olmaktadır."],
[None,"Tavanda biriken kristaller yine naftalin kokmaktadır; yeni madde oluştuğunu gösteren bir gözlem yoktur.",
 "Top hiç sıvılaşmamıştır; grafikte kütle artmamış, her hafta 1,5 g azalmıştır.",
 "Madde yok olmaz; azalan kütle gaz hâlinde dolaba yayılmış ve soğuk yüzeyde yeniden katılaşmıştır."],
"Grafikte topun kütlesi her hafta 1,5 g azalarak 10 g'dan 4 g'a inmiştir. Top sıvılaşmadan küçüldüğüne göre naftalin katıdan doğrudan gaza geçmektedir (süblimleşme). Soğuk tavanda biriken kristallerin yine naftalin kokması, maddenin kimliğinin değişmediğini gösterir; bu bir fiziksel değişimdir. D seçeneği, kütle azalışını maddenin yok olması sanan yanılgıya dayanır.","P11")
# 17
q("dy","bağlam","orta",
"Bir öğretmen, değişimlerle ilgili dört ifadeyi tahtaya yazıyor ve öğrencilerinden her birini doğru (D) ya da yanlış (Y) olarak değerlendirmelerini istiyor.\n\n• Fiziksel değişimde maddenin kimliği değişmez.\n• Kimyasal değişimde maddenin tanecik yapısı değişir.\n• Geri döndürülemeyen her değişim kimyasaldır.\n• Bir olayda fiziksel ve kimyasal değişim birlikte görülebilir.\n\n**İfadelerin yukarıdan aşağıya değerlendirilmesi hangi seçenekte doğru verilmiştir?**",
["D, D, Y, D","D, D, D, D","D, Y, Y, D","D, D, Y, Y"],
[None,"Üçüncü ifade yanlıştır: cam kırılması geri döndürülemez ama fizikseldir.",
 "İkinci ifade doğrudur; kimyasal değişimde atomlar yeniden düzenlenerek yeni tanecikler oluşur.",
 "Dördüncü ifade doğrudur; yanan mumda erime (fiziksel) ve yanma (kimyasal) birlikte olur."],
"Fiziksel değişimde maddenin kimliği korunur (D), kimyasal değişimde ise tanecik yapısı değişir ve yeni madde oluşur (D). Geri döndürülememek kimyasal değişimin ölçütü değildir; kırılan cam ya da yırtılan kâğıt fiziksel değişimdir (Y). Yanan mumda olduğu gibi bir olayda iki değişim türü birlikte görülebilir (D).",sira=True,dogru="D, D, Y, D")
# 18
CIZ["P12"]=model([("1",dag([("H2",4),("O2",2)],seed=11),""),("2",dizi("H2O",2,2),""),("3",dag([("C",3),("O2",3)],seed=13),""),("4",dag([("CO2",3)],seed=17),"")],
   ok_=[0,2],lejant=LJ,gen=(6,2.5))
q("karsilastirma","görselli","zor",
"Bir ders kitabında iki olay tanecik modelleriyle gösterilmiştir: 1 → 2 birinci olayı, 3 → 4 ikinci olayı anlatmaktadır. Atomların renkleri kutuların altında verilmiştir.\n\n**Modeldeki iki olayın ortak özelliği aşağıdakilerden hangisidir?**",
["İkisinde de atomlar yeniden düzenlenmiş, başlangıçta olmayan moleküller oluşmuştur.",
 "İkisinde de maddelerin yalnızca hâli değişmiş, moleküller aynı kalmıştır.",
 "İkisinde de atom sayısı azalmıştır.",
 "İkisinde de oluşan maddeler başlangıçtaki maddelerin karışımıdır."],
[None,"Hâl değişiminde moleküllerin yapısı aynı kalır; modellerde ise yeni yapıda moleküller oluşmuştur.",
 "1'de 12, 2'de 12; 3'te 9, 4'te 9 atom vardır. Atom sayısı korunmuştur.",
 "Oluşan su ve karbondioksit molekülleri farklı atomların bağlanmasıyla oluşmuş yeni maddelerdir; karışım değildir."],
"1. kutuda hidrojen ve oksijen molekülleri, 2. kutuda ise her biri iki hidrojen ve bir oksijenden oluşan su molekülleri vardır. 3. kutuda karbon atomları ve oksijen molekülleri, 4. kutuda karbondioksit molekülleri bulunur. İki olayda da atomların sayısı korunmuş, atomlar yeniden düzenlenerek yeni moleküller oluşmuştur; bu kimyasal değişimin tanecik düzeyindeki ortak özelliğidir.","P12")
# 19
GEM["P13"]=("""Two panels side by side showing the same small domed roof of an old library building, same angle, same scale. Panel 1: the newly built roof covered with shiny reddish-orange copper sheets. Panel 2: the same roof many decades later, the copper sheets now completely covered with a dull pale blue-green layer, some streaks of green running down the stone wall below. Blue sky only as plain white background. No people, no text, no numbers.""",["1 · Yapıldığı yıl","2 · 80 yıl sonra"])
q("neden_sonuc","görselli","orta",
"Eski bir kütüphane binasının bakır kaplı kubbesi, yapıldığı yıl ve yıllar sonra fotoğraflanmıştır. Restorasyon uzmanı, yeşil katmanın kazındığında altından yine kızıl renkli bakırın çıktığını söylüyor.\n\n**Kubbenin renginin değişmesi için aşağıdakilerden hangisi doğrudur?**",
["Bakırın yüzeyi hava ve nemle tepkimeye girip yeni bir maddeye dönüşmüştür.",
 "Bakırın üzerine yıllar içinde yeşil toz ve boya birikmiştir.",
 "Bakırın tamamı yeşil bir maddeye dönüşmüştür.",
 "Bakır güneşte eriyip yeniden donduğu için rengi değişmiştir."],
[None,"Kubbeye boya sürülmemiştir; yeşil katman bakırın havayla etkileşmesinden oluşmuştur.",
 "Uzman, yeşil katmanın altından kızıl bakırın çıktığını söylemektedir; değişim yalnızca yüzeydedir.",
 "Güneş sıcaklığı bakırı eritmez; renk değişimi bir hâl değişiminden kaynaklanmaz."],
"1. fotoğraftaki parlak kızıl kubbe, 2. fotoğrafta mat yeşil bir katmanla kaplanmıştır. Bakırın yüzeyi havadaki gazlar ve nemle yavaş yavaş tepkimeye girerek bakırdan farklı, yeşil renkli yeni bir madde oluşturmuştur; bu kimyasal bir değişimdir. Katmanın altından bakırın çıkması, tepkimenin yalnızca yüzeyde gerçekleştiğini gösterir; C seçeneği bu bilgiyle çelişir.","P13")
# 20
CIZ["P14"]=tablo(["Yöntem","Demirin hava ve nemle teması","Ek bilgi"],
   [["Heykeli yağlı boyayla boyamak","kesilir","boya yılda bir yenilenir"],["Her gün ıslak bezle silmek","artar","toz temizlenir"],
    ["Heykeli bahçede açıkta bırakmak","sürer","ziyaretçiler rahat görür"],["Tuzlu suyla yıkamak","artar","parlaklık geçici olarak artar"]],gen=(6,2.1))
q("karar","tablolu","orta",
"Bir açık hava müzesi, demirden yapılmış heykellerin paslanmasını yavaşlatmak istiyor. Müze müdürü, önerilen yöntemleri bir tabloda karşılaştırıyor. Demirin paslanması için hava ve suyun birlikte bulunması gerekir.\n\n**Tabloya göre müdürün seçmesi gereken en uygun yöntem hangisidir?**",
["Heykeli yağlı boyayla boyamak","Her gün ıslak bezle silmek","Heykeli bahçede açıkta bırakmak","Tuzlu suyla yıkamak"],
[None,"Islak bez demire nem taşır; tabloya göre hava ve nemle temas artar.",
 "Açıkta kalan heykel yağmur ve havayla temasını sürdürür; paslanma devam eder.",
 "Tuzlu su paslanmayı hızlandırır; geçici parlaklık heykeli korumaz."],
"Paslanma demirin hava ve suyla birlikte tepkimeye girmesiyle oluşan bir kimyasal değişimdir. Tabloda demirin hava ve nemle temasını kesen tek yöntem boyamaktır. Diğer yöntemler teması sürdürür ya da artırır; tuzlu suyla yıkamak ise paslanmayı hızlandırır. Boya katmanı yenilenerek koruma sürdürülebilir.","P14")
# 21
CIZ["P71"]=akis2(["Toz şeker makinede ısınıp erir","Eriyen şeker ince teller hâlinde soğuyup katılaşır","Teller toz şekerden çok farklı görünür","Görünüş değiştiği için yeni madde oluşmuştur","Öyleyse olay kimyasal değişimdir"],gen=(6,1.9))
q("hata_bulma","görselli","kolay",
"Lunaparkta pamuk şeker yapılışını izleyen Eylül, bunun nasıl bir değişim olduğuna beş adımda karar veriyor. Adımlarını sırasıyla kutulara yazıyor. Satıcı ona ağza alınan pamuk şekerin yine şeker tadında olduğunu hatırlatıyor.\n\n**Eylül'ün akıl yürütmesindeki ilk hatalı adım hangisidir?**",
["4. adım","2. adım","3. adım","5. adım"],
[None,"Şekerin tel hâlinde katılaşması gerçekten olur; bu adım gözleme uygundur.",
 "Teller ile toz şekerin görünüşü gerçekten farklıdır; hata bu gözlemden çıkarılan sonuçtadır.",
 "Son adım da yanlıştır ama yanlışlık, bir önceki adımdaki çıkarımdan gelmektedir."],
"İlk üç adım gözlenen olayları doğru anlatır: şeker erir, ince teller hâlinde katılaşır ve görünüşü değişir. 4. adımda görünüş değişikliği yeni madde kanıtı sayılmıştır; oysa pamuk şeker yine şekerdir ve kimliği korunmuştur. 5. adımdaki yanlış sonuç bu hatanın devamıdır; olay fiziksel değişimdir.","P71",kurgu="KG4",islev="Öğrenci akıl yürütme adımlarının sırası ve içeriği bilgisini yalnız görselden alır.")
# 22
q("model_benzetme","bağlam","kolay",
"Bir öğretmen, değişim türlerini yapı oyuncağı bloklarıyla anlatıyor. Masada kırmızı ve beyaz bloklardan yapılmış küçük bir ev modeli vardır.\n\n**Aşağıdaki işlemlerden hangisi kimyasal değişime benzetilebilir?**",
["Evin bloklarını sökerek aynı bloklarla bir araba yapmak","Ev modelini masanın bir ucundan diğerine taşımak",
 "Ev modelini bir kutunun içine koymak","Ev modelinin üzerini bir örtüyle kapatmak"],
[None,"Model bozulmadan yer değiştirmiştir; bloklar aynı düzende kalır.",
 "Modelin yapısı değişmemiştir; yalnızca bulunduğu yer değişir.",
 "Örtü modelin yapısını değiştirmez; yalnızca görünmesini engeller."],
"Kimyasal değişimde atomlar yok olmaz ve yeni atom eklenmez; var olan atomlar ayrılıp yeniden düzenlenerek farklı tanecikler oluşturur. Evi söküp aynı bloklarla araba yapmak bu duruma benzer: bloklar aynıdır ama ortaya çıkan yapı farklıdır. Diğer seçeneklerde modelin yapısı korunur; bunlar ancak fiziksel değişime benzetilebilir.")
# 23
GEM["P16"]=("""Four square panels side by side, each a kitchen scene close-up, straight side view, same scale. Panel 1: an egg frying in a black pan, the white part turned solid opaque white, the yolk yellow. Panel 2: a slice of butter in a warm pan turning into a clear yellow liquid puddle, partly still solid. Panel 3: a slice of bread in an open toaster, one side clearly browned and toasted. Panel 4: a glass bowl of warm milk next to a second glass bowl of thick set white yogurt with a spoon standing in it. No people, no text, no numbers.""",["1","2","3","4"])
q("olumsuz_kok","görselli","orta",
"Bir aşçılık okulunda eğitmen, mutfakta gerçekleşen dört olayı fotoğraflayıp öğrencilerine gösteriyor.\n\n**Fotoğraflardaki olaylardan hangisinde yeni bir madde <u>oluşmaz</u>?**",
["2. olay","1. olay","3. olay","4. olay"],
[None,"Yumurta akının pişerek beyaz ve katı hâle gelmesinde özellikleri farklı yeni maddeler oluşur.",
 "Ekmeğin kızarması pişme sırasında yeni maddeler oluşmasından kaynaklanır.",
 "Sütün mayalanıp yoğurda dönüşmesi kimyasal değişimdir."],
"1. fotoğrafta yumurtanın pişmesi, 3. fotoğrafta ekmeğin kızarması, 4. fotoğrafta sütün yoğurda dönüşmesi görülür; üçünde de başlangıçtakinden farklı yeni maddeler oluşur. 2. fotoğrafta tereyağı ısınarak erimektedir; soğuyunca yeniden katılaşır ve tereyağı olarak kalır. Yeni madde oluşmayan tek olay, bir hâl değişimi olan erimedir.","P16")
# 24
q("onculu","öncüllü","orta",
"Bir sınav hazırlık kitabında değişimlerin tanecik düzeyindeki açıklamalarıyla ilgili üç ifade verilmiştir.\n\nI. Fiziksel değişimde moleküllerin yapısı değişmez; yalnızca dizilişleri ya da aralarındaki uzaklık değişebilir.\nII. Kimyasal değişimde bazı atomlar yok olur, yerlerine yenileri oluşur.\nIII. Kimyasal değişimde atomlar yeniden düzenlenerek yeni tanecikler oluşturur.\n\n**Kitaptaki ifadelerden hangileri doğrudur?**",
ONC,["III de doğrudur; kimyasal değişimde atomlar yeni düzenlerle bağlanır.","II yanlıştır; kimyasal değişimde atomlar yok olmaz, yeni atom da oluşmaz.",None,
 "I doğrudur; hâl değişiminde moleküllerin yapısı korunur. II ise yanlıştır."],
"Fiziksel değişimde örneğin buz eriyince su moleküllerinin yapısı aynı kalır, yalnızca diziliş ve uzaklıklar değişir (I doğru). Kimyasal değişimde atomlar yok olmaz ve yoktan var olmaz (II yanlış); var olan atomlar ayrılıp yeniden düzenlenerek yeni moleküller oluşturur (III doğru).",sira=True,dogru="I ve III")
# 25
CIZ["P17"]=tablo(["Süre","Gözlem"],
   [["0 – 2 dk","Beyaz şeker kristallerinde değişiklik yok."],["2 – 4 dk","Kristaller eridi; renksiz, berrak bir sıvı oluştu."],
    ["4 – 6 dk","Sıvı sarı-kahverengiye döndü; karamel kokusu yayıldı."],["6 – 8 dk","Sıvı siyahlaştı; duman ve yanık kokusu çıktı."]],gen=(5.6,2.1))
q("deney_yorumlama","tablolu","orta",
"Bir pastacı, tavadaki toz şekeri kısık ateşte ısıtıyor ve her iki dakikada bir gördüklerini not alıyor.\n\n**Tabloya göre şekerin kimliği ilk kez hangi zaman aralığında değişmeye başlamıştır?**",
["4 – 6 dk","0 – 2 dk","2 – 4 dk","6 – 8 dk"],
[None,"Bu aralıkta şekerde hiçbir değişiklik gözlenmemiştir.",
 "Erime bir hâl değişimidir; renksiz sıvı hâlâ şekerdir, soğutulursa yeniden katılaşır.",
 "Bu aralıkta kimyasal değişim sürmektedir ama başlangıcı daha öncedir; renk ve koku 4. dakikadan sonra değişmiştir."],
"2 – 4 dakika arasında şeker yalnızca erimiş, renksiz bir sıvı olmuştur; bu fiziksel bir değişimdir. 4 – 6 dakika arasında renk sarı-kahverengiye dönmüş ve şekerde olmayan karamel kokusu ortaya çıkmıştır; yeni maddeler oluşmaya başlamıştır. 6 – 8 dakikadaki kararma ve duman kimyasal değişimin ilerlediğini gösterir ama ilk değişim bir önceki aralıktadır.","P17")
# 26
GEM["P18"]=("""Three square panels side by side, straight side view, same scale. Panel 1: a decorative glass vase that has fallen from a shelf and shattered into many clear pieces on a wooden floor. Panel 2: a sheet of white notebook paper torn into several irregular pieces lying on a desk. Panel 3: a few logs in a fireplace that have burnt down to glowing embers, black charcoal pieces and grey-white ash. No people, no text, no numbers.""",["1","2","3"])
q("hipotez_sinama","görselli","orta",
"Batu, \"Geri döndürülemeyen her değişim kimyasal değişimdir.\" hipotezini sınamak için üç olayı fotoğraflıyor. Üç olayda da maddeyi eski hâline getirmek mümkün değildir.\n\n**Fotoğraflardaki olaylardan hangileri Batu'nun hipotezini çürütür?**",
["1 ve 2","Yalnız 3","1 ve 3","2 ve 3"],
[None,"Odunun yanması hem geri döndürülemez hem kimyasaldır; hipotezle uyumludur.",
 "3. olay hipotezi destekler; çürütmek için geri döndürülemeyen ama fiziksel olan bir olay gerekir.",
 "Yırtılan kâğıt hipotezi çürütür ama yanan odun hipotezle çelişmez."],
"Hipotezi çürütmek için geri döndürülemeyen ama yeni madde oluşmayan bir olay gerekir. Kırılan vazonun parçaları yine cam, yırtılan kâğıdın parçaları yine kâğıttır; 1 ve 2 fiziksel değişimdir ve eski hâline getirilemez. 3. fotoğrafta odun yanarak kömür, kül ve gazlara dönüşmüştür; bu olay hem kimyasal hem geri döndürülemezdir, hipotezi çürütmez.","P18")
# 27
CIZ["P19"]=model([("Buz",dizi("H2O",3,3),""),("Su",dag([("H2O",9)],seed=21),"")],ok_=True,lejant=LJ[:2],gen=(4.2,2.6))
q("varsayim","görselli","zor",
"Bir öğrencinin defterinde buzun erimesi tanecik modeliyle gösterilmiştir. Öğretmeni, \"Erime sırasında su moleküllerinin içindeki atomlar birbirinden ayrılsaydı ne olurdu?\" diye soruyor.\n\n**Böyle bir durumda model ve olayın türü için hangisi söylenebilirdi?**",
["Sağdaki kutuda su molekülleri yerine ayrı hidrojen ve oksijen tanecikleri görülür, olay kimyasal değişim olurdu.",
 "Sağdaki kutuda yine aynı su molekülleri görülür, olay fiziksel değişim olarak kalırdı.",
 "Sağdaki kutuda daha fazla su molekülü görülür, olay fiziksel değişim olurdu.",
 "Sağdaki kutuda hiç tanecik görülmez, çünkü atomlar yok olurdu."],
[None,"Moleküllerin içindeki atomlar ayrılınca su molekülü kalmaz; model değişir.",
 "Atomlar ayrıldığında su molekülü sayısı artmaz; aksine su molekülü ortadan kalkar.",
 "Atomlar yok olmaz; ayrılan atomlar başka taneciklerde yer alır."],
"Defterdeki modelde buz da su da aynı su moleküllerinden oluşur; yalnızca diziliş düzenden düzensizliğe geçmiştir, bu yüzden erime fizikseldir. Erime sırasında moleküllerin içindeki atomlar ayrılsaydı su molekülü kalmaz, hidrojen ve oksijenden oluşan yeni tanecikler ortaya çıkardı. Taneciklerin yapısı değiştiği için olay kimyasal değişim olurdu.","P19")
# 28
q("gorus_degerlendirme","bağlam","zor",
"Bir tiyatronun ışık odasında iki ışık kaynağı inceleniyor. Telli lambanın ince metal teli akım geçince kızarıp ışık saçıyor; akım kesilince tel ilk günkü rengine ve kütlesine dönüyor. Bükülen ışık çubuğunda ise iki sıvı karışıp ısınmadan ışık saçıyor; çubuk söndüğünde içindeki sıvının, başlangıçtaki iki sıvıdan farklı maddeler içerdiği belirleniyor.\nSude: \"İkisi de ışık saçtığı için iki kaynakta da kimyasal değişim olur.\"\nUmut: \"Lambanın telinde fiziksel, ışık çubuğunda kimyasal değişim olur.\"\nYaren: \"Işık çubuğu ısınmadığı için ondaki değişim fizikseldir.\"\n\n**Verilen gözlemler hangi öğrencinin görüşünü destekler?**",
["Yalnız Umut","Yalnız Sude","Umut ve Yaren","Sude ve Yaren"],
[None,"Işık çıkışını kesin kanıt saymıştır; telin rengi ve kütlesi değişmeden geri gelmiştir.",
 "Yaren'in ısınma ölçütünü geçerli saymıştır; çubukta yeni maddeler oluştuğu belirlenmiştir.",
 "Işık ve ısı belirtilerine bakmış, maddelerin kimliğiyle ilgili gözlemleri kullanmamıştır."],
"Değişimin türünü ışık ya da ısı değil, yeni madde oluşup oluşmadığı belirler. Lambanın teli akım kesilince aynı renk ve kütleye döner; kimliği korunmuştur, değişim fizikseldir. Işık çubuğunda başlangıçtaki sıvılardan farklı maddeler oluşmuştur; ısınma olmasa da değişim kimyasaldır. Bu iki sonucu birlikte veren öğrenci Umut'tur.",kurgu="KG15")
# 29
CIZ["P20"]=model([("K",dag([("H2O",9)],seed=29),"Önce"),("K'",dizi("H2O",3,3),"Sonra"),("L",dag([("CH4",2),("O2",4)],seed=31,g=3),"Önce"),("L'",dag([("CO2",2),("H2O",4)],seed=33,g=3),"Sonra")],
   ok_=[0,2],lejant=LJ,gen=(6,2.6))
q("dy","görselli","zor",
"Bir öğretmen, iki olayı tanecik modeliyle gösteriyor. K → K' modelinde su, buzdolabındaki buz kalıbında soğutulmuş; L → L' modelinde ise ocakta doğal gaz yanmıştır. Öğretmen, modelle ilgili dört ifadeyi değerlendirmelerini istiyor.\n• K → K' olayında yeni tür molekül oluşmamıştır.\n• L → L' olayında atomların sayısı değişmiştir.\n• L → L' olayında oluşan moleküllerin bir kısmı su molekülüdür.\n• İki olay da kimyasal değişimdir.\n\n**İfadelerin sırasıyla doğru (D) ya da yanlış (Y) olarak değerlendirilmesi hangisidir?**",
["D, Y, D, Y","D, D, D, Y","Y, Y, D, Y","D, Y, Y, D"],
[None,"L ve L' kutularındaki atomlar sayılırsa her türden atom sayısının korunduğu görülür; ikinci ifade yanlıştır.",
 "K ve K' kutularında aynı su molekülleri vardır; birinci ifade doğrudur.",
 "L' kutusunda bir oksijen ve iki hidrojenden oluşan su molekülleri vardır; ayrıca K → K' fiziksel değişim olduğundan son ifade yanlıştır."],
"K ve K' kutularında aynı su molekülleri vardır, yalnızca dizilişleri düzenli hâle gelmiştir; yeni molekül oluşmamıştır (D). L'de 2 karbon, 8 hidrojen, 8 oksijen atomu; L''de de 2 karbon, 8 hidrojen, 8 oksijen atomu vardır, sayı değişmemiştir (Y). L''deki moleküllerin dördü su molekülüdür (D). K → K' fiziksel, L → L' kimyasal değişim olduğundan son ifade yanlıştır (Y).","P20",sira=True,dogru="D, Y, D, Y")
# 30
CIZ["P21"]=cubuk(["Kuru hava","Musluk suyu","Tuzlu su","Yağ içinde"],[0,12,30,0],"2 haftada oluşan pas (mg)",renk="#a1887f",ylim=(0,35))
q("veri_yorumlama","grafikli","kolay",
"Bir mühendis, özdeş demir çivileri dört farklı ortamda iki hafta bekletiyor ve her çivide oluşan pasın kütlesini ölçüyor. Musluk suyu ve tuzlu su kapları açıktır; çiviler hem suya hem havaya değer.\n\n**Grafiğe göre aşağıdakilerden hangisi söylenebilir?**",
["Su ve havanın birlikte bulunduğu ortamlarda paslanma olmuş, tuzlu su paslanmayı en çok artırmıştır.",
 "Yalnız havanın bulunduğu ortam paslanmanın en hızlı olduğu ortamdır.",
 "Yağ içindeki çivi, musluk suyundaki çividen daha çok paslanmıştır.",
 "Çivilerin hepsi eşit miktarda paslanmıştır."],
[None,"Kuru havadaki çivide hiç pas oluşmamıştır (0 mg).",
 "Yağ içindeki çivide pas oluşmamıştır; musluk suyundaki çivide 12 mg pas vardır.",
 "Çubuklar farklı yüksekliktedir: 0, 12, 30 ve 0 mg."],
"Grafikte kuru havada ve yağ içinde pas oluşmamıştır (0 mg); musluk suyunda 12 mg, tuzlu suda 30 mg pas oluşmuştur. Paslanma yalnızca su ve havanın birlikte bulunduğu ortamlarda gerçekleşmiş, tuzlu su bu kimyasal değişimi en çok hızlandırmıştır. Yağ, çiviyi hava ve sudan yalıttığı için paslanmayı önlemiştir.","P21")
# 31
q("neden_sonuc","bağlam","kolay",
"Yılbaşı gecesi gökyüzünde patlayan havai fişekler renkli ışıklar saçıyor, ardından havada gri bir duman bulutu kalıyor ve keskin bir koku yayılıyor. Fişeklerin içindeki barut ve diğer maddeler patlamadan sonra kutularında bulunmuyor.\n\n**Havai fişeklerin patlamasının kimyasal değişim olduğunu gösteren en güçlü kanıt aşağıdakilerden hangisidir?**",
["Barutun yerine duman ve kokulu gazların oluşması",
 "Fişeklerin gökyüzüne doğru yükselmesi",
 "Patlamanın çok kısa bir sürede gerçekleşmesi",
 "Fişeklerin kutularının kâğıttan yapılmış olması"],
[None,"Yükselme bir hareket değişimidir; maddenin kimliği hakkında bilgi vermez.",
 "Olayın hızlı ya da yavaş olması değişimin türünü belirlemez; kırılma da çok hızlı olabilir.",
 "Kutuların malzemesi olayda ne tür değişim olduğunu göstermez."],
"Kimyasal değişimin kanıtı başlangıçta olmayan yeni maddelerin oluşmasıdır; bu sırada çoğunlukla ışık, ısı, gaz, renk ya da koku değişimi gözlenir. Havai fişekte barut ve diğer maddeler tükenmiş, yerine duman ve kokulu gazlar oluşmuş, ışık ve ısı açığa çıkmıştır. Olayın hızı (C) bir ölçüt değildir; bir bardağın kırılması da çok hızlıdır ama fizikseldir.")
# 32
q("surec_siralama","uzun şıklı","zor",
"Ormandan kesilen bir ağaç gövdesi şu süreçlerden geçiyor: (1) gövde testereyle kütüklere bölünüyor, (2) kütükler güneşte bekletilip içlerindeki su buharlaşıyor, (3) kuru odun sobada yakılıyor, (4) sobadaki kül soğuyup taş gibi sertleşmeden toz hâlinde kalıyor.\n\n**Süreçteki değişimlerin türleri sırasıyla hangi seçenekte doğru verilmiştir?**",
["Fiziksel, fiziksel, kimyasal, fiziksel","Fiziksel, kimyasal, kimyasal, fiziksel",
 "Kimyasal, fiziksel, kimyasal, kimyasal","Fiziksel, fiziksel, kimyasal, kimyasal"],
[None,"Odunun kuruması, içindeki suyun buharlaşmasıdır; hâl değişimi fizikseldir.",
 "Kütüklere bölme yalnızca biçim değişikliğidir; külün soğuması da fizikseldir.",
 "Külün soğuması sıcaklığın düşmesidir; yeni madde oluşmaz."],
"(1) Testereyle kesmede odunun yalnızca biçimi değişir: fiziksel. (2) Kurumada odundaki su buharlaşır: hâl değişimi, fiziksel. (3) Yanmada odun kül, duman ve gazlara dönüşür: kimyasal. (4) Külün soğuması yalnızca sıcaklığının düşmesidir; kül yine küldür: fiziksel. Bir süreç içinde iki değişim türü art arda görülebilir.",sira=True,dogru="Fiziksel, fiziksel, kimyasal, fiziksel")
# 33
CIZ["P22"]=tablo(["Ölçüt","Fiziksel değişim","Kimyasal değişim"],
   [["Isı alışverişi","olabilir","olabilir"],["Görünüş değişimi","olabilir","olabilir"],
    ["Geri döndürülebilme","çoğunlukla kolay","çoğunlukla zor"],["Yeni madde oluşumu","yok","var"]],gen=(5.6,2.0))
q("karsilastirma","tablolu","kolay",
"Bir fen öğretmeni, fiziksel ve kimyasal değişimleri dört ölçüte göre karşılaştıran bir tablo hazırlıyor ve öğrencilerine \"Bilinmeyen bir olayın türünü kesin olarak belirlemek için hangi ölçüte bakarsınız?\" diye soruyor.\n\n**Tabloya göre öğrencilerin vermesi gereken cevap hangisidir?**",
["Yeni madde oluşumu","Isı alışverişi","Görünüş değişimi","Geri döndürülebilme"],
[None,"Tabloda ısı alışverişi iki değişimde de \"olabilir\" olarak verilmiştir; ayırt edici değildir.",
 "Görünüş iki değişim türünde de değişebilir; erime de yanma da görünüşü değiştirir.",
 "Tabloda \"çoğunlukla\" denmiştir; kırılan cam gibi geri döndürülemeyen fiziksel değişimler vardır."],
"Tabloda ısı alışverişi ve görünüş değişimi iki değişimde de görülebilir; bu ölçütler ayırt edici değildir. Geri döndürülebilme \"çoğunlukla\" ifadesiyle verilmiştir, yani istisnaları vardır. Fiziksel değişimde \"yok\", kimyasal değişimde \"var\" diye kesin biçimde ayrılan tek ölçüt yeni madde oluşumudur; bilinmeyen bir olayın türü buna bakılarak belirlenir.","P22")
# 34
q("deney_tasarimi","öncüllü","zor",
"Gizem, \"Şekerin suda çözünmesi fiziksel değişimdir.\" düşüncesini deneyle göstermek istiyor. Bir miktar şekeri suda çözdükten sonra yapabileceği işlemleri planlıyor.\n\nI. Çözeltiyi ısıtıp suyu buharlaştırmak ve kapta kalan beyaz kristalleri başlangıçtaki şekerle görünüş bakımından karşılaştırmak\nII. Çözeltinin toplam kütlesini ölçmek\nIII. Kapta kalan kristallerin erime sıcaklığını ölçüp şekerin erime sıcaklığıyla karşılaştırmak\n\n**Gizem'in planındaki işlemlerden hangileri şekerin kimliğinin değişmediğini göstermek için uygundur?**",
["Yalnız II","I ve II","I ve III","I, II ve III"],
["Toplam kütle hem fiziksel hem kimyasal değişimde korunur; maddenin kimliği hakkında bilgi vermez.",
 "I uygundur ama II kimliği göstermez; III'ün sağladığı ayırt edici özellik karşılaştırması eksik kalır.",None,
 "II maddenin kimliğini sınamaz; plana eklenmesi sonucu güçlendirmez."],
"Maddenin kimliğinin değişip değişmediği, ayırt edici özellikleri karşılaştırılarak anlaşılır. Suyu buharlaştırıp kalan kristalleri incelemek (I) ve erime sıcaklığını şekerinkiyle karşılaştırmak (III), elde edilen maddenin yine şeker olduğunu gösterir. Toplam kütle (II) kimyasal değişimlerde de korunduğu için bu amaca hizmet etmez.",sira=True,dogru="I ve III")
# 35
CIZ["P72"]=tablo(["Öğrenci","Önce","Sonra"],[["Ada","KİTAP  KİTAP","KİTAP            KİTAP"],["Batu","KİTAP  KİTAP","PATİK  PATİK"],["Cem","KİTAP  KİTAP","KİTAP"],["Defne","KİTAP  KİTAP","KALEM  KALEM"]],gen=(5.4,2.2),fs=10)
q("model_benzetme","tablolu","orta",
"Bir atölyede öğrenciler, değişimleri harf kartlarıyla canlandırıyor. Her harf kartı bir atomu, yan yana dizilen harflerin oluşturduğu sözcük ise bir molekülü temsil ediyor. Dört öğrencinin değişimden önce ve sonra masaya koyduğu kartlar tabloya yazılmıştır.\n\n**Kimyasal değişimi doğru canlandıran öğrenci hangisidir?**",
["Batu","Ada","Cem","Defne"],
[None,"Sözcükler aynı kalmış, yalnızca araları açılmıştır; bu, fiziksel değişimi canlandırır.",
 "Bir sözcüğün harfleri yok olmuştur; kimyasal değişimde atomlar yok olmaz.",
 "Başlangıçta bulunmayan harfler gelmiştir; kimyasal değişimde yeni tür atom ortaya çıkmaz."],
"Kimyasal değişimde atomların türü ve sayısı korunur, atomlar yeniden düzenlenerek yeni moleküller oluşur. Batu'nun kartlarında aynı on harf vardır ama harflerin dizilişi değişmiş, KİTAP yerine PATİK sözcükleri oluşmuştur. Ada'da sözcükler aynıdır; Cem'de harf kaybı, Defne'de başka harfler vardır.","P72",kurgu="KG7",islev="Öğrenci kartların önceki ve sonraki dizilişi bilgisini yalnız görselden alır.")
# 36
CIZ["P73"]=tablo(["Satır","Olay","Yazılan kanıt"],[["1","Etin mangalda pişmesi","Çiğ ette olmayan koku ve tat oluşuyor"],["2","Yaprakların çürümesi","Yaprağa benzemeyen koyu, topraksı madde kalıyor"],["3","Gazoz şişesinin açılması","Sıvıdan gaz kabarcıkları çıkıyor"],["4","Kibritin yanması","Odundan farklı kül ve duman oluşuyor"]],gen=(5.8,2.4))
q("hata_bulma","tablolu","kolay",
"Doruk, piknikte gördüğü dört olayı kimyasal değişim sayıp her birinin kanıtını tabloya yazıyor. Ablası, gazozun içindeki karbondioksitin şişeleme sırasında sıvıda çözündüğünü söyleyince Doruk bir satırı silmeye karar veriyor.\n\n**Doruk'un tablodan silmesi gereken satır hangisidir?**",
["3. satır","1. satır","2. satır","4. satır"],
[None,"Pişmeyi yalnızca ısınma saymıştır; ette yeni koku ve tat veren maddeler oluşur.",
 "Çürümeyi ufalanma sanmıştır; kalan koyu madde yaprağın özelliklerini taşımaz.",
 "Yanmayı bir hâl değişimi gibi düşünmüştür; kül ve duman odundan farklı maddelerdir."],
"Bir kanıt, başlangıçta bulunmayan yeni bir maddeyi göstermelidir. Gazozdaki karbondioksit şişe açılmadan önce de sıvıda çözünmüş hâldedir; kapak açılınca yalnızca sıvıdan ayrılır. Bu kabarcıklar yeni madde kanıtı değildir ve olay fizikseldir. Pişme, çürüme ve yanmada ise yeni maddeler oluşmuştur.","P73",kurgu="KG18",islev="Öğrenci olayların yanına yazılan kanıt bilgisini yalnız görselden alır.")
# 37
GEM["P25"]=("""Two panels side by side, side view. Panel 1: a clear glass test tube held in a rack containing perfectly clear colourless liquid, with a drinking straw dipped into the liquid. Panel 2: the same test tube, a student's lips gently blowing into the straw (only the lower face and hand visible, no full person), bubbles rising, and the liquid has turned clearly milky white and cloudy. No text, no numbers.""",["1 · Üflemeden önce","2 · Üfledikten sonra"])
q("deney_yorumlama","görselli","kolay",
"Ecrin, öğretmeninin hazırladığı berrak kireç suyuna pipetle yavaşça üflüyor. Öğretmeni, kireç suyunun soluktaki karbondioksitle tepkimeye girdiğini anlatıyor.\n\n**Görseldeki bulanıklık aşağıdakilerden hangisini gösterir?**",
["Sıvının içinde suda çözünmeyen, yeni bir katı maddenin oluştuğunu","Kireç suyunun donmaya başladığını",
 "Soluktaki su buharının sıvıda yoğunlaştığını","Pipetteki havanın kireç suyunu ısıttığını"],
[None,"Oda sıcaklığında üflemeyle sıvı donmaz; bulanıklık beyaz katı taneciklerden kaynaklanır.",
 "Soluktaki su buharı yoğunlaşsa bile sıvıyı süt gibi bulandırmaz; bulanıklık yeni bir katıdan gelir.",
 "Üflenen hava sıvıyı belirgin biçimde ısıtmaz; ısınma bulanıklık oluşturmaz."],
"1. görselde berrak olan kireç suyu 2. görselde süt gibi bulanmıştır. Soluktaki karbondioksit kireç suyuyla tepkimeye girerek suda çözünmeyen beyaz bir katı oluşturur; sıvıyı bulandıran bu yeni maddedir. Sıvının içinde katı oluşması (çökelti) kimyasal değişimin gözlenebilir işaretlerinden biridir.","P25")
# 38
q("varsayim","bağlam","kolay",
"Bir enerji fabrikasında arı su ısıtılıp buhara çevriliyor; buhar çarkı döndürdükten sonra soğutulup yeniden su olarak kazana dönüyor. Mühendis Ahmet, aynı suyu ısıtmak yerine elektrik akımıyla hidrojen ve oksijen gazlarına ayırmayı öneriyor.\n\n**Ahmet'in önerisi uygulansaydı sudaki değişim için ne söylenirdi?**",
["Su iki yeni maddeye dönüşeceği için değişim kimyasal olurdu.",
 "Su yine gaz hâline geçeceği için değişim fiziksel kalırdı.",
 "Suyun miktarı azalacağı için değişim yalnızca bir buharlaşma olurdu.",
 "Dışarıdan enerji verileceği için iki yöntemde de değişim kimyasal olurdu."],
[None,"Gaz oluşmasını hâl değişimi sanmıştır; hidrojen ve oksijen su buharı değildir.",
 "Miktarın azalmasına bakmıştır; ayrışan su, su buharına değil başka gazlara dönüşür.",
 "Enerji verilmesini ölçüt almıştır; buhar soğuyunca yeniden su olduğu için ilk yöntem fizikseldir."],
"İlk yöntemde su yalnızca hâl değiştirir; buhar soğuyunca yeniden su elde edilir, bu fiziksel değişimdir. Önerilen yöntemde su molekülleri ayrılarak özellikleri sudan farklı hidrojen ve oksijen gazlarını oluşturur. Başlangıçta olmayan maddeler ortaya çıktığı için değişim bu kez kimyasal olurdu.",kurgu="KG5")
# 39
CIZ["P26"]=agac(["Yumurtanın pişmesi kimyasaldır.","Suyun buharlaşması kimyasaldır.","Kimyasal değişimde atomlar yok olur.",
  "Kâğıdın katlanması fizikseldir.","Sütün ekşimesi fizikseldir.","Camın kırılması kimyasaldır.","Erime fiziksel bir değişimdir."])
q("agac","görselli","zor",
"Efe tanılayıcı dallanmış ağaç etkinliğini çözüyor ve 7 numaralı çıkışa ulaşıyor. Öğretmeni, Efe'nin değerlendirmelerinden yalnızca birinin yanlış olduğunu söylüyor.\n\n**Efe'nin yanlış değerlendirdiği ifade hangisidir?**",
["Yumurtanın pişmesi kimyasaldır.","Suyun buharlaşması kimyasaldır.","Kimyasal değişimde atomlar yok olur.","Erime fiziksel bir değişimdir."],
[None,"Bu ifade 7 numaralı çıkışa giden yolda değildir; Efe ilk kutuda Y'yi seçtiği için bu kutuya hiç uğramamıştır.",
 "Efe bu ifadeyi Y saymıştır; atomlar yok olmadığı için ifade gerçekten yanlıştır, değerlendirme doğrudur.",
 "Efe bu ifadeyi D saymıştır; erime gerçekten fiziksel olduğu için değerlendirme doğrudur."],
"7 numaralı çıkışa giden yol şöyledir: \"Yumurtanın pişmesi kimyasaldır.\" (Y) → \"Kimyasal değişimde atomlar yok olur.\" (Y) → \"Erime fiziksel bir değişimdir.\" (D). İkinci ve üçüncü değerlendirmeler doğrudur. Yumurtanın pişmesi ise yeni maddelerin oluştuğu kimyasal bir değişimdir; bu ifade doğru olduğu hâlde Y sayılmıştır. Efe bu ifadeyi doğru değerlendirseydi ağacın üst yarısına geçecek ve 4 numaralı çıkışa ulaşacaktı.","P26")
# 40
CIZ["P27"]=tablo(["Olay","Gözlem"],
   [["Tencerede su ısıtılıyor.","Kabarcıklar çıkıyor."],["Kireç suyuna nefes üfleniyor.","Sıvı bulanıklaşıyor, dibe beyaz katı çöküyor."],
    ["Magnezyum şerit yakılıyor.","Göz alıcı beyaz ışık çıkıyor, beyaz toz kalıyor."],["Sirkeye karbonat ekleniyor.","Köpürme oluyor, yeni bir gaz çıkıyor."]],gen=(5.8,2.0))
q("olumsuz_kok","tablolu","zor",
"Bir öğrenci, dört olayda yaptığı gözlemleri tabloya yazıyor ve her olayın kimyasal değişim olup olmadığını yalnızca gözleme bakarak belirlemeye çalışıyor.\n\n**Tablodaki olaylardan hangisinin kimyasal değişim olduğu, verilen gözleme dayanarak <u>söylenemez</u>?**",
["Tencerede suyun ısıtılması","Kireç suyuna nefes üflenmesi","Magnezyum şeridin yakılması","Sirkeye karbonat eklenmesi"],
[None,"Bulanıklık ve dibe çöken beyaz katı, yeni bir katı maddenin oluştuğunu gösterir.",
 "Işık çıkışı ve şeritten farklı beyaz bir tozun kalması yeni madde oluştuğunu gösterir.",
 "Gözlemde çıkan gazın yeni bir gaz olduğu belirtilmiştir; bu kimyasal değişim kanıtıdır."],
"Kireç suyundaki çökelti, magnezyumda ışıkla birlikte oluşan beyaz toz ve sirkede ortaya çıkan yeni gaz, başlangıçta olmayan maddelerin oluştuğunu gösterir. Tencerede ısıtılan suyun kabarcıkları ise su buharı ya da suda çözünmüş havadır; yeni bir madde değildir. Kabarcık çıkışı tek başına kimyasal değişimin kanıtı sayılamaz.","P27")
# 41
GEM["P28"]=("""Three square panels side by side showing a camping scene, straight side view, same scale. Panel 1: logs burning in a ring of stones with orange flames and grey smoke, some black charcoal and white ash. Panel 2: a metal camping kettle on a small gas stove with white steam coming out of the spout, and clear water droplets condensing on a cold metal cup lid held above the steam. Panel 3: a marshmallow on a long stick held over the fire, its outer surface browned and partly blackened. No faces, no text, no numbers.""",["1","2","3"])
q("onculu","görselli","orta",
"Kamp gezisine çıkan bir izci grubu, akşam ateşinin başında üç olayı fotoğraflıyor ve rehberleri her olayla ilgili bir ifade yazıyor.\n\nI. 1. fotoğrafta yeni maddeler oluşmaktadır.\nII. 2. fotoğrafta çaydanlıktan çıkan buhar sudan farklı bir maddedir.\nIII. 3. fotoğraftaki kararma bir kimyasal değişimin sonucudur.\n\n**Fotoğraflara göre rehberin ifadelerinden hangileri doğrudur?**",
ONC,["III de doğrudur; kızarma ve kararma yeni maddelerin oluşmasından kaynaklanır.","II yanlıştır; buhar soğuk kapakta yoğunlaşıp yeniden su damlalarına dönüşmektedir.",None,
 "I doğrudur; odun yanarak kömür, kül ve dumana dönüşür. II ise yanlıştır."],
"1. fotoğrafta odun yanarak duman, kül ve kömür gibi yeni maddelere dönüşmektedir (I doğru). 2. fotoğrafta buhar, soğuk kapağın üzerinde yeniden su damlalarına dönüşmüştür; bu, buharın su olduğunu gösterir (II yanlış). 3. fotoğrafta lokumun yüzeyi ısıyla kızarıp kararmıştır; pişme sırasında yeni maddeler oluşur (III doğru).","P28",sira=True,dogru="I ve III")
# 42
CIZ["P29"]=_cizgi_tek([0,2,4,6,8,10,12,14],[20,45,70,95,100,100,100,100],"Zaman (dk)","Suyun sıcaklığı (°C)",renk="#1e88e5",ylim=(0,110))
q("hipotez_sinama","grafikli","zor",
"Bir öğrenci ocaktaki suyu ısıtırken sıcaklığını ölçüyor ve grafiği çiziyor. Grafiğe bakarak şu hipotezi kuruyor: \"Kaynama sırasında ocak ısı vermeye devam ettiği hâlde sıcaklık artmadığına göre, verilen ısı suyu başka bir maddeye dönüştürmektedir.\"\n\n**Öğrencinin hipotezini sınamak için yapabileceği en uygun ek gözlem hangisidir?**",
["Çıkan buharı soğuk bir yüzeyde yoğunlaştırıp elde edilen sıvının su olup olmadığını incelemek",
 "Suyu daha uzun süre ısıtıp sıcaklığın 100 °C'yi geçip geçmediğine bakmak",
 "Aynı deneyi daha küçük bir tencereyle tekrarlamak",
 "Ocağın alevini büyütüp sıcaklığın ne kadar hızlı arttığını ölçmek"],
[None,"Grafikte 8. dakikadan sonra sıcaklık 100 °C'de sabittir; daha uzun ısıtmak maddenin kimliği hakkında bilgi vermez.",
 "Tencerenin büyüklüğü sıcaklığın artış hızını değiştirebilir ama buharın ne olduğunu göstermez.",
 "Alevi büyütmek ısınma hızını değiştirir; kaynama sırasında oluşan maddenin kimliğini sınamaz."],
"Grafikte su 8. dakikada 100 °C'ye ulaşmış ve kaynama boyunca sıcaklık sabit kalmıştır. Bu sırada verilen ısı suyun sıvıdan gaza geçmesi için kullanılır. Hipotezi sınamanın yolu oluşan maddenin kimliğini incelemektir: buhar yoğunlaştırıldığında yine su elde edilirse yeni madde oluşmadığı, değişimin fiziksel olduğu anlaşılır ve hipotez çürütülür.","P29")
# 43
q("gorus_degerlendirme","bağlam","kolay",
"Apartman girişinde keskin bir koku duyan Kuzey, kardeşi Asya'ya \"Bir olayda çevreye koku yayılıyorsa o olay kesinlikle kimyasal değişimdir.\" diyor. Asya, bu düşüncenin her zaman doğru olmadığını bir örnekle göstermek istiyor.\n\n**Asya'nın kullanması gereken örnek hangisidir?**",
["Kapağı açık kalan kolonyanın buharlaşıp odayı kokutması","Dolapta unutulan etin bozulup kötü kokması",
 "Sobada yanan kömürden keskin bir koku yayılması","Yere düşen camın kırılıp parçalara ayrılması"],
[None,"Bozulan ette yeni maddeler oluşur; bu örnek Kuzey'in düşüncesini çürütmez, destekler.",
 "Yanma kimyasal değişimdir; koku yayılan bu olay Kuzey'in söylediğine uyar.",
 "Kırılma fizikseldir ama koku yayılmaz; koku üzerine kurulan düşünceyi sınamaz."],
"Bir genellemeyi çürüten örnek, koşulu sağlamalı ama sonuca uymamalıdır: koku yayılmalı, olay ise kimyasal olmamalıdır. Kolonya buharlaşırken odaya koku yayılır; kolonya yalnızca gaz hâline geçer, kimliği değişmez. Etin bozulması ve kömürün yanması kimyasaldır, camın kırılmasında ise koku yoktur.",kurgu="KG10")
# 44
q("karar","uzun şıklı","zor",
"Bir süt fabrikasında kalite kontrol uzmanı, raftaki sütlerin bozulup bozulmadığını anlamak için bir ölçüt belirleyecektir. Bozulma sırasında sütte bakteriler yeni maddeler oluşturur.\n\n**Uzmanın sütün bozulduğuna karar vermek için kullanması gereken en uygun ölçüt hangisidir?**",
["Sütte ekşi koku ve topaklanma görülmesi",
 "Sütün buzdolabından çıkarıldıktan sonra ısınmış olması",
 "Sütün şişeden bardağa döküldüğünde biçim değiştirmesi",
 "Sütün dondurucuda katı hâle gelmiş olması"],
[None,"Isınma sütün sıcaklığını değiştirir; tek başına bozulma göstergesi değildir.",
 "Sıvıların bulundukları kabın biçimini alması fiziksel bir durumdur; sütün kimliğini değiştirmez.",
 "Donma bir hâl değişimidir; çözülen süt yine süttür."],
"Sütün bozulması kimyasal bir değişimdir: bakteriler sütteki maddeleri farklı maddelere dönüştürür. Bu yeni maddeler ekşi koku, tat değişimi ve topaklanma olarak fark edilir. Isınma, kabın biçimini alma ve donma ise sütün kimliğini değiştirmeyen fiziksel durumlardır; bunlara bakarak bozulmaya karar verilemez.")
# 45
GEM["P30"]=("""Two panels side by side, kitchen counter, straight side view, same scale. Panel 1: a glass jar of warm white liquid milk, a tablespoon of white yogurt being added to it from a spoon, a kitchen thermometer standing in the milk. Panel 2: the same glass jar the next morning, wrapped in a folded wool blanket partly opened, the content now thick, set, creamy white yogurt with a spoon standing upright in it and a thin layer of clear yellowish liquid on top. No people's faces, no text, no numbers.""",["1 · Akşam","2 · Sabah"])
q("neden_sonuc","görselli","zor",
"Babaanne, akşam ılık sütün içine bir kaşık yoğurt katıp kavanozu battaniyeye sarıyor; sabah kavanozu açıyor. Kattığı yoğurdun içindeki canlı mayalar, gece boyunca sütteki şekeri başka maddelere dönüştürmüştür.\n\n**Fotoğraflardaki değişimin kimyasal değişim olduğunu gösteren gözlem ve açıklama hangisidir?**",
["Akışkan süt kıvamlı yoğurda dönüşmüş, tadı ekşimiştir; sütte olmayan yeni maddeler oluşmuştur.",
 "Süt battaniyede ısınmıştır; sıcaklık değişimi her zaman kimyasal değişimi gösterir.",
 "Kavanozdaki sütün miktarı azalmıştır; madde yok olduğu için değişim kimyasaldır.",
 "Sütün içine yoğurt katılmıştır; iki maddenin karıştırılması kimyasal değişimdir."],
[None,"Sıcaklık değişimi fiziksel değişimlerde de olur; tek başına kanıt değildir.",
 "Madde yok olmaz; fotoğraflarda kavanozun dolu olduğu görülür.",
 "Karıştırma kendi başına fiziksel değişimdir; asıl kanıt sabah gözlenen yeni maddelerdir."],
"1. fotoğrafta kavanozda akışkan süt, 2. fotoğrafta ise kaşığın dik durabildiği kıvamlı yoğurt vardır. Mayalar sütteki şekeri dönüştürerek sütü ekşiten ve pıhtılaştıran yeni maddeler oluşturmuştur; kıvam, tat ve kokunun değişmesi bunun göstergesidir. Karıştırma (D) başlangıç adımıdır ve tek başına fizikseldir; kimyasal değişimin kanıtı sabahki yeni ürünüdür.","P30")
# 46
CIZ["P74"]=tablo(["Plan","Yapılacak işlem","Karşılaştırılacak özellik"],[["1","Taneli balı ılık suda tutup soğutmak","Taze balla tat, koku ve akıcılık"],["2","Taneli bal kavanozunu tartmak","Bir ay önceki kütle"],["3","Taneleri büyüteçle saymak","Dipteki ve yüzeydeki tane sayısı"],["4","Taze balı buzdolabında bekletmek","Bekleme süresi ile balın sıcaklığı"]],gen=(6,2.5))
q("deney_tasarimi","tablolu","kolay",
"Arıcı dedesinin verdiği balın kavanoz dibinde tanelendiğini gören Kaan, balın bozulup bozulmadığını merak ediyor. Dedesi tanelerin balda çözünmüş şekerin katılaşmasıyla oluştuğunu, balın yeni bir maddeye dönüşmediğini söylüyor. Kaan bunu denetlemek için dört plan yazıyor.\n\n**Dedenin açıklamasını sınayan plan hangisidir?**",
["1. plan","2. plan","3. plan","4. plan"],
[None,"Kapalı kavanozda kütle iki tür değişimde de korunur; balın kimliğini göstermez.",
 "Tane sayısı ne kadar katılaşma olduğunu gösterir, tanelerin hangi madde olduğunu göstermez.",
 "Taze balın sıcaklığını izlemek, tanelenmiş balın yeni maddeye dönüşüp dönüşmediğini sınamaz."],
"Açıklama doğruysa taneler ısıtılınca yeniden çözünmeli ve bal eski özelliklerine dönmelidir. 1. planda taneli bal ılık suda tutulup soğutulur, sonra tadı, kokusu ve akıcılığı taze balla karşılaştırılır; bu özellikler aynıysa yeni madde oluşmamıştır. Kütle, tane sayısı ve taze balın sıcaklığı kimlik değişimi hakkında bilgi vermez.","P74",kurgu="KG9",islev="Öğrenci planlardaki işlem ve karşılaştırma bilgisini yalnız görselden alır.")
# 47
CIZ["P32"]=tablo(["Olay","Önceki madde","Sonraki madde"],
   [["K","beyaz şeker kristali, tatlı","daha ince beyaz toz, tatlı"],["L","parlak gri demir tozu, mıknatısa yapışır","kızıl-kahverengi toz, mıknatısa yapışmaz"],
    ["M","renksiz sıvı su","renksiz katı buz"],["N","beyaz karbonat tozu ve sirke","köpüren sıvı ve renksiz gaz"]],gen=(6,2.2))
q("veri_yorumlama","tablolu","orta",
"Bir laboratuvarda dört olaydan önce ve sonra maddelerin özellikleri incelenip tabloya yazılmıştır.\n\n**Tabloya göre hangi olaylarda maddenin kimliği değişmiştir?**",
["L ve N","K ve M","K ve L","M ve N"],
[None,"K'de şeker öğütülmüş, M'de su donmuştur; maddelerin özellikleri korunmuştur.",
 "K'deki toz hâlâ tatlı şekerdir; yalnızca tanelerinin büyüklüğü değişmiştir.",
 "M'de su yalnızca hâl değiştirmiştir; buz eriyince yine su elde edilir."],
"K'de şeker tanelerinin boyutu küçülmüş ama tadı ve rengi korunmuştur; M'de su donmuştur. Bu iki olayda maddeler kimliğini korur. L'de mıknatısa yapışan gri demir tozu, mıknatısa yapışmayan kızıl-kahverengi bir toza dönüşmüştür; N'de karbonat ve sirkeden yeni bir gaz oluşmuştur. Ayırt edici özellikleri değişen L ve N'de kimyasal değişim olmuştur.","P32")
# 48
GEM["P33"]=("""Four square panels side by side showing the stages of paper recycling in a small workshop, straight side view, same scale. Panel 1: a pile of used newspapers and office paper being torn and shredded into small strips into a plastic tub. Panel 2: the paper strips soaking in water in the tub and being mixed into a grey wet pulp with a hand mixer. Panel 3: a rectangular wooden frame with a fine mesh screen lifted out of the pulp tub, a thin even layer of pulp on the screen, water dripping. Panel 4: several new sheets of rough grey recycled paper hanging on a clothes line to dry. No faces, no text, no numbers.""",["1","2","3","4"])
q("surec_siralama","görselli","zor",
"Bir okulun çevre kulübü, kullanılmış kâğıtlardan yeni kâğıt üretiyor ve basamakları sırasıyla fotoğraflıyor.\n\n**Fotoğraflardaki geri dönüşüm basamaklarında gerçekleşen değişimler için aşağıdakilerden hangisi doğrudur?**",
["Basamakların hepsinde fiziksel değişim olur; kâğıt lifleri kimliğini korur.",
 "Basamakların hepsinde kimyasal değişim olur; sonunda yeni bir madde elde edilir.",
 "Yalnız 2. basamakta kimyasal değişim olur; kâğıt suyla tepkimeye girer.",
 "Yalnız 4. basamakta kimyasal değişim olur; kâğıt kururken yeni madde oluşur."],
[None,"Kâğıdın biçimi ve görünüşü değişse de lifler kâğıt olarak kalır; yeni madde oluşmaz.",
 "Kâğıt suyla karışıp hamur olur ama suyla tepkimeye girmez; su buharlaşınca lifler geri kalır.",
 "Kuruma, kâğıttaki suyun buharlaşmasıdır; bu bir hâl değişimi, yani fizikseldir."],
"1. basamakta kâğıt parçalanır, 2. basamakta suyla karıştırılıp hamur yapılır, 3. basamakta elek üzerinde süzülür, 4. basamakta kurutulur. Bütün basamaklarda kâğıt liflerinin biçimi, büyüklüğü ya da içindeki su miktarı değişir; lifler kâğıt olmayı sürdürür. Bu süreçte yeni bir madde oluşmadığı için değişimlerin hepsi fizikseldir.","P33")
# 49
def _erimecift(ax):
    x=np.arange(3); a=[232,1085,801]; b=[232,1326,801]
    ax.bar(x-.2,a,.4,color="#90caf9",ec="#333",label="İşlemden önce"); ax.bar(x+.2,b,.4,color="#ffcc80",ec="#333",label="İşlemden sonra")
    for i in range(3):
        ax.text(i-.2,a[i]+20,str(a[i]),ha="center",fontsize=9); ax.text(i+.2,b[i]+20,str(b[i]),ha="center",fontsize=9)
    ax.set_xticks(x); ax.set_xticklabels(["K","L","M"]); ax.set_xlabel("Örnek"); ax.set_ylabel("Erime sıcaklığı (°C)"); ax.set_ylim(0,1500)
    ax.legend(fontsize=8.5,loc="lower center",bbox_to_anchor=(.5,1.0),ncol=2,frameon=False); ax.spines[["top","right"]].set_visible(False)
CIZ["P75"]=(_erimecift,(5.2,3))
q("dy","grafikli","orta",
"Bir malzeme laboratuvarında üç saf örneğe birer işlem uygulanıyor: K eritilip çubuk biçiminde dökülüyor, L açık havada uzun süre ısıtılıyor, M öğütülüyor. Örneklerin işlemden önceki ve sonraki erime sıcaklıkları grafikte verilmiştir.\n• K'nin biçimi değişse de kimliği korunmuştur.\n• L'de başlangıçtakinden farklı bir madde oluşmuştur.\n• M'nin taneleri küçüldüğü için erime sıcaklığı da değişmiştir.\n\n**İfadelerin doğru (D) ve yanlış (Y) sıralaması hangisidir?**",
["D, D, Y","D, Y, Y","Y, D, D","D, D, D"],
[None,"L'nin erime sıcaklığındaki artışı ısınmanın sonucu sanmıştır; bu özellik maddeye özgüdür.",
 "K'nin biçim değişikliğini kimlik değişimi saymış, eşit çubukları kullanmamıştır.",
 "M'nin iki çubuğunun da 801 °C'yi gösterdiğini gözden kaçırmıştır."],
"Erime sıcaklığı saf maddeler için ayırt edici bir özelliktir; değişmemişse maddenin kimliği korunmuştur. K'de değer 232 °C'de kalmıştır (D). L'de 1085 °C'den 1326 °C'ye çıkması yeni bir madde oluştuğunu gösterir (D). M'de değer 801 °C'dir ve öğütme bunu değiştirmemiştir (Y).","P75",kurgu="KG3",islev="Öğrenci örneklerin iki durumdaki erime sıcaklığı bilgisini yalnız görselden alır.",sira=True,dogru="D, D, Y")
# 50
def _kagitserit(ax):
    for i,(et,bant) in enumerate([("1. Başlangıç",[(1.0,"#212121")]),("2. Su yükselince",[(1.9,"#e53935"),(2.7,"#fdd835"),(3.5,"#1e88e5")])]):
        x=i*2.6; ax.add_patch(Rectangle((x,.2),1.2,4.2,fc="#fffdf5",ec="#555",lw=1.3)); ax.plot([x+.1,x+1.1],[.75,.75],c="#999",ls="--",lw=1)
        for y,c in bant: ax.add_patch(mp.Ellipse((x+.6,y),.55 if i==0 else .9,.35,fc=c,ec="none"))
        ax.text(x+.6,-.1,et,ha="center",va="top",fontsize=9.5,weight="bold")
    ax.annotate("",(2.45,2.3),(1.4,2.3),arrowprops=dict(arrowstyle="-|>",lw=1.8,color="#555"))
    ax.add_patch(Rectangle((5.6,.2),1.5,1.7,fc="white",ec="#455a64",lw=1.4)); ax.add_patch(Rectangle((5.6,.2),1.5,1.1,fc="#212121",ec="none"))
    ax.annotate("",(5.45,2.0),(3.95,2.6),arrowprops=dict(arrowstyle="-|>",lw=1.8,color="#555"))
    ax.text(6.35,2.65,"Üç renk kesilip\naynı suda bekletiliyor",ha="center",va="center",fontsize=8.5)
    ax.text(6.35,-.1,"3. Son durum",ha="center",va="top",fontsize=9.5,weight="bold")
    ax.set_xlim(-.2,7.9); ax.set_ylim(-.6,4.6); ax.set_aspect("equal"); ax.axis("off")
CIZ["P76"]=(_kagitserit,(5.4,3.4))
q("deney_yorumlama","görselli","zor",
"Selim, kâğıt şeridin alt ucuna siyah keçeli kalemle bir nokta koyup şeridin ucunu suya değdiriyor. Su kâğıtta yükseldikten sonra gördüklerini ve ardından yaptığı işlemin sonucunu çiziyor. Arkadaşı, \"Başta olmayan renkler ortaya çıktığına göre yeni maddeler oluşmuştur.\" diyor.\n\n**Selim'in son adımdaki gözlemi neyi gösterir?**",
["Renkli maddeler mürekkepte baştan beri vardı; su onları birbirinden ayırdı.",
 "Siyah mürekkep suyla tepkimeye girip üç yeni maddeye dönüştü.",
 "Renkli maddeler tepkimeye girip ilk mürekkebi yeniden oluşturdu.",
 "Kâğıt mürekkebi emdi; renkler kâğıdın kendi yapısından geldi."],
[None,"Yeni renk görülmesini yeni madde kanıtı saymıştır; renkler bir araya gelince siyah geri gelmiştir.",
 "Karışmayı tepkime sanmıştır; renkli maddeler suda yalnızca bir araya gelmiştir.",
 "Renklerin kaynağını kâğıt sanmıştır; kâğıdın mürekkep değmeyen bölümleri beyazdır."],
"Siyah mürekkep, farklı renkli maddelerin karışımıdır. Su kâğıtta yükselirken bu maddeleri farklı uzaklıklara taşımış ve kırmızı, sarı, mavi bölgeler görünmüştür. Son adımda üç renk aynı suda yeniden siyah verdiğine göre maddelerin kimliği değişmemiştir; olay bir ayrılmadır, yani fiziksel değişimdir.","P76",kurgu="KG3",islev="Öğrenci şeritteki renk bölgeleri ve son kaptaki renk bilgisini yalnız görselden alır.")

# ===================== OYSS =====================
def o(tip,z,k,p,g=None):
    d=dict(tip=tip,z=z,k=k,p=p)
    if g: d["g"]=g
    O.append(d)
# O1 — deney tasarlatan
GEM["P36"]=("""One panel: materials neatly laid out on a school laboratory table, seen from slightly above. Four identical empty glass test tubes in a wooden rack, four identical shiny new iron nails, a beaker of tap water, a small bottle of yellow cooking oil, a small dish of white drying crystals, a few rubber stoppers, a piece of cotton wool, and a small beaker of salty water with a few salt crystals beside it. No people, no text, no numbers.""",["Malzemeler"])
o("deney_tasarimi","zor",
"Görseldeki malzemeleri kullanan bir öğrenci, \"Demirin paslanması için hem hava hem su gerekir.\" hipotezini sınayacaktır. Beyaz kristaller havadaki nemi çeker; yağ, suyun yüzeyini kaplayarak havayla temasını keser. Beherdeki su kaynatılıp soğutulmuş, böylece içindeki hava uzaklaştırılmıştır.",
[("Hipotezi sınamak için en az üç tüp hazırlayınız. Her tüpte çivinin hangi ortamda bulunacağını yazınız.","1. tüp: kuru hava (beyaz kristaller ve pamuk, ağzı tıkalı). 2. tüp: havası alınmış (kaynatılmış) su ve üstünde yağ katmanı, ağzı tıkalı. 3. tüp: hem su hem hava (çivinin yarısı suda, ağzı açık).",3,
  "Üç ortamı doğru kurup birinde havanın ya da suyun nasıl uzaklaştırıldığını açıklamayan cevap 2 puan; yalnız iki ortam kuran cevap 1 puan."),
 ("Deneyde sabit tutulması gereken iki değişken yazınız.","Çivilerin özdeş olması (aynı boy, aynı demir), bekleme süresi, ortam sıcaklığı, tüplerin büyüklüğü.",2,
  "Sabit tutulması gerekenlerden yalnız birini yazan cevap 1 puan."),
 ("Bir hafta sonra hangi sonuç hipotezi destekler? Paslanmanın değişim türünü gerekçesiyle yazınız.","Yalnız su ve havanın birlikte bulunduğu 3. tüpteki çivinin paslanması hipotezi destekler. Paslanma kimyasal değişimdir, çünkü demirden farklı özellikte yeni bir madde (pas) oluşur.",2,
  "Beklenen sonucu doğru yazıp değişim türünü gerekçesiz veren cevap 1 puan.")],"P36")
# O2
CIZ["P37"]=model([("A",dag([("O2",6)],seed=51,g=3),"Önce"),("A'",dizi("O2",3,3)[:6],"Sonra"),("B",dag([("C",3),("O2",3)],seed=53,g=3),"Önce"),("B'",dizi("CO2",3,1),"Sonra")],
   ok_=[0,2],lejant=[("O","Oksijen"),("C","Karbon")],gen=(6,2.6))
o("model_benzetme","orta",
"Modelde iki olay gösterilmiştir: A → A' olayında oksijen gazı çok soğutulmuş, B → B' olayında kömür (karbon) yanmıştır.",
[("Hangi olay fiziksel, hangisi kimyasal değişimdir? Modeldeki taneciklere dayanarak açıklayınız.","A → A' fizikseldir: önce ve sonra aynı oksijen molekülleri vardır, yalnızca dizilişleri düzenli hâle gelmiştir. B → B' kimyasaldır: karbon atomları ve oksijen molekülleri yeniden düzenlenerek önceden olmayan karbondioksit molekülleri oluşmuştur.",3,
  "İki olayın türünü doğru yazıp yalnız birini taneciklerle açıklayan cevap 2 puan; türleri gerekçesiz doğru veren cevap 1 puan."),
 ("B ve B' kutularındaki karbon ve oksijen atomlarını sayarak karşılaştırınız. Bu karşılaştırma kimyasal değişim hakkında neyi gösterir?","B'de 3 karbon ve 6 oksijen, B''de de 3 karbon ve 6 oksijen atomu vardır. Kimyasal değişimde atomlar yok olmaz ve yeni atom oluşmaz; yalnızca yeniden düzenlenir.",2,
  "Sayıları doğru verip sonucu yazmayan cevap 1 puan."),
 ("A' kutusundaki madde yeniden ısıtıldığında elde edilecek maddeyi nedeniyle yazınız.","Yeniden oksijen gazı elde edilir; çünkü soğutma sırasında moleküllerin yapısı değişmemiştir, olay fiziksel değişimdir ve tersine döndürülebilir.",2,
  "\"Oksijen gazı\" deyip gerekçe yazmayan cevap 1 puan.")],"P37")
# O3
GEM["P38"]=("""Three panels side by side, straight side view, same scale, white background. Panel 1: an unused wooden matchstick with a red head lying on a small white ceramic dish. Panel 2: the same matchstick held by tweezers (no hand visible) burning with a bright yellow flame and a thin wisp of grey smoke. Panel 3: the burnt matchstick lying on the dish: the head is gone, the wooden stick is black, curled and thin, with a little grey ash next to it. No text, no numbers.""",["1","2","3"])
o("deney_yorumlama","kolay",
"Görsellerde bir kibrit çöpünün yakılmadan önceki, yanarken ve yandıktan sonraki hâli gösterilmiştir.",
[("2. görselde kimyasal değişim olduğunu gösteren iki gözlem yazınız.","Işık ve ısı veren alev oluşması; duman çıkması (yeni bir maddenin oluşması).",2,
  "Yalnız bir gözlem yazan cevap 1 puan."),
 ("3. görseldeki siyah kalıntı ve kül, kibrit çöpünün ufalanmış parçaları mıdır? Açıklayınız.","Hayır; bunlar yanma sırasında oluşan, tahtadan farklı özellikte yeni maddelerdir. Tahta oksijenle tepkimeye girerek kömürleşmiş ve kül, duman, gazlar oluşmuştur.",2,
  "\"Hayır\" deyip yeni madde oluştuğunu söylemeyen cevap 1 puan."),
 ("Kibrit çöpünü yakmak yerine ikiye kırsaydınız hangi tür değişim olurdu? Gerekçesiyle yazınız.","Fiziksel değişim olurdu; parçaların ikisi de yine tahtadır, yalnızca biçim ve büyüklük değişir, yeni madde oluşmaz.",2,
  "Türü doğru yazıp gerekçe vermeyen cevap 1 puan.")],"P38")
# O4
CIZ["P39"]=tablo(["Olay","Gözlem"],
   [["Çikolata güneşte bırakıldı.","Yumuşayıp akışkan hâle geldi; buzdolabında yeniden katılaştı."],
    ["Muz bir hafta bekletildi.","Kabuğu kahverengi lekelerle kaplandı, kokusu değişti."],
    ["Sabun suda karıştırıldı.","Köpük oluştu; su buharlaşınca kapta sabun kaldı."],
    ["Bakır tel alevde ısıtıldı.","Telin yüzeyi siyah bir tabakayla kaplandı; tabaka kazınınca dökülen toz bakır değildi."]],gen=(6,2.6))
o("veri_yorumlama","orta",
"Bir öğrenci evde dört olayı gözlemleyip tabloya yazmıştır.",
[("Tablodaki olayları fiziksel ve kimyasal değişim olarak sınıflandırınız.","Fiziksel: çikolatanın erimesi, sabunun suda karışması. Kimyasal: muzun kararması, bakır telin siyahlaşması.",2,
  "Dört olaydan üçünü doğru sınıflandıran cevap 1 puan."),
 ("Bakır tel olayının kimyasal değişim olduğunu gösteren tablodaki kanıtı yazınız.","Telin yüzeyinde oluşan siyah tabakadan kazınan tozun bakır olmaması; yani bakırdan farklı yeni bir madde oluşmuştur.",2,
  "Siyah renk değişimini kanıt olarak yazıp tozun bakır olmadığını kullanmayan cevap 1 puan (renk değişimi tek başına kanıt değildir)."),
 ("Çikolata ve sabun olaylarının fiziksel değişim olduğunu gösteren gözlemleri tablodan bularak yazınız.","Çikolata buzdolabında yeniden katılaşıp çikolata olarak kalmıştır; sabun suyu buharlaşınca kapta yine sabun kalmıştır. İki olayda da maddeler kimliğini korumuştur.",3,
  "İki olay için de doğru gözlemi yazıp kimliğin korunduğu sonucunu belirtmeyen cevap 2 puan; yalnız bir olay için doğru gözlem yazan cevap 1 puan.")],"P39")
# O5
GEM["P40"]=("""Four panels side by side showing stages of making a cake in a home kitchen, same scale, straight side view. Panel 1: separate bowls of white flour, white sugar crystals, two raw eggs in their shells and a glass of milk on the counter. Panel 2: all ingredients being stirred together with a whisk into a smooth pale yellow liquid batter in a big bowl. Panel 3: the batter poured into a round cake tin, sitting in a hot oven with a glowing heating element. Panel 4: the finished cake on a plate, risen high and spongy, with a golden-brown crust, one slice cut out showing small air holes inside. No faces, no text, no numbers.""",["1","2","3","4"])
o("surec_siralama","orta",
"Fotoğraflarda kek yapımının aşamaları sırasıyla gösterilmiştir.",
[("Hangi aşamalar arasında kimyasal değişim gerçekleşmiştir? Fotoğraflardaki iki ipucuyla açıklayınız.","3. aşamadan 4. aşamaya geçerken (fırında pişme sırasında): kek kabarmış ve içinde gaz boşlukları oluşmuş, kabuğu altın kahverengiye dönmüştür; bu ipuçları yeni maddelerin oluştuğunu gösterir.",3,
  "Doğru aşamayı bulup bir ipucu yazan cevap 2 puan; yalnız doğru aşamayı yazan cevap 1 puan."),
 ("1. aşamadan 2. aşamaya geçişteki değişimin türünü yazıp gerekçelendiriniz.","Fiziksel değişimdir; malzemeler karıştırılmış, şeker hamurda çözünmüştür ama hiçbir malzeme yeni bir maddeye dönüşmemiştir.",2,
  "Türü doğru verip gerekçeyi yeni madde oluşmamasına dayandırmayan cevap 1 puan."),
 ("Pişmiş kekin yeniden un, şeker, yumurta ve süte ayrılıp ayrılamayacağını değişimin türüyle ilişkilendirerek açıklayınız.","Ayrılamaz; pişme sırasında malzemeler tepkimeye girerek kekin yapısını oluşturan yeni maddeler meydana gelmiştir. Kimyasal değişimde başlangıçtaki maddeler basit yöntemlerle geri elde edilemez.",2,
  "\"Ayrılamaz\" deyip yeni madde oluşumunu gerekçe göstermeyen cevap 1 puan.")],"P40")
# O6
CIZ["P41"]=_cizgi_tek([0,10,20,30,40,50],[60,55,50,45,40,35],"Zaman (dk)","Mumun kütlesi (g)",renk="#ef6c00",ylim=(0,65))
o("hata_bulma","zor",
"Bir öğrenci, terazinin üzerindeki tabakta yanan bir mumun kütlesini 10 dakikada bir ölçüp grafiği çizmiştir. Ardından \"Mumun kütlesi azaldığına göre mumun bir kısmı yok olmuştur.\" sonucuna varmıştır.",
[("Mumun kütlesinin 50 dakikada kaç gram azaldığını grafikten yararlanarak bulunuz.","25 g (60 g'dan 35 g'a).",1,
  "Bu madde tam ya da sıfır puanlanır."),
 ("Öğrencinin sonucundaki hatayı açıklayınız. Kaybolan kütle nereye gitmiştir?","Madde yok olmaz. Mum yanarken havadaki oksijenle tepkimeye girerek karbondioksit ve su buharı gibi gazlara dönüşmüştür; bu gazlar havaya karıştığı için terazide ölçülmemiştir.",3,
  "Maddenin yok olmadığını ve gazlara dönüştüğünü yazıp oksijenle tepkimeden söz etmeyen cevap 2 puan; yalnız \"mum yok olmaz\" diyen cevap 1 puan."),
 ("Mumdaki erime ile yanma arasındaki farkı değişim türleri bakımından açıklayınız.","Erime fiziksel değişimdir: eriyen mum soğuyunca yeniden katı mum olur. Yanma kimyasal değişimdir: mum yeni maddelere (gazlara) dönüşür ve geri elde edilemez.",3,
  "Erime ve yanmanın türlerini doğru verip yalnız birini gerekçelendiren cevap 2 puan; türleri gerekçesiz veren cevap 1 puan.")],"P41")
# O7 — deney tasarlatan
o("deney_tasarimi","orta",
"Bir pastanede çalışan çırak, \"Çikolatanın erimesi kimyasal bir değişimdir, çünkü katı çikolata sıvıya dönüşüyor.\" diyor. Usta, bu düşüncenin yanlış olduğunu bir deneyle göstermesini istiyor.",
[("Çırağın düşüncesini sınamak için kurulabilecek bir deneyin adımlarını yazınız.","1) Bir parça çikolatayı tartmak ve görünüşünü, kokusunu not etmek. 2) Çikolatayı benmari usulü ılık suyun üzerinde eritmek. 3) Eriyen çikolatayı bir kalıba döküp buzdolabında soğutmak. 4) Katılaşan çikolatanın görünüşünü, kokusunu ve kütlesini başlangıçtakiyle karşılaştırmak.",3,
  "Eritme ve yeniden soğutma adımlarını yazıp karşılaştırma adımını yazmayan cevap 2 puan; yalnız eritme adımını yazan cevap 1 puan."),
 ("Çırağın düşüncesinin yanlış olduğunu gösterecek deney sonucunu yazınız.","Soğuyan çikolatanın yine çikolata olması: tadı, kokusu ve görünüşü başlangıçtakiyle aynıdır; yeni madde oluşmamıştır. Bu, erimenin fiziksel değişim olduğunu gösterir.",2,
  "Sonucu yazıp bunun fiziksel değişim anlamına geldiğini belirtmeyen cevap 1 puan."),
 ("Çırağın akıl yürütmesindeki hatayı açıklayınız.","Hâl değişimini (katıdan sıvıya geçiş) kimlik değişimi sanmıştır; hâl değişimi fiziksel değişimdir, maddenin kimliği değişmez.",2,
  "Hatayı belirtip hâl değişiminin fiziksel olduğunu söylemeyen cevap 1 puan.")])
# O8
GEM["P42"]=("""Two panels side by side, close-up side view of two identical bicycle chains on old bicycles that were left outside in the rain for one winter, same scale. Panel 1: a chain that was regularly oiled: the metal links are dark grey and shiny with a thin oily film, no rust. Panel 2: a chain that was never oiled: the links are covered with orange-brown flaky rust, some rust powder fallen on the ground below. No people, no text, no numbers.""",["1 · Yağlanan zincir","2 · Yağlanmayan zincir"])
o("neden_sonuc","orta",
"Bir bisiklet tamircisi, kış boyunca dışarıda kalan iki bisikletin zincirlerini karşılaştırıyor. Zincirlerden biri düzenli olarak yağlanmış, diğeri hiç yağlanmamıştır.",
[("2. zincirde gerçekleşen değişim hangi türdendir? Görseldeki gözlemlerle gerekçelendiriniz.","Kimyasal değişimdir; zincirin yüzeyinde demirden farklı renkte (turuncu-kahverengi), ufalanan yeni bir madde (pas) oluşmuştur.",2,
  "Türü doğru verip gözleme dayanmayan cevap 1 puan."),
 ("Yağın 1. zinciri paslanmaktan nasıl koruduğunu açıklayınız.","Yağ, metalin yüzeyini ince bir katmanla kaplayarak su ve havayla temasını keser; paslanma için gereken su ve hava metale ulaşamaz.",2,
  "Yağın kaplama yaptığını yazıp su ve havayla teması kestiğini belirtmeyen cevap 1 puan."),
 ("Tamircinin paslanmış zinciri zımparalayarak parlatması pası yeniden demire çevirir mi? Açıklayınız.","Çevirmez; zımpara pası yalnızca yüzeyden kazıyıp uzaklaştırır. Pas demirden farklı yeni bir maddedir; kazınan pas tozu demir değildir ve zincirdeki demir de incelmiş olur.",3,
  "\"Çevirmez\" deyip pasın yeni madde olduğunu yazan ama demirin azaldığını belirtmeyen cevap 2 puan; yalnız \"çevirmez\" diyen cevap 1 puan.")],"P42")
# O9
CIZ["P43"]=iki_sutun(["Suyun donması","Yumurtanın haşlanması","Kâğıdın katlanması","Şekerin suda çözünmesi"],["Odunun yanması","Tuzun öğütülmesi","Sütün ekşimesi","Demirin paslanması"],"Fiziksel değişim","Kimyasal değişim")
o("hata_bulma","orta",
"Bir öğrenci sekiz olayı fiziksel ve kimyasal değişim olarak iki sütuna ayırmıştır. Öğretmeni, iki olayın yanlış sütunda olduğunu söylüyor.",
[("Yanlış sütuna yazılan iki olayı bulunuz.","Yumurtanın haşlanması (kimyasal olmalı) ve tuzun öğütülmesi (fiziksel olmalı).",2,
  "İki olaydan yalnız birini doğru bulan cevap 1 puan."),
 ("Bulduğunuz her olayın neden diğer sütunda olması gerektiğini açıklayınız.","Yumurta haşlanınca akı ve sarısı katılaşır, özellikleri kalıcı olarak değişir; yeni maddeler oluşur, bu kimyasal değişimdir. Tuz öğütülünce yalnızca tanecik büyüklüğü küçülür, tuz yine tuzdur; bu fiziksel değişimdir.",3,
  "İki olayı da doğru açıklayan ama yeni madde ölçütünü kullanmayan cevap 2 puan; yalnız bir olayı doğru açıklayan cevap 1 puan."),
 ("Öğrencinin yumurtayı fiziksel değişim sütununa yazmasına yol açmış olabilecek kavram yanılgısını açıklayınız.","Yumurtanın yalnızca ısıyla katılaştığını, yani hâl değiştirdiğini sanmıştır. Oysa haşlanmış yumurta soğuyunca sıvı hâle dönmez; değişim hâl değişimi değil kimyasaldır.",2,
  "Hâl değişimiyle karıştırıldığını belirtip haşlanmış yumurtanın geri dönmediğini yazmayan cevap 1 puan.")],"P43")
# O10
GEM["P44"]=("""Two panels side by side showing two slices from the same green apple on white saucers, photographed one hour after cutting, same scale, straight top view. Panel 1: the slice was brushed with lemon juice (a cut lemon half lies beside the saucer); its flesh is still pale cream-white. Panel 2: the slice was left untreated; its flesh has turned clearly brown. No people, no text, no numbers, no clocks.""",["1 · Limon suyu sürülmüş","2 · Hiçbir şey sürülmemiş"])
o("deney_yorumlama","orta",
"Bir mutfak blogu yazarı, aynı elmadan kestiği iki dilimden birine limon suyu sürüyor, diğerine hiçbir şey sürmüyor. Bir saat sonra dilimleri fotoğraflıyor.",
[("Bu deneyin bağımsız ve bağımlı değişkenlerini yazınız.","Bağımsız: dilime limon suyu sürülüp sürülmemesi. Bağımlı: dilimin kararma (kahverengileşme) durumu.",2,
  "Değişkenlerden yalnız birini doğru yazan cevap 1 puan."),
 ("2. dilimde gözlenen değişimin türünü yazınız ve gerekçelendiriniz.","Kimyasal değişimdir; elmanın kesik yüzeyi havadaki oksijenle tepkimeye girerek elmada olmayan kahverengi maddeler oluşturmuştur.",2,
  "Türü doğru yazıp oksijenle tepkimeden ya da yeni maddeden söz etmeyen cevap 1 puan."),
 ("Limon suyunun etkisini fotoğraflara dayanarak yazınız ve bu sonucun güvenilirliğini artıracak önerilerinizi belirtiniz.","Limon suyu sürülen dilim kararmamıştır; limon suyu kararmayı yavaşlatmıştır. Güvenilirlik için deney farklı elmalarla ve birden çok dilimle tekrarlanmalı, dilimler aynı büyüklükte kesilip aynı ortamda bekletilmelidir.",3,
  "Sonucu doğru yazıp güvenilirlik için tek bir öneri veren cevap 2 puan; yalnız sonucu yazan cevap 1 puan.")],"P44")
# O11
CIZ["P45"]=akis2(["Süt kaynatılır.","Süt ılıyana kadar soğutulur.","Süte bir kaşık yoğurt karıştırılır.","Süt bir gece sıcak tutulur, yoğurt oluşur.","Yoğurt kâselere bölünür."])
o("surec_siralama","kolay",
"Şemada evde yoğurt yapımının basamakları sırasıyla gösterilmiştir.",
[("Şemadaki basamaklardan hangisinde kimyasal değişim gerçekleşir? Gerekçesiyle yazınız.","4. basamakta; yoğurttaki canlı mayalar sütteki şekeri başka maddelere dönüştürür, süt ekşiyip kıvamlanarak yoğurt olur. Yeni maddeler oluşur.",3,
  "Doğru basamağı bulup yeni madde oluşumunu gerekçe göstermeyen cevap 2 puan; yanlış basamakla birlikte doğru basamağı da yazan cevap 1 puan."),
 ("1 ve 2. basamaklarda sütte hangi tür değişim olur? Açıklayınız.","Fiziksel değişim; sütün yalnızca sıcaklığı artar ve azalır (kaynarken bir miktar su buharlaşır), süt yine süttür.",2,
  "Türü doğru yazıp gerekçe vermeyen cevap 1 puan."),
 ("5. basamakta yoğurdun kâselere bölünmesinin neden kimyasal değişim sayılmadığını açıklayınız.","Yoğurt yalnızca küçük parçalara ayrılır; her kâsedeki yoğurt aynı maddedir, yeni madde oluşmaz.",2,
  "\"Yeni madde oluşmaz\" ifadesini kullanmadan yalnız \"bölünür\" diyen cevap 1 puan.")],"P45")
# O12
o("gorus_degerlendirme","zor",
"Üç öğrenci fiziksel ve kimyasal değişimi nasıl ayırt edeceklerini tartışıyor.\nAli: \"Geri döndürülebilen değişim fiziksel, geri döndürülemeyen kimyasaldır.\"\nNisa: \"Isı alınan ya da verilen her değişim kimyasaldır.\"\nMelek: \"Yeni madde oluşan değişim kimyasal, oluşmayan fizikseldir.\"",
[("Ölçütü her durumda doğru sonuç veren öğrenciyi gerekçesiyle yazınız.","Melek'in ölçütü; fiziksel ve kimyasal değişimi kesin olarak ayıran özellik yeni madde oluşup oluşmamasıdır.",2,
  "Melek'i seçip gerekçe yazmayan cevap 1 puan."),
 ("Ali'nin ölçütünün hatalı sonuç verdiği bir örnek yazıp açıklayınız.","Camın kırılması: geri döndürülemez ama parçalar yine camdır, yeni madde oluşmaz; bu fiziksel bir değişimdir.",2,
  "Geçerli bir örnek verip neden fiziksel olduğunu açıklamayan cevap 1 puan."),
 ("Nisa'nın ölçütünün hatalı sonuç verdiği bir örnek yazıp açıklayınız.","Buzun erimesi: buz ısı alır ama yine su olur; yeni madde oluşmadığı için fiziksel değişimdir.",2,
  "Geçerli bir örnek verip neden fiziksel olduğunu açıklamayan cevap 1 puan.")])
# O13 — deney tasarlatan
GEM["P46"]=("""One panel: materials on a kitchen counter seen from slightly above: a small stainless steel saucepan, a bowl of white granulated sugar with a measuring spoon, a small electric hot plate, a wooden spoon, a white ceramic plate, oven mitts and safety goggles. Nothing else. No people, no text, no numbers.""",["Malzemeler"])
o("deney_tasarimi","zor",
"Bir öğrenci, fotoğraftaki malzemelerle şekeri ısıtarak aynı maddede önce fiziksel, sonra kimyasal değişim olduğunu göstermek istiyor. Deneyi bir yetişkin gözetiminde yapacaktır.",
[("Deneyin adımlarını ve her adımda neyi gözleyeceğinizi yazınız.","1) Şekeri tencereye koyup kısık ateşte ısıtmak; önce şekerin eriyip renksiz sıvıya dönüştüğünü gözlemek. 2) Bir kaşık erimiş şekeri hemen tabağa alıp soğumasını beklemek; yeniden katılaştığını görmek. 3) Isıtmaya devam etmek; rengin sarı-kahverengiye döndüğünü ve karamel kokusunu gözlemek. 4) Isıtma sürerse kararma ve yanık kokusunu not etmek.",3,
  "Erime ve renk-koku değişimi adımlarını yazıp karşılaştırma için örnek alma adımını yazmayan cevap 2 puan; yalnız ısıtma adımını yazan cevap 1 puan."),
 ("Hangi gözlem fiziksel değişimi, hangi gözlem kimyasal değişimi gösterir? Açıklayınız.","Erimiş şekerin soğuyunca yeniden şeker kristali gibi katılaşması fiziksel değişimi gösterir. Rengin kahverengiye dönmesi ve şekerde olmayan karamel ya da yanık kokusunun çıkması yeni madde oluştuğunu, yani kimyasal değişimi gösterir.",2,
  "İki değişimden yalnız birinin gözlemini doğru yazan cevap 1 puan."),
 ("Bu deneyde alınması gereken iki güvenlik önlemini yazınız.","Fırın eldiveni ve koruyucu gözlük kullanmak; erimiş şeker çok sıcak olduğu için ona dokunmamak; ocağı kısık ateşte kullanmak ve deneyi yetişkin gözetiminde yapmak.",2,
  "Yalnız bir güvenlik önlemi yazan cevap 1 puan.")],"P46")
# O14
CIZ["P47"]=tablo(["Deney","Başlangıç","İşlem","Sonuçta kapta kalan"],
   [["1","20 g beyaz şeker","Suda çözülüp su buharlaştırıldı.","20 g beyaz, tatlı kristal"],
    ["2","20 g beyaz şeker","Tavada uzun süre ısıtıldı.","14 g siyah, acı katı"],
    ["3","20 g buz","Kapalı kapta eritildi.","20 g su"]],gen=(6,2.0))
o("karsilastirma","zor",
"Bir öğrenci üç deneyde başlangıçtaki maddeleri ve deney sonunda kapta kalanları tabloya yazmıştır. Not: laboratuvarda maddelerin tadına bakılmaz; tat bilgisi kaynak kitaptan alınmıştır.",
[("Hangi deneyde kimyasal değişim olmuştur? Tablodan iki kanıt yazınız.","2. deneyde; kalan katı siyah renklidir ve acıdır, yani şekerin özelliklerini taşımaz. Başlangıçtaki maddeden farklı yeni bir madde oluşmuştur.",2,
  "Doğru deneyi bulup tek kanıt yazan cevap 1 puan."),
 ("1. deneyde şekerin kimliğinin değişmediğini gösteren bilgileri tablodan bularak yazınız.","Su buharlaştırılınca yine 20 g beyaz ve tatlı kristal elde edilmiştir; şeker özelliklerini ve miktarını korumuştur.",2,
  "Kristallerin özelliklerini ya da kütlenin aynı kaldığını yazıp ikisini birlikte kullanmayan cevap 1 puan."),
 ("2. deneyde kütlenin 20 g'dan 14 g'a inmesini açıklayınız. Madde yok olmuş mudur?","Madde yok olmamıştır; ısıtma sırasında şeker yeni maddelere dönüşmüş, bunların bir kısmı gaz ve buhar olarak tavadan havaya karışmıştır. Kapta yalnız siyah katı kalmıştır.",3,
  "Gaz çıkışını belirtip maddenin yok olmadığını açıkça yazmayan cevap 2 puan; yalnız \"madde yok olmaz\" diyen cevap 1 puan.")],"P47")
# O15
GEM["P48"]=("""Two panels side by side in a garden, same scale, straight side view. Panel 1: a wooden garden compost box freshly filled with green and brown fallen leaves, vegetable peels, apple cores and small twigs, all clearly recognisable. Panel 2: the same compost box months later: the contents have become a dark brown-black, crumbly, soil-like material, the leaves and peels no longer recognisable, a few earthworms visible, a garden shovel stuck in it. No people, no text, no numbers.""",["1 · Sonbahar","2 · İlkbahar"])
o("neden_sonuc","kolay",
"Bir bahçıvan, sonbaharda dökülen yaprakları ve meyve-sebze kabuklarını kompost kutusuna dolduruyor. Fotoğraflarda kutunun sonbahardaki ve ilkbahardaki görünümü verilmiştir.",
[("İlkbahardaki fotoğrafta, kutudaki maddelerin kimliğinin değiştiğini gösteren iki gözlem yazınız.","Yapraklar ve kabuklar artık tanınmıyor; renk koyu kahverengi-siyaha dönmüş ve madde toprağa benzer ufalanan bir yapı kazanmıştır.",2,
  "Yalnız bir gözlem yazan cevap 1 puan."),
 ("Kompost oluşumu hangi tür değişimdir? Gerekçesiyle yazınız.","Kimyasal değişimdir; yaprak ve kabuklar çürüyerek, başlangıçta olmayan ve farklı özelliklere sahip yeni maddelere dönüşmüştür.",2,
  "Türü doğru verip gerekçe yazmayan cevap 1 puan."),
 ("Bahçıvan yaprakları kutuya koymadan önce makasla küçük parçalara kesseydi bu kesme işlemi hangi tür değişim olurdu? Açıklayınız.","Fiziksel değişim olurdu; yapraklar yalnızca küçülür, yine yapraktır ve yeni madde oluşmaz.",2,
  "Türü doğru verip gerekçe yazmayan cevap 1 puan.")],"P48")
