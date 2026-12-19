KOD="FB.6.3.5"; AD="İnsanda üremeyi sağlayan yapı ve organlar arasındaki ilişkileri çözümleyebilme"
from ciz import *
import textwrap
import matplotlib.patches as mp

# ---------------------------------------------------------------- yardımcı çizimler (yalnız bu kazanım)
def _kutu(ax,x,y,t,fc="#e3f2fd",ec="#1565c0",fs=9,w=None,stil="round,pad=.35"):
    ax.text(x,y,t if w is None else textwrap.fill(t,w),ha="center",va="center",fontsize=fs,
            bbox=dict(boxstyle=stil,fc=fc,ec=ec,lw=1.2),zorder=3)
def _ok(ax,a,b,et=None,fs=7.5,c="#444",dy=0):
    ax.annotate("",b,a,arrowprops=dict(arrowstyle="-|>",lw=1.3,color=c),zorder=2)
    if et: ax.text((a[0]+b[0])/2,(a[1]+b[1])/2+dy,et,ha="center",va="center",fontsize=fs,style="italic",color="#333",
                   bbox=dict(fc="white",ec="none",pad=.6),zorder=4)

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

def venn(sol,orta,sag,b1,b2):
    def f(ax):
        ax.set_xlim(-3.6,3.6); ax.set_ylim(-2.2,2.5); ax.set_aspect("equal"); ax.axis("off")
        ax.add_patch(mp.Circle((-.95,0),1.95,fc="#bbdefb",ec="#1565c0",alpha=.55,lw=1.5))
        ax.add_patch(mp.Circle((.95,0),1.95,fc="#f8bbd0",ec="#ad1457",alpha=.55,lw=1.5))
        ax.text(-1.7,2.15,b1,ha="center",fontsize=9.5,weight="bold"); ax.text(1.7,2.15,b2,ha="center",fontsize=9.5,weight="bold")
        for xs,L in ((-1.85,sol),(0,orta),(1.85,sag)):
            for i,t in enumerate(L): ax.text(xs,.75-.65*i,t,ha="center",va="center",fontsize=8.5)
    return (f,(5.6,3.7))

def eslestir(sol,sag,bag,baslik=""):
    def f(ax):
        n=len(sol); ax.set_xlim(-.3,10.3); ax.set_ylim(-.6,n-.2); ax.axis("off")
        for i,t in enumerate(sol): _kutu(ax,1.3,n-1-i,t,fc="#e3f2fd",fs=9)
        for i,t in enumerate(sag): _kutu(ax,7.6,n-1-i,t,fc="#fce4ec",ec="#ad1457",fs=9)
        for a,b in bag: ax.plot([2.65,5.35],[n-1-a,n-1-b],c="#333",lw=1.4); ax.plot([2.65,5.35],[n-1-a,n-1-b],"o",c="#333",ms=3)
        if baslik: ax.text(5,n-.45,baslik,ha="center",fontsize=9,weight="bold")
    return (f,(7.2,3.0))

def zaman_cizelgesi():
    def f(ax):
        seg=[(0,1,"#ce93d8"),(1,8,"#ffcc80"),(8,38,"#a5d6a7"),(38,40,"#90caf9")]
        for a,b,c in seg: ax.barh(0,b-a,left=a,height=.55,color=c,ec="#333")
        ax.text(4.5,0,"Embriyo\ndönemi",ha="center",va="center",fontsize=7.5,weight="bold")
        ax.text(23,0,"Fetüs dönemi",ha="center",va="center",fontsize=9.5,weight="bold")
        ax.annotate("Döllenme ve zigot,\nbölünmeler",(0.5,.28),(2,1.05),fontsize=8,ha="center",arrowprops=dict(arrowstyle="-",lw=.8))
        ax.annotate("Doğum",(39,.28),(38,1.0),fontsize=8.5,ha="center",arrowprops=dict(arrowstyle="-",lw=.8))
        ax.set_xlim(-.5,41); ax.set_ylim(-.6,1.5); ax.set_yticks([]); ax.set_xticks(range(0,41,4))
        ax.set_xlabel("Döllenmeden sonraki hafta"); ax.spines[["top","right","left"]].set_visible(False)
    return (f,(6.4,2.0))

def serit():
    def f(ax):
        ax.set_xlim(-.2,14.2); ax.set_ylim(-1.7,2.2); ax.set_aspect("equal"); ax.axis("off")
        for d in range(1,29):
            r=(d-1)//14; c=(d-1)%14; x=c; y=1-r*1.15
            ax.add_patch(mp.Rectangle((x,y),1,1,fc="#e53935" if d<=5 else "#fff",ec="#555"))
            ax.text(x+.5,y+.45,str(d),ha="center",va="center",fontsize=9,color="white" if d<=5 else "#222",weight="bold" if d<=5 else None)
            if d==14: ax.plot(x+.8,y+.8,marker="*",ms=13,color="#fbc02d",mec="#333")
        ax.add_patch(mp.Rectangle((0,-1.5),.6,.6,fc="#e53935",ec="#555")); ax.text(.8,-1.2,"Kanama günü",va="center",fontsize=9)
        ax.plot(6.3,-1.2,marker="*",ms=14,color="#fbc02d",mec="#333"); ax.text(6.7,-1.2,"Yumurtanın yumurtalıktan ayrıldığı gün",va="center",fontsize=9)
        ax.text(7,2.05,"Döngünün günleri",ha="center",fontsize=9.5,weight="bold")
    return (f,(6.6,2.2))

def iki_dongu():
    d1=[(1,7),(2,5),(3,3.5),(5,2),(7,3),(10,5),(14,8),(18,10),(21,12),(24,12.5),(27,12),(28,11)]
    d=d1+[(x+28,y) for x,y in d1[:9]]+[(52,13),(55,13.5),(58,14),(60,14.2)]
    def f(ax):
        ax.plot([a for a,_ in d],[b for _,b in d],"-o",ms=3.5,c="#c2185b")
        ax.set_xticks([1,8,15,22,29,36,43,50,57]); ax.set_xlim(0,61); ax.set_ylim(0,16)
        ax.set_xlabel("Gün"); ax.set_ylabel("Rahim iç çeperi kalınlığı (mm)"); ax.grid(alpha=.3); ax.spines[["top","right"]].set_visible(False)
    return (f,(6.0,3.0))

def kutle_cizgi():
    h=[12,16,20,24,28,32,36,40]; k=[14,100,300,600,1000,1700,2600,3400]
    def f(ax):
        ax.plot(h,k,"-o",c="#6a1b9a")
        for a,b in zip(h,k): ax.text(a,b+130,f"{b}",ha="center",fontsize=8)
        ax.set_xticks(h); ax.set_ylim(0,3900); ax.set_xlabel("Gebelik haftası"); ax.set_ylabel("Fetüsün ortalama kütlesi (g)")
        ax.grid(alpha=.3); ax.spines[["top","right"]].set_visible(False)
    return (f,(5.6,3.2))

def cember(asama,oklar=None,renk="#fff3e0",ec="#e65100",gen=(5.2,4.4),fs=8.5,r=(1.55,1.35)):
    """Döngü: kutular çember üzerinde; oklar: ok üzerindeki numaralar (isteğe bağlı)."""
    def f(ax):
        n=len(asama); ax.set_xlim(-2.6,2.6); ax.set_ylim(-2.1,2.1); ax.set_aspect("equal"); ax.axis("off")
        P=[(r[0]*np.sin(2*np.pi*i/n),r[1]*np.cos(2*np.pi*i/n)) for i in range(n)]
        for i in range(n):
            a,b=np.array(P[i]),np.array(P[(i+1)%n]); u=(b-a)/np.linalg.norm(b-a); s=.5 if n<=5 else .42
            ok(ax,tuple(a+u*s),tuple(b-u*s),c="#555",cs="arc3,rad=-.25")
            if oklar:
                m=(a+b)/2; m=m*1.32
                ax.text(m[0],m[1],oklar[i],ha="center",va="center",fontsize=9,weight="bold",bbox=dict(boxstyle="circle,pad=.2",fc="#fff9c4",ec="#555"))
        for (x,y),e in zip(P,asama):
            ax.text(x,y,e,ha="center",va="center",fontsize=fs,weight="bold",bbox=dict(boxstyle="round,pad=.35",fc=renk,ec=ec))
    return (f,gen)

def ogrenci_haritasi():
    def f(ax):
        ax.set_xlim(-1,10.4); ax.set_ylim(-.8,4.0); ax.axis("off")
        B=dict(Testis=(0,3.3),Sperm=(3,3.3),Yumurtalık=(0,1.5),Yumurta=(3,1.5),Döllenme=(6,2.4),Zigot=(9.1,2.4),Fetüs=(9.1,0),Embriyo=(5.6,0),Bebek=(2.0,0))
        for t,(x,y) in B.items(): _kutu(ax,x,y,t,fc="#fff8e1" if t in("Testis","Yumurtalık") else "#e8f5e9",ec="#555",fs=9.5)
        _ok(ax,(.75,3.3),(2.35,3.3),"üretir",dy=.28); _ok(ax,(1.0,1.5),(2.2,1.5),"üretir",dy=.28)
        _ok(ax,(3.6,3.2),(5.1,2.6)); _ok(ax,(3.8,1.6),(5.1,2.25))
        ax.text(6.0,1.75,"yumurta kanalında birleşir",fontsize=7.5,style="italic",ha="center")
        _ok(ax,(6.95,2.4),(8.45,2.4),"sonucunda\noluşur",dy=.4)
        _ok(ax,(9.1,2.05),(9.1,.38),"bölünerek\noluşur")
        _ok(ax,(8.5,0),(6.5,0),"rahimde gelişerek\ndönüşür",dy=.42)
        _ok(ax,(4.7,0),(2.7,0),"doğum kanalından\ndoğar",dy=.42)
    return (f,(7.6,3.2))

def klm_haritasi():
    def f(ax):
        ax.set_xlim(-1.3,9.3); ax.set_ylim(-.6,5.6); ax.axis("off")
        C=dict(Testis=(0,4.8),Yumurtalık=(8,4.8),K=(0,2.6),L=(8,2.6),M=(4,2.6),Embriyo=(4,.9),Fetüs=(8,.9))
        for t,(x,y) in C.items():
            harf=t in("K","L","M")
            ax.text(x,y,t,ha="center",va="center",fontsize=12 if harf else 9.5,weight="bold",
                    bbox=dict(boxstyle="circle,pad=.45" if harf else "round4,pad=.4",fc="#fff59d" if harf else "#e1f5fe",ec="#555",lw=1.3))
        _ok(ax,(0,4.4),(0,3.05),"üretir"); _ok(ax,(8,4.4),(8,3.05),"üretir")
        _ok(ax,(.5,2.6),(3.5,2.6)); _ok(ax,(7.5,2.6),(4.5,2.6))
        ax.text(4,3.35,"yumurta kanalında birleşir",ha="center",fontsize=8,style="italic")
        _ok(ax,(4,2.15),(4,1.3)); ax.text(4.2,1.72,"bölünür, rahim iç çeperine tutunur",fontsize=7.5,style="italic",va="center")
        _ok(ax,(4.8,.9),(7.3,.9),"9. haftadan sonra",dy=.3)
    return (f,(6.4,3.6))

def karar_akis():
    def f(ax):
        ax.set_xlim(-.4,10.4); ax.set_ylim(-.5,6.4); ax.axis("off")
        _kutu(ax,5,5.9,"Yumurta yumurtalıktan ayrılır ve yumurta kanalına geçer",w=40,fc="#e3f2fd")
        _kutu(ax,5,4.5,"Yumurta, kanalda bir spermle\nkarşılaştı mı?",fc="#fff9c4",ec="#f9a825",stil="round4,pad=.45")
        _ok(ax,(5,5.6),(5,4.95))
        _kutu(ax,2,3.0,"K",fc="#fff",ec="#333",fs=12); _kutu(ax,2,1.4,"L",fc="#fff",ec="#333",fs=12)
        _kutu(ax,8,3.0,"Yumurta canlılığını\nyitirir",fc="#f5f5f5",ec="#555"); _kutu(ax,8,1.4,"M",fc="#fff",ec="#333",fs=12)
        _ok(ax,(3.6,4.3),(2.3,3.35),"Evet",dy=.15); _ok(ax,(6.4,4.3),(7.7,3.5),"Hayır",dy=.15)
        _ok(ax,(2,2.65),(2,1.75)); _ok(ax,(8,2.5),(8,1.75))
        _kutu(ax,2,0,"Doğuma kadar gelişim",fc="#e8f5e9",ec="#2e7d32"); _kutu(ax,8,0,"Yeni döngü başlar",fc="#fce4ec",ec="#ad1457")
        _ok(ax,(2,1.05),(2,.35)); _ok(ax,(8,1.05),(8,.35))
    return (f,(6.4,4.0))

# ---------------------------------------------------------------- kodla çizilen veri görselleri
CIZ={
 "P02":tablo(["Kayıt","Kanamanın başladığı tarih","Kanama süresi"],
             [["1. kayıt","5 Ocak","5 gün"],["2. kayıt","2 Şubat","4 gün"],["3. kayıt","2 Mart","5 gün"],["4. kayıt","30 Mart","5 gün"]],gen=(5.6,2.2)),
 "P03":cubuk(["1. gün","5. gün","14. gün","21. gün","28. gün"],[7,2,8,12,11],"Rahim iç çeperi kalınlığı (mm)",renk="#f48fb1",ylim=(0,14)),
 "P06":akis(["Testis","Üretra","Sperm\nkanalı","Vücut\ndışı"],"#e1f5fe"),
 "P07":agac(["Döllenme rahimde gerçekleşir.","Zigot, yumurtalıkta oluşur.","Yumurta, yumurtalıkta üretilir.",
             "Sperm, rahimde üretilir.","Fetüs, zigottan önce oluşur.","Embriyo dönemi, fetüs döneminden önce gelir.","Sperm kanalı sperm üretir."]),
 "P09":tablo(["Özellik","Sperm","Yumurta"],
             [["Büyüklük (yaklaşık)","0,05 mm uzunluk","0,1 mm çap"],["Biçim","Baş ve kuyruk","Yuvarlak"],
              ["Hareket","Kuyruğunu çırparak yüzer","Kendi kendine hareket etmez"],["Bir seferde bırakılan sayı","Milyonlarca","Genellikle 1"]],gen=(6.2,2.2)),
 "P12":iki_dongu(),
 "P14":venn(["Testis","Sperm kanalı","Yardımcı bezler"],["Üreme hücresi\nüretir","","Rahim"],["Yumurtalık","Yumurta kanalı","Doğum kanalı"],
            "Erkek üreme sistemi","Dişi üreme sistemi"),
 "P15":tablo(["Bölge","Ulaşan sperm sayısı (yaklaşık)"],
             [["Doğum kanalına bırakılan","200 000 000"],["Rahme geçen","1 000 000"],["Yumurta kanallarına ulaşan","10 000"],
              ["Yumurtanın yanına ulaşan","200"],["Yumurtayı dölleyen","1"]],gen=(5.4,2.4)),
 "P17":tablo(["Yapı","Benzetme","Gerekçe"],
             [["Yumurtalık","Tohum deposu","Üreme hücrelerinin bulunup olgunlaştığı yer"],["Yumurta kanalı","Buluşma köprüsü","Yumurta ile spermin karşılaştığı yol"],
              ["Rahim","Kuluçka odası","Embriyonun tutunup geliştiği yer"],["Doğum kanalı","Üretim fabrikası","Yumurtanın üretildiği yer"]],gen=(6.6,2.2)),
 "P19":zaman_cizelgesi(),
 "P20":tablo(["Malzeme","İçi boş mu?","Esneyip genişler mi?","Bırakınca eski boyutuna döner mi?"],
             [["Cam kavanoz","Evet","Hayır","Boyutu hiç değişmez"],["Balon","Evet","Evet","Evet"],["Karton kutu","Evet","Hayır","Boyutu hiç değişmez"],
              ["Oyun hamuru topu","Hayır","Evet","Hayır"]],gen=(8.2,2.2)),
 "P22":cember(["1. Rahim iç çeperi\nkanamayla atılır","2. Yumurta olgunlaşır,\nçeper kalınlaşmaya\nbaşlar","3. Yumurta\nyumurtalıktan\nayrılır","4. Çeper en kalın\nhâline ulaşır"],
              renk="#fce4ec",ec="#ad1457",gen=(5.0,4.4),fs=8.2,r=(1.55,1.4)),
 "P24":tablo(["Yapı","Sistem","Görevi"],
             [["Testis","Erkek","Sperm üretir."],["Yardımcı bezler","Erkek","Spermlere sıvı katar."],["Yumurta kanalı","Dişi","Döllenmenin gerçekleştiği yerdir."],
              ["Rahim","Dişi","Yumurta üretir."],["Doğum kanalı","Dişi","Doğumda bebeğin çıktığı yoldur."]],gen=(5.6,2.5)),
 "P25":kutle_cizgi(),
 "P30":cember(["Bebek","Çocuk","Ergen","Yetişkin","Zigot","Embriyo","Fetüs"],oklar=[str(i) for i in range(1,8)],
              renk="#e8f5e9",ec="#2e7d32",gen=(4.8,4.4),fs=9,r=(1.6,1.45)),
 "P32":tablo(["No","İfade","Emir'in cevabı"],
             [["1","Sperm testiste üretilir.","D"],["2","Döllenme rahimde olur.","D"],["3","Zigot bölünerek embriyoyu oluşturur.","D"],
              ["4","Fetüs, embriyodan önce gelen dönemdir.","Y"],["5","Yumurta kanalı yumurtayı rahme taşır.","Y"]],gen=(5.6,2.5)),
 "P33":eslestir(["1. Testis","2. Yumurta kanalı","3. Rahim","4. Yumurtalık"],
                ["a. Yumurta üretir","b. Sperm üretir","c. Döllenmenin gerçekleştiği yerdir","d. Embriyonun geliştiği yerdir"],
                [(0,1),(1,3),(2,2),(3,0)]),
 "P34":ogrenci_haritasi(),
 # OYSS
 "P36":serit(),
 "P38":tablo(["Döllenmeden sonraki hafta","Yaklaşık boy (cm)"],[["8","2"],["12","7"],["20","25"],["28","37"],["36","47"],["40","50"]],gen=(4.6,2.6)),
 "P40":tablo(["Durum","Yumurtalık","Yumurta kanalları","Rahim iç çeperi"],
             [["1","Düzenli yumurta bırakıyor","İkisi de tıkalı","Her döngüde kalınlaşıyor"],["2","Düzenli yumurta bırakıyor","İkisi de açık","Hiç kalınlaşmıyor"],
              ["3","Yumurta bırakmıyor","İkisi de açık","Her döngüde kalınlaşıyor"]],gen=(6.8,1.9)),
 "P42":klm_haritasi(),
 "P44":karar_akis(),
 "P46":tablo(["Kart","Tarif"],
             [["1","Döllenme sonucu oluşan tek hücre"],["2","Rahim iç çeperine tutunmuş, ilk 8 haftadaki canlı"],
              ["3","9. haftadan doğuma kadar rahimde gelişen canlı"],["4","Kuyruğuyla yüzerek hareket eden üreme hücresi"]],gen=(5.6,2.2)),
}

