KOD="FB.6.3.5"; AD="İnsanda üremeyi sağlayan yapı ve organlar arasındaki ilişkileri çözümleyebilme"
from ciz import *
import textwrap
import matplotlib.patches as mp

# ---- yardımcı çizimler (sütun genişliğinde yaklaşık 8 punto okunacak ölçüde)
def tb(bas,sat,en,fs=10,w=4.0,sol=(),renk="#dbe8f5"):
    """Satır sonu kaydıran tablo. en: sütun payları; sol: sola yaslanan sütunlar."""
    T=sum(en); E=[w*e/T for e in en]; cw=.0885*fs/10
    def sar(t,i,k): return textwrap.wrap(str(t),max(4,int((E[i]-.1)/(cw*(1.12 if k else 1)))),break_long_words=False) or [""]
    R=[[sar(t,i,True) for i,t in enumerate(bas)]]+[[sar(t,i,False) for i,t in enumerate(r)] for r in sat]
    H=[max(len(c) for c in r)*.172*fs/10+.15 for r in R]
    def f(ax):
        ax.set_xlim(0,w); ax.set_ylim(sum(H),0); ax.axis("off"); y=0
        for k,(r,h) in enumerate(zip(R,H)):
            x=0
            for i,c in enumerate(r):
                ax.add_patch(mp.Rectangle((x,y),E[i],h,fc=renk if k==0 else ("#fff" if k%2 else "#f7f9fb"),ec="#445",lw=.9))
                s=i in sol and k>0
                ax.text(x+(.06 if s else E[i]/2),y+h/2,"\n".join(c),ha="left" if s else "center",va="center",fontsize=fs,weight="bold" if k==0 else None,linespacing=1.12)
                x+=E[i]
            y+=h
    return (f,(w+.12,sum(H)+.12))
def kt(ax,x,y,t,fc="#e3f2fd",ec="#1565c0",fs=10,stil="round,pad=.3",**k):
    ax.text(x,y,t,ha="center",va="center",fontsize=fs,bbox=dict(boxstyle=stil,fc=fc,ec=ec,lw=1.2),zorder=3,**k)
def okk(ax,a,b,et=None,dx=0,dy=0,fs=9.5,c="#444"):
    ax.annotate("",b,a,arrowprops=dict(arrowstyle="-|>",lw=1.4,color=c),zorder=2)
    if et: ax.text((a[0]+b[0])/2+dx,(a[1]+b[1])/2+dy,et,ha="center",va="center",fontsize=fs,bbox=dict(fc="white",ec="none",pad=.8),zorder=4)
def temiz(ax): ax.grid(alpha=.3); ax.spines[["top","right"]].set_visible(False)
def tuv(ax,w,h): ax.set_xlim(0,w); ax.set_ylim(0,h); ax.axis("off")
def agac(ifade):
    """Tanılayıcı dallanmış ağaç: 7 ifade (kök, D, Y, DD, DY, YD, YY), 8 çıkış."""
    def f(ax):
        tuv(ax,4.2,3.35); X=[.55,1.85,3.12]; ys=[[1.62],[2.46,.78],[2.88,2.04,1.2,.36]]; k=0
        for lv in range(3):
            for j,y in enumerate(ys[lv]):
                kt(ax,X[lv],y,ifade[k],fs=9.5,stil="round,pad=.22"); k+=1
                hed=[(X[lv+1]-.56,yy) for yy in ys[lv+1][2*j:2*j+2]] if lv<2 else [(3.93,y+.2),(3.93,y-.2)]
                for n,((tx,ty),et) in enumerate(zip(hed,("D","Y"))):
                    a=(X[lv]+.52,y); ax.annotate("",(tx,ty),a,arrowprops=dict(arrowstyle="-|>",lw=1.1,color="#555"))
                    if lv<2: ax.text((a[0]+tx)/2-.06,(a[1]+ty)/2+(.1 if et=="D" else -.1),et,ha="center",va="center",fontsize=10.5,weight="bold",color="#2e7d32" if et=="D" else "#c62828")
                    else:
                        ax.text(3.79,ty+(.09 if et=="D" else -.09),et,ha="center",va="center",fontsize=9,weight="bold",color="#2e7d32" if et=="D" else "#c62828")
                        ax.text(4.06,ty,str(2*j+n+1),ha="center",va="center",fontsize=10,weight="bold",bbox=dict(boxstyle="circle,pad=.16",fc="#fff9c4",ec="#555"))
        ax.text(3.98,3.27,"Çıkış",ha="center",fontsize=9.5,weight="bold")
    return (f,(4.35,3.45))
def yol(ad):
    def f(ax):
        tuv(ax,4,.75)
        for i,t in enumerate(ad):
            x=.45+i*1.03; ax.add_patch(mp.Rectangle((x-.38,.1),.76,.55,fc="#e1f5fe",ec="#333",lw=1.2)); ax.text(x,.375,t,ha="center",va="center",fontsize=10.5)
            if i: okk(ax,(x-.67,.375),(x-.37,.375))
    return (f,(4.1,.95))
def venn(sol,orta,sag,b1,b2):
    def f(ax):
        ax.set_xlim(-2.1,2.1); ax.set_ylim(-1.3,1.6); ax.set_aspect("equal"); ax.axis("off")
        ax.add_patch(mp.Circle((-.78,0),1.27,fc="#bbdefb",ec="#1565c0",alpha=.55,lw=1.5)); ax.add_patch(mp.Circle((.78,0),1.27,fc="#f8bbd0",ec="#ad1457",alpha=.55,lw=1.5))
        ax.text(-1.0,1.4,b1,ha="center",fontsize=10,weight="bold"); ax.text(1.0,1.4,b2,ha="center",fontsize=10,weight="bold")
        for xs,L in ((-1.28,sol),(0,orta),(1.28,sag)):
            for i,t in enumerate(L): ax.text(xs,.52-.52*i,t,ha="center",va="center",fontsize=9.8)
    return (f,(4.2,3.0))
def eslestir(sol,sag,bag):
    def f(ax):
        tuv(ax,4,2.6); Y=[2.3,1.65,1.0,.35]
        for y,t in zip(Y,sol): kt(ax,.66,y,t)
        for y,t in zip(Y,sag): kt(ax,3.1,y,t,fc="#fce4ec",ec="#ad1457")
        for a,b in bag: ax.plot([1.46,2.2],[Y[a],Y[b]],"-o",c="#333",lw=1.5,ms=3.5)
    return (f,(4.1,2.7))
def zaman_cizelgesi():
    def f(ax):
        for a,b,c in [(0,1,"#ce93d8"),(1,8,"#ffcc80"),(8,38,"#a5d6a7")]: ax.barh(0,b-a,left=a,height=.6,color=c,ec="#333")
        ax.text(23,0,"Fetüs dönemi",ha="center",va="center",fontsize=11)
        ax.annotate("Embriyo dönemi",(4.5,.3),(13,.95),fontsize=10,ha="center",va="center",arrowprops=dict(arrowstyle="-",lw=.9))
        ax.annotate("Zigot ve bölünmeler",(.5,.3),(6.8,1.5),fontsize=10,ha="center",va="center",arrowprops=dict(arrowstyle="-",lw=.9))
        ax.annotate("Doğum",(38,.3),(36,.95),fontsize=10,ha="center",va="center",arrowprops=dict(arrowstyle="-",lw=.9))
        ax.set_xlim(-.3,40); ax.set_ylim(-.45,1.75); ax.set_yticks([]); ax.set_xticks(range(0,41,4)); ax.tick_params(labelsize=10)
        ax.set_xlabel("Döllenmeden sonraki hafta",fontsize=10); ax.spines[["top","right","left"]].set_visible(False)
    return (f,(4.1,1.95))
def kutle_cizgi():
    h=[12,16,20,24,28,32,36,40]; k=[14,100,300,600,1000,1700,2600,3400]
    def f(ax):
        ax.plot(h,k,"-o",c="#6a1b9a",ms=5)
        for a,b in zip(h,k): ax.text(a-.3,b+90,f"{b}",ha="center" if a<24 else "right",fontsize=9.5)
        ax.set_xticks(h); ax.set_xlim(10.5,41.5); ax.set_ylim(0,3900); ax.tick_params(labelsize=9.5); ax.set_xlabel("Gebelik haftası",fontsize=10); ax.set_ylabel("Fetüsün ortalama kütlesi (g)",fontsize=10); temiz(ax)
    return (f,(4.1,3.1))
def cember(asama):
    def f(ax):
        n=len(asama); tuv(ax,4,3.1); P=[(2+1.35*np.sin(2*np.pi*i/n),1.52+1.2*np.cos(2*np.pi*i/n)) for i in range(n)]
        for i in range(n):
            a,b=np.array(P[i]),np.array(P[(i+1)%n]); okk(ax,tuple(a+(b-a)*.3),tuple(b-(b-a)*.27)); m=(a+b)/2; c=np.array((2,1.52)); m=c+(m-c)*.68
            ax.text(m[0],m[1],str(i+1),ha="center",va="center",fontsize=10.5,weight="bold",bbox=dict(boxstyle="circle,pad=.18",fc="#fff9c4",ec="#555"))
        for (x,y),e in zip(P,asama): kt(ax,x,y,e,fc="#e8f5e9",ec="#2e7d32",fs=10.5)
    return (f,(4.1,3.2))
def ogrenci_haritasi():
    def f(ax):
        tuv(ax,4.1,3.0); S="#fff8e1"; Y="#e8f5e9"
        for t,x,y,c in (("Testis",.5,2.75,S),("Yumurtalık",.5,1.95,S),("Sperm",1.95,2.75,Y),("Yumurta",1.95,1.95,Y),("Döllenme",3.5,2.35,Y),("Zigot",3.5,1.1,Y),("Fetüs",2.05,1.1,Y),("Embriyo",.5,1.1,Y),("Bebek",.5,.2,Y)): kt(ax,x,y,t,fc=c,ec="#555",fs=10.5)
        okk(ax,(.82,2.75),(1.62,2.75),"üretir",dy=.15); okk(ax,(1.0,1.95),(1.55,1.95),"üretir",dy=.17)
        okk(ax,(2.28,2.7),(3.05,2.45)); okk(ax,(2.35,2.0),(3.05,2.25)); ax.text(3.35,1.93,"yumurta kanalında",ha="center",va="center",fontsize=9.5,style="italic")
        okk(ax,(3.5,1.78),(3.5,1.3),"oluşur"); okk(ax,(3.18,1.1),(2.4,1.1),"bölünür",dy=.15); okk(ax,(1.7,1.1),(.95,1.1),"gelişir",dy=.15); okk(ax,(.5,.9),(.5,.4),"doğar",dx=.33)
    return (f,(4.2,3.1))
def klm_haritasi():
    def f(ax):
        tuv(ax,4.1,3.0)
        for t,x,y in (("Testis",.6,2.75),("Yumurtalık",3.45,2.75),("K",.6,1.75),("M",2.02,1.75),("L",3.45,1.75),("Embriyo",2.02,.35),("Fetüs",3.6,.35)):
            h=len(t)==1; kt(ax,x,y,t,fc="#fff59d" if h else "#e1f5fe",ec="#555",fs=13 if h else 10.5,stil="circle,pad=.25" if h else "round,pad=.3")
        okk(ax,(.6,2.55),(.6,2.0),"üretir"); okk(ax,(3.45,2.55),(3.45,2.0),"üretir"); okk(ax,(.85,1.75),(1.77,1.75)); okk(ax,(3.2,1.75),(2.27,1.75))
        ax.text(2.02,2.2,"yumurta kanalında\nbirleşir",ha="center",va="center",fontsize=9.5,style="italic")
        okk(ax,(2.02,1.5),(2.02,.55)); ax.text(2.1,1.03,"bölünür, sonra rahim\niç çeperine tutunur",ha="left",va="center",fontsize=9.5,style="italic"); okk(ax,(2.42,.35),(3.28,.35),"gelişir",dy=.15)
    return (f,(4.2,3.1))
def karar_akis():
    def f(ax):
        tuv(ax,4.1,3.3); kt(ax,2.05,3.08,"Yumurta, yumurta kanalına geçer."); kt(ax,2.05,2.4,"Spermle karşılaştı mı?",fc="#fff9c4",ec="#f9a825"); okk(ax,(2.05,2.9),(2.05,2.6))
        okk(ax,(1.4,2.2),(.95,1.88),"Evet",dx=-.3); okk(ax,(2.7,2.2),(3.1,1.95),"Hayır",dx=.36)
        for t,y in (("K",1.68),("L",.95)): kt(ax,.85,y,t,fc="#fff",ec="#333",fs=13)
        kt(ax,3.15,1.65,"Yumurta canlılığını\nyitirir.",fc="#f5f5f5",ec="#555"); kt(ax,3.15,.95,"M",fc="#fff",ec="#333",fs=13)
        kt(ax,.95,.2,"Doğuma kadar gelişim",fc="#e8f5e9",ec="#2e7d32"); kt(ax,3.15,.2,"Yeni döngü başlar.",fc="#fce4ec",ec="#ad1457")
        for x in (.85,3.15): okk(ax,(x,1.45 if x<1 else 1.38),(x,1.18)); okk(ax,(x,.73),(x,.42))
    return (f,(4.2,3.4))
def izgara(L,n=3):
    def f(ax):
        tuv(ax,4,1.95)
        for i,t in enumerate(L):
            x=i%n*1.33; y=1.3-i//n*.65; ax.add_patch(mp.Rectangle((x,y),1.33,.65,fc="#f1f8ff",ec="#345",lw=1.3)); ax.text(x+.07,y+.5,str(i+1),fontsize=9.5,weight="bold",va="center",color="#0d47a1"); ax.text(x+.7,y+.28,t,fontsize=10,ha="center",va="center",linespacing=1.05)
    return (f,(4.1,2.05))
def bas_govde():
    def f(ax):
        x=np.arange(3); B=[1,8,12.5]; T=[2,25,50]
        for d,v,c,h,e in ((-.2,B,"#ffb74d","","Baş boyu"),(.2,T,"#90caf9","//","Tüm boy")):
            ax.bar(x+d,v,.38,color=c,ec="#333",hatch=h,label=e)
            for i,u in enumerate(v): ax.text(i+d,u+.9,f"{u}".replace(".",","),ha="center",fontsize=10)
        ax.set_xticks(x); ax.set_xticklabels(["8 haftalık\nembriyo","20 haftalık\nfetüs","Yeni doğan\nbebek"]); ax.set_ylim(0,57); ax.set_ylabel("Uzunluk (cm)",fontsize=10); ax.tick_params(labelsize=10); ax.legend(fontsize=10,loc="upper left"); ax.spines[["top","right"]].set_visible(False)
    return (f,(4.1,3.1))
def hucre_sayisi():
    def f(ax):
        v=[1,2,4,8,16]; ax.bar(["1.","2.","3.","4.","5."],v,color="#b39ddb",ec="#333",width=.6)
        for i,u in enumerate(v): ax.text(i,u+.35,str(u),ha="center",fontsize=10)
        ax.set_ylim(0,18.5); ax.set_xlabel("Gözlem",fontsize=10); ax.set_ylabel("Hücre sayısı",fontsize=10); ax.tick_params(labelsize=10); ax.spines[["top","right"]].set_visible(False)
    return (f,(4.0,2.6))
