from ciz import *
KOD="FB.6.4.2"; AD="Işığın yansımasında gelen ışın, yansıyan ışın ve yüzeyin normali arasındaki ilişki ile ilgili kanıt kullanabilme"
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
def yansima(ax,m,i,r=None,L=2.2,c1=KI,c2=MA,sag=False,w=2.2,nor=1.9,na=90,yy=True):
    """m noktasında yansıma; i, r normalle açı (derece). sag: ışık sağdan gelir"""
    m=np.array(m,float); s=-1 if sag else 1; ayna(ax,m-[w,0],m+[w,0])
    if nor: normal(ax,m,nor,na)
    if i is not None: isin(ax,m+yon(90+s*i)*L,m,c1)
    if yy: isin(ax,m,m+yon(90-s*(i if r is None else r))*L,c2,yer=.65)
def ucgen(ax,x,y,ad): ax.add_patch(Circle((x,y),.13,fc="#222")); yz(ax,x+.33,y+.05,ad,11.5,weight="bold")
# ---- 1-25
def p01(ax):
    bos(ax,(-2.7,2.7),(-.65,2.5)); yansima(ax,(0,0),50,sag=True,L=2.4)
    yz(ax,0,2.15,"K",13,weight="bold"); yz(ax,2.08,1.62,"L",13,weight="bold"); yz(ax,-2.08,1.62,"M",13,weight="bold"); yz(ax,2.45,-.1,"N",13,weight="bold")
CIZ["P01"]=(p01,(4.6,2.6))
t("cikarim","görselli","KG9","kolay","Lazer ışığını aynaya tutan Ozan, ışığın izlediği yolu kâğıda çizip çizgilere harf veriyor. Şimdi açıölçerle yalnız gelme açısını ölçecek.\n\n**Ozan hangi iki çizginin arasındaki açıyı ölçmelidir?**",
["K ile L","K ile M","L ile M","L ile N"],
["K ile M arasındaki açı yansıma açısıdır; M, oku aynadan uzaklaşan yansıyan ışındır.","L ile M arasındaki açı, gelme ve yansıma açılarının toplamıdır.","L ile N arasındaki açı ışın ile ayna arasındadır; gelme açısı aynaya göre değil normale göre ölçülür."],
"Gelme açısı, gelen ışın ile normal arasındaki açıdır. Oku aynaya doğru olan L gelen ışındır; aynaya dik çizilen kesikli çizgi K normaldir. Bu yüzden K ile L'nin arası ölçülür. M yansıyan ışın, N ise ayna yüzeyidir.","P01","Öğrenci okların yönünü ve normali yalnız çizimden belirler.",d=0)

def p02(ax):
    bos(ax,(-3.1,3.1),(-.5,3.1)); th=np.linspace(0,np.pi,200); ax.fill(2.6*np.cos(th),2.6*np.sin(th),color="#f7f4e6"); ax.plot(2.6*np.cos(th),2.6*np.sin(th),color="#777",lw=1.2)
    for a in range(0,181,10):
        u=yon(a); ax.plot([2.6*u[0],2.42*u[0]],[2.6*u[1],2.42*u[1]],color="#555",lw=1)
        if a%30==0 : yz(ax,2.18*u[0],2.18*u[1]+(.13 if a in(0,180) else 0),str(abs(90-a)),9.5)
    ayna(ax,(-2.9,0),(2.9,0)); normal(ax,(0,0),1.95); isin(ax,yon(130)*2.6,(0,0))
    for ad,a in (("K",70),("L",50),("M",40),("N",20)): u=yon(a); ax.add_patch(Circle(2.6*u,.08,fc="k")); yz(ax,2.86*u[0],2.86*u[1],ad,12,weight="bold")
CIZ["P02"]=(p02,(5,3))
t("veri_yorumlama","görselli","KG12","kolay","Sena, düz aynanın üstüne bir açıölçer yerleştiriyor. Normali açıölçerin 0 çizgisine getiriyor ve aynaya tek bir ışın gönderiyor. Yansıyan ışını henüz çizmemiş.\n\n**Yansıyan ışın açıölçerin hangi işaretinden geçer?**",
["K","L","M","N"],
["K normalle 20° yapar; gelen ışın ise normalle 40° yapmaktadır, açılar eşit olmaz.","M normalle 50° yapar; 40 sayısını normalden değil aynadan başlayarak okur.","N aynaya 20° uzaklıktadır, normalle 70° yapar; gelme açısı ile ilgisi yoktur."],
"Açıölçerde normal 0'da olduğu için açılar normalden okunur. Gelen ışın solda 40 çizgisindedir. Yansıma açısı gelme açısına eşit olduğundan yansıyan ışın normalin öteki tarafında, yine 40 çizgisinden geçer; burada L işareti vardır.","P02","Öğrenci gelme açısını açıölçerden okur; açı metinde verilmez.",d=1)

def p03(ax):
    bos(ax,(-3,3),(-.5,2.4)); yansima(ax,(0,0),65,L=2.5,w=2.7); aci(ax,(0,0),1.0,155,180,"25°",rt=1.42); dik(ax,(0,0),.2); aci(ax,(0,0),.7,25,90,"?",MA,rt=1.0,fs=14)
CIZ["P03"]=(p03,(4.8,2.4))
t("cikarim","görselli","KG15","orta","Bilim şenliğinde lazer düzeneği kuran Tolga, ışının aynayla yaptığı açıyı ölçüp çizimine yazıyor. Ziyaretçilere yansıma açısını soracak.\n\n**Tolga'nın soru işareti koyduğu açı kaç derecedir?**",
["25°","50°","65°","130°"],
["Işın ile ayna arasındaki 25°'yi gelme açısı sanır; gelme açısı normalle ölçülür.","25°'yi iki katına çıkarır; böyle bir kural yoktur, yansıma açısı gelme açısına eşittir.","Gelen ve yansıyan ışınların arasındaki açıyı (65° + 65°) bulur; soru yalnız normalle olan açıyı ister."],
"Normal aynaya diktir, yani aynayla 90° yapar. Gelen ışın aynayla 25° yaptığına göre normalle yaptığı açı 90 − 25 = 65°'dir. Yansıma açısı gelme açısına eşit olduğundan soru işaretli açı da 65°'dir.","P03","Öğrenci 25°'nin ayna ile ışın arasında olduğunu yalnız çizimden görür.",d=2)

def p04(ax):
    bos(ax,(-.3,9.2),(-.5,5.3)); kareli(ax,0,9,0,5); ayna(ax,(0,0),(9,0)); isin(ax,(1,4),(4,0)); ax.add_patch(Rectangle((.6,3.85),.5,.32,fc="#455a64")); yz(ax,1,4.5,"lazer",10)
    for x,y,a in ((7,4,"K"),(6,4,"L"),(8,3,"M"),(8,2,"N")): ucgen(ax,x,y,a)
CIZ["P04"]=(p04,(5,3))
t("cikarim","görselli","KG16","orta","Lunaparktaki ışık oyununda lazer, yerdeki düz aynaya yandaki kareli plandaki gibi sabitlenmiş. Oyuncu balonunu, yansıyan ışının üzerinden geçeceği noktaya koyarsa balon patlıyor. Karelerin hepsi eşittir.\n\n**Oyuncu balonu hangi noktaya koymalıdır?**",
["K","L","M","N"],
["L'ye giden ışın 4 kare yükselirken 2 kare sağa gider; normalle yaptığı açı gelme açısından küçük olur.","M'ye giden ışın 3 kare yükselirken 4 kare sağa gider; yükselme ile ilerlemeyi yer değiştirir.","N'ye giden ışın aynaya çok yakındır; normalle yaptığı açı gelme açısından büyük olur."],
"Gelen ışın aynaya inerken 4 kare aşağı, 3 kare sağa gitmiştir. Yansıma açısı gelme açısına eşit olduğundan yansıyan ışın da 4 kare yukarı çıkarken 3 kare sağa gider. Işığın değdiği noktadan 3 kare sağda ve 4 kare yukarıda K vardır.","P04","Öğrenci ışının eğimini ve noktaların yerini yalnız kareli plandan sayar.",d=0)

CIZ["P05"]=tab(["Ölçüm","Gelme açısı","Yansıma açısı"],[["1","20°","20°"],["2","35°","35°"],["3","50°","40°"],["4","65°","65°"]],(4.8,2.1))
t("hata_bulma","tablolu","KG4","zor","Zehra, yansıma deneyindeki dört ölçümünü tabloya yazıyor. Düzeneği hiç bozulmamış, lazer ve ayna sağlam. Yalnız bir ölçümün yansıma kanununa uymadığını görünce açıölçeri nasıl okuduğunu düşünüyor.\n\n**Zehra'nın hatalı ölçümde yaptığı yanlış hangisi olabilir?**",
["Yansıyan ışının normalle değil aynayla yaptığı açıyı okumuştur.","Yansıyan ışın yerine gelen ışının normalle yaptığı açıyı okumuştur.","Gelen ışın ile yansıyan ışın arasındaki açının tamamını okumuştur.","Aynaya gelen ışını normalin üzerinden dik olarak göndermiştir."],
["Gelen ışının normalle açısı 50°'dir; onu okusaydı tabloya 40° değil 50° yazardı.","İki ışın arasındaki açı 100° olurdu; tabloda böyle bir değer yoktur.","Dik gönderseydi gelme açısı 0° olurdu; oysa 3. ölçümde 50° yazılmıştır."],
"3. ölçümde gelme açısı 50°, yansıma açısı 40° yazılmıştır; kanuna göre ikisi de 50° olmalıdır. Yansıyan ışın normalle 50° yapıyorsa aynayla 90 − 50 = 40° yapar. Demek ki Zehra açıyı normalden değil aynadan başlayarak okumuştur.","P05","Öğrenci hatalı ölçümü ve 40° değerini yalnız tablodan bulur.")

def p06(ax):
    bos(ax,(0,12.4),(-1.5,3)); 
    for i in range(4):
        x=.75+i*3.05; ax.plot([x,x,x+2.1],[2.3,0,0],color="k",lw=1.3)
        for v in (30,60): ax.plot([x-.07,x+.07],[v/30]*2,color="k",lw=1); yz(ax,x-.35,v/30,str(v),9); yz(ax,x+v/30,-.27,str(v),9); ax.plot([x+v/30]*2,[-.07,.07],color="k",lw=1)
        q=np.array([0,30,60])/30; y=[q,2-q,q*0+1,q/2][i]; ax.plot(x+q,y,color=MA,lw=2.2)
        yz(ax,x+1,-1.05,f"{i+1}",12.5,weight="bold")
    yz(ax,6.2,2.8,"Dikey eksen: yansıma açısı (°)   Yatay eksen: gelme açısı (°)",9.5)
CIZ["P06"]=(p06,(6,2.2))
t("veri_yorumlama","grafikli","KG7","kolay","Kaan, aynaya farklı açılarla ışın gönderip yansıma açılarını ölçüyor. Arkadaşları onun verisi sanılan dört ayrı grafik çiziyor.\n\n**Yansıma kanununa uyan ölçümlerin grafiği hangisidir?**",
["1","2","3","4"],
["2. grafikte gelme açısı büyürken yansıma açısı küçülür; oysa iki açı birlikte büyür.","3. grafikte yansıma açısı hep 30°'dir; gelme açısı değişince yansıma açısı da değişmelidir.","4. grafikte 60° gelme açısına 30° yansıma açısı karşılık gelir; açılar eşit değildir."],
"Yansıma kanununa göre gelme açısı her zaman yansıma açısına eşittir. 1. grafikte 30° gelme açısına 30°, 60° gelme açısına 60° yansıma açısı karşılık gelir. Öteki grafiklerde en az bir gelme açısında iki değer birbirinden farklıdır.","P06","Öğrenci açı çiftlerini yalnız grafiklerden okur.",d=0)

t("model","bağlam","KG12","orta","Antrenör, yansıma kanununu masa hokeyi diskiyle anlatıyor. Disk ışığı, masanın kenarı aynayı temsil ediyor. Disk kenara çarptığı açıyla geri dönüyor.\n\n**Bu model ışığın hangi özelliğini doğru <u>göstermez</u>?**",
["Işığın yansırken yavaşlamadan yoluna devam etmesini","Işığın kenara çarpınca yön değiştirmesini","Işığın kenara eğik gelince eğik dönmesini","Işığın kenara dik gelince aynı yoldan dönmesini"],
["Disk de kenara çarpınca yön değiştirir; model bu özelliği doğru gösterir.","Disk eğik gelince normalin öteki tarafına eğik gider; model burada ışığa benzer.","Disk kenara dik gelirse geldiği yoldan döner; ışık da aynaya dik gelince böyle davranır."],
"Bir model gerçeğin her özelliğini gösteremez. Disk, kenara çarpınca ve masada kayarken yavaşlar, sonunda durur. Işık ise aynadan yansıdıktan sonra yavaşlayıp durmaz. Çarpma açısı, yön değiştirme ve dik gelince geri dönme modelde de vardır.")

def p08(ax):
    bos(ax,(-.5,5.4),(-.4,4.3)); ayna(ax,(0,0),(5,0)); ayna(ax,(0,0),(0,4.1),yan=1)
    a=np.array([1.9,0]); b=np.array([0,1.9*np.tan(np.radians(60))]); g=yon(60)
    isin(ax,a+g*3.6,a); normal(ax,a,2.6); aci(ax,a,1.2,60,90,"30°",rt=1.6)
    isin(ax,a,b,MA); normal(ax,b,1.9,0); aci(ax,b,.6,-60,0,"?",rt=.95,fs=14)
    yz(ax,4.4,.35,"1. ayna",10.5); yz(ax,.75,3.95,"2. ayna",10.5)