# ---------------------------------------------------------------- Gemini istemleri
_DISI="a simple front-view textbook schematic of the human female reproductive organs shown as isolated organs only (no body outline, no skin): a central pink pear-shaped uterus with the wide end on top, two thin curving oviducts leaving the upper left and upper right corners of the uterus and arching outward and downward, ending in small fringed funnel openings, one oval purple ovary just below each funnel (close to it but not attached), and a short pink birth canal tube going straight down from the narrow bottom of the uterus"
_ISARET="Markers are small solid dark-grey geometric symbols (star, triangle, circle, square), each placed outside the organ with a thin dark-grey leader line whose end touches the structure; use each symbol only once."
GEM={
 "P01":("Single scene, front view, on a plain white table: a classroom-made model of the human female reproductive system built from everyday objects, laid flat and symmetrical. Center: one pink balloon shaped like an upside-down pear (wide end at top) representing the uterus. From the two upper corners of the balloon, one bendable drinking straw goes out to the left and one to the right, each arching upward and then downward; the free end of each straw is cut and slightly flared like a small funnel. Just below each flared straw end, NOT touching it, lies one small purple bead about the size of a grape. Attached to the narrow bottom of the balloon, pointing straight down, is a short, wide, transparent plastic hose piece. "+_ISARET+" Place a five-pointed star to the left of the balloon pointing at the balloon, a triangle above the RIGHT straw pointing at the middle of that straw, a circle to the left of the LEFT bead pointing at that bead, a square to the right of the bottom hose pointing at the hose. No people, no hands, no human body. No text, letters or numbers anywhere.",[]),
 "P04":("Four equal square panels in one row, left to right, each with a thin grey border, each showing ONE early human developmental stage in simple textbook diagram style; all four drawn at about the same display size (not to real scale). Panel 1: an early embryo: a small curled C-shaped pinkish body with a large head region, tiny limb buds and a tail-like lower end, no face details. Panel 2: a single round cell with one nucleus in the centre, surrounded by a thin clear outer layer (a fertilized egg). Panel 3: a fetus in curled position with a clearly formed head, face profile, arms, hands, legs and feet, with an umbilical cord leaving the panel edge. Panel 4: a round ball made of about sixteen small round cells packed together, with a thin clear outer layer around it. Do not draw any sperm. No text, letters or numbers in the image; leave an empty band under the panels.",["K","L","M","N"]),
 "P05":("Three equal panels in one row, left to right. Each panel shows "+_DISI+". All three panels identical except the oviducts. Panel 1: both oviducts open, uniform light pink along their whole length. Panel 2: the LEFT oviduct has a clearly visible dark grey plug filling and pinching the tube in its middle section; the right oviduct is open and normal. Panel 3: BOTH oviducts have the same dark grey plug in their middle sections. Ovaries, uterus and birth canal look healthy and identical in all panels. No egg cells, no sperm. No text, letters or numbers; leave an empty band under the panels.",["1. durum","2. durum","3. durum"]),
 "P08":("Two panels side by side. Left panel: a simplified textbook schematic of the male reproductive organs as isolated internal organs, front view, no body outline and no skin: two oval testes at the bottom left and bottom right; from each testis a thin tube (sperm duct) runs upward, curves inward over the top and comes down to join a single central tube (urethra) that runs straight down the middle; two small rounded accessory glands sit where the ducts join the central tube. Right panel: "+_DISI+". Colour coding is identical in both panels: testes and ovaries filled with LIGHT green; sperm ducts and oviducts filled with DARK blue; every other structure (urethra, accessory glands, uterus, birth canal) filled with light grey. Light green and dark blue must look clearly different even in greyscale. No text, letters or numbers; leave an empty band under the panels.",["Erkek üreme sistemi","Dişi üreme sistemi"]),
 "P10":("Single image: a textbook-style cross-section diagram of a pregnant uterus, shown isolated (no mother's body, no skin). A thick pink-brown muscular uterine wall forms a large oval sac. Inside, a fetus in curled head-down position floats in light-blue fluid enclosed by a thin transparent membrane. A dark-red disc-shaped placenta is attached to the inner upper-right wall. A coiled umbilical cord connects the fetus's belly to the placenta. At the bottom, the narrow neck of the uterus leads down to a short birth canal. "+_ISARET+" Place a star on the right side pointing at the placenta, a triangle pointing at the middle of the umbilical cord, a circle on the left side pointing at the light-blue fluid (not at the fetus), and a square at the lower left pointing at the thick muscular wall. No text, letters or numbers.",[]),
 "P11":("Single magnified schematic of a short segment of the human oviduct cut lengthwise and shown horizontally across the image. The LEFT end opens into a fringed funnel (the side near the ovary; draw a small purple oval ovary just outside it). The RIGHT end opens into the edge of a larger pink cavity representing the uterus. The inner wall of the tube, top and bottom, is lined with many tiny hair-like cilia, ALL tilted in the same direction, toward the right (uterus) end. One large round egg cell sits in the middle of the tube. Several short thin dark arrows inside the tube, near the cilia, all point to the right toward the uterus. No sperm cells. No text, letters or numbers.",[]),
 "P13":("Three equal panels side by side, each looking like a neat drawing in a school notebook (but still flat vector style) on white. Use the same pastel colours in all panels: big cells light pink, small cells light blue. Panel 1: one LARGE round cell that has a long wavy tail, and next to it six SMALL cells that also each have a long tail (both kinds of cell have tails). Panel 2: one LARGE round cell with NO tail, surrounded by about ten MUCH SMALLER cells, each with an oval head and a long thin wavy tail. Panel 3: one LARGE cell with an oval head and a long wavy tail, and next to it one much SMALLER round cell with no tail. No text, letters or numbers; leave an empty band under the panels.",["Elif","Kaan","Duru"]),
 "P16":("Single scene, front view, on a plain white table: a classroom model of the male reproductive system made of everyday objects, no people and no hands. At the bottom centre, a small light-brown cloth pouch holds two blue rubber balls side by side. From the top of EACH ball a thin transparent plastic tube rises upward (one from the left ball, one from the right ball); each tube loops up and over, and the two tubes come together and join into ONE single wider white tube in the centre, which runs straight down past the pouch and ends with an open end at the bottom. Shortly before the joining point, each thin tube has its own small yellow sponge cube attached to its side. The thin tube coming from the LEFT ball has ONE tight, clearly visible knot tied in it, located between the left ball and the left yellow sponge cube. The right thin tube and the wide white tube have NO knot. No text, letters or numbers.",[]),
 "P18":("Three equal panels in one row. Each panel shows "+_DISI+"; draw the inner lining of the uterus as a distinct soft layer. Panel 1: the inner lining of the uterus is very thick and contains many small red blood vessels; a small pale, shrinking round egg cell lies inside one oviduct. Panel 2: the inner lining is breaking apart into small fragments and red fluid flows down through the birth canal; the remaining lining is thin. Panel 3: on the right ovary a round egg cell is being released from the ovary surface toward the funnel of the right oviduct; the uterine lining is of medium thickness. No sperm. No text, letters or numbers; leave an empty band under the panels.",["K","L","M"]),
 "P21":("Three equal panels side by side, each a simple side view of the SAME standing adult woman, fully clothed in a plain loose long dress, drawn as a light-grey silhouette outline without body details; the uterus is shown through the silhouette as a pink shape in the lower abdomen. Panel 1: the uterus is small, about pear size, low in the pelvis; the belly is flat. Panel 2: the uterus is enlarged up to the level of the navel and contains a small curled fetus; the belly is moderately rounded. Panel 3: the uterus is very large, reaching up under the ribs, and contains a large head-down fetus; the belly is large and round. Same scale in all panels. No text, letters or numbers; leave an empty band under the panels.",["Gebelik öncesi","Gebeliğin 5. ayı","Gebeliğin 9. ayı"]),
 "P23":("Single image: "+_DISI+". Show the journey of ONE egg on the RIGHT side as a sequence of small drawings along a thin dotted path: (a) a round egg just released beside the right ovary at the oviduct funnel; (b) in the outer third of the right oviduct, close to the ovary, the egg with a few tiny tailed sperm cells around it and exactly one sperm touching it; (c) further along the oviduct toward the uterus, one cell divided into two; (d) further along, still clearly inside the oviduct, a group of four cells; (e) at the point where the oviduct enters the uterus, a small ball of many cells; (f) a small ball of cells embedded in the thick inner lining of the upper uterine wall. "+_ISARET+" Place a star pointing at drawing (b), a triangle pointing at drawing (d), a circle pointing at drawing (e), and a square pointing at drawing (f). No text, letters or numbers.",[]),
 "P26":("Four equal panels in one row, each a small poster with a light cream background and a thin border. Each poster shows the identical drawing: "+_DISI+". In each poster ONE small bright pink dot containing a tiny curled embryo shape is placed at a different location: poster 1: on the surface of the left ovary; poster 2: inside the middle of the right oviduct; poster 3: embedded in the inner wall of the upper part of the uterine cavity; poster 4: inside the birth canal. Nothing else differs. No text, letters or numbers; leave an empty band under the panels.",["1. afiş","2. afiş","3. afiş","4. afiş"]),
 "P27":("Single image: a simplified textbook schematic of the male reproductive organs as isolated internal organs, front view, no body outline and no skin: two oval testes at the bottom; from each testis a thin sperm duct runs upward, curves inward over the top and comes down toward the centre; small rounded accessory glands sit where the ducts join a single central tube (urethra), which runs straight down the middle and ends at the bottom. "+_ISARET+" Place a star pointing at the RIGHT testis, a triangle pointing at the RIGHT sperm duct about halfway up, a circle pointing at one accessory gland, and a square pointing at the lower end of the central urethra. No text, letters or numbers.",[]),
 "P28":("Single scene in a clean, bright health-clinic room. A female family doctor in a white coat stands to the left of a table and points with a long thin pointer stick at a large plastic anatomical model of the female reproductive organs mounted upright on a stand on the table (organs only, front view: pink pear-shaped uterus, two curving oviducts, two oval ovaries, short birth canal; no body). The tip of the pointer clearly touches the MIDDLE of the left curving oviduct, not the ovary and not the uterus. A middle-school girl in plain school clothes holding a notebook stands to the right of the table, watching. No text, letters or numbers; no posters with writing.",[]),
 "P29":("Two equal panels side by side, each a magnified schematic cross-section of a small rectangular piece of the uterine wall drawn at the SAME scale and width: a muscular outer layer (pink-brown) at the bottom and the inner lining layer on top facing the empty uterine cavity (white space above). Panel 1: the inner lining is very thin and pale, with almost no blood vessels. Panel 2: the inner lining is about four times thicker, soft-looking, with many small branching red blood vessels and small tube-like glands. The muscular layer is identical in both panels. No text, letters or numbers; leave an empty band under the panels.",["1. kesit","2. kesit"]),
 "P31":("Two equal panels side by side, textbook cross-section style, showing an isolated uterus only (no mother's body, no skin). Panel 1: a full-term fetus in head-down position inside a large relaxed uterus; the birth canal below is closed and narrow. Panel 2: the same uterus is a little smaller and its muscular wall looks visibly thicker and squeezed; several short thick dark arrows placed OUTSIDE the uterine wall point inward toward the fetus; the fetus's head has moved down into the now widened birth canal. No text, letters or numbers; leave an empty band under the panels.",["1. aşama","2. aşama"]),
 # OYSS
 "P35":("Single image: "+_DISI+". "+_ISARET+" Place a star pointing at the LEFT ovary, a triangle pointing at the middle of the LEFT oviduct, a circle pointing at the body of the uterus, and a square pointing at the birth canal. No egg cells, no sperm, no fetus. No text, letters or numbers.",[]),
 "P37":("Single magnified schematic on white: one large round egg cell (light pink, with a visible nucleus and a clear outer layer) in the centre; around it about fifteen tiny sperm cells (oval head, long thin tail), all much smaller than the egg, approaching from different directions; exactly ONE sperm's head has passed into the outer layer and touches the egg membrane, all the others are still outside the outer layer. No text, letters or numbers.",[]),
 "P39":("Three equal circular microscope fields of view side by side, each with a black ring edge and a very light background, same magnification. Field 1: about thirty sperm cells with normal oval heads and long wavy tails, spread out, each with tiny motion lines behind the tail. Field 2: about thirty sperm cells, but most have very short, bent or missing tails, and there are NO motion lines. Field 3: only four sperm cells, all with normal long tails and motion lines. No text, letters or numbers; leave an empty band under the panels.",["1. örnek","2. örnek","3. örnek"]),
 "P41":("Three posters hanging side by side on a plain school corridor wall (only the posters, no people). Each poster shows one horizontal row of five small pictures connected by short arrows from left to right, in the same simple style and colours. Poster 1: an egg cell with one sperm touching it -> a single round cell -> a ball of cells -> a small curled early embryo -> a fetus with arms and legs. Poster 2: an egg cell with one sperm touching it -> a single round cell -> a fetus with arms and legs -> a small curled early embryo -> a newborn baby wrapped in a blanket. Poster 3: a single round cell -> an egg cell with one sperm touching it -> a ball of cells -> a small curled early embryo -> a fetus with arms and legs. No text, letters or numbers on the posters; leave an empty band under the posters.",["1. afiş","2. afiş","3. afiş"]),
 "P43":("Single magnified schematic on white: one oval purple ovary on the left; on its surface a small bulge is bursting and releasing a round egg cell. To the right of the ovary is the open, fringed, funnel-shaped end of the oviduct, with finger-like fringes curving around the ovary and nearly touching it but NOT attached to it; the released egg is moving toward the funnel opening, shown with one short thin arrow. The oviduct continues to the right as a pink tube. No sperm. No text, letters or numbers.",[]),
 "P45":("Single scene, front view, on a plain white table: a student-made play-dough model of the female reproductive organs. A pink pear-shaped uterus (wide end on top) in the centre with a short pink tube below it. Two purple oval ovaries are pressed DIRECTLY onto the left and right upper corners of the uterus and touch it; there are NO tubes, straws or channels anywhere between the ovaries and the uterus. No people, no hands. No text, letters or numbers.",[]),
}

