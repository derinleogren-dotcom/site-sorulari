from ciz import *
KOD="FB.6.4.3"; AD="Günlük hayattaki ayna çeşitlerine ilişkin bilimsel çıkarım yapabilme"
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
def yay(x,y,tur,H=1.1,R=3.2,n=60):
    """ışık soldan gelir; tur: 'cukur','tumsek','duz'. (x,y) yüzün ortası, H yarı yükseklik"""
    q=np.linspace(-H,H,n)
    s=R-np.sqrt(R*R-q*q); dx={"cukur":-s,"tumsek":s,"duz":s*0}[tur]
    return np.column_stack([x+dx,y+q])
def arka(ax,P,h=.16):
    ax.plot(P[:,0],P[:,1],color="#222",lw=3)
    for a in P[::4]: ax.plot([a[0]+.03,a[0]+h],[a[1],a[1]-h*.7],color="#777",lw=.8)
def paralel(ax,x,y,tur,H=1.1,R=3.2,ys=(-.6,-.2,.2,.6),Lg=2.2,Lc=1.9,ciz=True,eg=-9):
    P=yay(x,y,tur,H,R); arka(ax,P); d=yon(eg)
    for v in ys:
        h=carp(P,np.array([x,y+v])-d*5,d); H0,r,_=h
        isin(ax,H0-d*Lg,H0,KI,1.5,.35)
        if ciz: isin(ax,H0,H0+r*Lc,MA,1.5,.75)
# ---- 1-25
GEM["P01"]=("""Three panels in a row. In every panel the same girl (round face, short black hair, yellow T-shirt), seen from behind at the lower edge of the picture, stands close to a wall mirror of the same outer size, and we see her reflection in the mirror; behind her is the same room with a door and a plant. LEFT panel: the reflection is upright and clearly smaller than a normal reflection, and almost the whole room with door and plant is squeezed into the mirror. MIDDLE panel: the reflection is upright and strongly enlarged, only her eyes, nose and mouth fill the whole mirror. RIGHT panel: the reflection is upright and life-size, face and shoulders, with only a small part of the room. All mirror frames are identical plain black circles; do not show the side profile of the mirrors.""",["1. ayna","2. ayna","3. ayna"])
t("cikarim","görselli","KG12","kolay","Bilim parkında Ecrin, yan yana asılı üç aynaya aynı yakınlıktan sırayla bakıyor. Aynaların yüzey şekli yandan görülmüyor, yalnız içlerindeki görüntüler görülüyor.\n\n**Ecrin'in baktığı aynalar sırasıyla hangi çeşittir?**",
["Tümsek - çukur - düz","Çukur - tümsek - düz","Düz - çukur - tümsek","Tümsek - düz - çukur"],
["1. aynada görüntü küçük, 2. aynada büyüktür; yakından büyüten ayna tümsek değil çukur aynadır.","1. aynada görüntü küçülmüştür; düz ayna görüntüyü cisimle aynı boyda verir.","2. aynada yüz büyümüştür, bu yüzden düz ayna olamaz; aynı boyda görüntü 3. aynadadır."],
"Tümsek ayna görüntüyü küçültür ve geniş bir alanı gösterir; 1. aynada odanın neredeyse tamamı sığmıştır. Çukur ayna yakındaki yüzü büyütür; bu 2. aynadır. 3. aynada görüntü Ecrin'le aynı boydadır, bu düz aynadır.","P01","Öğrenci görüntülerin boyunu yalnız görselden karşılaştırır.")

def p02(ax):
    bos(ax,(0,10.4),(-1.9,1.4))
    for i,(a,tr) in enumerate((("K","tumsek"),("L","duz"),("M","cukur"))): x=2.75+i*3.45; paralel(ax,x,0,tr,1.15,3.0 if tr=="cukur" else 3.2,Lg=2.3,Lc=1.5 if tr=='tumsek' else 2.1); yz(ax,x-.9,-1.65,a,13,weight="bold")
CIZ["P02"]=(p02,(6,2.1))
t("karar","görselli","KG8","kolay","Doğa kampında yakıt kullanmadan su ısıtılacak. Kampçılar üç aynaya Güneş ışığını temsil eden paralel ışınlar gönderip ışınların yolunu çiziyor. Tencere, ışığın toplandığı yere konacak.\n\n**Güneş ocağı yapmak için hangi ayna seçilmelidir?**",
["Yalnız K","Yalnız L","Yalnız M","K ya da L"],
["K'de yansıyan ışınlar birbirinden uzaklaşır; ışık dağıldığı için tencere az ısınır.","L'de ışınlar paralel kalır; ışık küçük bir bölgede toplanmaz.","İki aynada da ışınlar bir araya gelmez; K dağıtır, L paralel yansıtır."],
"Suyu ısıtmak için Güneş ışığının küçük bir bölgede toplanması gerekir. Çizimlerde yansıyan mavi ışınlar yalnız M aynasının önünde bir araya gelir. M'nin yansıtıcı yüzü içe doğru çukurdur, yani çukur aynadır; tencere ışınların toplandığı yere konur.","P02","Öğrenci hangi aynanın ışınları topladığını yalnız çizimden görür.",d=2)

GEM["P03"]=("""Two panels side by side, close-up of the same large shiny stainless-steel soup spoon held upright by its handle at arm's length in front of a boy with curly brown hair and round red glasses (the boy himself is not visible, only his reflection in the spoon). LEFT panel: we see one face of the spoon's bowl; the boy's reflection is upside down (chin at the top, hair at the bottom) and small. RIGHT panel: the spoon has been turned around to its other face; the boy's reflection is upright and small, and a wide part of the room is visible around him. The two bowls have the same outline; do not make clear by shading which side is hollow. No text.""",["1. yüz","2. yüz"])
t("cikarim","görselli","KG6","orta","Çorbasını beklerken parlak kaşığına bakan Atlas, kaşığı kol boyu uzakta tutuyor. Kaşığın iki yüzünde gördüğü görüntüler birbirine benzemiyor.\n\n**Kaşığın yüzleri için hangi çıkarım doğrudur?**",
["1. yüz çukur ayna gibi, 2. yüz tümsek ayna gibi davranır.","1. yüz tümsek ayna gibi, 2. yüz çukur ayna gibi davranır.","1. yüz çukur ayna gibi, 2. yüz düz ayna gibi davranır.","1. yüz düz ayna gibi, 2. yüz tümsek ayna gibi davranır."],
["Tümsek aynada görüntü hiçbir zaman baş aşağı olmaz; 1. yüzdeki görüntü terstir.","2. yüzdeki görüntü düz ama küçüktür; düz aynada görüntü cisimle aynı boyda olurdu.","Düz aynada görüntü baş aşağı olmaz; 1. yüzde Atlas'ın çenesi yukarıdadır."],
"Çukur aynada uzaktaki cismin görüntüsü ters olabilir; 1. yüzde Atlas baş aşağı görünür, bu kaşığın iç yüzüdür. Tümsek aynada görüntü her zaman düz ve küçüktür; 2. yüz buna uyar, bu da kaşığın dış yüzüdür.","P03","Öğrenci görüntülerin ters mi düz mü olduğunu yalnız görselden alır.")

GEM["P04"]=("""Two panels side by side, same narrow street corner with high garden walls, same viewpoint of a waiting driver. On the pole at the corner hangs a round mirror of the same diameter in both panels. LEFT panel: the mirror shows only a short piece of empty road and part of a wall, objects at normal size. RIGHT panel: the mirror shows, all smaller, a long stretch of the side street with a cyclist, a red car and two pedestrians coming towards the corner. Outside the mirrors the scene is identical and none of the cyclist, red car or pedestrians can be seen directly. No text, no traffic signs with letters.""",["1. ayna","2. ayna"])
t("karar","uzun şıklı","KG8","orta","Mahalle sakinleri, bahçe duvarları yüzünden yan sokağın görülmediği köşeye bir ayna taktırmak istiyor. Belediye aynı yere iki farklı aynayı sırayla takıp deniyor.\n\n**Bu köşe için hangi ayna, hangi gerekçeyle seçilmelidir?**",
["2. ayna; tümsek olduğu için görüntüleri küçültüp daha geniş bir alanı gösterir.","2. ayna; çukur olduğu için görüntüleri büyütüp araçları daha yakın gösterir.","1. ayna; düz olduğu için görüntüleri küçültüp daha geniş bir alanı gösterir.","1. ayna; tümsek olduğu için araçları gerçek boyunda gösterir."],
["Ayna doğru, gerekçe yanlıştır: 2. aynada araçlar büyümemiş, küçülmüştür.","1. aynada yalnız kısa bir yol parçası görülür; düz ayna görüntüyü küçültmez.","Gerçek boyda gösteren 1. ayna düz aynadır; yaklaşan bisikletliyi ve arabayı göstermemiştir."],
"Köşede gerekli olan, yan sokağın uzun bir bölümünü görmektir. 2. aynada bisikletli, araba ve yayalar görülür; hepsi küçük görüntülerdir. Görüntüyü küçültüp görüş alanını genişleten ayna tümsek aynadır. 1. ayna düzdür ve gelenleri göstermemiştir.","P04","Öğrenci aynalarda nelerin göründüğünü yalnız görselden alır.")

CIZ["P05"]=tab(["Ayna","5 cm uzaktan","50 cm uzaktan","2 m uzaktan"],[["X","Düz, aynı boyda","Düz, aynı boyda","Düz, aynı boyda"],["Y","Düz, küçük","Düz, daha küçük","Düz, çok küçük"],["Z","Düz, büyük","Ters","Ters, küçük"]],(5.9,1.9),10,[.12,.28,.3,.3])
t("veri_yorumlama","tablolu","KG3","orta","Umut, üç aynaya aynı oyuncağı farklı uzaklıklardan tutuyor. Gördüğü görüntüleri tabloya yazıyor ama aynaların çeşidini not etmeyi unutuyor.\n\n**X, Y ve Z aynalarının çeşitleri hangi seçenekte verilmiştir?**",
["X: düz, Y: tümsek, Z: çukur","X: düz, Y: çukur, Z: tümsek","X: tümsek, Y: düz, Z: çukur","X: çukur, Y: tümsek, Z: düz"],
["Uzaklık değişince ters görüntü veren Z'dir; tümsek ayna her uzaklıkta düz görüntü verir.","X'te görüntü hep aynı boydadır; tümsek ayna görüntüyü her uzaklıkta küçültür.","Z'de görüntü büyür, sonra ters döner; düz aynada boy ve yön uzaklıkla değişmez."],
"Düz aynada görüntü her uzaklıkta düz ve cisimle aynı boydadır: X. Tümsek aynada görüntü her uzaklıkta düz ve küçüktür: Y. Görüntünün özellikleri uzaklığa göre değişiyorsa (yakında büyük ve düz, uzakta ters) ayna çukurdur: Z.","P05","Öğrenci görüntü özelliklerini yalnız tablodan okur.")

def p06(ax):
    x=[10,20,40,80]; ax.plot(x,[12]*4,"-o",color="k",label="K aynası"); ax.plot(x,[8,6,4,2.4],"--s",color="#777",label="L aynası"); ax.set_xticks(x); ax.set_ylim(0,16); ax.set_yticks(range(0,17,4))
    eksen(ax,"Kalemin aynaya uzaklığı (cm)","Görüntünün boyu (cm)"); ax.legend(fontsize=9.5,framealpha=1,loc="upper right",ncol=2)
CIZ["P06"]=(p06,(5.2,3))
t("onculu","öncüllü","KG3","zor","Boyu 12 cm olan bir kalem, K ve L aynalarının önünde dik tutulup aynalardan uzaklaştırılıyor. İki aynada da görüntü bütün ölçümlerde düzdür.\n\n**Grafiğe göre**\nI. K düz aynadır.\nII. L çukur aynadır.\nIII. Kalem uzaklaştıkça L'deki görüntü küçülür.\n**yargılarından hangilerine ulaşılır?**",
["Yalnız I","Yalnız II","I ve III","II ve III"],
["III'ü gözden kaçırır; L'nin çizgisi 8 cm'den 2,4 cm'ye inmektedir.","Küçük ve düz görüntüyü çukur aynaya bağlar; yakından küçük görüntü veren tümsek aynadır.","III doğrudur ama II yanlıştır; L her uzaklıkta küçük ve düz görüntü verdiği için tümsektir."],
"K'de görüntü her uzaklıkta 12 cm, yani kalemle aynı boydadır; K düz aynadır, I doğrudur. L'de görüntü her uzaklıkta kalemden küçük ve düzdür; L tümsek aynadır, II yanlıştır. L'de boy 8 cm'den 2,4 cm'ye indiği için III doğrudur.","P06","Öğrenci görüntü boylarını yalnız grafikten okur.",d=2)

def yaziciz(ax,x,y,s,sx,sy,h=.62,c="#b71c1c"):
    from matplotlib.textpath import TextPath; from matplotlib.transforms import Affine2D; from matplotlib.patches import PathPatch; from matplotlib.font_manager import FontProperties
    p=TextPath((0,0),s,size=1,prop=FontProperties(family="DejaVu Sans",weight="bold")); b=p.get_extents(); k=h/b.height
    ax.add_patch(PathPatch(Affine2D().translate(-(b.x0+b.x1)/2,-(b.y0+b.y1)/2).scale(k*sx,k*sy).translate(x,y).transform_path(p),fc=c,ec="none"))
def p07(ax):
    bos(ax,(0,12.4),(-1.15,1))
    for i,(a,b) in enumerate(((1,1),(1,-1),(-1,1),(-1,-1))):
        x=1.6+i*3.07; ax.add_patch(Rectangle((x-1.4,-.55),2.8,1.2,fc="w",ec="#444",lw=1.5)); yaziciz(ax,x,.05,"FEN 6",a,b,.52); yz(ax,x,-.9,str(i+1),12,weight="bold")
CIZ["P07"]=(p07,(6,1.35))
t("varsayim","görselli","KG16","orta","Okul servisinin önüne \"FEN 6\" yazılı bir levha asılacak. Yazı, öndeki aracın sürücüsü düz olan dikiz aynasına baktığında kolayca okunmalıdır.\n\n**Levhadaki yazı hangi biçimde hazırlanmalıdır?**",
["1","2","3","4"],
["Düz yazı aynada sağı solu yer değiştirmiş görünür; sürücü onu ters okur.","Yazı baş aşağı çevrilmiştir; düz ayna üst ile altı değiştirmediği için aynada da baş aşağı kalır.","Yazı hem sağ-sol hem üst-alt çevrilmiştir; aynada sağ-sol düzelir ama yazı baş aşağı kalır."],
"Düz aynada görüntü düz durur ama sağı ile solu yer değiştirir. Aynada doğru okunması için yazının levhada sağ-sol yönünde ters yazılması gerekir. Baş aşağı olmadan yalnız sağı solu değişmiş yazı 3. levhadadır. Ambulans yazısı da bu yüzden ters yazılır.","P07","Öğrenci yazıların nasıl çevrildiğini yalnız görselden karşılaştırır.",d=2)