CIZ["P08"]=(p08,(4,3.1))
t("cikarim","görselli","KG16","zor","Müzedeki ışık heykelinde iki düz ayna birbirine dik olarak yerleştirilmiş. Işın önce 1. aynaya, oradan yansıyıp 2. aynaya geliyor. Çizimdeki kesikli çizgiler aynaların normalleridir.\n\n**Işının 2. aynaya gelme açısı kaç derecedir?**",
["30°","45°","60°","90°"],
["Birinci aynadaki açının değişmeden sürdüğünü sanır; ikinci aynanın normali farklı yöndedir.","İki ayna dik olduğu için açının 90°'nin yarısı olacağını düşünür; açı gelen ışına bağlıdır.","Aynaların arasındaki açıyı gelme açısı sanır; gelme açısı ışın ile normal arasındadır."],
"1. aynada gelme açısı 30° olduğundan yansıma açısı da 30°'dir. Yansıyan ışın 1. aynayla 90 − 30 = 60° yapar. 2. aynanın normali 1. aynaya paraleldir; bu yüzden ışın bu normalle de 60° yapar. 2. aynaya gelme açısı 60°'dir.","P08","Öğrenci aynaların konumunu ve 30°'lik açıyı yalnız çizimden alır.",d=2)

def p09(ax):
    bos(ax,(-1,9.2),(-.5,6.2)); ayna(ax,(0,0),(8,0)); normal(ax,(4,0),5.6)
    for y,n in ((1.6,"3"),(3.3,"2"),(5,"1")): isin(ax,(0,y),(4,0),KI,1.4,.35); ax.add_patch(Circle((0,y),.2,fc="#ffd54f",ec="k")); yz(ax,-.55,y,n,12,weight="bold")
    ax.add_patch(Rectangle((8,0),.18,6,fc="#eceff1",ec="k"))
    for y,n in ((1.6,"M"),(3.3,"L"),(5,"K")): ax.add_patch(Circle((8,y),.12,fc="k")); yz(ax,8.6,y,n,12,weight="bold")
CIZ["P09"]=(p09,(4.8,3.1))
t("gozlem_yorumlama","görselli","KG5","orta","Rasathane sergisinde bir lamba direkte aşağı yukarı hareket ettirilebiliyor. Lambadan çıkan ince ışın hep aynı noktada aynaya çarpıyor, sonra sağdaki perdede bir ışıklı nokta oluşturuyor. Lamba 3 numaralı yerden 1 numaralı yere çıkarılıyor.\n\n**Bu sırada gelme açısı ve ışıklı nokta nasıl değişir?**",
["Gelme açısı küçülür, nokta M'den K'ye çıkar.","Gelme açısı büyür, nokta M'den K'ye çıkar.","Gelme açısı küçülür, nokta K'den M'ye iner.","Gelme açısı büyür, nokta K'den M'ye iner."],
["Işın ile ayna arasındaki açının büyümesine bakar; normalle yapılan açı ise küçülmektedir.","Lamba yükselince yansıyan ışının aşağı ineceğini sanır; iki ışın normalle eşit açı yapar.","Hem açıyı aynadan ölçer hem de noktanın lambaya ters yönde gideceğini düşünür."],
"Lamba yükselince gelen ışın normale yaklaşır, yani gelme açısı küçülür. Yansıma açısı da aynı kadar küçülür ve yansıyan ışın normale yaklaşır. Lamba 3'teyken nokta M'de, 1'deyken aynı yükseklikteki K'dedir; nokta yukarı çıkar.","P09","Öğrenci lambanın ve ışıklı noktaların yerini yalnız çizimden okur.")

def p10(ax):
    bos(ax,(0,13),(-1.15,2.2)); X=[1.55,4.85,8.15,11.45]
    yansima(ax,(X[0],0),45,20,1.9,w=1.35,nor=1.8); yansima(ax,(X[1],0),45,45,1.9,w=1.35,nor=1.8)
    yansima(ax,(X[2],0),25,-55,1.9,w=1.35,nor=1.8); yansima(ax,(X[3],0),45,75,1.9,w=1.35,nor=1.8)
    for i,x in enumerate(X): yz(ax,x,-.75,str(i+1),13,weight="bold")
CIZ["P10"]=(p10,(6,1.7))
t("gozlem_yorumlama","görselli","KG8","kolay","Dört öğrenci tahtaya çıkıp düz aynada yansımayı çiziyor. Kesikli çizgi normal, kırmızı ok gelen ışın, mavi ok yansıyan ışındır.\n\n**Hangi öğrencinin çizimi yansıma kanununa uygundur?**",
["1","2","3","4"],
["1. çizimde yansıyan ışın normale çok yakındır; yansıma açısı gelme açısından küçük çizilmiştir.","3. çizimde iki ışın normalin aynı tarafındadır; yansıyan ışın öteki tarafta olmalıdır.","4. çizimde yansıyan ışın aynaya çok yakındır; yansıma açısı gelme açısından büyüktür."],
"Yansıyan ışın, normalin gelen ışına göre öteki tarafında olmalı ve normalle aynı açıyı yapmalıdır. Bu iki koşul yalnız 2. çizimde birlikte sağlanır. 1 ve 4'te açılar eşit değildir, 3'te ise ışınlar normalin aynı tarafındadır.","P10","Öğrenci ışınların konumunu ve açılarını yalnız çizimlerden karşılaştırır.",d=1)

def p11(ax):
    bos(ax,(-3,3),(-.5,2.5)); yansima(ax,(0,0),55,L=2.6,w=2.7); aci(ax,(0,0),1.0,145,180,"35°",rt=1.42); dik(ax,(0,0),.2)
CIZ["P11"]=(p11,(4.6,2.4))
t("onculu","öncüllü","KG3","orta","Gölge oyunu sahnesinde perdeyi aydınlatan ışın önce yerdeki aynaya çarpıyor. Teknisyen ışının aynayla yaptığı açıyı planına yazıyor.\n\n**Plandaki yansımayla ilgili**\nI. Gelme açısı 55°'dir.\nII. Yansıyan ışın aynayla 35°'lik açı yapar.\nIII. Gelen ışın ile yansıyan ışın arasındaki açı 70°'dir.\n**ifadelerinden hangileri doğrudur?**",
["Yalnız I","Yalnız III","I ve II","II ve III"],
["II'yi gözden kaçırır; yansıma açısı da 55° olduğundan yansıyan ışın aynayla 90 − 55 = 35° yapar.","35°'yi gelme açısı sanıp iki katını alır; oysa gelme açısı normalle ölçülür ve 55°'dir.","III yanlıştır; iki ışın arasındaki açı 55 + 55 = 110°'dir, 70° değildir."],
"Işın aynayla 35° yaptığına göre normalle 90 − 35 = 55° yapar; I doğrudur. Yansıma açısı da 55°'dir, bu yüzden yansıyan ışın aynayla 35° yapar; II doğrudur. İki ışın arasındaki açı 55 + 55 = 110° olduğundan III yanlıştır.","P11","Öğrenci 35°'nin hangi iki çizgi arasında olduğunu yalnız çizimden görür.",d=2)

GEM["P12"]=("""Two panels side by side: the same classroom table with the same experiment set-up seen from slightly above. On the table: a white sheet of paper, a small rectangular flat mirror standing upright on the paper, a small black light box pointing at the mirror. LEFT panel: curtains are open, bright sunlight floods the table, the whole paper is brightly lit and the thin light beam cannot be seen on the paper at all. RIGHT panel: curtains are closed, the room is dark, and on the paper a thin bright line goes from the light box to the mirror and another thin bright line goes away from the mirror, forming a clear V shape. No people, no numbers, no protractor.""",["1. düzenek","2. düzenek"])
t("deney_tasarimi","görselli","KG11","kolay","Bir grup, aynaya gelen ve aynadan yansıyan ışınların yolunu kalemle kâğıda çizecek. Aynı malzemeleri aynı sınıfta iki farklı koşulda deniyorlar.\n\n**Grubun çizimi yapabileceği düzenek ve bunun nedeni hangisidir?**",
["2. düzenek; ortam karanlık olduğu için ışınların izi kâğıtta görülüyor.","1. düzenek; ortam aydınlık olduğu için ışınların izi kâğıtta görülüyor.","2. düzenek; ortam karanlık olduğu için ayna ışığı yansıtmıyor.","1. düzenek; ortam aydınlık olduğu için ayna ışığı daha az yansıtıyor."],
["1. düzenekte Güneş ışığı kâğıdın her yerini aydınlatmış, ışınların izi seçilmez olmuştur.","2. düzenekte aynadan ayrılan ikinci bir çizgi vardır; ayna ışığı yansıtmaktadır.","1. düzenekte iz görülmediği için çizim yapılamaz; aynanın yansıtması da azalmamıştır."],
"Işınların yolunu çizebilmek için izlerinin kâğıtta görülmesi gerekir. 1. düzenekte Güneş ışığı bütün kâğıdı aydınlatır, izler kaybolur. 2. düzenekte perdeler kapalıdır; aynaya gelen ve aynadan ayrılan iki parlak çizgi açıkça görülür.","P12","Öğrenci ışın izlerinin hangi düzenekte göründüğünü yalnız görselden alır.")

CIZ["P13"]=tab(["Grup","1. ölçüm","2. ölçüm","3. ölçüm"],[["K","29°","31°","30°"],["L","36°","36°","35°"],["M","22°","38°","30°"],["N","30°","30°","31°"]],(4.8,2.1))
t("veri_yorumlama","tablolu","KG3","zor","Dört grup, aynaya 30° gelme açısıyla ışın gönderip yansıma açısını üçer kez ölçüyor. Öğretmen, L grubunun ölçümlerinin birbirine çok yakın olduğunu ama düzeneğinin kontrol edilmesi gerektiğini söylüyor.\n\n**Öğretmenin bu uyarısının gerekçesi nedir?**",
["Üç ölçüm de 30°'den aynı yönde ve benzer miktarda uzaktır.","Üç ölçüm birbirinden çok farklıdır, ortak bir değer vermez.","Üç ölçüm 30°'ye en yakın sonuçları veren gruba aittir.","Üç ölçüm yansıma açısının sabit olmadığını kanıtlamaktadır."],
["Birbirinden çok farklı ölçümler M grubundadır (22°, 38°, 30°); L'nin değerleri yakındır.","30°'ye en yakın değerler K ve N gruplarındadır; L yaklaşık 6° uzaktadır.","K ve N grupları 30° dolayında sonuç bulmuştur; tek grubun sapması kanunu çürütmez."],
"L'nin ölçümleri 36°, 36° ve 35°'dir; birbirine yakındır ama hepsi beklenen 30°'den 5-6° büyüktür. Hatanın hep aynı yönde olması, açıölçerin ya da aynanın kaymış olabileceğini düşündürür. K ve N grupları aynı deneyde 30° dolayında sonuç bulmuştur.","P13","Öğrenci grupların ölçümlerini yalnız tablodan karşılaştırır.")

t("varsayim","bağlam","KG5","orta","Mağarada ölçüm yapan bir ekip, lazerli uzaklıkölçerin ışınını karşıdaki düz aynaya tutuyor. Aynadan dönen ışın, tam olarak lazerin çıktığı deliğe geri geliyor.\n\n**Bu ışının aynaya gelme açısı kaç derecedir?**",
["0°","45°","90°","180°"],
["45°'lik gelme açısında yansıyan ışın gelen ışından 90° ayrılır, lazere geri dönmez.","Işının aynayla yaptığı 90°'lik açıyı gelme açısı sanır; gelme açısı normalle ölçülür.","Işının dönüp ters yöne gitmesini 180° diye yorumlar; bu, gelme açısının tanımı değildir."],
"Işın geldiği yoldan geri dönüyorsa normal üzerinden gelmiştir. Gelme açısı, gelen ışın ile normal arasındaki açıdır; ışın normalle çakıştığı için bu açı 0°'dir. Işının aynayla yaptığı açı ise 90°'dir.",d=0)

def p15(ax):
    bos(ax,(-.2,14.6),(-1.2,5.6))
    for i,(ad,u,a) in enumerate((("K","/","/"),("L","/","\\"),("M","\\","/"),("N","\\","\\"))):
        x=1.3+i*3.6
        ax.plot([x+1.4,x-.6,x-.6,x-1.2],[5,5,1.2,1.2],color="k",lw=1.5); ax.plot([x+1.4,x+.6,x+.6,x-1.2],[3.8,3.8,0,0],color="k",lw=1.5)
        for y,s in ((4.4,u),(.6,a)):
            k=1 if s=="/" else -1; ax.plot([x-.42*k,x+.42*k],[y-.42,y+.42],color="#1565c0",lw=4)
        ax.add_patch(Circle((x-1.0,.6),.17,fc="k")); yz(ax,x,-.7,ad,13,weight="bold")
        ax.annotate("",(x+1.0,4.4),(x+1.95,4.4),arrowprops=dict(arrowstyle="-|>",color=KI,lw=1.7,mutation_scale=12))
CIZ["P15"]=(p15,(6,2.8))
t("model","görselli","KG16","orta","Öğrenciler karton kutudan periskop yapıyor. Mavi çizgiler düz aynaları, siyah nokta bakan kişinin gözünü, kırmızı ok karşıdaki ağaçtan gelen ışığı gösteriyor.\n\n**Hangi periskoptan bakan kişi ağacı görebilir?**",
["K","L","M","N"],
["Üst ayna ışığı aşağı indirir ama alt ayna onu sağa, gözün tersine yansıtır.","Üst ayna ışığı aşağı değil yukarı yansıtır; ışık alt aynaya hiç ulaşmaz.","Alttaki aynanın eğiminin de üst aynanınkinin de yanlış olduğunu fark etmez; ışık yukarı gider."],
"Işık sağdan gelip üst aynaya çarpar; aşağı inmesi için üst aynanın sağa doğru yükselen eğimde olması gerekir. Bu koşul K ve L'de vardır. Aşağı inen ışığı soldaki göze gönderen alt ayna da aynı eğimde olmalıdır; iki ayna yalnız K'de birbirine paraleldir.","P15","Öğrenci aynaların eğimini ve gözün yerini yalnız çizimden alır.",d=0)