# ---------------------------------------------------------------- TEST
T=[]
def t(**k): T.append(k)

t(tip="model-benzetme",kalip="görselli",z="kolay",g="P01",
  k="Okul biyoloji kulübü, dişi üreme sistemini balon, pipet, boncuk ve hortum parçasıyla modelledi. Kulüp sorumlusu her malzemenin yanına farklı bir işaret yerleştirdi.\n\n**Bu modelde sperm ile yumurtanın karşılaştığı yapıyı temsil eden malzeme hangi işaretle gösterilmiştir?**",
  s=["Üçgen","Yıldız","Daire","Kare"],
  cel=[None,"Yıldız armut biçimli balonu, yani rahmi gösterir; rahim embriyonun geliştiği yerdir, döllenme yeri değildir.",
       "Daire boncuğu, yani yumurtalığı gösterir; yumurta burada oluşur ama spermle burada karşılaşmaz.",
       "Kare alttaki hortumu, yani doğum kanalını gösterir; spermler buradan geçer ama döllenme burada olmaz."],
  coz="Modelde balonun iki yanından çıkan pipetler, boncukları (yumurtalıklar) balona (rahim) bağlar; bu nedenle pipetler yumurta kanallarını temsil eder ve üçgen pipetin yanındadır. Sperm ile yumurtanın karşılaşması, yani döllenme, yumurta kanalında gerçekleşir. En güçlü çeldirici yıldızdır: balon rahmi temsil eder ve rahim döllenmenin değil, embriyonun gelişiminin gerçekleştiği yerdir.")

t(tip="veri yorumlama",kalip="görselli",z="orta",g="P02",
  k="Sağlık bilgisi dersinde örnek olarak bir yetişkinin 2027 yılındaki âdet kayıtları tabloda verilmiştir. 2027 yılında şubat ayı 28, mart ayı 31 gündür.\n\n**Döngü aynı düzende sürerse bir sonraki kanamanın hangi tarihte başlaması beklenir?**",
  s=["27 Nisan","30 Nisan","2 Mayıs","28 Nisan"],
  cel=[None,"Döngünün her ayın aynı gününde başladığı sanılmıştır; kayıtlar ise 28 günlük aralık gösterir.",
       "Süre kanamanın bittiği günden sayılmıştır; döngü, bir kanamanın başladığı günden sonrakinin başladığı güne kadar sayılır.",
       "Mart ayının 31 gün çektiği hesaba katılmamıştır."],
  coz="Tablodaki başlangıç tarihleri arasındaki süre 5 Ocak → 2 Şubat, 2 Şubat → 2 Mart ve 2 Mart → 30 Mart için hep 28 gündür; yani döngü yaklaşık 28 günlüktür. 30 Mart'a 28 gün eklendiğinde (mart 31 gün çektiği için) 27 Nisan bulunur. En güçlü çeldirici 30 Nisan'dır; kayıtlar döngünün takvimde her ayın aynı gününe değil, 28 günlük aralığa bağlı olduğunu gösterir.")

t(tip="veri yorumlama",kalip="grafikli",z="orta",g="P03",
  k="Bir sağlık kitapçığında, âdet döngüsünün bazı günlerinde rahim iç çeperinin kalınlığı sütun grafiğiyle gösterilmiştir. Grafikte 1. gün, kanamanın başladığı gündür.\n\n**Grafiğe dayanarak aşağıdaki yorumlardan hangisi yapılabilir?**",
  s=["Çeper 1. ile 5. gün arasında incelmiştir; bu dönem kanama dönemine karşılık gelir.",
     "Çeper döngünün tüm günlerinde düzenli olarak kalınlaşmaya devam etmiştir.",
     "Çeper en kalın hâline yumurtanın ayrıldığı 14. günde ulaşmıştır.",
     "Çeperin 5. günden sonra kalınlaşması, yumurtanın rahimde üretildiğini gösterir."],
  cel=[None,"Grafikte kalınlık 1. günde 7 mm iken 5. günde 2 mm'ye düşmüştür; sürekli bir artış yoktur.",
       "14. günde 8 mm, 21. günde 12 mm ölçülmüştür; en kalın değer 14. günde değildir.",
       "Yumurta yumurtalıkta üretilir; çeperin kalınlaşması olası bir embriyo için hazırlıktır."],
  coz="Grafikte çeper 1. günde 7 mm iken 5. günde 2 mm'ye inmiştir; bu incelme, çeperin kanamayla atıldığı âdet kanaması dönemine karşılık gelir. Ardından çeper 14. günde 8 mm'ye, 21. günde 12 mm'ye kalınlaşır. 'En kalın hâli 14. günde' çeldiricisi yumurtanın ayrılma günüyle karıştırılmıştır; grafikteki en büyük değer 21. güne aittir.")

t(tip="sıralama-süreç",kalip="görselli",z="orta",g="P04",
  k="Bir fen öğretmeni, döllenmeden sonraki gelişim aşamalarını gösteren dört kartı karışık sırayla tahtaya astı.\n\n**Kartlar döllenmeden doğuma doğru sıralanırsa doğru dizilim hangisi olur?**",
  s=["L - N - K - M","N - L - K - M","L - K - N - M","K - L - N - M"],
  cel=[None,"N'deki hücre topu, tek hücreli zigotun (L) bölünmesiyle oluşur; zigottan önce gelemez.",
       "K'deki kıvrık embriyo, hücre topundan (N) sonra oluşur; hücre bölünmeleri embriyodan önce gelir.",
       "K, kol ve bacak taslakları olan embriyodur; tek hücreli zigottan (L) önce olamaz."],
  coz="L kartındaki tek hücre, döllenmeyle oluşan zigottur. Zigot bölünerek N'deki hücre topunu oluşturur; bu yapı rahimde gelişerek K'deki kıvrık embriyoya, embriyo da yüzü, el ve ayakları belirgin M'deki fetüse dönüşür. En güçlü çeldirici 'L - K - N - M'dir; hücre topu, organ taslaklarının görüldüğü embriyodan önce oluşur.")

t(tip="varsayım",kalip="görselli",z="zor",g="P05",
  k="Aile sağlığı merkezinde bir hemşire, yumurta kanallarındaki tıkanıklıkların etkisini üç şemayla anlatıyor. Şemalardaki koyu gri bölgeler kanalın tamamen tıkandığı yerleri gösteriyor; yumurtalıklar ve rahim üç durumda da sağlıklıdır.\n\n**Hangi durumlarda sperm ile yumurtanın yumurta kanalında karşılaşması mümkün olabilir?**",
  s=["1 ve 2","Yalnız 1","Yalnız 3","1, 2 ve 3"],
  cel=[None,"2. durumda yalnız bir kanal tıkalıdır; öbür taraftaki yumurtalıktan ayrılan yumurta açık kanalda spermle karşılaşabilir.",
       "3. durumda iki kanal da tıkalıdır; spermler yumurtaya ulaşamaz.",
       "3. durumda iki kanal da tıkalı olduğundan karşılaşma mümkün değildir."],
  coz="Döllenme için spermin rahimden yumurta kanalına ilerleyip yumurtayla karşılaşması gerekir. 1. durumda iki kanal da açıktır; 2. durumda yalnız bir kanal tıkalıdır ve açık taraftaki yumurtalıktan ayrılan yumurta o kanalda spermle karşılaşabilir. 3. durumda iki kanalda da tıkanıklık olduğundan karşılaşma olmaz. 'Yalnız 1' çeldiricisi, tek kanal tıkanınca döllenmenin tamamen imkânsız olduğu yanılgısına dayanır.")

t(tip="hata bulma",kalip="görselli",z="kolay",g="P06",
  k="Arda, spermin üretildiği yerden vücut dışına kadar izlediği yolu bir akış şemasıyla defterine çizdi.\n\n**Arda'nın şemasındaki hata için aşağıdakilerden hangisi söylenebilir?**",
  s=["Sperm kanalı ile üretranın yerleri karıştırılmıştır.","Spermin üretildiği organ yanlış yazılmıştır.",
     "Şemaya yumurta kanalı eklenmesi gerekir.","Okların yönü baştan sona ters çizilmiştir."],
  cel=[None,"Şemada yol testisten başlatılmıştır; sperm gerçekten testiste üretilir.",
       "Yumurta kanalı dişi üreme sistemine aittir; spermin erkek vücudundaki yolunda yer almaz.",
       "Oklar testisten vücut dışına doğrudur; sorun yalnız iki kutunun sırasındadır."],
  coz="Sperm testiste üretilir, sperm kanalıyla taşınır ve en son üretra yoluyla vücut dışına çıkar. Arda'nın şemasında testisten sonra üretra, ondan sonra sperm kanalı gelmektedir; yani bu iki yapının yeri karışmıştır. Testis doğru yerde olduğu için 'üretildiği organ yanlış' seçeneği hatalıdır.")

t(tip="D-Y değerlendirme",kalip="görselli",z="zor",g="P07",
  k="Fen öğretmeni bir tanılayıcı dallanmış ağaç etkinliği hazırladı. Öğrenci ilk ifadeden başlıyor; ifadeyi doğru bulursa D, yanlış bulursa Y okunu izleyerek bir çıkışa ulaşıyor.\n\n**Tüm ifadeleri doğru değerlendiren bir öğrenci hangi çıkışa ulaşır?**",
  s=["5","4","6","8"],
  cel=[None,"Döllenmenin rahimde olduğunu düşünen öğrenci ilk ifadeye D der; ardından iki ifadeye Y diyerek 4. çıkışa ulaşır.",
       "Embriyo döneminin fetüsten önce geldiğini bilmeyen öğrenci son ifadeye Y der ve 6. çıkışa ulaşır.",
       "Yumurtanın yumurtalıkta üretildiğini bilmeyen öğrenci ikinci ifadeye Y der; bu yol 8. çıkışa çıkar."],
  coz="'Döllenme rahimde gerçekleşir.' ifadesi yanlıştır (döllenme yumurta kanalında olur); Y okuyla 'Yumurta, yumurtalıkta üretilir.' ifadesine geçilir. Bu ifade doğrudur; D okuyla 'Embriyo dönemi, fetüs döneminden önce gelir.' ifadesine ulaşılır, o da doğru olduğundan D okuyla 5. çıkışa varılır. 6. çıkış en güçlü çeldiricidir; embriyo ile fetüs dönemlerinin sırasını karıştıran öğrenci son ifadede Y'yi seçer.")

t(tip="karşılaştırma",kalip="görselli",z="orta",g="P08",
  k="Ders kitabındaki bir sayfada erkek ve dişi üreme sistemleri yan yana çizilmiş, görevi benzeyen yapılar aynı renge boyanmıştır.\n\n**Açık yeşil ve koyu mavi boyanan yapıların ortak görevleri hangi seçenekte doğru verilmiştir?**",
  s=["Açık yeşil: üreme hücresi üretmek; koyu mavi: üreme hücresini taşımak",
     "Açık yeşil: üreme hücresini taşımak; koyu mavi: üreme hücresi üretmek",
     "Açık yeşil: embriyoyu barındırmak; koyu mavi: döllenmeyi sağlamak",
     "Açık yeşil: döllenmeyi sağlamak; koyu mavi: embriyoyu barındırmak"],
  cel=[None,"Görevler ters eşleştirilmiştir; açık yeşil testis ve yumurtalık üretir, koyu mavi kanallar taşır.",
       "Embriyoyu barındıran yapı rahimdir ve gri boyanmıştır; testis embriyo barındırmaz.",
       "Döllenme testiste ya da yumurtalıkta değil, yumurta kanalında olur; sperm kanalında ise döllenme olmaz."],
  coz="Görselde açık yeşil boyanan yapılar testisler ve yumurtalıklardır; ikisi de üreme hücresi (sperm ve yumurta) üretir. Koyu mavi yapılar sperm kanalları ve yumurta kanallarıdır; ikisi de üreme hücresini taşır. Ters eşleştirme yapan seçenek en güçlü çeldiricidir; kanalların hücre üretmediği, yalnız taşıdığı unutulmamalıdır.")

t(tip="karşılaştırma",kalip="görselli",z="kolay",g="P09",
  k="Zeynep, bilgi kartlarından sperm ve yumurta hücresine ait bazı özellikleri tabloya aktardı.\n\n**Tablodaki verilere göre hangi karşılaştırma doğrudur?**",
  s=["Yumurta spermden büyüktür ve kendi kendine hareket edemez.","Sperm yumurtadan büyüktür ve bir seferde tek tane bırakılır.",
     "İki hücre de kuyruğunu çırparak yüzer.","Yumurta bir seferde milyonlarca bırakılır, sperm genellikle tektir."],
  cel=[None,"Tabloda sperm 0,05 mm, yumurta 0,1 mm'dir; ayrıca sperm milyonlarca bırakılır.",
       "Tabloya göre yalnız sperm kuyrukludur; yumurta yuvarlaktır ve kendiliğinden hareket etmez.",
       "Sayılar ters okunmuştur; tabloda milyonlarca olan sperm, genellikle 1 olan yumurtadır."],
  coz="Tabloda yumurtanın çapı yaklaşık 0,1 mm, spermin uzunluğu yaklaşık 0,05 mm olarak verilmiştir; yani yumurta daha büyüktür. Hareket satırında yumurtanın kendi kendine hareket etmediği yazılıdır. Sayıların yer değiştirdiği son seçenek en güçlü çeldiricidir; tabloya göre bir seferde milyonlarca sperm, genellikle tek yumurta bırakılır.")

t(tip="gözlem yorumlama",kalip="görselli",z="orta",g="P10",
  k="Gebe kadınlar için hazırlanan bir bilgilendirme kitapçığında rahim kesiti çizilmiş ve bazı yapılar işaretlerle gösterilmiştir.\n\n**Annenin kanındaki besin ve oksijenin bebeğe geçtiği yapı ile bu maddeleri bebeğe ileten yapı sırasıyla hangi işaretlerle gösterilmiştir?**",
  s=["Yıldız - Üçgen","Üçgen - Yıldız","Daire - Üçgen","Kare - Yıldız"],
  cel=[None,"Sıra ters verilmiştir; alışverişin yapıldığı yer plasenta (yıldız), iletim yolu göbek bağıdır (üçgen).",
       "Daire bebeği saran sıvıyı gösterir; bu sıvı bebeği darbelere karşı korur, madde alışverişi yapmaz.",
       "Kare rahmin kaslı duvarını gösterir; bu duvar doğumda kasılır ama madde alışverişini sağlamaz."],
  coz="Görselde yıldız, rahim duvarına yapışık disk biçimli plasentayı gösterir; anne ile bebek arasındaki besin, oksijen ve atık alışverişi burada olur. Üçgen, bebeğin karnından plasentaya uzanan göbek bağını gösterir; maddeler bebeğe bu bağ ile ulaşır. 'Üçgen - Yıldız' seçeneği aynı yapıları ters sırayla verdiği için en güçlü çeldiricidir.")