def sicaklik():
    def f(ax):
        x=[32,33,34,35,36,37,38]; y=[88,92,90,74,48,22,8]; ax.plot(x,y,"-o",c="#c62828",ms=5)
        for a,b in zip(x,y): ax.text(a+(.12 if a>34 else 0),b+3,str(b),ha="left" if a>34 else "center",fontsize=9.5)
        ax.set_ylim(0,108); ax.set_xticks(x); ax.set_xlim(31.6,38.6); ax.set_xlabel("Testis sıcaklığı (°C)",fontsize=10); ax.set_ylabel("Sağlıklı sperm (%)",fontsize=10); ax.tick_params(labelsize=10); temiz(ax)
    return (f,(4.1,2.9))
def domino(T):
    def f(ax):
        tuv(ax,4,3.3)
        for i,(a,b) in enumerate(T):
            y=3.25-(i+1)*.65; bosluk=a is None
            ax.add_patch(mp.FancyBboxPatch((.05,y+.04),3.9,.5,boxstyle="round,pad=.02",fc="#fff" if bosluk else "#fffde7",ec="#333",lw=1.4,ls="--" if bosluk else "-")); ax.plot([1.62,1.62],[y+.02,y+.56],c="#333",lw=1.2,ls="--" if bosluk else "-")
            if not bosluk: ax.text(.84,y+.29,a,ha="center",va="center",fontsize=10,weight="bold"); ax.text(2.8,y+.29,b,ha="center",va="center",fontsize=10)
    return (f,(4.1,3.35))

CIZ={
 "P06":yol(["Testis","Üretra","Sperm\nkanalı","Vücut\ndışı"]),
 "P07":agac(["Döllenme\nrahimde olur.","Zigot,\nyumurtalıkta\noluşur.","Yumurta,\nyumurtalıkta\nüretilir.","Sperm,\nrahimde üretilir.","Fetüs, zigottan\nönce oluşur.","Fetüs, embriyo-\ndan sonra gelir.","Sperm kanalı\nsperm üretir."]),
 "P09":tb(["Özellik","Sperm","Yumurta"],[["Büyüklük","0,05 mm uzunluk","0,1 mm çap"],["Biçim","Baş ve kuyruk","Yuvarlak"],["Hareket","Kuyruğunu çırparak yüzer","Kendi kendine hareket etmez"],["Bir seferde bırakılan sayı","Milyonlarca","Genellikle 1"]],(1.05,1.4,1.4)),
 "P14":venn(["Testis","Sperm\nkanalı","Yardımcı\nbezler"],["Üreme\nhücresi\nüretir","","Rahim"],["Yumurtalık","Yumurta\nkanalı","Doğum\nkanalı"],"Erkek üreme sistemi","Dişi üreme sistemi"),
 "P15":tb(["Bölge","Ulaşan sperm sayısı (yaklaşık)"],[["Doğum kanalına bırakılan","200 000 000"],["Rahme geçen","1 000 000"],["Yumurta kanallarına ulaşan","10 000"],["Yumurtanın yanına ulaşan","200"],["Yumurtayı dölleyen","1"]],(2.4,1.7)),
 "P17":tb(["Yapı","Benzetme","Gerekçe"],[["Yumurtalık","Tohum deposu","Üreme hücrelerinin bulunup olgunlaştığı yer"],["Yumurta kanalı","Buluşma köprüsü","Yumurta ile spermin karşılaştığı yol"],["Rahim","Kuluçka odası","Embriyonun tutunup geliştiği yer"],["Doğum kanalı","Bebek odası","Fetüsün aylarca kalıp büyüdüğü yer"]],(1.05,1.05,1.9)),
 "P19":zaman_cizelgesi(),
 "P20":tb(["Malzeme","İçi boş mu?","Esneyip genişler mi?","Eski boyutuna döner mi?"],[["Cam kavanoz","Evet","Hayır","Boyutu değişmez"],["Balon","Evet","Evet","Evet"],["Karton kutu","Evet","Hayır","Boyutu değişmez"],["Oyun hamuru topu","Hayır","Evet","Hayır"]],(1.15,.75,1.05,1.05)),
 "P24":tb(["Yapı","Sistem","Görevi"],[["Testis","Erkek","Sperm üretir."],["Yardımcı bezler","Erkek","Spermlere sıvı katar."],["Yumurta kanalı","Dişi","Döllenmenin gerçekleştiği yerdir."],["Rahim","Dişi","Yumurta üretir."],["Doğum kanalı","Dişi","Doğumda bebeğin çıktığı yoldur."]],(1.15,.8,2.05)),
 "P25":kutle_cizgi(),
 "P30":cember(["Bebek","Çocuk","Ergen","Yetişkin","Zigot","Embriyo","Fetüs"]),
 "P32":tb(["No","İfade","Emir'in cevabı"],[["1","Sperm testiste üretilir.","D"],["2","Döllenme rahimde olur.","D"],["3","Zigot bölünerek embriyoyu oluşturur.","D"],["4","Fetüs, embriyodan önce gelen dönemdir.","Y"],["5","Yumurta kanalı yumurtayı rahme taşır.","Y"]],(.4,2.6,1),sol=(1,)),
 "P33":eslestir(["1. Testis","2. Yumurta kanalı","3. Rahim","4. Yumurtalık"],["a. Yumurta üretir","b. Sperm üretir","c. Döllenmenin\ngerçekleştiği yerdir","d. Embriyonun\ngeliştiği yerdir"],[(0,1),(1,3),(2,2),(3,0)]),
 "P34":ogrenci_haritasi(),
 "P71":izgara(["Testis","Yumurta\nkanalı","Üretra","Rahim","Sperm\nkanalı","Yumurtalık","Yardımcı\nbez","Doğum\nkanalı","Böbrek"]),
 "P72":hucre_sayisi(),
 "P73":bas_govde(),
 "P74":domino([("BAŞLA","Yumurtayı üretir."),("Yumurtalık","Döllenmenin gerçekleştiği\nyerdir."),(None,None),("Rahim","Bebeğin doğarken geçtiği\nyoldur."),("Doğum kanalı","BİTİR")]),
 # OYSS
 "P75":sicaklik(),
 "P38":tb(["Döllenmeden sonraki hafta","Yaklaşık boy (cm)"],[["8","2"],["12","7"],["20","25"],["28","37"],["36","47"],["40","50"]],(2.1,1.6)),
 "P40":tb(["Durum","Yumurtalık","Yumurta kanalları","Rahim iç çeperi"],[["1","Yumurta bırakıyor","İkisi de tıkalı","Embriyonun tutunmasına uygun"],["2","Yumurta bırakıyor","İkisi de açık","İnce kalıyor, tutunmaya uygun değil"],["3","Yumurta bırakmıyor","İkisi de açık","Embriyonun tutunmasına uygun"]],(.75,1.05,1.0,1.4)),
 "P42":klm_haritasi(),
 "P44":karar_akis(),
 "P46":tb(["Kart","Tarif"],[["1","Döllenme sonucu oluşan tek hücre"],["2","Rahim iç çeperine tutunmuş, ilk 8 haftadaki canlı"],["3","9. haftadan doğuma kadar rahimde gelişen canlı"],["4","Kuyruğuyla yüzerek hareket eden üreme hücresi"]],(.6,3.4),sol=(1,)),
}

# ---- Gemini istemleri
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
 "P70":("Three equal circular microscope fields of view side by side, each with a thick black ring edge and a very light background, same magnification. ONLY sperm cells are visible; do NOT draw any egg cell or any large round cell. Field 1: about thirty tiny sperm cells with normal oval heads and long wavy tails, spread out evenly, each with two tiny motion lines behind the tail. Field 2: about thirty tiny sperm cells, but most of them have very short, bent or missing tails, and there are NO motion lines at all. Field 3: only four tiny sperm cells far apart from each other, all with normal long tails and motion lines. No text, letters or numbers; leave an empty band under the fields.",["1. örnek","2. örnek","3. örnek"]),
 "P41":("Three posters hanging side by side on a plain school corridor wall (only the posters, no people). Each poster shows one horizontal row of five small pictures connected by short arrows from left to right, in the same simple style and colours. Poster 1: an egg cell with one sperm touching it -> a single round cell -> a ball of cells -> a small curled early embryo -> a fetus with arms and legs. Poster 2: an egg cell with one sperm touching it -> a single round cell -> a fetus with arms and legs -> a small curled early embryo -> a newborn baby wrapped in a blanket. Poster 3: a single round cell -> an egg cell with one sperm touching it -> a ball of cells -> a small curled early embryo -> a fetus with arms and legs. No text, letters or numbers on the posters; leave an empty band under the posters.",[]),
 "P43":("Single magnified schematic on white: one oval purple ovary on the left; on its surface a small bulge is bursting and releasing a round egg cell. To the right of the ovary is the open, fringed, funnel-shaped end of the oviduct, with finger-like fringes curving around the ovary and nearly touching it but NOT attached to it; the released egg is moving toward the funnel opening, shown with one short thin arrow. The oviduct continues to the right as a pink tube. No sperm. No text, letters or numbers.",[]),
 "P45":("Single scene, front view, on a plain white table: a student-made play-dough model of the female reproductive organs. A pink pear-shaped uterus (wide end on top) in the centre with a short pink tube below it. Two purple oval ovaries are pressed DIRECTLY onto the left and right upper corners of the uterus and touch it; there are NO tubes, straws or channels anywhere between the ovaries and the uterus. No people, no hands. No text, letters or numbers.",[]),
}

# ---------------------------------------------------------------- TEST
T=[]
def t(**k): T.append(k)

t(tip="model-benzetme",kalip="görselli",z="kolay",g="P01",kurgu="KG12",islev="Öğrenci malzemelerin hangi işaretle gösterildiği bilgisini yalnız görselden alır.",
  k="Okul biyoloji kulübü, dişi üreme sistemini balon, pipet, boncuk ve hortum parçasıyla modelledi. Kulüp sorumlusu her malzemenin yanına farklı bir işaret yerleştirdi.\n\n**Bu modelde sperm ile yumurtanın karşılaştığı yapıyı temsil eden malzeme hangi işaretle gösterilmiştir?**",
  s=["Üçgen",
     "Yıldız",
     "Daire",
     "Kare"],
  cel=[None,
     "Yıldız armut biçimli balonu, yani rahmi gösterir; rahim embriyonun geliştiği yerdir, döllenme yeri değildir.",
     "Daire boncuğu, yani yumurtalığı gösterir; yumurta burada oluşur ama spermle burada karşılaşmaz.",
     "Kare alttaki hortumu, yani doğum kanalını gösterir; spermler buradan geçer ama döllenme burada olmaz."],
  coz="Modelde balonun iki yanından çıkan pipetler, boncukları (yumurtalıklar) balona (rahim) bağlar; bu nedenle pipetler yumurta kanallarını temsil eder ve üçgen pipetin yanındadır. Sperm ile yumurtanın karşılaşması, yani döllenme, yumurta kanalında gerçekleşir. En güçlü çeldirici yıldızdır: balon rahmi temsil eder ve rahim döllenmenin değil, embriyonun gelişiminin gerçekleştiği yerdir.")

t(tip="sıralama-süreç",kalip="görselli",z="orta",g="P71",kurgu="KG17",islev="Öğrenci kutularda yazan yapılar ve numaraları bilgisini yalnız görselden alır.",
  k="Fen öğretmeni Gülay Hanım, bir yapılandırılmış ızgara etkinliği dağıttı. Öğrencilerden, zigotun oluştuğu andan bebeğin doğumuna kadar canlının sırasıyla bulunduğu yapıları kutu numaralarıyla yazmalarını istedi.\n\n**Izgaradaki kutuların doğru sırası hangisidir?**",
  s=["2 - 4 - 8",
     "6 - 2 - 4",
     "4 - 2 - 8",
     "6 - 4 - 8"],
  cel=[None,
     "Yumurtalıktan başlatır; orada yalnız yumurta hücresi vardır, zigot henüz oluşmamıştır.",
     "Zigotun rahimde oluştuğunu sanır; döllenme yumurta kanalında gerçekleşir.",
     "Zigotu yumurtalıkta başlatıp yumurta kanalını atlar; oysa döllenmenin yeri bu kanaldır."],
  coz="Zigot, sperm ile yumurtanın birleştiği yumurta kanalında oluşur (2). Bölünerek rahme ilerler, embriyo ve fetüs olarak rahimde gelişir (4). Doğumda bebek doğum kanalından geçer (8). Yumurtalık yumurtanın üretildiği yerdir; zigot orada bulunmaz.")

t(tip="veri yorumlama",kalip="grafikli",z="orta",g="P72",kurgu="KG2",islev="Öğrenci her gözlemdeki hücre sayısı bilgisini yalnız görselden alır.",
  k="Bir araştırma ekibi, zigotun yumurta kanalında ilerlerken geçirdiği değişimi beş ayrı gözlemle kaydetti. Oluşan yapının çapı bütün gözlemlerde yaklaşık 0,1 mm ölçüldü.\n\n**Grafik ve çap ölçümü birlikte düşünüldüğünde hangi sonuca ulaşılır?**",
  s=["Zigot bölünür; hücreler çoğalırken her bir hücre küçülür.",
     "Zigot büyür; hücreler çoğalırken yapının çapı da artar.",
     "Kanaldaki başka spermler de katıldığı için hücre sayısı artar.",
     "Hücre sayısı artarken her bir hücrenin büyüklüğü aynı kalır."],
  cel=[None,
     "Hücre sayısı artınca yapının da büyüdüğünü sanır; çap her gözlemde 0,1 mm'dir.",
     "Artışı yeni spermlerin eklenmesine bağlar; yumurtayı tek sperm döller, sayı 1, 2, 4, 8, 16 diye bölünmeyle artar.",
     "Aynı büyüklükteki 16 hücre 0,1 mm'lik yapıya sığmaz; hücrelerin küçüldüğünü gözden kaçırır."],
  coz="Grafikte hücre sayısı 1, 2, 4, 8 ve 16 olmuştur; her gözlemde iki katına çıkması zigotun bölündüğünü gösterir. Yapının çapı değişmediğine göre aynı yere daha çok hücre sığmıştır. Bu da ancak hücrelerin küçülmesiyle olur. Değişen hücre sayısı ve hücre büyüklüğü, değişmeyen yapının çapıdır.")

t(tip="sıralama-süreç",kalip="görselli",z="orta",g="P04",kurgu="KG17",islev="Öğrenci kartlardaki canlının görünüşü bilgisini yalnız görselden alır.",
  k="Bir fen öğretmeni, döllenmeden sonraki gelişim aşamalarını gösteren dört kartı karışık sırayla tahtaya astı.\n\n**Kartlar döllenmeden doğuma doğru sıralanırsa doğru dizilim hangisi olur?**",
  s=["L - N - K - M",
     "N - L - K - M",
     "L - K - N - M",
     "K - L - N - M"],
  cel=[None,
     "N'deki hücre topu, tek hücreli zigotun (L) bölünmesiyle oluşur; zigottan önce gelemez.",
     "K'deki kıvrık embriyo, hücre topundan (N) sonra oluşur; hücre bölünmeleri embriyodan önce gelir.",
     "K, kol ve bacak taslakları olan embriyodur; tek hücreli zigottan (L) önce olamaz."],
  coz="L kartındaki tek hücre, döllenmeyle oluşan zigottur. Zigot bölünerek N'deki hücre topunu oluşturur; bu yapı rahimde gelişerek K'deki kıvrık embriyoya, embriyo da yüzü, el ve ayakları belirgin M'deki fetüse dönüşür. En güçlü çeldirici 'L - K - N - M'dir; hücre topu, organ taslaklarının görüldüğü embriyodan önce oluşur.")