def saat(ax,x,y,r,s,dk,ayn=False):
    ax.add_patch(Circle((x,y),r,fc="#fffdf5",ec="#333",lw=2.5))
    for i in range(12): u=yon(90-30*i); a=.8 if i%3==0 else .88; ax.plot([x+r*a*u[0],x+r*.95*u[0]],[y+r*a*u[1],y+r*.95*u[1]],color="k",lw=2.4 if i%3==0 else 1.2)
    k=-1 if ayn else 1; A=90-k*(30*(s+dk/60)); B=90-k*6*dk
    for a,l,w in ((A,.5,5),(B,.78,2.8)): u=yon(a); ax.plot([x,x+r*l*u[0]],[y,y+r*l*u[1]],color="k",lw=w,solid_capstyle="round")
    ax.add_patch(Circle((x,y),r*.05,fc="k"))
CIZ["P08"]=(lambda ax:(bos(ax,(-1.5,1.5),(-1.2,1.2)),ax.add_patch(Rectangle((-1.2,-1.12),2.4,2.24,fc="#eef4f7",ec="#666",lw=2.5)),saat(ax,0,0,.98,2,35,True)),(2.8,2.6))
t("cikarim","görselli","KG16","zor","Berberde koltuğunda oturan Selim, arkasındaki duvar saatini önündeki düz aynada görüyor. Saatte rakam yok, yalnız çizgiler var. Aynadaki görüntü yandaki gibidir.\n\n**Duvardaki saat gerçekte kaçı göstermektedir?**",
["2.35","3.35","8.25","9.25"],
["Yelkovanı doğru çevirir ama akrebi 3'ün üstünde sanır; akrep gerçekte 2 ile 3 arasındadır.","Akrebin aynadaki yerini doğru okumaz; ayrıca sağ ile solun yer değiştirdiğini hesaba katmaz.","Aynadaki görüntüyü olduğu gibi okur; düz aynada sağ ile sol yer değiştirir."],
"Aynada akrep 9 ile 10 arasında, yelkovan 5'in üzerinde görünür. Düz ayna sağ ile solu değiştirdiği için gerçek saatte akrep 2 ile 3 arasında, yelkovan 7'nin üzerindedir. Yelkovan 7'deyken 35 dakika geçmiştir; saat 2.35'tir.","P08","Öğrenci akrep ve yelkovanın yerini yalnız görselden okur.",d=0)

GEM["P09"]=("""One close-up panel: an open mouth of a patient (only lips and lower teeth, clean and simple like a textbook picture) and a small round dental mirror on a thin metal handle held very close behind one back tooth. In the little mirror that tooth is seen upright and clearly much larger than the real tooth standing next to it, with a tiny dark spot of decay visible only in the enlarged reflection. A gloved hand holds the handle. No blood, no text, no other instruments.""",[])
t("neden_sonuc","görselli","KG12","kolay","Diş hekimi, arka dişi incelemek için küçük yuvarlak aynasını dişin hemen yanına tutuyor. Hastasına aynada gördüklerini göstererek çürüğü anlatıyor.\n\n**Hekimin kullandığı aynanın çeşidi ve bunu gösteren kanıt hangisidir?**",
["Çukur ayna; yakındaki dişin görüntüsü gerçeğinden büyüktür.","Tümsek ayna; yakındaki dişin görüntüsü gerçeğinden küçüktür.","Düz ayna; dişin görüntüsü gerçeğiyle aynı boydadır.","Tümsek ayna; bütün dişler aynı anda aynaya sığmıştır."],
["Aynadaki diş, yanındaki gerçek dişten küçük değil belirgin biçimde büyüktür.","Aynadaki görüntü gerçek dişle aynı boyda değildir, büyütülmüştür.","Aynada yalnız tek bir diş görülür; geniş alan gösteren bir görüntü yoktur."],
"Aynadaki diş, yanındaki gerçek dişten büyük görünür ve küçük çürük seçilir. Yakınındaki cismi büyütebilen tek ayna çeşidi çukur aynadır. Tümsek ayna dişi küçültür, düz ayna aynı boyda gösterirdi.","P09","Öğrenci aynadaki dişin boyunu gerçek dişle yalnız görselden karşılaştırır.")

def p10(ax):
    bos(ax,(-6.6,6.6),(-1.3,3)); kareli(ax,-6,6,0,2); ax.plot([0,0],[-.1,2.4],color="#1565c0",lw=5); yz(ax,0,2.75,"düz ayna",10.5)
    def in_(x,c): ax.add_patch(Circle((x,1.35),.22,fc=c,ec="k")); ax.plot([x,x],[1.13,.5],color="k",lw=2); ax.plot([x-.25,x,x+.25],[0,.5,0],color="k",lw=2); ax.plot([x-.28,x+.28],[.9,.9],color="k",lw=2)
    in_(-4,"#ffcc80"); yz(ax,-4,-.5,"Ada",10.5)
    for i,x in enumerate((1,2,4,5)): ax.add_patch(Circle((x,0),.13,fc="k")); yz(ax,x,-.5,str(i+1),11.5,weight="bold")
    yz(ax,-6+.5,-1.05,"1 kare = 50 cm",9.5,ha="left")
CIZ["P10"]=(p10,(5.8,2.1))
t("cikarim","görselli","KG16","kolay","Dans salonunda Ada, boydan boya düz aynaya bakıyor. Eğitmen, salonun yandan görünüşünü kareli kâğıda çizip Ada'nın aynadaki görüntüsünün aynanın ne kadar arkasında göründüğünü soruyor.\n\n**Ada'nın görüntüsü hangi numaralı noktada görünür?**",
["1","2","3","4"],
["Görüntünün aynanın hemen arkasında oluştuğunu sanır; görüntü uzaklığı cismin uzaklığına bağlıdır.","Uzaklığın yarıya indiğini düşünür; düz aynada iki uzaklık eşittir.","Bir kare fazla sayar; Ada aynadan 5 değil 4 kare uzaktadır."],
"Düz aynada görüntünün aynaya uzaklığı, cismin aynaya uzaklığına eşittir. Ada aynadan 4 kare (200 cm) uzaktadır. Aynanın öteki yanında 4 kare sayılınca 3 numaralı noktaya gelinir; görüntü burada görünür.","P10","Öğrenci Ada'nın uzaklığını ve noktaları yalnız kareli çizimden sayar.",d=2)

def p11(ax):
    a=["Düz","Tümsek","Çukur"]; v=[4,11,2]; ax.bar(a,v,color=["#90a4ae"]*3,ec="k",width=.5); [yz(ax,i,q+.6,str(q),10) for i,q in enumerate(v)]; ax.set_ylim(0,13); eksen(ax,"Ayna çeşidi","Görülen raf sayısı",False)
CIZ["P11"]=(p11,(4.4,2.7))
t("deney_tasarimi","grafikli","KG11","orta","Market sahibi Nuri Bey, aynı büyüklükte üç aynayı sırayla aynı yere asıyor. Her seferinde kasadaki aynı sandalyede oturup aynadan kaç rafı görebildiğini sayıyor.\n\n**Nuri Bey'in grafiği hangi araştırma sorusuna cevap verir?**",
["Aynanın çeşidi, görülebilen alanın genişliğini etkiler mi?","Aynanın büyüklüğü, görülebilen alanın genişliğini etkiler mi?","Aynaya bakılan yer, görülebilen alanın genişliğini etkiler mi?","Aynanın çeşidi, marketteki rafların sayısını etkiler mi?"],
["Üç ayna da aynı büyüklüktedir; büyüklüğün etkisi bu denemeyle sınanamaz.","Nuri Bey hep aynı sandalyede oturmuştur; bakılan yer sabit tutulmuştur.","Marketteki raf sayısı değişmez; değişen, aynadan görülebilen raf sayısıdır."],
"Araştırma sorusu, değiştirilen ile ölçülen değişkeni birbirine bağlar. Grafikte yatay eksende ayna çeşidi (değiştirilen), dikey eksende görülen raf sayısı (ölçülen) vardır. Büyüklük, asılan yer ve bakılan yer aynı tutulmuştur.","P11","Öğrenci değiştirilen ve ölçülen değişkeni yalnız grafiğin eksenlerinden okur.")

def p12(ax):
    x=[0,2,4,6,8]; 
    for y,s,c,a in (([24,38,50,58,63],"-o","k","K"),([24,27,30,32,33],"--s","#666","L"),([24,24.5,25,25.4,25.7],":^","#111","M")): ax.plot(x,y,s,color=c); yz(ax,8.4,y[-1]+(.0 if a!="M" else -1.2),a,12,weight="bold")
    ax.set_xticks(x); ax.set_xlim(0,9); ax.set_ylim(20,70); eksen(ax,"Süre (dakika)","Sıcaklık (°C)")
CIZ["P12"]=(p12,(5.2,3))
t("veri_yorumlama","grafikli","KG15","zor","Aynı büyüklükte bir düz, bir çukur, bir tümsek ayna öğle güneşine tutuluyor. Her aynanın yansıttığı ışığın önüne aynı uzaklıkta özdeş birer termometre konuyor. Çukur aynanın termometresi, ışınların toplandığı yere denk geliyor.\n\n**Grafikteki K, L ve M çizgileri sırasıyla hangi aynalara aittir?**",
["Çukur - düz - tümsek","Çukur - tümsek - düz","Tümsek - düz - çukur","Düz - çukur - tümsek"],
["Tümsek ayna ışınları dağıtır, termometreye az ışık düşer; ortadaki çizgi ona ait olamaz.","En çok ısınma ışığın toplandığı yerde olur; tümsek ayna ışığı toplamaz, dağıtır.","Düz ayna ışınları paralel yansıtır; ışığı toplayan çukur ayna kadar ısıtamaz."],
"Termometreye ne kadar çok ışık düşerse sıcaklık o kadar artar. Çukur ayna ışığı toplar, en çok ısınan K ona aittir. Düz ayna paralel yansıtır, orta düzeyde ısıtır: L. Tümsek ayna ışığı dağıttığı için en az ısınan M'dir.","P12","Öğrenci sıcaklık artışlarını yalnız grafikten karşılaştırır.")

GEM["P13"]=("""One panel: a funhouse at a fair. A boy in a striped T-shirt and shorts, seen from behind on the left, stands close to a tall wavy full-length mirror on the right. In the mirror his reflection is upright; its upper half (head, neck and chest) is strongly stretched tall and enlarged, while its lower half (hips and legs) is squashed very short and small. The boy himself has normal proportions. The mirror's frame is a plain rectangle seen from the front, its side profile is not visible. No text, no other people.""",[])
t("cikarim","görselli","KG15","zor","Lunaparktaki kahkaha aynası, farklı biçimde bükülmüş iki bölümden oluşuyor. Rüzgâr aynaya yakın duruyor ve görüntüsüne gülüyor. Görüntüsünün tamamı düz, yani baş yukarıdadır.\n\n**Kahkaha aynasının bölümleri için hangisi söylenebilir?**",
["Üst bölümü çukur, alt bölümü tümsek ayna gibidir.","Üst bölümü tümsek, alt bölümü çukur ayna gibidir.","Üst bölümü çukur, alt bölümü düz ayna gibidir.","Üst bölümü düz, alt bölümü tümsek ayna gibidir."],
["Tümsek ayna küçültür; görüntünün üst yarısı ise büyümüş ve uzamıştır.","Düz ayna aynı boyda gösterir; bacaklar gerçekte olduğundan kısa görünmektedir.","Baş ve gövde gerçekte olduğundan uzundur; düz ayna böyle bir büyütme yapmaz."],
"Görüntünün üst yarısı büyümüş, alt yarısı küçülmüştür. Yakındaki cismi büyüten ayna çukur, küçülten ayna tümsektir. Bu yüzden baş ve gövdenin göründüğü üst bölüm çukur, bacakların göründüğü alt bölüm tümsek ayna gibi bükülmüştür.","P13","Öğrenci görüntünün hangi bölümünün büyüyüp küçüldüğünü yalnız görselden alır.")

def p14(ax):
    bos(ax,(-.6,10.6),(-2.3,1.75))
    for i,(a,tr) in enumerate((("1. far","cukur"),("2. far","tumsek"))):
        x=.4+i*5.6; P=yay(0,0,tr,1.2,2.6); P[:,0]=x-P[:,0]; ax.plot(P[:,0],P[:,1],color="#222",lw=3)
        for q in P[::4]: ax.plot([q[0]-.03,q[0]-.16],[q[1],q[1]-.1],color="#777",lw=.8)
        F=np.array([x+1.3,0.]); ax.add_patch(Circle(F,.13,fc="#ffd54f",ec="k",zorder=5))
        for v in (-.8,-.4,.4,.8):
            d=np.array([x,v*(1.0)])-F; d=d/np.hypot(*d); h=carp(P,F,d)
            if h is None: continue
            isin(ax,F,h[0],KI,1.4,.55); r=h[1]; L=3.6/max(r[0],.3); L=min(L,3.9); 
            if abs(h[0][1]+r[1]*L)> 1.65: L=(1.65-abs(h[0][1]))/abs(r[1])
            isin(ax,h[0],h[0]+r*L,MA,1.5,.7)
        yz(ax,x+1.5,-2.05,a,11.5,weight="bold")
