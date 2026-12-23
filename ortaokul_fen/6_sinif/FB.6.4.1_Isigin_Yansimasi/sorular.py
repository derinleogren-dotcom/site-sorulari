from ciz import *
KOD="FB.6.4.1"; AD="Işığın farklı yüzeylerdeki yansıma olaylarına ilişkin bilimsel çıkarım yapabilme"
# ---- yardımcı çizimler (ışın izleme, tablo)
import matplotlib.pyplot as plt
KI="#c62828"; MA="#1565c0"
T=[]; O=[]; CIZ={}; GEM={}
def t(tip,kalip,kurgu,z,k,s,cel,coz,g=None,islev=None,d=None,baglam=True):
    """d None: ilk şık doğru, kurucu karıştırır; d verilirse şık sırası korunur."""
    c=list(cel); c.insert(d or 0,None)
    x=dict(tip=tip,kalip=kalip,kurgu=kurgu,z=z,k=k,s=s,cel=c,coz=coz,baglam=baglam)
    if d is not None: x.update(sira=True,dogru=s[d])
    if g: x["g"]=g; x["islev"]=islev
    T.append(x)
def o(tip,z,k,p,g=None,islev=None):
    x=dict(tip=tip,z=z,k=k,p=p)
    if g: x["g"]=g; x["islev"]=islev
    O.append(x)
def tab(bas,sat,gen,fs=10,en=None):
    def f(ax):
        ax.axis("off"); tb=ax.table(cellText=sat,colLabels=bas,cellLoc="center",bbox=[0,0,1,1],colWidths=en)
        tb.auto_set_font_size(False); tb.set_fontsize(fs)
        for (i,j),c in tb.get_celld().items():
            c.set_edgecolor("#777")
            if i==0: c.set_facecolor("#e3e8ee"); c.set_text_props(weight="bold")
    return (f,gen)
def isin(ax,a,b,c=KI,lw=1.7,yer=.55,ls="-"):
    a=np.array(a,float); b=np.array(b,float); ax.plot([a[0],b[0]],[a[1],b[1]],color=c,lw=lw,ls=ls,solid_capstyle="round")
    m=a+(b-a)*yer; u=(b-a)/np.hypot(*(b-a))
    ax.annotate("",xy=m+u*.12,xytext=m-u*.01,arrowprops=dict(arrowstyle="-|>",color=c,lw=lw,mutation_scale=13,shrinkA=0,shrinkB=0))
def ayna(ax,a,b,yan=-1,c="#333",h=.12,lw=3,adim=.22):
    """a-b yansıtıcı yüz; arka yüz taraması yan yönünde"""
    a=np.array(a,float); b=np.array(b,float); u=(b-a)/np.hypot(*(b-a)); n=np.array([-u[1],u[0]])*yan
    ax.plot([a[0],b[0]],[a[1],b[1]],color=c,lw=lw,solid_capstyle="butt")
    for s in np.arange(adim/2,np.hypot(*(b-a)),adim):
        p=a+u*s; q=p+n*h-u*h*.7; ax.plot([p[0],q[0]],[p[1],q[1]],color="#777",lw=.8)
def aci(ax,m,r,t1,t2,yazi="",c="k",rt=None,fs=11):
    from matplotlib.patches import Arc
    ax.add_patch(Arc(m,2*r,2*r,theta1=t1,theta2=t2,color=c,lw=1.3)); a=np.radians((t1+t2)/2); rt=rt or r*1.45
    if yazi: ax.text(m[0]+rt*np.cos(a),m[1]+rt*np.sin(a),yazi,ha="center",va="center",fontsize=fs,color=c)
def dik(ax,m,s=.14): ax.plot([m[0],m[0]+s,m[0]+s],[m[1]+s,m[1]+s,m[1]],color="k",lw=1)
def normal(ax,m,L=1.6,a=90,c="#555"):
    r=np.radians(a); ax.plot([m[0],m[0]+L*np.cos(r)],[m[1],m[1]+L*np.sin(r)],ls=(0,(5,3)),color=c,lw=1.4)
def yon(a): r=np.radians(a); return np.array([np.cos(r),np.sin(r)])
def carp(pts,p,d):
    """p'den d yönünde giden ışının çoklu doğruyla ilk kesişimi, yansıma yönü ve yerel normal"""
    pts=np.array(pts,float); en=None
    for a,b in zip(pts[:-1],pts[1:]):
        e=b-a; M=np.array([[d[0],-e[0]],[d[1],-e[1]]])
        if abs(np.linalg.det(M))<1e-9: continue
        s,u=np.linalg.solve(M,a-p)
        if s>1e-6 and -1e-9<=u<=1+1e-9 and (en is None or s<en[0]):
            n=np.array([-e[1],e[0]])/np.hypot(*e); en=(s,p+s*d,d-2*np.dot(d,n)*n,n)
    return en[1:] if en else None
def purz(x0,x1,egim,y=0.):
    """verilen eğimlerle (derece) kapanan pürüzlü yüzey noktaları"""
    n=len(egim); dx=(x1-x0)/n; yy=[y]
    for e in egim: yy.append(yy[-1]+dx*np.tan(np.radians(e)))
    yy=np.array(yy); yy-=np.linspace(0,yy[-1]-y,n+1); return np.column_stack([np.linspace(x0,x1,n+1),yy])
def demet(ax,pts,xs,gel=-50,L1=1.5,L2=1.3,c1=KI,c2=MA,cik=True,gir=True):
    """paralel ışın demeti; gel: ışığın gidiş yönü (derece)"""
    d=yon(gel)
    for x in xs:
        h=carp(pts,np.array([x,0.])-d*5,d)
        if h is None: continue
        H,r,_=h
        if gir: isin(ax,H-d*L1,H,c1)
        if cik: isin(ax,H,H+r*L2,c2,yer=.7)
def yuz(ax,pts,h=.28,c="#cfcfcf"):
    pts=np.array(pts); y0=pts[:,1].min()-h
    ax.fill(np.r_[pts[:,0],pts[-1,0],pts[0,0]],np.r_[pts[:,1],y0,y0],color=c); ax.plot(pts[:,0],pts[:,1],color="#333",lw=2)
def yz(ax,x,y,s,fs=11,**k): k.setdefault("ha","center"); k.setdefault("va","center"); ax.text(x,y,s,fontsize=fs,**k)
def eksen(ax,xl,yl,izgara=True):
    ax.set_xlabel(xl,fontsize=10); ax.set_ylabel(yl,fontsize=10); ax.tick_params(labelsize=9.5); ax.spines[["top","right"]].set_visible(False)
    if izgara: ax.grid(alpha=.35)
def kareli(ax,x0,x1,y0,y1):
    for x in np.arange(x0,x1+.01): ax.plot([x,x],[y0,y1],color="#cfd8dc",lw=.8,zorder=0)
    for y in np.arange(y0,y1+.01): ax.plot([x0,x1],[y,y],color="#cfd8dc",lw=.8,zorder=0)
R1=[18,-14,20,-20,10,-18,16,-12,20,-20]; R2=[-19,15,-10,20,-20,12,-16,20,-14,12]
DUZ=[0,0]
# ---- 1-25
def p01(ax):
    bos(ax,(0,10.2),(-1,2.1))
    for i,(ad,e) in enumerate((("K",R1),("L",[0]*6),("M",R2))):
        x=.2+i*3.4; P=purz(x,x+3,e); yuz(ax,P); demet(ax,P,np.linspace(x+1.1,x+2.1,4),L1=1.5,L2=1.15); yz(ax,x+1.5,-.75,ad,13,weight="bold")
CIZ["P01"]=(p01,(6,2.1))
t("karsilastirma","görselli","KG12","kolay","Berkay, üç farklı yüzeye aynı el feneriyle paralel ışınlar gönderiyor. Işınların yüzeye gelirken ve yüzeyden ayrılırken izlediği yolları defterine çiziyor.\n\n**Berkay'ın çizimlerinden hangileri dağınık yansımayı gösterir?**",
["Yalnız K","Yalnız L","K ve M","L ve M"],
["M çiziminde de yansıyan ışınlar farklı yönlere gitmektedir; yalnız ilk çizime bakıp durmuştur.","L'de yansıyan ışınlar birbirine paraleldir; düzgün ile dağınık yansımayı ters eşleştirir.","M'yi doğru seçer ama ışınların paralel kaldığı L'yi de dağınık yansıma sayar."],
"Dağınık yansımada paralel gelen ışınlar yüzeyden farklı yönlere ayrılır. K ve M çizimlerinde yüzey girintilidir ve yansıyan oklar değişik yönlere gider. L'de yüzey düzdür, yansıyan oklar da birbirine paraleldir; bu düzgün yansımadır.","P01","Öğrenci yansıyan ışınların yönünü yalnız çizimden okur.",d=2)

GEM["P02"]=("""Two panels side by side, left and right, same framing. Each panel shows, seen from the front, a square sheet of silver aluminium kitchen foil taped to a wall at the eye level of a school child; the back of the child's head and shoulders (dark ponytail with a red ribbon) is visible in the lower foreground of both panels. LEFT panel: the foil sheet is perfectly flat, smooth and shiny, and it shows a recognisable reflected face of the girl with the red ribbon. RIGHT panel: the foil sheet, same size, was crumpled into a ball and opened again: it is covered with many small creases and facets, and shows only broken patches of light and grey, no recognisable face at all. Same room light in both panels. Do not show hands, tools, cloth or any crumpled ball.""",["1. folyo","2. folyo"])
t("gozlem_yorumlama","görselli","KG6","kolay","Ela, aynı rulodan eşit büyüklükte iki alüminyum folyo kesiyor. Birine bir işlem uyguluyor, ötekine dokunmuyor. Sonra ikisini de duvara yapıştırıp karşılarına geçiyor.\n\n**Ela'nın yaptığı işlem ve bu işlemin sonucu hangi seçenekte doğru verilmiştir?**",
["2. folyoyu buruşturup açmış, yansıma dağınık hâle gelmiştir.","1. folyoyu buruşturup açmış, yansıma dağınık hâle gelmiştir.","2. folyoyu bezle parlatmış, yansıma düzgün hâle gelmiştir.","1. folyoyu kalın seçmiş, yansıma düzgün hâle gelmiştir."],
["Buruşuk olan 2. folyodur; 1. folyo dümdüzdür ve Ela'nın yüzünü göstermektedir.","2. folyoda yüz seçilmiyor ve yüzey kırışıktır; parlatılan bir yüzey daha net görüntü verirdi.","Folyolar aynı rulodandır, kalınlıkları eşittir; farkı yaratan kalınlık değil yüzeyin yapısıdır."],
"Aynı rulodan kesilen iki folyonun maddesi aynıdır, farklı olan yüzeyidir. 1. folyoda Ela'nın yüzü seçilirken 2. folyoda kırışıklıklar ve parça parça ışık vardır. Buruşturma yüzeyi pürüzlendirir, ışınlar farklı yönlere yansır ve net görüntü oluşmaz.","P02","Öğrenci hangi folyonun kırışık olduğunu ve görüntü verip vermediğini yalnız görselden alır.")

CIZ["P03"]=tab(["Malzeme","Girinti derinliği\n(birim)","Netlik puanı\n(0-10)"],[["Pencere camı","1","10"],["Cilalı taş","3","9"],["Yağlı boyalı kapı","10","6"],["Mukavva","40","1"],["Zımpara kâğıdı","120","0"]],(5.4,2.3))
t("veri_yorumlama","tablolu","KG13","orta","Bir malzeme laboratuvarında çalışan Tarık, beş yüzeydeki girintilerin derinliğini ölçüyor. Sonra her yüzeyde oluşan görüntünün netliğine puan veriyor. Sırada, girintileri 5 birim derinliğinde olan yeni bir levha var.\n\n**Tablodaki düzene uyarsa yeni levhanın netlik puanı hangi aralıkta olur?**",
["0 ile 1 arasında","1 ile 6 arasında","6 ile 9 arasında","9 ile 10 arasında"],
["Bu puanlar 40 birimden derin girintilere aittir; 5 birimi en pürüzlü yüzeylerle karıştırır.","1 ile 6 arası puanlar 10 ile 40 birim arasındaki girintilere karşılık gelir; 5 birim daha küçüktür.","9 ile 10 arası puanlar 1 ile 3 birim arasındadır; 5 birimlik girinti bunlardan derindir."],
"Tabloda girinti derinleştikçe netlik puanı azalıyor. 5 birim, cilalı taşın 3 birimi ile yağlı boyalı kapının 10 birimi arasındadır. Bu iki yüzeyin puanları 9 ve 6 olduğuna göre yeni levhanın puanı 6 ile 9 arasında beklenir.","P03","Öğrenci girinti derinliği ile netlik puanı arasındaki düzeni yalnız tablodan çıkarır.",d=2)

CIZ["P04"]=tab(["Düzenek","Levha","Yüzey","Işık\nkaynağı","Levhaya\nuzaklık"],[["K","Çelik","Cilalı","El feneri","30 cm"],["L","Çelik","Zımparalı","El feneri","30 cm"],["M","Bakır","Zımparalı","El feneri","30 cm"],["N","Çelik","Cilalı","El feneri","60 cm"]],(5.6,2.3))
t("deney_tasarimi","tablolu","KG11","orta","Melis, \"Yüzeyin pürüzlü olması yansıyan ışınların dağılmasını etkiler mi?\" sorusunu araştırmak istiyor. Atölyede dört düzenek hazırlayıp özelliklerini tabloya yazıyor.\n\n**Melis, sorusuna güvenilir bir cevap bulmak için hangi iki düzeneği karşılaştırmalıdır?**",
["K ve L","K ve M","K ve N","L ve M"],
["K ile M'de hem levhanın maddesi hem yüzeyi farklıdır; iki değişken birlikte değişmiştir.","K ile N'de yüzeyler aynıdır, yalnız fenerin uzaklığı değişmiştir; pürüzlülük sınanmaz.","L ile M'nin ikisi de zımparalıdır; bu çift levhanın maddesinin etkisini gösterir."],
"Araştırılan değişken yüzeyin pürüzlülüğüdür; yalnız o farklı olmalı, ötekiler aynı kalmalıdır. K ve L'de levha çelik, kaynak el feneri, uzaklık 30 cm'dir; fark yalnız yüzeyin cilalı ya da zımparalı oluşudur. Öteki çiftlerde yüzey aynı kalır ya da ikinci bir değişken daha değişir.","P04","Öğrenci düzeneklerin değişkenlerini yalnız tablodan okur.",d=0)