t(tip="varsayım",kalip="görselli",z="zor",g="P05",kurgu="KG5",islev="Öğrenci hangi kanalın tıkalı olduğu bilgisini yalnız görselden alır.",
  k="Aile sağlığı merkezinde bir hemşire, yumurta kanallarındaki tıkanıklıkların etkisini üç şemayla anlatıyor. Şemalardaki koyu gri bölgeler kanalın tamamen tıkandığı yerleri gösteriyor; yumurtalıklar ve rahim üç durumda da sağlıklıdır.\n\n**Hangi durumlarda sperm ile yumurtanın yumurta kanalında karşılaşması mümkün olabilir?**",
  s=["1 ve 2",
     "Yalnız 1",
     "Yalnız 3",
     "1, 2 ve 3"],
  cel=[None,
     "2. durumda yalnız bir kanal tıkalıdır; öbür taraftaki yumurtalıktan ayrılan yumurta açık kanalda spermle karşılaşabilir.",
     "3. durumda iki kanal da tıkalıdır; spermler yumurtaya ulaşamaz.",
     "3. durumda iki kanal da tıkalı olduğundan karşılaşma mümkün değildir."],
  coz="Döllenme için spermin rahimden yumurta kanalına ilerleyip yumurtayla karşılaşması gerekir. 1. durumda iki kanal da açıktır; 2. durumda yalnız bir kanal tıkalıdır ve açık taraftaki yumurtalıktan ayrılan yumurta o kanalda spermle karşılaşabilir. 3. durumda iki kanalda da tıkanıklık olduğundan karşılaşma olmaz. 'Yalnız 1' çeldiricisi, tek kanal tıkanınca döllenmenin tamamen imkânsız olduğu yanılgısına dayanır.")

t(tip="hata bulma",kalip="görselli",z="kolay",g="P06",kurgu="KG4",islev="Öğrenci yapıların şemadaki sırası bilgisini yalnız görselden alır.",
  k="Arda, spermin üretildiği yerden vücut dışına kadar izlediği yolu bir akış şemasıyla defterine çizdi.\n\n**Arda'nın şemasındaki hata için aşağıdakilerden hangisi söylenebilir?**",
  s=["Sperm kanalı ile üretranın yerleri karıştırılmıştır.",
     "Spermin üretildiği organ yanlış yazılmıştır.",
     "Şemaya yumurta kanalı eklenmesi gerekir.",
     "Okların yönü baştan sona ters çizilmiştir."],
  cel=[None,
     "Şemada yol testisten başlatılmıştır; sperm gerçekten testiste üretilir.",
     "Yumurta kanalı dişi üreme sistemine aittir; spermin erkek vücudundaki yolunda yer almaz.",
     "Oklar testisten vücut dışına doğrudur; sorun yalnız iki kutunun sırasındadır."],
  coz="Sperm testiste üretilir, sperm kanalıyla taşınır ve en son üretra yoluyla vücut dışına çıkar. Arda'nın şemasında testisten sonra üretra, ondan sonra sperm kanalı gelmektedir; yani bu iki yapının yeri karışmıştır. Testis doğru yerde olduğu için 'üretildiği organ yanlış' seçeneği hatalıdır.")

t(tip="D-Y değerlendirme",kalip="görselli",z="zor",g="P07",kurgu="KG14",islev="Öğrenci ifadeler ve çıkış numaraları bilgisini yalnız görselden alır.",
  k="Fen öğretmeni bir tanılayıcı dallanmış ağaç etkinliği hazırladı. Öğrenci ilk ifadeden başlıyor; ifadeyi doğru bulursa D, yanlış bulursa Y okunu izleyerek bir çıkışa ulaşıyor.\n\n**Tüm ifadeleri doğru değerlendiren bir öğrenci hangi çıkışa ulaşır?**",
  s=["5",
     "4",
     "6",
     "8"],
  cel=[None,
     "Döllenmenin rahimde olduğunu düşünen öğrenci ilk ifadeye D der; ardından iki ifadeye Y diyerek 4. çıkışa ulaşır.",
     "Embriyo döneminin fetüsten önce geldiğini bilmeyen öğrenci son ifadeye Y der ve 6. çıkışa ulaşır.",
     "Yumurtanın yumurtalıkta üretildiğini bilmeyen öğrenci ikinci ifadeye Y der; bu yol 8. çıkışa çıkar."],
  coz="'Döllenme rahimde gerçekleşir.' ifadesi yanlıştır (döllenme yumurta kanalında olur); Y okuyla 'Yumurta, yumurtalıkta üretilir.' ifadesine geçilir. Bu ifade doğrudur; D okuyla 'Embriyo dönemi, fetüs döneminden önce gelir.' ifadesine ulaşılır, o da doğru olduğundan D okuyla 5. çıkışa varılır. 6. çıkış en güçlü çeldiricidir; embriyo ile fetüs dönemlerinin sırasını karıştıran öğrenci son ifadede Y'yi seçer.")

t(tip="karşılaştırma",kalip="görselli",z="orta",g="P08",kurgu="KG7",islev="Öğrenci aynı renge boyanan yapılar bilgisini yalnız görselden alır.",
  k="Ders kitabındaki bir sayfada erkek ve dişi üreme sistemleri yan yana çizilmiş, görevi benzeyen yapılar aynı renge boyanmıştır.\n\n**Açık yeşil ve koyu mavi boyanan yapıların ortak görevleri hangi seçenekte doğru verilmiştir?**",
  s=["Açık yeşil: üreme hücresi üretmek; koyu mavi: üreme hücresini taşımak",
     "Açık yeşil: üreme hücresini taşımak; koyu mavi: üreme hücresi üretmek",
     "Açık yeşil: embriyoyu barındırmak; koyu mavi: döllenmeyi sağlamak",
     "Açık yeşil: döllenmeyi sağlamak; koyu mavi: embriyoyu barındırmak"],
  cel=[None,
     "Görevler ters eşleştirilmiştir; açık yeşil testis ve yumurtalık üretir, koyu mavi kanallar taşır.",
     "Embriyoyu barındıran yapı rahimdir ve gri boyanmıştır; testis embriyo barındırmaz.",
     "Döllenme testiste ya da yumurtalıkta değil, yumurta kanalında olur; sperm kanalında ise döllenme olmaz."],
  coz="Görselde açık yeşil boyanan yapılar testisler ve yumurtalıklardır; ikisi de üreme hücresi (sperm ve yumurta) üretir. Koyu mavi yapılar sperm kanalları ve yumurta kanallarıdır; ikisi de üreme hücresini taşır. Ters eşleştirme yapan seçenek en güçlü çeldiricidir; kanalların hücre üretmediği, yalnız taşıdığı unutulmamalıdır.")

t(tip="karşılaştırma",kalip="görselli",z="kolay",g="P09",kurgu="KG3",islev="Öğrenci iki hücrenin özellikleri bilgisini yalnız görselden alır.",
  k="Zeynep, bilgi kartlarından sperm ve yumurta hücresinin özelliklerini bir tabloya aktardı. Şimdi bu iki hücreden hangisinin ötekine doğru yüzdüğünü ve bunu hangi satırdan anlayacağını düşünüyor.\n\n**Zeynep'in tablodan bulacağı hücre ve satır hangisidir?**",
  s=["Sperm - Hareket satırı",
     "Yumurta - Hareket satırı",
     "Sperm - Büyüklük satırı",
     "Yumurta - Bırakılan sayı satırı"],
  cel=[None,
     "Doğru satıra bakar ama hücreleri karıştırır; tabloda yumurtanın kendi kendine hareket etmediği yazılıdır.",
     "Doğru hücreyi seçer ama küçük olmayı yüzebilmenin kanıtı sayar; küçüklük tek başına hareket ettiğini göstermez.",
     "Sayının az olmasını yüzmeyle ilişkilendirir; bu satır hareketle ilgili bilgi vermez."],
  coz="Hareket satırında spermin kuyruğunu çırparak yüzdüğü, yumurtanın ise kendi kendine hareket etmediği yazılıdır. Bu yüzden yumurtaya doğru ilerleyen hücre spermdir. Büyüklük ve sayı satırları doğru bilgiler verir, ancak hangi hücrenin yüzdüğünü göstermez.")

t(tip="gözlem yorumlama",kalip="görselli",z="orta",g="P10",kurgu="KG15",islev="Öğrenci işaretlerin gösterdiği yapılar bilgisini yalnız görselden alır.",
  k="Gebe kadınlar için hazırlanan bir bilgilendirme kitapçığında rahim kesiti çizilmiştir. Kitapçıkta şöyle yazar: \"Rahim duvarına yapışık, damarca zengin yapıya plasenta denir. Annenin kanındaki besin ve oksijen burada bebeğe geçer. Göbek bağı bu maddeleri plasentadan bebeğin karnına taşır.\"\n\n**Kesitte plasenta ve göbek bağı sırasıyla hangi işaretlerle gösterilmiştir?**",
  s=["Yıldız - Üçgen",
     "Üçgen - Yıldız",
     "Daire - Üçgen",
     "Kare - Yıldız"],
  cel=[None,
     "Sıra ters verilmiştir; alışverişin yapıldığı yer plasenta (yıldız), iletim yolu göbek bağıdır (üçgen).",
     "Daire bebeğin çevresindeki sıvıyı gösterir; damarca zengin ve rahim duvarına yapışık olan yapı bu değildir.",
     "Kare rahmin kaslı duvarını gösterir; plasenta bu duvara yapışık olan ayrı bir yapıdır."],
  coz="Görselde yıldız, rahim duvarına yapışık disk biçimli plasentayı gösterir; anne ile bebek arasındaki besin, oksijen ve atık alışverişi burada olur. Üçgen, bebeğin karnından plasentaya uzanan göbek bağını gösterir; maddeler bebeğe bu bağ ile ulaşır. 'Üçgen - Yıldız' seçeneği aynı yapıları ters sırayla verdiği için en güçlü çeldiricidir.")

t(tip="görüş değerlendirme",kalip="bağlam",z="orta",kurgu="KG18",
  k="Doğum haberi alan bir ailede çocuklar, bebeğin anne karnındaki yolculuğunu konuşuyor.\nDefne: Zigot, embriyo ve fetüs üç ayrı canlıdır; biri ölünce öteki oluşur.\nYusuf: Zigot, embriyo ve fetüs aynı canlının ardışık gelişim dönemleridir.\nEcrin: Zigot, sperm gerekmeden büyüyen bir yumurta hücresidir.\nMira: Embriyo doğduktan sonra fetüs adını alır.\n\n**Hangi çocuğun söylediği bilimsel olarak doğrudur?**",
  s=["Yusuf",
     "Defne",
     "Ecrin",
     "Mira"],
  cel=[None,
     "Dönem adlarını ayrı canlı adı sanır; zigot ölmez, bölünerek embriyoya dönüşür.",
     "Döllenmeyi atlar; zigot, sperm ile yumurtanın birleşmesiyle oluşur.",
     "Fetüs dönemini doğumdan sonraya koyar; doğan canlıya bebek denir."],
  coz="Sperm ile yumurta birleşince zigot oluşur. Zigot bölünüp gelişerek embriyo, embriyo da gelişerek fetüs olur; değişen canlı değil, canlının gelişim dönemidir. Fetüs dönemi doğumla biter ve canlı bebek adını alır.")

t(tip="neden-sonuç",kalip="görselli",z="zor",g="P11",kurgu="KG17",islev="Öğrenci tüy benzeri yapıların yönü ve yumurtanın taşınma yönü bilgisini yalnız görselden alır.",
  k="Yumurta kanalının iç yüzeyini büyütülmüş olarak gösteren bir şemada, kanal duvarındaki küçük tüy benzeri yapılar ve kanal içindeki akış oklarla verilmiştir.\n\n**Bir hastalık nedeniyle bu tüy benzeri yapılar hareket edemezse aşağıdakilerden hangisi beklenir?**",
  s=["Yumurtanın rahme doğru taşınması yavaşlar ya da durur.",
     "Yumurtalık yeni yumurta üretmeyi bırakır.",
     "Rahmin iç çeperi incelerek yok olur.",
     "Spermler yumurta kanalında üretilmeye başlar."],
  cel=[None,
     "Yumurtalık ayrı bir organdır; kanaldaki yapıların durması yumurta oluşumunu engellemez.",
     "Rahim ayrı bir organdır; kanal duvarındaki yapıların durması rahmin çeperini yok etmez.",
     "Sperm testiste üretilir; yumurta kanalında hiçbir koşulda sperm üretilmez."],
  coz="Şemada tüy benzeri yapıların hepsi rahim tarafına doğru eğilmiş, oklar da yumurtayı rahme doğru göstermektedir; demek ki bu yapılar yumurtayı yumurtalık tarafından rahme doğru iter. Hareket edemezlerse yumurtanın ya da döllenmiş hücrenin rahme taşınması yavaşlar veya durur. 'Yumurtalık yumurta üretmeyi bırakır' çeldiricisi yanlıştır; yumurta üretimi kanalda değil yumurtalıkta gerçekleşir.")

t(tip="veri yorumlama",kalip="grafikli",z="zor",g="P73",kurgu="KG1",islev="Öğrenci baş boyu ve tüm boy değerleri bilgisini yalnız görselden alır.",
  k="Bebeklerin baş oranını inceleyen bir ressam, üç gelişim dönemi için baş boyunu ve tüm boyu araştırıp grafiğe aktardı. Çizimlerinde başı doğru büyüklükte göstermek istiyor.\n\n**Grafikteki değerler ressama hangi bilgiyi verir?**",
  s=["Baş büyür, ancak başın tüm boy içindeki payı azalır.",
     "Baş küçülür, bu yüzden tüm boy içindeki payı da azalır.",
     "Baş büyür, tüm boy içindeki payı da giderek artar.",
     "Baş ve tüm boy aynı oranda uzadığı için pay değişmez."],
  cel=[None,
     "Payın azalmasını başın küçülmesi sanır; baş 1 cm'den 8 cm'ye, sonra 12,5 cm'ye uzamıştır.",
     "Yalnız başın uzadığına bakar; tüm boy daha hızlı uzadığından pay yarıdan dörtte bire inmiştir.",
     "İki değerin de artmasını aynı oranda artma sanır; pay önce 1/2, sonra yaklaşık 1/3 ve 1/4'tür."],
  coz="Baş boyu 1 cm, 8 cm ve 12,5 cm olmuştur; yani baş sürekli büyümüştür. Payı bulmak için baş boyu tüm boya bölünür: 1 ÷ 2 yarım, 8 ÷ 25 yaklaşık üçte bir, 12,5 ÷ 50 dörtte birdir. Gövde ve bacaklar daha hızlı uzadığı için başın payı azalır.")

t(tip="öncüllü çıkarım",kalip="öncüllü",z="kolay",kurgu="KG9",
  k="Bilgilendirme afişi hazırlayan Kerem, afişe yazmak için şu ifadeleri seçti:\nI. Döllenme sonucu oluşan ilk hücre zigottur.\nII. Embriyo, doğuma kadar yumurta kanalında gelişir.\nIII. Sperm hücreleri testislerde üretilir.\n\n**Kerem'in seçtiği ifadelerden hangileri bilimsel olarak doğrudur?**",
  s=["Yalnız I",
     "I ve II",
     "I ve III",
     "II ve III"],
  sira=True,
  dogru="I ve III",
  cel=["III. ifade de doğrudur; sperm testislerde üretilir.",
     "II. ifade yanlıştır; embriyo yumurta kanalında değil rahimde gelişir.",
     None,
     "I. ifade doğrudur; II. ifade ise yanlıştır, embriyo rahimde gelişir."],
  coz="Sperm ile yumurtanın birleşmesiyle oluşan ilk hücreye zigot denir (I doğru). Sperm hücreleri testislerde üretilir (III doğru). Embriyo ise yumurta kanalında değil, rahim iç çeperine tutunarak rahimde gelişir; II yanlıştır. 'I ve II' çeldiricisi, döllenmenin yeri ile gelişmenin yerini karıştıran öğrenciyi yakalar.")