def p16(ax):
    bos(ax,(-.3,8.9),(-1,5.3)); kareli(ax,0,8,0,5); ax.plot([0,8],[0,0],color="#333",lw=1.5)
    ax.add_patch(Rectangle((.6,1.8),.5,.4,fc="#455a64")); yz(ax,1,2.65,"lazer",10); ax.add_patch(Rectangle((6.85,3.75),.3,.5,fc="#ffb300",ec="k")); yz(ax,7,4.62,"alıcı",10)
    for x,a in ((2,"K"),(3,"L"),(4,"M"),(5,"N")): ax.add_patch(Circle((x,0),.12,fc="k")); yz(ax,x,-.55,a,12,weight="bold")
CIZ["P16"]=(p16,(4.8,3.2))
t("karar","görselli","KG13","zor","Kuyumcu dükkânının alarmında lazer ışını yerdeki küçük bir düz aynadan yansıyıp duvardaki alıcıya ulaşmalı. Teknisyen odanın yandan görünüşünü kareli kâğıda çiziyor. Ayna, zemine yatık olarak dört noktadan birine konabilir.\n\n**Işının alıcıya ulaşması için ayna nereye konmalıdır?**",
["K","L","M","N"],
["K'de gelen ışın 2 kare inerken 1 kare gider; aynı eğimle yansırsa alıcının solundan ve üstünden geçer.","Lazer ile alıcının tam ortasını seçer; bu yalnız ikisi aynı yükseklikteyken doğru olurdu.","N'de gelen ışın aynaya çok yatık gelir; yansıyan ışın alıcının altından geçer."],
"Gelen ve yansıyan ışın normalle eşit açı yapmalıdır. L'de ışın lazerden 2 kare aşağı, 2 kare sağa gelir. L'den alıcıya ise 4 kare yukarı, 4 kare sağa gidilir. İki ışında da yükseklik ile yatay uzaklık eşittir, yani açılar eşittir.","P16","Öğrenci lazerin, alıcının ve noktaların yerini yalnız kareli plandan sayar.",d=1)

GEM["P17"]=("""Two panels side by side, same sunny room, same boy sitting at a desk near a window on the left, same viewpoint. He wears a wristwatch with a shiny flat glass on his left wrist. Sunlight enters through the window from the left in both panels, sun position unchanged. LEFT panel: his forearm lies flat on the desk, the watch glass faces straight up; a small bright round spot of light is on the ceiling just above the desk. RIGHT panel: he has turned his wrist so the watch glass is tilted to the right; the bright round spot is now on the right-hand wall, much lower than the ceiling. The boy looks at the spot. No arrows, no visible light beams, no numbers on the watch.""",["1. an","2. an"])
t("neden_sonuc","görselli","KG17","kolay","Güneşli bir sabah Ada'nın kardeşi, masada otururken odada küçük, parlak bir ışık lekesi fark ediyor. Bir süre sonra leke başka bir yere geçiyor. Bu sırada Güneş'in konumu neredeyse hiç değişmemiştir.\n\n**Lekenin yer değiştirmesine ne yol açmıştır?**",
["Saat camının eğiminin değişmesi","Güneş ışığının geliş yönünün değişmesi","Duvarın ışığı daha çok yansıtması","Saat camının ışık üretmeye başlaması"],
["Pencere ve Güneş aynı yerdedir; kökte de Güneş'in konumunun değişmediği söylenmiştir.","Duvar ve tavan değişmemiştir; leke onlara dışarıdan ulaşan ışıkla oluşur.","Saat camı ışık kaynağı değildir; Güneş'ten gelen ışığı yansıtmaktadır."],
"Leke, Güneş ışığının saat camından yansımasıyla oluşur. 1. anda bilek düz, 2. anda çevrilmiştir; camın eğimi değişince normali de değişir. Gelme ve yansıma açıları yeni normale göre oluştuğundan ışık tavana değil duvara gider.","P17","Öğrenci bileğin ve saat camının nasıl değiştiğini yalnız görselden alır.")

t("onculu","öncüllü","KG18","kolay","Beren, deney kâğıdına aynadan yukarı doğru kesikli bir çizgi çizip yanına \"normal\" yazıyor. Kardeşi bunun ne olduğunu soruyor. Beren üç şey söylüyor.\nI. Işının aynaya çarptığı noktadan çizilir.\nII. Aynanın yüzeyine diktir.\nIII. Lazerden çıkan ikinci bir ışındır.\n\n**Beren'in söylediklerinden hangileri doğrudur?**",
["Yalnız I","I ve II","II ve III","I, II ve III"],
["Normalin aynaya dik olması da onun temel özelliğidir; II de doğrudur.","III yanlıştır; normal bir ışık ışını değildir, çizimde yardımcı olan bir çizgidir.","III'ü de doğru sayar; kâğıttaki kesikli çizgi lazerden çıkmaz, kalemle çizilir."],
"Normal, ışının yüzeye çarptığı noktadan yüzeye dik çizilen yardımcı çizgidir; I ve II doğrudur. Gerçek bir ışın değildir, bu yüzden kesikli çizilir; III yanlıştır. Gelme ve yansıma açıları bu çizgiye göre ölçülür.",d=1)

def p19(ax):
    x=[0,10,20,30,40,50,60,70,80,90]; ax.plot([0,90],[90,0],color="k",lw=1.8); ax.plot([10,30,50,70],[80,60,40,20],"o",color="k"); ax.set_xticks(x); ax.set_yticks(x); ax.set_xlim(0,92); ax.set_ylim(0,92)
    eksen(ax,"Gelme açısı (derece)","Yansıyan ışının aynayla\nyaptığı açı (derece)")
CIZ["P19"]=(p19,(4.8,3.3))
t("veri_yorumlama","grafikli","KG7","orta","Doruk, yansıyan ışının normalle yaptığı açıyı ölçmek yerine aynayla yaptığı açıyı ölçüyor. Farklı gelme açılarında bulduğu değerleri grafiğe işleyip noktaları birleştiriyor.\n\n**Doruk'un grafiğinde dikey eksende 30° okunan durumda yansıma açısı kaç derecedir?**",
["30°","45°","60°","120°"],
["Dikey eksendeki değeri yansıma açısı sanır; o değer ışın ile ayna arasındaki açıdır.","İki eksenin eşit olduğu noktayı okur; bu noktada dikey eksende 45° yazar.","Gelen ve yansıyan ışınlar arasındaki açıyı bulur; yansıma açısı bunun yarısıdır."],
"Grafikte dikey eksende 30°'ye yatay eksende 60°'lik gelme açısı karşılık gelir. Yansıma açısı gelme açısına eşit olduğundan 60°'dir. Doruk'un ölçtüğü 30° ise yansıyan ışının aynayla yaptığı açıdır; 60 + 30 = 90 olması bunu doğrular.","P19","Öğrenci 30°'ye karşılık gelen gelme açısını yalnız grafikten okur.",d=2)

def p20(ax):
    bos(ax,(-.2,13),(-.9,3.6)); P=np.array([[0,.2],[1.3,1.0],[3.7,.3],[5.4,.3],[7.6,.3],[9.2,.3],[11.6,1.0],[12.8,.3]]); yuz(ax,P,.35)
    for (a,b) in ((P[1],P[2]),(P[3],P[4]),(P[5],P[6])):
        m=(a+b)/2; e=(b-a)/np.hypot(*(b-a)); n=np.array([-e[1],e[0]]); na=np.degrees(np.arctan2(n[1],n[0])); d=yon(-50); r=d-2*np.dot(d,n)*n; ra=np.degrees(np.arctan2(r[1],r[0]))
        normal(ax,m,2.3,na); isin(ax,m-d*2.6,m); isin(ax,m,m+r*2.3,MA,yer=.7); aci(ax,m,1.0,na,130,c=KI); aci(ax,m,.85,ra,na,c=MA)
CIZ["P20"]=(p20,(6,2.4))
t("cikarim","uzun şıklı","KG14","zor","Bir optik mühendisi, gözle düz görünen mat bir levhanın çok büyütülmüş kesitini çiziyor. Levhaya paralel üç ışın gönderiyor. Kesikli çizgiler, ışınların çarptığı yerlerin normalleridir.\n\n**Çizim, dağınık yansıma hakkında hangi sonuca götürür?**",
["Normaller farklı yönlerde olduğu için ışınlar dağılır; her ışında gelme ve yansıma açıları eşittir.","Normaller farklı yönlerde olduğu için ışınlar dağılır; hiçbir ışında gelme ve yansıma açıları eşit değildir.","Normaller birbirine paralel olduğu için ışınlar dağılır; her ışında gelme ve yansıma açıları eşittir.","Normaller birbirine paralel olduğu için ışınlar paralel yansır; gelme ve yansıma açıları eşit değildir."],
["Her noktada kırmızı ve mavi ışının normalle yaptığı açılar eşit çizilmiştir; kanun burada da geçerlidir.","Kesikli çizgiler üç noktada farklı yönlere bakar; paralel olsalardı ışınlar da paralel yansırdı.","Hem normaller farklı yönlerdedir hem de yansıyan ışınlar paralel değildir."],
"Levhanın küçük bölgeleri farklı eğimdedir, bu yüzden normalleri farklı yönlere bakar. Üç noktanın her birinde ışın kendi normaline göre eşit açıyla yansımıştır. Paralel gelen ışınların dağılması kanunun bozulmasından değil, normallerin farklı olmasındandır.","P20","Öğrenci normallerin yönünü ve açıların eşitliğini yalnız çizimden görür.")

CIZ["P21"]=tab(["Kart","Kavram","Kartın arkasındaki açıklama"],[["1","Gelme noktası","Işının aynaya çarptığı yer"],["2","Normal","Yansıyan ışın ile aynaya\ndik çizgi arasındaki açı"],["3","Gelme açısı","Gelen ışın ile aynaya\ndik çizgi arasındaki açı"],["4","Yansıma açısı","Çarpma noktasında\naynaya dik olan çizgi"]],(5.6,3),10,[.12,.3,.58])
t("hata_bulma","tablolu","KG4","kolay","Kavram oyunu hazırlayan Pınar, kartların önüne kavramları, arkasına açıklamalarını yazıyor. İki kartın açıklamasını birbirine karıştırıyor.\n\n**Pınar hangi kartların açıklamalarını değiştirmelidir?**",
["1 ve 2","1 ve 3","2 ve 4","3 ve 4"],
["1. kart doğrudur; gelme noktası ışının aynaya çarptığı yerdir.","İki kart da doğrudur; gelme açısı gelen ışın ile dik çizgi (normal) arasındadır.","3. kart doğrudur; yalnız 4. kartın açıklaması yanlış kavramın altındadır."],
"Normal bir açı değil, çarpma noktasında aynaya dik olan çizgidir; bu açıklama 4. karttadır. Yansıma açısı ise yansıyan ışın ile normal arasındaki açıdır; bu açıklama 2. karttadır. 2 ve 4. kartların açıklamaları yer değiştirmelidir.","P21","Öğrenci kavram ile açıklama eşleşmelerini yalnız kartlardan okur.",d=2)

t("varsayim","bağlam","KG5","zor","Lazer gösterisinde bir ışın düz aynaya 40° gelme açısıyla geliyor. Işık teknisyeni lazeri, gelen ışın normale 10° yaklaşacak biçimde çeviriyor. Ayna hiç hareket etmiyor.\n\n**Gelen ışın ile yansıyan ışın arasındaki açı nasıl değişir?**",
["10° küçülür","20° küçülür","10° büyür","20° büyür"],
["Yalnız gelme açısının değiştiğini düşünür; yansıma açısı da 10° küçülür.","Normale yaklaşmayı açının büyümesi sanır, yansıma açısındaki değişimi de hesaba katmaz.","İki açının birlikte değiştiğini bilir ama normale yaklaşan ışının açısının küçüldüğünü gözden kaçırır."],
"Başta gelme ve yansıma açıları 40°'dir, ışınların arası 40 + 40 = 80°'dir. Işın normale 10° yaklaşınca gelme açısı 30° olur, yansıma açısı da 30°'ye iner. Yeni açı 30 + 30 = 60°'dir; ışınların arası 20° küçülmüştür.",d=1)

def p24(ax):
    bos(ax,(-2.9,2.9),(-.5,2.5)); yansima(ax,(0,0),50,L=2.4,w=2.6,nor=0); aci(ax,(0,0),.75,40,140,"100°",rt=1.15); aci(ax,(0,0),1.0,140,180,"?",KI,rt=1.35,fs=14)
CIZ["P24"]=(p24,(4.6,2.4))
t("cikarim","görselli","KG6","orta","Tiyatronun ışık odasında bir ışın düz aynadan yansıyor. Görevli yalnız iki ışının arasındaki açıyı ölçebiliyor. Normali ise çizmeyi unutmuş.\n\n**Gelen ışının aynayla yaptığı açı kaç derecedir?**",
["40°","50°","80°","100°"],
["Gelme açısını bulup durur; 50° ışının normalle yaptığı açıdır, aynayla olan değildir.","180 − 100 işleminde kalır; 80°, iki ışının aynayla yaptığı açıların toplamıdır.","Işınların arasındaki açıyı, ışın ile ayna arasındaki açı sanır."],
"Gelme ve yansıma açıları eşit, toplamları 100° olduğundan her biri 50°'dir. Normal aynaya dik olduğu için gelen ışın aynayla 90 − 50 = 40° yapar. Aynı sonuç (180 − 100) ÷ 2 işlemiyle de bulunur.","P24","Öğrenci 100°'nin hangi iki çizgi arasında olduğunu yalnız çizimden görür.",d=0)