t(tip="görüş değerlendirme",kalip="bağlam",z="orta",
  k="Biyoloji kulübünde, bir kaza sonucu sperm kanalları hasar gören bir kişinin durumu tartışılıyor. Öğrencilerin görüşleri şöyledir:\nDefne: Testisler sperm üretmeyi tamamen bırakır.\nYusuf: Üretilen spermler vücut dışına taşınamaz.\nEcrin: Kişi idrar yapamaz hâle gelir.\nMira: Yardımcı bezler sperm üretmeye başlar.\n\n**Hangi öğrencinin görüşü bilimsel olarak doğrudur?**",
  s=["Yusuf","Defne","Ecrin","Mira"],
  cel=[None,"Testis ayrı bir organdır; kanalın hasar görmesi testisin sperm üretmesini doğrudan durdurmaz.",
       "İdrar boşaltım sisteminden gelip üretraya ulaşır; sperm kanallarından geçmez.",
       "Yardımcı bezler spermlere sıvı katar; sperm üretmez."],
  coz="Sperm kanalları, testiste üretilen spermleri üretraya taşıyan yoldur. Bu yol hasar görürse spermler üretilse bile vücut dışına ulaşamaz; bu yüzden Yusuf'un görüşü doğrudur. Ecrin'in görüşü en güçlü çeldiricidir; üretra hem idrarın hem spermin geçtiği ortak yol olsa da idrar sperm kanallarından geçmez.")

t(tip="neden-sonuç",kalip="görselli",z="zor",g="P11",
  k="Yumurta kanalının iç yüzeyini büyütülmüş olarak gösteren bir şemada, kanal duvarındaki küçük tüy benzeri yapılar ve kanal içindeki akış oklarla verilmiştir.\n\n**Bir hastalık nedeniyle bu tüy benzeri yapılar hareket edemezse aşağıdakilerden hangisi beklenir?**",
  s=["Yumurtanın rahme doğru taşınması yavaşlar ya da durur.","Yumurtalık yeni yumurta üretmeyi bırakır.",
     "Rahim iç çeperi her ay kalınlaşamaz.","Spermler yumurta kanalında üretilmeye başlar."],
  cel=[None,"Yumurtalık ayrı bir organdır; kanaldaki yapıların durması yumurta oluşumunu engellemez.",
       "Çeperin kalınlaşması rahimde gerçekleşir; kanal duvarındaki yapılarla ilgili değildir.",
       "Sperm testiste üretilir; yumurta kanalında hiçbir koşulda sperm üretilmez."],
  coz="Şemada tüy benzeri yapıların hepsi rahim tarafına doğru eğilmiş, oklar da yumurtayı rahme doğru göstermektedir; demek ki bu yapılar yumurtayı yumurtalık tarafından rahme doğru iter. Hareket edemezlerse yumurtanın ya da döllenmiş hücrenin rahme taşınması yavaşlar veya durur. 'Yumurtalık yumurta üretmeyi bırakır' çeldiricisi yanlıştır; yumurta üretimi kanalda değil yumurtalıkta gerçekleşir.")

t(tip="veri yorumlama",kalip="grafikli",z="zor",g="P12",
  k="Hastanedeki bir hekim, bir kadının rahim iç çeperi kalınlığını 60 gün boyunca ultrasonla izledi ve sonuçları çizgi grafiğe aktardı. Grafikte 1. gün, bir âdet kanamasının başladığı gündür.\n\n**Grafiğe göre aşağıdaki yorumlardan hangisi en uygundur?**",
  s=["İkinci döngüde döllenme olmuş, gelişen embriyo için çeper korunmuş olabilir.",
     "İkinci döngüde yumurtalıklar hiç yumurta bırakmamış olmalıdır.",
     "Birinci döngüde rahimde bir embriyo gelişmeye başlamıştır.",
     "Çeperin kalın kalması, kanamanın daha uzun sürdüğünü gösterir."],
  cel=[None,"Yumurta bırakılmasa döllenme olmaz; döllenme olmayınca çeper döngü sonunda incelip atılırdı.",
       "Birinci döngünün sonunda (29. gün civarı) çeper hızla incelmiştir; bu, döllenme olmadığını ve kanamanın başladığını gösterir.",
       "Kanama sırasında çeper incelir; çeperin kalın kalması kanama olmadığını gösterir."],
  coz="Grafikte birinci döngünün sonunda, 29. gün civarında çeper hızla incelmiştir; bu, döllenme olmadığı için çeperin kanamayla atıldığını gösterir. İkinci döngüde ise 56. günden sonra beklenen incelme olmamış, çeper kalınlaşmayı sürdürmüştür. Bu durum döllenme olup embriyonun rahme tutunduğunu düşündürür. 'Birinci döngüde embriyo gelişmiştir' çeldiricisi, birinci döngü sonundaki incelmeyi gözden kaçıran öğrenciyi yakalar.")

t(tip="öncüllü çıkarım",kalip="öncüllü",z="kolay",sira=True,dogru="I ve III",
  k="Bilgilendirme afişi hazırlayan Kerem, afişe yazmak için şu ifadeleri seçti:\nI. Döllenme sonucu oluşan ilk hücre zigottur.\nII. Embriyo, doğuma kadar yumurta kanalında gelişir.\nIII. Sperm hücreleri testislerde üretilir.\n\n**Kerem'in seçtiği ifadelerden hangileri bilimsel olarak doğrudur?**",
  s=ONC,
  cel=["III. ifade de doğrudur; sperm testislerde üretilir.","II. ifade yanlıştır; embriyo yumurta kanalında değil rahimde gelişir.",None,
       "I. ifade doğrudur; II. ifade ise yanlıştır, embriyo rahimde gelişir."],
  coz="Sperm ile yumurtanın birleşmesiyle oluşan ilk hücreye zigot denir (I doğru). Sperm hücreleri testislerde üretilir (III doğru). Embriyo ise yumurta kanalında değil, rahim iç çeperine tutunarak rahimde gelişir; II yanlıştır. 'I ve II' çeldiricisi, döllenmenin yeri ile gelişmenin yerini karıştıran öğrenciyi yakalar.")

t(tip="hata bulma",kalip="görselli",z="kolay",g="P13",
  k="Fen dersinde üç öğrenciden, mikroskop görüntülerinden yararlanarak yumurta ve sperm hücrelerini birlikte çizmeleri istendi. Öğrencilerin çizimleri görseldedir.\n\n**Hücreleri biçim, büyüklük ve sayı bakımından doğru çizen öğrenciler hangileridir?**",
  s=["Yalnız Kaan","Yalnız Elif","Elif ve Kaan","Kaan ve Duru"],
  cel=[None,"Elif yumurta hücresini de kuyruklu çizmiştir; yumurta kuyruksuzdur ve kendiliğinden hareket etmez.",
       "Elif'in çiziminde büyüklükler doğru olsa da büyük hücre (yumurta) kuyrukludur; bu hatalıdır.",
       "Duru kuyruklu hücreyi (sperm) büyük, yuvarlak hücreyi (yumurta) küçük çizmiştir; büyüklükler terstir."],
  coz="Yumurta büyük, yuvarlak ve kuyruksuzdur; spermler ise çok küçük, baş ve kuyruk kısmı olan, sayıca çok hücrelerdir. Kaan'ın çiziminde büyük kuyruksuz bir hücrenin çevresinde çok sayıda küçük kuyruklu hücre vardır; bu doğrudur. Elif yumurtayı kuyruklu çizmiş, Duru ise büyüklükleri ters çizmiştir. 'Elif ve Kaan' çeldiricisi, Elif'in çiziminde yalnız büyüklüklere bakıp kuyruk hatasını gözden kaçıran öğrenciyi yakalar.")

t(tip="hata bulma",kalip="görselli",z="orta",g="P14",
  k="Nehir, erkek ve dişi üreme sistemlerini karşılaştırmak için bir Venn şeması hazırladı.\n\n**Şemada yanlış bölüme yazılmış olan ifade hangisidir?**",
  s=["Rahim","Yardımcı bezler","Üreme hücresi üretir","Yumurta kanalı"],
  cel=[None,"Yardımcı bezler spermlere sıvı katan, yalnız erkekte bulunan yapılardır; doğru bölümdedir.",
       "Testis sperm, yumurtalık yumurta ürettiği için bu özellik iki sistemde ortaktır; doğru bölümdedir.",
       "Yumurta kanalı yalnız dişi üreme sisteminde bulunur; doğru bölümdedir."],
  coz="Venn şemasının kesişim bölümüne her iki sistemde de bulunan özellikler yazılmalıdır. Rahim yalnız dişi üreme sisteminde bulunur ve embriyonun geliştiği organdır; bu yüzden kesişimde değil, yalnız dişi bölümünde olmalıdır. 'Üreme hücresi üretir' ifadesi kesişimde doğru yerdedir, çünkü hem testis hem yumurtalık üreme hücresi üretir.")

t(tip="veri yorumlama",kalip="görselli",z="zor",g="P15",
  k="Bir üniversite hastanesinin hazırladığı eğitim videosunda, bir kez bırakılan spermlerden dişi üreme sisteminin bölümlerine ulaşanların yaklaşık sayıları tabloyla verilmiştir.\n\n**Tablodaki verilerden aşağıdaki çıkarımlardan hangisi yapılabilir?**",
  s=["Spermlerin çok azı yumurtanın bulunduğu bölgeye ulaşır; çok sayıda sperm bırakılması bu kaybı karşılar.",
     "Rahme geçen spermlerin hepsi yumurta kanallarına kadar ilerleyebilir.",
     "Yumurtanın yanına ulaşan spermlerin hepsi yumurtayı birlikte döller.",
     "Spermlerin sayısı yumurta kanalından rahme doğru ilerledikçe artar."],
  cel=[None,"Tabloda rahme yaklaşık 1 000 000 sperm geçerken yumurta kanallarına yaklaşık 10 000 sperm ulaşmaktadır.",
       "Tabloya göre yumurtanın yanına yaklaşık 200 sperm ulaşır, ancak yumurtayı yalnız 1 sperm döller.",
       "Spermler doğum kanalından rahme, oradan yumurta kanalına ilerler; tabloda bu yönde sayı hep azalmaktadır."],
  coz="Tabloda doğum kanalına yaklaşık 200 milyon sperm bırakılırken yumurtanın yanına yalnız yaklaşık 200 sperm ulaşmakta, yumurtayı ise tek sperm döllemektedir. Spermlerin büyük çoğunluğu yolda kaybolduğu için çok sayıda sperm bırakılması döllenme olasılığını artırır. 'Yumurtanın yanına ulaşanların hepsi döller' çeldiricisi, tablonun son satırındaki 1 değerini gözden kaçıran öğrenciyi yakalar.")

t(tip="sıralama-süreç",kalip="bağlam",z="kolay",
  k="Asya, biyoloji kulübündeki kart oyununda aşağıdaki dört kartı çekti:\n1. kart: Zigot bölünerek rahme doğru ilerler.\n2. kart: Bölünmelerle oluşan hücre topu rahim iç çeperine tutunur.\n3. kart: Yumurta, yumurtalıktan ayrılır.\n4. kart: Yumurta, yumurta kanalında spermle birleşir.\n\n**Asya kartları olayların gerçekleşme sırasına göre dizerse hangi sıralamayı elde eder?**",
  s=["3 - 4 - 1 - 2","4 - 3 - 1 - 2","3 - 1 - 4 - 2","3 - 4 - 2 - 1"],
  cel=[None,"Yumurta spermle birleşmeden önce yumurtalıktan ayrılmalıdır; 4. kart ilk olamaz.",
       "Zigot ancak döllenmeden sonra oluşur; 1. kart 4. karttan önce gelemez.",
       "Rahim çeperine tutunan hücre topu, zigotun bölünmesiyle oluşur; tutunma bölünmeden sonradır."],
  coz="Önce yumurta yumurtalıktan ayrılır (3), yumurta kanalında spermle birleşip döllenir (4). Oluşan zigot bölünerek rahme doğru ilerler (1) ve oluşan hücre topu rahim iç çeperine tutunarak gelişmeye devam eder (2). '4 - 3 - 1 - 2' çeldiricisi, yumurtanın döllenmeden önce yumurtalıktan ayrılması gerektiğini atlayan öğrenciyi yakalar.")

t(tip="neden-sonuç",kalip="görselli",z="zor",g="P16",
  k="Burak, erkek üreme sistemi modelinde toplarla testisleri, ince hortumlarla sperm kanallarını, sünger küplerle yardımcı bezleri, ortadaki kalın hortumla üretrayı gösterdi. Ardından modelde düğüm atarak bir durumu canlandırdı.\n\n**Burak'ın modelde canlandırdığı durumla ilgili aşağıdakilerden hangisi doğrudur?**",
  s=["Düğümlü taraftaki testisin spermleri üretraya ulaşamaz, diğer testisinkiler ulaşabilir.",
     "İki testiste de sperm üretimi durur ve üretraya hiç sperm ulaşmaz.",
     "Düğümlü taraftaki sünger küpün salgısı üretraya ulaşamaz.",
     "Üretra tıkandığı için idrar ve sperm dışarı çıkamaz."],
  cel=[None,"Düğüm yalnız bir ince hortumdadır ve üretimi değil taşımayı engeller; diğer taraf çalışmaya devam eder.",
       "Düğüm top ile sünger küp arasındadır; sünger küpün salgısı düğümün ilerisinde kanala katıldığı için üretraya ulaşabilir.",
       "Düğüm ortadaki kalın hortumda (üretra) değil, ince hortumlardan birindedir."],
  coz="Görselde düğüm, sol taraftaki ince hortumda, top ile sünger küp arasında atılmıştır; yani yalnız bir sperm kanalı tıkanmıştır. Bu taraftaki testiste üretilen spermler kanalda ilerleyemez, ancak öbür testisin spermleri açık kanalla üretraya ulaşır. 'İki testiste de üretim durur' çeldiricisi, kanalın tıkanmasının üretimi değil taşımayı engellediğini gözden kaçıran öğrenciyi yakalar.")

t(tip="model-benzetme",kalip="görselli",z="orta",g="P17",
  k="Bir model yapımı atölyesinde öğrenciler, dişi üreme sistemindeki yapıları günlük hayattan nesnelere benzetip gerekçeleriyle tabloya yazdılar.\n\n**Tablodaki benzetmelerden hangisi gerekçesiyle birlikte hatalıdır?**",
  s=["Doğum kanalı - Üretim fabrikası","Yumurtalık - Tohum deposu","Yumurta kanalı - Buluşma köprüsü","Rahim - Kuluçka odası"],
  cel=[None,"Yumurtalık üreme hücrelerinin bulunup olgunlaştığı yerdir; depo benzetmesi gerekçesiyle uyumludur.",
       "Yumurta kanalı yumurta ile spermin karşılaştığı yoldur; köprü benzetmesi uygundur.",
       "Rahim embriyonun korunup geliştiği yerdir; kuluçka odası benzetmesi uygundur."],
  coz="Bir benzetmenin uygun olması için nesnenin görevi ile yapının görevi örtüşmelidir. Tabloda doğum kanalına 'yumurtanın üretildiği yer' gerekçesiyle fabrika benzetmesi yapılmıştır; oysa yumurta yumurtalıkta üretilir, doğum kanalı ise doğumda bebeğin dışarı çıktığı yoldur. Diğer üç satırdaki gerekçeler yapının gerçek göreviyle uyumludur.")

t(tip="olumsuz kök",kalip="bağlam",z="kolay",
  k="Bir ortaokulun koridor panosu için rahimle ilgili bilgi notları toplanıyor.\n\n**Panoya asılacak notlardan hangisi bilimsel olarak yanlıştır?**",
  s=["Rahim, yumurta hücrelerini üreten organdır.","Rahim kaslı bir yapıya sahiptir ve doğumda kasılır.",
     "Döllenme olmazsa rahim iç çeperi kanamayla atılır.","Embriyo, rahim iç çeperine tutunarak gelişir."],
  cel=[None,"Bu not doğrudur; rahmin kasılması bebeğin doğum kanalına itilmesini sağlar.",
       "Bu not doğrudur; âdet kanaması bu şekilde oluşur.","Bu not doğrudur; embriyo gelişimini rahimde sürdürür."],
  coz="Yumurta hücreleri rahimde değil yumurtalıklarda üretilir; bu yüzden ilk not yanlıştır. Rahim kaslı bir organdır, embriyonun tutunup geliştiği yerdir ve döllenme olmadığında iç çeperi kanamayla atılır. Bu soruda en sık yapılan hata, 'rahim' ile 'yumurtalık' kavramlarını karıştırmaktır.")