t(tip="hata bulma",kalip="görselli",z="kolay",g="P13",kurgu="KG4",islev="Öğrenci üç çizimdeki hücrelerin biçimi, büyüklüğü ve sayısı bilgisini yalnız görselden alır.",
  k="Fen dersinde üç öğrenciden, mikroskop görüntülerinden yararlanarak yumurta ve sperm hücrelerini birlikte çizmeleri istendi. Öğrencilerin çizimleri görseldedir.\n\n**Hücreleri biçim, büyüklük ve sayı bakımından doğru çizen öğrenciler hangileridir?**",
  s=["Yalnız Kaan",
     "Yalnız Elif",
     "Elif ve Kaan",
     "Kaan ve Duru"],
  cel=[None,
     "Elif yumurta hücresini de kuyruklu çizmiştir; yumurta kuyruksuzdur ve kendiliğinden hareket etmez.",
     "Elif'in çiziminde büyüklükler doğru olsa da büyük hücre (yumurta) kuyrukludur; bu hatalıdır.",
     "Duru kuyruklu hücreyi (sperm) büyük, yuvarlak hücreyi (yumurta) küçük çizmiştir; büyüklükler terstir."],
  coz="Yumurta büyük, yuvarlak ve kuyruksuzdur; spermler ise çok küçük, baş ve kuyruk kısmı olan, sayıca çok hücrelerdir. Kaan'ın çiziminde büyük kuyruksuz bir hücrenin çevresinde çok sayıda küçük kuyruklu hücre vardır; bu doğrudur. Elif yumurtayı kuyruklu çizmiş, Duru ise büyüklükleri ters çizmiştir. 'Elif ve Kaan' çeldiricisi, Elif'in çiziminde yalnız büyüklüklere bakıp kuyruk hatasını gözden kaçıran öğrenciyi yakalar.")

t(tip="hata bulma",kalip="görselli",z="orta",g="P14",kurgu="KG4",islev="Öğrenci ifadelerin yazıldığı bölümler bilgisini yalnız görselden alır.",
  k="Nehir, erkek ve dişi üreme sistemlerini karşılaştırmak için bir Venn şeması hazırladı.\n\n**Şemada yanlış bölüme yazılmış olan ifade hangisidir?**",
  s=["Rahim",
     "Yardımcı bezler",
     "Üreme hücresi üretir",
     "Yumurta kanalı"],
  cel=[None,
     "Yardımcı bezler spermlere sıvı katan, yalnız erkekte bulunan yapılardır; doğru bölümdedir.",
     "Testis sperm, yumurtalık yumurta ürettiği için bu özellik iki sistemde ortaktır; doğru bölümdedir.",
     "Yumurta kanalı yalnız dişi üreme sisteminde bulunur; doğru bölümdedir."],
  coz="Venn şemasının kesişim bölümüne her iki sistemde de bulunan özellikler yazılmalıdır. Rahim yalnız dişi üreme sisteminde bulunur ve embriyonun geliştiği organdır; bu yüzden kesişimde değil, yalnız dişi bölümünde olmalıdır. 'Üreme hücresi üretir' ifadesi kesişimde doğru yerdedir, çünkü hem testis hem yumurtalık üreme hücresi üretir.")

t(tip="veri yorumlama",kalip="görselli",z="zor",g="P15",kurgu="KG3",islev="Öğrenci bölgelere ulaşan sperm sayıları bilgisini yalnız görselden alır.",
  k="Bir üniversite hastanesinin hazırladığı eğitim videosunda, bir kez bırakılan spermlerden dişi üreme sisteminin bölümlerine ulaşanların yaklaşık sayıları tabloyla verilmiştir.\n\n**Tablodaki sayılardan hangi çıkarım yapılabilir?**",
  s=["Spermlerin çok azı yumurtanın bulunduğu bölgeye ulaşır; çok sayıda sperm bırakılması bu kaybı karşılar.",
     "Rahme geçen spermlerin hepsi yumurta kanallarına kadar ilerleyebilir.",
     "Yumurtanın yanına ulaşan spermlerin hepsi yumurtayı birlikte döller.",
     "Spermlerin sayısı yumurta kanalından rahme doğru ilerledikçe artar."],
  cel=[None,
     "Tabloda rahme yaklaşık 1 000 000 sperm geçerken yumurta kanallarına yaklaşık 10 000 sperm ulaşmaktadır.",
     "Tabloya göre yumurtanın yanına yaklaşık 200 sperm ulaşır, ancak yumurtayı yalnız 1 sperm döller.",
     "Spermler doğum kanalından rahme, oradan yumurta kanalına ilerler; tabloda bu yönde sayı hep azalmaktadır."],
  coz="Tabloda doğum kanalına yaklaşık 200 milyon sperm bırakılırken yumurtanın yanına yalnız yaklaşık 200 sperm ulaşmakta, yumurtayı ise tek sperm döllemektedir. Spermlerin büyük çoğunluğu yolda kaybolduğu için çok sayıda sperm bırakılması döllenme olasılığını artırır. 'Yumurtanın yanına ulaşanların hepsi döller' çeldiricisi, tablonun son satırındaki 1 değerini gözden kaçıran öğrenciyi yakalar.")

t(tip="sıralama-süreç",kalip="bağlam",z="kolay",kurgu="KG6",
  k="Bir belgeselin son bölümü, bebeğin doğumundan başlayıp geriye doğru oynatılıyor. İzleyici her sahnede canlının bir önceki dönemini görüyor.\n\n**Embriyo sahnesinden hemen sonra ekranda ne görülür?**",
  s=["Zigot",
     "Fetüs",
     "Bebek",
     "Yumurtalık"],
  cel=[None,
     "Filmi ileri doğru oynatır; embriyodan sonra fetüs gelişir, geriye sarılan filmde ise fetüs daha önce görülür.",
     "Filmin ilk sahnesini söyler; geriye doğru bebekten sonra fetüs, ondan sonra embriyo gelir.",
     "Bir gelişim dönemi yerine organ adı seçer; yumurtalıkta embriyodan önceki dönem değil, yumurta hücresi bulunur."],
  coz="Gelişim zigot, embriyo, fetüs, bebek sırasıyla ilerler. Film geriye oynatıldığında sıra bebek, fetüs, embriyo, zigot olur. Bu yüzden embriyodan hemen sonra tek hücreli zigot görülür; ondan sonra da birbirinden ayrı sperm ile yumurta görülebilir.")

t(tip="neden-sonuç",kalip="görselli",z="zor",g="P16",kurgu="KG5",islev="Öğrenci düğümün hangi hortumda ve nerede olduğu bilgisini yalnız görselden alır.",
  k="Burak, erkek üreme sistemi modelinde toplarla testisleri, ince hortumlarla sperm kanallarını, sünger küplerle yardımcı bezleri, ortadaki kalın hortumla üretrayı gösterdi. Ardından modelde düğüm atarak bir durumu canlandırdı.\n\n**Burak'ın modelde canlandırdığı durumla ilgili aşağıdakilerden hangisi doğrudur?**",
  s=["Düğümlü taraftaki testisin spermleri üretraya ulaşamaz, diğer testisinkiler ulaşabilir.",
     "İki testiste de sperm üretimi durur ve üretraya hiç sperm ulaşmaz.",
     "Düğümlü taraftaki sünger küpün salgısı üretraya ulaşamaz.",
     "Üretra tıkandığı için idrar ve sperm dışarı çıkamaz."],
  cel=[None,
     "Düğüm yalnız bir ince hortumdadır ve üretimi değil taşımayı engeller; diğer taraf çalışmaya devam eder.",
     "Düğüm top ile sünger küp arasındadır; sünger küpün salgısı düğümün ilerisinde kanala katıldığı için üretraya ulaşabilir.",
     "Düğüm ortadaki kalın hortumda (üretra) değil, ince hortumlardan birindedir."],
  coz="Görselde düğüm, sol taraftaki ince hortumda, top ile sünger küp arasında atılmıştır; yani yalnız bir sperm kanalı tıkanmıştır. Bu taraftaki testiste üretilen spermler kanalda ilerleyemez, ancak öbür testisin spermleri açık kanalla üretraya ulaşır. 'İki testiste de üretim durur' çeldiricisi, kanalın tıkanmasının üretimi değil taşımayı engellediğini gözden kaçıran öğrenciyi yakalar.")

t(tip="model-benzetme",kalip="görselli",z="orta",g="P17",kurgu="KG12",islev="Öğrenci benzetmeler ve gerekçeleri bilgisini yalnız görselden alır.",
  k="Bir model yapımı atölyesinde öğrenciler, dişi üreme sistemindeki yapıları günlük hayattan nesnelere benzetip gerekçeleriyle tabloya yazdılar.\n\n**Tablodaki benzetmelerden hangisi gerekçesiyle birlikte hatalıdır?**",
  s=["Doğum kanalı - Bebek odası",
     "Yumurtalık - Tohum deposu",
     "Yumurta kanalı - Buluşma köprüsü",
     "Rahim - Kuluçka odası"],
  cel=[None,
     "Yumurtalık üreme hücrelerinin bulunup olgunlaştığı yerdir; depo benzetmesi gerekçesiyle uyumludur.",
     "Yumurta kanalı yumurta ile spermin karşılaştığı yoldur; köprü benzetmesi uygundur.",
     "Rahim embriyonun korunup geliştiği yerdir; kuluçka odası benzetmesi uygundur."],
  coz="Bir benzetmenin uygun olması için nesnenin görevi ile yapının görevi örtüşmelidir. Fetüsün aylarca kalıp büyüdüğü yer doğum kanalı değil rahimdir. Doğum kanalı bebeğin doğum sırasında geçtiği yoldur; ona \"kapıya giden koridor\" gibi bir benzetme uyar. Öteki üç satırda gerekçe, yapının gerçek görevini anlatır.")

t(tip="olumsuz kök",kalip="bağlam",z="kolay",kurgu="KG14",
  k="Nil, kavram kartlarını üç kutuya ayırdı. \"Üreme organı\" kutusuna testis ve yumurtalığı, \"üreme hücresi\" kutusuna sperm, yumurta ve zigotu, \"gelişim dönemi\" kutusuna embriyo ve fetüsü koydu.\n\n**Nil'in kartlarından hangisi <u>yanlış</u> kutudadır?**",
  s=["Zigot",
     "Yumurtalık",
     "Sperm",
     "Fetüs"],
  cel=[None,
     "Adı yumurtaya benzediği için onu hücre sanır; yumurtalık, yumurta hücresini üreten organdır.",
     "Spermin testiste üretilmesine bakıp organ sanır; sperm erkek üreme hücresidir.",
     "Fetüsü ayrı bir hücre ya da organ sanır; fetüs, embriyodan sonraki gelişim dönemidir."],
  coz="Üreme hücreleri sperm ve yumurtadır. Zigot bu iki hücrenin birleşmesiyle, yani döllenmeden sonra oluşur; bu yüzden üreme hücresi değil, yeni canlının ilk hücresidir. Testis ve yumurtalık organ, embriyo ve fetüs ise gelişim dönemidir.")

t(tip="sıralama-süreç",kalip="görselli",z="orta",g="P18",kurgu="KG17",islev="Öğrenci üç paneldeki olaylar bilgisini yalnız görselden alır.",
  k="Bir sağlık eğitimi sunumunda, âdet döngüsünde dişi üreme sisteminde görülen üç olay K, L ve M panellerinde çizilmiştir.\n\n**Yumurtanın yumurtalıktan ayrılmasıyla başlayan ve döllenme olmadan tamamlanan bir döngüde paneller hangi sırayla görülür?**",
  s=["M - K - L",
     "K - M - L",
     "K - L - M",
     "M - L - K"],
  cel=[None,
     "K'de çeper en kalın hâldedir ve kanalda döllenmemiş bir yumurta vardır; bu, yumurtanın ayrılmasından (M) sonra görülür.",
     "Döngü, yumurtanın ayrıldığı M paneliyle başlamalıdır.",
     "Çeperin atılması (L), çeperin kalınlaşmasından (K) sonra gelir."],
  coz="M panelinde yumurta yumurtalıktan ayrılmaktadır; bu, sorudaki başlangıç olayıdır. Ardından rahim iç çeperi kan damarlarıyla zenginleşip en kalın hâline ulaşır, döllenmeyen yumurta kanalda kalır (K). Döllenme olmadığı için kalınlaşan çeper parçalanıp kanla birlikte doğum kanalından atılır (L). 'M - L - K' çeldiricisi, çeperin önce kalınlaşıp sonra atıldığını gözden kaçıran öğrenciyi yakalar.")

t(tip="veri yorumlama",kalip="görselli",z="kolay",g="P19",kurgu="KG3",islev="Öğrenci dönemlerin hafta aralıkları bilgisini yalnız görselden alır.",
  k="Bir ultrason merkezinin bekleme salonunda, gebelik sürecini döllenmeden sonraki haftalara göre gösteren bir zaman çizelgesi asılıdır. Bir anne 6., 12. ve 30. haftalarda kontrole gelmiştir.\n\n**Çizelgeye göre bu üç kontrolde rahimde gelişen canlıya verilen adlar sırasıyla hangisidir?**",
  s=["Embriyo - Fetüs - Fetüs",
     "Zigot - Embriyo - Fetüs",
     "Embriyo - Embriyo - Fetüs",
     "Fetüs - Fetüs - Bebek"],
  cel=[None,
     "Zigot, döllenmeyle oluşan ilk hücredir ve yalnız ilk günlerde bulunur; 6. haftada canlı embriyo dönemindedir.",
     "Çizelgede embriyo dönemi 8. haftada sona erer; 12. hafta fetüs dönemindedir.",
     "6. hafta embriyo dönemindedir; 'bebek' adı doğumdan sonra kullanılır."],
  coz="Çizelgede embriyo dönemi ilk haftadan 8. haftanın sonuna kadar, fetüs dönemi ise 8. haftadan doğuma kadar gösterilmiştir. Buna göre 6. haftada canlı embriyo, 12. ve 30. haftalarda fetüstür. 'Embriyo - Embriyo - Fetüs' çeldiricisi, embriyo döneminin üç ay sürdüğünü sanan öğrenciyi yakalar.")

t(tip="karar-tercih",kalip="görselli",z="orta",g="P20",kurgu="KG8",islev="Öğrenci malzemelerin özellikleri bilgisini yalnız görselden alır.",
  k="Rahim modeli yapacak olan Doruk, elindeki malzemeleri bazı özelliklerine göre inceleyip sonuçları tabloya yazdı. Rahmin gebelikte genişleyip doğumdan sonra küçülebildiğini biliyor.\n\n**Doruk'un rahmi temsil etmek için seçmesi gereken en uygun malzeme hangisidir?**",
  s=["Balon",
     "Oyun hamuru topu",
     "Karton kutu",
     "Cam kavanoz"],
  cel=[None,
     "Hamur esner ama içi boş değildir ve bırakınca eski hâline dönmez; embriyoyu barındıracak boşluğu yoktur.",
     "Karton kutunun içi boştur ama esneyip genişleyemez; gebelikte büyüyen rahmi temsil edemez.",
     "Cam kavanozun içi boştur ama boyutu değişmez; rahmin genişleme özelliğini gösteremez."],
  coz="Rahim içi boş, kaslı ve esnek bir organdır; gebelikte bebekle birlikte genişler, doğumdan sonra eski boyutuna yaklaşır. Tabloda bu üç özelliğin hepsine 'Evet' yanıtı alan tek malzeme balondur. Oyun hamuru en güçlü çeldiricidir; esnese de içi boş değildir ve bırakınca eski hâline dönmez.")