GEM["P05"]=("""Three panels side by side, all showing exactly the same view: a single-arch old stone bridge over a small river, seen from the river bank, water filling the lower half of each panel, plain sky. LEFT panel: water with medium ripples; the reflection of the arch is visible but wavy and broken into strips. MIDDLE panel: water perfectly smooth like glass; the reflection of the arch is sharp and complete, forming a full circle with the real arch. RIGHT panel: strong short waves everywhere; no reflection of the bridge can be recognised, only scattered glints. The brightness of the sky is identical in all three panels. Do not show the sun, clocks, flags, trees bending, or people.""",["1","2","3"])
t("cikarim","bağlam","KG15","orta","Bir doğa fotoğrafçısı aynı köprüyü bir gün içinde üç kez çekiyor, ama fotoğrafların saatini yazmayı unutuyor. O günün hava kaydında rüzgârın hızı saat 06.00'da 2 km/sa, 13.00'te 30 km/sa, 19.00'da 12 km/sa olarak görünüyor.\n\n**Fotoğraflar hangi saatlerde çekilmiştir?**",
["1: 19.00 — 2: 06.00 — 3: 13.00","1: 13.00 — 2: 06.00 — 3: 19.00","1: 06.00 — 2: 19.00 — 3: 13.00","1: 19.00 — 2: 13.00 — 3: 06.00"],
["En rüzgârlı saati, köprünün hâlâ seçilebildiği 1. fotoğrafa verir; oysa en dalgalı su 3. fotoğraftadır.","En sakin saati dalgalı görüntünün olduğu 1. fotoğrafla eşler; suyun ayna gibi olduğu kare 2'dir.","Rüzgâr arttıkça görüntünün netleştiğini düşünür; ilişkiyi ters kurar."],
"Rüzgâr hızlandıkça su yüzeyi dalgalanır ve ışığı daha çok dağıtır. 2. fotoğrafta köprünün görüntüsü tamdır, rüzgâr en az olmalıdır: 06.00. 1. fotoğrafta görüntü bozuk ama seçilir: 19.00. 3. fotoğrafta görüntü yoktur, rüzgâr en hızlıdır: 13.00.","P05","Öğrenci sudaki görüntünün netliğini yalnız fotoğraflardan alır.")

def p06(ax):
    bos(ax,(0,10.4),(-.7,3.6))
    for i,ad in enumerate("XY"):
        x=.2+i*5.3; ax.add_patch(Rectangle((x,3.05),4.7,.2,fc="#ddd",ec="#333")); yz(ax,x+2.35,3.45,f"{ad} perdesi",11,weight="bold")
        S=[x+.5+j*.92 for j in range(5)]
        for s in S:
            ax.add_patch(Circle((s,.0),.2,fc="#90a4ae",ec="k")); ax.add_patch(Rectangle((s-.25,-.45),.5,.2,fc="#5d4037"))
        for j in range(3):
            q=(x+1.4+j*.45,3.05); isin(ax,(x+.1+j*.45,1.2),q,KI,1.4)
            if ad=="X": isin(ax,q,(S[4]-.45+j*.45-.1,.35),MA,1.4,.6)
        if ad=="Y":
            for j,a in enumerate((0,2,4,1,3)): isin(ax,(x+1.85,3.05) if j<3 else (x+(1.4 if j==3 else 2.3),3.05),(S[a],.25),MA,1.4,.6)
CIZ["P06"]=(p06,(6,2.6))
t("karar","uzun şıklı","KG8","orta","Okulun konferans salonuna film perdesi alınacak. Satıcı iki örnek getiriyor. Görevli, projektörden gelen ışığın perdeden koltuklara nasıl ulaştığını kuş bakışı çiziyor. Filmi her koltuktan izlemek mümkün olmalıdır.\n\n**Okulun hangi perdeyi, hangi gerekçeyle alması uygundur?**",
["Y perdesini; yansıyan ışık salonun her yanındaki koltuklara ulaştığı için","X perdesini; yansıyan ışık birbirine paralel kalarak daha uzağa gittiği için","X perdesini; yansıyan ışık tek bir yöne gidip görüntüyü parlak yaptığı için","Y perdesini; perdenin yüzeyi pürüzsüz olup ışığı düzgün yansıttığı için"],
["Işınların paralel kalması filmin yalnız o yöndeki koltuktan görülmesine yol açar; öteki koltuklar ışık alamaz.","Işık tek bölgede toplanınca o koltuk parlak görür ama salonun geri kalanı filmi göremez.","Perde doğru, gerekçe yanlıştır: Y'den çıkan ışınlar farklı yönlere gittiğine göre yüzeyi mat ve pürüzlüdür."],
"İstenen koşul, filmin her koltuktan görülmesidir. Çizimde X'ten yansıyan ışınlar yalnız sağdaki koltuğa yönelir. Y'den yansıyan ışınlar bütün koltuklara dağılır; yani Y ışığı dağınık yansıtır. Bu yüzden Y perdesi alınmalıdır.","P06","Öğrenci hangi perdenin ışığı bütün koltuklara gönderdiğini yalnız çizimden görür.")

CIZ["P07"]=tab(["Sıra","Yüzey","Yapısı","Yansıma","Net görüntü"],[["1","Perde kumaşı","Pürüzlü","Dağınık","Yok"],["2","Cilalı mermer","Pürüzsüz","Dağınık","Var"],["3","Tuğla duvar","Pürüzlü","Dağınık","Yok"],["4","Vitrin camı","Pürüzsüz","Düzgün","Var"]],(5.8,2.2))
t("hata_bulma","tablolu","KG4","kolay","Çarşı gezisinden dönen Yusuf, gördüğü dört yüzeyi bir tabloda özetliyor. Arkadaşı tabloyu okurken bir satırdaki bilgilerin birbiriyle çeliştiğini fark ediyor.\n\n**Yusuf hangi satırı düzeltmelidir?**",
["1. satırı","2. satırı","3. satırı","4. satırı"],
["Kumaş pürüzlüdür, ışığı dağıtır ve görüntü vermez; bu satırın bilgileri uyumludur.","Tuğla da pürüzlüdür; dağınık yansıma ile görüntü olmaması birbirini tutar.","Cam pürüzsüzdür, düzgün yansıtır ve net görüntü verir; satırda çelişki yoktur."],
"Pürüzsüz yüzeyler ışığı düzgün yansıtır ve net görüntü verir. 2. satırda cilalı mermerin yüzeyi pürüzsüz, görüntüsü var yazılmış ama yansıması dağınık denmiştir. Bu satırda yansıma türü \"düzgün\" olmalıdır; öteki satırlarda üç bilgi birbiriyle uyumludur.","P07","Öğrenci satırlardaki bilgileri yalnız tablodan karşılaştırır.",d=1)

t("varsayim","bağlam","KG5","zor","Bir bilim kurgu yazarı, bütün yüzeylerin ışığı yalnız düzgün yansıttığı bir gezegen hayal ediyor. Bu gezegende dağınık yansıma hiç olmuyor, ışığın öteki özellikleri değişmiyor.\n\n**Yazarın kitabındaki hangi sahne bu gezegene uygundur?**",
["Öğrenciler tahtadaki yazıyı yalnız belli bir sıradan okuyabilir.","Odadaki lamba açık olduğu hâlde çevresine ışık yayamaz.","Kahramanlar aynaya baktıklarında yüzlerini göremez.","Kitap sayfası odanın her köşesinden kolayca okunur."],
["Lamba ışığını yansıtarak değil kendisi üreterek yayar; yansıma türünün değişmesi bunu engellemez.","Aynadaki görüntü düzgün yansımayla oluşur; bu gezegende düzgün yansıma sürmektedir.","Her yönden okunma dağınık yansımanın sonucudur; bu gezegende dağınık yansıma yoktur."],
"Tahtanın sınıfın her yerinden okunmasını dağınık yansıma sağlar. Dağınık yansıma olmasaydı tahtadan yansıyan ışık belli bir yöne giderdi, yazıyı ancak o yöndeki öğrenciler okurdu. Lambalar ışık yaymayı, aynalar görüntü vermeyi sürdürürdü.")

def p09(ax):
    x=[10,11,12,13,14,15]; y=[90,72,45,20,88,66]; ax.plot(x,y,"-o",color="#333"); ax.set_xticks(x,[f"{v}.00" for v in x]); ax.set_ylim(0,100); eksen(ax,"Saat","Görüntü netliği (puan)")
CIZ["P09"]=(p09,(5.2,2.9))
t("veri_yorumlama","grafikli","KG3","orta","Buz pateni pistinde patenlerin demiri buzu çizer. Görevli, gün içinde bir kez buz düzeltme makinesiyle bu çizikleri giderir. Pistteki lambaların buzda oluşan görüntüsünün netliği her saat başı puanlanmıştır.\n\n**Grafiğe göre makine hangi saatler arasında çalıştırılmıştır?**",
["10.00 ile 11.00","12.00 ile 13.00","13.00 ile 14.00","14.00 ile 15.00"],
["Bu aralıkta puan 90'dan 72'ye düşmüştür; buz düzelmemiş, çizilmeye başlamıştır.","Puanın en düşük olduğu saate giden aralığı seçer; netlik burada hâlâ azalmaktadır.","Puan 88'den 66'ya inmiştir; makine çalışmış olsaydı puan yükselirdi."],
"Çizikler buzu pürüzlendirir ve lambaların görüntüsü bulanıklaşır; netlik puanı düşer. Makine buzu pürüzsüz yapınca puan yükselmelidir. Grafikte tek yükselme 13.00 (20 puan) ile 14.00 (88 puan) arasındadır.","P09","Öğrenci netliğin arttığı aralığı yalnız grafikten okur.",d=2)

GEM["P10"]=("""Two square panels side by side, each a strongly magnified microscope-style side cross-section view of the surface of a material, same magnification, drawn in neutral light grey tones without any hint of colour of the material. LEFT panel: the surface is made of many tangled fibres with deep hollows and bumps, very uneven outline. RIGHT panel: the surface outline is an almost perfectly straight horizontal line, solid uniform material under it, no bumps. Do not draw light rays, arrows, scale bars, glass sheets or paper sheets as whole objects.""",["1. yüzey","2. yüzey"])
t("cikarim","görselli","KG12","kolay","Bilim merkezindeki mikroskopta, biri defter sayfasına öteki pencere camına ait iki yüzey aynı büyütmeyle inceleniyor. Etiketleri düşen fotoğrafları ziyaretçiler tahmin ediyor.\n\n**Hangi ziyaretçinin notu doğrudur?**",
["1. yüzey defter sayfasıdır, ışığı dağınık yansıtır.","1. yüzey pencere camıdır, ışığı düzgün yansıtır.","2. yüzey defter sayfasıdır, ışığı düzgün yansıtır.","2. yüzey pencere camıdır, ışığı dağınık yansıtır."],
["1. yüzey lifli ve girintilidir; cam ise pürüzsüz olur ve büyütülünce düz görünür.","2. yüzeyin kenarı dümdüzdür; kâğıt büyütülünce lifleri ve girintileri görülür.","Yüzey doğru tanınmış ama yansıma yanlıştır; pürüzsüz cam ışığı düzgün yansıtır."],
"Defter sayfası liflerden oluşur, büyütülünce girintili çıkıntılı görünür; bu 1. yüzeydir. Pürüzlü olduğu için ışığı farklı yönlere yansıtır. 2. yüzey dümdüzdür, pencere camına aittir ve ışığı düzgün yansıtır.","P10","Öğrenci yüzeylerin pürüzlülüğünü yalnız mikroskop görüntüsünden alır.")

def p11(ax):
    bos(ax,(0,8),(-1.1,2.2)); A=purz(.3,3.9,R1+[12,-10]); B=np.array([[4.1,0],[7.7,0]])
    yuz(ax,A); yuz(ax,B); demet(ax,A,np.linspace(1.4,3.1,5),L1=1.7,L2=1.2); demet(ax,B,np.linspace(5.4,6.7,4),L1=1.7,L2=1.4)
    yz(ax,2.1,-.8,"K bölgesi",11,weight="bold"); yz(ax,5.9,-.8,"L bölgesi",11,weight="bold")
CIZ["P11"]=(p11,(6,2.6))
t("onculu","öncüllü","KG3","orta","Seramik ustası, bir tabağın yarısını parlak sırla kaplıyor, öteki yarısını sırsız bırakıyor. Tabağa gelen paralel ışınların yolu çizimdeki gibidir.\n\n**Çizime göre tabakla ilgili**\nI. Sırla kaplı olan L bölgesidir.\nII. K bölgesi üzerine düşen ışığı yansıtmaz.\nIII. Usta kendi yüzünü L bölgesinde daha net görür.\n**ifadelerinden hangileri doğrudur?**",
["Yalnız I","Yalnız II","I ve III","I, II ve III"],
["III. ifadeyi gözden kaçırır; ışınların paralel yansıdığı L bölgesi net görüntü de verir.","K'den çıkan okları görmez; ışınlar K'den de yansımakta, yalnız dağılmaktadır.","Dağınık yansımayı \"yansıma yok\" sanarak II. ifadeyi de doğru sayar."],
"I doğrudur: L'de yansıyan ışınlar paralel kalmıştır, yüzey sırlanmış ve pürüzsüzdür. II yanlıştır: K'den de oklar çıkar, ışık yansır ama farklı yönlere dağılır. III doğrudur: net görüntü, ışığın düzgün yansıdığı L bölgesinde oluşur.","P11","Öğrenci iki bölgede ışınların nasıl yansıdığını yalnız çizimden görür.",d=2)

def p12(ax):
    ax.bar(range(5),[60,42,25,12,11],color="#90a4ae",ec="k",width=.6); [yz(ax,i,v+4,str(v),10) for i,v in enumerate([60,42,25,12,11])]
    ax.set_ylim(0,72); eksen(ax,"Sürülen vernik katı","Lekenin genişliği (cm)",False)
CIZ["P12"]=(p12,(5,2.8))
t("veri_yorumlama","grafikli","KG3","zor","Mobilya ustası, ham tahtaya kat kat vernik sürüyor. Her kattan sonra tahtaya aynı ince ışık demetini gönderiyor ve yansıyan ışığın duvarda oluşturduğu lekenin genişliğini ölçüyor.\n\n**Ustanın ölçümlerinden hangi sonuç çıkarılır?**",
["Vernik katı arttıkça yansıyan ışınlar daha az dağılmıştır; son katın etkisi çok azdır.","Vernik katı arttıkça yansıyan ışınlar daha çok dağılmıştır; ilk katın etkisi çok azdır.","Her yeni kat lekenin genişliğini eşit miktarda azaltmıştır; etkisi hiç değişmemiştir.","Vernik katı arttıkça tahta daha az ışık yansıtmıştır; leke bu yüzden küçülmüştür."],
["Leke 60 cm'den 11 cm'ye daralmıştır; ışınlar daha çok dağılsaydı leke genişlerdi.","Azalmalar 18, 17, 13 ve 1 cm'dir; son katta azalma öncekilere göre çok küçüktür.","Grafik ışığın miktarını değil lekenin genişliğini gösterir; dar leke, ışığın az yayıldığını anlatır."],
"Geniş leke, yansıyan ışınların çok dağıldığını gösterir. Kat sayısı 0'dan 4'e çıkınca leke 60 cm'den 11 cm'ye inmiştir; vernik girintileri doldurup yüzeyi düzleştirmiştir. 3. kattan 4. kata geçişte leke yalnız 1 cm daralmıştır, son katın etkisi azdır.","P12","Öğrenci lekenin genişliğindeki değişimi yalnız grafikten okur.")

def agac(ax,ust,sol,sag,cik,g=(6,2.9)):
    bos(ax,(0,12),(0,6)); ax.set_aspect("auto")
    def kutu(x,y,w,h,s,fc="#f5f5f5",fs=9.5): ax.add_patch(Rectangle((x-w/2,y-h/2),w,h,fc=fc,ec="#444")); yz(ax,x,y,s,fs)
    kutu(6,5.2,7.4,1.3,ust); kutu(3,3,5.6,1.4,sol); kutu(9,3,5.6,1.4,sag)
    for a,b,s in (((4.5,4.55),(3,3.7),"D"),((7.5,4.55),(9,3.7),"Y")): ok(ax,a,b); yz(ax,(a[0]+b[0])/2+(-.4 if s=="D" else .4),4.2,s,11,weight="bold")
    for i,(x0,x) in enumerate(((3,1.5),(3,4.5),(9,7.5),(9,10.5))):
        ok(ax,(x0+(x-x0)*.4,2.3),(x,1.2)); yz(ax,x0+(x-x0)*.7+(-.35 if i%2==0 else .35),1.85,"DY"[i%2],11,weight="bold"); kutu(x,.7,2.2,.9,cik[i],"#e3e8ee",10.5)