t("deney_tasarimi","bağlam","KG9","kolay","Deniz'in grubu yansıma kanununu sınayacak. Çantalarında lazer, düz ayna, beyaz kâğıt, kalem ve cetvel var. Işınların yolunu çizebiliyorlar ama iki açının eşit olup olmadığını söyleyemiyorlar.\n\n**Grubun çantasına hangi araç eklenmelidir?**",
["Açıölçer","Termometre","Büyüteç","Kronometre"],
["Termometre sıcaklık ölçer; ışınların normalle yaptığı açı hakkında bilgi vermez.","Büyüteç çizgileri büyük gösterir ama aralarındaki açının kaç derece olduğunu ölçmez.","Kronometre süre ölçer; deneyde karşılaştırılacak büyüklük süre değil açıdır."],
"Yansıma kanunu gelme ve yansıma açılarının eşit olduğunu söyler. Bunu sınamak için iki açının da ölçülmesi gerekir ve açı, açıölçerle ölçülür. Grup öteki araçlarla ışınların yolunu çizebilir ama açıları karşılaştıramaz.")

def agac(ax,ust,sol,sag,cik):
    bos(ax,(0,12),(0,6)); ax.set_aspect("auto")
    def kutu(x,y,w,h,s,fc="#f5f5f5",fs=9.5): ax.add_patch(Rectangle((x-w/2,y-h/2),w,h,fc=fc,ec="#444")); yz(ax,x,y,s,fs)
    kutu(6,5.2,7.4,1.3,ust); kutu(3,3,5.6,1.4,sol); kutu(9,3,5.6,1.4,sag)
    for a,b,s in (((4.5,4.55),(3,3.7),"D"),((7.5,4.55),(9,3.7),"Y")): ok(ax,a,b); yz(ax,(a[0]+b[0])/2+(-.4 if s=="D" else .4),4.2,s,11,weight="bold")
    for i,(x0,x) in enumerate(((3,1.5),(3,4.5),(9,7.5),(9,10.5))):
        ok(ax,(x0+(x-x0)*.4,2.3),(x,1.2)); yz(ax,x0+(x-x0)*.7+(-.35 if i%2==0 else .35),1.85,"DY"[i%2],11,weight="bold"); kutu(x,.7,2.2,.9,cik[i],"#fdf1d6",10.5)
CIZ["P27"]=(lambda ax:agac(ax,"Gelme açısı, gelen ışın ile\nayna yüzeyi arasındaki açıdır.","Yansıma açısı en çok\n45° olabilir.","Gelme açısı 25° ise\nyansıma açısı da 25°'dir.",["Kalem","Defter","Silgi","Cetvel"]),(6,3))
t("dallanmis_agac","görselli","KG8","kolay","Fen kulübünün standında ödüllü bir ağaç bulmaca var. Yarışmacı üstteki cümleden başlıyor; cümle doğruysa D, yanlışsa Y okunu izliyor ve sondaki ödülü alıyor.\n\n**Bütün kararları doğru olan yarışmacı hangi ödülü alır?**",
["Silgi","Kalem","Defter","Cetvel"],
["İki cümleyi de doğru sayar; gelme açısı normalle ölçülür, yansıma açısı da 45°'yi aşabilir.","İkinci cümleyi doğru değerlendirir ama gelme açısının aynayla ölçüldüğünü sanıp baştan yanlış yola girer.","İlk cümlede doğru karar verir ama 25°'lik açıların eşit olacağını yanlış bulur."],
"Gelme açısı gelen ışın ile normal arasındadır; ilk cümle yanlıştır ve Y oku izlenir. Gelme açısı 25° ise yansıma açısı da 25°'dir; ikinci cümle doğrudur ve D oku izlenir. Bu yolun sonunda silgi vardır.","P27","Öğrenci cümleleri ve ödüllerin yerini yalnız şemadan okur.")
# ---- 26-50
t("surec_siralama","bağlam","KG17","orta","Bir grup, yansıma açısının gelme açısına bağlı olup olmadığını araştırıyor. Yapılacak işler kartlara karışık yazılmış.\nI. İki açıyı açıölçerle ölçüp tabloya yazmak\nII. Gelme noktasından aynaya dik olan normali çizmek\nIII. Aynayı kâğıda dik yerleştirip lazer ışınını göndermek\nIV. Lazerin yönünü değiştirip ölçümü yinelemek\n\n**İşlerin doğru sırası hangi seçenekte verilmiştir?**",
["III - II - I - IV","II - III - IV - I","III - I - II - IV","I - III - II - IV"],
["Işın gönderilmeden gelme noktası belli olmaz; normalin nereye çizileceği bilinemez.","Açılar normalle ölçülür; normal çizilmeden ölçüm yapılması olanaksızdır.","Işın gönderilmeden ve normal çizilmeden ölçülecek bir açı ortaya çıkmaz."],
"Önce ayna yerleştirilir ve ışın gönderilir (III); böylece gelme noktası belirlenir. Bu noktadan normal çizilir (II). Açılar normale göre ölçülüp yazılır (I). Son olarak lazerin yönü değiştirilerek yeni veriler toplanır (IV).")

GEM["P30"]=("""Two panels side by side, each showing the same rectangular glass aquarium in side view, half full of perfectly still water; the air above the water contains thin white mist so that light beams are visible. In each panel one thin red laser beam comes from the upper left, hits the flat water surface at the centre and one thin red beam is reflected from the surface to the upper right, symmetrical to the incoming one. LEFT panel: the incoming beam is steep, close to vertical, so the two beams form a narrow V. RIGHT panel: the incoming beam is very low, almost skimming the water, so the two beams form a very wide, flat V. Do not draw any beam under the water, any dashed vertical line, angle arc, number or person.""",["1. gösteri","2. gösteri"])
t("karsilastirma","görselli","KG16","kolay","Akvaryum müzesinde bir görevli, sisle doldurduğu cam havuzda durgun suya lazer tutuyor. İki gösteride lazerin eğimini değiştiriyor. İzleyiciler suyun yüzeyine dik bir çizgi hayal ederek açıları karşılaştırıyor.\n\n**Gösterilerdeki açılar için hangisi söylenebilir?**",
["2. gösteride gelme ve yansıma açılarının ikisi de daha büyüktür.","1. gösteride gelme ve yansıma açılarının ikisi de daha büyüktür.","2. gösteride gelme açısı daha büyük, yansıma açısı daha küçüktür.","1. gösteride gelme açısı daha büyük, yansıma açısı daha küçüktür."],
["1. gösteride ışınlar dik çizgiye yakındır; açıları su yüzeyinden ölçen kişi bu sonuca varır.","2. gösteride yansıyan ışın da su yüzeyine yakındır; yansıma açısı küçülmez, birlikte büyür.","1. gösteride iki ışın da normale yakındır; açılardan biri büyürken öteki küçülmez."],
"Açılar su yüzeyine dik çizgiye, yani normale göre ölçülür. 2. gösteride gelen ışın suya çok yatıktır, normalden uzaktır; gelme açısı büyüktür. Yansıma açısı gelme açısına eşit olduğu için o da büyüktür. 1. gösteride iki ışın normale yakındır.","P30","Öğrenci ışınların su yüzeyine göre eğimini yalnız görselden alır.")

GEM["P31"]=("""Two panels side by side, same dark empty party room, same single spotlight fixed on the left wall shining to the centre of the room. LEFT panel: in the centre hangs one large flat square mirror; there is exactly one large bright patch of light on the right wall. RIGHT panel: in the centre hangs a round disco ball covered with many small flat square mirror tiles; many small separate bright patches of light are spread over the walls, the ceiling and the floor in all directions. No people, no text, no arrows.""",["1. deneme","2. deneme"])
t("neden_sonuc","uzun şıklı","KG17","orta","Mezuniyet partisi için salona ışık düzeni kuruluyor. Aynı projektörün ışığı önce büyük bir düz aynaya, sonra küçük aynalarla kaplı bir küreye tutuluyor.\n\n**İki denemede salonda oluşan ışık lekelerinin farklı olması nasıl açıklanır?**",
["Kürede her küçük aynanın normali farklı yönde olduğu için ışık birçok yöne yansımıştır.","Kürede küçük aynalar yansıma kanununa uymadığı için ışık birçok yöne yansımıştır.","Kürede küçük aynalar kendi ışığını yaydığı için duvarlarda daha çok leke oluşmuştur.","Büyük aynanın normali olmadığı için ışık yalnız karşı duvara yansımıştır."],
["Her küçük ayna kanuna uyar; ışık kendi normaline göre eşit açıyla yansır.","Aynalar ışık kaynağı değildir; küreye projektörün ışığı gelmekte ve yansımaktadır.","Her aynanın gelme noktasında bir normali vardır; büyük düz aynada bütün normaller paraleldir."],
"1. denemede tek düz ayna, 2. denemede kürenin üstünde farklı yönlere bakan çok sayıda küçük ayna vardır. Aynaların yönü değiştikçe normalleri de değişir. Işık her aynada eşit açıyla yansır ama farklı yönlere gider; duvarlarda çok sayıda leke oluşur.","P31","Öğrenci lekelerin sayısını ve yerlerini yalnız görselden alır.")

GEM["P33"]=("""Two panels side by side, seen straight from above. In each panel a small rectangular flat mirror stands on white paper along the lower edge; one thin red light line comes from the upper left to the middle of the mirror and one thin red light line goes from that same point to the upper right. A transparent semicircular protractor lies on the paper with its straight edge along the mirror. LEFT panel: the centre point of the protractor's straight edge lies exactly on the point where the light lines meet the mirror. RIGHT panel: the protractor has been pushed clearly to the right, so its centre point is far away from the point where the light lines meet the mirror. The protractor has only tick marks, no numbers or letters. No hands.""",["Aras'ın ölçümü","Irmak'ın ölçümü"])
t("hata_bulma","görselli","KG4","orta","Aras ile Irmak aynı ışınların açılarını ölçüyor ama farklı sonuçlar buluyor. İkisi de açıölçerin düz kenarını aynaya yaslamış.\n\n**Hatalı ölçüm yapan öğrenci hangi değişikliği yapmalıdır?**",
["Irmak, açıölçerin merkezini ışının aynaya çarptığı noktaya getirmelidir.","Aras, açıölçerin merkezini ışının çarptığı noktadan uzaklaştırmalıdır.","Irmak, açıölçerin düz kenarını yansıyan ışının üzerine yerleştirmelidir.","Aras, açıölçeri kaldırıp açıyı cetvelle aynanın kenarından ölçmelidir."],
["Aras'ın yerleştirmesi doğrudur; merkez tam ışınların aynaya değdiği yerdedir.","Düz kenar aynada durmalıdır; ışının üzerine konursa normal 0 çizgisine gelmez.","Cetvel uzunluk ölçer, açı ölçmez; ayrıca Aras'ın düzeni zaten doğrudur."],
"Açının köşesi, ışının aynaya çarptığı noktadır. Açıölçerin merkezi bu noktada olmalıdır. Aras'ın açıölçeri doğru yerdedir, Irmak'ınki sağa kaymıştır. Irmak merkezi gelme noktasına getirirse iki öğrenci aynı değerleri okur.","P33","Öğrenci açıölçerin merkezinin nerede olduğunu yalnız görselden alır.")

GEM["P34"]=("""Two panels side by side, side view of the same dark room: on the left a small laser pointer clamped to a stand, in the middle on the floor a flat mirror lying face up, on the right a white wall. LEFT panel: clean air; only one tiny red dot on the mirror and one tiny red dot on the wall are visible, nothing between them. RIGHT panel: a person's hand at the top edge shakes two chalky blackboard erasers together and fine white dust fills the air; now the full path is visible as a thin red line from the laser down to the mirror and from the mirror up to the same dot on the wall. No arrows, no numbers.""",["1. durum","2. durum"])
t("gozlem_yorumlama","görselli","KG2","kolay","Karanlık odada aynaya lazer tutan Efe, 2. durumda havaya biraz tebeşir tozu serpiyor. Lazerin ve aynanın yerine hiç dokunmuyor.\n\n**Tebeşir tozu bu deneyde neyi sağlamıştır?**",
["Işının izlediği yolun görünmesini","Işının aynadan yansımaya başlamasını","Işının gelme açısının büyümesini","Işının duvarda başka bir yere gitmesini"],
["1. durumda da duvarda kırmızı nokta vardır; ışın toz olmadan da aynadan yansıyordu.","Lazer ile aynanın yeri değişmemiştir; bu yüzden gelme açısı aynı kalır.","Duvardaki nokta iki durumda da aynı yerdedir; ışının yolu değişmemiştir."],
"İki durumda da aynadaki ve duvardaki kırmızı noktalar aynı yerdedir; ışının yolu değişmemiştir. 2. durumda toz tanecikleri ışığı gözümüze yansıttığı için lazerden aynaya, aynadan duvara giden yol görünür olmuştur. Böylece ışınlar kolayca çizilebilir.","P34","Öğrenci iki durumda nelerin aynı kaldığını yalnız görselden alır.")