t(tip="neden-sonuç",kalip="bağlam",z="kolay",kurgu="KG17",
  k="Aile hekimi, okulda yaptığı sunumda sağlıklı sperm üretimi için testislerin vücut iç sıcaklığından birkaç derece daha serin bir ortamda bulunması gerektiğini söyledi.\n\n**Bu bilgiye göre testislerin vücudun dışında, bir torba içinde yer almasının nedeni hangisidir?**",
  s=["Sperm üretimi için gereken daha düşük sıcaklığın sağlanması",
     "Spermlerin yumurtaya daha hızlı ulaşabilmesi",
     "Testislerde idrar ile spermin karışmasının önlenmesi",
     "Testislerin yardımcı bezlere sıvı gönderebilmesi"],
  cel=[None,
     "Spermlerin yumurtaya ulaşma hızı kendi hareketleriyle ilgilidir; testisin konumuyla ilgili değildir.",
     "İdrar testislerden geçmez; idrar ve sperm yalnız üretrada ortak yolu kullanır.",
     "Yardımcı bezler sıvıyı kendileri üretir; testisler bezlere sıvı göndermez."],
  coz="Hekimin verdiği bilgiye göre sperm üretimi vücut iç sıcaklığından biraz daha düşük bir sıcaklık gerektirir. Testislerin vücut dışındaki bir torbada bulunması bu serin ortamı sağlar. İdrarla ilgili çeldirici yanlıştır; idrar testislere hiç uğramaz, yalnız üretrada spermle aynı yolu kullanır.")

t(tip="gözlem yorumlama",kalip="görselli",z="kolay",g="P21",kurgu="KG3",islev="Öğrenci rahmin büyüklüğündeki değişim bilgisini yalnız görselden alır.",
  k="Gebe kadınlara yönelik bir broşürde, aynı kadında rahmin gebelik öncesindeki ve gebeliğin iki farklı ayındaki büyüklüğü çizilmiştir.\n\n**Görseldeki değişim, rahmin hangi özelliği sayesinde gerçekleşebilir?**",
  s=["Esneyebilen kaslı bir duvara sahip olması",
     "Yumurta hücresi üretebilmesi",
     "Döllenmenin gerçekleştiği yer olması",
     "Spermleri depolayabilmesi"],
  cel=[None,
     "Yumurta hücresi yumurtalıkta üretilir; rahmin büyümesiyle ilgisi yoktur.",
     "Döllenme rahimde değil yumurta kanalında gerçekleşir.",
     "Rahim sperm depolamaz; spermler rahimden geçerek yumurta kanalına ilerler."],
  coz="Görselde rahim gebelik öncesinde küçükken 5. ayda göbek hizasına, 9. ayda kaburgaların altına kadar büyümüştür. Bu büyüme, rahmin esneyebilen kaslı duvarı sayesinde mümkündür; aynı kaslar doğumda kasılarak bebeğin dışarı itilmesini sağlar. 'Döllenmenin gerçekleştiği yer' çeldiricisi, döllenme yeri ile gelişme yerini karıştıran öğrenciyi yakalar.")

t(tip="kavram eşleme",kalip="görselli",z="orta",g="P74",kurgu="KG15",islev="Öğrenci zincirdeki taşların yapı ve görevleri bilgisini yalnız görselden alır.",
  k="Masadaki domino taşlarında her taşın solunda bir yapı, sağında bir görev yazılıdır. Bir taştaki görev, altındaki taşın solunda yazan yapıya ait olmalıdır. Zincirde bir taş eksiktir.\n\n**Kesik çizgili yere hangi taş konursa zincir doğru tamamlanır?**",
  s=["Yumurta kanalı | Embriyonun geliştiği yerdir.",
     "Rahim | Embriyonun geliştiği yerdir.",
     "Yumurta kanalı | Yumurtanın üretildiği yerdir.",
     "Sperm kanalı | Embriyonun geliştiği yerdir."],
  cel=[None,
     "Döllenme yerini rahim sanır; üstteki taş döllenmenin gerçekleştiği yapıyı, yani yumurta kanalını ister.",
     "Sol tarafı doğru seçer; ancak alttaki taşta rahim vardır ve rahim yumurta üretmez.",
     "Kanalları karıştırır; sperm kanalı erkek üreme sistemindedir, döllenme orada gerçekleşmez."],
  coz="Eksik taşın solu, üstündeki taşın görevine uymalıdır: döllenmenin gerçekleştiği yer yumurta kanalıdır. Sağındaki görev ise alttaki taşta yazan rahme ait olmalıdır: embriyonun geliştiği yer. İki koşulu birlikte sağlayan taş bulunmalıdır; yalnız bir yanı uyan taş zinciri tamamlamaz.")

t(tip="öncüllü çıkarım",kalip="öncüllü",z="zor",g="P23",kurgu="KG15",islev="Öğrenci olayların gerçekleştiği yerler bilgisini yalnız görselden alır.",
  k="Doğum öncesi gelişimi anlatan bir animasyonun son karesinde, yumurtanın yolculuğu tek bir şema üzerinde küçük çizimlerle gösterilmiş ve bazı noktalar işaretlenmiştir.\nI. Zigot, rahme ulaşmadan bölünmeye başlar.\nII. Döllenme, yumurta kanalının rahme bağlandığı uçta gerçekleşir.\nIII. Kare ile gösterilen yerde hücre topu rahim iç çeperine tutunmuştur.\n\n**Şemadaki bilgilere göre bu ifadelerden hangileri doğrudur?**",
  s=["Yalnız I",
     "I ve II",
     "I ve III",
     "II ve III"],
  sira=True,
  dogru="I ve III",
  cel=["III. ifade de doğrudur; kare, rahim duvarına gömülmüş hücre topunu gösterir.",
     "Yıldızla gösterilen döllenme noktası kanalın yumurtalığa yakın bölümündedir; II yanlıştır.",
     None,
     "I doğrudur, çünkü üçgenle gösterilen dört hücreli yapı henüz yumurta kanalındadır; II ise yanlıştır."],
  coz="Şemada yıldız, spermin yumurtaya değdiği noktayı gösterir ve bu nokta yumurta kanalının yumurtalığa yakın bölümündedir; bu yüzden II yanlıştır. Üçgenle gösterilen dört hücreli yapı hâlâ yumurta kanalındadır; yani zigot rahme ulaşmadan bölünmeye başlamıştır (I doğru). Kare, rahim iç çeperine gömülü hücre topunu gösterir (III doğru). 'I ve II' çeldiricisi, döllenmenin rahme yakın yerde olduğunu sanan öğrenciyi yakalar.")

t(tip="varsayım",kalip="uzun şıklı",z="zor",kurgu="KG5",
  k="Hastanede ameliyat olan bir kadının yumurtalıklarından biri alınmıştır; kalan yumurtalık, iki yumurta kanalı ve rahim sağlıklıdır.\n\n**Bu kadın için aşağıdaki çıkarımlardan hangisi doğrudur?**",
  s=["Kalan yumurtalık yumurta bırakmaya devam edeceği için döllenme ve gebelik mümkündür.",
     "Yumurta üretimi tamamen duracağı için döllenme ve gebelik artık mümkün değildir.",
     "Rahim, alınan yumurtalığın görevini üstlenerek yumurta üretmeye başlar.",
     "Alınan yumurtalık tarafındaki yumurta kanalı, kendi başına yumurta üretmeye başlar."],
  cel=[None,
     "Bir yumurtalık kaldığı için yumurta üretimi sürer; bir yumurtalığın kaybını iki yumurtalığın kaybı sayar.",
     "Rahim yumurta üretmez; embriyonun geliştiği organdır.",
     "Yumurta kanalı yumurta üretmez; yalnız taşır ve döllenmenin olduğu yerdir."],
  coz="Yumurta üretimi yumurtalıklarda gerçekleşir ve iki yumurtalıktan biri kalmıştır; bu yumurtalık yumurta bırakmaya devam eder. Yumurta kanalları ve rahim sağlıklı olduğundan yumurta spermle karşılaşabilir, oluşan embriyo rahimde gelişebilir. Rahim ve yumurta kanalı yumurta üretmez; bu yüzden alınan yumurtalığın görevini üstlenemezler.")

t(tip="olumsuz kök",kalip="görselli",z="kolay",g="P24",kurgu="KG4",islev="Öğrenci yapılar, sistemler ve görevler bilgisini yalnız görselden alır.",
  k="Melis, fen defterindeki tabloda üreme sistemindeki bazı yapıları, ait oldukları sistem ve görevleriyle eşleştirdi.\n\n**Tablodaki satırlardan hangisinde bir yanlışlık vardır?**",
  s=["Rahim satırı",
     "Testis satırı",
     "Yardımcı bezler satırı",
     "Yumurta kanalı satırı"],
  cel=[None,
     "Testis erkek üreme sistemindedir ve sperm üretir; satır doğrudur.",
     "Yardımcı bezler erkekte bulunur ve spermlere sıvı katar; satır doğrudur.",
     "Yumurta kanalı dişide bulunur ve döllenme burada olur; satır doğrudur."],
  coz="Tabloda rahim için 'Yumurta üretir.' yazılmıştır; oysa yumurta yumurtalıkta üretilir, rahim embriyonun tutunup geliştiği organdır. Diğer satırlardaki sistem ve görev eşleştirmeleri doğrudur. Bu tür sorularda her satırda hem sistem hem görev sütunu ayrı ayrı kontrol edilmelidir.")

t(tip="veri yorumlama",kalip="grafikli",z="zor",g="P25",kurgu="KG1",islev="Öğrenci haftalara göre kütle değerleri bilgisini yalnız görselden alır.",
  k="Bir tıp kitabından alınan verilerle, fetüsün gebelik haftalarına göre ortalama kütlesi çizgi grafiğe dönüştürülmüştür.\n\n**Grafikteki ardışık iki ölçüm arasında kütle artışının en fazla olduğu aralık hangisidir?**",
  s=["32 - 36. haftalar",
     "36 - 40. haftalar",
     "28 - 32. haftalar",
     "12 - 16. haftalar"],
  cel=[None,
     "36-40. haftalarda kütle en büyük değerine ulaşır ama artış 800 g'dır; 32-36. haftalardaki 900 g'lık artıştan azdır.",
     "28-32. haftalarda artış 700 g'dır.",
     "12-16. haftalarda kütle 14 g'dan 100 g'a çıkar; artış yalnız 86 g'dır."],
  coz="Grafikte kütle 32. haftada 1700 g, 36. haftada 2600 g olduğundan bu aralıktaki artış 900 g'dır. 36-40. haftalar arasında kütle 2600 g'dan 3400 g'a çıkar, yani artış 800 g'dır. En güçlü çeldirici 36-40. haftalardır; en büyük değerin bulunduğu aralık ile en büyük artışın olduğu aralık karıştırılmamalıdır.")

t(tip="karar-tercih",kalip="görselli",z="kolay",g="P26",kurgu="KG8",islev="Öğrenci embriyonun afişteki yeri bilgisini yalnız görselden alır.",
  k="Fen öğretmeni, öğrencilerin hazırladığı dört afişten embriyonun gelişmek için yerleştiği organı doğru göstereni sınıf panosuna asacaktır. Afişlerdeki pembe nokta embriyoyu temsil etmektedir.\n\n**Öğretmenin panoya asması gereken afiş hangisidir?**",
  s=["3. afiş",
     "2. afiş",
     "1. afiş",
     "4. afiş"],
  cel=[None,
     "2. afişte embriyo yumurta kanalındadır; kanal döllenmenin olduğu yerdir, embriyonun gelişeceği yer değildir.",
     "1. afişte embriyo yumurtalığın üzerindedir; yumurtalık yumurta üretir, embriyo barındırmaz.",
     "4. afişte embriyo doğum kanalındadır; bu yol doğumda kullanılır."],
  coz="Embriyo, rahim iç çeperine tutunarak gelişir; 3. afişte pembe nokta rahmin üst bölümündeki iç duvara yerleşmiştir. 2. afiş en güçlü çeldiricidir: döllenme yumurta kanalında olur, ancak oluşan yapı bölünerek rahme taşınır ve gelişmesini rahimde sürdürür.")

t(tip="sıralama-süreç",kalip="görselli",z="zor",g="P27",kurgu="KG17",islev="Öğrenci işaretlerin gösterdiği yapılar bilgisini yalnız görselden alır.",
  k="Erkek üreme sistemini gösteren ders kitabı şemasında dört yapı işaretlerle belirtilmiştir.\n\n**Yıldızla gösterilen yapıda üretilen hücrelerin vücut dışına kadar izlediği yol ve bu hücrelere sıvı katan yapı hangi seçenekte doğru verilmiştir?**",
  s=["Yıldız → Üçgen → Kare; sıvıyı daire ile gösterilen yapı katar.",
     "Yıldız → Kare → Üçgen; sıvıyı daire ile gösterilen yapı katar.",
     "Yıldız → Üçgen → Kare; sıvıyı yıldız ile gösterilen yapı katar.",
     "Daire → Üçgen → Kare; sıvıyı yıldız ile gösterilen yapı katar."],
  cel=[None,
     "Kare ile gösterilen üretra yolun son bölümüdür; hücreler önce üçgenle gösterilen sperm kanalından geçer.",
     "Yıldızla gösterilen testis sperm üretir; spermlere sıvı katan yapılar yardımcı bezlerdir (daire).",
     "Daire ile gösterilen yardımcı bez sperm üretmez; üretim yıldızla gösterilen testiste başlar."],
  coz="Yıldız testisi gösterir; spermler burada üretilir. Spermler üçgenle gösterilen sperm kanalıyla taşınır ve kare ile gösterilen üretradan vücut dışına çıkar. Yol boyunca daire ile gösterilen yardımcı bezler spermlere besleyici ve hareketi kolaylaştırıcı sıvı katar. 'Yıldız → Kare → Üçgen' çeldiricisi, sperm kanalı ile üretranın sırasını karıştıran öğrenciyi yakalar.")

t(tip="gözlem yorumlama",kalip="görselli",z="orta",g="P28",kurgu="KG3",islev="Öğrenci çubuğun dokunduğu yapı bilgisini yalnız görselden alır.",
  k="Sağlık ocağında staj gözlemi yapan Hira'ya hekim, masadaki modelin bir bölümünü çubukla gösterip bu yapının görevini sordu.\n\n**Hira'nın vermesi gereken doğru cevap hangisidir?**",
  s=["Yumurtanın rahme taşındığı ve döllenmenin gerçekleştiği yoldur.",
     "Yumurta hücresinin üretildiği ve olgunlaştığı organdır.",
     "Embriyonun tutunup doğuma kadar geliştiği organdır.",
     "Doğum sırasında bebeğin dışarı çıktığı yoldur."],
  cel=[None,
     "Bu görev yumurtalığa aittir; çubuk oval yumurtalığa değil, kıvrımlı kanala dokunmaktadır.",
     "Bu görev rahme aittir; çubuk ortadaki armut biçimli yapıyı göstermemektedir.",
     "Bu görev doğum kanalına aittir; çubuk alttaki kısa kanalı göstermemektedir."],
  coz="Görselde hekimin çubuğu, rahmin yanından yumurtalığa doğru kıvrılan kanalın ortasına dokunmaktadır; bu yapı yumurta kanalıdır. Yumurta kanalı yumurtayı rahme taşır ve döllenme genellikle burada gerçekleşir. En güçlü çeldirici yumurtalıktır; kanal ile yumurtalık birbirine yakın olduğundan çubuğun ucuna dikkatle bakılmalıdır.")