CIZ["P13"]=(lambda ax:agac(ax,"Rüzgârsız havada göl yüzeyi\nışığı düzgün yansıtır.","Mat duvar boyası paralel\nışınları paralel yansıtır.","Buruşuk folyoda\nnet görüntü oluşur.",["1. çıkış","2. çıkış","3. çıkış","4. çıkış"]),(6,3))
t("dy_dizisi","görselli","KG17","kolay","Zekâ oyunları kulübü, yansıma konusunda bir yol bulmaca hazırlıyor. Oyuncu en üstteki cümleden başlıyor. Cümle doğruysa D, yanlışsa Y okunu izliyor.\n\n**Hiç hata yapmayan oyuncu hangi çıkışa ulaşır?**",
["1. çıkış","2. çıkış","3. çıkış","4. çıkış"],
["İkinci cümleyi doğru sayar; mat boya pürüzlüdür, ışınları paralel değil dağınık yansıtır.","Durgun suyun düzgün yansıttığını bilmez ve buruşuk folyoda net görüntü oluştuğunu sanır.","İlk cümleyi yanlış sayarak sağa sapar; durgun göl yüzeyi pürüzsüz olduğundan cümle doğrudur."],
"Rüzgârsız gölün yüzeyi pürüzsüzdür, ışığı düzgün yansıtır; ilk cümle doğrudur ve D oku izlenir. Mat boyalı duvar ışığı dağınık yansıtır, bu yüzden ikinci cümle yanlıştır ve Y oku izlenir. Bu yol 2. çıkışa götürür.","P13","Öğrenci cümleleri ve okların nereye gittiğini yalnız şemadan okur.",d=1)

t("olumsuz_kok","bağlam","KG8","kolay","Bir mimar, yeni kültür merkezindeki yüzeyleri seçiyor. Işığın her yöne dağılmasını istediği yerlerde mat, net görüntü istediği yerlerde parlak ve pürüzsüz yüzey kullanacak.\n\n**Mimarın hangi yer için mat yüzey seçmesi uygun <u>değildir</u>?**",
["Soyunma odasındaki boy aynası","Okuma salonundaki masaların üstü","Sinema salonundaki film perdesi","Derslikteki yazı tahtası"],
["Masa mat olursa lamba ışığı dağılır ve okuyanın gözünü almaz; mat yüzey burada uygundur.","Film perdesinin her koltuktan görülmesi gerekir; bunu mat yüzey sağlar.","Tahtadaki yazı her sıradan okunmalı, parlama yapmamalıdır; mat yüzey burada uygundur."],
"Boy aynasında kişinin kendini net görmesi istenir; bunun için ışık düzgün yansımalı, yüzey pürüzsüz olmalıdır. Masa, perde ve tahtada ise ışığın farklı yönlere dağılması işe yarar; bu yüzden onlar mat seçilir.")

def p15(ax):
    x=np.arange(1,6); ax.bar(x-.2,[2,3,90,4,2],.38,color="#333",label="K levhası"); ax.bar(x+.2,[18,22,25,21,17],.38,color="#b0bec5",ec="k",label="L levhası")
    ax.set_xticks(x); ax.set_ylim(0,100); eksen(ax,"Ölçüm yapılan yön","Ölçülen ışık (birim)"); ax.legend(fontsize=9.5,framealpha=1)
CIZ["P15"]=(p15,(5.3,3))
t("veri_yorumlama","grafikli","KG7","zor","Karanlık bir odada K ve L levhalarına sırayla aynı ışık demeti gönderiliyor. Levhanın çevresinde beş ayrı yöne yerleştirilen ışıkölçerler, kendilerine ulaşan ışığı ölçüyor. Derya 1 numaralı yönde, levhaya bakarak duruyor.\n\n**Derya'nın göreceği durum hangisidir?**",
["L levhasındaki ışıklı bölge ona K'dekinden daha parlak görünür.","K levhasındaki ışıklı bölge ona L'dekinden daha parlak görünür.","İki levhadaki ışıklı bölgeler ona eşit parlaklıkta görünür.","L levhasındaki ışıklı bölgeyi hiç göremez, K'dekini görür."],
["K'nin 90 birimlik en yüksek değerine bakar; bu ışık 1. yöne değil 3. yöne gitmektedir.","Aynı demet gönderildiği için eşit sanır; 1. yönde K'den 2, L'den 18 birim ışık ulaşır.","L'nin ışığı dağıtmasını ışığı yansıtmaması gibi yorumlar; L her yöne ışık göndermektedir."],
"Derya'nın gözüne yalnız 1. yöne giden ışık ulaşır. Grafikte bu yönde K'den 2 birim, L'den 18 birim ışık ölçülmüştür. K ışığın neredeyse tamamını 3. yöne gönderir (düzgün yansıma), L ise her yöne dağıtır. Bu yüzden L, Derya'ya daha parlak görünür.","P15","Öğrenci 1 numaralı yöne ulaşan ışığı yalnız grafikten okur.")

GEM["P16"]=("""A 2 by 2 grid of four separate square panels, each showing one object from slightly above, in the same soft daylight from a window. TOP LEFT: a round woven straw basket lid with coarse braids, dull. TOP RIGHT: a shiny flat stainless-steel baking tray, polished like a mirror, showing a clear sharp reflection of the window frame. BOTTOM LEFT: a black stone bowl filled to the brim with perfectly still water, showing a clear sharp reflection of the same window frame on the water. BOTTOM RIGHT: a thick knitted woollen cushion, dull. Under each panel, inside its lower left corner, a small solid marker shape instead of a label: top left a star, top right a triangle, bottom left a circle, bottom right a square. No people, no hands, no other objects.""",[])
t("gozlem_yorumlama","görselli","KG8","kolay","Kerem, evdeki eşyaların yüzeylerini incelerken her birinin yanına bir işaret koyuyor. Işığı düzgün yansıtan yüzeyleri bir listeye, ötekileri başka bir listeye yazacak.\n\n**\"Düzgün yansıtanlar\" listesinde hangi işaretler yer almalıdır?**",
["Üçgen ve daire","Yıldız ve kare","Yıldız ve üçgen","Daire ve kare"],
["Hasır kapak ve yün minder pürüzlüdür; ışığı dağıtan yüzeyleri düzgün yansıtan sanır.","Üçgenli tepsi doğrudur ama yıldızlı hasır kapak pürüzlüdür ve hiç görüntü vermez.","Daireli su yüzeyi doğrudur ama kareli yün minder ışığı farklı yönlere dağıtır."],
"Düzgün yansıtan yüzeyde pencerenin net görüntüsü oluşur. Bu görüntü üçgenle işaretli parlak tepside ve daireyle işaretli durgun suda vardır. Yıldızlı hasır kapak ile kareli yün minder pürüzlüdür, ışığı dağınık yansıtır.","P16","Öğrenci hangi eşyada pencerenin görüntüsünün oluştuğunu yalnız görselden alır.")

t("surec_siralama","bağlam","KG17","orta","Bir grup öğrenci, pürüzlülüğün yansımaya etkisini gözlemleyecek. Yapacakları işleri karışık sırayla kartlara yazıyorlar.\nI. Düz ve buruşuk folyodan yansıyan ışığın duvardaki izini tabloya çizmek\nII. Tablodaki izleri karşılaştırıp yansıma türlerini adlandırmak\nIII. Aynı folyodan iki parça kesip birini buruşturmak\nIV. Karartılmış odada iki parçaya da aynı fenerle ışık tutmak\n\n**Kartlar hangi sırayla dizilmelidir?**",
["III - IV - I - II","III - I - IV - II","IV - III - II - I","II - III - IV - I"],
["Işık tutulmadan duvarda çizilecek bir iz oluşmaz; kayıt, gözlemden önceye konmuştur.","Işık tutulacak parçalar henüz hazırlanmamıştır; ayrıca yorum kayıttan önce yapılamaz.","Yorumla başlanmıştır; karşılaştırılacak veri ancak gözlem ve kayıttan sonra elde edilir."],
"Önce sınanacak yüzeyler hazırlanır (III), sonra ikisine aynı koşulda ışık tutulur (IV). Görülen izler kaydedilir (I) ve en sonda kayıtlar karşılaştırılarak sonuca varılır (II). Kayıt gözlemden, yorum da kayıttan önce gelemez.")

CIZ["P18"]=tab(["Levha","Rengi","Yüzeyi","Net görüntü"],[["1","Beyaz","Pürüzlü","Yok"],["2","Siyah","Pürüzlü","Yok"],["3","Siyah","Pürüzsüz","Var"],["4","Beyaz","Pürüzsüz","Var"]],(5,2.1))
t("hipotez_sinama","tablolu","KG10","orta","Onur, \"Koyu renkli yüzeylerde net görüntü oluşmaz.\" diye düşünüyor. Düşüncesini sınamak için dört plastik levhaya bakıp gördüklerini tabloya yazıyor.\n\n**Onur'un düşüncesini tek başına çürüten levha hangisidir?**",
["1. levha","2. levha","3. levha","4. levha"],
["1. levha beyazdır; Onur'un cümlesi koyu renkli yüzeylerle ilgilidir, bu levha onu sınamaz.","2. levha koyudur ve görüntü vermemiştir; düşünceyi çürütmez, tersine onunla uyumludur.","4. levhada görüntü vardır ama rengi beyazdır; koyu yüzeyler hakkında bilgi vermez."],
"\"Koyu yüzeyde görüntü oluşmaz\" cümlesini, koyu olduğu hâlde görüntü veren bir yüzey çürütür. 3. levha siyahtır, yüzeyi pürüzsüzdür ve net görüntü vermiştir. Tablo, görüntüyü rengin değil yüzeyin pürüzlülüğünün belirlediğini gösterir.","P18","Öğrenci levhaların rengini, yüzeyini ve görüntü bilgisini yalnız tablodan alır.",d=2)

GEM["P19"]=("""Two panels side by side, same desk, same lamp, same viewpoint (over the shoulder of a seated reader; only a shoulder is visible). A desk lamp shines on an open booklet lying on the desk. The page contains only grey horizontal lines instead of text and one simple drawing of a leaf. LEFT panel: the page is thick glossy coated paper; a large bright white glare patch of the lamp covers about half of the page, hiding the grey lines and part of the leaf. RIGHT panel: the page is matte paper; there is no glare patch, all grey lines and the whole leaf are visible. Lamp position and brightness are identical in both panels. No real letters or numbers on the page.""",["1. baskı","2. baskı"])
t("karar","uzun şıklı","KG8","orta","Bir matbaa, aynı sınav kitapçığını iki farklı kâğıda basıp masa lambası altında deniyor. Öğrencilerin sayfanın her yerini rahatça okuması isteniyor.\n\n**Matbaaya hangi öneri verilmelidir?**",
["2. baskıyı seçin; kâğıdı ışığı farklı yönlere dağıttığı için sayfada parlama oluşmuyor.","1. baskıyı seçin; kâğıdı ışığı tek yöne yansıttığı için yazılar daha kolay okunuyor.","2. baskıyı seçin; kâğıdı pürüzsüz olduğu için lambanın görüntüsü sayfada oluşmuyor.","1. baskıyı seçin; kâğıdı ışığı farklı yönlere dağıttığı için sayfa daha parlak duruyor."],
["1. baskıda lambanın parlaması sayfanın yarısını kapatmıştır; tek yöne yansıma burada okumayı zorlaştırır.","Baskı doğru, gerekçe yanlıştır: pürüzsüz kâğıt parlama yapar, parlama yapmayan kâğıt mattır.","1. baskıdaki parlama ışığın dağılmasından değil, düzgün yansıyıp göze gelmesinden kaynaklanır."],
"1. baskıda lambanın parlaması satırların yarısını örtmüştür; kâğıt pürüzsüzdür ve ışığı düzgün yansıtır. 2. baskıda bütün satırlar görünür; mat kâğıt ışığı dağınık yansıtır. Okuma kolaylığı istendiği için 2. baskı, dağınık yansıma gerekçesiyle seçilir.","P19","Öğrenci hangi baskıda parlama olduğunu yalnız görselden alır.")

t("neden_sonuc","bağlam","KG17","kolay","Sıcak duştan çıkan Ceren, banyo aynasının minik su damlacıklarıyla kaplandığını ve yüzünü göremediğini fark ediyor. Aynayı havluyla silince görüntüsü geri geliyor.\n\n**Damlacıklar varken yüzünü görememesinin nedeni nedir?**",
["Damlacıkların yüzeyi pürüzlendirip ışığı dağıtması","Damlacıkların aynanın ışık üretmesini durdurması","Damlacıkların odaya giren ışığı azaltması","Damlacıkların ışığı düzgün yansıtması"],
["Ayna ışık üretmez, üzerine düşen ışığı yansıtır; durdurulacak bir ışık üretimi yoktur.","Odanın aydınlığı değişmemiştir; ayna silinince aynı ışıkta görüntü geri gelmiştir.","Işık düzgün yansısaydı net görüntü oluşurdu; Ceren ise yüzünü görememektedir."],
"Aynanın net görüntü vermesi için yüzeyinin pürüzsüz olması gerekir. Su damlacıkları yüzeyi küçük tümseklerle kaplar, ışınlar farklı yönlere gider ve görüntü kaybolur. Silinince yüzey yeniden pürüzsüz olur, düzgün yansıma ve görüntü geri gelir.")

def p21(ax):
    bos(ax,(0,11),(-.9,2.6))
    for i,ad in enumerate("KL"):
        x=.1+i*5.6; P=purz(x,x+5,R1+R2) if ad=="K" else np.array([[x,0],[x+5,0]]); yuz(ax,P)
        ax.add_patch(Rectangle((x+.1,.35),1.5,.55,fc="#607d8b",ec="k")); ax.add_patch(plt.Polygon([(x+.35,.9),(x+.55,1.35),(x+1.1,1.35),(x+1.3,.9)],fc="#b0bec5",ec="k"))
        for c in (.45,1.25): ax.add_patch(Circle((x+c,.27),.2,fc="#222"))
        s=(x+1.6,.7); h=[x+2.7,x+3.1,x+3.5]
        for q in h: isin(ax,s,(q,.05),KI,1.4)
        if ad=="L":
            for q in h: e=np.array([q-s[0],.65]); e=e/np.hypot(*e); isin(ax,(q,.05),(q+1.25*e[0],.05+1.25*e[1]),MA,1.6,.75)
        else:
            for q,a in zip(h,((150,60,25),(128,75,40),(145,95,30))):
                for b in a: isin(ax,(q,.05),np.array([q,.05])+yon(b)*(1.0 if b<100 else 1.25),MA,1.2,.8)
        yz(ax,x+2.5,-.6,f"{ad} yolu",11,weight="bold")