GEM["P35"]=("""Two panels side by side showing the same solar tower power plant in a desert in simple side view: a tall slim tower on the right with a glowing receiver at its top, and three large flat mirrors on posts standing in a row on the left. LEFT panel: the sun is low above the left horizon; the mirrors lie almost flat, their shiny faces looking nearly straight up. RIGHT panel: the sun is high, directly above the mirrors; the mirrors are clearly tilted (about 25 degrees), their shiny faces turned towards the tower. In both panels pale yellow light beams go from the sun to each mirror and from each mirror to the same receiver at the top of the tower. No people, no clocks, no arrows, no text.""",["Sabah","Öğle"])
t("karsilastirma","görselli","KG2","zor","Bir güneş santralinde düz aynalar, Güneş ışığını kulenin tepesindeki toplayıcıya yansıtıyor. Mühendis, aynı santralin iki farklı saatteki çizimini karşılaştırıyor.\n\n**Sabahtan öğleye değişen ve değişmeyen durumlar hangi seçenekte doğru verilmiştir?**",
["Değişen: aynaların normalinin yönü — Değişmeyen: yansıyan ışığın ulaştığı yer","Değişen: yansıyan ışığın ulaştığı yer — Değişmeyen: aynaların normalinin yönü","Değişen: gelme ve yansıma açılarının eşitliği — Değişmeyen: aynaların eğimi","Değişen: aynaların eğimi — Değişmeyen: Güneş ışığının aynalara geliş yönü"],
["Işık iki saatte de kulenin tepesine gitmektedir; değişen, aynaların eğimi ve normalidir.","Açıların eşitliği her saatte geçerlidir; aynaların eğimi ise iki çizimde açıkça farklıdır.","Eğimin değiştiği doğrudur ama Güneş sabah alçakta, öğle yüksektedir; geliş yönü de değişmiştir."],
"Güneş yükselince ışığın geliş yönü değişir. Işığın yine kulenin tepesine gitmesi için aynalar döndürülür; ayna dönünce normali de döner. Yansıma kanunu iki saatte de geçerlidir. Çizimlerde ışığın ulaştığı yer, yani kulenin tepesi aynı kalmıştır.","P35","Öğrenci aynaların eğimini ve ışığın gittiği yeri yalnız görselden karşılaştırır.")

GEM["P37"]=("""Three panels in a row, each seen from directly above: a long straight wall at the top edge and a girl with a red cap standing on the floor below it, throwing a yellow ball at the wall; the ball's straight path to the wall and back is drawn as a thin dotted line. LEFT panel: the ball goes to the wall at a slant to the right and comes off at the same slant to the right, towards a boy standing there. MIDDLE panel: the ball goes straight to the wall, perpendicular to it, and comes back along the same line to the girl. RIGHT panel: the ball goes at a very low slant along the wall to the right and comes off at the same low slant, towards a boy standing far to the right. No arrows, no numbers.""",["1. atış","2. atış","3. atış"])
t("model","görselli","KG12","kolay","Lina, yansıma kanununu canlandırmak için topu duvara üç farklı biçimde atıyor. Top ışını, duvar düz aynayı temsil ediyor.\n\n**Gelme açısı 0° olan ışını hangi atış canlandırır?**",
["Yalnız 1. atış","Yalnız 2. atış","Yalnız 3. atış","1 ve 3. atışlar"],
["1. atışta top duvara eğik gider ve arkadaşına döner; normalle arasında açı vardır.","3. atışta top duvara çok yatık gider; duvarla küçük açı yapan yolu 0° sanır.","İki atışta da top eğik gider ve Lina'ya geri dönmez; gelme açıları 0°'den büyüktür."],
"Gelme açısı 0° olan ışın normal üzerinden gelir ve geldiği yoldan geri döner. 2. atışta top duvara dik gidip Lina'ya geri gelmiştir. 1 ve 3. atışlarda top eğik gittiği için normalin öteki tarafına, bekleyen çocuğa yönelmiştir.","P37","Öğrenci topun duvara nasıl gittiğini yalnız görselden alır.",d=1)

CIZ["P39"]=tab(["Yansıtan yüzey","Gelme açısı","Yansıma açısı"],[["Cam ayna","25°","25°"],["Cam ayna","60°","60°"],["Cilalı çelik","25°","25°"],["Cilalı çelik","60°","60°"],["Durgun su","25°","25°"]],(4.9,2.4))
t("cikarim","tablolu","KG14","orta","Umay, farklı pürüzsüz yüzeylere lazer tutup yansıma açılarını ölçüyor. Son ölçümünü durgun suda, 60° gelme açısıyla yapacak.\n\n**Tablodaki ölçümlere dayanarak son ölçüm için hangi tahmin yapılmalıdır?**",
["60°; yansıma açısı yüzeyin cinsine değil gelme açısına bağlıdır.","25°; yansıma açısı gelme açısına değil yüzeyin cinsine bağlıdır.","30°; su, gelme açısının yarısı kadar açıyla ışığı yansıtır.","85°; sudaki iki ölçümün açıları birbirine eklenir."],
["Çelikte de açılar 25° ve 60° olmuştur; aynı yüzeyde yansıma açısı gelme açısıyla değişmektedir.","Suyla yapılan ölçümde 25° gelme açısına 25° karşılık gelmiştir; yarıya inme yoktur.","Bir ölçümün açısı ötekine eklenmez; tabloda her satır ayrı bir ölçümdür."],
"Tabloda cam ayna, çelik ve suda gelme açısı 25° iken yansıma açısı da 25°'dir. Cam aynada ve çelikte 60°'ye 60° karşılık gelir. Yüzeyin cinsi değişse de iki açı eşit kaldığı için suda da 60° beklenir.","P39","Öğrenci kuralı yalnız tablodaki ölçümlerden çıkarır.")

CIZ["P40"]=tab(["Deneme","Işığın rengi","Gelme açısı","Yüzey"],[["1","Kırmızı","30°","Cam ayna"],["2","Yeşil","30°","Cam ayna"],["3","Kırmızı","50°","Cam ayna"],["4","Yeşil","50°","Cilalı çelik"]],(5.2,2.1))
t("deney_tasarimi","tablolu","KG11","orta","Işık gösterisi hazırlayan Gökçe, \"Işığın rengi yansıma açısını etkiler mi?\" sorusuna cevap arıyor. Elindeki lazerlerle dört deneme yapmayı planlıyor.\n\n**Gökçe'nin sorusuna hangi iki deneme cevap verir?**",
["1 ve 2","1 ve 3","2 ve 4","3 ve 4"],
["1 ve 3'te renk aynıdır, gelme açısı farklıdır; bu çift rengin etkisini göstermez.","2 ve 4'te renk aynıdır; ayrıca hem gelme açısı hem yüzey değişmiştir.","3 ve 4'te renk farklıdır ama yüzey de değişmiştir; farkın nedeni ayırt edilemez."],
"Rengin etkisini görmek için yalnız ışığın rengi farklı olmalıdır. 1 ve 2. denemelerde gelme açısı 30°, yüzey cam aynadır; renk kırmızı ve yeşildir. 3 ve 4'te renkle birlikte yüzey de değiştiği için bu çift güvenilir cevap vermez.","P40","Öğrenci denemelerin koşullarını yalnız tablodan okur.",d=0)

def p41(ax):
    ax.plot([10,20,30,40,50,60],[10,21,30,52,50,59],"o",color="k",ms=7); ax.set_xticks(range(0,71,10)); ax.set_yticks(range(0,71,10)); ax.set_xlim(0,70); ax.set_ylim(0,70); eksen(ax,"Gelme açısı (derece)","Yansıma açısı (derece)")
CIZ["P41"]=(p41,(4.6,3.2))
t("veri_yorumlama","grafikli","KG4","kolay","Poyraz, altı farklı gelme açısı için birer ölçüm yapıp sonuçları grafikte noktayla gösteriyor. Öğretmeni, bir noktanın ötekilerin düzenine uymadığını söylüyor.\n\n**Poyraz hangi gelme açısındaki ölçümünü yinelemelidir?**",
["20°","40°","50°","60°"],
["20°'de yansıma açısı 21° ölçülmüştür; 1°'lik fark ölçme sırasında olabilecek küçük bir sapmadır.","50°'de yansıma açısı da 50°'dir; bu nokta düzene tam uymaktadır.","60°'de yansıma açısı 59°'dir; aradaki fark çok küçüktür, düzeni bozmaz."],
"Yansıma açısı gelme açısına eşit ya da çok yakın olmalıdır. Grafikte 40° gelme açısının noktası 52° hizasındadır; fark 12°'dir. Öteki noktalarda fark en çok 1°'dir. Bu yüzden 40°'deki ölçüm yinelenmelidir.","P41","Öğrenci düzene uymayan noktayı yalnız grafikten bulur.",d=1)

def p42(ax):
    bos(ax,(-.8,10.6),(-.7,3.9)); kareli(ax,0,10,0,3); ayna(ax,(1,0),(9,0)); ayna(ax,(1,3),(9,3),yan=1); isin(ax,(0,3),(2,0)); normal(ax,(2,0),2.2); ax.add_patch(Rectangle((-.45,2.85),.5,.3,fc="#455a64"))
    yz(ax,5,3.55,"üst ayna",10); yz(ax,5,-.5,"alt ayna",10)
CIZ["P42"]=(p42,(5.4,2.5))
t("varsayim","görselli","KG16","zor","Bilim müzesindeki ışık koridorunda iki düz ayna birbirine paralel duruyor. Lazer ışını koridora girip alt aynaya ilk kez çarpıyor. Kareli planda yalnız bu ilk bölüm çizilmiş.\n\n**Işın koridordan çıkana kadar aynalardan toplam kaç kez yansır?**",
["3","4","5","6"],
["İlk çarpmayı saymaz; ışın 2. karede alt aynaya çarptığında da bir kez yansımıştır.","Çıkışta, aynaların bittiği 10. karede bir yansıma daha olduğunu sanır; ayna 9. karede biter.","Işının her karede yansıdığını düşünür; ışın iki yansıma arasında 2 kare ilerler."],
"Işın alt aynaya inerken 2 kare sağa ilerlemiştir. Açılar eşit olduğu için her geçişte yine 2 kare ilerler. Yansımalar 2. karede altta, 4'te üstte, 6'da altta, 8'de üstte olur. Sonraki nokta 10. karedir; aynalar 9'da bittiği için ışın çıkar. Toplam 4 yansıma olur.","P42","Öğrenci ışının eğimini ve aynaların uzunluğunu yalnız plandan sayar.",d=1)

CIZ["P43"]=tab(["Gelme açısı","Yansıma açısı","İki ışının\narasındaki açı"],[["15°","15°","30°"],["25°","25°","50°"],["40°","40°","80°"],["?","?","90°"]],(5.2,2.1))
t("cikarim","tablolu","KG14","kolay","Duru, üç ölçüm yapıp tablosuna yazıyor. Dördüncü ölçümde yalnız iki ışının arasındaki açıyı okuyabiliyor, sonra lazerin pili bitiyor.\n\n**Duru, tablodaki düzene bakarak gelme açısı için hangi değeri yazmalıdır?**",
["30°","45°","60°","90°"],
["Birinci satırdaki 30°'yi örnek alır; o değer iki ışının arasındaki açıdır.","90 − 30 işlemini yapar; tabloda böyle bir ilişki yoktur, iki açı birbirine eşittir.","İki ışının arasındaki açıyı gelme açısı sanır; o açı ikisinin toplamıdır."],
"İlk üç satırda iki ışının arasındaki açı, gelme ve yansıma açılarının toplamıdır: 15 + 15 = 30, 25 + 25 = 50, 40 + 40 = 80. Gelme ve yansıma açıları eşit olduğuna göre toplamı 90° yapan değer 45°'dir.","P43","Öğrenci açıların arasındaki düzeni yalnız tablodan bulur.",d=1)

t("varsayim","bağlam","KG5","orta","Bilgisayar oyunu yazan Kıvanç, oyundaki aynalar için bilerek yanlış bir kural koyuyor: \"Yansıma açısı her zaman gelme açısının yarısıdır.\" Oyuncu aynaya 60° gelme açısıyla ışın gönderiyor.\n\n**Oyundaki yansıyan ışın, gerçek aynadakine göre nasıl olur?**",
["Normale 30° daha yakın olur.","Normale 30° daha uzak olur.","Aynaya 30° daha yakın olur.","Gerçek aynadakiyle aynı olur."],
["Oyunda yansıma açısı 30°, gerçekte 60°'dir; açı küçüldüğü için ışın normalden uzaklaşmaz.","Işın normale yaklaşınca aynadan uzaklaşır; aynaya yaklaşma ters yöndeki değişimdir.","60°'nin yarısı 30°'dir; iki durumda yansıma açıları farklı olduğundan ışınlar çakışmaz."],
"Gerçek aynada yansıma açısı gelme açısına eşittir: 60°. Oyundaki yanlış kurala göre yansıma açısı 30°'dir. Açılar normalden ölçüldüğü için oyundaki ışın normale 60 − 30 = 30° daha yakındır, aynadan ise o kadar uzaktır.")

t("hipotez_sinama","bağlam","KG18","orta","Yaklaşık bin yıl önce yaşayan bilim insanı İbnülheysem, ışığın düz ve küresel aynalarda nasıl yansıdığını araştırdı. Düşüncelerini söylemekle yetinmedi, onları deneylerle sınadı ve geometriyle gösterdi.\n\n**İbnülheysem'in bu çalışma biçimine en uygun davranış hangisidir?**",
["Farklı gelme açılarında ölçüm yapıp sonuçları karşılaştırmak","Yansıma açısını en ünlü bilgine sorup cevabı kabul etmek","Tek bir ışın gönderip sonucu bütün aynalara genellemek","Düşünceye uymayan ölçümleri silip kalanları kullanmak"],
["Birinin ünlü olması kanıt sayılmaz; İbnülheysem düşünceleri deneyle sınamıştır.","Tek ölçüm genelleme için yetersizdir; farklı durumlarda ölçüm yinelenmelidir.","Uymayan ölçümü silmek sonucu değiştirir; nedeni araştırılmalı, ölçüm yinelenmelidir."],
"Metinde İbnülheysem'in düşüncelerini deneylerle sınadığı anlatılır. Farklı açılarda ölçüm yapıp sonuçları karşılaştırmak düşünceyi kanıtla sınamaktır. Bir bilgine sormak, tek ölçümle genellemek ya da veri silmek bu çalışma biçimine ters düşer.")