t(tip="karşılaştırma",kalip="görselli",z="orta",g="P29",kurgu="KG18",islev="Öğrenci çeperin kalınlığı ve damar durumu bilgisini yalnız görselden alır.",
  k="Biyoloji kulübü, mikroskop görüntülerinden yararlanılarak çizilmiş iki rahim duvarı kesitini inceliyor. Kesitler aynı ölçekte çizilmiştir.\n\n**Embriyonun tutunup beslenmesine hangi kesit daha uygundur ve bunun gerekçesi nedir?**",
  s=["2. kesit; iç çeper kalın ve kan damarlarınca zengindir.",
     "1. kesit; iç çeper ince olduğundan embriyo kolayca yerleşir.",
     "2. kesit; kalın çeper yumurta hücresi üretir.",
     "1. kesit; damar az olduğundan embriyo daha iyi korunur."],
  cel=[None,
     "İnce ve damarsız çeper embriyoyu besleyemez; tutunma için kalın ve damarlı çeper gerekir.",
     "Rahim çeperi yumurta üretmez; yumurta yumurtalıkta üretilir.",
     "Embriyo besin ve oksijeni kan yoluyla alır; damarın az olması bir üstünlük değildir."],
  coz="2. kesitte iç çeper 1. kesitten yaklaşık dört kat kalındır ve çok sayıda kan damarı içerir. Embriyo rahim iç çeperine tutunarak buradan beslenir; bu yüzden kalın ve damarca zengin çeper daha uygundur. '1. kesit; ince olduğu için kolay yerleşir' çeldiricisi, çeperin kalınlaşma amacını bilmeyen öğrenciyi yakalar.")

t(tip="sıralama-süreç",kalip="görselli",z="kolay",g="P30",kurgu="KG17",islev="Öğrenci okların numaraları ve bağladığı dönemler bilgisini yalnız görselden alır.",
  k="Ömer, insan yaşam döngüsünü bir afişte çizdi ve aşamalar arasındaki geçişleri numaralı oklarla gösterdi.\n\n**Numaralı geçişlerden hangisi iki üreme hücresinin birleşmesiyle gerçekleşir?**",
  s=["4",
     "5",
     "7",
     "3"],
  cel=[None,
     "5 numaralı geçişte zigot bölünerek embriyoyu oluşturur; bu bir bölünmedir, birleşme değildir.",
     "7 numaralı geçiş, fetüsün doğumla bebek olmasıdır.",
     "3 numaralı geçiş ergenlikten yetişkinliğe büyümedir; birleşme içermez."],
  coz="Yetişkin bireylerin ürettiği sperm ve yumurta birleşince (döllenme) zigot oluşur; afişte yetişkinden zigota giden geçiş 4 numaralı oktur. 5 numaralı geçişte zigot bölünerek embriyoya dönüşür; bu bir bölünmedir. 7 numaralı geçiş ise fetüsün doğumla bebek olmasıdır.")

t(tip="neden-sonuç",kalip="görselli",z="orta",g="P31",kurgu="KG3",islev="Öğrenci kuvvetin yönü ve rahmin durumu bilgisini yalnız görselden alır.",
  k="Ebelik öğrencilerine izletilen videodan iki kare alınmıştır. İkinci karede rahmin çıkışı genişlemiştir, oklar uygulanan kuvvetin yönünü gösterir.\n\n**Karelere göre bebeğin doğum kanalına ilerlemesini hangi olay sağlar?**",
  s=["Rahmin kaslı duvarının kasılıp bebeği itmesi",
     "Yumurta kanalının kasılıp bebeği itmesi",
     "Doğum kanalının bebeği kendine çekmesi",
     "Göbek bağının gerilip bebeği itmesi"],
  cel=[None,
     "Kuvveti veren yapıyı karıştırır; oklar yumurta kanalının değil, rahim duvarının çevresindedir.",
     "Bebeğin geçtiği yol ile kuvveti sağlayan organı karıştırır; doğum kanalı genişler ama çekmez.",
     "Göbek bağı madde taşır; karelerde bebeğe kuvvet uygulayan bir yapı olarak görünmez."],
  coz="2. karede oklar dışarıdan rahim duvarına ve bebeğe doğrudur; duvar kalınlaşmış ve sıkışmıştır. Bu, rahmin kaslı duvarının kasıldığını gösterir. Kasılmalar bebeği aşağıya, genişleyen çıkışa ve doğum kanalına doğru iter. Doğum kanalı itici kuvveti sağlayan organ değil, geçiş yoludur.")

t(tip="D-Y değerlendirme",kalip="görselli",z="zor",g="P32",kurgu="KG18",islev="Öğrenci ifadeler ve Emir'in cevapları bilgisini yalnız görselden alır.",
  k="Emir'in doğru-yanlış etkinliğine verdiği cevaplar tabloda gösterilmiştir. Etkinlikte her doğru cevap 4 puandır; yanlış cevap puan götürmez.\n\n**Emir bu etkinlikten kaç puan alır?**",
  s=["12",
     "8",
     "16",
     "20"],
  cel=[None,
     "Yalnız 1. ve 3. cevaplar doğru sayılmış; 4. ifadeye verilen 'Y' cevabının da doğru olduğu gözden kaçmıştır.",
     "5. ifadeye verilen 'Y' doğru sanılmıştır; oysa yumurta kanalı yumurtayı rahme taşır, ifade doğrudur.",
     "Tüm cevaplar doğru kabul edilmiştir; 2. ve 5. ifadelerde hata vardır."],
  coz="Tablodaki ifadelerin doğru cevapları: 1 D, 2 Y (döllenme yumurta kanalında olur), 3 D, 4 Y (fetüs embriyodan sonra gelir), 5 D. Emir 1, 3 ve 4. ifadeleri doğru, 2. ve 5. ifadeleri yanlış cevaplamıştır. Üç doğru cevap 3 × 4 = 12 puan eder. '16' çeldiricisi, 5. ifadenin doğru olduğunu bilmeyen öğrenciyi yakalar.")

t(tip="hata bulma",kalip="görselli",z="kolay",g="P33",kurgu="KG4",islev="Öğrenci çizgilerin birleştirdiği organ ve görevler bilgisini yalnız görselden alır.",
  k="Ünite sonundaki eşleştirme testinde Selin, sol sütundaki organları sağ sütundaki görevlerle çizgi çekerek birleştirdi.\n\n**Selin'in çizgileri incelendiğinde hangi yargıya varılır?**",
  s=["Yumurta kanalı ile rahmin görevlerini birbirine karıştırmıştır.",
     "Testis ile yumurtalığın görevlerini birbirine karıştırmıştır.",
     "Dört eşleştirmenin tamamını doğru yapmıştır.",
     "Yalnız yumurtalığı yanlış görevle eşleştirmiştir."],
  cel=[None,
     "Selin testisi 'Sperm üretir', yumurtalığı 'Yumurta üretir' ile doğru birleştirmiştir.",
     "Yumurta kanalı 'Embriyonun geliştiği yerdir', rahim 'Döllenmenin gerçekleştiği yerdir' ile birleştirilmiştir; iki eşleştirme yanlıştır.",
     "Yumurtalık doğru eşleştirilmiştir; yanlışlar yumurta kanalı ve rahimdedir."],
  coz="Şemada testis 'Sperm üretir', yumurtalık 'Yumurta üretir' ile doğru birleştirilmiştir. Ancak yumurta kanalı 'Embriyonun geliştiği yerdir', rahim ise 'Döllenmenin gerçekleştiği yerdir' ile birleştirilmiştir; bu iki görev yer değiştirmiştir. Döllenme yumurta kanalında, embriyo gelişimi rahimde gerçekleşir.")

t(tip="öncüllü çıkarım",kalip="öncüllü",z="zor",g="P34",kurgu="KG4",islev="Öğrenci kavramlar arasındaki bağlantılar bilgisini yalnız görselden alır.",
  k="Bir öğrencinin hazırladığı bilgi haritasını inceleyen fen öğretmeni şu değerlendirmeleri not etti:\nI. 'Embriyo' ile 'Fetüs' kutularının yerleri değiştirilmelidir.\nII. Döllenmenin gerçekleştiği yer doğru yazılmıştır.\nIII. Spermin üretildiği organ yanlış yazılmıştır.\n\n**Öğretmenin değerlendirmelerinden hangileri haritaya göre doğrudur?**",
  s=["Yalnız I",
     "I ve II",
     "I ve III",
     "II ve III"],
  sira=True,
  dogru="I ve II",
  cel=["II de doğrudur; haritada döllenme yeri yumurta kanalı olarak yazılmıştır.",
     None,
     "Haritada testisten sperme 'üretir' oku gider; spermin üretildiği organ doğrudur, III yanlıştır.",
     "Haritada zigottan sonra fetüs, ardından embriyo gelmektedir; I doğrudur. III ise yanlıştır."],
  coz="Haritada zigottan sonra 'Fetüs', ondan sonra 'Embriyo' yazılmıştır. Oysa zigot bölünerek önce embriyoyu oluşturur, embriyo gelişerek fetüs olur; I doğrudur. 'Döllenme' kutusunun altında yer olarak yumurta kanalı yazılıdır ve bu doğrudur (II). Testisten sperme 'üretir' oku gittiği için III yanlıştır.")

t(tip="görüş değerlendirme",kalip="bağlam",z="zor",kurgu="KG18",
  k="Söyleşiye katılan iki öğrenci hekime şu görüşleri anlattı:\nEymen: \"Zigot, rahim iç çeperine yapışmış hâlde rahimde oluşur.\"\nNisa: \"Zigot rahme ulaşmadan önce bölünmeye başlar.\"\n\n**Hekim bu görüşleri nasıl değerlendirmelidir?**",
  s=["Yalnız Nisa'nın görüşü doğrudur.",
     "Yalnız Eymen'in görüşü doğrudur.",
     "İki öğrencinin görüşü de doğrudur.",
     "İki öğrencinin görüşü de yanlıştır."],
  cel=[None,
     "Zigotun yumurta kanalında oluştuğunu atlar; rahme ancak bölünerek ilerledikten sonra ulaşılır.",
     "Nisa doğru söyler; ancak Eymen döllenmenin yeri ile gelişmenin yerini karıştırmıştır.",
     "Bölünmenin rahme tutunduktan sonra başladığını sanır; bölünme yumurta kanalında başlar."],
  coz="Sperm ile yumurta yumurta kanalında birleşir, zigot orada oluşur; bu yüzden Eymen'in görüşü yanlıştır. Zigot rahme doğru ilerlerken bölünür ve hücre topuna dönüşür; Nisa'nın görüşü doğrudur. Oluşan hücre topu daha sonra rahim iç çeperine tutunur.")

t(tip="model-benzetme",kalip="uzun şıklı",z="orta",kurgu="KG12",
  k="Biyoloji kulübündeki Tuna, döllenme kavramını küçük sınıflara anlatmak için bir benzetme arıyor.\n\n**Döllenmeyi en doğru temsil eden benzetme aşağıdakilerden hangisidir?**",
  s=["İki farklı renkteki oyun hamurunun yoğrularak tek bir yeni hamur topuna dönüşmesi",
     "Bir trenin yolcuları bir istasyondan diğerine güvenle taşıması",
     "Bir fabrikanın her gün çok sayıda aynı ürünü üretip depolaması",
     "Bir odanın içine yerleşen eşyaya göre genişleyebilmesi"],
  cel=[None,
     "Tren benzetmesi taşıma görevini anlatır; yumurta ve sperm kanallarına uygundur, döllenmeye değil.",
     "Fabrika benzetmesi üretimi anlatır; testis ve yumurtalık için uygundur.",
     "Genişleyen oda benzetmesi rahmi anlatır; döllenmeyi değil."],
  coz="Döllenme, sperm ile yumurtanın birleşerek tek hücreli zigotu oluşturmasıdır; iki farklı parçanın birleşip yeni ve tek bir bütün oluşturması bu olaya en uygun benzetmedir. Tren benzetmesi kanalların taşıma görevine, fabrika testis ile yumurtalığa, genişleyen oda ise rahme uyar. En güçlü çeldirici tren benzetmesidir; yumurta kanalı döllenmenin yeri olsa da bu benzetme yalnız taşımayı anlatır.")

t(tip="olumsuz kök",kalip="bağlam",z="orta",kurgu="KG10",
  k="Lina sınıfta, \"Üreme sistemindeki organların hepsi üreme hücresi üretir.\" dedi. Arkadaşları bu genellemenin yanlış olduğunu göstermek için birer örnek organ söyledi.\n\n**Hangi organ bu genellemeyi çürütmek için <u>kullanılamaz</u>?**",
  s=["Yumurtalık",
     "Rahim",
     "Sperm kanalı",
     "Yumurta kanalı"],
  cel=[None,
     "Rahim üreme hücresi üretmez, embriyonun geliştiği yerdir; genellemeyi çürüten bir örnektir.",
     "Sperm kanalı hücre üretmez, spermi taşır; genellemeyi çürütmek için kullanılabilir.",
     "Yumurta kanalında yumurta üretilmez, taşınır; bu organ da genellemeyi çürütür."],
  coz="Genellemeyi çürüten örnek, üreme sisteminde olduğu hâlde üreme hücresi üretmeyen bir organ olmalıdır. Rahim, sperm kanalı ve yumurta kanalı böyledir. Yumurtalık ise yumurta hücresi üretir; genellemeye uyduğu için onu çürütmez.")

t(tip="görüş değerlendirme",kalip="bağlam",z="orta",kurgu="KG18",
  k="Fen dersinde Alp, \"Erkekte üretra hem boşaltım sistemine hem de üreme sistemine hizmet eder.\" diyor.\n\n**Alp'in bu görüşünü destekleyen kanıt hangisidir?**",
  s=["Üretradan hem idrar hem de sperm vücut dışına atılır.",
     "Üretrada sperm hücreleri üretilir.",
     "Üretra, testisleri yardımcı bezlere bağlar.",
     "Üretra, idrarı böbreklerde süzer."],
  cel=[None,
     "Sperm testiste üretilir; üretra yalnız bir geçiş yoludur.",
     "Testisleri yardımcı bezlere doğru bağlayan yapı sperm kanalıdır.",
     "İdrar böbreklerde oluşur; üretra yalnız idrarın dışarı atıldığı yoldur."],
  coz="Bir yapının iki sisteme hizmet ettiğini göstermek için iki sistemin de ürününü taşıdığı gösterilmelidir. Erkekte idrar (boşaltım ürünü) ve sperm (üreme hücresi) aynı yolu, yani üretrayı kullanarak vücut dışına çıkar; bu, Alp'in görüşünü destekler. 'Üretrada sperm üretilir' çeldiricisi, taşıyan yapı ile üreten yapıyı karıştıran öğrenciyi yakalar.")

t(tip="varsayım",kalip="öncüllü",z="zor",kurgu="KG5",
  k="Tüp bebek yönteminde, yumurtalıktan alınan yumurta ile spermler laboratuvardaki bir kapta bir araya getirilir. Oluşan embriyo daha sonra annenin rahmine yerleştirilir.\nI. İki yumurta kanalı da tıkalı olan bir kadın bu yöntemle gebe kalabilir.\nII. Embriyonun gelişmesi için sağlıklı bir rahme gerek yoktur.\nIII. Yumurtalıkta yumurta hücresi oluşması gerekir.\n\n**Metindeki bilgilere göre hangi ifadeler doğrudur?**",
  s=["Yalnız I",
     "I ve II",
     "I ve III",
     "II ve III"],
  sira=True,
  dogru="I ve III",
  cel=["Yumurtanın laboratuvarda yapıldığını sanır; metne göre yumurta yumurtalıktan alınır, III de doğrudur.",
     "Embriyonun laboratuvarda doğuma kadar geliştiğini düşünür; embriyo rahme yerleştirilir.",
     None,
     "Yumurta kanalının atlandığını fark etmez; döllenme kapta olduğundan kanalın tıkalı olması engel değildir."],
  coz="Yumurta ile sperm kapta karşılaştığı için yumurta kanalının görevine gerek kalmaz; I doğrudur. Embriyo gelişimini rahimde sürdürür, bu yüzden sağlıklı bir rahim gerekir; II yanlıştır. Yumurta yumurtalıktan alındığına göre orada yumurta oluşmalıdır; III doğrudur.")