CIZ["P21"]=(p21,(6,2))
t("neden_sonuc","uzun şıklı","KG17","zor","Gece araba kullanan bir sürücü, şerit çizgilerini kuru yolda kolayca, ıslak yolda ise zor görüyor. Aynı yolun iki hâlinde far ışığının izlediği yol çizimde gösterilmiştir.\n\n**Sürücünün yaşadığı zorluk nasıl açıklanır?**",
["L yolu ıslaktır; far ışığının çoğu ileriye yansır, sürücünün gözüne az ışık döner.","K yolu ıslaktır; far ışığı her yöne dağılır, sürücünün gözüne az ışık döner.","L yolu ıslaktır; su far ışığını yansıtmaz, bu yüzden yol karanlık görünür.","K yolu ıslaktır; far ışığı ileriye yansır, karşıdaki sürücü yolu daha iyi görür."],
["K'de ışığın bir bölümü arabaya geri dönmektedir; bu, pürüzlü ve kuru yoldur, çizgiler kolay görülür.","L'den de oklar çıkmaktadır; ışık yansır, ancak sürücüye değil ileriye doğru gider.","K'de oklar tek yöne değil birçok yöne gider; ileriye düzgün yansıma L yolunda görülür."],
"Su, asfaltın girintilerini doldurup yüzeyi düzleştirir. L'de ışınlar düzgün yansıyıp ileriye gitmektedir; ıslak yol budur. K'de ışık dağınık yansır, bir bölümü sürücüye geri döner ve çizgiler görülür. Islak yolda sürücüye dönen ışık az olduğundan yol zor seçilir.","P21","Öğrenci far ışığının hangi yolda sürücüye döndüğünü yalnız çizimden görür.")

def p22(ax):
    bos(ax,(0,10.6),(-1.1,.75)); E=dict(K=[8,-7,9,-9,6,-8,9,-8],L=[42,-40,45,-44,38,-43,44,-42],M=[0]*4,N=[24,-22,25,-26,20,-24,26,-23])
    for i,(a,e) in enumerate(E.items()): x=.1+i*2.65; yuz(ax,purz(x,x+2.4,e),.4); yz(ax,x+1.2,-.9,a,13,weight="bold")
CIZ["P22"]=(p22,(6,1.5))
t("karsilastirma","görselli","KG12","orta","Bir ayakkabı boyacısı, dört derinin yüzeyini büyüteçle inceleyip yandan görünüşlerini çiziyor. Boyacı, müşterinin yüzünün hangi deride daha net görüneceğini tahmin etmek istiyor.\n\n**Derilerin en net görüntü verenden en bulanık verene doğru sıralaması nasıldır?**",
["M - K - N - L","L - N - K - M","M - N - K - L","K - M - N - L"],
["Sıralama ters çevrilmiştir; en derin girintili yüzeyin en net görüntüyü verdiği sanılmıştır.","N'nin girintileri K'ninkilerden derindir; ortadaki iki deri yer değiştirmiştir.","M dümdüzdür, K'de ise küçük girintiler vardır; en pürüzsüz yüzey ikinci sıraya konmuştur."],
"Girintiler küçüldükçe ışınlar daha az dağılır ve görüntü netleşir. Çizimlerde M dümdüzdür, K'de küçük, N'de orta, L'de derin girintiler vardır. Bu yüzden netlik M, K, N, L sırasıyla azalır.","P22","Öğrenci girintilerin derinliğini yalnız kesit çizimlerinden karşılaştırır.")

GEM["P23"]=("""Two panels side by side showing the same gym hall floor in side view as a cut-away. In each panel five identical small orange rubber balls have been thrown together, side by side, down onto the floor at the same slant from the upper left; each ball's path is shown by a thin dotted curve-free straight trail before and after the bounce. LEFT panel: the floor is covered with rough uneven stones of different shapes; after the bounce the five balls fly off in five clearly different directions (one back to the left, one straight up, others to the right at different slants). RIGHT panel: the floor is a flat smooth wooden floor; after the bounce all five balls fly to the upper right, side by side, their trails exactly parallel. No people, no arrows, no light beams.""",["1. deneme","2. deneme"])
t("model","görselli","KG12","orta","Fen öğretmeni, yansımayı toplarla anlatmak için aynı anda beş topu yan yana ve aynı eğimle yere atıyor. Denemeyi iki farklı zeminde yapıyor.\n\n**Bu modelde dağınık yansıma nasıl gösterilmiştir?**",
["1. denemede, ışınları temsil eden topların farklı yönlere sekmesiyle","2. denemede, ışınları temsil eden topların yan yana sekmesiyle","1. denemede, ışık kaynağını temsil eden taşların yere dizilmesiyle","2. denemede, pürüzsüz yüzeyi temsil eden zeminin düz olmasıyla"],
["2. denemede toplar birbirine paralel sekmiştir; bu, düzgün yansımanın modelidir.","Taşlar ışık kaynağını değil pürüzlü yüzeyi temsil eder; ışığın yerine geçen toplardır.","Düz zemin pürüzsüz yüzeyi doğru temsil eder ama orada dağınık değil düzgün yansıma gösterilir."],
"Modelde toplar ışınların, zemin de yansıtan yüzeyin yerine geçer. 1. denemede zemin taşlıdır ve toplar beş ayrı yöne sekmiştir; bu dağınık yansımaya benzer. 2. denemede toplar paralel kaldığı için düzgün yansıma gösterilmiştir.","P23","Öğrenci topların hangi denemede farklı yönlere sektiğini yalnız görselden alır.")

def p24(ax):
    bos(ax,(0,10.8),(-1.5,1.5)); 
    for i in range(4):
        x=.1+i*2.7; P=np.array([[x,0],[x+2.4,0]]); xs=[x+.85,x+1.15,x+1.45]
        yuz(ax,P); demet(ax,P,xs,L1=1.25,cik=False)
        if i==0:
            for q,a in zip(xs,(140,95,25)): isin(ax,(q,0),np.array([q,0])+yon(a)*1.1,MA,yer=.8)
        if i==1:
            for q in xs: isin(ax,(q,-.3),np.array([q,-.3])+yon(-50)*.6,MA,yer=.75)
        if i==2:
            for q in xs: isin(ax,(q,0),np.array([q,0])+yon(50)*1.2,MA,yer=.7)
        if i==3:
            for q in xs: isin(ax,(q,0),np.array([x+1.9,.9]),MA,yer=.6)
        yz(ax,x+1.2,-1.2,f"{i+1}",13,weight="bold")
CIZ["P24"]=(p24,(6,1.8))
t("varsayim","görselli","KG5","orta","Demirci, üzerinde çekiç izleri olan mat bir metal levhayı saatlerce zımparalayıp cilalıyor. Levha artık odadaki eşyaları ayna gibi gösteriyor. Levhaya paralel ışınlar gönderilecek.\n\n**Işınların cilalı levhada izleyeceği yolu hangi çizim gösterir?**",
["1","2","3","4"],
["Işınlar üç ayrı yöne gitmiştir; bu, levhanın cilalanmadan önceki hâline uyar.","Işınlar levhanın içinden geçip gitmiştir; metal levha ışığı geçirmez, yansıtır.","Işınlar bir noktada birleşmiştir; düz bir levhadan yansıyan paralel ışınlar paralel kalır."],
"Cilalanan levha pürüzsüzleşmiştir, eşyaları net göstermesi de bunu doğrular. Düz ve pürüzsüz yüzeye paralel gelen ışınlar birbirine paralel olarak yansır. Bu durum yalnız 3. çizimde vardır; 1. çizim levhanın ilk hâline uygundur.","P24","Öğrenci yansıyan ışınların yönünü yalnız dört çizimden karşılaştırır.",d=2)

t("varsayim","uzun şıklı","KG5","zor","Ay kendi ışığını üretmez. Tozlu ve girintili yüzeyi Güneş ışığını yansıttığı için dolunayda Ay'ın bütün yüzünü parlak görürüz. Bir öğrenci, Ay'ın dev bir ayna küre gibi pürüzsüz olduğunu hayal ediyor.\n\n**Ay böyle olsaydı dolunay gecesinde ne görürdük?**",
["Güneş'in küçük bir görüntüsünü; çünkü ışık her noktadan gözümüze yönelmezdi.","Bütün yüzü yine parlak; çünkü ışık her noktadan her yöne dağılırdı.","Hiçbir şey göremezdik; çünkü pürüzsüz yüzeyler ışığı geri yansıtmaz.","Daha parlak bir Ay; çünkü pürüzsüz yüzeyler kendi ışığını üretir."],
["Işığın her yöne dağılması pürüzlü yüzeyde olur; ayna gibi bir yüzeyde dağılma olmaz.","Pürüzsüz yüzeyler de ışığı yansıtır; aynada görüntü görmemiz bunun kanıtıdır.","Pürüzsüz bir yüzey ışık kaynağı olmaz; yalnız üzerine düşen ışığı yansıtır."],
"Ay'ın her yerini görebilmemiz, yüzeyindeki her noktanın ışığı farklı yönlere dağıtmasındandır. Yüzey ayna gibi olsaydı ışık düzgün yansırdı; yalnız belli bir bölgeden gelen ışınlar gözümüze ulaşır, orada Güneş'in küçük bir görüntüsü oluşurdu.")
# ---- 26-50
GEM["P26"]=("""Two panels side by side, each a studio portrait photograph of the same plain matte white ceramic vase standing on a table in front of a plain light grey background, same viewpoint. LEFT panel: light comes from every direction; the shadow behind the vase is pale, wide and has blurry soft edges, the vase has gentle shading. RIGHT panel: a narrow strong light from the left; the shadow of the vase on the background is very dark with razor-sharp edges, half of the vase is in deep shadow. Do not show any lamp, umbrella, reflector panel, camera or person.""",["1. fotoğraf","2. fotoğraf"])
t("cikarim","görselli","KG6","kolay","Fotoğrafçı Nermin Hanım aynı beyaz vazoyu iki kez çekiyor. Bir çekimde lambayı doğrudan vazoya tutuyor. Öteki çekimde lambayı beyaz, mat bir panele çevirip vazoyu panelden yansıyan ışıkla aydınlatıyor.\n\n**Mat panelin kullanıldığı fotoğraf hangisidir ve bu nereden anlaşılır?**",
["1. fotoğraf; gölgenin soluk ve kenarlarının yumuşak olmasından","2. fotoğraf; gölgenin koyu ve kenarlarının keskin olmasından","1. fotoğraf; vazoya hiç ışık ulaşmamış olmasından","2. fotoğraf; ışığın her yönden gelmiş olmasından"],
["Koyu ve keskin gölge, ışığın tek yönden doğrudan geldiğini gösterir; panel kullanılmamıştır.","Vazonun yüzeyi aydınlıktır; panelden yansıyan ışık vazoya ulaşmıştır.","Işık her yönden gelseydi 2. fotoğraftaki kadar koyu bir gölge oluşmaz, vazonun bir yarısı karanlıkta kalmazdı."],
"Mat panel ışığı dağınık yansıtır, vazoya birçok yönden ışık gelir. Birçok yönden gelen ışık gölgeyi soluklaştırır ve kenarlarını yumuşatır; bu görünüm 1. fotoğraftadır. 2. fotoğraftaki keskin, koyu gölge doğrudan tutulan lambanın işaretidir.","P26","Öğrenci gölgelerin kenarını ve koyuluğunu yalnız fotoğraflardan alır.")

CIZ["P27"]=tab(["Grup","Düz folyoda\ngörülen","Buruşuk folyoda\ngörülen"],[["Mavi","Yüzüm belli oluyor","Yalnız ışık parçaları"],["Sarı","Yüzüm belli oluyor","Yüzüm belli olmuyor"],["Yeşil","Yüzüm belli olmuyor","Yüzüm belli oluyor"],["Kırmızı","Yüzüm belli oluyor","Dağınık ışık lekeleri"]],(5.7,2.4))
t("gozlem_yorumlama","tablolu","KG4","kolay","Dört grup, düz ve buruşuk alüminyum folyoya bakıp gördüklerini sınıf tablosuna yazıyor. Öğretmen, gruplardan birinin notlarını yanlış sütunlara geçirdiğini söylüyor.\n\n**Notlarının yerini değiştirmesi gereken grup hangisidir?**",
["Mavi","Sarı","Yeşil","Kırmızı"],
["Mavi grup düz folyoda yüz, buruşuk folyoda ışık parçaları görmüştür; bu beklenen sonuçtur.","Sarı grubun notları doğrudur; düz folyo görüntü verir, buruşuk folyo vermez.","\"Dağınık ışık lekeleri\" buruşuk folyodaki dağınık yansımaya uygundur; notlar yerindedir."],
"Düz folyo ışığı düzgün yansıttığı için yüz belli olmalı, buruşuk folyo ışığı dağıttığı için belli olmamalıdır. Yeşil grubun notları bunun tersidir. Öteki üç grup aynı şeyi farklı sözlerle doğru yazmıştır.","P27","Öğrenci grupların notlarını yalnız tablodan karşılaştırır.",d=2)

def p28(ax):
    x=[0,2,4,6]; ax.plot(x,[90,86,81,77],"-o",color="k",label="X zemini"); ax.plot(x,[88,60,34,15],"--s",color="#777",label="Y zemini")
    ax.set_xticks(x); ax.set_ylim(0,100); eksen(ax,"Kullanım süresi (ay)","Görüntü netliği (puan)"); ax.legend(fontsize=9.5,framealpha=1,loc="lower left")
CIZ["P28"]=(p28,(5.2,3))
t("onculu","öncüllü","KG3","zor","Bir okulun koridoruna iki farklı parke döşeniyor. Zeminlerde pencerenin görüntüsünün netliği altı ay boyunca puanlanıyor.\n\n**Grafiğe göre zeminlerle ilgili**\nI. Y zemini X'ten daha hızlı pürüzlenmiştir.\nII. Altıncı ayda X zemini ışığı daha çok dağıtmaktadır.\nIII. Döşendikleri gün iki zeminin pürüzsüzlüğü birbirine yakındır.\n**yorumlarından hangileri yapılabilir?**",
["Yalnız II","I ve II","I ve III","I, II ve III"],
["Altıncı ayda X'in netliği 77, Y'ninki 15'tir; ışığı daha çok dağıtan X değil Y'dir.","I doğrudur ama II yanlıştır; netliği yüksek kalan X ışığı daha az dağıtır.","II'yi de doğru sayar; yüksek netlik puanını çok dağılma olarak yorumlar."],
"Netlik azaldıkça yüzey pürüzlenmiş ve ışığı daha çok dağıtmaya başlamış demektir. Y 88'den 15'e, X 90'dan 77'ye inmiştir; I doğrudur. Altıncı ayda netliği düşük olan Y daha çok dağıtır; II yanlıştır. Başlangıç puanları 90 ve 88 olduğundan III doğrudur.","P28","Öğrenci iki zeminin netlik değişimini yalnız grafikten okur.",d=2)

def p29(ax):
    bos(ax,(0,7),(-.75,2.4)); P=purz(.4,6.6,[34,-30,38,-40,28,-32,36,-36,30,-28,38,-38]); yuz(ax,P)
    for x in (2.1,2.8,3.5,4.2):
        H=np.array([x,np.interp(x,P[:,0],P[:,1])]); isin(ax,H-yon(-50)*2,H,KI); isin(ax,H,H+yon(50)*2,MA,yer=.7)