t(tip="sıralama-süreç",kalip="görselli",z="orta",g="P18",
  k="Bir sağlık eğitimi sunumunda, âdet döngüsünde dişi üreme sisteminde görülen üç olay K, L ve M panellerinde çizilmiştir.\n\n**Yumurtanın yumurtalıktan ayrılmasıyla başlayan ve döllenme olmadan tamamlanan bir döngüde paneller hangi sırayla görülür?**",
  s=["M - K - L","K - M - L","K - L - M","M - L - K"],
  cel=[None,"K'de çeper en kalın hâldedir ve kanalda döllenmemiş bir yumurta vardır; bu, yumurtanın ayrılmasından (M) sonra görülür.",
       "Döngü, yumurtanın ayrıldığı M paneliyle başlamalıdır.",
       "Çeperin atılması (L), çeperin kalınlaşmasından (K) sonra gelir."],
  coz="M panelinde yumurta yumurtalıktan ayrılmaktadır; bu, sorudaki başlangıç olayıdır. Ardından rahim iç çeperi kan damarlarıyla zenginleşip en kalın hâline ulaşır, döllenmeyen yumurta kanalda kalır (K). Döllenme olmadığı için kalınlaşan çeper parçalanıp kanla birlikte doğum kanalından atılır (L). 'M - L - K' çeldiricisi, çeperin önce kalınlaşıp sonra atıldığını gözden kaçıran öğrenciyi yakalar.")

t(tip="veri yorumlama",kalip="görselli",z="kolay",g="P19",
  k="Bir ultrason merkezinin bekleme salonunda, gebelik sürecini döllenmeden sonraki haftalara göre gösteren bir zaman çizelgesi asılıdır. Bir anne 6., 12. ve 30. haftalarda kontrole gelmiştir.\n\n**Çizelgeye göre bu üç kontrolde rahimde gelişen canlıya verilen adlar sırasıyla hangisidir?**",
  s=["Embriyo - Fetüs - Fetüs","Zigot - Embriyo - Fetüs","Embriyo - Embriyo - Fetüs","Fetüs - Fetüs - Bebek"],
  cel=[None,"Zigot, döllenmeyle oluşan ilk hücredir ve yalnız ilk günlerde bulunur; 6. haftada canlı embriyo dönemindedir.",
       "Çizelgede embriyo dönemi 8. haftada sona erer; 12. hafta fetüs dönemindedir.",
       "6. hafta embriyo dönemindedir; 'bebek' adı doğumdan sonra kullanılır."],
  coz="Çizelgede embriyo dönemi ilk haftadan 8. haftanın sonuna kadar, fetüs dönemi ise 8. haftadan doğuma kadar gösterilmiştir. Buna göre 6. haftada canlı embriyo, 12. ve 30. haftalarda fetüstür. 'Embriyo - Embriyo - Fetüs' çeldiricisi, embriyo döneminin üç ay sürdüğünü sanan öğrenciyi yakalar.")

t(tip="karar-tercih",kalip="görselli",z="orta",g="P20",
  k="Rahim modeli yapacak olan Doruk, elindeki malzemeleri bazı özelliklerine göre inceleyip sonuçları tabloya yazdı. Rahmin gebelikte genişleyip doğumdan sonra küçülebildiğini biliyor.\n\n**Doruk'un rahmi temsil etmek için seçmesi gereken en uygun malzeme hangisidir?**",
  s=["Balon","Oyun hamuru topu","Karton kutu","Cam kavanoz"],
  cel=[None,"Hamur esner ama içi boş değildir ve bırakınca eski hâline dönmez; embriyoyu barındıracak boşluğu yoktur.",
       "Karton kutunun içi boştur ama esneyip genişleyemez; gebelikte büyüyen rahmi temsil edemez.",
       "Cam kavanozun içi boştur ama boyutu değişmez; rahmin genişleme özelliğini gösteremez."],
  coz="Rahim içi boş, kaslı ve esnek bir organdır; gebelikte bebekle birlikte genişler, doğumdan sonra eski boyutuna yaklaşır. Tabloda bu üç özelliğin hepsine 'Evet' yanıtı alan tek malzeme balondur. Oyun hamuru en güçlü çeldiricidir; esnese de içi boş değildir ve bırakınca eski hâline dönmez.")

t(tip="neden-sonuç",kalip="bağlam",z="kolay",
  k="Aile hekimi, okulda yaptığı sunumda sağlıklı sperm üretimi için testislerin vücut iç sıcaklığından birkaç derece daha serin bir ortamda bulunması gerektiğini söyledi.\n\n**Bu bilgiye göre testislerin vücudun dışında, bir torba içinde yer almasının nedeni hangisidir?**",
  s=["Sperm üretimi için gereken daha düşük sıcaklığın sağlanması","Spermlerin yumurtaya daha hızlı ulaşabilmesi",
     "Testislerde idrar ile spermin karışmasının önlenmesi","Testislerin yardımcı bezlere sıvı gönderebilmesi"],
  cel=[None,"Spermlerin yumurtaya ulaşma hızı kendi hareketleriyle ilgilidir; testisin konumuyla ilgili değildir.",
       "İdrar testislerden geçmez; idrar ve sperm yalnız üretrada ortak yolu kullanır.",
       "Yardımcı bezler sıvıyı kendileri üretir; testisler bezlere sıvı göndermez."],
  coz="Hekimin verdiği bilgiye göre sperm üretimi vücut iç sıcaklığından biraz daha düşük bir sıcaklık gerektirir. Testislerin vücut dışındaki bir torbada bulunması bu serin ortamı sağlar. İdrarla ilgili çeldirici yanlıştır; idrar testislere hiç uğramaz, yalnız üretrada spermle aynı yolu kullanır.")

t(tip="gözlem yorumlama",kalip="görselli",z="kolay",g="P21",
  k="Gebe kadınlara yönelik bir broşürde, aynı kadında rahmin gebelik öncesindeki ve gebeliğin iki farklı ayındaki büyüklüğü çizilmiştir.\n\n**Görseldeki değişim, rahmin hangi özelliği sayesinde gerçekleşebilir?**",
  s=["Esneyebilen kaslı bir duvara sahip olması","Yumurta hücresi üretebilmesi","Döllenmenin gerçekleştiği yer olması","Spermleri depolayabilmesi"],
  cel=[None,"Yumurta hücresi yumurtalıkta üretilir; rahmin büyümesiyle ilgisi yoktur.",
       "Döllenme rahimde değil yumurta kanalında gerçekleşir.",
       "Rahim sperm depolamaz; spermler rahimden geçerek yumurta kanalına ilerler."],
  coz="Görselde rahim gebelik öncesinde küçükken 5. ayda göbek hizasına, 9. ayda kaburgaların altına kadar büyümüştür. Bu büyüme, rahmin esneyebilen kaslı duvarı sayesinde mümkündür; aynı kaslar doğumda kasılarak bebeğin dışarı itilmesini sağlar. 'Döllenmenin gerçekleştiği yer' çeldiricisi, döllenme yeri ile gelişme yerini karıştıran öğrenciyi yakalar.")

t(tip="varsayım",kalip="görselli",z="orta",g="P22",
  k="Âdet döngüsünü anlatan bir afişte döngünün dört aşaması numaralandırılarak çizilmiştir.\n\n**Döllenme bu döngünün hangi aşamasından sonra gerçekleşebilir ve döllenen hücre rahme tutunursa hangi aşama yeniden başlamaz?**",
  s=["3. aşamadan sonra gerçekleşir; 1. aşama başlamaz.","1. aşamadan sonra gerçekleşir; 3. aşama başlamaz.",
     "2. aşamadan sonra gerçekleşir; 4. aşama başlamaz.","4. aşamadan sonra gerçekleşir; 2. aşama başlamaz."],
  cel=[None,"1. aşamada yumurta henüz yumurtalıktan ayrılmamıştır; döllenecek yumurta yoktur.",
       "2. aşamada yumurta olgunlaşır ama henüz yumurtalıktadır; ayrıca embriyo tutunursa çeperin kalın kalması gerekir.",
       "Döllenme, yumurta ayrıldıktan kısa süre sonra yumurta kanalında olur; çeperin en kalın hâline ulaşmasını beklemez."],
  coz="Döllenme için yumurtanın yumurtalıktan ayrılıp yumurta kanalına geçmesi gerekir; bu, afişteki 3. aşamadır ve döllenme bu aşamadan sonra olabilir. Döllenen hücre rahme tutunursa kalınlaşan çeper embriyoyu beslemek için korunur; yani çeperin kanamayla atıldığı 1. aşama yeniden başlamaz. '4. aşama başlamaz' seçeneği yanlıştır, çünkü tutunma için çeperin kalın kalması gerekir.")

t(tip="öncüllü çıkarım",kalip="öncüllü",z="zor",g="P23",sira=True,dogru="I ve III",
  k="Doğum öncesi gelişimi anlatan bir animasyonun son karesinde, yumurtanın yolculuğu tek bir şema üzerinde küçük çizimlerle gösterilmiş ve bazı noktalar işaretlenmiştir.\nI. Zigot, rahme ulaşmadan bölünmeye başlar.\nII. Döllenme, yumurta kanalının rahme bağlandığı uçta gerçekleşir.\nIII. Kare ile gösterilen yerde hücre topu rahim iç çeperine tutunmuştur.\n\n**Şemadaki bilgilere göre bu ifadelerden hangileri doğrudur?**",
  s=ONC,
  cel=["III. ifade de doğrudur; kare, rahim duvarına gömülmüş hücre topunu gösterir.",
       "Yıldızla gösterilen döllenme noktası kanalın yumurtalığa yakın bölümündedir; II yanlıştır.",None,
       "I doğrudur, çünkü üçgenle gösterilen dört hücreli yapı henüz yumurta kanalındadır; II ise yanlıştır."],
  coz="Şemada yıldız, spermin yumurtaya değdiği noktayı gösterir ve bu nokta yumurta kanalının yumurtalığa yakın bölümündedir; bu yüzden II yanlıştır. Üçgenle gösterilen dört hücreli yapı hâlâ yumurta kanalındadır; yani zigot rahme ulaşmadan bölünmeye başlamıştır (I doğru). Kare, rahim iç çeperine gömülü hücre topunu gösterir (III doğru). 'I ve II' çeldiricisi, döllenmenin rahme yakın yerde olduğunu sanan öğrenciyi yakalar.")

t(tip="varsayım",kalip="uzun şıklı",z="zor",
  k="Hastanede ameliyat olan bir kadının yumurtalıklarından biri alınmıştır; kalan yumurtalık, iki yumurta kanalı ve rahim sağlıklıdır.\n\n**Bu kadın için aşağıdaki çıkarımlardan hangisi doğrudur?**",
  s=["Kalan yumurtalık yumurta bırakmaya devam edeceği için döllenme ve gebelik mümkündür.",
     "Yumurta üretimi tamamen duracağı için âdet döngüsü de kesin olarak sona erer.",
     "Rahim, alınan yumurtalığın görevini üstlenerek her ay bir yumurta üretmeye başlar.",
     "Alınan yumurtalık tarafındaki yumurta kanalı, kendi başına yumurta üretmeye başlar."],
  cel=[None,"Bir yumurtalık kaldığı için yumurta bırakılmaya devam eder; döngü sürer.",
       "Rahim yumurta üretmez; embriyonun geliştiği organdır.",
       "Yumurta kanalı yumurta üretmez; yalnız taşır ve döllenmenin olduğu yerdir."],
  coz="Yumurta üretimi yumurtalıklarda gerçekleşir ve iki yumurtalıktan biri kalmıştır; bu yumurtalık yumurta bırakmaya devam eder. Yumurta kanalları ve rahim sağlıklı olduğundan yumurta spermle karşılaşabilir, oluşan embriyo rahimde gelişebilir. Döngünün sona ereceğini söyleyen seçenek, bir yumurtalığın kaybını iki yumurtalığın kaybı gibi düşünen öğrenciyi yakalar.")

t(tip="olumsuz kök",kalip="görselli",z="kolay",g="P24",
  k="Melis'in fen defterindeki tabloda üreme sistemindeki bazı yapılar, ait oldukları sistem ve görevleriyle eşleştirilmiştir.\n\n**Tablodaki satırlardan hangisinde bir yanlışlık vardır?**",
  s=["Rahim satırı","Testis satırı","Yardımcı bezler satırı","Yumurta kanalı satırı"],
  cel=[None,"Testis erkek üreme sistemindedir ve sperm üretir; satır doğrudur.",
       "Yardımcı bezler erkekte bulunur ve spermlere sıvı katar; satır doğrudur.",
       "Yumurta kanalı dişide bulunur ve döllenme burada olur; satır doğrudur."],
  coz="Tabloda rahim için 'Yumurta üretir.' yazılmıştır; oysa yumurta yumurtalıkta üretilir, rahim embriyonun tutunup geliştiği organdır. Diğer satırlardaki sistem ve görev eşleştirmeleri doğrudur. Bu tür sorularda her satırda hem sistem hem görev sütunu ayrı ayrı kontrol edilmelidir.")

t(tip="veri yorumlama",kalip="grafikli",z="zor",g="P25",
  k="Bir tıp kitabından alınan verilerle, fetüsün gebelik haftalarına göre ortalama kütlesi çizgi grafiğe dönüştürülmüştür.\n\n**Grafikteki ardışık iki ölçüm arasında kütle artışının en fazla olduğu aralık hangisidir?**",
  s=["32 - 36. haftalar","36 - 40. haftalar","28 - 32. haftalar","12 - 16. haftalar"],
  cel=[None,"36-40. haftalarda kütle en büyük değerine ulaşır ama artış 800 g'dır; 32-36. haftalardaki 900 g'lık artıştan azdır.",
       "28-32. haftalarda artış 700 g'dır.",
       "12-16. haftalarda kütle 14 g'dan 100 g'a çıkar; artış yalnız 86 g'dır."],
  coz="Grafikte kütle 32. haftada 1700 g, 36. haftada 2600 g olduğundan bu aralıktaki artış 900 g'dır. 36-40. haftalar arasında kütle 2600 g'dan 3400 g'a çıkar, yani artış 800 g'dır. En güçlü çeldirici 36-40. haftalardır; en büyük değerin bulunduğu aralık ile en büyük artışın olduğu aralık karıştırılmamalıdır.")

t(tip="karar-tercih",kalip="görselli",z="kolay",g="P26",
  k="Fen öğretmeni, öğrencilerin hazırladığı dört afişten embriyonun gelişmek için yerleştiği organı doğru göstereni sınıf panosuna asacaktır. Afişlerdeki pembe nokta embriyoyu temsil etmektedir.\n\n**Öğretmenin panoya asması gereken afiş hangisidir?**",
  s=["3. afiş","2. afiş","1. afiş","4. afiş"],
  cel=[None,"2. afişte embriyo yumurta kanalındadır; kanal döllenmenin olduğu yerdir, embriyonun gelişeceği yer değildir.",
       "1. afişte embriyo yumurtalığın üzerindedir; yumurtalık yumurta üretir, embriyo barındırmaz.",
       "4. afişte embriyo doğum kanalındadır; bu yol doğumda kullanılır."],
  coz="Embriyo, rahim iç çeperine tutunarak gelişir; 3. afişte pembe nokta rahmin üst bölümündeki iç duvara yerleşmiştir. 2. afiş en güçlü çeldiricidir: döllenme yumurta kanalında olur, ancak oluşan yapı bölünerek rahme taşınır ve gelişmesini rahimde sürdürür.")

t(tip="sıralama-süreç",kalip="görselli",z="zor",g="P27",
  k="Erkek üreme sistemini gösteren ders kitabı şemasında dört yapı işaretlerle belirtilmiştir.\n\n**Yıldızla gösterilen yapıda üretilen hücrelerin vücut dışına kadar izlediği yol ve bu hücrelere sıvı katan yapı hangi seçenekte doğru verilmiştir?**",
  s=["Yıldız → Üçgen → Kare; sıvıyı daire ile gösterilen yapı katar.","Yıldız → Kare → Üçgen; sıvıyı daire ile gösterilen yapı katar.",
     "Yıldız → Üçgen → Kare; sıvıyı yıldız ile gösterilen yapı katar.","Daire → Üçgen → Kare; sıvıyı yıldız ile gösterilen yapı katar."],
  cel=[None,"Kare ile gösterilen üretra yolun son bölümüdür; hücreler önce üçgenle gösterilen sperm kanalından geçer.",
       "Yıldızla gösterilen testis sperm üretir; spermlere sıvı katan yapılar yardımcı bezlerdir (daire).",
       "Daire ile gösterilen yardımcı bez sperm üretmez; üretim yıldızla gösterilen testiste başlar."],
  coz="Yıldız testisi gösterir; spermler burada üretilir. Spermler üçgenle gösterilen sperm kanalıyla taşınır ve kare ile gösterilen üretradan vücut dışına çıkar. Yol boyunca daire ile gösterilen yardımcı bezler spermlere besleyici ve hareketi kolaylaştırıcı sıvı katar. 'Yıldız → Kare → Üçgen' çeldiricisi, sperm kanalı ile üretranın sırasını karıştıran öğrenciyi yakalar.")