CIZ["P14"]=(p14,(6,2.4))
t("karar","uzun şıklı","KG8","orta","Mühendisler yeni bir bisiklet farı tasarlıyor. Sarı nokta ampuldür. Ampulün arkasına iki farklı ayna koyup ışığın önden nasıl çıktığını çiziyorlar. Farın gece uzağı aydınlatması isteniyor.\n\n**Hangi tasarım seçilmelidir ve bunun nedeni nedir?**",
["1. far; çukur ayna ışığı birbirine yakın yönde, dağıtmadan ileri gönderir.","2. far; çukur ayna ışığı farklı yönlere dağıtıp yolun kenarlarını aydınlatır.","1. far; tümsek ayna ışığı birbirine yakın yönde, dağıtmadan ileri gönderir.","2. far; tümsek ayna ışığı tek bir noktada toplayıp uzağa kadar gönderir."],
["2. farda ayna dışa doğru bombelidir, çukur değildir; dağılan ışık uzağı aydınlatmaz.","Far doğru seçilmiştir ama aynanın adı yanlıştır; ampule bakan yüzü içe çukurdur.","2. farda ışınlar toplanmaz, birbirinden uzaklaşır; ışık uzakta çok zayıflar."],
"Uzağı aydınlatmak için ışığın dağılmadan ileri gitmesi gerekir. 1. farda yansıyan ışınlar neredeyse paraleldir ve aynanın ampule bakan yüzü çukurdur. 2. farda ayna tümsektir, ışınlar birbirinden uzaklaşır ve ışık uzağa ulaşmadan yayılır.","P14","Öğrenci ışığın farlardan nasıl çıktığını yalnız çizimden görür.")

GEM["P15"]=("""Two panels side by side in a sunny field, same sun high at the upper left in both panels, same small black kettle hanging from a thin stand, same distance. LEFT panel: a large shiny metal dish, like a satellite dish, whose hollow inner side faces the sun and the kettle; the kettle hangs in front of the hollow. Steam rises from the kettle. RIGHT panel: the same metal dish turned over so that its bulging outer side faces the sun and the kettle; no steam, the kettle looks cold with a few dew drops. No people, no thermometers, no light beams, no text.""",["1. düzenek","2. düzenek"])
t("gozlem_yorumlama","görselli","KG2","kolay","Yayla gezisinde Toprak ile dedesi, parlak bir metal çanakla çay suyu kaynatmaya çalışıyor. Çanağın duruşunu bir kez değiştirip iki düzeneği yarım saat gözlüyorlar.\n\n**Gözlemden hangi sonuç çıkarılır?**",
["Çanağın iç yüzü ışığı toplayıp suyu ısıtmıştır.","Çanağın dış yüzü ışığı toplayıp suyu ısıtmıştır.","Çanağın iki yüzü ışığı aynı biçimde yansıtmıştır.","Çanak ışığı yansıtmadan suyu ısıtmıştır."],
["2. düzenekte dış yüz çaydanlığa bakmaktadır ve buhar yoktur; dış yüz ışığı dağıtır.","Yüzler aynı biçimde yansıtsaydı iki çaydanlık da kaynardı; yalnız biri kaynamıştır.","Çanak parlaktır ve ışığı yansıtır; çanağın yönü değişince sonucun değişmesi bunu gösterir."],
"Değişen yalnız çanağın Güneş'e bakan yüzüdür. İç yüz döndüğünde çaydanlıktan buhar çıkmıştır; çukur olan iç yüz ışığı çaydanlığın bulunduğu bölgede toplar. Dışa bombeli yüz tümsek ayna gibi ışığı dağıttığı için su ısınmamıştır.","P15","Öğrenci çanağın hangi yüzünün kullanıldığını ve sonucu yalnız görselden alır.")

GEM["P16"]=("""Three panels in a row, each showing the same round hollow (concave) shaving mirror on a stand, seen from the front, with only the reflection of one lit candle visible inside it (the real candle is not shown at all). LEFT panel: the candle's reflection is upside down and very small. MIDDLE panel: the reflection is upright and very large, filling the mirror. RIGHT panel: the reflection is upside down and large, about half of the mirror's height. Same candle, same mirror. No text, no arrows, no ruler.""",["1","2","3"])
t("surec_siralama","görselli","KG17","zor","Işık atölyesinde bir mum, çukur aynanın hemen önünden başlanarak yavaş yavaş uzaklaştırılıyor. Üç farklı anda aynadaki görüntü fotoğraflanıyor, ama fotoğraflar karışıyor. Mum uzaklaştıkça önce ters ve büyük, sonra ters ve küçük görüntü oluştuğu biliniyor.\n\n**Fotoğrafların en yakından en uzağa doğru sırası nedir?**",
["1 - 3 - 2","2 - 1 - 3","2 - 3 - 1","3 - 2 - 1"],
["Sırayı ters kurar; en küçük ve ters görüntü mum en uzaktayken oluşur.","İlk fotoğraf doğrudur ama ters görüntülerden küçüğünü büyüğünden önce sayar.","Düz görüntüyü ortaya koyar; düz ve büyük görüntü mum aynaya çok yakınken oluşur."],
"Çukur aynaya çok yakın cismin görüntüsü düz ve büyüktür: 2. Mum uzaklaşınca görüntü ters döner; önce büyük ve ters (3), daha uzakta küçük ve ters (1) olur. Sıra 2 - 3 - 1'dir. Görüntünün özelliği uzaklıkla değişmektedir.","P16","Öğrenci görüntülerin yönünü ve boyunu yalnız fotoğraflardan alır.",d=2)

def p17(ax):
    bos(ax,(0,12),(0,6)); ax.set_aspect("auto")
    def kutu(x,y,w,h,s,fc="#f5f5f5",fs=9.5,**k): ax.add_patch(Rectangle((x-w/2,y-h/2),w,h,fc=fc,ec="#444")); yz(ax,x,y,s,fs,**k)
    kutu(6,5.2,8,1.2,"Görüntü her uzaklıkta cisimle aynı boyda mı?"); kutu(3,2.9,2.2,1,"K","#e3e8ee",12,weight="bold"); kutu(8.3,2.9,7,1.2,"Görüntü her uzaklıkta düz mü?")
    kutu(6.4,.7,2.2,1,"L","#e3e8ee",12,weight="bold"); kutu(10.4,.7,2.2,1,"M","#e3e8ee",12,weight="bold")
    for a,b,s,x in (((4.4,4.6),(3,3.4),"Evet",3.0),((7.4,4.6),(8.3,3.5),"Hayır",8.7),((7.3,2.3),(6.4,1.2),"Evet",6.1),((9.4,2.3),(10.4,1.2),"Hayır",10.7)): ok(ax,a,b); yz(ax,x,(a[1]+b[1])/2+.05,s,10)
CIZ["P17"]=(p17,(5.8,2.9))
t("dallanmis_agac","görselli","KG8","orta","Optik mağazasında çalışan İnci, üç aynayı tanımak için bir karar ağacı hazırlıyor. Her aynaya farklı uzaklıklardan bakıp sorulara cevap verecek.\n\n**K, L ve M yerlerine hangi aynalar yazılmalıdır?**",
["K: düz, L: tümsek, M: çukur","K: düz, L: çukur, M: tümsek","K: tümsek, L: düz, M: çukur","K: çukur, L: tümsek, M: düz"],
["Her uzaklıkta düz görüntü veren tümsek aynadır; çukur aynada görüntü uzakta ters dönebilir.","Tümsek ayna görüntüyü küçültür; ilk soruya \"evet\" cevabını yalnız düz ayna verir.","Çukur aynada görüntünün boyu uzaklıkla değişir; ilk soruya \"evet\" denemez."],
"İlk soruda görüntüsü her zaman cisimle aynı boyda olan ayna ayrılır; bu düz aynadır (K). Kalanlardan tümsek aynada görüntü her uzaklıkta düzdür (L). Çukur aynada görüntü yakında düz, uzakta ters olabilir; ikinci soruya \"hayır\" denir (M).","P17","Öğrenci soruları ve yolları yalnız şemadan okur.")

def p18(ax):
    bos(ax,(-4,4),(-1.6,1.6)); P=yay(-.4,0,"cukur",1.35,1.9); 
    q=np.linspace(-1.3,1.3,60); s=1.9-np.sqrt(1.9**2-q*q); ax.plot(-s+.25,q,color="#546e7a",lw=6)
    for x,a,sg in ((-2.6,"Arya",1),(2.6,"Bulut",-1)):
        ax.add_patch(Circle((x,.1),.42,fc="#ffcc80",ec="k")); ax.add_patch(Circle((x+.2*sg,.2),.055,fc="k")); ax.plot([x+.42*sg,x+.55*sg,x+.4*sg],[.12,.02,-.04],color="k",lw=1.2); yz(ax,x,-.75,a,11)
        ok(ax,(x+.75*sg,.1),(x+(1.55 if sg>0 else 1.75)*sg,.1))
CIZ["P18"]=(p18,(4.8,2))
t("karsilastirma","görselli","KG12","kolay","Heykeltıraş, iki yüzü de ayna gibi parlayan bükülmüş bir çelik levha yapıyor. Arya ile Bulut levhaya karşılıklı yönlerden, yakından bakıyor. Çizimde levha yandan gösterilmiştir.\n\n**Çocuklar yüzlerini levhada nasıl görür?**",
["Arya büyük, Bulut küçük görür.","Arya küçük, Bulut büyük görür.","İkisi de gerçek boyunda görür.","İkisi de küçük görür."],
["Levhanın hangi yüzünün çukur olduğunu ters değerlendirir; çukur yüz Arya'ya bakmaktadır.","Gerçek boyda görüntü düz aynada oluşur; levha ise bükülmüştür.","Arya'ya bakan yüz çukurdur; yakındaki yüzü küçültmez, büyütür."],
"Levhanın Arya'ya bakan yüzü içe doğru çukurdur; çukur ayna yakındaki yüzü büyütür. Bulut'a bakan yüz dışa doğru bombelidir; tümsek ayna yüzü her zaman küçültür. Aynı levha iki yönden bakana farklı ayna gibi davranır.","P18","Öğrenci levhanın hangi yana doğru bombeli olduğunu yalnız çizimden görür.")

GEM["P20"]=("""Two panels side by side, same kitchen, same girl with two braids and a green dress standing at the same distance. LEFT panel: a big round-bellied shiny steel teapot on the counter; on its bulging side the girl's reflection is upright, tiny and slightly curved, and the whole kitchen with window and table is squeezed around her. RIGHT panel: a tall flat mirror on the wall; the girl's reflection is upright, life-size and undistorted, with only a small part of the kitchen. The girl is partly visible from behind in both panels. No text.""",["1. yüzey: çaydanlık","2. yüzey: boy aynası"])
t("gozlem_yorumlama","görselli","KG2","kolay","Zeynep Sare, mutfakta parlak çaydanlığın yan yüzünde ve boy aynasında kendine bakıyor. İki görüntü arasındaki benzerlik ve farkı ailesine anlatacak.\n\n**Zeynep Sare'nin hangi cümlesi gözlemine uygundur?**",
["İki görüntü de düzdür; çaydanlıktaki daha küçüktür.","İki görüntü de aynı boydadır; çaydanlıktaki terstir.","İki görüntü de düzdür; çaydanlıktaki daha büyüktür.","İki görüntü de küçüktür; boy aynasındaki terstir."],
["Çaydanlıkta kızın başı yukarıdadır, görüntü ters değildir; boyu da belirgin biçimde küçüktür.","Çaydanlığın bombeli yüzü tümsek ayna gibidir; görüntüyü büyütmez, küçültür.","Boy aynasında görüntü gerçek boydadır ve baş yukarıdadır; ters değildir."],
"Çaydanlığın karnı dışa doğru bombelidir, tümsek ayna gibi davranır; görüntü düz ve küçüktür, mutfağın geniş bir bölümü sığar. Boy aynası düzdür; görüntü düz ve gerçek boydadır. İkisinde de baş yukarıdadır, fark görüntünün boyundadır.","P20","Öğrenci görüntülerin boyunu ve yönünü yalnız görselden alır.")

GEM["P21"]=("""Two panels side by side: the view of a car driver looking at the side mirror on the driver's door; same car door, same road, same moment, same mirror size. LEFT panel: in the mirror one yellow motorbike is seen large, filling half of the mirror, and nothing else of the road. RIGHT panel: in the mirror the same yellow motorbike is seen small, and next to it a second lane with a white van and a road verge with trees are also visible. No text on the mirrors, no letters, no numbers, no licence plates readable.""",["1. ayna","2. ayna"])
t("neden_sonuc","uzun şıklı","KG17","zor","Otomobil fabrikası, yan ayna olarak iki aynayı aynı anda, aynı yol üzerinde deniyor. Motosiklet iki denemede de arabaya aynı uzaklıktadır. Aynalardan birinin üzerine \"Aynadaki araçlar göründüğünden daha yakındır.\" uyarısı yazılacak.\n\n**Uyarı hangi aynaya, hangi nedenle yazılmalıdır?**",
["2. aynaya; tümsek ayna motosikleti küçülttüğü için sürücü onu uzakta sanabilir.","1. aynaya; düz ayna motosikleti büyüttüğü için sürücü onu yakında sanabilir.","2. aynaya; çukur ayna motosikleti küçülttüğü için sürücü onu yakında sanabilir.","1. aynaya; tümsek ayna motosikleti büyüttüğü için sürücü onu uzakta sanabilir."],
["1. ayna motosikleti gerçek boyunda gösterir, büyütmez; yanıltıcı bir küçülme yoktur.","Geniş alanı küçülterek gösteren ayna çukur değil tümsektir; küçük görünen araç yakın değil uzak sanılır.","1. aynada geniş alan görülmez; ayrıca tümsek ayna cisimleri büyütmez, küçültür."],
"2. aynada motosiklet küçüktür ama yandaki şerit de görülür; bu, tümsek aynanın özelliğidir. Küçük görünen araç olduğundan uzaktaymış gibi algılanır, sürücü erken şerit değiştirebilir. Uyarı bu yanılmayı önlemek için tümsek aynaya yazılır.","P21","Öğrenci motosikletin hangi aynada küçük göründüğünü yalnız görselden alır.")

CIZ["P22"]=tab(["No","Kullanıldığı yer","Ayna","Seçilme nedeni"],[["1","Kuaför salonu duvarı","Düz","Gerçek boyda gösterir"],["2","Tıraş aynası","Çukur","Yakındaki yüzü büyütür"],["3","Otopark dönüşü","Çukur","Geniş alanı gösterir"],["4","El feneri","Çukur","Işığı ileri yöneltir"]],(5.9,2.2),10,[.09,.35,.17,.39])
t("hata_bulma","tablolu","KG4","kolay","Ayna fabrikasının tanıtım kitapçığını hazırlayan Elçin, dört ürünü bir tabloda topluyor. Baskıdan önce bir satırdaki ayna çeşidinin yanlış yazıldığı anlaşılıyor.\n\n**Kitapçıkta hangi satır düzeltilmelidir?**",
["1","2","3","4"],
["Kuaförde kişinin kendini gerçek boyda görmesi istenir; düz ayna doğru seçimdir.","Tıraş aynası yakındaki yüzü büyütmelidir; çukur ayna bunu sağlar, satır doğrudur.","El fenerinde ampulün arkasındaki çukur ayna ışığı ileri yöneltir; satır doğrudur."],
"Geniş bir alanı küçülterek gösteren ayna tümsek aynadır. 3. satırda neden \"geniş alanı gösterir\" yazılmış ama ayna çeşidi çukur denmiştir; burası \"tümsek\" olmalıdır. Öteki satırlarda ayna çeşidi ile seçilme nedeni uyumludur.","P22","Öğrenci ayna ile gerekçe uyumunu yalnız tablodan denetler.",d=2)