CIZ["P29"]=(p29,(5,2.3))
t("hata_bulma","görselli","KG4","kolay","Defne, buruşuk alüminyum folyoya tuttuğu paralel ışınların yolunu çiziyor. Kırmızı oklar folyoya gelen, mavi oklar folyodan yansıyan ışınlardır. Öğretmeni çizimin bir yerini düzeltmesini istiyor.\n\n**Defne çizimde neyi değiştirmelidir?**",
["Mavi okları farklı yönlere giden oklar olarak çizmelidir.","Kırmızı okları farklı yönlerden gelen oklar olarak çizmelidir.","Folyonun yüzeyini dümdüz bir çizgi olarak çizmelidir.","Mavi okları folyonun altına geçen oklar olarak çizmelidir."],
["Folyoya paralel ışın gönderilmiştir; kırmızı okların paralel olması doğrudur.","Folyo buruşuktur; girintili çizilmesi gerçeğe uygundur, düzeltilmesi gerekmez.","Alüminyum folyo ışığı geçirmez; ışınlar folyonun altına geçmez, yansır."],
"Buruşuk folyo pürüzlüdür ve paralel gelen ışınları farklı yönlere yansıtır. Defne yüzeyi girintili, gelen ışınları paralel çizmiştir; bunlar doğrudur. Yansıyan mavi okları da paralel çizmesi hatadır, çünkü paralel yansıma pürüzsüz yüzeyde olur.","P29","Öğrenci hangi okların yanlış çizildiğini yalnız çizimden bulur.")

GEM["P30"]=("""Two panels side by side: the same tall ceramic vase with the same blue tulip pattern standing on the same wooden shelf next to a window, same viewpoint. LEFT panel: the vase surface is dull and chalky like unglazed clay, colours soft, no bright highlight anywhere. RIGHT panel: the vase is covered with a glassy glaze; the bright window with its cross-shaped frame is clearly mirrored on the belly of the vase and there is a sharp highlight on the neck. Vase shape, size and pattern identical. No people, no kiln, no brushes.""",["1. fotoğraf","2. fotoğraf"])
t("gozlem_yorumlama","görselli","KG2","kolay","Çini ustası vazosunu fırına vermeden önce ve sırlayıp fırından çıkardıktan sonra fotoğraflıyor. Sır, kilin üzerinde cam gibi pürüzsüz bir tabaka oluşturuyor.\n\n**Fotoğraflarla ilgili hangi eşleştirme doğrudur?**",
["1: sırlamadan önce, dağınık yansıma — 2: sırlamadan sonra, düzgün yansıma","1: sırlamadan sonra, düzgün yansıma — 2: sırlamadan önce, dağınık yansıma","1: sırlamadan önce, düzgün yansıma — 2: sırlamadan sonra, dağınık yansıma","1: sırlamadan sonra, dağınık yansıma — 2: sırlamadan önce, düzgün yansıma"],
["Pencerenin görüntüsü 2. fotoğraftaki vazodadır; pürüzsüz sır tabakası oradadır.","Sıra doğru ama yansıma türleri ters yazılmıştır; mat kil ışığı dağıtır.","Hem sıra terstir hem de cam gibi sırlı yüzeyin ışığı dağıttığı sanılmıştır."],
"Sırlı yüzey cam gibi pürüzsüzdür, ışığı düzgün yansıtır ve çevresini gösterir. 2. fotoğraftaki vazoda pencere görünür; bu, sırlanmış hâlidir. 1. fotoğraftaki mat vazo ışığı farklı yönlere dağıttığı için pencereyi göstermez.","P30","Öğrenci vazoda pencerenin görüntüsü olup olmadığını yalnız fotoğraflardan alır.")

t("onculu","öncüllü","KG18","kolay","Hasan, sınıf panosu için dağınık yansımayı anlatan bir kart hazırlıyor. Kartın altına üç cümle yazıyor.\nI. Işık, çarptığı yüzeyden geri döner.\nII. Yansıyan ışınlar farklı yönlere gider.\nIII. Yüzeyde, bakan kişinin net görüntüsü oluşur.\n\n**Hasan'ın cümlelerinden hangileri kartta kalmalıdır?**",
["Yalnız I","I ve II","II ve III","I, II ve III"],
["II. cümle dağınık yansımanın tanımıdır; bu cümle karttan çıkarılamaz.","Net görüntü düzgün yansımada oluşur; III yanlıştır, I ise her yansıma için geçerlidir.","III. cümleyi de doğru sayar; ışınlar dağılınca net görüntü oluşamaz."],
"Yansıma, ışığın yüzeye çarpıp geri dönmesidir; dağınık yansıma da bir yansımadır, I doğrudur. Pürüzlü yüzey ışınları farklı yönlere gönderir, II doğrudur. Işınlar dağıldığı için net görüntü oluşmaz, III yanlıştır.",d=1)

t("karar","bağlam","KG8","orta","Bir okuma odasında lamba, ışığı göze gelmesin diye tavana doğru tutulacak. Işık tavandan yansıyıp odanın her köşesine yayılmalı, tavanda lambanın görüntüsü oluşmamalı.\n\n**Tavan için hangi kaplama seçilmelidir?**",
["Beyaz, mat boya","Beyaz, cam gibi parlak panel","Boydan boya düz ayna","Cilalanmış metal levha"],
["Parlak panel pürüzsüzdür; lambanın görüntüsü oluşur ve ışık belli bir yöne gider.","Düz ayna ışığı düzgün yansıtır; lambanın net görüntüsü tavanda görünür.","Cilalı metal de ayna gibi davranır; ışığı odanın her yerine dağıtmaz."],
"İki koşul vardır: ışık her köşeye yayılmalı ve lambanın görüntüsü oluşmamalıdır. İkisi de dağınık yansımayla sağlanır, bunun için yüzey pürüzlü yani mat olmalıdır. Parlak panel, ayna ve cilalı metal pürüzsüzdür; lambayı gösterir ve ışığı tek yöne gönderir.")

t("cikarim","bağlam","KG9","kolay","Bir telefon üreticisi, ekran camı için gelen yeni malzemede yüzün net görünüp görünmeyeceğini, malzemeye bakmadan tahmin etmek istiyor. Satıcı yalnız bir soruya cevap verecek.\n\n**Üretici satıcıya hangi soruyu sormalıdır?**",
["Yüzeyi ne kadar pürüzsüzdür?","Bir metrekaresi kaç kilogramdır?","Kalınlığı kaç milimetredir?","Hangi ülkede üretilmiştir?"],
["Malzemenin kütlesi ışığın yüzeyden nasıl yansıdığını belirlemez.","Yansıma yüzeyde olur; kalın ve ince camların ikisi de yüz gösterebilir.","Üretim yeri yüzeyin yapısı hakkında kesin bir bilgi vermez."],
"Net görüntü, ışığın düzgün yansımasıyla oluşur. Yansımanın düzgün ya da dağınık olması yüzeyin pürüzlülüğüne bağlıdır. Bu yüzden üretici yüzeyin ne kadar pürüzsüz olduğunu sormalıdır; kütle, kalınlık ve üretim yeri bu soruyu cevaplamaz.")

GEM["P34"]=("""Two panels side by side showing the same small mountain lake with a wooden cabin and three pine trees on its far shore, winter, clear sky, same viewpoint. LEFT panel: the lake surface is entirely covered with fresh powdery white snow, uniform white, no reflection of the cabin or trees. RIGHT panel: the lake is covered with clean, bare, glass-smooth ice; the cabin and the three pines appear upside down and sharp in the ice. No people, no skis, no falling snow, no sun disk.""",["12 Ocak","15 Ocak"])
t("gozlem_yorumlama","görselli","KG2","orta","Donmuş bir gölün kıyısında yaşayan Rıza, göl yüzeyini üç gün arayla iki kez fotoğraflıyor. Aradaki günlerde göldeki değişikliği not defterine yazacak.\n\n**Yüzeyde olan değişiklik ve yansımaya etkisi hangi seçenekte verilmiştir?**",
["Kar kalkmış, buz ortaya çıkmış; dağınık yansıma düzgün yansımaya dönmüştür.","Buzun üstünü kar kaplamış; düzgün yansıma dağınık yansımaya dönmüştür.","Kar kalkmış, buz ortaya çıkmış; ışık yüzeyden yansımaya yeni başlamıştır.","Buzun üstünü kar kaplamış; ışık yüzeyden yansımayı bırakmıştır."],
["Tarihleri ters okur; karlı fotoğraf 12 Ocak'ta, buzlu fotoğraf 15 Ocak'ta çekilmiştir.","Kar da ışığı yansıtıyordu, beyaz görünmesi bundandır; değişen, yansımanın türüdür.","Hem tarihleri ters okur hem de karın ışığı yansıtmadığını sanır."],
"12 Ocak'ta göl karla kaplıdır; pürüzlü kar ışığı dağıtır, kulübenin görüntüsü oluşmaz. 15 Ocak'ta yüzey pürüzsüz buzdur ve kulübe ters olarak net görünür; yansıma düzgündür. İki günde de ışık yansımıştır, değişen yalnız yansımanın türüdür.","P34","Öğrenci yüzeyin hangi tarihte karlı, hangi tarihte buzlu olduğunu yalnız fotoğraflardan alır.")

def p35(ax):
    a=["Mat","Yarı mat","Yarı parlak","Parlak"]; x=np.arange(4); ax.bar(x-.2,[1,3,6,9],.38,color="#424242",label="Göz kamaştırma"); ax.bar(x+.2,[2,6,8,9],.38,color="#cfd8dc",ec="k",label="Kolay silinme")
    ax.set_xticks(x,a); ax.set_ylim(0,10.5); eksen(ax,"Boya türü","Puan (0-10)"); ax.legend(fontsize=9.5,framealpha=1,loc="upper left")
CIZ["P35"]=(p35,(5.4,3))
t("karar","grafikli","KG8","zor","Bir anaokulu, oyun odasının duvarı için boya seçecek. Boyanın göz kamaştırma puanı en çok 4, kolay silinme puanı en az 5 olmalı. Boyacı, denediği dört boyanın puanlarını grafikte gösteriyor.\n\n**Anaokulu hangi boyayı almalıdır?**",
["Mat","Yarı mat","Yarı parlak","Parlak"],
["Göz kamaştırması 1'dir ama kolay silinme puanı 2'de kalır; ikinci koşul sağlanmaz.","Kolay silinme puanı 8'dir ama göz kamaştırması 6'dır; en çok 4 olması istenmiştir.","Silinme puanının en yüksek olmasına bakar; göz kamaştırması 9 olduğundan ilk koşula uymaz."],
"İki koşul birlikte sağlanmalıdır. Mat boyada silinme 2, yarı parlakta kamaştırma 6, parlakta kamaştırma 9'dur; bunlar elenir. Yarı mat boyada kamaştırma 3, silinme 6'dır. Yüzey pürüzsüzleştikçe düzgün yansıma ve kamaştırma artmaktadır.","P35","Öğrenci boyaların iki puanını yalnız grafikten okur.",d=1)

t("varsayim","bağlam","KG5","orta","Güneşli bir sabah Asya'nın kol saatinin camından yansıyan ışık, duvarda küçük ve parlak bir leke oluşturuyor. Asya saatin camını aynı büyüklükte beyaz, mat bir kartonla örtüyor.\n\n**Kartonla örttükten sonra duvarda nasıl bir değişiklik olur?**",
["Işık dağılır, küçük parlak leke belirginliğini yitirir.","Işık tek yöne gider, leke daha da parlak görünür.","Karton ışık üretir, lekenin rengi beyaza döner.","Işık kartondan geçer, leke aynı yerde kalır."],
["Tek yöne gitme pürüzsüz camın özelliğidir; mat karton ışığı farklı yönlere gönderir.","Karton ışık kaynağı değildir; yalnız üzerine düşen Güneş ışığını yansıtır.","Mat karton ışığı duvara geçirmez; lekeyi oluşturan olay zaten yansımadır."],
"Saat camı pürüzsüzdür, ışığı düzgün yansıtıp duvarın küçük bir bölgesine gönderir. Mat karton pürüzlüdür; ışığı farklı yönlere dağıtır. Aynı ışık geniş bir alana yayıldığı için duvardaki parlak leke belirginliğini yitirir.")

def p37(ax):
    bos(ax,(0,11),(-.75,2.5)); 
    for i,ad in enumerate("KLM"):
        x=.2+i*3.5; ax.add_patch(Rectangle((x,0),3.1,.75,fc="#424242",ec="k")); yz(ax,x+1.55,.36,"?",14,color="w",weight="bold"); yz(ax,x+1.55,-.42,f"{ad} kutusu",10.5,weight="bold")
        g=[x+.3+.3*j for j in range(4)]; c=[x+1.7+.3*j for j in range(4)]
        for q in g: isin(ax,(q-.05,2.0),(q+.5,.78),KI,1.5)
        A=dict(K=[66]*4,L=[150,100,65,20],M=[118,118,40,40])[ad]
        for q,a in zip(c,A): isin(ax,(q,.78),np.array([q,.78])+yon(a)*1.15,MA,1.5,.75)
CIZ["P37"]=(p37,(6,2.1))
t("cikarim","görselli","KG6","zor","Bilim şenliğinde üç kapalı kutunun içine farklı yüzeyler saklanıyor. Kutuların üstündeki yarıktan paralel ışınlar gönderiliyor ve kutudan çıkan mavi ışınlar gözleniyor. Kutunun içi görülemiyor.\n\n**M kutusunda aşağıdakilerden hangisi bulunuyor olabilir?**",
["Farklı eğimlerle yan yana konmuş iki düz ayna","Kutunun tabanına yatırılmış tek bir düz ayna","Buruşturulup açılmış bir alüminyum folyo","Tabana serilmiş kalın bir havlu parçası"],
["Tek düz ayna bütün ışınları aynı yöne gönderirdi; bu durum K kutusuna uyar.","Buruşuk folyo ışınları birçok farklı yöne dağıtırdı; bu durum L kutusuna uyar.","Havlu pürüzlüdür, ışınları iki düzenli gruba ayırmaz, her yöne dağıtır."],
"M'den çıkan ışınlar iki gruptur; her grubun ışınları kendi içinde paraleldir. Paralel kalma pürüzsüz yüzeyin, iki ayrı yön ise iki farklı eğimin işaretidir. Bu yüzden M'de farklı eğimli iki düz ayna olabilir. K'de tek yön, L'de dağınık yönler vardır.","P37","Öğrenci kutulardan çıkan ışınların yönünü yalnız çizimden okur.")

GEM["P38"]=("""Two panels side by side showing the same modern office building facade seen from the street, with a small brown bird flying in front of it, same viewpoint. LEFT panel: the facade windows are glossy, very smooth glass; they show a clear mirror picture of blue sky, white clouds and a green tree, so the wall looks like open sky; the bird flies straight towards the glass. RIGHT panel: the same windows are covered with a frosted, matte film; they look evenly milky white, with no picture of sky or tree; the bird is turning away to the side. No injured birds, no people, no text on the building.""",["Film öncesi","Film sonrası"])
t("neden_sonuc","uzun şıklı","KG17","orta","Bir iş merkezinin camlarına sık sık kuşlar çarpıyordu. Yönetim camları özel bir filmle kaplattıktan sonra çarpmalar neredeyse bitti.\n\n**Filmin kuşları koruması nasıl açıklanır?**",
["Film camı matlaştırıp ışığı dağıtmış, camda gökyüzü görüntüsünün oluşmasını önlemiştir.","Film camı parlatıp ışığı tek yöne yansıtmış, gökyüzü görüntüsünü daha net yapmıştır.","Film camın ışığı yansıtmasını durdurmuş, binanın kuşlara görünmez olmasını sağlamıştır.","Film cama kendi ışığını verdirmiş, kuşların binayı uzaktan fark etmesini sağlamıştır."],
["Gökyüzü görüntüsü film öncesindeki camda nettir; filmden sonra görüntü kaybolmuştur.","Filmli cam süt beyazı görünmektedir; ışık yansımasaydı kuşlar camı fark edemezdi.","Film ışık üretmez; cam, üzerine düşen ışığı farklı yönlere yansıttığı için beyaz görünür."],
"Film öncesinde pürüzsüz camda gökyüzü ve ağaç net görünür; kuş burayı açık hava sanır. Film sonrasında cam mat ve beyazdır, gökyüzü görüntüsü yoktur. Mat film ışığı dağınık yansıtır, kuş karşısında bir engel olduğunu görür.","P38","Öğrenci camda gökyüzü görüntüsünün ne zaman oluştuğunu yalnız görselden alır.")