t(tip="karşılaştırma",kalip="bağlam",z="kolay",kurgu="KG7",
  k="Bir hekim iki ayrı gebenin ultrason raporunu yazdı. 1. rapor: \"Boyu 2 cm, kol ve bacak taslakları yeni belirmiş.\" 2. rapor: \"Boyu 25 cm, parmakları ve yüzü belirgin, hareket ediyor.\"\n\n**Raporlarda anlatılan canlılar sırasıyla hangi dönemdedir?**",
  s=["Embriyo - Fetüs",
     "Zigot - Embriyo",
     "Fetüs - Bebek",
     "Zigot - Fetüs"],
  cel=[None,
     "Dönemleri bir basamak geri kaydırır; zigot gözle seçilemeyen tek hücredir, kol taslağı bulunmaz.",
     "Dönemleri bir basamak ileri kaydırır; ikinci canlı henüz doğmadığı için bebek denmez.",
     "Fetüsü doğru bulur; ancak 2 cm boyunda, taslakları belirmiş canlı tek hücreli zigot olamaz."],
  coz="Kol ve bacak taslaklarının yeni belirdiği, birkaç santimetrelik dönem embriyo dönemidir. Parmakları ve yüzü belirginleşmiş, rahimde büyümeyi sürdüren canlı ise fetüstür. Zigot tek hücredir; bebek adı da doğumdan sonra kullanılır.")

t(tip="karar-tercih",kalip="bağlam",z="zor",kurgu="KG8",
  k="Sağlık ocağına başvuran bir çiftin tetkik sonuçları şöyledir: Kadının yumurtalıkları düzenli olarak yumurta bırakmaktadır, rahmi sağlıklıdır. Erkeğin spermleri sayıca yeterli ve hareketlidir. Buna rağmen döllenme gerçekleşmemektedir.\n\n**Hekimin bu durumda öncelikle hangi yapının incelenmesini önermesi en uygundur?**",
  s=["Kadının yumurta kanalları",
     "Kadının yumurtalıkları",
     "Kadının rahminin duvarı",
     "Erkeğin testisleri"],
  cel=[None,
     "Yumurtalıkların düzenli yumurta bıraktığı tetkikle belirlenmiştir.",
     "Rahmin sağlıklı olduğu belirlenmiştir; üstelik sorun tutunma değil, döllenmenin hiç olmamasıdır.",
     "Spermlerin sayıca yeterli ve hareketli olması testislerin sağlıklı çalıştığını gösterir."],
  coz="Döllenme için yumurta ile spermin yumurta kanalında karşılaşması gerekir. Tetkiklerde yumurta üretimi, rahim ve spermlerin durumu normal bulunmuştur; incelenmemiş olan ve döllenmenin gerçekleştiği yer yumurta kanallarıdır. Kanallar tıkalıysa yumurta ile sperm karşılaşamaz. Rahim ise döllenmeden sonra embriyonun tutunduğu yerdir; döllenme hiç olmadığına göre sorun daha önceki basamaktadır.")

t(tip="model-benzetme",kalip="bağlam",z="kolay",kurgu="KG12",
  k="Can, spermi yarışmada bitiş çizgisine doğru yüzen bir yüzücüye benzetti. Yüzücü havuzda kendi gücüyle ilerliyor, bitişe varınca yarış tamamlanıyor.\n\n**Can'ın benzetmesi spermin hangi özelliğini anlatmakta yetersiz kalır?**",
  s=["Yumurtayla birleşip zigotu oluşturmasını",
     "Kendi kendine hareket edebilmesini",
     "Sıvı bir ortamda ilerlemesini",
     "Belirli bir hedefe doğru gitmesini"],
  cel=[None,
     "Yüzücü de kendi gücüyle hareket eder; bu yön benzetmede anlatılmıştır.",
     "Yüzücü havuzun suyunda ilerler; sıvı ortam benzetmede vardır.",
     "Yüzücü bitiş çizgisine doğru gider; hedefe ilerleme benzetmede anlatılmıştır."],
  coz="Yüzücü ile sperm hareket etme, sıvı içinde ilerleme ve bir hedefe gitme yönünden benzer. Ancak yüzücü bitişe varınca bitiş çizgisiyle birleşip yeni bir şey oluşturmaz. Sperm ise yumurtayla birleşir ve zigot oluşur; benzetme bu yönü göstermez.")

t(tip="neden-sonuç",kalip="uzun şıklı",z="zor",kurgu="KG17",
  k="Radyoloji bölümünün kapısında, gebelerin röntgen çekilmeden önce görevliye haber vermesini isteyen bir uyarı asılıdır. Hekim şunu ekliyor: \"Kalp, beyin, kol ve bacak gibi yapıların taslakları embriyo döneminde oluşur. Fetüs döneminde bu yapılar büyüyüp olgunlaşır.\"\n\n**Hekimin açıklamasına göre zararlı ışınlardan embriyo döneminde özellikle kaçınılmasının nedeni nedir?**",
  s=["Organ taslakları bu dönemde oluştuğu için ışın, organların oluşumunu bozabilir.",
     "Embriyo fetüsten daha büyük olduğu için ışından daha çok etkilenir.",
     "Embriyo rahme ulaşmadığı için annenin vücudu onu koruyamaz.",
     "Fetüs döneminde organlar yeniden oluştuğu için sonraki zararlar kendiliğinden düzelir."],
  cel=[None,
     "Büyüklük sırasını ters bilir; embriyo fetüsten çok daha küçüktür.",
     "Embriyonun yumurta kanalında kaldığını sanır; embriyo rahim iç çeperine tutunmuştur.",
     "Hekimin sözünü yanlış yorumlar; fetüste organlar yeniden oluşmaz, var olanlar büyüyüp olgunlaşır."],
  coz="Hekime göre organların taslakları embriyo döneminde ortaya çıkar. Bir yapı oluşurken zarar görürse eksik ya da hatalı gelişebilir. Fetüs döneminde ise aynı yapılar büyümeyi sürdürür; baştan oluşmaz. Bu yüzden ilk haftalarda zararlı ışınlardan korunmak özellikle önemlidir.")

t(tip="öncüllü çıkarım",kalip="öncüllü",z="kolay",kurgu="KG9",
  k="Poyraz, erkek üreme sistemini incelerken defterine şu bilgileri yazdı:\nI. Yardımcı bezler sperm hücresi üretir.\nII. Sperm kanalı spermleri testisten üretraya taşır.\nIII. Spermler üretra yoluyla vücut dışına atılır.\n\n**Poyraz'ın yazdığı bilgilerden hangileri doğrudur?**",
  s=["Yalnız I",
     "I ve II",
     "I ve III",
     "II ve III"],
  sira=True,
  dogru="II ve III",
  cel=["I yanlıştır; yardımcı bezler sperm üretmez, spermlere sıvı katar.",
     "I yanlıştır; sperm yalnız testiste üretilir.",
     "I yanlıştır; III ise doğrudur.",
     None],
  coz="Spermler testiste üretilir; yardımcı bezler sperm değil, spermleri besleyen ve hareketini kolaylaştıran sıvıyı üretir (I yanlış). Sperm kanalı spermleri testisten üretraya taşır (II doğru) ve spermler üretra yoluyla vücut dışına atılır (III doğru). 'I ve II' çeldiricisi, sıvı salgılayan bezleri sperm üreten organ sanan öğrenciyi yakalar.")

O=[]
def o(**k): O.append(k)

o(tip="yapı-ilişki",z="orta",g="P35",
  k="Ders kitabındaki dişi üreme sistemi şemasında dört yapı yıldız, üçgen, daire ve kare işaretleriyle gösterilmiştir.",
  p=[("Yıldız ve daire ile gösterilen yapıların adlarını ve birer görevini yazınız.",
      "Yıldız: yumurtalık; yumurta hücresi üretir. Daire: rahim; embriyonun tutunup doğuma kadar geliştiği organdır.",
      4,
      "Yumurtalık ve rahimden yalnız birini görevi ile doğru yazan ya da iki adı doğru yazıp görevleri yazmayan cevaba 2 puan; yalnız bir adı doğru yazana 1 puan verilir."),
     ("Üçgen ile gösterilen yapının, yıldızla gösterilen yapıyla ilişkisini açıklayınız.",
      "Üçgen yumurta kanalıdır; yumurtalıktan (yıldız) ayrılan yumurtayı alıp rahme taşır ve döllenme genellikle bu kanalda gerçekleşir.",
      3,
      "Yapıyı yumurta kanalı olarak adlandırıp yalnız 'yumurtayı taşır' yazan ya da yalnız döllenmenin burada olduğunu belirten cevaba 2 puan; yalnız adı doğru yazana 1 puan verilir."),
     ("Kare ile gösterilen yapının adını ve doğumdaki görevini yazınız.",
      "Kare doğum kanalıdır; doğumda bebek rahimden bu kanal yoluyla dışarı çıkar.",
      3,
      "Yalnız 'doğum kanalı' adını yazan ya da görevi doğru yazıp adı yanlış veren cevaba 1 puan verilir.")])

o(tip="deney yorumlama",z="orta",g="P75",
  k="Üniversitedeki bir araştırma ekibi, bir memeli türünde testis sıcaklığı ile sağlıklı sperm oranı arasındaki ilişkiyi inceledi. Bu türün vücut iç sıcaklığı 38 °C'tur.",
  p=[("Sağlıklı sperm oranının %70'in üzerinde kaldığı sıcaklık aralığını belirleyiniz.",
      "32 - 35 °C aralığıdır; bu sıcaklıklarda oran %88, %92, %90 ve %74'tür.",
      2,
      "Yalnız en yüksek değerin bulunduğu 33 °C'u yazan ya da aralığın bir ucunu yanlış veren cevap 1 puan alır."),
     ("Testislerin vücudun dışındaki bir torbada bulunmasının yararını, grafikteki iki değeri kullanarak açıklayınız.",
      "Torba, vücudun içinden daha serindir. 33 °C'ta sağlıklı sperm oranı %92 iken vücut iç sıcaklığı olan 38 °C'ta %8'dir; serin ortam sağlıklı sperm oluşmasını sağlar.",
      4,
      "Torbanın daha serin olduğunu yazıp grafikten değer kullanmayan cevap 2 puan; iki değeri yazıp torbayla ilişkilendirmeyen cevap 2 puan alır."),
     ("Bu ekibin çalışmasındaki değiştirilen ve ölçülen değişkenleri yazınız.",
      "Değiştirilen (bağımsız) değişken testis sıcaklığı, ölçülen (bağımlı) değişken sağlıklı sperm oranıdır.",
      2,
      "Değişkenlerden yalnız birini doğru yazan ya da ikisini birbirinin yerine yazan cevap 1 puan alır.")])

o(tip="gözlem yorumlama",z="kolay",g="P37",
  k="Biyoloji kulübünün izlediği bir belgeselden alınan büyütülmüş çizimde, bir yumurta hücresi ve çevresindeki spermler görülmektedir.",
  p=[("Görselde gerçekleşmekte olan olayın adını ve bu olayın dişi üreme sisteminin hangi bölümünde gerçekleştiğini yazınız.",
      "Döllenme; yumurta kanalında gerçekleşir.",
      3,
      "Olayın adını (döllenme) doğru yazıp yerini rahim ya da yumurtalık olarak yazan cevaba 2 puan; yalnız yeri doğru yazana 1 puan verilir."),
     ("Yumurtayı dölleyen sperm sayısını çizimdeki kanıtla yazınız.",
      "Yalnız bir sperm döller; çizimde tek bir spermin başı yumurtanın dış katmanından girmiştir, öteki spermler dışarıda kalmıştır.",
      3,
      "'Bir sperm' yazıp çizimdeki kanıtı belirtmeyen cevap 2 puan alır."),
     ("Bu olay sonucunda oluşan hücrenin adını ve bu hücrenin rahme ulaşıncaya kadar geçirdiği değişimi yazınız.",
      "Zigot oluşur. Zigot yumurta kanalında bölünmeye başlar, bölünerek çok hücreli bir hücre topuna dönüşür, rahme ilerler ve rahim iç çeperine tutunur.",
      4,
      "Yalnız 'zigot' adını yazan cevaba 2 puan; zigotu adlandırmadan bölünerek rahme ilerlediğini açıklayan cevaba 2 puan verilir.")])

o(tip="veri yorumlama",z="zor",g="P38",
  k="Bir hastanenin gebe bilgilendirme kitapçığında, rahimde gelişen canlının döllenmeden sonraki haftalara göre yaklaşık boyları tabloda verilmiştir.",
  p=[("Tablodaki ölçümlerden hangisi embriyo dönemine, hangileri fetüs dönemine aittir? Gerekçenizi yazınız.",
      "8. hafta ölçümü embriyo dönemine; 12, 20, 28, 36 ve 40. hafta ölçümleri fetüs dönemine aittir. Embriyo dönemi ilk 8 haftayı kapsar, 9. haftadan doğuma kadar canlıya fetüs denir.",
      4,
      "Dönemleri doğru ayırıp 8 haftalık sınırı gerekçe olarak yazmayan cevaba 2 puan; yalnız 8. haftayı embriyo olarak belirleyen cevaba 1 puan verilir."),
     ("\"Fetüs her dört haftada aynı miktarda uzar.\" iddiasını, tablodan iki tane dört haftalık aralık seçerek değerlendiriniz.",
      "İddia yanlıştır. 8 - 12. haftalar arasında 7 − 2 = 5 cm, 36 - 40. haftalar arasında 50 − 47 = 3 cm uzamıştır; artışlar eşit değildir.",
      4,
      "İki aralığın artışını doğru hesaplayıp iddia hakkında karar yazmayan cevap 3 puan; yalnız bir aralığı hesaplayan cevap 2 puan alır."),
     ("30. haftadaki boyu, yakın iki ölçümü kullanarak tahmin ediniz.",
      "37 cm ile 47 cm arasındadır; 28. haftaya daha yakın olduğu için yaklaşık 39 - 41 cm olarak tahmin edilir.",
      2,
      "37 - 47 cm arasında bir değer yazıp hangi ölçümlere dayandığını belirtmeyen cevap 1 puan alır.")])

o(tip="karşılaştırma",z="orta",g="P70",
  k="Bir hastane laboratuvarında üç farklı kişiden alınan sperm örnekleri mikroskopla incelenmiş ve görüntüler çizilmiştir. Çizimlerde kuyruğun arkasındaki küçük çizgiler spermin hareket ettiğini göstermektedir.",
  p=[("Hangi örnekte döllenme olasılığı en yüksektir? Görseldeki iki gözleme dayanarak açıklayınız.",
      "1. örnek; sperm sayısı fazladır ve spermlerin kuyrukları sağlamdır, hareket etmektedirler.",
      4,
      "1. örneği seçip yalnız bir gözlemi (sayı ya da hareket) gerekçe gösteren cevaba 2 puan; gerekçesiz doğru seçime 1 puan verilir."),
     ("2. örnekteki spermlerin yumurtaya ulaşıp ulaşamayacağını, kuyruğun görevini kullanarak açıklayınız.",
      "Ulaşmaları çok zordur. Çoğunun kuyruğu kısa, bükük ya da yoktur ve hareket etmemektedir. Sperm kuyruğunu çırparak yüzer; kuyruğu bozuk olan sperm yumurta kanalındaki yumurtaya ilerleyemez.",
      3,
      "Kuyrukların bozuk olduğunu yazıp kuyruğun yüzmeyi sağladığını belirtmeyen cevap 1 puan alır."),
     ("3. örnekteki spermlerin döllenme olasılığını 1. örnekle karşılaştırarak nedenini yazınız.",
      "1. örnekten düşüktür. Spermler sağlıklı ve hareketli olsa da sayıları çok azdır; spermlerin büyük bölümü yolda kaybolduğundan yumurtaya ulaşan sperm kalmayabilir.",
      3,
      "Düşük olduğunu ve sayının azlığını yazıp spermlerin yolda kaybolduğundan söz etmeyen cevap 2 puan alır.")])