t("hipotez_sinama","bağlam","KG18","zor","Müzik grubunun sahne ışıkçısı Koray, \"Işık daha parlak olursa yansıma açısı da büyür.\" diyor. Arkadaşı Naz bunun doğru olmadığını, elindeki ölçümlerle göstermek istiyor.\n\n**Hangi ölçüm sonucu Koray'ın düşüncesini çürütür?**",
["Gelme açısı 35° iken sönük ve parlak ışıkta yansıma açısının 35° ölçülmesi","Parlak ışıkta gelme açısı 35° iken yansıma açısının 35° ölçülmesi","Parlak ışıkta gelme açısı 35°'den 50°'ye çıkınca yansıma açısının büyümesi","Sönük ışıkta 35°, parlak ışıkta 50° gelme açısında yansıma açılarının ölçülmesi"],
["Tek parlaklıkta yapılan ölçüm, parlaklık değişince ne olacağını göstermez.","Burada parlaklık aynıdır; açıyı büyüten gelme açısıdır, Koray'ın sözü sınanmamıştır.","Parlaklıkla birlikte gelme açısı da değişmiştir; sonucun nedeni ayırt edilemez."],
"Düşünceyi sınamak için parlaklık değişmeli, gelme açısı aynı kalmalıdır. Gelme açısı 35° iken hem sönük hem parlak ışıkta yansıma açısı 35° çıkıyorsa parlaklık açıyı değiştirmemiş demektir. Öteki ölçümlerde parlaklık sabittir ya da iki değişken birden değişmiştir.")

t("gorus_degerlendirme","bağlam","KG18","kolay","Açıların nereden ölçüleceği üç öğrenci arasında tartışma konusu oluyor.\nHande: \"Gelme açısını gelen ışın ile normal arasında ölçmeliyiz.\"\nSarp: \"Gelme açısını gelen ışın ile ayna arasında ölçmeliyiz.\"\nMira: \"Yansıma açısını yansıyan ışın ile normal arasında ölçmeliyiz.\"\n\n**Hangi öğrenciler doğru ölçüm yapar?**",
["Yalnız Hande","Yalnız Sarp","Hande ve Mira","Sarp ve Mira"],
["Mira da doğru söylemektedir; yansıma açısının bir kenarı yansıyan ışın, öteki kenarı normaldir.","Sarp ışın ile ayna arasını ölçer; bu açı gelme açısı değildir.","Mira doğru, Sarp yanlıştır; iki açının da normale göre ölçülmesi gerekir."],
"Gelme açısı gelen ışın ile normal, yansıma açısı yansıyan ışın ile normal arasındaki açıdır. Hande ve Mira açılarını normale göre ölçer, ikisi de doğrudur. Sarp aynayı temel aldığı için başka bir açı bulur.",d=2)

t("olumsuz_kok","bağlam","KG8","orta","Dört arkadaş, düz aynadan yansıyan ışınlarla ilgili birer ölçüm yapıyor. Her biri gelme açısını ve yansıyan ışının aynayla yaptığı açıyı not ediyor.\n\n**Hangi not yansıma kanununa <u>uymaz</u>?**",
["Gelme açısı 50°, yansıyan ışın aynayla 50°","Gelme açısı 20°, yansıyan ışın aynayla 70°","Gelme açısı 45°, yansıyan ışın aynayla 45°","Gelme açısı 65°, yansıyan ışın aynayla 25°"],
["Yansıma açısı 20° olunca ışın aynayla 90 − 20 = 70° yapar; bu not kanuna uyar.","45°'de iki açı eşit çıkar: 90 − 45 = 45; bu not kanuna uyar.","Yansıma açısı 65° olunca ışın aynayla 90 − 65 = 25° yapar; bu not kanuna uyar."],
"Yansıma açısı gelme açısına eşittir, yansıyan ışının aynayla yaptığı açı da bu açıyı 90°'ye tamamlar. Gelme açısı 50° ise yansıyan ışın aynayla 40° yapmalıdır; 50° yazılan not hatalıdır. Eşitlik yalnız 45°'de görülür.")

t("karar","bağlam","KG13","zor","Bir depo robotu, yerdeki düz aynaya lazer gönderip yansıyan ışını okuyor. Robotun okuyabilmesi için yansıyan ışın ile ayna arasındaki açı en az 20° olmalıdır.\n\n**Robotun yansıyan ışını okuyabilmesi için lazerin gelme açısı en çok kaç derece olabilir?**",
["20°","40°","70°","160°"],
["20°'yi gelme açısı sanır; bu değer yansıyan ışının aynayla yaptığı en küçük açıdır.","20°'nin iki katını alır; gelme ve yansıma açılarının toplamı istenmemektedir.","180 − 20 işlemini yapar; gelme açısı 90°'den büyük olamaz."],
"Yansıyan ışın aynayla en az 20° yapacaksa yansıma açısı en çok 90 − 20 = 70° olabilir. Gelme açısı yansıma açısına eşit olduğundan en büyük gelme açısı da 70°'dir. Daha büyük açıda ışın aynaya 20°'den daha yakın olur.",d=2)

t("neden_sonuc","uzun şıklı","KG17","zor","Cem, masaya dik duran aynaya kâğıt üzerinde ince bir ışın gönderiyor; gelen ve yansıyan ışının izini aynı kâğıtta görüyor. Sonra kâğıdın yalnız yansıyan ışının geçtiği yarısını, normal boyunca aşağı kıvırıyor. Kıvırdığı yarıda ışının izi kayboluyor.\n\n**Cem'in gözlemi hangi sonuca kanıttır?**",
["Gelen ışın, normal ve yansıyan ışın aynı düzlemdedir.","Yansıyan ışın kâğıt kıvrılınca aynadan ayrılmamıştır.","Gelme açısı kâğıt kıvrılınca yansıma açısından büyür.","Normal, kâğıdın kıvrılan yarısıyla birlikte aşağı iner."],
["Işın yansımayı sürdürür; yolunun önüne bir kâğıt tutulursa izi yine görülür.","Lazer ve ayna yerinden oynamamıştır; gelme ve yansıma açıları aynı kalır.","Normal aynaya bağlıdır ve kıvrım çizgisidir; kâğıdın bükülmesiyle yeri değişmez."],
"Kâğıt düzken üç çizgi de kâğıdın üzerindedir. Kâğıdın bir yarısı aşağı kıvrılınca yansıyan ışın kâğıtla birlikte bükülmez, eski düzleminde yoluna devam eder; bu yüzden izi görünmez. Bu, gelen ışın, normal ve yansıyan ışının aynı düzlemde olduğunu gösterir.")

t("karsilastirma","bağlam","KG8","kolay","**Düz aynadaki bir yansımada gelme açısı büyütülürse aşağıdakilerden hangisi küçülür?**",
["Yansıyan ışın ile ayna arasındaki açı","Yansıyan ışın ile normal arasındaki açı","Gelen ışın ile yansıyan ışın arasındaki açı","Normal ile ayna yüzeyi arasındaki açı"],
["Bu, yansıma açısıdır; gelme açısına eşit olduğu için onunla birlikte büyür.","Bu açı gelme ve yansıma açılarının toplamıdır; ikisi de büyüdüğü için artar.","Normal aynaya her zaman diktir; bu açı 90° olarak kalır, değişmez."],
"Gelme açısı büyüyünce yansıma açısı da büyür ve yansıyan ışın normalden uzaklaşır. Normalden uzaklaşan ışın aynaya yaklaşır, yani aynayla yaptığı açı küçülür. İki ışının arasındaki açı ise büyür, normal ile ayna arası 90° kalır.",baglam=False)

t("onculu","öncüllü","KG18","kolay","Çağla, yansıma kanununu tek ölçümle gösteriyor. Öğretmeni kanıtlarını güçlendirmesini istiyor. Çağla'nın aklına üç yol geliyor.\nI. Farklı gelme açılarında da ölçüm yapmak\nII. Aynı ölçümü birkaç kez yinelemek\nIII. Beklediği sonuca uymayan değerleri tablodan silmek\n\n**Çağla hangi yolları seçerse kanıtı güçlenir?**",
["Yalnız II","Yalnız III","I ve II","I ve III"],
["Farklı açılarda ölçüm de gereklidir; kuralın her açıda geçerli olup olmadığı böyle görülür.","Uymayan değeri silmek kanıtı güçlendirmez; verileri olduğundan farklı gösterir.","I doğrudur ama III yanlıştır; değer silmek yerine ölçüm yinelenmelidir."],
"Bir kuralın güvenilir olması için farklı durumlarda sınanması gerekir (I). Aynı ölçümün yinelenmesi küçük ölçme hatalarını fark ettirir (II). Beklenen sonuca uymayan değeri silmek ise bilimsel değildir (III); böyle bir değer görülünce ölçüm yinelenir.",d=2)

t("varsayim","bağlam","KG2","zor","Fuar alanında bir lazer, yerdeki düz aynaya 30° gelme açısıyla ışın gönderiyor. Görevli lazeri, ışının izlediği çizgi üzerinde geriye çekerek aynadan iki kat uzağa koyuyor. Işın aynada yine aynı noktaya çarpıyor.\n\n**Bu değişiklikten sonra yansıma açısı kaç derece olur?**",
["15°","30°","45°","60°"],
["Uzaklık iki katına çıkınca açının yarıya ineceğini sanır; açı uzaklığa bağlı değildir.","Açının uzaklıkla birlikte bir miktar arttığını düşünür; ışının yönü değişmemiştir.","Uzaklıkla birlikte açının da iki katına çıktığını sanır; oysa ışın aynı doğru üzerindedir."],
"Yansıma açısı lazerin uzaklığına değil, gelme açısına bağlıdır. Lazer aynı çizgi üzerinde geri çekildiği için ışının yönü ve çarptığı nokta değişmez; gelme açısı 30° kalır. Yansıma açısı da ona eşit, yani 30°'dir.",d=1)

t("hata_bulma","bağlam","KG4","orta","Gezgin Melek, yürüyüş notlarına şöyle yazıyor: \"Güneş yükseldi. Işınlar göle daha dik gelmeye başladı. Bu yüzden gelme açısı büyüdü. Gölden yansıyan ışınlar da normale yaklaştı.\"\n\n**Melek'in notundaki hatalı cümle hangi biçimde düzeltilmelidir?**",
["Bu yüzden gelme açısı küçüldü.","Bu yüzden normal yön değiştirdi.","Işınlar göle daha yatık gelmeye başladı.","Yansıyan ışınlar normalden uzaklaştı."],
["Normal su yüzeyine diktir; Güneş yükselince suyun yüzeyi değişmediği için normal aynı kalır.","Güneş yükselince ışınlar göle daha dik gelir; bu cümle doğrudur, değiştirilmemelidir.","Işınlar dikleşince yansıma açısı da küçülür; yansıyan ışınların normale yaklaştığı cümle doğrudur."],
"Gelme açısı su yüzeyinden değil normalden ölçülür. Işınlar dikleştikçe normale yaklaşır, bu yüzden gelme açısı büyümez, küçülür. Yansıma açısı da küçülür ve yansıyan ışın normale yaklaşır; notun öteki cümleleri doğrudur.")

t("deney_tasarimi","bağlam","KG11","zor","Bir öğrenci, gelme açısının yansıma açısına etkisini araştırıyor. Lazerin yönünü 10°, 30°, 50° ve 70° gelme açısı oluşturacak biçimde ayarlıyor. Her seferinde aynı aynayı ve aynı lazeri kullanıp yansıyan ışının açısını okuyor.\n\n**Öğrencinin deneyindeki değişkenler hangi seçenekte doğru eşleştirilmiştir?**",
["Bağımsız: gelme açısı — Bağımlı: yansıma açısı — Kontrol: ayna","Bağımsız: yansıma açısı — Bağımlı: gelme açısı — Kontrol: ayna","Bağımsız: ayna — Bağımlı: yansıma açısı — Kontrol: gelme açısı","Bağımsız: gelme açısı — Bağımlı: lazer — Kontrol: yansıma açısı"],
["Öğrenci yansıma açısını ayarlamaz, okur; elle ayarladığı açı gelme açısıdır.","Ayna her denemede aynıdır; gelme açısı ise 10°'den 70°'ye kadar değiştirilmiştir.","Lazer ölçülen bir sonuç değildir; yansıma açısı da sabit tutulmamış, her seferinde okunmuştur."],
"Öğrencinin bilerek değiştirdiği büyüklük gelme açısıdır; bağımsız değişkendir. Buna bağlı olarak değişen ve her seferinde okunan yansıma açısı bağımlı değişkendir. Ayna ve lazer her denemede aynı tutulduğu için kontrol değişkenidir.")

t("karar","bağlam","KG6","zor","Dağda mahsur kalan bir dağcı, elindeki düz aynayla Güneş ışığını yaklaşan helikoptere göndermek istiyor. Güneş dağcının sağında, helikopter solunda ve gökyüzünde aynı yüksekliktedir.\n\n**Dağcı, aynanın normalini hangi yöne çevirmelidir?**",
["Güneş ile helikopterin tam ortasındaki yöne","Doğrudan Güneş'in bulunduğu yöne","Doğrudan helikopterin bulunduğu yöne","Güneş'in arkasında kalan ters yöne"],
["Normal Güneş'e bakarsa gelme açısı 0° olur, ışık geldiği yoldan Güneş'e doğru döner.","Normal helikoptere bakarsa yansıyan ışık normalin öteki yanına gider, helikopteri ıskalar.","Ayna Güneş'e arkasını dönerse yansıtan yüzüne ışık gelmez, yansıma olmaz."],
"Gelen ışın Güneş'ten gelir, yansıyan ışının helikoptere gitmesi istenir. Bu iki ışın normalin iki yanında ve normale eşit açıda olmalıdır. Öyleyse normal, Güneş yönü ile helikopter yönünün tam ortasından geçmelidir.")