def izgara(ad,sut,g=(5.4,2.2),fs=10.5):
    def f(ax):
        sat=-(-len(ad)//sut); bos(ax,(0,sut),(0,sat)); ax.set_aspect("auto")
        for i,a in enumerate(ad):
            x,y=i%sut,sat-1-i//sut; ax.add_patch(Rectangle((x+.02,y+.03),.96,.94,fc="#fafafa",ec="#555")); yz(ax,x+.12,y+.82,str(i+1),11,weight="bold"); yz(ax,x+.5,y+.42,a,fs)
    return (f,g)
CIZ["P39"]=izgara(["Kadife perde","Durgun\nsu birikintisi","Kuru asfalt","Cam vitrin","Kum tepesi","Cilalı metal\nkapı"],3)
t("karsilastirma","görselli","KG8","kolay","Yansıma avı oyununda takımlara altı kutulu bir kart dağıtılıyor. Takımlar, paralel ışınları farklı yönlere yansıtan yüzeylerin kutularını boyayacak.\n\n**Oyunu hatasız bitiren takım hangi kutuları boyamıştır?**",
["1, 3 ve 5","2, 4 ve 6","1, 2 ve 5","3, 4 ve 6"],
["Durgun su, cam ve cilalı metal pürüzsüzdür; bunlar ışınları paralel yansıtan yüzeylerdir.","Durgun suyun yüzeyi pürüzsüzdür; kadife ve kumla aynı grupta olamaz.","Asfalt doğrudur ama cam vitrin ve cilalı metal ışığı düzgün yansıtır."],
"Paralel ışınları farklı yönlere yansıtan yüzeyler pürüzlüdür. Kartta kadife perde (1), kuru asfalt (3) ve kum tepesi (5) pürüzlüdür. Durgun su, cam vitrin ve cilalı metal kapı pürüzsüz olduğu için ışığı düzgün yansıtır.","P39","Öğrenci hangi numarada hangi yüzeyin olduğunu yalnız karttan okur.")

GEM["P40"]=("""Three panels in a row showing the same park pond seen from the same spot, a red playground slide standing on the far edge of the pond. LEFT panel: high circular waves and splash drops in the middle of the pond; the slide's reflection is completely broken, only scattered red spots. MIDDLE panel: a boy at the near edge holds a stone in his raised hand, the water is perfectly flat and shows a sharp upside-down slide. RIGHT panel: the boy stands with empty hands; weak wide rings are still on the water near the edges; the upside-down slide is recognisable but slightly wavy. Same boy with a yellow coat. No arrows.""",["1","2","3"])
t("surec_siralama","görselli","KG17","kolay","Parktaki gölette oynayan Mert, suya tek bir taş atıyor. Annesi bu sırada üç fotoğraf çekiyor, ama fotoğraflar albüme karışık diziliyor.\n\n**Fotoğrafların çekilme sırası hangisidir?**",
["1 - 2 - 3","2 - 1 - 3","2 - 3 - 1","3 - 1 - 2"],
["Taş 2. fotoğrafta hâlâ Mert'in elindedir; büyük dalgalar bundan önce oluşamaz.","Zayıf halkalar, büyük dalgalardan sonra kalır; 3. fotoğraf 1. fotoğraftan sonra gelir.","3. fotoğrafta Mert'in eli boştur; tek taş attığına göre bu kare başa konamaz."],
"2. fotoğrafta taş Mert'in elindedir, su düzdür ve kaydırağın görüntüsü nettir. 1. fotoğrafta taş suya düşmüş, dalgalar ışığı dağıttığı için görüntü parçalanmıştır. 3. fotoğrafta dalgalar zayıflamış, görüntü yeniden seçilir olmuştur. Sıra 2 - 1 - 3'tür.","P40","Öğrenci taşın, dalgaların ve görüntünün durumunu yalnız fotoğraflardan alır.",d=1)

t("gorus_degerlendirme","bağlam","KG18","kolay","Sınıfta, defter sayfasında yüzümüzü neden göremediğimiz tartışılıyor.\nBaran: \"Kâğıt, üzerine düşen ışığı hiç yansıtmaz.\"\nNehir: \"Kâğıt ışığı yansıtır ama ışınlar farklı yönlere gider.\"\nTuna: \"Kâğıt ince olduğu için ışığı düzgün yansıtır.\"\n\n**Tartışmada doğru açıklamayı kim yapmıştır?**",
["Yalnız Nehir","Yalnız Baran","Nehir ve Tuna","Baran ve Tuna"],
["Kâğıt ışığı hiç yansıtmasaydı sayfayı ve üstündeki yazıları göremezdik.","Tuna yanılır; kâğıt düzgün yansıtsaydı yüzümüzü görürdük, incelik bunu sağlamaz.","İkisi de yanılır; kâğıt ışığı yansıtır ama yüzeyi lifli olduğu için dağıtır."],
"Kâğıdı görebilmemiz, üzerine düşen ışığı yansıttığını gösterir; Baran yanılmaktadır. Yüzümüzü göremememiz ise ışınların düzgün yansımadığını gösterir; Tuna da yanılmaktadır. Nehir, kâğıdın ışığı farklı yönlere yansıttığını söyleyerek doğru açıklamayı yapmıştır.")

t("deney_tasarimi","bağlam","KG11","zor","Selin, telefon ekranındaki çiziklerin görüntüyü nasıl etkilediğini merak ediyor. Eski bir ekran camını her seferinde 10 kez daha çiziyor, aynı lambanın camdaki görüntüsüne aynı uzaklıktan bakıp netliğe puan veriyor.\n\n**Selin'in deneyindeki değişkenler hangi seçenekte doğru verilmiştir?**",
["Değiştirdiği: çizik sayısı — Ölçtüğü: netlik puanı — Aynı tuttuğu: lamba","Değiştirdiği: netlik puanı — Ölçtüğü: çizik sayısı — Aynı tuttuğu: lamba","Değiştirdiği: çizik sayısı — Ölçtüğü: lamba — Aynı tuttuğu: netlik puanı","Değiştirdiği: lamba — Ölçtüğü: netlik puanı — Aynı tuttuğu: çizik sayısı"],
["Netliği Selin ayarlamaz; netlik, çizikler arttıkça ortaya çıkan ve puanlanan sonuçtur.","Lamba ölçülmez, her denemede aynıdır; netlik puanı ise her denemede yeniden bakılan sonuçtur.","Her denemede aynı lamba kullanılmıştır; elle artırılan şey çiziklerin sayısıdır."],
"Selin her denemede çizik sayısını kendisi artırır; bu, değiştirdiği (bağımsız) değişkendir. Sonuçta baktığı şey görüntünün netlik puanıdır; bu, ölçtüğü (bağımlı) değişkendir. Lamba ve uzaklık her denemede aynıdır; bunlar sabit tutulan değişkenlerdir.")

t("deney_tasarimi","bağlam","KG11","zor","Bir kütüphane görevlisi, bazı kitapların sayfasında lamba parlaması olduğunu, bazılarında olmadığını görüyor. Bunun sayfa yüzeyiyle ilgisini deneyle araştıracak.\n\n**Görevlinin deneyine en uygun araştırma sorusu hangisidir?**",
["Aynı lamba altında mat ve parlak kâğıttan hangisinde parlama oluşur?","Okurlar kütüphanede en çok hangi konudaki kitapları seçmektedir?","Farklı lambalar altında hangi kitaplar daha kolay ve rahat okunur?","Kalın kitapların sayfa sayısı ince kitaplarınkinden kaç fazladır?"],
["Okurların kitap seçimi sayfa yüzeyi ile parlama arasındaki ilişkiyi araştırmaz.","Hem lamba hem kitap değiştiğinden parlamanın nedeni sayfa yüzeyi mi lamba mı anlaşılmaz.","Sayfa sayısı yüzeyin mat ya da parlak olmasıyla ilgili bir ölçüm değildir."],
"Araştırma sorusunda değiştirilen şey sayfanın yüzeyi, gözlenen şey parlama olmalı, öteki koşullar aynı kalmalıdır. Aynı lamba altında mat ve parlak kâğıdı karşılaştıran soru bunu sağlar. Lambaların da değiştiği soru iki değişkeni birbirine karıştırır.")

t("neden_sonuc","uzun şıklı","KG17","zor","Karanlık bir odada masaya bir ayna ile beyaz bir kâğıt yan yana konuyor. İkisine de tepeden fener tutuluyor. Masanın yanında oturan Umut, kâğıdı aydınlık, aynayı ise karanlık görüyor.\n\n**Umut'un aynayı karanlık görmesinin nedeni nedir?**",
["Ayna ışığı tek yöne yansıtır; bu ışık Umut'un gözüne ulaşmaz.","Ayna ışığı her yöne dağıtır; Umut'un gözüne gelen ışık zayıflar.","Ayna ışığı yansıtmaz; fenerin ışığı aynanın içinde kaybolur.","Ayna ışığı içinden geçirir; fenerin ışığı masaya ulaşır."],
["Işığı her yöne dağıtan ayna değil kâğıttır; Umut kâğıdı bu yüzden aydınlık görür.","Ayna ışığı çok iyi yansıtır; ışık kaybolmaz, tepeye doğru geri gider.","Aynanın arkası ışığı geçirmez; ışık masaya ulaşmaz, yüzeyden geri döner."],
"Bir yeri aydınlık görmemiz için oradan yansıyan ışığın gözümüze gelmesi gerekir. Ayna tepeden gelen ışığı düzgün yansıtıp yukarı gönderir, yanda oturan Umut'a ışık gelmez. Kâğıt ışığı her yöne dağıttığı için bir bölümü Umut'un gözüne ulaşır.")

t("cikarim","bağlam","KG18","zor","Lale, \"Mat ve beyaz bir karton da ışığı yansıtır.\" diyor. Arkadaşı ona inanmıyor. Lale, karanlık odada yapacağı bir gözlemle bu düşüncesini kanıtlamak istiyor.\n\n**Hangi gözlem Lale'nin düşüncesine kanıt olur?**",
["Kartona fener tutulunca kartonun karşısındaki duvarın hafifçe aydınlanması","Kartona fener tutulunca kartonun arkasında koyu bir gölgenin oluşması","Fener doğrudan duvara tutulunca duvarda parlak bir lekenin oluşması","Fener kapatılınca kartonun ve duvarın görünmez olması"],
["Arkadaki gölge, kartonun ışığı geçirmediğini gösterir; yansıttığını kanıtlamaz.","Bu gözlemde karton hiç kullanılmamıştır; duvara ışık fenerden doğrudan gelir.","Bu gözlem kartonun ışık üretmediğini gösterir; ışığı yansıttığına kanıt olmaz."],
"Kanıt, ışığın kartona çarpıp geri döndüğünü göstermelidir. Fener yalnız kartona tutulduğu hâlde karşıdaki duvar aydınlanıyorsa bu ışık kartondan yansımıştır. Gölge ışığın geçmediğini, fenerin kapanması da kartonun ışık kaynağı olmadığını gösterir.")

t("karsilastirma","uzun şıklı","KG2","orta","**Pürüzlü ve pürüzsüz iki yüzeye paralel ışınlar gönderildiğinde hangisi her ikisinde de gerçekleşir?**",
["Işınlar yüzeye çarpıp geldikleri ortama geri döner.","Işınlar yüzeyden ayrılırken birbirine paralel kalır.","Işınlar yüzeyden ayrılırken farklı yönlere dağılır.","Işınlar yüzeyde bakan kişinin net görüntüsünü verir."],
["Paralel kalma yalnız pürüzsüz yüzeydeki düzgün yansımada görülür.","Farklı yönlere dağılma yalnız pürüzlü yüzeydeki dağınık yansımada görülür.","Net görüntü yalnız ışığın düzgün yansıdığı pürüzsüz yüzeyde oluşur."],
"Düzgün yansıma da dağınık yansıma da bir yansımadır; ikisinde de ışık yüzeye çarpıp aynı ortama geri döner. Işınların paralel kalması ve net görüntü yalnız pürüzsüz yüzeye, farklı yönlere dağılma yalnız pürüzlü yüzeye özgüdür.",baglam=False)

t("hipotez_sinama","bağlam","KG10","orta","Gezi dönüşü Arda, \"Su yüzeyinde her zaman net görüntü oluşur.\" diyor. Rehber, gezide gördükleri bir manzaranın bu genellemeyi çürüttüğünü söylüyor.\n\n**Rehber hangi manzaradan söz ediyor olabilir?**",
["Fırtınalı denizde kıyıdaki evlerin görüntüsünün seçilememesi","Sabah dağ gölünde tepelerin ters görüntüsünün görülmesi","Yağmurdan sonra su birikintisinde binaların görülmesi","Kuyunun durgun suyunda bakanların yüzlerinin görülmesi"],
["Durgun dağ gölünde görüntü oluşmuştur; bu örnek genellemeyi destekler, çürütmez.","Su birikintisinde görüntü vardır; genellemeye uyan bir örnektir.","Kuyudaki su durgundur ve yüzleri göstermiştir; genellemeye ters düşmez."],
"\"Her zaman\" diyen bir genellemeyi, su yüzeyinde görüntünün oluşmadığı tek bir örnek çürütür. Fırtınalı denizde dalgalar yüzeyi pürüzlendirir, ışık dağınık yansır ve evler seçilmez. Dağ gölü, birikinti ve kuyuda görüntü oluşmuştur.")

t("onculu","öncüllü","KG8","zor","Bir sınıfta pencereden gelen ışık akıllı tahtanın camında parlıyor, yandaki öğrenciler yazıları okuyamıyor. Öğrenciler üç öneri sunuyor.\nI. Tahtanın camına mat bir film yapıştırmak\nII. Pencereye perde takıp tahtaya gelen Güneş ışığını engellemek\nIII. Tahtanın camını parlatıcıyla silip daha pürüzsüz yapmak\n\n**Önerilerden hangileri parlama sorununu azaltır?**",
["Yalnız I","Yalnız III","I ve II","II ve III"],
["II de işe yarar; tahtaya pencereden ışık gelmezse yansıyıp göze gidecek ışık da olmaz.","Daha pürüzsüz cam ışığı daha düzgün yansıtır; parlama azalmaz, artabilir.","II doğrudur ama III yanlıştır; parlatmak yüzeyi pürüzsüzleştirip parlamayı sürdürür."],
"Parlama, pencereden gelen ışığın camdan düzgün yansıyıp göze ulaşmasıdır. Mat film ışığı dağıtır (I), perde ise gelen ışığı keser (II); ikisi de parlamayı azaltır. Camı daha pürüzsüz yapmak düzgün yansımayı güçlendireceği için III işe yaramaz.",d=2)

t("surec_siralama","bağlam","KG17","zor","Bir otelin cilalı mermer zemini zamanla matlaşıyor. Temizlik sorumlusu olanları zincir hâlinde yazıyor, ama bir halka eksik kalıyor: \"Ayakkabılar zemine kum taşıdı. → Kum taneleri mermeri çizdi. → ... → Avizenin zemindeki görüntüsü bulanıklaştı.\"\n\n**Zincirdeki boş yere hangi cümle gelmelidir?**",
["Zeminden yansıyan ışınlar farklı yönlere dağılmaya başladı.","Zeminden yansıyan ışınlar birbirine paralel kalmaya başladı.","Avize eskisinden daha az ışık vermeye başladı.","Zemin, üzerine düşen ışığı yansıtmayı bıraktı."],
["Paralel yansıma net görüntü verir; oysa zincirin sonunda görüntü bulanıklaşmıştır.","Avizenin ışığının azalması çiziklerin sonucu olamaz; çizikler zemindedir.","Zemin hâlâ görülüyor ve bulanık görüntü veriyorsa ışığı yansıtmayı sürdürüyordur."],
"Eksik halka, çiziklerin görüntüyü nasıl bozduğunu açıklamalıdır. Çizikler zemini pürüzlendirir; pürüzlü yüzeyden ışınlar farklı yönlere yansır. Işınlar dağılınca avizenin görüntüsü bulanıklaşır. Işık yine yansır, avize de aynı ışığı vermektedir.")

t("model","bağlam","KG12","orta","Gösteri grubu, yansımayı bedenleriyle canlandırıyor. Yan yana dizilen altı öğrenci ışınları temsil ediyor ve duvara doğru birlikte yürüyor. Duvara dokununca geri dönecekler.\n\n**Grup, düzgün yansımayı canlandırmak için nasıl geri dönmelidir?**",
["Hepsi aynı yöne, yan yana yürüyerek","Her biri ayrı bir yöne, dağılarak","Hepsi duvarın dibinde bekleyerek","Hepsi tek bir noktada toplanarak"],
["Ayrı yönlere dağılmak dağınık yansımayı canlandırır; bu, pürüzlü yüzeyde olur.","Duvarda kalmak ışığın geri dönmediğini anlatır; yansımada ışık geri döner.","Düz ve pürüzsüz yüzeyden yansıyan paralel ışınlar bir noktada birleşmez, paralel kalır."],
"Öğrenciler duvara yan yana, yani paralel gelmektedir. Düzgün yansımada paralel gelen ışınlar yüzeyden yine paralel ayrılır. Bu yüzden öğrenciler aynı yöne ve yan yana dönmelidir; ayrı yönlere dağılmaları dağınık yansımayı gösterirdi.")
# ---- OYSS
GEM["P51"]=("""One panel: materials for a simple light experiment arranged neatly on a dark wooden table, seen from slightly above. From left to right: a roll of silver aluminium kitchen foil with two equal square pieces already cut from it, both flat and smooth; a small black pocket torch; a sheet of black card with three narrow parallel slits cut in it; a large white cardboard screen standing upright at the back; a wooden ruler without any numbers or marks readable. Nothing else on the table, no people, no hands, no light beam switched on.""",[])
o("deney_tasarimi","orta","Bir grup öğrenci, masadaki malzemelerle \"Yüzeyin pürüzlü olması ışığın yansımasını nasıl etkiler?\" sorusunu araştıracak. Yarıklı siyah karton, fenerin ışığını paralel ışınlara ayırmak içindir. Beyaz karton da yansıyan ışığın izini görmek için kullanılacaktır.",
[("**Masadaki iki folyo parçasını kullanarak bu soruya cevap verecek deneyin adımlarını yazınız.**","Folyolardan biri buruşturulup açılır, öteki düz bırakılır. Yarıklı kartondan geçen ışık önce düz, sonra buruşuk folyoya aynı uzaklıktan ve aynı eğimle tutulur. Beyaz kartonda oluşan izler çizilir ve karşılaştırılır.",4,"Folyolardan birini buruşturma 1 puan, iki folyoya ışık tutma 1 puan, uzaklık ya da eğimi aynı tutma 1 puan, beyaz kartondaki izleri kaydedip karşılaştırma 1 puandır."),
("**Buruşuk folyoda beyaz kartonda görülecek izi tahmin ediniz ve nedenini açıklayınız.**","Üç belirgin çizgi yerine geniş, soluk ve düzensiz bir aydınlık görülür. Çünkü buruşuk folyo pürüzlüdür, paralel ışınları farklı yönlere yansıtır.",3,"İzin yayılacağını ya da soluklaşacağını yazan cevap 1 puan, buna folyonun pürüzlü olduğunu ekleyen 2 puan, ışınların farklı yönlere yansıdığını da söyleyen 3 puan alır.")],"P51","Öğrenci kullanabileceği malzemeleri yalnız görselden alır.")

def p52(ax):
    bos(ax,(-.5,9.6),(-.95,2)); A=np.array([[.2,0],[3,0]]); B=purz(3,6.2,R1); C=np.array([[6.2,0],[9.2,0]])
    P=np.vstack([A,B[1:-1],C]); yuz(ax,P)
    for xs in ((.95,1.25,1.55),(3.9,4.4,4.9),(7.1,7.4,7.7)): demet(ax,P,xs,L1=1.6,L2=1.25)
    for x,a in ((1.6,"1"),(4.6,"2"),(7.7,"3")): yz(ax,x,-.68,a,13,weight="bold")
    for x in (3,6.2): ax.plot([x,x],[-.5,.45],color="k",ls=":",lw=1.2)
CIZ["P52"]=(p52,(6,2.1))
o("gozlem_yorumlama","kolay","Eski bir metal tepsi, bazı bölgeleri aşındığı için farklı görünüyor. Bir öğrenci tepsinin üç bölgesine paralel ışınlar gönderip ışınların yolunu çiziyor.",
[("**Çizimdeki 1, 2 ve 3 numaralı bölgelerde gerçekleşen yansıma türlerini yazınız.**","1: düzgün yansıma, 2: dağınık yansıma, 3: düzgün yansıma.",3,"Her bölge için doğru yazılan yansıma türü 1 puandır; 2. bölge için \"bozuk yansıma\" yazılırsa o bölgenin puanı verilmez."),
("**Aşınmış bölgenin numarasını yazınız ve bunu yansıyan ışınların yönüyle kanıtlayınız.**","2 numaralı bölge aşınmıştır. Bu bölgeye paralel gelen ışınlar farklı yönlere yansımıştır; öteki bölgelerde yansıyan ışınlar paralel kalmıştır.",2,"Yalnız \"2\" yazan cevap 1 puan alır; yansıyan ışınların yönlerini kanıt gösteren 2. puanı da alır.")],"P52","Öğrenci ışınların üç bölgedeki yönünü yalnız çizimden okur.")

GEM["P53"]=("""One wide photograph-like picture of a lake seen from a low hill, daylight, clear sky. A long stone breakwater (jetty) runs from the front edge to the far shore and divides the lake into two halves. On the LEFT half the water is sheltered and as flat as glass: the three white houses and the green hill behind it appear upside down, sharp and complete in the water. On the RIGHT half small wind waves cover the whole surface: the identical row of houses on that shore gives no recognisable reflection, only broken white and green glints. Same light on both halves. No boats, no people, no flags.""",["Sol taraf","Sağ taraf"])
o("neden_sonuc","orta","Taş bir dalgakıran, gölü ikiye ayırıyor. Tepeden bakan Sevgi, iki taraftaki suyun kıyıdaki evleri aynı biçimde göstermediğini fark ediyor. Güneş ışığı iki tarafa da aynı şekilde geliyor.",
[("**İki taraftaki suyun görünüşünü, yüzey yapısı ve evlerin görüntüsü bakımından karşılaştırınız.**","Sol tarafta su dümdüzdür ve evlerin net, ters görüntüsü vardır. Sağ tarafta su küçük dalgalarla kaplıdır, evlerin görüntüsü seçilmez, yalnız parça parça parıltılar vardır.",2,"Yalnız yüzey yapısını (düz-dalgalı) ya da yalnız görüntüyü (var-yok) karşılaştıran cevap 1 puan alır."),
("**Bu farkın nedenini yansıma türlerini kullanarak açıklayınız.**","Sol taraftaki pürüzsüz su ışığı düzgün yansıtır, ışınlar düzenini korur ve görüntü oluşur. Sağ tarafta dalgalar yüzeyi pürüzlendirir, ışık dağınık yansır ve net görüntü oluşmaz.",2,"Yansıma türlerini doğru taraflarla eşleyip dalgaların yüzeyi pürüzlendirdiğini yazmayan cevap 1 puan alır."),
("**Rüzgâr dindiğinde sağ tarafta neyin değişip neyin değişmeyeceğini yazınız.**","Dalgalar kaybolur, yansıma düzgün olur ve evlerin görüntüsü oluşur. Suyun ışığı yansıtması ise değişmez; su dalgalıyken de ışığı yansıtıyordu.",2,"Yalnız görüntünün oluşacağını yazan 1 puan, ışığın önceden de yansıdığını değişmeyen olarak ekleyen 2 puan alır.")],"P53","Öğrenci iki taraftaki su yüzeyini ve görüntüyü yalnız görselden alır.")

def p54(ax):
    x=[0,1,2,3,4]; ax.plot(x,[95,80,66,50,36],"-o",color="k",label="Sıradan cam"); ax.plot(x,[95,92,90,87,85],"--s",color="#777",label="Sert kaplamalı cam")
    ax.set_xticks(x); ax.set_ylim(0,102); eksen(ax,"Kum fırtınası sayısı","Görüntü netliği (puan)"); ax.legend(fontsize=9.5,framealpha=1,loc="lower left")
CIZ["P54"]=(p54,(5.3,3))
o("veri_yorumlama","zor","Çöldeki bir araştırma istasyonunun camları, kum fırtınalarında çiziliyor. Görevliler iki tür camda, her fırtınadan sonra istasyon lambasının camdaki görüntüsünün netliğini puanlıyor.",
[("**Dört fırtına sonunda her camın netlik puanının kaç azaldığını hesaplayınız.**","Sıradan cam: 95 − 36 = 59 puan azalmıştır. Sert kaplamalı cam: 95 − 85 = 10 puan azalmıştır.",2,"Her cam için doğru bulunan azalma 1 puandır; yalnız son puanları (36 ve 85) yazan cevap puan almaz."),
("**Sıradan camdaki azalmanın nedenini, kum tanelerinin yüzeye etkisini belirterek açıklayınız.**","Kum taneleri camı çizer ve yüzey pürüzlenir. Pürüzlenen yüzeyden ışınlar farklı yönlere yansır, düzgün yansıma azaldığı için görüntü bulanıklaşır.",3,"Camın çizildiğini yazan 1 puan, yüzeyin pürüzlendiğini ekleyen 2 puan, ışınların farklı yönlere yansıdığını da söyleyen 3 puan alır."),
("**Grafikteki gidişe göre beşinci fırtınadan sonra sıradan camın yaklaşık puanını tahmin ediniz.**","Puan her fırtınada yaklaşık 15 azalmaktadır; beşinci fırtınadan sonra yaklaşık 21 olur (18 ile 25 arası kabul edilir).",2,"Her fırtınadaki azalmayı yaklaşık 15 bulup son çıkarmayı yanlış yapan cevap 1 puan alır.")],"P54","Öğrenci netlik puanlarını yalnız grafikten okur.")

o("gorus_degerlendirme","orta","Okul tiyatrosunda dekor tartışılıyor. Eylem, \"Sahne zeminini cilalayalım; zemin parlarsa seyirciler oyuncuları daha iyi görür.\" diyor. Can ise \"Zemin mat olsun; yoksa sahne lambaları bazı seyircilerin gözünü alır.\" diyor.",
[("**Işığın cilalı ve mat zeminden nasıl yansıyacağını karşılaştırınız.**","Cilalı zemin pürüzsüzdür, lambaların ışığını düzgün yansıtıp belli yönlere gönderir. Mat zemin pürüzlüdür, ışığı farklı yönlere dağıtır.",2,"Yalnız bir zeminin yansıma türünü doğru yazan cevap 1 puan alır."),
("**Hangi öğrencinin önerisinin uygulanması gerektiğine karar veriniz ve gerekçesini seyirciler açısından yazınız.**","Can'ın önerisi uygulanmalıdır. Cilalı zeminde lambaların ışığı düzgün yansıyıp o yönde oturan seyircilerin gözüne gelir; mat zeminde ışık dağıldığı için gözü rahatsız etmez.",3,"\"Can\" yazıp gerekçe vermeyen 1 puan, yalnız mat zeminin ışığı dağıttığını söyleyen 2 puan alır; bunu seyircinin gözüne gelen ışıkla ilişkilendiren 3 puan alır.")])

CIZ["P56"]=tab(["Yüzey","Yansıma türü","Gerekçe"],[["Durgun havuz","Düzgün","Yüzeyi pürüzsüz"],["Halı","Dağınık","Yüzeyi pürüzlü"],["Parlak tepsi","Dağınık","Metalden yapılmış"],["Mat duvar","Düzgün","Rengi beyaz"]],(5.3,2.2))
o("hata_bulma","orta","Yiğit, evdeki dört yüzeyi inceleyip bir ödev tablosu hazırlıyor. Öğretmeni, tablodaki iki satırda hem yansıma türünün hem gerekçenin düzeltilmesi gerektiğini yazıyor.",
[("**Düzeltilmesi gereken iki satırı belirleyiniz ve bu satırları doğru biçimde yeniden yazınız.**","Parlak tepsi: düzgün, yüzeyi pürüzsüz. Mat duvar: dağınık, yüzeyi pürüzlü.",4,"Her satır için yansıma türünü düzeltmek 1 puan, gerekçeyi yüzeyin pürüzlülüğüyle değiştirmek 1 puandır; doğru satırları değiştiren cevaptan o satır için puan verilmez."),
("**Yiğit'in \"rengi beyaz\" gerekçesinin yansıma türünü açıklayıp açıklamadığını bir örnekle değerlendiriniz.**","Açıklamaz. Örneğin beyaz porselen tabak ışığı düzgün, beyaz peçete dağınık yansıtır; ikisi de beyazdır ama yüzeylerinin pürüzlülüğü farklıdır.",2,"\"Açıklamaz\" deyip örnek vermeyen cevap 1 puan alır; aynı renkte biri pürüzlü biri pürüzsüz iki yüzey örneği 2. puanı getirir.")],"P56","Öğrenci hatalı satırları yalnız tablodan bulur.")

GEM["P57"]=("""One panel: the inside of a small village cinema hall seen from the back row, looking towards the screen. The large screen is made of two equal halves joined in the middle. The LEFT half of the screen is matte white fabric and shows a clear, evenly bright picture of a simple yellow sunflower field. The RIGHT half is a glossy plastic sheet: on it there is one dazzling round white glare spot of the projector lamp, and the rest of that half looks dark so the sunflowers there can hardly be seen. A few spectators seen from behind, sitting in the middle rows. No text, no exit signs.""",["Sol yarı: eski perde — Sağ yarı: yeni eklenen parça"])
o("neden_sonuc","zor","Köy sinemasının perdesi yırtılınca görevli, perdenin sağ yarısına depoda bulduğu bir plastik levhayı takıyor. İlk gösterimde orta sıralardaki seyirciler perdenin iki yarısını birbirinden çok farklı görüyor.",
[("**Seyircilerin perdenin iki yarısında gördükleri arasındaki farkı yazınız.**","Sol yarıda film her yerinde eşit parlaklıkta ve net görünür. Sağ yarıda projektörün parlak bir lekesi vardır, geri kalanı karanlıktır ve film zor seçilir.",2,"Yalnız bir yarının görünüşünü doğru yazan cevap 1 puan alır."),
("**Plastik levhanın yüzeyi ve yansıma türü hakkında bir çıkarım yapınız.**","Plastik levhanın yüzeyi pürüzsüzdür; projektörün ışığını düzgün, yani belli bir yöne yansıtmaktadır.",2,"Yalnız yüzeyin pürüzsüz olduğunu ya da yalnız yansımanın düzgün olduğunu yazan cevap 1 puan alır."),
("**Görevlinin levhayı atmadan sorunu gidermesi için bir çözüm öneriniz ve işe yarama nedenini açıklayınız.**","Levhanın yüzeyi ince zımparayla pürüzlendirilebilir ya da üstüne beyaz mat boya sürülebilir (beyaz kumaş germek de kabul edilir). Yüzey pürüzlü olunca ışık farklı yönlere dağılır ve film her sıradan görülür.",3,"Uygulanabilir bir öneri 1 puan, yüzeyin mat ya da pürüzlü hâle geleceğini belirtme 1 puan, ışığın dağılıp her sıraya ulaşacağını yazma 1 puandır.")],"P57","Öğrenci perdenin iki yarısındaki görünüşü yalnız görselden alır.")

CIZ["P58"]=tab(["Deneme","Yüzey","Işık kaynağı","Bakılan yer"],[["1","Cilalı tahta","Mum","Tam karşıdan"],["2","Az zımparalı\ntahta","El feneri","Tam karşıdan"],["3","Çok zımparalı\ntahta","El feneri","Yandan"]],(5.7,2))
o("deney_tasarimi","zor","İrem, tahtanın pürüzlülüğü arttıkça tahtada görülen ışık kaynağı görüntüsünün nasıl değiştiğini araştırıyor. Üç deneme planlıyor, ama arkadaşı bu planla güvenilir bir sonuca varılamayacağını söylüyor.",
[("**Tablodaki planda İrem'in aynı tutması gerekirken değiştirdiği iki şeyi belirleyiniz.**","Işık kaynağı (mum, el feneri) ve bakılan yer (tam karşıdan, yandan).",2,"Bu iki değişkenden yalnız birini yazan cevap 1 puan alır; \"tahtanın yüzeyi\" yazılırsa o madde puan almaz, çünkü araştırılan değişken odur."),
("**Planı güvenilir hâle getirecek üç denemeyi yeniden yazınız.**","Üç denemede de aynı el feneri kullanılır ve tam karşıdan bakılır; yalnız yüzey değişir: cilalı, az zımparalı, çok zımparalı tahta (kaynak olarak üçünde de mum seçilmesi kabul edilir).",3,"Üç yüzeyi koruma 1 puan, ışık kaynağını üç denemede aynı yapma 1 puan, bakılan yeri aynı yapma 1 puandır."),
("**Düzeltilmiş deneyde görüntü netliğinin nasıl değişeceğine ilişkin bir hipotez yazınız.**","Tahta pürüzlendikçe ışık daha çok dağılır ve kaynağın görüntüsü bulanıklaşır.",2,"\"Pürüzlülük görüntüyü etkiler\" gibi değişimin yönünü söylemeyen cevap 1 puan alır.")],"P58","Öğrenci denemelerde nelerin değiştirildiğini yalnız tablodan bulur.")

o("karar","zor","Yerel gazetede şu haber çıkıyor: \"Yeni iş kulesinin dışı baştan sona ayna gibi camla kaplandı. Öğleden sonra kuleden yansıyan Güneş ışığı ana yola vuruyor. Sürücüler, yolun bir bölümünde birkaç saniye önlerini göremediklerini söylüyor. Yolun öteki bölümlerinde böyle bir yakınma yok.\"",
[("**Işığın yolun yalnız bir bölümünde göz kamaştırmasının nedenini açıklayınız.**","Kulenin camı pürüzsüzdür ve Güneş ışığını düzgün yansıtır. Işık dağılmadan belli bir yöne gittiği için yalnız o yöndeki yol bölümüne vurur.",3,"Camın pürüzsüz olduğunu yazan 1 puan, düzgün yansımayı ekleyen 2 puan, ışığın dağılmadan belli bir yöne gittiğini de belirten 3 puan alır."),
("**Belediyeye, kuleyi yıkmadan sorunu azaltacak bir çözüm tasarlayınız ve ışığın yansımasını nasıl değiştireceğini yazınız.**","Kulenin yola bakan camları mat filmle kaplanabilir. Film yüzeyi pürüzlendirir, ışık farklı yönlere dağılır ve yola vuran güçlü parlama azalır. (Camın önüne mat paneller ya da bitki yerleştirmek de kabul edilir.)",3,"Uygulanabilir bir çözüm 1 puan, ışığın dağılacağını ya da yola ulaşmadan engelleneceğini yazma 1 puan, yoldaki parlamanın azalacağını bağlama 1 puandır.")])

def p60(ax):
    bos(ax,(0,8.4),(-.95,2.2))
    for x,e,a in ((.3,[0]*6,"K"),(4.6,R2,"L")):
        P=purz(x,x+3.5,e); yuz(ax,P); demet(ax,P,(x+1.1,x+1.6,x+2.1),L1=2.1,cik=False); yz(ax,x+1.75,-.72,a,13,weight="bold")
CIZ["P60"]=(p60,(5.4,2.1))
o("model","kolay","Fen defterindeki iki çizim yarım kalmış. K ve L yüzeylerine gelen paralel ışınlar çizilmiş, ama yansıyan ışınlar çizilmemiş.",
[("**K ve L yüzeylerinden yansıyan ışınları çiziniz.**","K'de yansıyan üç ışın birbirine paralel ve sağ yukarı yönlüdür. L'de yansıyan üç ışın farklı yönlere gider. (L'de okların kesin yönü aranmaz, birbirine paralel olmamaları yeterlidir.)",4,"K'de okların paralel olması 2 puan, L'de okların farklı yönlere gitmesi 2 puandır; oklar yüzeyin altına çizilirse o yüzey puan almaz."),
("**Bir kişinin yüzünü net görebileceği yüzeyi seçiniz ve nedenini yazınız.**","K yüzeyi; çünkü pürüzsüzdür ve ışınları düzenini bozmadan, düzgün yansıtır.",2,"Yalnız \"K\" yazan cevap 1 puan alır.")],"P60","Öğrenci yüzeylerin yapısını ve gelen ışınların yönünü yalnız çizimden alır.")

GEM["P61"]=("""One panel: two handmade school models standing side by side on a table. LEFT model: a piece of smooth flat cardboard; five long red drinking straws come down to it from the upper left, all parallel, touching the cardboard at five points, and from the same points five blue straws rise to the upper right, all parallel to each other. RIGHT model: a piece of crumpled, bumpy egg-box cardboard; five red straws come down from the upper left, all parallel, and from the points where they touch five blue straws rise in five clearly different directions. No text, no arrows, no people.""",["1. model","2. model"])
o("model","orta","Kırmızı pipetler, mavi pipetler ve karton kullanan iki öğrenci, ışığın yansımasını anlatan birer model yapıyor.",
[("**Modellerde kırmızı pipetlerin, mavi pipetlerin ve kartonların neyi temsil ettiğini yazınız.**","Kırmızı pipetler gelen ışınları, mavi pipetler yansıyan ışınları, kartonlar yansıtan yüzeyleri temsil eder.",3,"Doğru yazılan her karşılık 1 puandır; kırmızı ile mavinin yeri değiştirilirse yalnız kartonun puanı verilir."),
("**Dağınık yansımayı gösteren modeli belirleyiniz ve modeldeki bir kanıtla destekleyiniz.**","2. model; mavi pipetler farklı yönlere gitmektedir (kartonun girintili olması da kanıt sayılır).",2,"Yalnız model numarasını doğru yazan cevap 1 puan alır."),
("**Bu modellerin gerçek ışığı göstermede yetersiz kaldığı bir yönü yazınız.**","Pipetler durur, ışık ise yayılır. (Gerçekte beşten çok fazla ışın vardır; ışınlar pipet gibi elle tutulmaz; yüzeydeki girintiler gözle görülmeyecek kadar küçük olabilir, cevapları da kabul edilir.)",1,"Tek bir yetersizliği doğru yazmak 1 puandır, kısmi puan yoktur; \"model kötü yapılmış\" gibi yargılar puan almaz.")],"P61","Öğrenci pipetlerin yönünü yalnız görselden alır.")

CIZ["P62"]=tab(["Kaplama","Lamba\nparlaması","Kayma\ntehlikesi","Temizlik\nkolaylığı"],[["Cilalı mermer","Çok","Çok","Kolay"],["Mat seramik","Az","Az","Kolay"],["Halı","Yok","Az","Zor"],["Parlak laminat","Çok","Orta","Kolay"]],(5.4,2.4))
o("karar","orta","Bir sağlık merkezinin bekleme salonu yenilenecek. Zeminin göz kamaştırmaması, kaydırmaması ve kolay temizlenmesi isteniyor. Mimar dört kaplamayı karşılaştıran bir çizelge hazırlıyor.",
[("**Üç koşulu birlikte sağlayan kaplamayı belirleyiniz ve bunu çizelgedeki bilgilerle gösteriniz.**","Mat seramik; lamba parlaması az, kayma tehlikesi az, temizliği kolaydır.",2,"Kaplamayı doğru yazıp koşulların çizelgedeki karşılığını göstermeyen cevap 1 puan alır."),
("**Cilalı mermerde parlamanın çok, mat seramikte az olmasının nedenini açıklayınız.**","Cilalı mermer pürüzsüzdür, lambanın ışığını düzgün yansıtır ve ışık toplu hâlde göze gelir. Mat seramik pürüzlüdür, ışığı farklı yönlere dağıtır.",3,"İki yüzeyin pürüzlülüğünü karşılaştırma 1 puan, yansıma türlerini doğru yazma 1 puan, bunu göze gelen ışıkla ilişkilendirme 1 puandır.")],"P62","Öğrenci kaplamaların özelliklerini yalnız çizelgeden okur.")

GEM["P63"]=("""One panel, front view of a rectangular bathroom mirror above a white washbasin right after a hot shower. The whole mirror is covered with grey-white fog made of tiny droplets, except one wide horizontal stripe in the middle that has been wiped clean by a hand. Inside the wiped stripe the eyes and nose of a child and a green towel hanging behind the child are reflected sharply. Above and below the stripe, in the fogged parts, nothing can be recognised, only a uniform milky grey-white. The child himself is seen only from behind, the back of the head at the lower edge of the picture. No writing on the fog.""",[])
o("gozlem_yorumlama","orta","Emre duştan sonra buğulanan aynaya elini bir kez sürüyor ve karşısına geçiyor. Aynanın farklı yerlerinde farklı şeyler görüyor.",
[("**Aynanın silinen ve silinmeyen yerlerinde Emre'nin gördüklerini karşılaştırınız.**","Silinen şeritte gözlerini, burnunu ve arkasındaki yeşil havluyu net görür. Silinmeyen yerlerde hiçbir şey seçilmez, yalnız süt beyazı bir görünüm vardır.",2,"Yalnız silinen ya da yalnız silinmeyen yeri doğru anlatan cevap 1 puan alır."),
("**Buğulu yerlerin de ışığı yansıttığını gösteren bir kanıt yazınız.**","Buğulu yerler beyaz ve aydınlık görünmektedir; oradan gözümüze ışık gelmeseydi karanlık görünürdü.",2,"\"Buğulu yer görünüyor\" deyip bunu göze gelen ışıkla ilişkilendirmeyen cevap 1 puan alır."),
("**Damlacıkların yansıma türünü nasıl değiştirdiğini açıklayınız.**","Damlacıklar aynanın pürüzsüz yüzeyini küçük tümseklerle kaplar; düzgün yansıma dağınık yansımaya döner.",2,"Yalnız yüzeyin pürüzlendiğini ya da yalnız yansımanın dağınık olduğunu yazan cevap 1 puan alır.")],"P63","Öğrenci aynanın hangi bölgesinde ne göründüğünü yalnız görselden alır.")

o("deney_tasarimi","zor","Ayakkabı boyacısı Cemil Usta, \"Deriyi ne kadar çok fırçalarsam o kadar ayna gibi olur.\" diyor. Torunu Berk bu sözü sınamak istiyor. Elinde aynı deriden dört parça, bir ayakkabı fırçası, cila ve bir mum var.",
[("**Berk'in deneyinde değiştireceği ve gözleyeceği değişkenleri yazınız.**","Değiştireceği: fırçalama sayısı. Gözleyeceği: mumun derideki görüntüsünün netliği.",2,"İki değişkenden yalnız birini doğru yazan ya da ikisini yer değiştirerek yazan cevap 1 puan alır."),
("**Dört deri parçasını kullanarak bir deney planlayınız.**","Parçalara aynı miktarda cila sürülür. Birincisi hiç fırçalanmaz, ötekiler örneğin 20, 40 ve 60 kez fırçalanır. Mum hepsinin önüne aynı uzaklıkta konur, görüntünün netliği puanlanıp tabloya yazılır.",4,"Parçaları farklı sayıda fırçalama 1 puan, cilanın aynı miktarda olması 1 puan, mumun uzaklığını aynı tutma 1 puan, sonuçları kaydetme 1 puandır."),
("**Cemil Usta'nın sözünü destekleyecek deney sonucunu yazınız.**","Fırçalama sayısı arttıkça mumun derideki görüntüsünün netlik puanının da artması.",1,"Tek bir sonuç beklenir, kısmi puan yoktur; \"deri parlar\" yazıp fırçalama sayısıyla ilişki kurmayan cevap puan almaz.")])

CIZ["P65"]=tab(["Gün","Rüzgâr","Kalenin göldeki\ngörüntüsü"],[["Pazartesi","Yok","Net"],["Salı","Kuvvetli","Yok"],["Çarşamba","Hafif","Bulanık"],["Perşembe","Yok","Net"],["Cuma","Kuvvetli","?"]],(5,2.5))
o("cikarim","kolay","Kale manzaralı bir gölün kıyısında kafe işleten Sibel Hanım, müşterilerine kalenin sudaki görüntüsünü göstermek istiyor. Hafta boyunca gözlem yapıp not alıyor, cuma günü ise göle bakmayı unutuyor.",
[("**Gözlemlere göre cuma günü görüntünün nasıl olduğunu tahmin ediniz ve bu tahmini destekleyen günü yazınız.**","Cuma günü görüntü yoktur. Salı günü de rüzgâr kuvvetliydi ve görüntü oluşmamıştı.",2,"Tahmini doğru yazıp salı gününün verisini göstermeyen cevap 1 puan alır."),
("**Rüzgârın görüntüyü etkileme nedenini yansıma türleriyle açıklayınız.**","Rüzgâr suyu dalgalandırır ve yüzeyi pürüzlendirir. Işık dağınık yansır, net görüntü oluşmaz. Rüzgâr yokken su pürüzsüzdür ve ışık düzgün yansır.",3,"Rüzgârın dalga oluşturduğunu yazan 1 puan, dalgalı suda dağınık yansımayı belirten 2 puan, durgun sudaki düzgün yansımayla karşılaştıran 3 puan alır.")],"P65","Öğrenci rüzgâr ile görüntü arasındaki düzeni yalnız gözlem tablosundan çıkarır.")