t(tip="gözlem yorumlama",kalip="bağlam",z="orta",g="P28",
  k="Sağlık ocağında staj gözlemi yapan Hira'ya hekim, masadaki modelin bir bölümünü çubukla gösterip bu yapının görevini sordu.\n\n**Hira'nın vermesi gereken doğru cevap hangisidir?**",
  s=["Yumurtanın rahme taşındığı ve döllenmenin gerçekleştiği yoldur.","Yumurta hücresinin üretildiği ve olgunlaştığı organdır.",
     "Embriyonun tutunup doğuma kadar geliştiği organdır.","Doğum sırasında bebeğin dışarı çıktığı yoldur."],
  cel=[None,"Bu görev yumurtalığa aittir; çubuk oval yumurtalığa değil, kıvrımlı kanala dokunmaktadır.",
       "Bu görev rahme aittir; çubuk ortadaki armut biçimli yapıyı göstermemektedir.",
       "Bu görev doğum kanalına aittir; çubuk alttaki kısa kanalı göstermemektedir."],
  coz="Görselde hekimin çubuğu, rahmin yanından yumurtalığa doğru kıvrılan kanalın ortasına dokunmaktadır; bu yapı yumurta kanalıdır. Yumurta kanalı yumurtayı rahme taşır ve döllenme genellikle burada gerçekleşir. En güçlü çeldirici yumurtalıktır; kanal ile yumurtalık birbirine yakın olduğundan çubuğun ucuna dikkatle bakılmalıdır.")

t(tip="karşılaştırma",kalip="görselli",z="orta",g="P29",
  k="Biyoloji kulübü, mikroskop görüntülerinden yararlanılarak çizilmiş iki rahim duvarı kesitini inceliyor. Kesitler aynı ölçekte çizilmiştir.\n\n**Embriyonun tutunup beslenmesine hangi kesit daha uygundur ve bunun gerekçesi nedir?**",
  s=["2. kesit; iç çeper kalın ve kan damarlarınca zengindir.","1. kesit; iç çeper ince olduğundan embriyo kolayca yerleşir.",
     "2. kesit; kalın çeper yumurta hücresi üretir.","1. kesit; damar az olduğundan embriyo daha iyi korunur."],
  cel=[None,"İnce ve damarsız çeper embriyoyu besleyemez; tutunma için kalın ve damarlı çeper gerekir.",
       "Rahim çeperi yumurta üretmez; yumurta yumurtalıkta üretilir.",
       "Embriyo besin ve oksijeni kan yoluyla alır; damarın az olması bir üstünlük değildir."],
  coz="2. kesitte iç çeper 1. kesitten yaklaşık dört kat kalındır ve çok sayıda kan damarı içerir. Embriyo rahim iç çeperine tutunarak buradan beslenir; bu yüzden kalın ve damarca zengin çeper daha uygundur. '1. kesit; ince olduğu için kolay yerleşir' çeldiricisi, çeperin kalınlaşma amacını bilmeyen öğrenciyi yakalar.")

t(tip="sıralama-süreç",kalip="görselli",z="kolay",g="P30",
  k="Ömer, insan yaşam döngüsünü bir afişte çizdi ve aşamalar arasındaki geçişleri numaralı oklarla gösterdi.\n\n**Numaralı geçişlerden hangisi iki üreme hücresinin birleşmesiyle gerçekleşir?**",
  s=["4","5","7","3"],
  cel=[None,"5 numaralı geçişte zigot bölünerek embriyoyu oluşturur; bu bir bölünmedir, birleşme değildir.",
       "7 numaralı geçiş, fetüsün doğumla bebek olmasıdır.",
       "3 numaralı geçiş ergenlikten yetişkinliğe büyümedir; birleşme içermez."],
  coz="Yetişkin bireylerin ürettiği sperm ve yumurta birleşince (döllenme) zigot oluşur; afişte yetişkinden zigota giden geçiş 4 numaralı oktur. 5 numaralı geçişte zigot bölünerek embriyoya dönüşür; bu bir bölünmedir. 7 numaralı geçiş ise fetüsün doğumla bebek olmasıdır.")

t(tip="neden-sonuç",kalip="görselli",z="orta",g="P31",
  k="Doğum sürecini anlatan bir ders videosundan iki kare alınmıştır; 2. karedeki oklar kuvvetin yönünü göstermektedir.\n\n**Bebeğin 1. aşamadaki konumundan 2. aşamadaki konumuna geçmesini sağlayan olay ve organ hangisidir?**",
  s=["Rahmin kaslı duvarının kasılması - Rahim","Yumurta kanalının kasılması - Yumurta kanalı",
     "Doğum kanalının bebeği çekmesi - Doğum kanalı","Göbek bağının bebeği itmesi - Göbek bağı"],
  cel=[None,"Yumurta kanalı doğumda görev almaz; görselde oklar rahim duvarının dışındadır.",
       "Doğum kanalı bebeği çekmez; genişleyerek geçiş yolu olur.",
       "Göbek bağı madde taşır, bebeği hareket ettirmez."],
  coz="2. karede oklar rahmin dış yüzeyinden bebeğe doğrudur ve rahim duvarı kalınlaşıp sıkışmış görünür; bu, rahmin kaslı duvarının kasıldığını gösterir. Kasılmalar bebeği aşağıya, genişleyen doğum kanalına doğru iter. 'Doğum kanalının çekmesi' çeldiricisi, bebeğin geçtiği yol ile itici kuvveti sağlayan organı karıştıran öğrenciyi yakalar.")

t(tip="D-Y değerlendirme",kalip="görselli",z="zor",g="P32",
  k="Emir'in doğru-yanlış etkinliğine verdiği cevaplar tabloda gösterilmiştir. Etkinlikte her doğru cevap 4 puandır; yanlış cevap puan götürmez.\n\n**Emir bu etkinlikten kaç puan alır?**",
  s=["12","8","16","20"],
  cel=[None,"Yalnız 1. ve 3. cevaplar doğru sayılmış; 4. ifadeye verilen 'Y' cevabının da doğru olduğu gözden kaçmıştır.",
       "5. ifadeye verilen 'Y' doğru sanılmıştır; oysa yumurta kanalı yumurtayı rahme taşır, ifade doğrudur.",
       "Tüm cevaplar doğru kabul edilmiştir; 2. ve 5. ifadelerde hata vardır."],
  coz="Tablodaki ifadelerin doğru cevapları: 1 D, 2 Y (döllenme yumurta kanalında olur), 3 D, 4 Y (fetüs embriyodan sonra gelir), 5 D. Emir 1, 3 ve 4. ifadeleri doğru, 2. ve 5. ifadeleri yanlış cevaplamıştır. Üç doğru cevap 3 × 4 = 12 puan eder. '16' çeldiricisi, 5. ifadenin doğru olduğunu bilmeyen öğrenciyi yakalar.")

t(tip="hata bulma",kalip="görselli",z="kolay",g="P33",
  k="Eşleştirme testinde Selin, sol sütundaki organları sağ sütundaki görevlerle çizgiyle birleştirdi.\n\n**Selin'in eşleştirmesi için hangisi söylenebilir?**",
  s=["Yumurta kanalı ile rahmin görevlerini birbirine karıştırmıştır.","Testis ile yumurtalığın görevlerini birbirine karıştırmıştır.",
     "Dört eşleştirmenin tamamını doğru yapmıştır.","Yalnız yumurtalığı yanlış görevle eşleştirmiştir."],
  cel=[None,"Selin testisi 'Sperm üretir', yumurtalığı 'Yumurta üretir' ile doğru birleştirmiştir.",
       "Yumurta kanalı 'Embriyonun geliştiği yerdir', rahim 'Döllenmenin gerçekleştiği yerdir' ile birleştirilmiştir; iki eşleştirme yanlıştır.",
       "Yumurtalık doğru eşleştirilmiştir; yanlışlar yumurta kanalı ve rahimdedir."],
  coz="Şemada testis 'Sperm üretir', yumurtalık 'Yumurta üretir' ile doğru birleştirilmiştir. Ancak yumurta kanalı 'Embriyonun geliştiği yerdir', rahim ise 'Döllenmenin gerçekleştiği yerdir' ile birleştirilmiştir; bu iki görev yer değiştirmiştir. Döllenme yumurta kanalında, embriyo gelişimi rahimde gerçekleşir.")

t(tip="öncüllü çıkarım",kalip="öncüllü",z="zor",g="P34",sira=True,dogru="I ve II",
  k="Bir öğrencinin hazırladığı bilgi haritasını inceleyen fen öğretmeni şu değerlendirmeleri not etti:\nI. 'Embriyo' ile 'Fetüs' kutularının yerleri değiştirilmelidir.\nII. Döllenmenin gerçekleştiği yer doğru yazılmıştır.\nIII. Spermin üretildiği organ yanlış yazılmıştır.\n\n**Öğretmenin değerlendirmelerinden hangileri haritaya göre doğrudur?**",
  s=ONC,
  cel=["II de doğrudur; haritada döllenme yeri yumurta kanalı olarak yazılmıştır.",None,
       "Haritada sperm, 'üretir' bağlantısıyla testise bağlanmıştır; III yanlıştır.",
       "Haritada zigottan sonra fetüs, ardından embriyo gelmektedir; I doğrudur. III ise yanlıştır."],
  coz="Haritada zigottan sonra 'Fetüs', ondan sonra 'Embriyo' yazılmıştır; oysa zigot bölünerek önce embriyoyu, embriyo da fetüsü oluşturur, bu yüzden I doğrudur. Sperm ile yumurtayı bağlayan okların yanında 'yumurta kanalında birleşir' yazmaktadır ve bu doğrudur (II). Sperm testise 'üretir' bağlantısıyla bağlandığından III yanlıştır. 'I ve III' çeldiricisi, haritayı okumadan değerlendirme yapan öğrenciyi yakalar.")

t(tip="görüş değerlendirme",kalip="bağlam",z="zor",
  k="Doktor-öğrenci söyleşisinde iki öğrenci şu görüşleri savundu:\nEymen: \"Zigot, döllenme olduğu anda rahim iç çeperine yapışmış hâlde oluşur.\"\nNisa: \"Döllenme olmayan bir döngüde de rahim iç çeperi kalınlaşır, ancak döngü sonunda kanamayla atılır.\"\n\n**Söyleşiyi yöneten hekim bu görüşleri nasıl değerlendirmelidir?**",
  s=["Yalnız Nisa'nın görüşü doğrudur.","Yalnız Eymen'in görüşü doğrudur.","İki öğrencinin görüşü de doğrudur.","İki öğrencinin görüşü de yanlıştır."],
  cel=[None,"Zigot yumurta kanalında oluşur; rahme bölünerek ilerler ve ancak birkaç gün sonra çepere tutunur.",
       "Eymen'in görüşü yanlıştır; zigot rahimde değil yumurta kanalında oluşur.",
       "Nisa'nın görüşü doğrudur; çeper her döngüde, döllenme olsun olmasın kalınlaşır."],
  coz="Döllenme yumurta kanalında olur; oluşan zigot bölünerek rahme doğru ilerler ve birkaç gün sonra rahim iç çeperine tutunur, bu yüzden Eymen'in görüşü yanlıştır. Rahim iç çeperi her döngüde olası bir embriyo için kalınlaşır; döllenme olmazsa döngü sonunda kanamayla atılır, yani Nisa'nın görüşü doğrudur. 'İkisi de yanlış' çeldiricisi, çeperin yalnız döllenme olunca kalınlaştığını sanan öğrenciyi yakalar.")

t(tip="model-benzetme",kalip="uzun şıklı",z="orta",
  k="Biyoloji kulübündeki Tuna, döllenme kavramını küçük sınıflara anlatmak için bir benzetme arıyor.\n\n**Döllenmeyi en doğru temsil eden benzetme aşağıdakilerden hangisidir?**",
  s=["İki farklı renkteki oyun hamurunun yoğrularak tek bir yeni hamur topuna dönüşmesi",
     "Bir trenin yolcuları bir istasyondan diğerine güvenle taşıması",
     "Bir fabrikanın her gün çok sayıda aynı ürünü üretip depolaması",
     "Bir odanın içine yerleşen eşyaya göre genişleyebilmesi"],
  cel=[None,"Tren benzetmesi taşıma görevini anlatır; yumurta ve sperm kanallarına uygundur, döllenmeye değil.",
       "Fabrika benzetmesi üretimi anlatır; testis ve yumurtalık için uygundur.",
       "Genişleyen oda benzetmesi rahmi anlatır; döllenmeyi değil."],
  coz="Döllenme, sperm ile yumurtanın birleşerek tek hücreli zigotu oluşturmasıdır; iki farklı parçanın birleşip yeni ve tek bir bütün oluşturması bu olaya en uygun benzetmedir. Tren benzetmesi kanalların taşıma görevine, fabrika testis ile yumurtalığa, genişleyen oda ise rahme uyar. En güçlü çeldirici tren benzetmesidir; yumurta kanalı döllenmenin yeri olsa da bu benzetme yalnız taşımayı anlatır.")

t(tip="olumsuz kök",kalip="bağlam",z="orta",
  k="Yumurta kanallarıyla ilgili bir sunum hazırlayan Lina, slaytlarına aşağıdaki bilgileri yazdı.\n\n**Lina'nın slaytlarındaki bilgilerden hangisi yanlıştır?**",
  s=["Yumurta kanalları yumurta hücresi üreterek rahme gönderir.","Yumurta kanalları yumurtalıklar ile rahim arasında uzanır.",
     "Döllenme genellikle yumurta kanalında gerçekleşir.","Oluşan zigot yumurta kanalında bölünmeye başlar."],
  cel=[None,"Bilgi doğrudur; kanallar rahmin iki yanından yumurtalıklara doğru uzanır.",
       "Bilgi doğrudur; sperm ile yumurta yumurta kanalında karşılaşır.","Bilgi doğrudur; zigot rahme ilerlerken bölünmeye başlar."],
  coz="Yumurta kanalları yumurta üretmez; yumurtalıkta üretilen yumurtayı rahme taşır. Bu yüzden ilk bilgi yanlıştır. Kanalların yumurtalık ile rahim arasında uzanması, döllenmenin burada olması ve zigotun burada bölünmeye başlaması doğrudur. Soruda kanalın 'taşıma' görevi ile yumurtalığın 'üretme' görevinin karıştırılması yoklanmaktadır.")

t(tip="görüş değerlendirme",kalip="bağlam",z="orta",
  k="Fen dersinde Alp, \"Erkekte üretra hem boşaltım sistemine hem de üreme sistemine hizmet eder.\" diyor.\n\n**Alp'in bu görüşünü destekleyen kanıt hangisidir?**",
  s=["Üretradan hem idrar hem de sperm vücut dışına atılır.","Üretrada sperm hücreleri üretilir.",
     "Üretra, testisleri yardımcı bezlere bağlar.","Üretra, idrarı böbreklerde süzer."],
  cel=[None,"Sperm testiste üretilir; üretra yalnız bir geçiş yoludur.",
       "Testisleri yardımcı bezlere doğru bağlayan yapı sperm kanalıdır.",
       "İdrar böbreklerde oluşur; üretra yalnız idrarın dışarı atıldığı yoldur."],
  coz="Bir yapının iki sisteme hizmet ettiğini göstermek için iki sistemin de ürününü taşıdığı gösterilmelidir. Erkekte idrar (boşaltım ürünü) ve sperm (üreme hücresi) aynı yolu, yani üretrayı kullanarak vücut dışına çıkar; bu, Alp'in görüşünü destekler. 'Üretrada sperm üretilir' çeldiricisi, taşıyan yapı ile üreten yapıyı karıştıran öğrenciyi yakalar.")