T.insert(38,T.pop(35))  # aynı harf üç kez art arda gelmesin
# ---- OYSS
GEM["P51"]=("""One panel: a dark wooden table seen from slightly above, lit softly. On it, arranged from left to right with clear gaps: a small rectangular flat mirror standing upright in a wooden block; one white sheet of paper with nothing drawn on it; a transparent plastic semicircular protractor showing only tick marks; a red pencil and a blue pencil; a small black ray box (light source) with a narrow slit, switched off. Nothing else, no people, no written numbers or letters.""",[])
o("deney_tasarimi","orta","Fen laboratuvarında bir masa hazırlanmış. Öğrenciler bu malzemelerle \"Yansıma açısı gelme açısıyla birlikte nasıl değişir?\" sorusuna cevap arayacak.",
[("**Masadaki malzemeleri kullanarak deneyin adımlarını sırasıyla yazınız.**","Ayna kâğıdın üstüne dik konur. Yarıklı kaynaktan aynaya ışın gönderilir, gelen ışın kırmızı, yansıyan ışın mavi kalemle çizilir. Işının çarptığı noktadan aynaya dik olan normal çizilir. Açıölçerle iki açı normale göre ölçülür. Kaynağın yönü değiştirilip ölçüm yinelenir.",4,"Işınları çizme 1 puan, normali çizme 1 puan, açıları normale göre ölçme 1 puan, farklı gelme açılarıyla yineleme 1 puandır."),
("**Ölçümlerin yazılacağı tablonun sütun başlıklarını belirleyiniz ve bir örnek satır ekleyiniz.**","Başlıklar: ölçüm numarası, gelme açısı, yansıma açısı. Örnek satır: 1 - 30° - 30° (iki açının eşit ya da 1-2° farklı olduğu her satır kabul edilir).",2,"Gelme ve yansıma açısı sütunlarını birlikte yazmak 1 puan, iki açının eşit ya da çok yakın olduğu örnek satır 1 puandır.")],"P51","Öğrenci kullanabileceği malzemeleri yalnız görselden alır.")

def p52(ax):
    bos(ax,(-2.9,2.9),(-.5,2.6)); ayna(ax,(-2.6,0),(2.6,0)); normal(ax,(0,0),2.1,70); isin(ax,yon(130)*2.5,(0,0)); isin(ax,(0,0),yon(40)*2.5,MA,yer=.65)
    x=yon(70)*2.35; yz(ax,x[0]+.1,x[1],"normal",10.5); aci(ax,(0,0),.9,70,130,"1",rt=1.15); aci(ax,(0,0),.75,40,70,"2",rt=1.0)
CIZ["P52"]=(p52,(4.6,2.5))
o("hata_bulma","orta","Tuğçe yansımayı çiziyor, sonra 1 ve 2 numaralı açıları ölçüp \"İki açı eşit çıkmadı, bu aynada yansıma kanunu geçerli değil.\" diyor. Işınlar doğru çizilmiştir.",
[("**Çizimdeki hatayı belirleyiniz ve nasıl düzeltileceğini yazınız.**","Normal aynaya dik çizilmemiştir, sağa eğiktir. Işının aynaya çarptığı noktadan aynayla 90° yapacak biçimde yeniden çizilmelidir.",2,"Yalnız hatanın normalde olduğunu yazan cevap 1 puan, normalin aynaya dik olması gerektiğini ekleyen cevap 2 puan alır."),
("**Tuğçe'nin ulaştığı sonucu, düzeltilmiş çizimde beklenen ölçümle değerlendiriniz.**","Sonuç yanlıştır. Normal dik çizilince gelen ve yansıyan ışınların normalle yaptığı açılar eşit çıkar; kanun bu aynada da geçerlidir. Farkın nedeni ayna değil, eğik çizilen normaldir.",3,"\"Yanlış\" diyen cevap 1 puan, açıların eşit çıkacağını ekleyen 2 puan, farkın eğik normalden kaynaklandığını da yazan 3 puan alır.")],"P52","Öğrenci normalin eğik çizildiğini yalnız çizimden görür.")

CIZ["P53"]=tab(["Gelme açısı","15°","30°","45°","60°"],[["Yansıma açısı","15°","31°","45°","59°"]],(5.4,1.2),10.5,[.32,.17,.17,.17,.17])
o("temsil_donusturme","orta","Bilim kulübü, dört ölçümünün sonuçlarını okul dergisinde yayımlayacak. Editör, verilerin tablo yerine grafikle gösterilmesini istiyor.",
[("**Tablodaki verilerin grafiğini, yatay eksene gelme açısını yazarak çiziniz.**","Yatay eksende gelme açısı, dikey eksende yansıma açısı bulunur. (15, 15), (30, 31), (45, 45) ve (60, 59) noktaları işaretlenir; noktalar başlangıçtan geçen, düzgün artan bir çizgi üzerinde ya da çok yakınındadır.",4,"Eksenleri adlandırma 1 puan, eksenleri eşit aralıklarla bölme 1 puan, dört noktadan en az üçünü doğru işaretleme 1 puan, hepsini doğru işaretleme 2 puandır."),
("**Grafiğin gösterdiği ilişkiyi bir cümleyle açıklayınız.**","Gelme açısı büyüdükçe yansıma açısı da aynı miktarda büyür; iki açı birbirine eşittir (30° ve 60°'deki 1°'lik farklar ölçme sırasında oluşur).",2,"Yalnız \"biri artınca öteki de artar\" diyen cevap 1 puan, açıların eşit olduğunu da yazan cevap 2 puan alır.")],"P53","Öğrenci grafiğe aktaracağı verileri yalnız tablodan alır.")

GEM["P54"]=("""One panel, simple side view cut-away scene: on the right, a football pitch with a goalkeeper in a green shirt; in the middle, a tall solid brick wall, higher than a child; on the left, behind the wall, a small boy with a blue cap who stands on the ground looking at the wall and clearly cannot see over it. Next to the boy on the grass lie one long empty cardboard tube-shaped box, as tall as the wall, and two identical small flat square mirrors. No ladder, no periscope already built, no light beams, no arrows.""",[])
o("deney_tasarimi","zor","Yüksek duvarın arkasında kalan Ege, sahadaki maçı izlemek istiyor. Yanında uzun bir karton kutu ve iki küçük düz ayna var.",
[("**Ege'nin elindeki malzemelerle duvarın üstünden maçı görmesini sağlayacak aracı tasarlayınız ve çiziniz.**","Uzun kutunun üst ucunda sahaya, alt ucunda Ege'ye bakan birer delik açılır. Deliklerin karşısına iki ayna eğik (yaklaşık 45°) ve birbirine paralel yerleştirilir.",3,"Deliklerin üstte sahaya, altta Ege'ye bakması 1 puan, aynaların kutunun iki ucuna eğik konması 1 puan, aynaların birbirine paralel olması 1 puandır."),
("**Kaleciden gelen ışığın bu araçta izleyeceği yolu açıklayınız.**","Kaleciden gelen ışık üst delikten girer, üst aynadan yansıyıp kutu boyunca aşağı iner. Alt aynadan yansıyıp Ege'nin gözüne gelir. Her aynada gelme açısı yansıma açısına eşittir.",3,"Üst aynadaki yansıma 1 puan, alt aynadaki yansıma ve göze ulaşma 1 puan, açıların eşitliğini belirtme 1 puandır.")],"P54","Öğrenci duvarı, sahanın yönünü ve malzemeleri yalnız görselden alır.")

o("gorus_degerlendirme","zor","Sınıfta şu iki görüş tartışılıyor. Bora: \"Yansıma kanunu yalnız aynalarda geçerlidir. Duvara tuttuğumuz ışınlar dağıldığına göre orada açılar eşit olamaz.\" Selen: \"Kanun duvarda da geçerlidir. Duvarın her küçük parçası ayrı yöne bakar.\"",
[("**Hangi görüşün doğru olduğuna karar veriniz ve gerekçesini normal kavramını kullanarak yazınız.**","Selen'in görüşü doğrudur. Duvar pürüzlüdür, ışınların çarptığı küçük bölgelerin normalleri farklı yönlerdedir. Her ışın kendi normaline göre eşit açıyla yansır, bu yüzden ışınlar farklı yönlere gider.",3,"\"Selen\" cevabı 1 puan, normallerin farklı yönlerde olduğunu yazma 1 puan, her ışında açıların eşit olduğunu belirtme 1 puandır."),
("**Pürüzlü bir yüzeyde yan yana iki noktaya paralel gelen iki ışının yansımasını, normalleriyle birlikte çiziniz.**","Farklı eğimde iki küçük yüzey parçası çizilir. Her parçaya dik birer normal çizilir; her ışın kendi normalinin öteki tarafına, gelme açısına eşit açıyla yansıtılır. Yansıyan ışınlar paralel olmaz.",3,"Eğimi farklı iki yüzey parçası 1 puan, her birine dik çizilen normal 1 puan, eşit açıyla çizilen yansıyan ışınlar 1 puandır.")])

def p56(ax):
    bos(ax,(-.4,10.4),(-.6,5.5)); kareli(ax,0,10,0,5); ayna(ax,(0,0),(10,0)); isin(ax,(1,2),(5,0)); ax.add_patch(Rectangle((.55,1.8),.5,.36,fc="#455a64")); yz(ax,.9,2.55,"fener",10)
    for x,y,a in ((9,2,"K"),(8,3,"L"),(7,4,"M")): ax.add_patch(Circle((x,y),.15,fc="k")); yz(ax,x+.4,y+.1,a,12,weight="bold")
CIZ["P56"]=(p56,(5,3))
o("cikarim","orta","Hazine oyununda sandıklardan biri, yerdeki düz aynadan yansıyan ışıkla bulunuyor. Oyuncu feneri sabitlemiş, ışın aynaya çarpmış. Sandıklar K, L ve M noktalarındadır.",
[("**Plana normali ve yansıyan ışını çizerek ışığın ulaştığı sandığı belirleyiniz.**","Normal, ışının çarptığı noktadan yukarı dik çizilir. Gelen ışın 4 kare sağa giderken 2 kare inmiştir; yansıyan ışın 4 kare sağa giderken 2 kare çıkar ve K'ye ulaşır.",3,"Normali aynaya dik çizme 1 puan, yansıyan ışını eşit açıyla çizme 1 puan, K'yi bulma 1 puandır."),
("**Işının M'deki sandığa ulaşması için gelme açısının büyütülmesi mi küçültülmesi mi gerektiğini gerekçesiyle yazınız.**","Küçültülmelidir. M, ışının çarptığı noktaya göre daha dik bir yöndedir; yansıyan ışının normale yaklaşması için yansıma açısı, dolayısıyla gelme açısı küçülmelidir.",2,"\"Küçültülmeli\" cevabı 1 puan, bunu yansıyan ışının normale yaklaşmasıyla açıklama 1 puandır.")],"P56","Öğrenci fenerin, ışının ve sandıkların yerini yalnız plandan alır.")

def p57(ax):
    x=[10,20,30,40,50]; ax.plot(x,x,"-o",color="k",label="1. grup"); ax.plot(x,[v+6 for v in x],"--s",color="#777",label="2. grup"); ax.set_xticks(range(0,61,10)); ax.set_yticks(range(0,61,10)); ax.set_xlim(0,60); ax.set_ylim(0,62)
    eksen(ax,"Gelme açısı (derece)","Yansıma açısı (derece)"); ax.legend(fontsize=9.5,framealpha=1)
CIZ["P57"]=(p57,(4.8,3.3))
o("veri_yorumlama","zor","İki grup, özdeş aynalarla aynı deneyi yapıyor. Sonuçlar aynı grafiğe çizilince grupların çizgileri üst üste gelmiyor.",
[("**İki grubun ölçümlerini yansıma kanununa uygunluk bakımından karşılaştırınız.**","1. grubun yansıma açıları gelme açılarına eşittir, kanuna uygundur. 2. grubun yansıma açıları her ölçümde gelme açısından yaklaşık 6° büyüktür, kanuna uymaz.",2,"Yalnız bir grubu doğru değerlendiren cevap 1 puan alır; 2. grup için farkın her ölçümde aynı olduğunu yazmak zorunlu değildir."),
("**2. grubun sonuçlarındaki farkın olası bir nedenini, çizginin biçiminden yararlanarak açıklayınız.**","Fark her açıda aynıdır. Bu, açıölçerin hep aynı miktarda kaymış yerleştirildiğini ya da normalin biraz eğik çizildiğini düşündürür.",3,"Farkın her ölçümde aynı olduğunu fark etme 1 puan, düzenekte uygun bir neden (kaymış açıölçer, eğik normal, dönmüş ayna) söyleme 1 puan, ikisini birbirine bağlama 1 puandır."),
("**2. gruba, ölçümlerini düzeltmesi için bir öneri yazınız.**","Açıölçerin merkezini gelme noktasına, 0 çizgisini normale getirip ölçümleri yinelemek (normali gönyeyle yeniden çizmek de kabul edilir).",1,"Düzeneği düzeltmeye yönelik tek bir uygun öneri 1 puandır, kısmi puan yoktur; \"daha dikkatli olsunlar\" cevabı puan almaz.")],"P57","Öğrenci iki grubun ölçümlerini yalnız grafikten okur.")