def p23(ax):
    bos(ax,(-.2,7.2),(-2.7,2.7)); x=5.6
    A=np.array([[x,.25],[x,2.4]]); ax.plot(A[:,0],A[:,1],color="k",lw=0)
    for v in (.6,1.2,1.8): isin(ax,(1.6,v+.12),(x,v+.12),KI,1.4,.35); 
    P=yay(x,-1.3,"cukur",1.05,3.0)
    for v in (-.65,-.25,.25,.65):
        H0,r,_=carp(P,np.array([-3,-1.3+v]),np.array([1.,0])); isin(ax,(1.6,-1.3+v),H0,KI,1.4,.25); isin(ax,H0,H0+r*2.6,MA,1.5,.8)
    for v in (.6,1.2,1.8): isin(ax,(x,v+.12),(2.6,v-.02),MA,1.4,.55)
    ax.add_patch(Rectangle((x-.35,-2.5),1.5,5,fc="#455a64",ec="k",zorder=6)); yz(ax,x+.4,0,"?",20,color="w",weight="bold",zorder=7)
    yz(ax,.7,1.3,"üst\nbölüm",10); yz(ax,.7,-1.3,"alt\nbölüm",10)
CIZ["P23"]=(p23,(4.2,3))
t("cikarim","görselli","KG6","zor","Robot yarışmasında perdenin arkasına, üst ve alt bölümü farklı olan bir ayna gizleniyor. Robot aynaya paralel kırmızı ışınlar gönderiyor ve perdeden çıkan mavi ışınları kaydediyor.\n\n**Perdenin arkasındaki aynanın bölümleri nasıldır?**",
["Üst bölüm düz, alt bölüm çukur","Üst bölüm düz, alt bölüm tümsek","Üst bölüm çukur, alt bölüm düz","Üst bölüm tümsek, alt bölüm çukur"],
["Alttaki mavi ışınlar birbirine yaklaşmaktadır; tümsek ayna onları birbirinden uzaklaştırırdı.","Bölümleri ters eşler; paralel kalan ışınlar üstte, bir araya gelen ışınlar alttadır.","Üstte mavi ışınlar birbirine paraleldir; tümsek ayna olsaydı ışınlar açılarak giderdi."],
"Paralel gelen ışınları paralel yansıtan ayna düzdür; üst bölümden çıkan mavi ışınlar paraleldir. Alt bölümden çıkan ışınlar birbirine yaklaşıp bir bölgede toplanır; bu, çukur aynanın özelliğidir. Tümsek ayna olsaydı ışınlar birbirinden uzaklaşırdı.","P23","Öğrenci yansıyan ışınların durumunu yalnız çizimden okur.")
# ---- 26-50
CIZ["P26"]=tab(["Model","Yansıtıcı yüz","Çapı","Fiyatı"],[["K","Düz","60 cm","500 TL"],["L","Dışa bombeli","60 cm","850 TL"],["M","Dışa bombeli","40 cm","600 TL"],["N","İçe çukur","60 cm","700 TL"]],(5.2,2.1))
t("karar","tablolu","KG8","orta","Site yönetimi, otopark çıkışına görüş alanını genişleten bir ayna alacak. Aynanın çapı en az 50 cm olmalı, fiyatı 900 TL'yi geçmemeli. Satıcı dört modelin bilgilerini gönderiyor.\n\n**Yönetim hangi modeli almalıdır?**",
["K","L","M","N"],
["K ucuz ve büyüktür ama düz aynadır; görüş alanını tümsek ayna kadar genişletmez.","M tümsektir ama çapı 40 cm'dir; en az 50 cm olması istenmiştir.","N'nin çapı ve fiyatı uygundur ama çukur aynadır; uzaktaki araçları ters gösterebilir."],
"Görüş alanını genişleten ayna, yüzü dışa bombeli olan tümsek aynadır; L ve M bu koşulu sağlar. Çapı en az 50 cm olan yalnız L'dir. L'nin fiyatı 850 TL'dir ve sınırı aşmaz; üç koşulu birlikte yalnız L sağlar.","P26","Öğrenci modellerin yüzey şeklini ve ölçülerini yalnız tablodan okur.",d=1)

def p28(ax):
    x=np.array([0,10,20,30,40])
    for y,s,a,c in ((np.minimum(2*x,60),"-","K","k"),(x,"--","L","k"),(x/2,"-.","M","k"),(x*0+30,":","N","k")):
        if a=="K": ax.plot([0,30],[0,60],s,color=c,lw=1.8); yz(ax,31.5,57,a,12,weight="bold")
        else: ax.plot(x,y,s,color=c,lw=1.8); yz(ax,41.6,y[-1],a,12,weight="bold")
    ax.set_xticks(x); ax.set_yticks(range(0,61,10)); ax.set_xlim(0,44); ax.set_ylim(0,62); eksen(ax,"Cismin aynaya uzaklığı (cm)","Görüntünün aynaya\nuzaklığı (cm)")
CIZ["P28"]=(p28,(4.8,3.2))
t("veri_yorumlama","grafikli","KG7","orta","Simge, saydam ve düz bir cam levhayı ayna gibi kullanıp bir silginin görüntüsünün nerede oluştuğunu buluyor. Silgiyi dört farklı uzaklığa koyup ölçüm yapıyor. Arkadaşları onun grafiğini başka çizgilerle karıştırıyor.\n\n**Düz aynadaki görüntüye ait ölçümler hangi çizgidedir?**",
["K","L","M","N"],
["K'de görüntü, cismin iki katı uzakta oluşur; 10 cm'ye 20 cm karşılık gelir.","M'de görüntü yarı uzaklıktadır; 20 cm'ye 10 cm karşılık gelir, iki uzaklık eşit değildir.","N'de cisim uzaklaşsa da görüntü hep 30 cm'dedir; düz aynada görüntü de uzaklaşır."],
"Düz aynada görüntünün aynaya uzaklığı, cismin aynaya uzaklığına eşittir. Grafikte 10'a 10, 20'ye 20, 40'a 40 karşılık gelen çizgi L'dir. Öteki çizgilerde iki uzaklık en az bir ölçümde birbirinden farklıdır.","P28","Öğrenci uzaklık çiftlerini yalnız grafikten okur.",d=1)

GEM["P29"]=("""One panel: a hand-held torch (flashlight) taken apart on a grey cloth, seen from the side as an exploded view along one horizontal line, from left to right: two batteries, the tube-shaped plastic body, a small glass bulb, a shiny silver bowl-shaped reflector whose hollow side opens to the right with a small hole in its centre where the bulb fits, and a flat transparent round cover glass. The shiny inner side of the bowl is clearly visible. No hands, no text, no arrows.""",[])
t("cikarim","görselli","KG12","kolay","El fenerini merakla söken Tuna, pillerin ve ampulün yanında gümüş renkli, parlak bir parça buluyor. Bu parçayı çıkarıp feneri yaktığında ışığın çok daha zayıf bir leke oluşturduğunu görüyor.\n\n**Gümüş renkli parça hangi aynadır ve ne işe yarar?**",
["Çukur aynadır, ampulün ışığını öne doğru yöneltir.","Tümsek aynadır, ampulün ışığını öne doğru yöneltir.","Çukur aynadır, ampulün daha az pil harcamasını sağlar.","Düz aynadır, ampulün ışığını her yöne eşit dağıtır."],
["Parçanın parlak iç yüzü kâse gibi oyuktur; dışa bombeli olan tümsek ayna ışığı dağıtır.","Ayna, pilin harcadığı enerjiyi değiştirmez; yalnız çıkan ışığın yönünü değiştirir.","Parça düz değil kâse biçimindedir; ayrıca ışığı dağıtmaz, öne toplar."],
"Parçanın parlak yüzü kâsenin iç yüzüdür, yani içe doğru çukurdur. Çukur ayna, ampulden yana ve arkaya giden ışığı da öne yöneltir; bu yüzden parça varken leke parlak olur. Parça çıkarılınca ışık her yana yayılır ve leke zayıflar.","P29","Öğrenci parçanın yüzey şeklini yalnız görselden alır.")

GEM["P30"]=("""Two panels side by side, each a table seen from the front with the same row of twelve small coloured toy animals in front of a mirror, and the same child sitting on the same stool, seen from behind. LEFT panel: the mirror is flat and very small, about the size of a playing card, on a stand. RIGHT panel: the mirror is a bulging convex mirror, very large, about the size of a big serving tray, on a stand. The reflections of only two toys fit in the left mirror; the reflections of all twelve toys, smaller, fit in the right mirror. The bulging shape of the right mirror is clearly recognisable from its shaded rim. No text.""",["Düz ayna","Tümsek ayna"])
t("hata_bulma","görselli","KG11","orta","Barış, \"Tümsek ayna düz aynadan daha geniş bir alan gösterir.\" düşüncesini sınamak için bir düzenek kuruyor. Aynalarda görünen oyuncakları sayıyor. Ablası, bu sonuca bakarak karar veremeyeceğini söylüyor.\n\n**Barış, düzeneğinde neyi değiştirmelidir?**",
["Düz ve tümsek aynayı aynı büyüklükte seçmelidir.","Düz ve tümsek aynanın önüne farklı oyuncaklar dizmelidir.","Düz ve tümsek aynaya farklı uzaklıklardan bakmalıdır.","Tümsek ayna yerine ikinci bir düz ayna kullanmalıdır."],
["Oyuncaklar aynı kalmalıdır; onları da değiştirmek deneye yeni bir farklılık ekler.","Bakılan yer iki denemede aynıdır ve öyle kalmalıdır; değiştirmek karşılaştırmayı bozar.","Araştırılan değişken ayna çeşididir; iki düz ayna kullanılırsa bu değişken ortadan kalkar."],
"Düzenekte hem aynanın çeşidi hem büyüklüğü farklıdır: düz ayna çok küçük, tümsek ayna çok büyüktür. Fazla oyuncak görünmesinin nedeni büyüklük de olabilir. Yalnız ayna çeşidinin etkisini görmek için iki ayna aynı büyüklükte olmalıdır.","P30","Öğrenci aynaların büyüklük farkını yalnız görselden alır.")

GEM["P31"]=("""Three panels in a row, each showing the same shady courtyard wall in dim light with one patch of sunlight thrown on it by a hand-held round mirror; only the wall and the patch are shown, not the mirror and not the hand. All three patches come from mirrors of the same size held at the same distance. LEFT panel: a medium round patch, about as wide as a dinner plate, moderately bright. MIDDLE panel: a tiny, dazzlingly bright spot, as small as a coin. RIGHT panel: a very wide, faint glow that covers almost the whole wall, hardly brighter than the wall. A red brick at the same place in each panel gives the scale. No text.""",["1. leke","2. leke","3. leke"])
t("gozlem_yorumlama","görselli","KG15","orta","Güneşli bahçede oynayan üç kardeş, aynı büyüklükte birer düz, çukur ve tümsek ayna alıyor. Aynı uzaklıktan gölgedeki duvara ışık yansıtıyorlar. Duvarda üç farklı leke oluşuyor.\n\n**Lekeleri oluşturan aynalar sırasıyla hangileridir?**",
["Düz - çukur - tümsek","Çukur - düz - tümsek","Düz - tümsek - çukur","Tümsek - çukur - düz"],
["En küçük ve parlak leke ışığın toplandığını gösterir; bu 1. değil 2. lekedir.","Çok geniş ve soluk leke ışığın dağıldığını gösterir; çukur ayna ışığı dağıtmaz, toplar.","3. leke neredeyse bütün duvarı kaplar; düz ayna ışığı bu kadar dağıtmaz."],
"Çukur ayna ışığı bir bölgede toplar; küçük ve çok parlak 2. leke ona aittir. Tümsek ayna ışığı dağıtır; geniş ve soluk 3. leke ona aittir. Düz ayna paralel ışınları paralel yansıtır, leke yaklaşık ayna büyüklüğündedir: 1. leke.","P31","Öğrenci lekelerin büyüklüğünü ve parlaklığını yalnız görselden alır.")

GEM["P32"]=("""One panel: a city square with a very large, smooth, mirror-polished metal sculpture shaped like a giant drop bulging outwards towards the viewer. Three visitors stand close in front of it, seen from behind: a man with a red umbrella, a woman with a white hat and a child with a balloon. On the bulging surface their reflections are upright and much smaller than the visitors themselves, and behind their reflections the whole square with many buildings, trees and the sky is visible, very small. No text, no signs.""",[])
t("onculu","öncüllü","KG3","kolay","Şehir meydanına ayna gibi parlayan dev bir metal heykel konuyor. Ziyaretçiler heykelin yüzeyinde hem kendilerini hem meydanı görüyor.\n\n**Heykelin ziyaretçilere bakan yüzeyiyle ilgili**\nI. Tümsek ayna gibi davranır.\nII. Görüntüler baş aşağıdır.\nIII. Geniş bir alanı gösterir.\n**sözlerinden hangileri doğrudur?**",
["Yalnız I","Yalnız II","I ve III","II ve III"],
["III'ü gözden kaçırır; yüzeyde meydanın binaları, ağaçları ve gökyüzü birlikte görülmektedir.","Yansımalarda şemsiye ve şapka yukarıdadır; görüntüler ters değil düzdür.","II yanlıştır; tümsek ayna her uzaklıkta düz görüntü verir."],
"Heykelin yüzeyi ziyaretçilere doğru bombelidir ve görüntüler küçüktür; tümsek ayna gibi davranır (I). Ziyaretçilerin başı yansımada da yukarıdadır, görüntüler düzdür (II yanlış). Meydanın tamamı yüzeye sığdığı için geniş alan gösterir (III).","P32","Öğrenci heykelin yüzeyini ve görüntüleri yalnız görselden alır.",d=2)