t(tip="varsayım",kalip="öncüllü",z="zor",sira=True,dogru="Yalnız II",
  k="Bir araştırma raporunda, rahim iç çeperi hiç kalınlaşamayan bir kadın örnek olarak verilmiştir; bu kadının yumurtalıkları ve yumurta kanalları sağlıklıdır.\nI. Yumurtalıklar yumurta üretmeyi bırakır.\nII. Döllenme olsa bile embriyo rahme tutunup gelişemez.\nIII. Yumurta ile sperm yumurta kanalında karşılaşamaz.\n\n**Bu kadın için hangi ifadeler doğrudur?**",
  s=ONC2,
  cel=[None,"Yumurtalıklar sağlıklıdır, yumurta üretimi sürer; kanallar açık olduğundan karşılaşma da olabilir.",
       "Kanallar sağlıklı olduğundan yumurta ve sperm karşılaşabilir; III yanlıştır.",
       "I ve III yanlıştır; sorun yalnız rahim çeperindedir."],
  coz="Rahim iç çeperi kalınlaşmazsa embriyonun tutunup beslenebileceği ortam oluşmaz; döllenme olsa bile embriyo gelişemez (II doğru). Yumurtalıklar sağlıklı olduğundan yumurta üretimi sürer (I yanlış). Yumurta kanalları açık olduğundan yumurta ve sperm kanalda karşılaşabilir (III yanlış). 'II ve III' çeldiricisi, gelişme sorununu döllenme sorunu gibi düşünen öğrenciyi yakalar.")

t(tip="karşılaştırma",kalip="bağlam",z="kolay",
  k="Testis ve yumurtalığı karşılaştıran Azra, iki organın ortak bir özelliğini bulmaya çalışıyor.\n\n**Azra'nın bulması gereken ortak özellik aşağıdakilerden hangisidir?**",
  s=["İkisi de üreme hücresi oluşturan organdır.","İkisi de vücudun dışında bir torba içindedir.",
     "İkisinde de döllenme gerçekleşir.","İkisi de embriyonun geliştiği organdır."],
  cel=[None,"Yalnız testisler vücut dışında bir torbadadır; yumurtalıklar karın boşluğundadır.",
       "Döllenme yumurta kanalında olur; testiste ya da yumurtalıkta olmaz.","Embriyo rahimde gelişir."],
  coz="Testis sperm, yumurtalık yumurta üretir; ikisi de üreme hücresi oluşturan organdır. Testisler vücut dışındaki bir torbada bulunurken yumurtalıklar karın boşluğundadır. Döllenmenin bu organlarda olduğunu söyleyen seçenek en güçlü çeldiricidir; yumurtanın üretildiği yer ile döllenmenin olduğu yer farklıdır.")

t(tip="karar-tercih",kalip="bağlam",z="zor",
  k="Sağlık ocağına başvuran bir çiftin tetkik sonuçları şöyledir: Kadının yumurtalıkları her ay düzenli olarak yumurta bırakmakta, rahim iç çeperi her döngüde kalınlaşmaktadır. Erkeğin spermleri sayıca yeterli ve hareketlidir. Buna rağmen döllenme gerçekleşmemektedir.\n\n**Hekimin bu durumda öncelikle hangi yapının incelenmesini önermesi en uygundur?**",
  s=["Kadının yumurta kanalları","Kadının yumurtalıkları","Kadının rahim iç çeperi","Erkeğin testisleri"],
  cel=[None,"Yumurtalıkların düzenli yumurta bıraktığı tetkikle belirlenmiştir.",
       "Rahim çeperinin kalınlaştığı belirlenmiştir; üstelik sorun tutunma değil, döllenmenin hiç olmamasıdır.",
       "Spermlerin sayıca yeterli ve hareketli olması testislerin sağlıklı çalıştığını gösterir."],
  coz="Döllenme için yumurta ile spermin yumurta kanalında karşılaşması gerekir. Tetkiklerde yumurta üretimi, rahim çeperinin kalınlaşması ve spermlerin durumu normal bulunmuştur; incelenmemiş olan ve döllenmenin gerçekleştiği yer yumurta kanallarıdır. Kanallar tıkalıysa yumurta ile sperm karşılaşamaz. 'Rahim iç çeperi' çeldiricisi, döllenme sorunu ile tutunma sorununu karıştıran öğrenciyi yakalar.")

t(tip="olumsuz kök",kalip="bağlam",z="kolay",
  k="Gebelik süreciyle ilgili hazırlanan bir broşürde fetüs hakkında bilgiler yer alıyor.\n\n**Broşürdeki bilgilerden hangisi yanlıştır?**",
  s=["Fetüs, döllenmeden hemen sonra oluşan tek hücredir.","Fetüs, embriyo döneminden sonra rahimde gelişen canlıdır.",
     "Fetüs dönemi doğuma kadar sürer.","Fetüs, gelişimini rahim içinde sürdürür."],
  cel=[None,"Bilgi doğrudur; embriyo dönemi bitince canlıya fetüs denir.","Bilgi doğrudur; fetüs dönemi doğumla sona erer.",
       "Bilgi doğrudur; fetüs rahimde gelişir."],
  coz="Döllenmeden hemen sonra oluşan tek hücre zigottur, fetüs değildir; bu yüzden ilk bilgi yanlıştır. Zigot bölünerek embriyoyu, embriyo da gelişerek fetüsü oluşturur; fetüs doğuma kadar rahimde gelişir. Soru, zigot, embriyo ve fetüs kavramlarının sırasını karıştırma yanılgısını yoklamaktadır.")

t(tip="neden-sonuç",kalip="uzun şıklı",z="zor",
  k="Âdet döngüsünü araştıran Çınar, rahim iç çeperinin her döngüde yeniden kalınlaştığını öğrendi ve bunun nedenini merak etti.\n\n**Rahim iç çeperinin her döngüde yeniden kalınlaşmasının nedeni aşağıdakilerden hangisidir?**",
  s=["Olası bir döllenmeden sonra embriyonun tutunup beslenebileceği ortamın her döngüde hazırlanması",
     "Yumurta hücresinin rahim iç çeperinde üretilip olgunlaşabilmesi için gereken yerin oluşturulması",
     "Spermlerin rahimde uzun süre kalıp yumurtanın gelmesini bekleyebilmesinin sağlanması",
     "Döllenmenin yumurta kanalı yerine rahim iç çeperinde gerçekleşebilmesinin sağlanması"],
  cel=[None,"Yumurta rahimde değil yumurtalıkta üretilir.",
       "Rahim iç çeperi sperm bekletmek için kalınlaşmaz; spermler yumurta kanalına ilerler.",
       "Döllenme rahimde değil yumurta kanalında gerçekleşir."],
  coz="Rahim iç çeperi her döngüde olası bir döllenmeye hazırlanır: kalınlaşır ve kan damarlarınca zenginleşir. Döllenme olursa embriyo bu çepere tutunup beslenir; olmazsa çeper kanamayla atılır ve sonraki döngüde yeniden kalınlaşır. 'Döllenmenin rahimde gerçekleşebilmesi' çeldiricisi, döllenme yeri ile gelişme yerini karıştıran öğrenciyi yakalar.")

t(tip="öncüllü çıkarım",kalip="öncüllü",z="kolay",sira=True,dogru="II ve III",
  k="Poyraz, erkek üreme sistemini incelerken defterine şu bilgileri yazdı:\nI. Yardımcı bezler sperm hücresi üretir.\nII. Sperm kanalı spermleri testisten üretraya taşır.\nIII. Spermler üretra yoluyla vücut dışına atılır.\n\n**Poyraz'ın yazdığı bilgilerden hangileri doğrudur?**",
  s=ONC,
  cel=["I yanlıştır; yardımcı bezler sperm üretmez, spermlere sıvı katar.","I yanlıştır; sperm yalnız testiste üretilir.",
       "I yanlıştır; III ise doğrudur.",None],
  coz="Spermler testiste üretilir; yardımcı bezler sperm değil, spermleri besleyen ve hareketini kolaylaştıran sıvıyı üretir (I yanlış). Sperm kanalı spermleri testisten üretraya taşır (II doğru) ve spermler üretra yoluyla vücut dışına atılır (III doğru). 'I ve II' çeldiricisi, sıvı salgılayan bezleri sperm üreten organ sanan öğrenciyi yakalar.")

# ---------------------------------------------------------------- OYSS
O=[]
def o(**k): O.append(k)

o(tip="yapı-ilişki",z="orta",g="P35",
  k="Ders kitabındaki dişi üreme sistemi şemasında dört yapı yıldız, üçgen, daire ve kare işaretleriyle gösterilmiştir.",
  p=[("Yıldız ve daire ile gösterilen yapıların adlarını ve birer görevini yazınız.",
      "Yıldız: yumurtalık; yumurta hücresi üretir. Daire: rahim; embriyonun tutunup doğuma kadar geliştiği organdır.",4,
      "Yumurtalık ve rahimden yalnız birini görevi ile doğru yazan ya da iki adı doğru yazıp görevleri yazmayan öğrenciye 2 puan; yalnız bir adı doğru yazana 1 puan verilir."),
     ("Üçgen ile gösterilen yapının, yıldızla gösterilen yapıyla ilişkisini açıklayınız.",
      "Üçgen yumurta kanalıdır; yumurtalıktan (yıldız) ayrılan yumurtayı alıp rahme taşır ve döllenme genellikle bu kanalda gerçekleşir.",3,
      "Yapıyı yumurta kanalı olarak adlandırıp yalnız 'yumurtayı taşır' yazan ya da yalnız döllenmenin burada olduğunu belirten öğrenciye 2 puan; yalnız adı doğru yazana 1 puan verilir."),
     ("Kare ile gösterilen yapının adını ve doğumdaki görevini yazınız.",
      "Kare doğum kanalıdır; doğumda bebek rahimden bu kanal yoluyla dışarı çıkar.",3,
      "Yalnız 'doğum kanalı' adını yazan ya da görevi doğru yazıp adı yanlış veren öğrenciye 1 puan verilir.")])

o(tip="veri yorumlama",z="orta",g="P36",
  k="Yirmi sekiz günlük bir âdet döngüsü, bir sağlık kitapçığında takvim şeridi olarak gösterilmiştir. Kırmızı kutular kanama günlerini, yıldız ise yumurtanın yumurtalıktan ayrıldığı günü göstermektedir.",
  p=[("Takvime göre kanama kaç gün sürmüştür? Kanamayla vücuttan atılan yapı nedir?",
      "Kanama 5 gün (1-5. günler) sürmüştür. Kanamayla kalınlaşmış rahim iç çeperi vücuttan atılır.",3,
      "Gün sayısını (5) doğru yazıp atılan yapıyı yazmayan ya da yalnız 'rahim iç çeperi' cevabını veren öğrenciye 1 puan; atılan yapı için yalnız 'kan' yazan öğrenciye o kısım için puan verilmez."),
     ("Yumurta hangi gün yumurtalıktan ayrılmıştır? Bu yumurta döllenecekse spermle nerede karşılaşmalıdır?",
      "14. günde ayrılmıştır; spermle yumurta kanalında karşılaşmalıdır.",3,
      "Günü (14) doğru okuyup karşılaşma yerini rahim olarak yazan ya da yeri doğru yazıp günü yanlış okuyan öğrenciye 1 puan verilir."),
     ("Bu döngüde döllenme olur ve embriyo rahme tutunursa takvimdeki 1-5. günlere karşılık gelen olay bir sonraki döngüde görülür mü? Nedenini açıklayınız.",
      "Görülmez. Embriyo rahim iç çeperine tutunup ondan beslendiği için çeper korunur, kanamayla atılmaz; âdet kanaması olmaz.",4,
      "'Görülmez' deyip nedeni çeperin korunmasına değinmeden yalnız 'gebelik başladığı için' diye açıklayan öğrenciye 2 puan; gerekçesiz 'görülmez' yazana 1 puan verilir.")])

o(tip="gözlem yorumlama",z="kolay",g="P37",
  k="Biyoloji kulübünün izlediği bir belgeselden alınan büyütülmüş çizimde, bir yumurta hücresi ve çevresindeki spermler görülmektedir.",
  p=[("Görselde gerçekleşmekte olan olayın adını ve bu olayın dişi üreme sisteminin hangi bölümünde gerçekleştiğini yazınız.",
      "Döllenme; yumurta kanalında gerçekleşir.",3,
      "Olayın adını (döllenme) doğru yazıp yerini rahim ya da yumurtalık olarak yazan öğrenciye 2 puan; yalnız yeri doğru yazana 1 puan verilir."),
     ("Görselde yumurtaya çok sayıda sperm ulaşmıştır. Görsele göre yumurtayı kaç sperm döller? Diğer spermlere ne olduğunu belirtiniz.",
      "Yumurtayı yalnız bir sperm döller; görselde yalnız bir spermin başı yumurtanın dış katmanından girmiştir, diğerleri dışarıda kalır ve yumurtaya giremez.",3,
      "'Bir sperm' cevabını verip diğer spermlerin durumunu açıklamayan öğrenciye 2 puan verilir."),
     ("Bu olay sonucunda oluşan hücrenin adını ve bu hücrenin rahme ulaşıncaya kadar geçirdiği değişimi yazınız.",
      "Zigot oluşur. Zigot yumurta kanalında bölünmeye başlar, bölünerek çok hücreli bir hücre topuna dönüşür, rahme ilerler ve rahim iç çeperine tutunur.",4,
      "Yalnız 'zigot' adını yazan öğrenciye 2 puan; zigotu adlandırmadan bölünerek rahme ilerlediğini açıklayan öğrenciye 2 puan verilir.")])

o(tip="veri yorumlama",z="zor",g="P38",
  k="Bir hastanenin gebe bilgilendirme kitapçığında, rahimde gelişen canlının döllenmeden sonraki haftalara göre yaklaşık boyları tabloda verilmiştir.",
  p=[("Tablodaki ölçümlerden hangisi embriyo dönemine, hangileri fetüs dönemine aittir? Gerekçenizi yazınız.",
      "8. hafta ölçümü embriyo dönemine; 12, 20, 28, 36 ve 40. hafta ölçümleri fetüs dönemine aittir. Embriyo dönemi ilk 8 haftayı kapsar, 9. haftadan doğuma kadar canlıya fetüs denir.",4,
      "Dönemleri doğru ayırıp 8 haftalık sınırı gerekçe olarak yazmayan öğrenciye 2 puan; yalnız 8. haftayı embriyo olarak belirleyen öğrenciye 1 puan verilir."),
     ("Ardışık iki ölçüm arasında haftalık ortalama boy artışının en fazla olduğu aralığı hesaplayarak bulunuz.",
      "12-20. haftalar: (25 - 7) / 8 = 2,25 cm/hafta. Diğer aralıklar: 8-12: 1,25; 20-28: 1,5; 28-36: 1,25; 36-40: 0,75 cm/hafta.",4,
      "12-20 aralığını bulup haftalık hesaplamayı göstermeyen öğrenciye 2 puan; haftalık bölmeyi doğru kurup tek bir aralıkta işlem hatası yapan öğrenciye 2 puan verilir."),
     ("40. haftadaki boy, 12. haftadaki boyun yaklaşık kaç katıdır?",
      "50 / 7 ≈ 7 katıdır.",2,
      "Bölme yerine çıkarma yapıp aradaki farkı (43 cm) bulan öğrenciye 1 puan verilir.")])