o("cikarim","zor","Havuz bakım görevlisi Rasim Usta defterine şunları yazıyor: \"Saat 09.00: Güneş alçakta, ışınlar suyla 25° yapıyor. Saat 11.00: Işınlar suyla 45° yapıyor. Saat 13.00: Işınlar suyla 65° yapıyor. Su hep durgun.\"",
[("**Her saat için ışınların gelme açısını hesaplayınız.**","09.00: 90 − 25 = 65°. 11.00: 90 − 45 = 45°. 13.00: 90 − 65 = 25°.",3,"Her saat için doğru bulunan gelme açısı 1 puandır; suyla yapılan açıları (25°, 45°, 65°) gelme açısı diye yazan cevap yalnız 11.00 için puan alır."),
("**Saat ilerledikçe yansıyan ışınların normale göre nasıl yer değiştirdiğini gerekçesiyle açıklayınız.**","Yansıyan ışınlar normale yaklaşır. Gelme açısı 65°'den 25°'ye küçülmüştür, yansıma açısı ona eşit olduğu için o da küçülür.",2,"\"Normale yaklaşır\" cevabı 1 puan, bunu eşit açılarla gerekçelendirme 1 puandır.")])

def p59(ax):
    bos(ax,(-.2,10.4),(-1,3.6)); ayna(ax,(.4,0),(3.8,0)); isin(ax,np.array([2.1,0])+yon(130)*2.5,(2.1,0)); yz(ax,2.1,-.62,"1",13,weight="bold")
    m=np.array([7.4,1.1]); u=yon(30); ayna(ax,m-u*1.9,m+u*1.9); isin(ax,m+yon(160)*2.6,m); yz(ax,7.6,-.62,"2",13,weight="bold")
CIZ["P59"]=(p59,(5.6,2.5))
o("model","orta","Işık oyuncağı tasarlayan bir çocuk, iki düz ayna kullanıyor. Aynalardan biri yatay, öteki eğik duruyor. Çocuk yalnız gelen ışınları çizebilmiş.",
[("**Her iki aynada gelme noktasına normali çiziniz.**","1. aynada normal yukarı doğru, yatay aynaya diktir. 2. aynada normal de eğiktir; eğik duran ayna yüzeyiyle 90° yapar, kâğıdın kenarına göre dik değildir.",2,"Her aynada yüzeye dik çizilen normal 1 puandır; 2. aynada normali kâğıda göre düşey çizen cevap o puanı alamaz."),
("**Yansıyan ışınları çizerek iki çizimi tamamlayınız.**","Her aynada yansıyan ışın, normalin öteki tarafına ve normalle gelme açısına eşit açı yapacak biçimde çizilir. 2. aynada ışın yukarı doğru yansır.",3,"1. aynada eşit açıyla çizilen ışın 1 puan, 2. aynada normalin öteki tarafına çizilen ışın 1 puan, bu ışının açısının gelme açısına eşit olması 1 puandır.")],"P59","Öğrenci aynaların eğimini ve gelen ışınları yalnız çizimden alır.")

GEM["P60"]=("""Two panels side by side showing the same dim attic room from the same viewpoint. A narrow sunbeam, visible in the dusty air, enters through a small round hole in the closed window shutter on the left and falls on a small flat mirror on the wooden floor in the middle. LEFT panel: the mirror lies completely flat on the floor; the reflected beam goes up to the right and makes a bright spot low on the right-hand sloping wall. RIGHT panel: the left edge of the mirror is propped up by a small wooden block so the mirror is tilted a little down towards the right; the incoming beam is unchanged, but the reflected beam now runs much lower to the right and its bright spot is near the floor at the foot of the right-hand wall. No people, no arrows, no numbers.""",["Önce","Sonra"])
o("neden_sonuc","orta","Tavan arasında oynayan Tibet, panjurdaki delikten giren ışığı yerdeki küçük aynayla yansıtıyor. Bir süre sonra düzenekte bir şeyi değiştiriyor ve duvardaki ışık lekesi yer değiştiriyor.",
[("**Tibet'in yaptığı değişikliği ve lekenin nasıl yer değiştirdiğini yazınız.**","Aynanın sol kenarının altına tahta bir takoz koyarak aynayı eğmiştir. Leke duvarda aşağı inmiştir.",2,"Aynanın eğildiğini yazma 1 puan, lekenin aşağı indiğini yazma 1 puandır."),
("**Delikten giren ışığın yönü değişmediği hâlde gelme açısının değişmesinin nedenini açıklayınız.**","Gelme açısı normale göre ölçülür. Ayna eğilince ona dik olan normal de yön değiştirir; ışığın yönü aynı kalsa da normalle yaptığı açı değişir.",2,"Yalnız normalin yön değiştirdiğini yazan cevap 1 puan, bunu gelme açısının normale göre ölçülmesine bağlayan cevap 2 puan alır."),
("**Lekeyi eski yerine getirmek için yapılması gerekeni yazınız.**","Takozu çıkarıp aynayı yeniden yere yatırmak.",1,"Aynayı eski eğimine getiren her cevap 1 puandır, kısmi puan yoktur; aynayı yalnız kaydırmak puan almaz.")],"P60","Öğrenci aynanın eğimini ve lekenin yerini yalnız görselden alır.")

CIZ["P61"]=tab(["Ölçüm","Gelen ışın ile\nayna arası","Yansıyan ışın ile\nayna arası"],[["1","70°","70°"],["2","55°","55°"],["3","20°","20°"]],(4.9,2.1))
o("hata_bulma","orta","Yaman, yansıma deneyinde üç ölçüm yapıyor. Ölçümlerini öğretmenine gösterince öğretmeni, sayıların doğru okunduğunu ama bunların gelme ve yansıma açıları olmadığını söylüyor.",
[("**Üç ölçümün gelme ve yansıma açılarını hesaplayarak yeni bir tablo hazırlayınız.**","1. ölçüm: 20° - 20°. 2. ölçüm: 35° - 35°. 3. ölçüm: 70° - 70°.",3,"Her ölçümde 90°'den çıkarma yapılarak bulunan doğru açı çifti 1 puandır; çıkarma yolunu gösterip tek işlemde hata yapan cevap o satırın puanını kaybeder."),
("**Yaman'ın ilk tablosunun da yansıma kanununu destekleyip desteklemediğini gerekçesiyle yazınız.**","Destekler. Normal aynaya dik olduğu için iki ışının aynayla yaptığı açılar eşitse normalle yaptıkları açılar da eşittir.",2,"\"Destekler\" cevabı 1 puan, aynayla eşit açı yapmanın normalle de eşit açı yapmak anlamına geldiğini açıklama 1 puandır.")],"P61","Öğrenci çevireceği açıları yalnız tablodan alır.")

o("karar","zor","Bir köy okulunda kütüphane bölümü pencereye uzak kaldığı için loş. Güneş ışığı yalnız öğleden önce pencerenin önündeki masaya vuruyor. Öğrenciler, elektrik kullanmadan bu ışığı kütüphane rafına ulaştırmak istiyor. Ellerinde boy aynası büyüklüğünde, ayaklı ve eğimi ayarlanan bir düz ayna var.",
[("**Işığı rafa ulaştırmak için bir çözüm tasarlayınız ve aynanın yerini ve yönünü bir çizimle gösteriniz.**","Ayna, Güneş ışığının vurduğu masanın üstüne konur. Normali, pencereden gelen ışık ile raf yönünün tam ortasına bakacak biçimde eğilir. Çizimde gelen ışın, normal ve rafa giden yansıyan ışın gösterilir.",4,"Aynayı ışığın vurduğu yere koyma 1 puan, gelen ve yansıyan ışını çizme 1 puan, normali çizme 1 puan, iki açıyı eşit gösterme 1 puandır."),
("**Güneş gökyüzünde yer değiştirdikçe düzenekte yapılması gereken ayarı nedeniyle yazınız.**","Aynanın eğimi yeniden ayarlanmalıdır. Güneş'in yeri değişince gelen ışının yönü ve gelme açısı değişir, yansıyan ışın raftan kayar.",2,"Yalnız aynanın çevrileceğini yazan cevap 1 puan, bunu gelme açısındaki değişmeye bağlayan cevap 2 puan alır.")])

def p63(ax):
    bos(ax,(0,12),(0,4.6)); ax.set_aspect("auto")
    K=[(2,3.5,"1. Aynayı kâğıda\ndik yerleştir."),(6,3.5,"2. Aynaya ince bir\nışın gönder."),(10,3.5,"3. Gelen ve yansıyan\nışınları çiz."),(10,1.1,"4.  ?"),(6,1.1,"5. Gelme ve yansıma\naçılarını ölç."),(2,1.1,"6. Açıları eşit değilse\n\"kanun yanlış\" yaz.")]
    for x,y,s in K: ax.add_patch(Rectangle((x-1.75,y-.75),3.5,1.5,fc="#f5f5f5",ec="#444")); yz(ax,x,y,s,9.5)
    for a,b in (((3.75,3.5),(4.25,3.5)),((7.75,3.5),(8.25,3.5)),((10,2.75),(10,1.85)),((8.25,1.1),(7.75,1.1)),((4.25,1.1),(3.75,1.1))): ok(ax,a,b)
CIZ["P63"]=(p63,(6,2.7))
o("surec_siralama","orta","Deney yönergesi hazırlayan Lara, adımları bir akış şemasına yerleştiriyor. Bir kutuyu boş bırakıyor. Arkadaşı son kutudaki yönergeyi de doğru bulmuyor.",
[("**Dördüncü kutuya yazılması gereken adımı belirleyiniz ve beşinci adım için gerekli olma nedenini açıklayınız.**","Işının aynaya çarptığı noktadan normali çiz. Gelme ve yansıma açıları normale göre ölçüldüğü için normal çizilmeden beşinci adım yapılamaz.",2,"Normali çizme adımını yazma 1 puan, açıların normale göre ölçüldüğünü belirtme 1 puandır."),
("**Altıncı kutudaki yönergeyi bilimsel çalışmaya uygun biçimde yeniden yazınız.**","Açılar arasında fark varsa düzeneği kontrol et, ölçümü yinele; farklı gelme açılarında da ölçüm yapıp sonuçları karşılaştır.",2,"Ölçümü yineleme ya da düzeneği kontrol etme önerisi 1 puan, sonuca birden çok ölçümü karşılaştırarak varma 1 puandır.")],"P63","Öğrenci eksik ve hatalı adımı yalnız akış şemasından bulur.")

GEM["P64"]=("""Two panels side by side, side view of the same calm lake with the same fisherman sitting on a wooden pier on the right, facing left. LEFT panel: the sun is very low above the left horizon; one pale yellow light beam comes in almost flat over the water, hits the water in front of him and is reflected almost flat into his face; he squints and shades his eyes with one hand. RIGHT panel: the sun is high in the sky, up on the left; the light beam comes down steeply to the same place on the water and is reflected steeply upward, passing high above his head; his eyes are open and relaxed. No arrows, no numbers, no text.""",["Sabah","Öğleye doğru"])
o("neden_sonuc","orta","Göl kıyısında balık tutan İlhan Dede, sabahları sudan yansıyan ışığın gözünü aldığını, öğleye doğru ise bu sorunun kalmadığını söylüyor.",
[("**İki durumda Güneş ışığının suya gelme açılarını karşılaştırınız.**","Sabah ışık suya yatık gelir, normalden uzaktır; gelme açısı büyüktür. Öğleye doğru ışık dik gelir, normale yakındır; gelme açısı küçüktür.",2,"Hangi durumda gelme açısının büyük olduğunu doğru yazma 1 puan, bunu ışının normale uzaklığıyla gerekçelendirme 1 puandır."),
("**Öğleye doğru yansıyan ışığın İlhan Dede'nin gözüne gelmemesinin nedenini açıklayınız.**","Gelme açısı küçülünce yansıma açısı da küçülür. Yansıyan ışık normale yakın, yani yukarı doğru gider ve başının üstünden geçer.",2,"Yansıma açısının küçüldüğünü yazma 1 puan, ışığın yukarı yönelip gözüne ulaşmadığını belirtme 1 puandır.")],"P64","Öğrenci ışığın geliş ve yansıma yönünü yalnız görselden alır.")

def p65(ax):
    a=["Asel","Berat","Cemre","Doğa"]; v=[1,8,2,5]; ax.bar(a,v,color="#90a4ae",ec="k",width=.55); [yz(ax,i,q+.45,f"{q}°",10) for i,q in enumerate(v)]; ax.set_ylim(0,10); ax.set_ylabel("İki açı arasındaki\nen büyük fark",fontsize=10); ax.tick_params(labelsize=10); ax.spines[["top","right"]].set_visible(False)
CIZ["P65"]=(p65,(4.8,2.8))
o("karar","kolay","Yansıma deneyini yapan dört öğrenci, ölçtükleri gelme ve yansıma açıları arasındaki en büyük farkı grafikte gösteriyor. Öğretmen, 2° ve daha küçük farkların ölçme sırasında oluşabileceğini söylüyor.",
[("**Ölçümleri yansıma kanununu destekleyen öğrencileri belirleyiniz ve bunu grafikteki değerlerle gerekçelendiriniz.**","Asel ve Cemre; farkları 1° ve 2°'dir, öğretmenin söylediği sınırı aşmaz.",2,"Öğrencilerden yalnız birini doğru gerekçeyle yazan ya da ikisini gerekçesiz yazan cevap 1 puan alır."),
("**Öteki öğrencilerin deneyde kontrol etmesi gereken iki noktayı yazınız.**","Açıölçerin merkezinin gelme noktasında olması ve normalin aynaya dik çizilmesi (aynanın kaymaması, açıların aynadan değil normalden okunması da kabul edilir).",2,"Ölçüm hatasını azaltan her uygun kontrol 1 puandır; \"daha dikkatli olmak\" puan almaz.")],"P65","Öğrenci farkları yalnız grafikten okur.")