def izgara(ad,sut,g=(5.8,2.3),fs=10):
    def f(ax):
        sat=-(-len(ad)//sut); bos(ax,(0,sut),(0,sat)); ax.set_aspect("auto")
        for i,a in enumerate(ad):
            x,y=i%sut,sat-1-i//sut; ax.add_patch(Rectangle((x+.02,y+.03),.96,.94,fc="#fafafa",ec="#555")); yz(ax,x+.1,y+.82,str(i+1),11,weight="bold"); yz(ax,x+.52,y+.42,a,fs)
    return (f,g)
CIZ["P33"]=izgara(["Yakın yüzü büyüten\nmakyaj aynası","Mağaza tavanındaki\ngüvenlik aynası","Giyinme kabinindeki\nboy aynası","Güneş ocağının\nçanağı","Diş hekiminin\nküçük aynası","Virajdaki\ntrafik aynası"],3)
t("karsilastirma","görselli","KG8","kolay","Fen dersinde öğrencilere altı kutulu bir kart dağıtılıyor. Öğrenciler, içe doğru çukur yüzeyi olan aynaların kutularını işaretleyecek.\n\n**Kartı doğru işaretleyen öğrenci hangi kutuları seçmiştir?**",
["1, 2 ve 4","1, 4 ve 5","2, 3 ve 6","3, 5 ve 6"],
["Güvenlik aynası geniş alanı göstermelidir; dışa bombeli tümsek aynadır, çukur değildir.","2 ve 6 tümsek, 3 düz aynadır; bu grupta hiç çukur ayna yoktur.","Diş hekiminin aynası doğrudur ama boy aynası düz, viraj aynası tümsektir."],
"Çukur ayna yakındaki cismi büyütür ve ışığı toplar. Makyaj aynası (1) ile diş hekiminin aynası (5) büyütmek için, güneş ocağı (4) ışığı toplamak için çukur ayna kullanır. 2 ve 6 tümsek, 3 düz aynadır.","P33","Öğrenci hangi numarada hangi aynanın olduğunu yalnız karttan okur.",d=1)

def p34(ax):
    ax.plot([0,2,4,6],[8,6,4,2],"-o",color="k"); ax.set_xticks(range(0,7)); ax.set_yticks(range(0,10,2)); ax.set_ylim(0,9); ax.set_xlim(0,6.3); eksen(ax,"Süre (saniye)","Mina ile görüntüsü\narasındaki uzaklık (m)")
CIZ["P34"]=(p34,(4.8,3))
t("veri_yorumlama","grafikli","KG6","zor","Bale provasında Mina, düz aynaya doğru dümdüz yürüyor. Bir bilgisayar programı, Mina ile aynadaki görüntüsü arasındaki uzaklığı süreye göre çiziyor.\n\n**Dördüncü saniyede Mina'nın aynaya uzaklığı kaç metredir?**",
["1 m","2 m","4 m","6 m"],
["Uzaklığı iki kez yarıya böler; 4 m'nin yarısı alınınca Mina'nın aynaya uzaklığı bulunur.","Grafikten okunan değeri aynaya uzaklık sanır; 4 m, Mina ile görüntüsünün arasıdır.","İkinci saniyedeki değeri okur; soru dördüncü saniyeyi istemektedir."],
"Grafikte dördüncü saniyede Mina ile görüntüsü arasındaki uzaklık 4 m'dir. Düz aynada görüntü, aynanın arkasında Mina ile eşit uzaklıkta görünür. Bu yüzden 4 m'nin yarısı Mina ile ayna arasındadır: 2 m.","P34","Öğrenci dördüncü saniyedeki uzaklığı yalnız grafikten okur.",d=1)

GEM["P35"]=("""A 2 by 2 grid of four separate square panels, each showing one shiny silver object in clear side or three-quarter view. TOP LEFT: a polished steel ladle turned so that its hollow scoop faces the viewer. TOP RIGHT: a polished steel ball bearing, a perfect sphere. BOTTOM LEFT: a flat polished steel ruler-shaped plate lying slanted, with no numbers or marks. BOTTOM RIGHT: a deep polished steel mixing bowl tipped on its side so that its hollow inside faces the viewer. Under each panel, in its lower left corner, a small solid marker shape: top left a star, top right a triangle, bottom left a circle, bottom right a square. No people, no reflections of people, no text.""",[])
t("karsilastirma","görselli","KG12","kolay","Mutfak ve atölyeden toplanan dört parlak eşya, fen köşesinde ayna yerine kullanılacak. Her eşyanın yanına bir işaret konuyor. Öğrenciler eşyaların kendilerine dönük yüzlerine bakıyor.\n\n**Öğrencilere dönük yüzü çukur ayna gibi olan eşyalar hangi işaretleri taşır?**",
["Yıldız ve kare","Yıldız ve üçgen","Üçgen ve daire","Daire ve kare"],
["Üçgenli çelik bilyenin yüzü dışa bombelidir; tümsek ayna gibi davranır.","Bilye tümsek, dairelerle işaretli levha düz ayna gibidir; ikisi de çukur değildir.","Kareli kâsenin içi çukurdur ama daireli levhanın yüzü düzdür."],
"Çukur aynanın yansıtıcı yüzü içe doğru oyuktur. Yıldızlı kepçenin ve kareli kâsenin öğrencilere dönük iç yüzü oyuktur. Üçgenli bilye dışa bombelidir, tümsek ayna gibidir; daireli levha ise düz ayna gibidir.","P35","Öğrenci eşyaların hangi yüzünün göründüğünü yalnız görselden alır.")

t("olumsuz_kok","bağlam","KG8","kolay","Oyuncak müzesinin girişine, ziyaretçileri küçük ve düz gösteren, arkalarındaki geniş salonu da içine sığdıran yuvarlak bir ayna asılıyor.\n\n**Bu aynanın çeşidi aşağıdaki yerlerin hangisinde <u>kullanılmaz</u>?**",
["Diş hekiminin dişi büyüttüğü aynada","Otobüsün iç kapısını gösteren aynada","Virajlı yolun kenarındaki aynada","Marketin köşesindeki güvenlik aynasında"],
["Otobüste kapının çevresinin geniş görülmesi istenir; tümsek ayna kullanılır.","Virajda gelen araçların görülmesi için geniş görüş alanı gerekir; tümsek ayna konur.","Güvenlik aynası marketin büyük bölümünü göstermelidir; bu da tümsek aynadır."],
"Küçük ve düz görüntü verip geniş alanı gösteren ayna tümsek aynadır. Otobüs, viraj ve market aynalarında geniş alan görmek istendiği için tümsek ayna kullanılır. Diş hekimi yakındaki dişi büyütmek ister; bunu çukur ayna yapar.")

t("neden_sonuc","bağlam","KG17","kolay","Gökbilimciler çok uzaktaki sönük yıldızları inceliyor. Bu yıldızlardan Dünya'ya çok az ışık gelir. Aynalı teleskoplarda bu ışığı yakalamak için büyük bir çukur ayna kullanılır.\n\n**Teleskopta çukur ayna kullanılmasının nedeni nedir?**",
["Geniş yüzeyine gelen ışığı küçük bir bölgede toplaması","Geniş yüzeyine gelen ışığı her yöne dağıtması","Yıldızların kendi ışığını artırması","Gökyüzünün tamamını küçültüp göstermesi"],
["Işığın dağılması sönük yıldızın görülmesini zorlaştırır; dağıtma tümsek aynanın özelliğidir.","Ayna yıldıza etki edemez; yalnız kendisine ulaşan ışığı yansıtır.","Geniş alanı küçülterek gösteren tümsek aynadır; burada istenen ışığı toplamaktır."],
"Sönük yıldızı görebilmek için gelen az ışığın bir araya getirilmesi gerekir. Çukur ayna paralel gelen ışınları yansıtıp küçük bir bölgede toplar. Aynanın büyük olması da daha çok ışık yakalamasını sağlar. Yıldızın verdiği ışık değişmez.")

t("onculu","öncüllü","KG18","kolay","Kaya, banyodaki düz aynanın karşısında sağ eliyle dişlerini fırçalıyor. Gördükleriyle ilgili üç cümle kuruyor.\nI. Görüntüm benimle aynı boyda.\nII. Görüntüm fırçayı sol elinde tutuyor gibi görünüyor.\nIII. Görüntüm baş aşağı duruyor.\n\n**Kaya'nın kurduğu cümlelerden hangileri doğru olabilir?**",
["Yalnız III","I ve II","I ve III","I, II ve III"],
["Düz aynada baş yukarıda, ayaklar aşağıda görünür; görüntü baş aşağı olmaz.","I doğrudur ama III yanlıştır; düz aynada görüntü ters dönmez, yalnız sağ-sol değişir.","III'ü de doğru sayar; sağ-sol değişmesini baş aşağı olmakla karıştırır."],
"Düz aynada görüntü cisimle aynı boydadır (I). Sağ ile sol yer değiştirmiş gibi görünür; sağ eldeki fırça görüntünün sol elindeymiş gibi olur (II). Görüntü düzdür, baş yukarıda görünür; bu yüzden III yanlıştır.",d=1)

t("onculu","öncüllü","KG10","zor","Bilgi yarışmasında bir takım, aynalarla ilgili üç genelleme hazırlıyor. Hakem yalnız her durumda doğru olanlara puan verecek.\nI. Çukur ayna her cismi büyük gösterir.\nII. Tümsek ayna her cismi olduğundan küçük gösterir.\nIII. Düz aynada görüntü, cisim uzaklaştıkça küçülür.\n\n**Takım hangi genellemelerden puan alır?**",
["Yalnız I","Yalnız II","I ve II","II ve III"],
["Çukur aynadan uzaktaki cismin görüntüsü küçük ve ters olabilir; \"her cismi\" denemez.","II doğrudur ama I yanlıştır; çukur aynada görüntünün boyu uzaklığa göre değişir.","III yanlıştır; düz aynada görüntü her uzaklıkta cisimle aynı boydadır."],
"Çukur ayna yalnız yakındaki cismi büyütür, uzaktakini küçük ve ters gösterebilir; I yanlıştır. Tümsek aynada görüntü her uzaklıkta cisimden küçüktür; II doğrudur. Düz aynada görüntü uzaklıktan bağımsız olarak cisimle aynı boydadır; III yanlıştır.",d=1)

t("hipotez_sinama","bağlam","KG10","orta","Makyaj aynasını hep yüzüne yakın tutan Yaren, \"Çukur ayna yüzümü her zaman düz ve büyük gösterir.\" diyor. Kuzeni ona, düşüncesini çürüten bir gözlem yaptırıyor.\n\n**Yaren'e yaptırılan gözlem hangisi olabilir?**",
["Aynayı kol boyu uzağa tutunca yüzünü ters görmesi","Aynayı yüzüne yaklaştırınca gözünü büyük görmesi","Yüzüne düz ayna tutunca yüzünü gerçek boyda görmesi","Aynayı masaya kapatınca hiç görüntü görmemesi"],
["Bu gözlem Yaren'in düşüncesini destekler; yakından bakınca görüntü büyüktür.","Düz aynayla yapılan gözlem, çukur ayna hakkındaki düşünceyi sınamaz.","Yüzey görünmediğinde görüntü de olmaz; bu, çukur aynanın özelliğini sınamaz."],
"\"Her zaman\" diyen düşünceyi, çukur aynada görüntünün düz ve büyük olmadığı bir durum çürütür. Çukur ayna yüzden yeterince uzaklaştırılınca görüntü ters döner. Yakından yapılan gözlem ise düşünceyle uyumludur, onu çürütmez.")

t("surec_siralama","bağlam","KG17","orta","Üç aynanın özelliklerini araştıran bir grup, yapacaklarını kâğıtlara karışık yazıyor.\nI. Her aynadaki görüntünün boyunu ve yönünü tabloya yazmak\nII. Aynaların yüzeyine dokunup düz, oyuk ya da bombeli olduğunu belirlemek\nIII. Tabloya bakarak hangi aynanın nerede kullanılabileceğine karar vermek\nIV. Oyuncağı aynalara önce yakından, sonra uzaktan tutmak\n\n**Grubun çalışması hangi sırayla ilerlemelidir?**",
["II - IV - I - III","II - I - IV - III","IV - III - II - I","III - II - IV - I"],
["Oyuncak aynalara tutulmadan yazılacak bir görüntü yoktur; kayıt gözlemden sonra gelir.","Veriler tabloya yazılmadan kullanım yeri kararı verilemez; karar en sona kalmalıdır.","Karar en başa konmuştur; oysa dayanacağı gözlem ve kayıt henüz yapılmamıştır."],
"Önce aynaların yüzey şekli belirlenir (II). Sonra oyuncak farklı uzaklıklardan tutularak gözlem yapılır (IV) ve görüntüler tabloya yazılır (I). En sonda tablodaki veriler yorumlanıp kullanım yerlerine karar verilir (III).")

t("gorus_degerlendirme","bağlam","KG18","orta","Otobüs şoförü, içerideki yolcuları görmek için neden tümsek ayna kullandığını soruyor. Üç yolcu cevap veriyor.\nFerit: \"Yolcuları daha büyük gösterdiği için.\"\nGonca: \"Daha çok yolcuyu aynı anda gösterdiği için.\"\nHilmi: \"Görüntüler küçük ama düz olduğu için yolcular kolayca tanınır.\"\n\n**Şoföre doğru bilgi veren yolcular kimlerdir?**",
["Yalnız Gonca","Ferit ve Gonca","Ferit ve Hilmi","Gonca ve Hilmi"],
["Hilmi de doğru söylemektedir; tümsek aynada görüntü küçük ve düzdür.","Ferit yanılır; tümsek ayna görüntüyü büyütmez, küçültür.","Ferit'in cevabı yanlıştır; ayrıca Gonca'nın söylediği geniş görüş alanı da doğrudur."],
"Tümsek ayna görüntüleri küçülterek geniş bir alanı içine sığdırır; Gonca doğru söyler. Görüntüler her uzaklıkta küçük ve düzdür; Hilmi de doğru söyler. Ferit'in sözü ise yanlıştır, büyütme yakındaki cisim için çukur aynanın özelliğidir.",d=3)

t("neden_sonuc","uzun şıklı","KG17","zor","İtfaiye, evler için bir uyarı yayımlıyor: \"Büyüten makyaj aynanızı güneş gören pencerenin önünde açık bırakmayın. Perde ya da kâğıt tutuşabilir.\" Düz boy aynaları için ise böyle bir uyarı yapılmıyor.\n\n**Uyarının yalnız makyaj aynası için yapılması nasıl açıklanır?**",
["Makyaj aynası çukurdur; Güneş ışığını küçük bir bölgede toplayıp orayı çok ısıtabilir.","Makyaj aynası tümsektir; Güneş ışığını geniş bir bölgeye yayıp odayı ısıtabilir.","Makyaj aynası çukurdur; Güneş ışığını hiç yansıtmadan kendisi ısınıp tutuşabilir.","Makyaj aynası düzdür; Güneş ışığını paralel yansıtıp karşı duvarı ısıtabilir."],
["Büyüten ayna tümsek değil çukurdur; ışığın geniş alana yayılması tutuşmaya yol açmaz.","Ayna ışığı yansıtır; tutuşan aynanın kendisi değil, ışığın toplandığı yerdeki perdedir.","Büyüten ayna düz olamaz; uyarının düz boy aynaları için yapılmaması da bunu gösterir."],
"Yakındaki yüzü büyüten makyaj aynası çukur aynadır. Güneş'ten gelen paralel ışınları yansıtıp küçük bir bölgede toplar; orada perde ya da kâğıt varsa çok ısınabilir. Düz ayna ışığı toplamadığı için aynı tehlikeyi oluşturmaz.")

t("varsayim","bağlam","KG5","kolay","Saatçi Vedat Usta, küçücük saat parçalarını kontrol etmek için çukur bir ayna kullanıyor. Aynası kırılınca yerine aynı büyüklükte bir tümsek ayna alıyor ve parçayı yine aynanın hemen önüne tutuyor.\n\n**Vedat Usta yeni aynada parçayı nasıl görür?**",
["Olduğundan küçük ve düz","Olduğundan büyük ve düz","Olduğundan büyük ve ters","Olduğu boyda ve düz"],
["Bu görüntüyü eski ayna verirdi; yakındaki cismi büyüten çukur aynadır.","Tümsek ayna ne büyütür ne de ters gösterir; ters görüntü çukur aynada oluşabilir.","Aynı boyda görüntü düz aynanın özelliğidir; yeni ayna tümsektir."],
"Tümsek aynada görüntü, cismin uzaklığı ne olursa olsun cisimden küçük ve düzdür. Bu yüzden Vedat Usta küçük parçayı daha da küçük görür ve inceleyemez. Yakındaki parçayı büyütmek için yeniden çukur ayna almalıdır.")

t("varsayim","bağlam","KG2","orta","Boyu 140 cm olan Nil, düz bir aynanın 1 metre önünde duruyor ve görüntüsünün boyunu düşünüyor. Sonra geri geri yürüyor ve aynaya uzaklığı 3 metre oluyor. Bu sırada görüntüsü ona daha uzakta görünüyor.\n\n**Nil 3 metre uzaktayken görüntüsünün boyu kaç santimetredir?**",
["35 cm","70 cm","140 cm","420 cm"],
["Uzaklaşınca görüntünün dörtte birine indiğini düşünür; görüntünün boyu uzaklığa bağlı değildir.","Görüntünün boyunu yarıya indirir; uzakta görünmek, görüntünün kısalması demek değildir.","Uzaklık üç katına çıktığı için boyu da üçle çarpar; düz ayna görüntüyü büyütmez."],
"Düz aynada görüntünün boyu her uzaklıkta cismin boyuna eşittir. Nil 1 metredeyken de 3 metredeyken de görüntüsü 140 cm'dir. Görüntü yalnız daha uzakta oluştuğu için göze küçük gelir; bu, uzaktaki bir insanı küçük görmemize benzer.",d=2)

t("karsilastirma","bağlam","KG2","zor","Efsun, bir kurabiyeyi önce tümsek aynanın, sonra çukur aynanın hemen önüne koyuyor. İki aynada da kurabiyeyi yavaşça uzaklaştırıp görüntüyü izliyor.\n\n**Uzaklaştırma sırasında hangi özellik yalnız tümsek aynada hiç değişmez?**",
["Görüntünün düz olması","Görüntünün boyu","Görüntünün kurabiyeden büyük olması","Görüntünün ters olması"],
["Tümsek aynada da kurabiye uzaklaştıkça görüntü küçülür; boy sabit kalmaz.","Tümsek aynada görüntü hiçbir uzaklıkta kurabiyeden büyük olmaz.","Ters görüntü tümsek aynada hiç oluşmaz; çukur aynada uzakta ortaya çıkar."],
"Tümsek aynada kurabiye uzaklaştıkça görüntü küçülür ama her uzaklıkta düz kalır. Çukur aynada ise yakınken düz ve büyük olan görüntü, uzaklaşınca ters döner. Bu yüzden değişmeden kalan ve yalnız tümsek aynaya özgü olan özellik görüntünün düz olmasıdır.")

t("cikarim","bağlam","KG13","zor","Fotoğrafçı Mehmet, düz aynadaki kendi görüntüsünü çekecek. Fotoğraf makinesi en çok 3 metre uzaktaki cisimleri net çekebiliyor. Mehmet makineyi gözünün hizasında tutuyor.\n\n**Mehmet, görüntüsünün net çıkması için aynadan en çok kaç metre uzakta durabilir?**",
["1,5 m","2 m","3 m","6 m"],
["Aynaya 2 m uzaktayken görüntüsüyle arası 4 m olur; makinenin sınırı aşılır.","Makinenin aynaya olan uzaklığına bakar; görüntü aynanın üstünde değil, arkasında görünür.","3 m'nin iki katını alır; ilişkiyi ters kurar, görüntüyle arası 12 m olur."],
"Düz aynada görüntü, aynanın arkasında Mehmet'in aynaya uzaklığı kadar uzakta görünür. Mehmet ile görüntüsünün arası, aynaya uzaklığının iki katıdır. Bu ara en çok 3 m olabileceğine göre aynaya uzaklık en çok 3 ÷ 2 = 1,5 m'dir.",d=0)

t("hipotez_sinama","bağlam","KG9","zor","Antikacı, kenarı çerçeveyle kapalı eski bir aynanın çeşidini öğrenmek istiyor. Aynanın yüzeyine dokunamıyor, yalnız görüntüye bakabiliyor.\n\n**Hangi gözlem, aynanın çukur olduğunu tek başına göstermeye yeter?**",
["Yakından bakınca yüzünün büyük görünmesi","Yakından bakınca yüzünün düz görünmesi","Uzaktan bakınca yüzünün düz görünmesi","Uzaktan bakınca yüzünün küçük görünmesi"],
["Yakından bakınca üç ayna çeşidinde de görüntü düzdür; bu gözlem aynaları ayırmaz.","Uzakta düz görüntüyü düz ayna da tümsek ayna da verir; çukur olduğunu göstermez.","Uzakta küçük görüntüyü tümsek ayna da verir; bu gözlem tek başına yetmez."],
"Bir gözlemin yeterli olması için yalnız çukur aynada görülmesi gerekir. Yakındaki yüzü büyüten tek ayna çukur aynadır. Yakında düz görüntüyü üç ayna da verir; uzakta küçük görüntü ise tümsek aynada da oluşur.")

t("karsilastirma","uzun şıklı","KG12","kolay","**Aynaların yansıtıcı yüzeyleri ve paralel ışınlara etkisi hangi seçenekte doğru verilmiştir?**",
["Yüzeyi içe doğru oyuk olan çukur ayna, paralel ışınları toplar.","Yüzeyi dışa doğru bombeli olan çukur ayna, paralel ışınları toplar.","Yüzeyi içe doğru oyuk olan tümsek ayna, paralel ışınları dağıtır.","Yüzeyi dışa doğru bombeli olan tümsek ayna, paralel ışınları toplar."],
["Işınları toplaması doğrudur ama çukur aynanın yüzeyi dışa bombeli değil, içe oyuktur.","Işınları dağıtması doğrudur ama tümsek aynanın yüzeyi içe oyuk değil, dışa bombelidir.","Yüzey şekli doğrudur ama tümsek ayna ışınları toplamaz, birbirinden uzaklaştırır."],
"Çukur aynanın yansıtıcı yüzeyi bir kâsenin içi gibi oyuktur ve paralel gelen ışınları bir bölgede toplar. Tümsek aynanın yansıtıcı yüzeyi bir topun dışı gibi bombelidir ve paralel ışınları birbirinden uzaklaştırır.",baglam=False)

t("karsilastirma","bağlam","KG2","orta","**Düz, çukur ve tümsek aynanın üçü için de doğru olan ifade hangisidir?**",
["Üzerine düşen ışığı yansıtır.","Cisimle aynı boyda görüntü verir.","Yakındaki cismi büyük gösterir.","Paralel ışınları paralel yansıtır."],
["Aynı boyda görüntüyü her uzaklıkta yalnız düz ayna verir.","Yakındaki cismi büyütme yalnız çukur aynanın özelliğidir; tümsek ayna küçültür.","Paralel ışınları paralel yansıtan düz aynadır; çukur toplar, tümsek dağıtır."],
"Ayna çeşitlerinin yüzey şekli ve görüntü özellikleri farklıdır, ama hepsi üzerine düşen ışığı yansıtır; görüntü de bu sayede oluşur. Aynı boyda görüntü düz aynaya, büyütme çukur aynaya, ışığı dağıtma tümsek aynaya özgüdür.",baglam=False)

t("surec_siralama","bağlam","KG17","zor","Bir haber metninde olaylar şöyle sıralanıyor: \"Kavşağa tümsek ayna takıldı. → ... → Sürücüler yaklaşan araçları daha erken fark etti. → Kavşaktaki kazalar azaldı.\"\n\n**Haberdeki eksik halka hangisidir?**",
["Aynada yolun daha geniş bir bölümü görünür oldu.","Aynada araçlar gerçekte olduğundan büyük göründü.","Aynadan yansıyan ışık kavşağı gece aydınlattı.","Aynada araçlar gerçekte olduğundan yakın göründü."],
["Tümsek ayna araçları büyütmez, küçültür; büyüten çukur aynadır.","Ayna ışık kaynağı değildir; ayrıca haberde aydınlatmayla ilgili bir sonuç yoktur.","Küçük görünen araçlar yakın değil, olduğundan uzakmış gibi algılanır."],
"Eksik halka, aynanın takılmasını araçların erken fark edilmesine bağlamalıdır. Tümsek ayna görüntüleri küçültüp yolun geniş bir bölümünü gösterir. Sürücü köşenin arkasındaki aracı bu sayede görür, yavaşlar ve kazalar azalır.")

t("deney_tasarimi","bağlam","KG11","zor","Melike, bir mumun çukur aynaya uzaklığının görüntüyü nasıl etkilediğini araştırıyor. Mumu aynadan 5 cm, 20 cm ve 60 cm uzağa koyup her seferinde görüntünün boyunu ve yönünü not ediyor.\n\n**Melike'nin güvenilir bir sonuca varması için neyi değiştirmemesi gerekir?**",
["Kullandığı aynayı ve mumu","Mumun aynaya uzaklığını","Görüntünün boyunu ve yönünü","Tabloya yazdığı gözlemleri"],
["Uzaklık, etkisi araştırılan değişkendir; Melike onu bilerek değiştirmektedir.","Görüntünün boyu ve yönü deneyin sonucudur; uzaklığa bağlı olarak kendiliğinden değişir.","Gözlemler her uzaklıkta yeniden yazılır; sabit tutulacak bir değişken değildir."],
"Melike uzaklığın etkisini araştırdığı için yalnız uzaklığı değiştirmelidir. Ayna ya da mum değişirse görüntüdeki farkın nedeni anlaşılamaz; bunlar kontrol değişkenidir. Görüntünün boyu ve yönü ise uzaklığa bağlı olarak gözlenen sonuçtur.")

t("karar","bağlam","KG8","zor","Bir otelin iki isteği var. Birincisi, resepsiyondaki görevli lobinin tamamını tek aynadan izleyebilmeli. İkincisi, banyolardaki küçük ayna, konuğun yakına getirdiği yüzünü büyütmeli.\n\n**Otelin istekleri için sırasıyla hangi aynalar alınmalıdır?**",
["Tümsek ayna ve çukur ayna","Çukur ayna ve tümsek ayna","Düz ayna ve çukur ayna","Tümsek ayna ve düz ayna"],
["İki aynanın yerini değiştirir; çukur ayna lobiyi bir bütün olarak küçük ve düz göstermez.","Düz ayna lobinin yalnız bir bölümünü gösterir; geniş alan için uygun değildir.","Lobi için seçim doğrudur ama düz ayna yüzü büyütmez, gerçek boyunda gösterir."],
"Lobinin tamamını tek aynaya sığdırmak için görüntüleri küçülten ve geniş alan gösteren tümsek ayna gerekir. Yakındaki yüzü büyütmek için çukur ayna gerekir. Düz ayna iki isteği de karşılamaz; görüntü alanı dardır ve büyütme yapmaz.")

t("karar","bağlam","KG15","orta","Terzi Aylin Hanım prova odasına ayna alacak. Müşteri, elbisenin gerçek boyunu görmeli; aynaya yaklaşıp uzaklaştığında görüntüsünün boyu ve biçimi değişmemeli.\n\n**Aylin Hanım'ın isteğine uyan ayna ve kanıtı hangisidir?**",
["Düz ayna; görüntü her uzaklıkta cisimle aynı boydadır.","Çukur ayna; görüntü her uzaklıkta cisimden büyüktür.","Tümsek ayna; görüntü her uzaklıkta cisimle aynı boydadır.","Düz ayna; görüntü cisim uzaklaştıkça küçülür."],
["Çukur aynada görüntü uzaklığa göre büyür, küçülür ya da ters döner; elbise gerçek boyda görünmez.","Tümsek aynada görüntü her uzaklıkta cisimden küçüktür; elbise olduğundan kısa görünür.","Ayna doğru, kanıt yanlıştır; düz aynada görüntünün boyu uzaklıkla değişmez."],
"Aylin Hanım'ın iki koşulu vardır: gerçek boy ve uzaklıkla değişmeyen görüntü. Düz aynada görüntü her uzaklıkta cisimle aynı boydadır, biçimi de bozulmaz. Çukur ve tümsek aynada görüntünün boyu cismin uzaklığına göre değişir.")
# ---- OYSS
GEM["P51"]=("""One panel: a light wooden school desk seen from slightly above. In a row, clearly separated: three round mirrors of exactly the same size standing on identical small stands and turned a little to the side so that their surface shape can be recognised: the first one flat, the second one hollow like a shallow bowl, the third one bulging like the outside of a ball. In front of them: one small yellow toy duck and a wooden ruler without numbers. Nothing else, no people, no lamp, no text, and no readable reflections in the mirrors.""",[])
o("deney_tasarimi","orta","Fen masasında aynı büyüklükte üç ayna, bir oyuncak ördek ve bir cetvel var. Bir grup, \"Ördeğin aynaya uzaklığı değişince görüntüsü her aynada nasıl değişir?\" sorusunu araştıracak.",
[("**Masadaki malzemelerle yapılacak deneyin adımlarını yazınız.**","Her ayna yüzey şekline bakılarak adlandırılır. Ördek her aynanın önüne cetvelle ölçülen aynı uzaklıklara (örneğin 5 cm, 20 cm, 50 cm) konur. Her uzaklıkta görüntünün boyu ve düz ya da ters oluşu yazılır. Sonunda üç aynanın sonuçları karşılaştırılır.",4,"Üç aynayı da kullanma 1 puan, en az iki farklı uzaklık seçme 1 puan, uzaklıkları her aynada aynı tutma 1 puan, görüntünün boyunu ya da yönünü kaydetme 1 puandır."),
("**Gözlemlerin yazılacağı tabloyu çiziniz.**","Satırlarda düz, çukur ve tümsek ayna; sütunlarda uzaklıklar bulunur. Kutulara görüntünün boyu ve yönü yazılır.",2,"Üç aynaya da yer verme 1 puan, uzaklık ile görüntü özelliğini birlikte gösteren sütunlar 1 puandır.")],"P51","Öğrenci kullanabileceği aynaları ve malzemeleri yalnız görselden alır.")

def p52(ax):
    bos(ax,(0,10.2),(-1.9,1.45))
    for i,(a,tr) in enumerate((("K","cukur"),("L","tumsek"),("M","duz"))):
        x=2.6+i*3.3; arka(ax,yay(x,0,tr,1.15,1.9)); ax.add_patch(Circle((x-1.75,.25),.33,fc="#ffcc80",ec="k")); ax.add_patch(Circle((x-1.6,.33),.05,fc="k")); ax.plot([x-1.42,x-1.3,x-1.43],[.25,.17,.1],color="k",lw=1.2); yz(ax,x-.7,-1.6,a,13,weight="bold")
CIZ["P52"]=(p52,(5.8,2.1))
o("cikarim","kolay","Ayna atölyesini gezen Okan, üç aynaya aynı yakınlıktan bakıyor. Aynaların yandan görünüşünü ve bakış yönünü defterine çiziyor.",
[("**K, L ve M aynalarının çeşitlerini yazınız.**","K: çukur ayna, L: tümsek ayna, M: düz ayna.",3,"Doğru adlandırılan her ayna 1 puandır; çukur ile tümseğin yerini değiştiren cevap yalnız M için puan alır."),
("**Okan'ın yüzünün her aynada nasıl görüneceğini, boyunu belirterek yazınız.**","K'de olduğundan büyük, L'de olduğundan küçük, M'de gerçek boyda görünür. (Yakından bakıldığı için üçünde de görüntü düzdür.)",3,"Her aynada yüzün boyunu doğru yazma 1 puandır; ilk soruda aynaları karıştırıp o adlarla tutarlı görüntü yazan cevaba en çok 2 puan verilir.")],"P52","Öğrenci aynaların yüzey şeklini yalnız çizimden görür.")

GEM["P53"]=("""One panel: the inside of a car seen from the driver's seat, looking forward, daylight. In the middle at the top of the windscreen hangs the rectangular rear-view mirror: in it a blue lorry behind the car is seen at normal size, and only the lorry. On the left, outside the driver's window, is the door mirror: in it the same blue lorry is seen clearly smaller, together with a second lane, a cyclist and roadside trees. The driver is not visible, only the steering wheel. No text, no letters, no numbers, no brand signs.""",["Ortada: dikiz aynası — Solda: yan ayna"])
o("karar","orta","Babasının arabasında oturan Sinem, arkadaki aynı kamyonun iki aynada farklı boylarda göründüğünü fark ediyor.",
[("**Dikiz aynası ile yan aynadaki görüntüleri iki özellik bakımından karşılaştırınız.**","Dikiz aynasında kamyon gerçek boyunda, yan aynada daha küçük görünür. Dikiz aynasında yalnız kamyon, yan aynada bisikletli ve ikinci şerit de görülür; yan aynanın görüş alanı geniştir.",2,"Görüntünün boyunu karşılaştırma 1 puan, görülen alanı karşılaştırma 1 puandır."),
("**Aynaların çeşitlerini yazınız ve yan ayna için bu çeşidin seçilme nedenini açıklayınız.**","Dikiz aynası düz, yan ayna tümsek aynadır. Tümsek ayna görüntüleri küçültüp geniş bir alanı gösterir; sürücü yandaki şeridi ve bisikletliyi de görebilir.",3,"İki ayna çeşidi için birer puan, geniş görüş alanını nedeni olarak yazma 1 puandır."),
("**Yalnız yan aynaya bakarak şerit değiştiren bir sürücünün düşebileceği yanılgıyı yazınız.**","Kamyon küçük göründüğü için onu gerçekte olduğundan uzakta sanabilir.",1,"Tek bir yanılgı beklenir, kısmi puan yoktur; \"kaza yapar\" yazıp uzaklık algısını belirtmeyen cevap puan almaz.")],"P53","Öğrenci iki aynada görülenleri yalnız görselden alır.")

def p54(ax):
    v=[18,36,18,4]; c=["#90a4ae","#90a4ae","w","w"]; h=[None,None,"//","//"]
    for i in range(4): ax.bar(i,v[i],color=c[i],hatch=h[i],ec="k",width=.55); yz(ax,i,v[i]+1.7,str(v[i]),10)
    ax.axhline(12,color="#b71c1c",ls="--",lw=1.3); yz(ax,3.05,14,"cismin boyu",9.5,color="#b71c1c"); ax.set_xticks(range(4),["5","10","25","60"]); ax.set_ylim(0,47); eksen(ax,"Cismin aynaya uzaklığı (cm)","Görüntünün boyu (cm)",False)
    ax.legend(handles=[Rectangle((0,0),1,1,fc="#90a4ae",ec="k"),Rectangle((0,0),1,1,fc="w",ec="k",hatch="//")],labels=["Düz görüntü","Ters görüntü"],fontsize=9.5,ncol=2,loc="upper right",frameon=False)
CIZ["P54"]=(p54,(5.3,3.2))
o("veri_yorumlama","zor","Araştırmacı, 12 cm boyundaki bir figürü çeşidi bilinmeyen bir aynanın önünde dört farklı uzaklığa koyuyor. Her uzaklıkta görüntünün boyunu ölçüyor, düz mü ters mi olduğunu not ediyor.",
[("**Aynanın çeşidini belirleyiniz ve bunu grafikteki iki veriyle kanıtlayınız.**","Çukur aynadır. Örneğin 5 cm'de görüntü 18 cm'dir, figürden büyüktür. 25 cm'de görüntü terstir. Düz ve tümsek aynada bu iki durum görülmez.",3,"\"Çukur ayna\" cevabı 1 puan, grafikten doğru okunan ve çukur aynaya özgü her kanıt 1 puandır; yalnız 60 cm'deki küçük görüntüyü kanıt gösterene bu veri için puan verilmez, çünkü tümsek ayna da küçültür."),
("**Figür aynadan uzaklaştırıldıkça görüntünün nasıl değiştiğini özetleyiniz.**","Yakında görüntü düz ve büyüktür, 10 cm'de daha da büyür. Daha uzakta ters döner; uzaklaştıkça küçülür ve 60 cm'de figürden küçük olur.",2,"Yalnız yön değişimini (düzden terse) ya da yalnız boy değişimini anlatan cevap 1 puan alır."),
("**Bu aynanın makyaj aynası olarak hangi uzaklıklarda kullanılabileceğini gerekçesiyle belirleyiniz.**","5 cm ve 10 cm'de; çünkü bu uzaklıklarda görüntü hem düz hem büyüktür. 25 cm'de büyük ama terstir, 60 cm'de küçük ve terstir.",2,"İki uzaklığı doğru yazma 1 puan, görüntünün hem düz hem büyük olması gerektiğini belirtme 1 puandır.")],"P54","Öğrenci görüntünün boyunu ve yönünü yalnız grafikten okur.")

o("gorus_degerlendirme","orta","Kuyumcu dükkânına yeni takılan tavan aynasına bakan iki çalışan tartışıyor. Didem: \"Bu ayna bozuk; herkesi küçücük gösteriyor, değiştirelim.\" Alper: \"Bozuk değil; bu ayna dükkânın her köşesini görelim diye böyle yapılmış.\"",
[("**Dükkândaki aynanın çeşidini, konuşmadaki bir ipucuyla belirleyiniz.**","Tümsek aynadır. Herkesi küçük göstermesi (ya da dükkânın her köşesini göstermesi) bunun ipucudur.",2,"Ayna çeşidini yazma 1 puan, konuşmadan uygun ipucunu gösterme 1 puandır."),
("**Hangi çalışanın haklı olduğuna karar veriniz ve kararı küçük görüntü ile görüş alanı arasında ilişki kurarak açıklayınız.**","Alper haklıdır. Görüntüler küçük olduğu için aynaya daha çok yer sığar, yani görüş alanı genişler. Güvenlik için istenen de geniş alanı görmektir.",3,"\"Alper\" cevabı 1 puan, tümsek aynanın geniş alan gösterdiğini yazma 1 puan, bunu görüntülerin küçük olmasına bağlama 1 puandır.")])

def p56(ax):
    bos(ax,(-6.4,6.6),(-1.2,5.6)); kareli(ax,-6,6,0,4); ax.plot([0,0],[-.15,4.3],color="#1565c0",lw=5); yz(ax,0,4.75,"düz ayna",10.5)
    ax.add_patch(Rectangle((-2.25,.85),.5,.3,fc="#8d6e63",ec="k")); yz(ax,-2,.45,"tabure",10); ax.add_patch(plt.Polygon([(-5.35,3),(-4.65,3),(-4.85,3.5),(-5.15,3.5)],fc="#ffd54f",ec="k")); yz(ax,-5,2.6,"lamba",10); yz(ax,-5.9,-.7,"1 kare = 1 m",9.5,ha="left")
CIZ["P56"]=(p56,(5.6,3))
o("model","orta","Dekoratör Pelin, küçük salonu geniş göstermek için bir duvarı boydan boya düz aynayla kaplatıyor. Salonun kuş bakışı planında lamba ile taburenin yerini göstermiş.",
[("**Lambanın ve taburenin aynadaki görüntülerinin yerlerini plan üzerinde gösteriniz.**","Tabure aynadan 2 kare uzaktadır; görüntüsü aynanın öteki yanında, aynı hizada 2 kare uzağa işaretlenir. Lamba 5 kare uzaktadır; görüntüsü aynı hizada, öteki yanda 5 kare uzağa işaretlenir.",2,"Doğru yere işaretlenen her görüntü 1 puandır; uzaklığı doğru sayıp hizayı kaydıran işaret puan almaz."),
("**Lamba ile lambanın görüntüsü arasındaki uzaklığı hesaplayınız.**","5 + 5 = 10 m.",1,"Tek işlemli bir hesaptır, kısmi puan yoktur; yalnız 5 m yazan cevap puan almaz."),
("**Pelin'in düz ayna yerine tümsek ayna kullanmasının uygun olup olmayacağını gerekçesiyle değerlendiriniz.**","Uygun olmaz. Tümsek ayna eşyaları küçük gösterir, salon gerçek boyunda ve doğal görünmez; düz aynada görüntüler gerçek boydadır.",2,"\"Uygun olmaz\" cevabı 1 puan, tümsek aynanın görüntüyü küçülttüğünü ya da düz aynanın gerçek boyda gösterdiğini yazma 1 puandır.")],"P56","Öğrenci eşyaların aynaya uzaklığını yalnız plandan sayar.")

GEM["P57"]=("""One panel: a home-made solar cooker on a rooftop terrace in bright sun. A large shiny hollow metal dish faces the sun at the upper left. A small, dazzlingly bright spot of concentrated light is clearly visible on a piece of dark board fixed on a thin arm about half a metre in front of the dish. The cooking pot is NOT at the bright spot: it stands on a low brick right at the bottom edge of the dish, far below the bright spot, in ordinary light, no steam. An unhappy boy with a straw hat looks at the pot. No arrows, no text, no light beams drawn.""",[])
o("hata_bulma","zor","Kâmil, terasta kurduğu güneş ocağında iki saattir su ısıtmaya çalışıyor, ama su bir türlü ısınmıyor. Çanağın yüzeyi parlak ve temizdir, Güneş de tam karşıdadır.",
[("**Kâmil'in düzeneğindeki hatayı belirleyiniz.**","Tencere, ışığın toplandığı parlak bölgeye değil çanağın dibine, aşağıya konmuştur.",2,"Tencerenin yerinin yanlış olduğunu yazma 1 puan, ışığın toplandığı parlak bölgede olmadığını belirtme 1 puandır."),
("**Suyun ısınması için bir düzeltme öneriniz ve nedenini ayna çeşidiyle açıklayınız.**","Tencere, parlak lekenin olduğu yere asılmalı ya da yükseltilmelidir. Çanak çukur ayna gibi davranır, gelen Güneş ışınlarını o bölgede toplar; en çok ısınma orada olur.",3,"Tencereyi parlak bölgeye taşıma 1 puan, çanağın çukur ayna olduğunu yazma 1 puan, ışığın o bölgede toplandığını belirtme 1 puandır."),
("**Çanağın ters çevrilmesi durumunda sonucun nasıl olacağını tahmin ediniz.**","Dış yüz tümsek ayna gibi ışığı dağıtır; parlak bölge oluşmaz ve su ısınmaz.",2,"Yalnız suyun ısınmayacağını yazan cevap 1 puan, ışığın dağılacağını da ekleyen cevap 2 puan alır.")],"P57","Öğrenci tencerenin ve parlak bölgenin yerini yalnız görselden alır.")

o("karar","zor","Müzede şu yazı okunuyor: \"Bir efsaneye göre Arşimet, askerlerin ellerindeki parlak kalkanlarla Güneş ışığını düşman gemisine yansıtıp gemiyi yakmıştır.\" İki ziyaretçi bunun olup olamayacağını konuşuyor. Kalkanlardan birinin yüzü düz, ötekilerin çoğu dışa doğru bombelidir.",
[("**Dışa bombeli bir kalkanın Güneş ışığını nasıl yansıtacağını ve bunun yakma işine uygunluğunu açıklayınız.**","Dışa bombeli kalkan tümsek ayna gibi davranır, ışığı farklı yönlere dağıtır. Işık gemide toplanmaz, bu yüzden yakmaya uygun değildir.",2,"Tümsek ayna gibi ışığı dağıttığını yazma 1 puan, bu nedenle geminin yeterince ısınmayacağını söyleme 1 puandır."),
("**Efsanedeki işin daha olası hâle gelmesi için aynaların şeklini ya da dizilişini değiştiren bir öneri tasarlayınız.**","Çok sayıda düz ayna, ışıkları geminin aynı noktasına düşecek biçimde ayrı ayrı çevrilir; birlikte büyük bir çukur ayna gibi davranırlar. (Işığı gemide toplayan çok büyük bir çukur ayna önerisi de kabul edilir.)",3,"Düz ya da çukur ayna seçme 1 puan, ışığın tek bir bölgede toplanmasını sağlama 1 puan, bunun ısınmayı artıracağını belirtme 1 puandır.")])

CIZ["P59"]=tab(["Ayna","Görüntü","Kullanıldığı yer","Yüzeyi"],[["Düz","Aynı boyda, ters","Boy aynası","Düz"],["Tümsek","Küçük, düz","Virajlı yol","İçe oyuk"],["Çukur\n(yakından)","Büyük, düz","Tıraş aynası","İçe oyuk"]],(5.7,2.2),10,[.19,.3,.28,.23])
o("hata_bulma","orta","Performans ödevini hazırlayan Cansu, üç ayna çeşidini bir tabloda karşılaştırıyor. Öğretmeni tabloda iki kutunun yanlış doldurulduğunu söylüyor.",
[("**Yanlış doldurulan iki kutuyu belirleyiniz ve doğrularını yazınız.**","Düz aynanın görüntüsü \"aynı boyda, düz\" olmalıdır. Tümsek aynanın yüzeyi \"dışa bombeli\" olmalıdır.",4,"Her yanlış kutuyu bulma 1 puan, doğrusunu yazma 1 puandır; doğru bir kutuyu yanlış diye değiştiren cevaptan 1 puan düşülür."),
("**Cansu'nun düz ayna satırındaki hatasına yol açmış olabilecek karışıklığı açıklayınız.**","Düz aynada sağ ile sol yer değiştirmiş görünür. Cansu bunu görüntünün baş aşağı (ters) olmasıyla karıştırmış olabilir.",2,"Yalnız sağ-sol değişmesinden söz eden cevap 1 puan, bunun baş aşağı olmaktan farklı olduğunu açıklayan cevap 2 puan alır.")],"P59","Öğrenci hatalı kutuları yalnız tablodan bulur.")

GEM["P60"]=("""One panel in the style of a simple classroom painting: a girl in a blue dress stands on the left, seen from the side, facing a tall flat mirror on the right; the mirror is a plain thin rectangle with a visibly flat surface. The girl holds a red apple in one hand. In the mirror the painted reflection of the girl faces her, wears the same blue dress and holds the red apple, but the reflection is wrong on purpose: it is only half as tall as the real girl. The reflection is upright and stands on the same floor line. The girl herself is normal size. No text, no signature.""",[])
o("gozlem_yorumlama","kolay","Resim yarışmasında bir öğrenci, düz aynaya bakan mavi elbiseli bir kızı çiziyor. Jüride bulunan fen öğretmeni, aynadaki görüntünün gerçeğe uymadığını söylüyor.",
[("**Resimdeki görüntünün düz aynaya uymayan özelliğini yazınız ve nasıl düzeltileceğini açıklayınız.**","Görüntü kızdan küçük çizilmiştir. Düz aynada görüntü cisimle aynı boydadır; görüntü kızla eşit boyda çizilmelidir.",2,"Görüntünün küçük çizildiğini fark etme 1 puan, aynı boyda olması gerektiğini yazma 1 puandır."),
("**Görüntü değiştirilmeden, resmin yalnız aynası değiştirilseydi hangi ayna çeşidinin uygun olacağını gerekçesiyle yazınız.**","Tümsek ayna; çünkü tümsek aynada görüntü düz ve cisimden küçüktür, resimdeki görüntü de böyledir.",2,"Ayna çeşidini doğru yazma 1 puan, görüntünün düz ve küçük olmasını gerekçe gösterme 1 puandır.")],"P60","Öğrenci görüntünün boyunu yalnız resimden kızla karşılaştırır.")

def p61(ax):
    bos(ax,(-.6,10.6),(-.6,7.2)); w=dict(color="#333",lw=3)
    ax.fill([0,10,10,7,7,0],[0,0,7,7,3,3],color="#f3f3ee"); ax.plot([0,7,7],[3,3,7],**w); ax.plot([0,10,10],[0,0,7],**w)
    ax.add_patch(Circle((1.6,1.5),.33,fc="#ffcc80",ec="k")); yz(ax,1.6,.65,"Kerem",10); ok(ax,(2.2,1.5),(3.4,1.5)); ax.add_patch(Circle((8.5,6),.33,fc="#a5d6a7",ec="k")); yz(ax,8.5,6.75,"Nisa",10); ok(ax,(8.5,5.4),(8.5,4.2))
    for x,y,a in ((4.5,2.75,"1"),(9.65,.35,"2"),(9.65,5,"3")): ax.add_patch(Circle((x,y),.3,fc="w",ec=KI,lw=2,zorder=6)); yz(ax,x,y,a,10.5,color=KI,weight="bold",zorder=7)
CIZ["P61"]=(p61,(4.6,3.3))
o("deney_tasarimi","zor","Okul koridorunun köşesinde Kerem ile Nisa sık sık çarpışıyor. Öğrenci meclisi buraya bir ayna asmak istiyor. Koridorun kuş bakışı planında aynanın asılabileceği üç yer numaralanmıştır.",
[("**Aynanın asılacağı yeri ve ayna çeşidini belirleyiniz ve gerekçesini iki öğrencinin görüşü açısından yazınız.**","2 numaralı yer ve tümsek ayna. 2 numara köşenin tam karşısındadır; iki koridordan gelen de aynayı doğrudan görür. Tümsek ayna geniş alanı gösterdiği için iki koridor da görünür.",3,"2 numarayı seçme 1 puan, tümsek aynayı seçme 1 puan, yerin iki koridordan da görülmesini gerekçe yazma 1 puandır."),
("**Aynanın işe yarayıp yaramadığını anlamak için uygulanabilecek bir gözlem planı yazınız.**","Ayna asılmadan önce ve asıldıktan sonra aynı uzunlukta süre (örneğin birer hafta), aynı teneffüslerde köşedeki çarpışmalar sayılır, sayılar tabloya yazılıp karşılaştırılır.",3,"Önce ve sonra sayım yapma 1 puan, sürenin ya da teneffüslerin aynı tutulması 1 puan, sonuçların karşılaştırılması 1 puandır.")],"P61","Öğrenci köşeyi ve numaralı yerleri yalnız plandan alır.")

o("deney_tasarimi","orta","Pastacı Leman Hanım, parlak bir kepçenin iç yüzünde kendini bazen büyük ve düz, bazen küçük ve ters gördüğünü söylüyor. Oğlu Sarp, bunun kepçeyi yüze ne kadar yakın tuttuğuna bağlı olduğunu düşünüyor.",
[("**Sarp'ın düşüncesini sınanabilir bir hipotez olarak yazınız.**","Kepçenin iç yüzü yüze çok yakınken görüntü düz ve büyük olur, uzaklaştırılınca ters döner (ya da küçülür).",2,"\"Uzaklık görüntüyü etkiler\" diye yazıp nasıl etkileyeceğini söylemeyen cevap 1 puan alır."),
("**Bu hipotez için bağımsız, bağımlı ve kontrol değişkenlerini belirleyiniz.**","Bağımsız: kepçenin yüze uzaklığı. Bağımlı: görüntünün boyu ve yönü. Kontrol: aynı kepçe, kepçenin aynı yüzü (aynı ışık da kabul edilir).",3,"Her değişken türü için doğru örnek 1 puandır; bağımsız ile bağımlı değişken yer değiştirmişse yalnız kontrol değişkeni puan alır."),
("**Kepçenin dış yüzüyle aynı deney yapılsaydı elde edilecek sonucu tahmin ediniz.**","Dış yüz tümsek ayna gibidir; görüntü her uzaklıkta düz ve küçük olur.",2,"Görüntünün hep düz ya da hep küçük kalacağından yalnız birini yazan cevap 1 puan alır.")])

GEM["P63"]=("""One panel: a city street on a sunny day. A tall modern glass office tower stands on the right; its whole mirror-like glass front is curved inwards like a giant hollow bowl facing the street and the sun. On the pavement in front of it there is one very small, extremely bright patch of concentrated sunlight falling on a parked dark car; the plastic door mirror of the car looks softened and drooping, with a wisp of smoke. The rest of the street is in normal light. A few people keep away and point at the car. No text, no brand signs, no licence plate, no light beams drawn.""",[])
o("neden_sonuc","zor","Bir şehirde yeni yapılan camlı gökdelenin önüne park eden sürücüler, güneşli günlerde arabalarının plastik parçalarının eridiğini söylüyor. Caddenin öteki yerlerindeki arabalarda böyle bir sorun yok.",
[("**Gökdelenin ön yüzünün hangi ayna çeşidi gibi davrandığını iki kanıtla belirleyiniz.**","Çukur ayna gibi davranır. Ön yüzü içe doğru oyuktur ve Güneş ışığı caddede küçük, çok parlak bir bölgede toplanmıştır.",3,"\"Çukur ayna\" cevabı 1 puan, yüzeyin içe oyuk olması 1 puan, ışığın küçük bölgede toplanması 1 puandır."),
("**Binayı yıkmadan sorunu giderecek bir çözüm öneriniz ve nasıl işe yarayacağını açıklayınız.**","Camların önüne yatay güneş kırıcı paneller ya da mat filmler takılabilir. Böylece ışık yüzeyden toplu hâlde yansımaz, dağılır ya da engellenir ve caddede toplanmaz.",3,"Uygulanabilir bir çözüm 1 puan, ışığın dağılacağını ya da engelleneceğini yazma 1 puan, caddedeki parlak bölgenin kalkacağını belirtme 1 puandır."),
("**Aynı bina dışa bombeli yapılsaydı caddede oluşacak durumu tahmin ediniz.**","Bina tümsek ayna gibi ışığı dağıtırdı; küçük ve çok sıcak bir bölge oluşmazdı.",2,"Yalnız arabaların erimeyeceğini yazan cevap 1 puan, ışığın dağılacağını da ekleyen cevap 2 puan alır.")],"P63","Öğrenci binanın şeklini ve ışığın toplandığı yeri yalnız görselden alır.")

def p64(ax):
    bos(ax,(0,10.4),(-1.9,1.45))
    for i,(a,tr) in enumerate((("1","tumsek"),("2","cukur"),("3","duz"))): x=2.8+i*3.4; paralel(ax,x,0,tr,1.15,3.0,Lg=2.4,ciz=False,ys=(-.6,0,.6),eg=0); yz(ax,x-1,-1.65,a,13,weight="bold")
CIZ["P64"]=(p64,(5.8,2.1))
o("temsil_donusturme","orta","Işık sergisinin afişinde üç aynaya gelen paralel ışınlar çizilmiş, ama yansıyan ışınlar basımda silinmiş. Afiş yeniden hazırlanacak.",
[("**Her aynadan yansıyan ışınları çizerek afişi tamamlayınız.**","1'de ışınlar yansıdıktan sonra birbirinden uzaklaşır. 2'de ışınlar birbirine yaklaşıp bir bölgede toplanır. 3'te ışınlar birbirine paralel olarak geri döner.",3,"Her aynada ışınların genel yönünü (uzaklaşma, toplanma, paralel kalma) doğru gösterme 1 puandır; kesin açı ve toplanma noktası aranmaz."),
("**Her aynanın altına, bu özelliğinden yararlanılan ya da çeşidine uygun bir kullanım yeri yazınız.**","1 (tümsek): market güvenlik aynası, viraj aynası. 2 (çukur): güneş ocağı, el feneri, far, teleskop. 3 (düz): boy aynası, dikiz aynası.",3,"Her aynaya uygun bir kullanım yeri 1 puandır; çizimi yanlış olsa da aynanın çeşidine uyan yer kabul edilir.")],"P64","Öğrenci aynaların şeklini ve gelen ışınları yalnız çizimden alır.")

def p65(ax):
    bos(ax,(-2.6,2.6),(-1.3,1.3)); ax.add_patch(Rectangle((-2.4,-1.15),4.8,2.3,fc="#eef4f7",ec="#666",lw=3)); ax.add_patch(plt.Polygon([(-1.9,-1.05),(-1.9,.55),(-2.25,.1),(-2.3,.45),(-1.5,.95),(-.5,.95),(0,.75),(.5,.95),(1.5,.95),(2.3,.45),(2.25,.1),(1.9,.55),(1.9,-1.05)],fc="#ffe082",ec="#444",lw=1.5)); yaziciz(ax,0,-.15,"METE",-1,1,.7,"#1a237e")
CIZ["P65"]=(p65,(4.2,2.3))
o("cikarim","orta","Takım formasını deneyen bir öğrenci düz aynaya bakıyor ve göğsündeki yazıyı aynada böyle görüyor.",
[("**Formanın üzerindeki yazının gerçekte ne olduğunu yazınız ve aynada farklı görünmesinin nedenini açıklayınız.**","METE. Düz aynada görüntünün sağı ile solu yer değiştirmiş görünür, bu yüzden yazı ters yönde dizilir.",2,"Yazıyı doğru okuma 1 puan, sağ ile solun yer değiştirdiğini yazma 1 puandır."),
("**Yazıda, aynada biçimi değişen ve değişmeyen harfleri belirleyiniz.**","M ve T'nin biçimi değişmez, E'nin biçimi değişir. M ve T'nin sağ ve sol yarısı birbirinin aynısıdır, E'ninki değildir.",2,"Değişen harfi doğru yazma 1 puan, değişmeyen iki harfi birlikte doğru yazma 1 puandır."),
("**Aynada da aynı biçimde okunan, en az üç harfli bir sözcük üretiniz.**","ATA, AHA, OTO, TAT gibi hem harfleri simetrik hem tersten okunuşu aynı olan bir sözcük.",2,"Bütün harfleri aynada biçimini koruyan ama tersten okununca değişen sözcük (örneğin ATOM) 1 puan, iki koşulu da sağlayan sözcük 2 puan alır.")],"P65","Öğrenci yazının aynadaki biçimini yalnız görselden okur.")