o(tip="karşılaştırma",z="orta",g="P39",
  k="Bir hastane laboratuvarında üç farklı kişiden alınan sperm örnekleri mikroskopla incelenmiş ve görüntüler çizilmiştir. Çizimlerde kuyruğun arkasındaki küçük çizgiler spermin hareket ettiğini göstermektedir.",
  p=[("Hangi örnekte döllenme olasılığı en yüksektir? Görseldeki iki gözleme dayanarak açıklayınız.",
      "1. örnek; sperm sayısı fazladır ve spermlerin kuyrukları sağlamdır, hareket etmektedirler.",4,
      "1. örneği seçip yalnız bir gözlemi (sayı ya da hareket) gerekçe gösteren öğrenciye 2 puan; gerekçesiz doğru seçime 1 puan verilir."),
     ("2. örnekteki spermlerin döllenme olasılığı neden düşüktür? Spermin yapısı ile görevi arasındaki ilişkiyi kullanarak açıklayınız.",
      "Spermlerin çoğunun kuyruğu kısa, bükük ya da yoktur ve hareket etmemektedirler. Kuyruk spermin yüzerek yumurtaya ulaşmasını sağladığından bu spermler yumurta kanalındaki yumurtaya ulaşamaz.",3,
      "Kuyruk bozukluğunu belirtip kuyruğun yüzme (hareket) görevine değinmeyen öğrenciye 1 puan verilir."),
     ("3. örnekteki spermler sağlıklı görünse de döllenme olasılığı neden düşüktür?",
      "Sperm sayısı çok azdır; spermlerin çok azı yumurtanın bulunduğu yere ulaşabildiğinden az sayıda spermle yumurtaya ulaşma olasılığı düşer.",3,
      "Yalnız 'sayı az' yazıp yolda spermlerin çoğunun kaybolduğuna değinmeyen öğrenciye 2 puan verilir.")])

o(tip="neden-sonuç",z="zor",g="P40",
  k="Aile sağlığı merkezindeki bir eğitim sunumunda, üç farklı kadının üreme sistemine ait durumlar tabloyla verilmiştir.",
  p=[("Hangi durumda döllenme gerçekleşebilir ancak embriyo rahimde gelişemez? Nedenini yazınız.",
      "2. durum; yumurta bırakılır ve kanallar açıktır, bu yüzden döllenme olabilir. Ancak rahim iç çeperi kalınlaşmadığı için embriyo tutunup beslenemez.",4,
      "2. durumu seçip yalnız döllenmenin olabileceğini ya da yalnız çeperin kalınlaşmadığını gerekçe gösteren öğrenciye 2 puan verilir."),
     ("1. durumda yumurtalık ve rahim sağlıklı olduğu hâlde döllenme neden gerçekleşmez?",
      "İki yumurta kanalı da tıkalıdır; spermler yumurtaya, yumurta da spermlere ulaşamaz. Yumurta ile sperm kanalda karşılaşamadığı için döllenme olmaz.",3,
      "Yalnız 'kanallar tıkalı' yazıp yumurta ile spermin karşılaşamadığını açıklamayan öğrenciye 1 puan verilir."),
     ("3. durumda döllenme olmamasının nedenini organın göreviyle ilişkilendirerek açıklayınız.",
      "Yumurtalığın görevi yumurta üretip bırakmaktır; bu kadında yumurtalık yumurta bırakmadığı için kanallar açık ve rahim sağlıklı olsa da döllenecek yumurta yoktur.",3,
      "Yalnız 'yumurta yok' diyip yumurtalığın görevine değinmeyen öğrenciye 2 puan verilir.")])

o(tip="hata bulma",z="orta",g="P41",
  k="Okul bilim şenliğinde üç öğrenci grubu, döllenmeden sonraki gelişimi resimlerle anlatan afişler hazırladı. Afişlerdeki resimler soldan sağa oklarla sıralanmıştır.",
  p=[("Gelişim sırasını doğru gösteren afiş hangisidir?","1. afiş.",2,
      "1. afişle birlikte hatalı afişlerden birini de doğru kabul eden öğrenciye 1 puan verilir."),
     ("2. ve 3. afişlerdeki hataları ayrı ayrı yazınız.",
      "2. afişte fetüs, embriyodan önce gösterilmiştir; embriyo ile fetüsün yeri değişmelidir. 3. afişte tek hücreli zigot, sperm ile yumurtanın birleşmesinden (döllenmeden) önce gösterilmiştir.",4,
      "İki afişten yalnız birinin hatasını doğru yazan öğrenciye 2 puan; 2. afiş için yalnız hücre topu resminin eksikliğini belirten öğrenciye o afiş için 1 puan verilir."),
     ("1. afişteki ikinci resimde gösterilen hücrenin adı nedir ve nerede oluşur?","Zigottur; yumurta kanalında oluşur.",2,
      "Adı doğru yazıp oluştuğu yeri rahim olarak yazan öğrenciye 1 puan verilir.")])

o(tip="kavram ilişkisi",z="kolay",g="P42",
  k="Fen dersinde hazırlanan bilgi haritasında bazı kavramlar K, L ve M harfleriyle gizlenmiştir.",
  p=[("K, L ve M yerine yazılması gereken kavramları yazınız.","K: sperm, L: yumurta, M: zigot.",3,
      "K ve L'yi doğru yazıp M'yi 'embriyo' olarak yazan öğrenciye 2 puan; K ile L'yi yer değiştirerek yazan öğrenciye 1 puan verilir."),
     ("Haritadaki 'yumurta kanalında birleşir' bağlantısı yerine 'rahimde birleşir' yazılsaydı harita bilimsel olarak doğru olur muydu? Açıklayınız.",
      "Olmazdı. Sperm ile yumurta yumurta kanalında birleşir; rahim ise oluşan embriyonun tutunup geliştiği yerdir.",3,
      "'Olmazdı' deyip yalnız döllenmenin kanalda olduğunu yazan, rahmin görevine değinmeyen öğrenciye 2 puan verilir."),
     ("Haritada M'den embriyoya giden bağlantıda yazan iki olayı sırasıyla açıklayınız.",
      "Önce zigot bölünerek çok hücreli bir yapıya dönüşür; sonra bu yapı rahme ulaşıp rahim iç çeperine tutunur ve embriyo olarak gelişir.",2,
      "İki olayı doğru yazıp sırasını ters veren öğrenciye 1 puan verilir.")])

o(tip="neden-sonuç",z="orta",g="P43",
  k="Bir ders kitabında yumurtalık ile yumurta kanalının ucu büyütülmüş olarak çizilmiştir.",
  p=[("Görselde gösterilen olayı yazınız. Bu olay 28 günlük bir âdet döngüsünün yaklaşık hangi gününde gerçekleşir?",
      "Yumurtanın yumurtalıktan ayrılmasıdır; 28 günlük döngüde yaklaşık 14. günde gerçekleşir.",3,
      "Olayı doğru yazıp günü yazmayan öğrenciye 2 puan; olayı adlandıramayıp yalnız günü doğru yazana 1 puan verilir."),
     ("Görselde yumurta kanalının ucunun yumurtalığa yapışık olmadığı, saçaklı bir huni biçiminde olduğu görülüyor. Bu biçimin yumurta için önemini açıklayınız.",
      "Kanal ile yumurtalık arasında doğrudan bağlantı yoktur; saçaklı huni, yumurtalıktan ayrılan yumurtayı yakalayıp kanalın içine alır ve yumurtanın kanala girmeden kaybolmasını önler.",4,
      "Yalnız 'yumurtayı kanala alır' yazıp yumurtalıkla kanalın bitişik olmadığına değinmeyen öğrenciye 2 puan verilir."),
     ("Huni biçimli uç hasar görürse döllenme olasılığı nasıl etkilenir? Nedeniyle yazınız.",
      "Azalır; yumurta kanala alınamazsa yumurta kanalında spermle karşılaşamaz.",3,
      "'Azalır' deyip nedeni yazmayan öğrenciye 1 puan verilir.")])

o(tip="süreç",z="orta",g="P44",
  k="Yumurtalıktan ayrılan bir yumurtanın başına gelebilecekler bir karar akış şemasıyla gösterilmiş, bazı kutular K, L ve M harfleriyle boş bırakılmıştır.",
  p=[("K, L ve M kutularına yazılması gereken olayları yazınız.",
      "K: Döllenme olur, zigot oluşur. L: Zigot bölünerek rahme ilerler; oluşan yapı rahim iç çeperine tutunur ve embriyo olarak gelişir. M: Kalınlaşmış rahim iç çeperi kanamayla atılır (âdet kanaması).",4,
      "K ve L'yi doğru yazıp M'yi boş bırakan ya da yalnız M'yi doğru yazan öğrenciye 2 puan; yalnız K'yi doğru yazana 1 puan verilir."),
     ("'Hayır' yolundaki yumurtanın döllenebilmesi için ne olması gerekirdi?",
      "Yumurtanın, canlılığını yitirmeden önce yumurta kanalında bir spermle karşılaşması gerekirdi.",2,
      "Spermle karşılaşmayı yazıp karşılaşma yerini rahim olarak veren öğrenciye 1 puan verilir."),
     ("'Evet' yolunda ilerleyen bir kadında sonraki aylarda âdet kanaması neden görülmez?",
      "Embriyo rahim iç çeperine tutunup gelişir; çeper embriyoyu beslemek için korunduğundan kanamayla atılmaz.",3,
      "Yalnız 'gebelik başladı' yazıp çeperin korunmasına değinmeyen öğrenciye 1 puan verilir.")])

o(tip="hata bulma",z="orta",g="P45",
  k="Model yapımı ödevinde Ela, oyun hamuruyla dişi üreme sistemi modeli hazırladı. Öğretmeni modelde önemli bir yapının eksik olduğunu söyledi.",
  p=[("Modelde eksik olan yapı hangisidir? Modelin hangi kısmına eklenmelidir?",
      "Yumurta kanalları eksiktir; rahmin iki üst köşesinden başlayıp yumurtalıklara doğru uzanacak şekilde eklenmeli, yumurtalıklar da rahimden ayrılıp kanalların ucuna yakın konmalıdır.",3,
      "Yapıyı doğru adlandırıp nereye ekleneceğini yazmayan öğrenciye 2 puan verilir."),
     ("Bu model kullanılarak hangi olayın gerçekleştiği yer gösterilemez? Açıklayınız.",
      "Döllenme; döllenme yumurta kanalında gerçekleştiğinden kanal olmadan döllenme yeri gösterilemez. Yumurtanın rahme taşınması da gösterilemez.",3,
      "Yalnız 'yumurtanın rahme taşınması' cevabını veren öğrenciye 2 puan verilir."),
     ("Yumurtalıkların rahme doğrudan yapıştırılması hangi kavram yanılgısına yol açabilir?",
      "Yumurtanın yumurtalıktan doğrudan rahme geçtiği ya da yumurtanın rahimde oluştuğu yanılgısına yol açabilir.",2,
      "Yanılgıyı yalnız 'yumurtalık rahmin bir parçasıdır' biçiminde belirten öğrenciye 1 puan verilir.")])

o(tip="kavram ilişkisi",z="kolay",g="P46",
  k="Biyoloji kulübünün kavram kartları etkinliğinde dört kartın tarifleri tabloda verilmiştir.",
  p=[("Her kartın tarif ettiği kavramı yazınız.","1: zigot, 2: embriyo, 3: fetüs, 4: sperm.",4,
      "Embriyo ile fetüsü yer değiştirip diğer iki kartı doğru yazan öğrenciye 2 puan; yalnız zigot ve spermi doğru bulan öğrenciye 2 puan verilir."),
     ("1, 2 ve 3. kartlardaki kavramları oluşum sırasına göre dizip her birinin bulunduğu organı yazınız.",
      "Zigot (yumurta kanalı) → embriyo (rahim) → fetüs (rahim).",4,
      "Sırayı doğru yazıp organları yazmayan öğrenciye 2 puan; organları doğru yazıp sırayı karıştıran öğrenciye 2 puan verilir."),
     ("4. karttaki hücrenin üretildiği organ hangisidir?","Testis.",2,
      "Organ yerine yalnız 'erkek üreme sistemi' gibi genel bir cevap veren öğrenciye 1 puan verilir; 'sperm kanalı' cevabına puan verilmez.")])

o(tip="görüş değerlendirme",z="zor",
  k="Sağlık ocağında düzenlenen söyleşide iki öğrenci aile hekimine görüşlerini anlattı.\nBerk: \"Âdet kanaması, yumurtalığın her ay kendini yenilemesidir.\"\nÖykü: \"Sperm kanalları tıkanan bir erkeğin testisleri sperm üretmeye devam eder.\"",
  p=[("Berk'in görüşü doğru mudur? Hatalıysa düzelterek yazınız.",
      "Yanlıştır. Âdet kanaması, döllenme olmadığında kalınlaşmış rahim iç çeperinin kanla birlikte vücuttan atılmasıdır; yumurtalıkla değil rahimle ilgilidir.",3,
      "'Yanlış' deyip yalnız 'rahimle ilgilidir' yazan, çeperin atılmasını açıklamayan öğrenciye 2 puan verilir."),
     ("Öykü'nün görüşünü değerlendiriniz ve bu erkekte spermlerin neden vücut dışına çıkamayacağını açıklayınız.",
      "Doğrudur. Testisler sperm üretmeye devam eder; ancak sperm kanalları spermleri testisten üretraya taşıyan yol olduğundan, kanallar tıkanınca spermler dışarı çıkamaz.",4,
      "'Doğru' deyip yalnız testislerin çalıştığını belirten, kanalın taşıma görevine değinmeyen öğrenciye 2 puan verilir.")])

o(tip="model tasarımı",z="orta",
  k="Mete, okul bilim şenliği için dişi üreme sistemi modeli tasarlıyor. Elinde bir su balonu, içi boş iki ince kablo borusu, iki fındık ve kısa bir karton rulo bulunmaktadır.",
  p=[("Mete'nin bu malzemelerle rahim, yumurta kanalları, yumurtalıklar ve doğum kanalını nasıl temsil edebileceğini birer gerekçeyle yazınız.",
      "Su balonu: rahim (içi boştur, esneyip genişleyebilir). İnce borular: yumurta kanalları (içi boş taşıma yollarıdır). Fındıklar: yumurtalıklar (küçük, çift ve yumurta üreten organlardır). Karton rulo: doğum kanalı (rahmin altında dışa açılan yoldur).",4,
      "Dört eşleştirmeyi doğru yapıp gerekçe yazmayan öğrenciye 2 puan; rahim ve yumurta kanalı eşleştirmelerini gerekçesiyle doğru yapıp diğerlerini yapmayan öğrenciye 2 puan verilir."),
     ("Modelde döllenmenin gerçekleştiği yeri göstermek için işaret nereye konmalıdır? Neden?",
      "İnce borulardan birinin yumurtalığa yakın kısmına; döllenme yumurta kanalında, genellikle yumurtalığa yakın bölümde gerçekleşir.",3,
      "Boruyu seçip işaretin boru üzerindeki yerini belirtmeyen öğrenciye 2 puan verilir."),
     ("Fındıklar boruların ucuna yapıştırılmalı mı, yoksa yakınına mı konmalıdır? Açıklayınız.",
      "Yakınına konmalıdır; yumurtalık yumurta kanalına doğrudan bağlı değildir, ayrılan yumurta kanalın huni biçimli ucu tarafından yakalanır.",3,
      "'Yakınına' deyip gerekçe yazmayan öğrenciye 1 puan verilir.")])

o(tip="varsayım",z="zor",
  k="Fen öğretmeni, insanda üremeyle ilgili iki varsayım kartı hazırladı.\n1. kart: Bir erkeğin testisleri vücut içinde, karın boşluğunda kalmıştır.\n2. kart: Bir kadında rahmin kaslı duvarı doğum sırasında kasılamamaktadır.",
  p=[("1. karttaki durumda sperm üretimi nasıl etkilenir? Nedenini açıklayınız.",
      "Sperm üretimi azalır ya da durur; çünkü sağlıklı sperm üretimi vücut iç sıcaklığından birkaç derece düşük sıcaklık gerektirir, karın boşluğu ise daha sıcaktır.",4,
      "Üretimin etkileneceğini belirtip sıcaklık nedenini yazmayan öğrenciye 1 puan; sıcaklık farkını yazıp etkinin azalma yönünde olduğunu belirtmeyen öğrenciye 2 puan verilir."),
     ("2. karttaki durumda doğum nasıl etkilenir? Rahmin yapısıyla ilişkilendirerek açıklayınız.",
      "Bebek doğum kanalına itilemez, doğal doğum zorlaşır; çünkü doğumda bebeği dışarı iten kuvvet rahmin kaslı duvarının kasılmasıdır.",3,
      "Doğumun zorlaşacağını yazıp kasılmanın itici görevine değinmeyen öğrenciye 1 puan verilir.")])