o(tip="neden-sonuç",z="zor",g="P40",
  k="Aile sağlığı merkezindeki bir eğitim sunumunda, üç farklı kadının üreme sistemine ait durumlar tabloyla verilmiştir.",
  p=[("Döllenmenin gerçekleşebileceği ama embriyonun rahimde gelişemeyeceği durumu nedeniyle belirleyiniz.",
      "2. durumdur; yumurta bırakılır ve kanallar açıktır, bu yüzden döllenme olabilir. Ancak rahim iç çeperi ince kaldığı için embriyo tutunup beslenemez.",
      4,
      "2. durumu seçip nedenlerden yalnız birini (döllenmenin olabilmesi ya da çeperin uygun olmaması) yazan cevap 2 puan alır."),
     ("1. durumda döllenmenin gerçekleşip gerçekleşemeyeceğini, yumurta kanalının görevini kullanarak açıklayınız.",
      "Gerçekleşemez. Yumurta ile sperm yumurta kanalında karşılaşır; iki kanal da tıkalı olduğundan karşılaşamazlar.",
      3,
      "Gerçekleşemeyeceğini yalnız kanalların tıkalı olmasıyla açıklayan, karşılaşma yerini belirtmeyen cevap 2 puan alır."),
     ("3. durumdaki sorunu, ilgili organın göreviyle ilişkilendirerek açıklayınız.",
      "Yumurtalığın görevi yumurta üretip bırakmaktır. Bu kadında yumurta bırakılmadığı için kanallar ve rahim uygun olsa da döllenecek yumurta yoktur.",
      3,
      "Yalnız 'yumurta yok' yazıp yumurtalığın görevine değinmeyen cevap 2 puan alır.")])

o(tip="hata bulma",z="orta",g="P41",
  k="Okul bilim şenliğinde üç öğrenci grubu, döllenmeden sonraki gelişimi resimlerle anlatan afişler hazırladı. Afişlerdeki resimler soldan sağa oklarla sıralanmıştır.",
  p=[("Gelişim sırasını doğru gösteren afişi belirleyiniz.",
      "1. afiş.",
      2,
      "1. afişle birlikte hatalı afişlerden birini de doğru kabul eden cevaba 1 puan verilir."),
     ("2. ve 3. afişlerdeki hataları ayrı ayrı yazınız.",
      "2. afişte fetüs, embriyodan önce gösterilmiştir; embriyo ile fetüsün yeri değişmelidir. 3. afişte tek hücreli zigot, sperm ile yumurtanın birleşmesinden (döllenmeden) önce gösterilmiştir.",
      4,
      "İki afişten yalnız birinin hatasını doğru yazan cevaba 2 puan; 2. afiş için yalnız hücre topu resminin eksikliğini belirten cevaba o afiş için 1 puan verilir."),
     ("1. afişin ikinci resmindeki hücrenin adını ve oluştuğu yeri yazınız.",
      "Zigottur; yumurta kanalında oluşur.",
      2,
      "Adı doğru yazıp oluştuğu yeri rahim olarak yazan cevap 1 puan alır.")])

o(tip="kavram ilişkisi",z="kolay",g="P42",
  k="Fen dersinde hazırlanan bilgi haritasında bazı kavramlar K, L ve M harfleriyle gizlenmiştir.",
  p=[("K, L ve M yerine yazılması gereken kavramları yazınız.",
      "K: sperm, L: yumurta, M: zigot.",
      3,
      "K ve L'yi doğru yazıp M'yi 'embriyo' olarak yazan cevaba 2 puan; K ile L'yi yer değiştirerek yazan cevaba 1 puan verilir."),
     ("\"Yumurta kanalında birleşir\" sözünün yerine \"rahimde birleşir\" yazılmasının haritayı nasıl etkileyeceğini açıklayınız.",
      "Harita yanlış olurdu. Sperm ile yumurta yumurta kanalında birleşir; rahim ise oluşan embriyonun tutunup geliştiği yerdir.",
      3,
      "Haritanın yanlış olacağını yazıp rahmin görevine değinmeyen cevap 2 puan alır."),
     ("Haritada M'den embriyoya giden bağlantıda yazan iki olayı sırasıyla açıklayınız.",
      "Önce zigot bölünerek çok hücreli bir yapıya dönüşür; sonra bu yapı rahme ulaşıp rahim iç çeperine tutunur ve embriyo olarak gelişir.",
      2,
      "İki olayı doğru yazıp sırasını ters veren cevaba 1 puan verilir.")])

o(tip="neden-sonuç",z="orta",g="P43",
  k="Bir ders kitabında yumurtalık ile yumurta kanalının ucu büyütülmüş olarak çizilmiştir.",
  p=[("Çizimdeki olayı ve yumurtanın bundan sonra gireceği yapıyı yazınız.",
      "Yumurta, yumurtalıktan ayrılmaktadır; bundan sonra yumurta kanalına girecektir.",
      3,
      "Olayı doğru yazıp yumurtanın gireceği yapıyı yazmayan ya da rahim olarak yazan cevap 2 puan alır."),
     ("Yumurta kanalının ucunun saçaklı bir huniye benzemesinin yumurta için yararını açıklayınız.",
      "Kanal ile yumurtalık arasında doğrudan bağlantı yoktur; saçaklı huni, yumurtalıktan ayrılan yumurtayı yakalayıp kanalın içine alır ve yumurtanın kanala girmeden kaybolmasını önler.",
      4,
      "Yalnız 'yumurtayı kanala alır' yazıp yumurtalıkla kanalın bitişik olmadığına değinmeyen cevaba 2 puan verilir."),
     ("Huni biçimli ucun hasar görmesinin döllenme olasılığını nasıl etkileyeceğini nedeniyle yazınız.",
      "Azalır; yumurta kanala alınamazsa yumurta kanalında spermle karşılaşamaz.",
      3,
      "'Azalır' deyip nedeni yazmayan cevaba 1 puan verilir.")])

o(tip="süreç",z="orta",g="P44",
  k="Yumurtalıktan ayrılan bir yumurtanın başına gelebilecekler bir karar akış şemasıyla gösterilmiş, bazı kutular K, L ve M harfleriyle boş bırakılmıştır.",
  p=[("K, L ve M kutularına yazılması gereken olayları yazınız.",
      "K: Döllenme olur, zigot oluşur. L: Zigot bölünerek rahme ilerler; oluşan yapı rahim iç çeperine tutunur ve embriyo olarak gelişir. M: Kalınlaşmış rahim iç çeperi kanamayla atılır (âdet kanaması).",
      4,
      "K ve L'yi doğru yazıp M'yi boş bırakan ya da yalnız M'yi doğru yazan cevaba 2 puan; yalnız K'yi doğru yazana 1 puan verilir."),
     ("'Hayır' yolundaki yumurtanın döllenebilmesi için gerçekleşmesi gereken olayı, yeriyle birlikte yazınız.",
      "Yumurtanın, canlılığını yitirmeden önce yumurta kanalında bir spermle karşılaşması gerekirdi.",
      2,
      "Spermle karşılaşmayı yazıp karşılaşma yerini rahim olarak veren cevaba 1 puan verilir."),
     ("Kanamanın 'Evet' yolunda neden görülmediğini açıklayınız.",
      "Embriyo rahim iç çeperine tutunup gelişir; çeper embriyoyu beslemek için korunduğundan kanamayla atılmaz.",
      3,
      "Yalnız 'gebelik başladı' yazıp çeperin korunmasına değinmeyen cevap 1 puan alır.")])

o(tip="hata bulma",z="orta",g="P45",
  k="Model yapımı ödevinde Ela, oyun hamuruyla dişi üreme sistemi modeli hazırladı. Öğretmeni modelde önemli bir yapının eksik olduğunu söyledi.",
  p=[("Modeldeki eksik yapıyı ve modele nasıl eklenmesi gerektiğini yazınız.",
      "Yumurta kanalları eksiktir; rahmin iki üst köşesinden başlayıp yumurtalıklara doğru uzanacak şekilde eklenmeli, yumurtalıklar da rahimden ayrılıp kanalların ucuna yakın konmalıdır.",
      3,
      "Yapıyı doğru adlandırıp nereye ekleneceğini yazmayan cevaba 2 puan verilir."),
     ("Eksik yapı nedeniyle bu modelde gösterilemeyen iki olayı yazınız.",
      "Sperm ile yumurtanın birleşmesi (döllenme) ve yumurtanın rahme taşınması gösterilemez; ikisi de yumurta kanalında gerçekleşir.",
      4,
      "Her olay 2 puandır; yumurtanın üretilmesi gibi modelde yeri bulunan bir olay için puan verilmez."),
     ("Yumurtalıkları rahme yapışık gören bir öğrencinin edinebileceği yanlış düşünceyi yazınız.",
      "Yumurtanın yumurtalıktan doğrudan rahme geçtiği ya da yumurtanın rahimde oluştuğu yanılgısına yol açabilir.",
      2,
      "Yanılgıyı yalnız 'yumurtalık rahmin bir parçasıdır' biçiminde belirten cevaba 1 puan verilir.")])

o(tip="kavram ilişkisi",z="kolay",g="P46",
  k="Biyoloji kulübünün kavram kartları etkinliğinde dört kartın tarifleri tabloda verilmiştir.",
  p=[("Her kartın tarif ettiği kavramı yazınız.",
      "1: zigot, 2: embriyo, 3: fetüs, 4: sperm.",
      4,
      "Embriyo ile fetüsü yer değiştirip diğer iki kartı doğru yazan cevaba 2 puan; yalnız zigot ve spermi doğru bulan cevaba 2 puan verilir."),
     ("1, 2 ve 3. kartlardaki kavramları oluşum sırasına göre dizip her birinin bulunduğu organı yazınız.",
      "Zigot (yumurta kanalı) → embriyo (rahim) → fetüs (rahim).",
      4,
      "Sırayı doğru yazıp organları yazmayan cevaba 2 puan; organları doğru yazıp sırayı karıştıran cevaba 2 puan verilir."),
     ("Yumurta hücresi için, adını söylemeden beşinci bir kart tarifi yazınız.",
      "Örnek: Yumurtalıkta üretilen, yuvarlak, kendi kendine hareket etmeyen dişi üreme hücresi.",
      2,
      "Yalnız 'üreme hücresi' yazıp spermden ayıran bir özellik vermeyen tarif 1 puan alır.")])

o(tip="görüş değerlendirme",z="zor",
  k="Aile sağlığı merkezindeki söyleşide iki öğrenci aile hekimine düşüncelerini anlattı.\nBerk: \"Zigot, sperm ve yumurta birleşerek oluştuğu için iki hücrelidir.\"\nÖykü: \"Erkekte de dişide de üreme hücresi, üretildiği organdan ince bir kanala geçer.\"",
  p=[("Berk'in görüşünü değerlendirip gerekiyorsa düzelterek yeniden yazınız.",
      "Yanlıştır. Sperm ile yumurta birleşince tek hücre olurlar; zigot tek hücrelidir ve sonra bölünerek çok hücreli olur.",
      4,
      "Yalnız 'yanlış, zigot tek hücrelidir' yazan, iki hücrenin birleşerek tek hücre olduğunu açıklamayan cevap 2 puan alır."),
     ("Öykü'nün görüşünün doğru olup olmadığını, iki sistemden birer organ ve kanal adı vererek gösteriniz.",
      "Doğrudur. Erkekte sperm testiste üretilir, sperm kanalına geçer. Dişide yumurta yumurtalıkta üretilir, yumurta kanalına geçer.",
      4,
      "Her sistem 2 puandır; organı yazıp kanalı yazmayan cevap o sistem için 1 puan alır.")])

o(tip="oyun tasarımı",z="orta",
  k="Mete, bilim şenliği için \"Bebeğe Yolculuk\" adlı bir masa oyunu tasarlıyor. Oyunda iki piyon var: sperm ve yumurta. Piyonlar buluşunca tek piyon olup yola devam ediyor. Oyun tahtasında Testis, Yumurtalık, Yumurta Kanalı ve Rahim durakları bulunacak.",
  p=[("İki piyonun başlangıç duraklarını ve buluşacakları durağı yazınız.",
      "Sperm piyonu Testis'ten, yumurta piyonu Yumurtalık'tan başlar; Yumurta Kanalı'nda buluşurlar.",
      3,
      "Her doğru durak 1 puandır; buluşma durağını Rahim olarak yazan cevap en çok 2 puan alır."),
     ("Buluşmadan sonra tek piyonun sırayla alacağı dört adı ve bu adlardan ikisi için birer durak kartı tasarlayınız.",
      "Zigot, embriyo, fetüs, bebek. Örnek kartlar: 'Embriyo: Rahim iç çeperine tutundun, iki adım ilerle.' 'Fetüs: Organların büyüyor, bir tur bekle.'",
      5,
      "Dört adı doğru sırada yazan cevap 3 puan (bir yer değişikliği varsa 2 puan); bilgisi doğru her kart 1 puan alır."),
     ("Yumurtanın kendi kendine hareket edemediğini gösterecek bir oyun kuralı yazınız.",
      "Örnek: Yumurta piyonu zar atılınca kendi ilerlemez; yalnız 'kanal duvarı itti' kartı çekilince rahme doğru bir adım gider.",
      2,
      "Yumurtanın yavaş gittiğini söyleyen ama kendi kendine hareket etmediğini göstermeyen kural 1 puan alır.")])

o(tip="varsayım",z="zor",
  k="Fen öğretmeni, insanda üremeyle ilgili iki varsayım kartı hazırladı.\n1. kart: Oluşan zigot hiç bölünmeden yumurta kanalında kalmıştır.\n2. kart: Rahmin kaslı duvarı doğum sırasında kasılamamaktadır.",
  p=[("1. karttaki durumun embriyonun oluşmasını nasıl etkileyeceğini nedeniyle açıklayınız.",
      "Embriyo oluşamaz. Embriyo, zigotun bölünmesiyle oluşan çok hücreli yapının rahim iç çeperine tutunup gelişmesiyle ortaya çıkar; zigot bölünmez ve rahme ulaşmazsa bu gerçekleşmez.",
      4,
      "Embriyonun oluşamayacağını yazıp bölünme ya da rahme tutunma nedenlerinden yalnız birini belirten cevap 2 puan; neden yazmayan cevap 1 puan alır."),
     ("2. karttaki durumun doğumu nasıl etkileyeceğini, rahmin yapısıyla ilişkilendirerek açıklayınız.",
      "Bebek doğum kanalına itilemez, doğal doğum zorlaşır; çünkü doğumda bebeği dışarı iten kuvvet rahmin kaslı duvarının kasılmasıdır.",
      3,
      "Doğumun zorlaşacağını yazıp kasılmanın itici görevine değinmeyen cevaba 1 puan verilir.")])

