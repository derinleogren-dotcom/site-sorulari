KOD="FB.7.1.4"; AD="Yıldızların yaşamını açıklayarak yapılandırabilme"
from ciz import *
from ciz import _ys_obje
import textwrap
import matplotlib.patches as mp

def tablo(baslik,satir,gen=(6,2.2),w=18,fs=9,renk=None):
    """Başlıkları ve hücreleri satıra bölen tablo (taşmayı önler)."""
    def f(ax):
        ax.axis("off")
        B=[textwrap.fill(str(b),w) for b in baslik]; S=[[textwrap.fill(str(c),w+8) for c in r] for r in satir]
        rows=[B]+S; L=[max(x.count("\n")+1 for x in r)+.7 for r in rows]; h=.98/sum(L)
        t=ax.table(cellText=S,colLabels=B,loc="center",cellLoc="center")
        t.auto_set_font_size(False); t.set_fontsize(fs); t.auto_set_column_width(list(range(len(B))))
        for (i,j),c in t.get_celld().items():
            c.set_height(L[i]*h)
            if i==0: c.set_facecolor("#dbe8f5"); c.set_text_props(weight="bold")
    return (f,gen)

def _kutu(ax,x,y,t,fc="#e3f2fd",ec="#1565c0",fs=9,w=None,stil="round,pad=.35",**kw):
    ax.text(x,y,t if w is None else textwrap.fill(t,w),ha="center",va="center",fontsize=fs,
            bbox=dict(boxstyle=stil,fc=fc,ec=ec,lw=1.2),zorder=3,**kw)
def _ok(ax,a,b,et=None,fs=8,c="#444",dy=0):
    ax.annotate("",b,a,arrowprops=dict(arrowstyle="-|>",lw=1.3,color=c),zorder=2)
    if et: ax.text((a[0]+b[0])/2,(a[1]+b[1])/2+dy,et,ha="center",va="center",fontsize=fs,style="italic",color="#333",
                   bbox=dict(fc="white",ec="none",pad=.6),zorder=4)

def agac(ifade):
    def f(ax):
        ax.set_xlim(-.2,12.4); ax.set_ylim(.2,7.8); ax.axis("off")
        X=[1.5,5.0,8.5]; ys=[[4],[6,2],[7,5,3,1]]; k=0
        for lv in range(3):
            for j,y in enumerate(ys[lv]):
                _kutu(ax,X[lv],y,ifade[k],w=19,fs=8); k+=1
                hed=[(X[lv+1]-1.05,yy) for yy in ys[lv+1][2*j:2*j+2]] if lv<2 else [(11.2,y+.42),(11.2,y-.42)]
                for n,((tx,ty),et) in enumerate(zip(hed,("D","Y"))):
                    a=(X[lv]+1.05,y); ax.annotate("",(tx,ty),a,arrowprops=dict(arrowstyle="-|>",lw=1.1,color="#555"))
                    ax.text((a[0]+tx)/2,(a[1]+ty)/2+(.2 if et=="D" else -.2),et,ha="center",va="center",fontsize=8.5,weight="bold",
                            color="#2e7d32" if et=="D" else "#c62828")
                    if lv==2: ax.text(tx+.45,ty,str(2*j+n+1),ha="center",va="center",fontsize=9,weight="bold",
                                      bbox=dict(boxstyle="circle,pad=.25",fc="#fff9c4",ec="#555"))
        ax.text(11.65,7.65,"Çıkış",ha="center",fontsize=8,weight="bold")
    return (f,(6.4,4.6))

def grid9(hucre,gen=(6.2,3.0),w=16):
    def f(ax):
        ax.set_xlim(0,3); ax.set_ylim(0,3); ax.axis("off")
        for i,t in enumerate(hucre):
            r,c=divmod(i,3)
            ax.add_patch(mp.Rectangle((c,2-r),1,1,fc="#f5f9ff",ec="#37474f",lw=1.4))
            ax.text(c+.08,2-r+.88,str(i+1),fontsize=9,weight="bold",va="top",bbox=dict(boxstyle="circle,pad=.2",fc="#fff9c4",ec="#555"))
            ax.text(c+.5,2-r+.42,textwrap.fill(t,w),ha="center",va="center",fontsize=9)
    return (f,gen)

def venn(sol,orta,sag,b1,b2,gen=(5.8,3.7)):
    def f(ax):
        ax.set_xlim(-3.7,3.7); ax.set_ylim(-2.2,2.5); ax.set_aspect("equal"); ax.axis("off")
        ax.add_patch(mp.Circle((-.95,0),1.95,fc="#fff59d",ec="#f9a825",alpha=.55,lw=1.5))
        ax.add_patch(mp.Circle((.95,0),1.95,fc="#90caf9",ec="#1565c0",alpha=.55,lw=1.5))
        ax.text(-1.7,2.15,b1,ha="center",fontsize=9.5,weight="bold"); ax.text(1.7,2.15,b2,ha="center",fontsize=9.5,weight="bold")
        for xs,L in ((-1.95,sol),(0,orta),(1.95,sag)):
            for i,t in enumerate(L): ax.text(xs,.95-.6*i,t,ha="center",va="center",fontsize=8.5)
    return (f,gen)

def afis(dizi,oklar,baslik=""):
    """Öğrenci afişi: yıldız evresi çizimleri (YS anahtarları) ve oklar; altında adlar."""
    def f(ax):
        n=len(dizi); ax.set_xlim(-.8,n*1.9-.9); ax.set_ylim(-1.3,1.0); ax.set_aspect("equal"); ax.axis("off")
        ax.add_patch(mp.FancyBboxPatch((-.75,-1.25),n*1.9-.2,2.2,boxstyle="round,pad=0,rounding_size=.15",fc="#fffde7",ec="#8d6e63",lw=1.5))
        for i,(k,ad) in enumerate(dizi):
            _ys_obje(ax,k,i*1.9,.2,s=.9)
            ax.text(i*1.9,-.62,ad,ha="center",va="top",fontsize=8.6)
            if i<n-1: ax.annotate("",(i*1.9+1.35,.2),(i*1.9+.55,.2),arrowprops=dict(arrowstyle="-|>",lw=1.4))
        if baslik: ax.text((n-1)*.95,.74,baslik,ha="center",fontsize=9.5,weight="bold")
    return (f,(min(1.55*len(dizi)+.4,6.4),2.2))

def kavram_haritasi():
    def f(ax):
        ax.set_xlim(-.4,10.6); ax.set_ylim(-.6,4.6); ax.axis("off")
        B={"Bulutsu":(0.8,2.1),"Önyıldız":(2.9,2.1),"K":(5.2,3.4),"Kırmızı dev":(7.2,3.4),"L":(9.4,3.4),
           "Büyük kütleli\nyıldız":(5.2,.8),"M":(7.2,.8),"Süpernova":(9.4,.8)}
        for t,(x,y) in B.items():
            harf=t in("K","L","M")
            ax.text(x,y,t,ha="center",va="center",fontsize=12 if harf else 9,weight="bold",
                    bbox=dict(boxstyle="circle,pad=.4" if harf else "round,pad=.35",fc="#fff59d" if harf else "#e3f2fd",ec="#555",lw=1.2))
        _ok(ax,(1.55,2.1),(2.25,2.1)); _ok(ax,(3.5,2.35),(4.75,3.25)); _ok(ax,(3.5,1.85),(4.35,1.15))
        ax.text(3.95,3.05,"kütlesi küçükse",ha="right",fontsize=8,style="italic"); ax.text(3.75,1.2,"kütlesi büyükse",ha="right",va="top",fontsize=8,style="italic")
        _ok(ax,(5.6,3.4),(6.35,3.4)); _ok(ax,(8.05,3.4),(9.0,3.4)); _ok(ax,(6.0,.8),(6.8,.8)); _ok(ax,(7.6,.8),(8.6,.8))
        _ok(ax,(9.4,3.0),(9.4,2.35)); ax.text(9.4,2.05,"Beyaz cüce",ha="center",va="center",fontsize=9,weight="bold",bbox=dict(boxstyle="round,pad=.35",fc="#e3f2fd",ec="#555"))
        _ok(ax,(9.4,.4),(9.4,-.05)); ax.text(9.4,-.35,"Nötron yıldızı / Kara delik",ha="center",va="center",fontsize=8.5,weight="bold",bbox=dict(boxstyle="round,pad=.3",fc="#e3f2fd",ec="#555"))
    return (f,(6.4,3.0))

def madde_dongusu():
    def f(ax):
        ax.set_xlim(-3,3); ax.set_ylim(-2.3,2.3); ax.set_aspect("equal"); ax.axis("off")
        A=[("Gaz ve toz bulutu\n(bulutsu)",(0,1.75)),("Yeni yıldızlar\nve gezegenler",(2.05,0)),("Büyük kütleli yıldız\nkırmızı süperdeve\ndönüşür",(0,-1.75)),("Süpernova patlaması:\ndemir gibi ağır\nelementler uzaya saçılır",(-2.0,0))]
        for t,(x,y) in A: ax.text(x,y,t,ha="center",va="center",fontsize=8.3,bbox=dict(boxstyle="round,pad=.35",fc="#ede7f6",ec="#5e35b1"))
        for (a,b) in [((.9,1.5),(1.75,.55)),((1.75,-.55),(1.0,-1.4)),((-1.05,-1.45),(-1.75,-.75)),((-1.75,.6),(-.95,1.45))]:
            ax.annotate("",b,a,arrowprops=dict(arrowstyle="-|>",lw=1.5,color="#5e35b1",connectionstyle="arc3,rad=-.2"))
    return (f,(5.4,4.2))

def gunes_zaman():
    def f(ax):
        seg=[(0,10,"#ffe082","Ana evre"),(10,11,"#ef9a9a",""),(11,13,"#cfd8dc","")]
        for a,b,c,t in seg: ax.barh(0,b-a,left=a,height=.55,color=c,ec="#333")
        ax.text(7.3,0,"Ana evre (sarı yıldız)",ha="center",va="center",fontsize=9.5,weight="bold")
        ax.annotate("Kırmızı dev",(10.5,.28),(10.0,1.05),fontsize=8.5,ha="center",arrowprops=dict(arrowstyle="-",lw=.8))
        ax.annotate("Beyaz cüce",(12,.28),(12.4,1.05),fontsize=8.5,ha="center",arrowprops=dict(arrowstyle="-",lw=.8))
        ax.plot([4.6,4.6],[-.45,.45],c="#c62828",lw=2.5); ax.text(4.6,-.6,"Bugün",ha="center",va="top",fontsize=9,color="#c62828",weight="bold")
        ax.set_xlim(-.3,13.3); ax.set_ylim(-1.0,1.5); ax.set_yticks([]); ax.set_xticks(range(0,14,1))
        ax.set_xlabel("Güneş'in oluşumundan bu yana geçen süre (milyar yıl, yaklaşık)"); ax.spines[["top","right","left"]].set_visible(False)
    return (f,(6.2,2.2))

def kutle_sinir():
    def f(ax):
        ax.set_xlim(0,10); ax.set_ylim(-1.6,1.6); ax.axis("off")
        ax.annotate("",(9.8,0),(.2,0),arrowprops=dict(arrowstyle="-|>",lw=1.6))
        ax.text(9.8,-.85,"Başlangıç kütlesi (Güneş = 1)",ha="right",va="top",fontsize=8.5)
        for x,t in ((3.6,"8"),(6.6,"20")):
            ax.plot([x,x],[-.15,.15],c="k",lw=1.6); ax.text(x,-.3,t,ha="center",va="top",fontsize=10,weight="bold")
        for (a,b,t,c) in ((.3,3.5,"Beyaz cüce olur",'#fff59d'),(3.7,6.5,"Nötron yıldızı olur",'#b3e5fc'),(6.7,9.6,"Kara delik olur",'#cfd8dc')):
            ax.text((a+b)/2,.75,t,ha="center",va="center",fontsize=9,weight="bold",bbox=dict(boxstyle="round,pad=.35",fc=c,ec="#555"))
        for n,x in (("A",.9),("B",2.6),("C",5.0),("D",8.6)):
            ax.plot(x,0,"o",ms=9,c="#c62828"); ax.text(x,-.35,n,ha="center",va="top",fontsize=11,weight="bold",color="#c62828")
        ax.text(5,1.45,"Yaklaşık sınırlar (basitleştirilmiş)",ha="center",fontsize=8.5,color="#555")
    return (f,(6.2,2.4))


def gunes_cap():
    def f(ax):
        x=[0,3,6,9,10,10.6,11.2,11.7,11.95,12.1,13]; y=[1,1,1.2,1.6,2,15,50,100,100,.5,.01]
        for a,b,r,c in ((0,10,"I","#fff8e1"),(10,11.95,"II","#ffebee"),(12.05,13,"III","#eceff1")):
            ax.axvspan(a,b,color=c,zorder=0); ax.text((a+b)/2,108,r,ha="center",fontsize=11,weight="bold")
        ax.plot(x,y,"-",c="#e65100",lw=2.2)
        ax.set_xlim(0,13); ax.set_ylim(0,118); ax.set_xticks(range(0,14))
        ax.set_xlabel("Güneş'in oluşumundan bu yana geçen süre (milyar yıl)"); ax.set_ylabel("Çap\n(bugünkü Güneş = 1)")
        ax.spines[["top","right"]].set_visible(False)
    return (f,(6.2,3.0))

def kume_cubuk():
    def f(ax):
        import numpy as np
        R=["Mavi","Beyaz","Sarı","Turuncu","Kırmızı"]; A=[12,20,30,25,40]; B=[0,2,25,40,60]; x=np.arange(5)
        ax.bar(x-.2,A,.4,label="A kümesi",color="#90caf9",ec="#333"); ax.bar(x+.2,B,.4,label="B kümesi",color="#ffcc80",ec="#333",hatch="//")
        for i in range(5): ax.text(x[i]-.2,A[i]+1,str(A[i]),ha="center",fontsize=9); ax.text(x[i]+.2,B[i]+1,str(B[i]),ha="center",fontsize=9)
        ax.set_xticks(x); ax.set_xticklabels(R); ax.set_ylabel("Ana evredeki yıldız sayısı"); ax.set_ylim(0,70)
        ax.set_xlabel("Yıldızın rengi"); ax.legend(fontsize=9,frameon=False); ax.spines[["top","right"]].set_visible(False)
    return (f,(5.8,3.2))


def avci_bet():
    def f(ax):
        ax.set_facecolor("#0b1026"); ax.set_xticks([]); ax.set_yticks([])
        P={"bet":(1.0,3.0),"bel":(3.0,3.1),"k1":(1.75,1.75),"k2":(2.1,1.65),"k3":(2.45,1.55),"sai":(1.2,.2),"rig":(3.1,.35)}
        for a,b in (("bet","k1"),("bel","k3"),("k1","k2"),("k2","k3"),("k1","sai"),("k3","rig"),("bet","bel")):
            ax.plot(*zip(P[a],P[b]),c="#7986cb",lw=1.4,zorder=1)
        for k,(x,y) in P.items():
            c,m={"bet":("#ff7043",17),"rig":("#90caf9",14)}.get(k,("white",9))
            ax.plot(x,y,"*",ms=m,c=c,mec="white" if k in("bet","rig") else c,zorder=3)
        ax.text(.55,3.0,"Betelgeuse\n(kırmızı süperdev)\nyaklaşık 550 ışık yılı",ha="right",va="center",fontsize=9,color="white")
        ax.text(3.45,.35,"Rigel",ha="left",va="center",fontsize=9,color="white")
        ax.text(2.1,3.65,"Avcı takımyıldızı",ha="center",fontsize=10,color="#fff59d",weight="bold")
        ax.set_xlim(-1.9,4.6); ax.set_ylim(-.3,4.0); ax.set_aspect("equal")
    return (f,(5.0,3.4))

# ---------------------------------------------------------------- kodla çizilen veri görselleri
CIZ={
 "P03":tablo(["Yıldızın kütlesi (Güneş = 1)","Ana evrede kalma süresi (yaklaşık)"],
             [["1","10 milyar yıl"],["2","1,5 milyar yıl"],["5","100 milyon yıl"],["10","30 milyon yıl"],["20","10 milyon yıl"]],gen=(5.0,2.4)),
 "P06":agac(["Bütün yıldızlar bulutsuda doğar.","Güneş yaşamını süpernova patlamasıyla bitirir.",
             "Kırmızı süperdev, büyük kütleli yıldızların bir evresidir.","Nötron yıldızı küçük kütleli yıldızlardan oluşur.",
             "Güneş bir gün beyaz cüceye dönüşecektir.","Kara delik, küçük kütleli yıldızların son evresidir.","Mavi yıldızlar kırmızı yıldızlardan soğuktur."]),
 "P07":afis([("kucuk","Güneş"),("dev","Kırmızı dev"),("sn","Süpernova"),("kd","Kara delik")],None,"Güneş'in yaşam öyküsü"),
 "P10":venn(["Kırmızı dev","Gezegenimsi\nbulutsu","Beyaz cüce"],["Bulutsu","Önyıldız","Süpernova"],["Kırmızı\nsüperdev","Nötron yıldızı","Kara delik"],
            "Küçük kütleli yıldız","Büyük kütleli yıldız"),
 "P11":(lambda: (lambda f: (f,(5.4,3.2)))(
        lambda ax: (ax.plot([0,10,20,30,40,50],[1,2.5,4.5,7,10,12],"-o",c="#e65100"),
                    ax.axhline(10,ls="--",c="#c62828"),ax.text(1,10.4,"Merkezde enerji üretiminin başladığı sıcaklık",fontsize=8.5,color="#c62828"),
                    ax.set_xlabel("Büzülme başladıktan sonra geçen süre (milyon yıl)"),ax.set_ylabel("Merkez sıcaklığı (milyon °C)"),
                    ax.set_ylim(0,14),ax.set_xticks([0,10,20,30,40,50]),ax.grid(alpha=.3),ax.spines[["top","right"]].set_visible(False))))(),
 "P12":kutle_sinir(),
 "P13":cizgi([0,5,10,15,20,40,60,80,100],[[1,1,1,950,800,500,280,150,80]],["Parlaklık"],"Gözlem günü","Görünen parlaklık (ilk güne göre)",stil=("-o",)),
 "P18":yildiz_sira(["sn","buyuk","kd","superdev"],et=["1","2","3","4"]),
 "P19":tablo(["Yıldız","Rengi","Yüzey sıcaklığı (yaklaşık)","Dünya'ya uzaklık (yaklaşık)"],
             [["Betelgeuse","Kırmızı","3 500 °C","550 ışık yılı"],["Rigel","Mavimsi beyaz","12 000 °C","860 ışık yılı"],["Güneş","Sarı","5 500 °C","8 ışık dakikası"]],gen=(6.4,1.9)),
 "P20":tablo(["Gök cismi","Yaklaşık çapı","Benzetme"],
             [["Nötron yıldızı","20 km","Bir büyük şehir kadar"],["Beyaz cüce","12 000 km","Dünya kadar"],
              ["Güneş (bugün)","1,4 milyon km","Dünya'nın yaklaşık 109 katı"],["Kırmızı dev evresindeki Güneş","140 milyon km","Bugünkü Güneş'in yaklaşık 100 katı"]],gen=(6.4,2.4)),
 "P21":gunes_zaman(),
 "P24":grid9(["Bulutsu","Kırmızı süperdev","Beyaz cüce","Süpernova","Önyıldız","Gezegenimsi bulutsu","Nötron yıldızı","Kırmızı dev","Kara delik"]),
 "P25":kavram_haritasi(),
 "P26":madde_dongusu(),
 "P33":tablo(["Yıldız","Rengi","Yüzey sıcaklığı","Uzaklık","Gökyüzünde görünüşü"],
             [["K","Kırmızı","3 500 °C","50 ışık yılı","Çok parlak"],["L","Mavi","20 000 °C","2 000 ışık yılı","Sönük"],["M","Sarı","5 800 °C","300 ışık yılı","Orta parlak"]],gen=(6.4,1.9)),
 "P04":tablo(["Yıldız","Rengi","Başlangıç kütlesi (Güneş = 1)","Bugün bulunduğu evre"],
             [["R","Kırmızı","15","Kırmızı süperdev"],["S","Mavi","20","Ana evre"],["T","Sarı","1","Ana evre"],["U","Kırmızı","1,2","Kırmızı dev"]],gen=(6.2,2.2)),
 "P05":gunes_cap(),
 "P29":tablo(["İfade","Aslı","Berk","Cem","Duru"],
             [["1. Yıldızın rengi, yüzey sıcaklığı hakkında bilgi verir.","D","D","D","Y"],
              ["2. Beyaz cüce, gezegenimsi bulutsunun ortasında kalan çekirdektir.","D","Y","D","D"],
              ["3. Kara delik, çok parlak ışık saçan bir yıldızdır.","Y","Y","D","Y"],
              ["4. Önyıldızın merkezinde henüz enerji üretimi başlamamıştır.","D","D","D","D"]],gen=(6.4,2.8),w=14),
 "P43":kume_cubuk(),
 # OYSS
 "P38":tablo(["Yıldız","Başlangıç kütlesi (Güneş = 1)","Bugün bulunduğu evre"],
             [["X","1","Ana evre (sarı yıldız)"],["Y","12","Kırmızı süperdev"],["Z","30","Kırmızı süperdev"],["T","0,9","Kırmızı dev"]],gen=(6.0,2.2)),
 "P40":(lambda: (lambda f:(f,(5.4,3.2)))(lambda ax:(ax.plot([3000,4500,5500,7500,10000,25000],[0,1,2,3,4,5],"o",ms=9,c="#333"),
        [ax.text(x+500,y,t,va="center",fontsize=9) for x,y,t in ((3000,0,"Kırmızı"),(4500,1,"Turuncu"),(5500,2,"Sarı"),(7500,3,"Sarımsı beyaz"),(10000,4,"Beyaz"),(25000,5,"Mavi"))],
        ax.set_yticks([]),ax.set_xlabel("Yüzey sıcaklığı (°C)"),ax.set_xlim(0,32000),ax.set_ylim(-.7,5.7),ax.grid(alpha=.3,axis="x"),ax.set_title("Yıldız rengi ve yüzey sıcaklığı",fontsize=10),
        ax.spines[["top","right","left"]].set_visible(False))))(),
 "P42":tablo(["Pompalama sayısı","Pompa ucundaki sıcaklık (°C)"],[["0","22"],["10","25"],["20","29"],["30","33"],["40","36"]],gen=(4.6,2.2)),
 "P44":tablo(["Evre","Yaklaşık çap (bugünkü Güneş = 1)","Yüzey rengi"],
             [["Bugünkü Güneş","1","Sarı"],["Kırmızı dev","100","Kırmızı"],["Beyaz cüce","0,01","Beyaz"]],gen=(5.6,1.8)),
 }

# ---------------------------------------------------------------- Gemini istemleri
_ISARET="Markers are small solid light-grey geometric symbols with a dark outline (star, triangle, circle, square), each placed beside the object with a thin light-grey leader line whose end touches the indicated region; use each symbol only once."
_UZAY="Use a dark navy space background band only inside the image frame; keep colours flat and clear."
GEM={
 "P01":("Three equal square panels in one row, flat textbook style, each with a dark navy space background. Panel 1: a bright young yellow-white star shining in the centre, surrounded by a thin faint flat disk of leftover dust. Panel 2: a very large, wide, loose, irregular cloud of purple and brown gas and dust filling the whole panel, with no star. Panel 3: a smaller, dense, roundish clump of gas and dust with a dull red-orange glowing centre, gas spiralling inward with curved arrows. No text, letters or numbers; leave an empty band under the panels.",["K","L","M"]),
 "P14":("Three equal panels in one row, flat textbook style, each showing the same blacksmith's iron bar held with tongs above a forge, side view, only the bar and tongs, no person's face. Panel 1: the tip of the bar glows dark red. Panel 2: the tip glows bright yellow-orange. Panel 3: the tip glows almost white with a slight bluish tint. A small thermometer icon beside each panel shows the liquid level low, middle and high respectively (no numbers). No text, letters or numbers; leave an empty band under the panels.",["1. aşama","2. aşama","3. aşama"]),
 "P15":("Single image, flat textbook style, dark navy space background: a planetary nebula seen face-on: a glowing turquoise and orange ring-shaped shell of gas expanding outward (with small outward arrows), and at the exact centre a tiny, very bright white star dot. "+_ISARET+" Place a star pointing at the tiny white central dot and a triangle pointing at the glowing ring of gas. No text, letters or numbers.",[]),
 "P16":("Single image, flat textbook style, dark navy space background: a supernova remnant: an irregular, filamentary cloud of glowing red, orange and blue gas threads spreading outward in all directions. At its exact centre, a very small bright blue-white dot with two thin opposite beams of light coming out of it and small circular arrows around it showing rapid spinning. "+_ISARET+" Place a star pointing at the small central spinning dot and a triangle pointing at the outer glowing gas filaments. No text, letters or numbers.",[]),
 "P17":("Single image, flat textbook style, dark navy space background: a black hole drawn as a perfectly black round region in the centre, surrounded by a flat, glowing orange-yellow disk of gas swirling around it (curved arrows). Some gas from a nearby blue star on the right is being pulled in a thin stream toward the disk. Background stars near the black hole look slightly stretched into arcs. No text, letters or numbers.",[]),
 "P22":("Two equal panels side by side, flat textbook diagram style, dark navy background, top view of the inner solar system drawn with thin white circular orbit lines for Mercury, Venus and Earth, with the planets as small dots. Panel 1: the Sun today is a small yellow circle at the centre, much smaller than Mercury's orbit. Panel 2: the same orbits, but the Sun is now a huge red-orange circle whose edge reaches beyond Venus's orbit; Mercury and Venus dots are not visible (inside the red sphere); Earth's dot is still just outside the red edge. No text, letters or numbers; leave an empty band under the panels.",["Bugün","Gelecekte"]),
 "P23":("Three equal panels in one row, flat textbook style, dark navy space background. Panel 1: a medium-sized yellow star. Panel 2: a very large red, puffy star taking most of the panel. Panel 3: a tiny white dot-like star alone in empty space with nothing around it. Same scale is NOT required; just clear shapes. No text, letters or numbers; leave an empty band under the panels.",["1","2","3"]),
 "P27":("Single image, flat textbook style, night sky band at the top of a simple dark hillside silhouette: the Orion constellation drawn with its typical shape: two shoulder stars on top, three equally spaced belt stars in a short straight diagonal line in the middle, two foot stars at the bottom; thin faint lines connect the stars. The upper-left shoulder star is clearly reddish-orange and the lower-right foot star is clearly bluish-white; other stars are white. "+_ISARET+" Place a star marker pointing at the reddish upper-left star and a triangle marker pointing at the bluish-white lower-right star. No text, letters or numbers.",[]),
 "P28":("Single image, flat textbook style: a simplified top-down map of a large city (grey street grid, green parks, a blue river and a coastline). Over the city, a glowing pale-blue sphere is drawn semi-transparently, exactly covering the city's area, representing a neutron star drawn at the same scale as the city. Next to the map, a small inset at the same scale shows that the Sun would be far larger than the whole image (only a tiny curved yellow edge of it visible in the corner). No text, letters or numbers.",[]),
 "P30":("Single image, flat textbook style, dark navy background: a large star-forming nebula with tall brown-orange pillars of dense gas and dust. At the tips of the pillars there are small, very dense glowing red-orange knots. To the right, a small cluster of bright blue young stars already shining. At the far left, a wide area of thin, faint, diffuse purple gas. At the bottom right corner, an empty dark area with only a few distant faint dots. "+_ISARET+" Place a star pointing at one dense glowing knot at a pillar tip, a triangle pointing at the thin diffuse purple gas, a circle pointing at the cluster of blue young stars, and a square pointing at the empty dark area. No text, letters or numbers.",[]),
 "P31":("Single scene, flat textbook style: a classroom table; a student's hand (only hand and sleeve) quickly pushes the handle of a bicycle pump many times; the outlet of the pump is closed with a finger cap. A small round dial thermometer is taped to the metal tube near the outlet, its needle moved toward the higher side (no numbers), and small wavy heat lines rise from the tube near the outlet. No text, letters or numbers.",[]),
 "P08":("Two panels side by side, flat textbook style. Panel 1: a simple winter night sky over a dark hillside, showing the Orion constellation (two shoulder stars, three belt stars in a short straight row, two foot stars, faint connecting lines); just below the belt there is a tiny fuzzy pinkish patch. "+_ISARET+" Place a star marker pointing at the tiny fuzzy patch. Panel 2: a round telescope eyepiece view (black circle frame) zoomed into that patch: a glowing pink-purple cloud of gas and dust with darker dusty lanes, and in its bright heart a tight group of four very bright young blue-white stars. No text, letters or numbers; leave an empty band under the panels.",["Çıplak gözle","Teleskopla"]),
 "P09":("Two panels side by side, flat textbook style, school lab table. Panel 1: a large fluffy ball of white cotton sitting on a small digital kitchen scale; the scale display shows a few plain bars (no digits). Panel 2: the same cotton squeezed by two hands into a tiny hard pellet about the size of a pea, sitting on the same scale; the display shows exactly the same bars as panel 1. A small ruler lies beside each scale to show the size difference. No text, letters or numbers; leave an empty band under the panels.",["Önce","Sıkıştırıldıktan sonra"]),
 "P45":("Three equal square panels in one row, flat textbook style, each a dark navy telescope photo of the same small patch of sky with the same pattern of about ten faint white background stars. Panel 1: at the centre, an ordinary faint reddish star. Panel 2: at exactly the same position, an extremely bright blue-white point of light with rays, outshining every other star in the panel. Panel 3: the bright point is gone; at the same position there is a small, faint, irregular glowing cloud of red and blue gas threads spreading outward, with a tiny dot at its centre. No text, letters or numbers; leave an empty band under the panels.",["1. fotoğraf","2. fotoğraf (1 yıl sonra)","3. fotoğraf (20 yıl sonra)"]),
 # OYSS
 "P37":("Single scene, flat textbook style, school lab: an old-style clear glass bulb lamp with a visible coiled filament, connected to a rotary dimmer switch on the table. Three small inset circles in a row above the lamp show the filament at three dimmer settings: dull red glow, orange-yellow glow, bright white glow. A small handheld infrared thermometer lies on the table. No text, letters or numbers.",[]),
 "P39":("Two equal panels side by side, flat textbook style, dark navy background. Panel 1: a black hole drawn as a perfectly black circle with a glowing orange accretion disk around it. Panel 2: a neutron star drawn as a small bright blue-white sphere spinning (circular arrows) with two narrow opposite light beams. Under each panel draw a tiny Earth at the same scale for size comparison (the neutron star is much smaller than Earth). No text, letters or numbers; leave an empty band under the panels.",["1","2"]),
 "P41":("Single image, flat textbook style: a classroom wall with a student-made poster on the life of stars, drawn as a row of pictures connected by arrows (no writing on the poster): a purple gas cloud, then a reddish clump, then a big blue star, then a huge dark-red star, then an explosion burst, then a tiny spinning dot with beams. Below the row, a second branch of pictures starts from the reddish clump: a yellow star, then a big red star, then a glowing ring with a white dot in the centre, then a tiny white dot. No text, letters or numbers.",[]),
}

# ---------------------------------------------------------------- TEST
T=[]
def t(**k): T.append(k)

# ---- v3 denetim (22.12.2026): yeni görseller

def _binlik(c,eksen="y"):
    fn,gen=c
    def f(ax):
        import matplotlib.ticker as mt
        fn(ax); (ax.yaxis if eksen=="y" else ax.xaxis).set_major_formatter(mt.FuncFormatter(lambda v,_: f"{v:,.0f}".replace(","," ")))
    return (f,gen)
CIZ["P40"]=_binlik(CIZ["P40"],"x")
def _yakit():
    def f(ax):
        for x,y,et,c,m in (([0,10,20,30],[100,67,33,0],"K yıldızı","#c62828","o"),([0,20,40,60,80,100],[100,80,60,40,20,0],"L yıldızı","#1565c0","s"),([0,20,40,60,80,100],[100,98,96,94,92,90],"M yıldızı","#2e7d32","^")):
            ax.plot(x,y,"-"+m,c=c,label=et)
        ax.set_xlim(0,104); ax.set_ylim(0,108); ax.set_xticks(range(0,101,10)); ax.grid(alpha=.3); ax.legend(fontsize=9,loc="center right")
        ax.set_xlabel("Ana evrenin başlangıcından sonra geçen süre (milyon yıl)"); ax.set_ylabel("Ana evrede kullanılacak\nyakıtın kalan kısmı (%)")
        ax.spines[["top","right"]].set_visible(False)
    return (f,(6.0,3.2))
CIZ["P71"]=_yakit()
CIZ["P72"]=tablo(["Kayıt","Yaklaşık çapı","Rengi","Ek bilgi"],
    [["K","1,4 milyon km","Sarı","Merkezinde düzenli enerji üretiyor"],["L","20 km","Mavimsi beyaz","Çevresinde süpernova kalıntısı var"],["M","140 milyon km","Kırmızı","Şişmiş, yakıtı azalmış"],["N","12 000 km","Beyaz","Çevresindeki gaz halkası dışa yayılıyor"]],gen=(6.2,2.5))
CIZ["P73"]=tablo(["Sıra","Çapı","Merkezde enerji üretimi","Evrenin adı"],
    [["1","Çok geniş, büzülmeye başlıyor","Yok","Bulutsu"],["2","Küçülüyor, merkezi ısınıyor","Yok","?"],["3","Uzun süre hemen hemen aynı","Var","Ana evredeki yıldız"],["4","Yüz katına kadar büyüyor","Var","Kırmızı dev"]],gen=(6.2,2.5))
def _anahtar():
    def f(ax):
        ax.set_xlim(0,10.4); ax.set_ylim(.2,7.6); ax.axis("off")
        S=[(2.4,6.8,"Işık yayıyor mu?"),(2.4,4.7,"Çapı Güneş'in bugünkü çapından büyük mü?"),(2.4,2.6,"Süpernovadan sonra mı kalmış?")]
        for i,(x,y,t) in enumerate(S):
            _kutu(ax,x,y,t,w=22,fs=9,fc="#fffde7",ec="#f9a825")
            sag=("Hayır","Evet","Evet")[i]; alt=("Evet","Hayır","Hayır")[i]
            ax.annotate("",(6.9,y),(4.6,y),arrowprops=dict(arrowstyle="-|>",lw=1.3)); ax.text(5.7,y+.15,sag,ha="center",fontsize=9,style="italic")
            ax.annotate("",(x,y-1.45),(x,y-.6),arrowprops=dict(arrowstyle="-|>",lw=1.3)); ax.text(x+.2,y-1.02,alt,fontsize=9,style="italic",va="center")
        for (x,y),t in zip(((8.5,6.8),(8.5,4.7),(8.5,2.6),(2.4,.8)),("1. çıkış: ?","2. çıkış: Kırmızı dev ya da kırmızı süperdev","3. çıkış: ?","4. çıkış: ?")):
            _kutu(ax,x,y,t,w=20,fs=9,fc="#e3f2fd",ec="#1565c0")
    return (f,(6.2,4.4))
CIZ["P74"]=_anahtar()
CIZ["P75"]=tablo(["Süpernova","Dünya'dan görüldüğü yıl","Dünya'ya yaklaşık uzaklığı"],
    [["K","1054","6 500 ışık yılı"],["L","1987","168 000 ışık yılı"],["M","1993","12 000 000 ışık yılı"]],gen=(5.8,2.0))
GEM["P70"]=("Two equal panels side by side, flat textbook style, plain light background, a school science table seen from the side. Panel 1: a large, fully inflated, semi-transparent red balloon resting in a simple ring stand; through its thin skin a single small shiny white marble is clearly visible lying inside at the bottom; the balloon is much larger than the marble. Panel 2: the same ring stand and table after the balloon has burst; several small torn pieces of red balloon skin are scattered outward on the table in all directions around the stand, and the same small white marble remains alone in the middle. The marble has exactly the same size in both panels. Do not draw any stars, planets, space objects, posters or people. No text, letters or numbers; leave an empty band under the panels.",["1. aşama","2. aşama"])


t(tip="sıralama-süreç",kalip="görselli",z="kolay",g="P01",
  k="Bir gök bilim dergisinin \"Yıldız nasıl doğar?\" sayfasında üç çizim karışık sırayla verilmiştir.\n\n**Çizimler yıldızın doğum sürecine göre sıralanırsa doğru dizilim hangisi olur?**",
  s=["L - M - K","M - L - K","L - K - M","K - M - L"],
  cel=[None,"M'deki yoğun ve merkezi parlayan topak, L'deki geniş gaz ve toz bulutunun büzülmesiyle oluşur; bulutsudan önce gelemez.",
       "K'deki yıldız, M'deki önyıldızın merkezinde enerji üretimi başladıktan sonra oluşur.",
       "K ışık saçan bir yıldızdır; süreç yıldızla değil gaz ve toz bulutuyla başlar."],
  coz="Yıldızlar, L'deki gibi geniş gaz ve toz bulutlarında (bulutsu) doğar. Bulutsunun bir bölümü kütle çekimiyle büzülerek M'deki gibi merkezi ısınmış bir önyıldıza dönüşür; merkezde enerji üretimi başlayınca K'deki gibi ışık saçan bir yıldız oluşur. 'M - L - K' en güçlü çeldiricidir; önyıldızı bulutsunun başlangıcı sanan öğrenciyi yakalar.")

T.append({'tip': 'grafik okuma',
 'kalip': 'grafikli',
 'z': 'kolay',
 'g': 'P71',
 'kurgu': 'KG6',
 'islev': 'Öğrenci yıldızların yakıtını tüketme sürelerini yalnız görselden alır.',
 'k': 'Bir üniversitenin bilgisayar modelinde K, L ve M yıldızlarının ana evreye aynı anda başladığı kabul edildi. Model, her yıldızın ana evrede kullanacağı yakıtın '
      'zamanla nasıl azaldığını hesapladı. Yıldızların kütleleri ise araştırmayı izleyen öğrencilere söylenmedi.\n'
      '\n'
      '**Bu yıldızların başlangıç kütleleri büyükten küçüğe nasıl sıralanır?**',
 's': ['K - L - M', 'M - L - K', 'L - K - M', 'K - M - L'],
 'cel': [None,
         'Yakıtı geç biten yıldızın kütlesini büyük sanır; büyük kütleli yıldız yakıtını daha hızlı tüketir.',
         "K'nin yakıtının 30, L'ninkinin 100 milyon yılda bittiğini ters okur; daha çabuk bitiren K'nin kütlesi daha büyüktür.",
         "M'yi L'nin önüne koyar; oysa 100 milyon yıl sonra M'nin yakıtının %90'ı durmaktadır, en yavaş tüketen M'dir."],
 'coz': "Büyük kütleli yıldızların merkezi daha sıcaktır ve yakıtlarını daha hızlı tüketirler. Grafikte K'nin yakıtı 30 milyon yılda, L'ninki 100 milyon yılda biter; "
        "M'nin yakıtının ise 100 milyon yıl sonra %90'ı kalmıştır. En hızlı tüketen en büyük kütleli olduğundan sıralama K - L - M'dir."})

t(tip="veri yorumlama",kalip="görselli",z="orta",g="P03",
  k="Ders kitabının ek bölümünde, kütleleri farklı yıldızların ana evrede yaklaşık ne kadar kaldığı tabloyla verilmiştir.\n\n**Tablodaki verilere göre hangi yargıya ulaşılır?**",
  s=["Yıldızın kütlesi arttıkça ana evrede kalma süresi kısalır.",
     "Yıldızın kütlesi arttıkça ana evrede kalma süresi uzar.",
     "Bütün yıldızlar ana evrede yaklaşık 10 milyar yıl kalır.",
     "Kütle 2 katına çıkınca ana evrede kalma süresi de 2 katına çıkar."],
  cel=[None,"Tabloda kütle 1'den 20'ye çıkarken süre 10 milyar yıldan 10 milyon yıla inmiştir.",
       "10 milyar yıl yalnız Güneş kütlesindeki yıldız için verilmiştir.",
       "Kütle 1'den 2'ye çıkınca süre 10 milyar yıldan 1,5 milyar yıla düşmüştür; artmamıştır."],
  coz="Tabloda kütle 1, 2, 5, 10 ve 20 olurken ana evrede kalma süresi sırasıyla 10 milyar, 1,5 milyar, 100 milyon, 30 milyon ve 10 milyon yıldır; kütle arttıkça süre kısalmaktadır. 'Kütle arttıkça süre uzar' çeldiricisi, büyük yıldızın daha çok yakıtı olduğu için daha uzun yaşayacağını sanan öğrenciyi yakalar.")

T.append(dict(tip="D-Y değerlendirme",kalip="görselli",z="zor",g="P06",kurgu="KG6",
 k="Gökyüzü kampında elden ele dolaşan tanılayıcı ağaçta Nisa, ilk kutudan başlayıp ifadeyi doğru buldukça D, yanlış buldukça Y okunu izliyor ve 2. çıkışa ulaşıyor. Kamp rehberi, Nisa'nın yolundaki üç ifadeden yalnız birini yanlış değerlendirdiğini söylüyor.\n\n**Nisa hangi ifadeyi yanlış değerlendirmiştir?**",
 s=["Güneş yaşamını süpernova patlamasıyla bitirir.",
 "Bütün yıldızlar bulutsuda doğar.",
 "Nötron yıldızı küçük kütleli yıldızlardan oluşur.",
 "Güneş bir gün beyaz cüceye dönüşecektir."],
 cel=[None,
 "Nisa bu ifadeye D demiştir; yıldızlar bulutsularda doğduğu için değerlendirmesi doğrudur.",
 "Nisa bu ifadeye Y demiştir; nötron yıldızı büyük kütleli yıldızlardan oluştuğu için değerlendirmesi doğrudur.",
 "Bu ifade 2. çıkışa giden yolda yoktur; Nisa ikinci kutuda D okunu izlediği için bu kutuya uğramamıştır."],
 coz="2. çıkıştan geriye gidilince yol bulunur: bulutsu ifadesi D, süpernova ifadesi D, nötron yıldızı ifadesi Y. Yıldızlar bulutsuda doğar, nötron yıldızı da küçük kütleli yıldızlardan oluşmaz; bu iki değerlendirme doğrudur. Güneş ise küçük kütleli bir yıldızdır, süpernova patlaması geçirmez. Nisa bu ifadeye D diyerek yoldan sapmıştır.",
 islev="Öğrenci ifadeleri, okları ve çıkış numaralarını yalnız görselden alır."))

T.append({'tip': 'hata bulma',
 'kalip': 'görselli',
 'z': 'orta',
 'g': 'P07',
 'k': 'Performans görevi için "Güneş\'in yaşam öyküsü" afişi hazırlayan Kerem, Güneş\'in geçireceği evreleri sırayla çizip oklarla birleştirdi.\n'
      '\n'
      "**Kerem'in afişindeki hata için aşağıdakilerden hangisi söylenebilir?**",
 's': ['Kırmızı devden sonra gezegenimsi bulutsu ve beyaz cüce gelmelidir.',
       "Güneş'ten sonra kırmızı dev yerine kırmızı süperdev gelmelidir.",
       'Afişin başına kara delik konmalı, Güneş en sona alınmalıdır.',
       'Afişte hata yoktur; Güneş yaşamını kara delik olarak bitirir.'],
 'cel': [None,
         'Kırmızı süperdev büyük kütleli yıldızların evresidir; Güneş gibi küçük kütleli yıldız kırmızı deve dönüşür.',
         'Kara delik bir son evredir; yaşam öyküsünün başında yer alamaz.',
         "Kara delik, kütlesi çok büyük yıldızların son evresidir; Güneş'in kütlesi bunun için çok küçüktür."],
 'coz': 'Güneş küçük kütleli bir yıldızdır: kırmızı dev evresinden sonra dış katmanlarını uzaya atarak gezegenimsi bulutsu oluşturur, geriye beyaz cüce kalır. Süpernova '
        "ve kara delik ise büyük kütleli yıldızların yaşamında görülür. Afişte ilk iki evre doğrudur; 'kırmızı süperdev gelmelidir' çeldiricisi, iki yolun evrelerini "
        'karıştıran öğrenciyi yakalar.'})

t(tip="karşılaştırma",kalip="görselli",z="zor",g="P10",
  k="Elif, küçük ve büyük kütleli yıldızların yaşam süreçlerini karşılaştırmak için bir Venn şeması hazırladı.\n\n**Elif'in şemasında yanlış bölüme yazılmış kavram hangisidir?**",
  s=["Süpernova","Bulutsu","Önyıldız","Gezegenimsi bulutsu"],
  cel=[None,"Bütün yıldızlar bulutsuda doğar; bulutsu iki yolda da ortaktır.",
       "Küçük ve büyük kütleli yıldızların ikisi de önyıldız evresinden geçer.",
       "Gezegenimsi bulutsu yalnız küçük kütleli yıldızların yaşamında görülür; doğru bölümdedir."],
  coz="Venn şemasının kesişimine iki yolda da görülen evreler yazılmalıdır. Bulutsu ve önyıldız iki yolda da ortaktır. Süpernova ise yalnız büyük kütleli yıldızların yaşamında görülür; kesişimde değil, yalnız büyük kütleli yıldız bölümünde olmalıdır. 'Gezegenimsi bulutsu' çeldiricisi, gezegenimsi bulutsu ile süpernovayı aynı tür olay sanan öğrenciyi yakalar.")

t(tip="veri yorumlama",kalip="grafikli",z="orta",g="P11",
  k="Bir bilgisayar modeli, büzülmekte olan bir önyıldızın merkez sıcaklığının zamanla nasıl değiştiğini hesapladı. Merkezde enerji üretimi başladığında önyıldız artık bir yıldız sayılır.\n\n**Çizgi grafiğine göre bu önyıldız, büzülme başladıktan yaklaşık kaç milyon yıl sonra yıldız olur?**",
  s=["40","10","20","30"],
  cel=[None,"10 milyon yılda merkez sıcaklığı yalnız 2,5 milyon °C'dir; enerji üretimi için gereken değerin çok altındadır.",
       "20 milyon yılda sıcaklık 4,5 milyon °C'dir.",
       "30 milyon yılda sıcaklık 7 milyon °C'dir; kesikli çizgiye henüz ulaşmamıştır."],
  coz="Grafikte kesikli çizgi, merkezde enerji üretiminin başladığı yaklaşık 10 milyon °C'yi gösterir. Merkez sıcaklığı bu değere 40 milyon yılda ulaşmıştır; bu nedenle önyıldız yaklaşık 40 milyon yıl sonra yıldız olur. 30 milyon yıl en güçlü çeldiricidir; sıcaklığın arttığını görüp çizgiye ulaşıp ulaşmadığını denetlemeyen öğrenciyi yakalar.")

t(tip="kural uygulama",kalip="görselli",z="zor",g="P12",
  k="Bir gök bilimci, başlangıç kütleleri farklı A, B, C ve D yıldızlarını, yaşamlarının sonunda neye dönüşeceklerini gösteren basitleştirilmiş bir şema üzerine yerleştirdi.\n\n**Şemaya göre hangi yıldızlar yaşamlarının sonunda beyaz cüceye dönüşür?**",
  s=["A ve B","Yalnız A","A, B ve C","C ve D"],
  cel=[None,"B'nin kütlesi Güneş'inkinden büyük olsa da 8 sınırının altındadır; o da beyaz cüce olur.",
       "C, 8 ile 20 arasındadır ve nötron yıldızına dönüşür.",
       "C nötron yıldızı, D kara delik olur; beyaz cüce olanlar sınırın altındaki A ve B'dir."],
  coz="Şemada 8 Güneş kütlesinden küçük yıldızlar beyaz cüce, 8 ile 20 arasındakiler nötron yıldızı, 20'den büyükler kara delik olur. A ve B 8 sınırının solundadır; ikisi de beyaz cüceye dönüşür. 'Yalnız A' en güçlü çeldiricidir; yalnız Güneş'e yakın kütleli yıldızların beyaz cüce olacağını düşünen öğrenciyi yakalar.")

t(tip="gözlem yorumlama",kalip="grafikli",z="orta",g="P13",
  k="Bir gözlemevindeki ekip, uzak bir galakside sönük bir yıldızın parlaklığını 100 gün boyunca izledi.\n\n**Çizgi grafiğindeki değişim, ekibin hangi olayı gözlemlediğini gösterir?**",
  s=["Büyük kütleli bir yıldızın süpernova patlaması","Bir bulutsunun büzülerek önyıldıza dönüşmesi",
     "Bir beyaz cücenin yavaşça soğuması","Bir yıldızın kırmızı deve dönüşmeye başlaması"],
  cel=[None,"Önyıldız oluşumu milyonlarca yıl süren yavaş bir süreçtir; birkaç günde yüzlerce kat parlama olmaz.",
       "Beyaz cücenin soğuması çok yavaştır ve parlaklıkta ani bir artış oluşturmaz.",
       "Kırmızı deve dönüşüm de çok uzun sürelidir; birkaç gün içinde yüzlerce kat parlama görülmez."],
  coz="Grafikte yıldızın parlaklığı 10. ile 15. gün arasında birden yaklaşık 950 katına çıkmış, ardından haftalar içinde yavaş yavaş azalmıştır. Bu kadar kısa sürede oluşan büyük parlama, büyük kütleli bir yıldızın süpernova olarak patlamasına özgüdür. Diğer seçeneklerdeki olaylar milyonlarca yıl süren yavaş değişimlerdir.")

t(tip="model-benzetme",kalip="görselli",z="kolay",g="P14",
  k="Bir demirci ustası, ocakta ısıttığı demir çubuğun ucunun renginin değiştiğini fark etti. Yanındaki termometre simgesi her aşamada çubuğun ne kadar sıcak olduğunu gösteriyor.\n\n**Demircinin gözlemi, yıldızlarla ilgili hangi bilgiyi modellemeye uygundur?**",
  s=["Kırmızı yıldızların yüzey sıcaklığı, beyaz ve mavimsi yıldızlarınkinden düşüktür.",
     "Kırmızı yıldızlar, beyaz yıldızlardan daha sıcaktır.",
     "Yıldızın rengi ile sıcaklığı arasında bir ilişki yoktur.",
     "Bütün yıldızlar zamanla kırmızıdan beyaza dönüşür."],
  cel=[None,"Gözlemde en düşük sıcaklıkta kırmızı, en yüksek sıcaklıkta beyaz-mavimsi renk görülmüştür.",
       "Termometre simgesi her renk değişiminde farklı sıcaklık göstermektedir; ilişki açıktır.",
       "Model yalnız renk ile sıcaklık ilişkisini gösterir; yıldızların zaman içinde hangi renge döndüğünü göstermez."],
  coz="Demir çubuk ısındıkça rengi koyu kırmızıdan sarı-turuncuya, en sonunda beyaz-mavimsiye dönmüş; termometre de her aşamada daha yüksek sıcaklık göstermiştir. Yıldızlarda da yüzey sıcaklığı düşük olanlar kırmızı, yüksek olanlar beyaz ve mavi görünür. 'Bütün yıldızlar zamanla kırmızıdan beyaza dönüşür' çeldiricisi, modelin gösterdiği ilişkiyi bir yaşam sürecine dönüştüren öğrenciyi yakalar.")

t(tip="gözlem yorumlama",kalip="görselli",z="orta",g="P15",
  k="Uzay teleskobunun çektiği bir görüntüde, halka biçiminde parlayan bir gaz kabuğu ve bu kabuğun tam ortasında çok küçük, parlak bir yıldız görülüyor.\n\n**Görüntüde yıldız ve üçgen işaretleriyle gösterilen gök cisimleri sırasıyla hangisidir?**",
  s=["Beyaz cüce - Gezegenimsi bulutsu","Nötron yıldızı - Süpernova kalıntısı","Önyıldız - Bulutsu","Kara delik - Gezegenimsi bulutsu"],
  cel=[None,"Süpernova kalıntısı düzenli bir halka değil, düzensiz ipliksi bir bulut biçimindedir; merkezde ışın saçan, hızla dönen bir cisim bulunur.",
       "Bulutsudaki önyıldız merkezden ısınan yoğun bir topaktır; gaz dışa doğru genişlemez, içe doğru büzülür.",
       "Kara delik ışık yaymaz; görüntüde merkezdeki cisim parlak beyaz renktedir."],
  coz="Küçük kütleli bir yıldız kırmızı dev evresinin sonunda dış katmanlarını uzaya atar; dışa doğru genişleyen bu parlak gaz kabuğuna gezegenimsi bulutsu denir (üçgen). Ortada kalan küçük, sıcak ve parlak çekirdek beyaz cücedir (yıldız). 'Kara delik - Gezegenimsi bulutsu' çeldiricisi, merkezdeki cismin küçüklüğüne bakıp parlak olduğunu gözden kaçıran öğrenciyi yakalar.")

t(tip="gözlem yorumlama",kalip="görselli",z="zor",g="P16",
  k="Gök bilimciler, yaklaşık bin yıl önce gökyüzünde birden parlayan bir yıldızın bulunduğu bölgeyi teleskopla incelediler. Görüntüde dışa doğru saçılmış düzensiz gaz iplikleri ve merkezde, iki yöne ışın gönderen, hızla dönen çok küçük bir cisim görülüyor.\n\n**Bu bölgeyle ilgili hangisi doğrudur?**",
  s=["Yıldız işaretli cisim nötron yıldızıdır; bölge büyük kütleli bir yıldızın süpernova kalıntısıdır.",
     "Yıldız işaretli cisim beyaz cücedir; bölge küçük kütleli bir yıldızın gezegenimsi bulutsusudur.",
     "Yıldız işaretli cisim önyıldızdır; bölgede yeni bir yıldız doğmaktadır.",
     "Üçgen işaretli gaz iplikleri, büzülmekte olan bir bulutsudur."],
  cel=[None,"Gezegenimsi bulutsu düzenli bir kabuk biçimindedir ve merkezdeki beyaz cüce ışın saçarak hızla dönmez; ayrıca ani parlama süpernovaya işaret eder.",
       "Bölgedeki gaz içe doğru büzülmüyor, dışa doğru saçılıyor; bu yıldız doğumunu değil, bir yıldızın ölümünü gösterir.",
       "Gaz iplikleri dışa doğru saçılmaktadır; büzülme değil, patlama sonrası genişleme görülür."],
  coz="Bin yıl önce gökyüzünde birden görülen parlama bir süpernovaya işaret eder; dışa saçılmış düzensiz gaz iplikleri patlamanın kalıntısıdır. Merkezdeki çok küçük, hızla dönen ve ışın gönderen cisim, büyük kütleli yıldızın çöken çekirdeğinden oluşan nötron yıldızıdır. Beyaz cüce seçeneği en güçlü çeldiricidir; iki cisim de küçük ve parlaktır, ancak beyaz cüce süpernovadan değil, gezegenimsi bulutsudan geride kalır.")

t(tip="neden-sonuç",kalip="görselli",z="orta",g="P17",
  k="Bir bilim merkezindeki çizimde, çevresinde parlak bir gaz diski dönen, ortası tamamen siyah bir gök cismi gösteriliyor. Yakındaki mavi bir yıldızdan kopan gaz da bu diske doğru akıyor.\n\n**Çizimdeki gök cisminin ortasının tamamen siyah görünmesinin nedeni hangisidir?**",
  s=["Kütle çekimi o kadar güçlüdür ki ışık bile ondan kaçamaz.","Yüzeyi çok soğuduğu için hiç ışık yaymaz.",
     "İçi boş olduğu için ışığı geçirir.","Yakınındaki mavi yıldızın gölgesinde kalmıştır."],
  cel=[None,"Soğuyarak sönükleşmek beyaz cücelerin uzun süreçteki durumudur; kara deliğin siyahlığı çekimin ışığı tutmasından kaynaklanır.",
       "Kara delik boş değildir; çok büyük kütle çok küçük bir bölgede toplanmıştır.",
       "Uzayda bir yıldız başka bir yıldızın üzerine bu biçimde gölge düşürmez; çizimdeki gaz da parlaktır."],
  coz="Kütlesi çok büyük yıldızların çekirdeği süpernovadan sonra çökerek kara deliği oluşturur. Kara deliğin kütle çekimi o kadar güçlüdür ki ışık bile ondan kaçamaz; bu nedenle ortası siyah görünür. Çevresindeki gaz diski ise kara deliğe doğru dönerek ısınan ve parlayan maddedir. 'Yüzeyi soğuduğu için' çeldiricisi, kara deliği sönmüş bir yıldız sanan öğrenciyi yakalar.")

t(tip="sıralama-süreç",kalip="görselli",z="orta",g="P18",
  k="Rol oynama etkinliği için dört öğrenciye büyük kütleli bir yıldızın yaşamındaki evrelerin çizimleri dağıtıldı. Öğrenciler çizimlerini numaralarıyla tahtaya astı.\n\n**Çizimler yıldızın yaşamındaki sıraya göre dizilirse doğru sıralama hangisi olur?**",
  s=["2 - 4 - 1 - 3","4 - 2 - 1 - 3","2 - 1 - 4 - 3","2 - 4 - 3 - 1"],
  cel=[None,"4'teki kırmızı süperdev, 2'deki büyük kütleli yıldızın şişmesiyle oluşur; ondan önce gelemez.",
       "Süpernova (1), yıldızın kırmızı süperdev (4) evresinden sonra gerçekleşir.",
       "Kara delik (3), süpernovadan (1) sonra geride kalan çekirdekten oluşur; patlamadan önce gelemez."],
  coz="Büyük kütleli yıldız (2) yakıtı azalınca şişerek kırmızı süperdeve (4) dönüşür. Ardından süpernova olarak patlar (1) ve kütlesi çok büyükse geride kara delik (3) kalır. '2 - 4 - 3 - 1' en güçlü çeldiricisidir; kara deliğin patlamaya yol açtığını sanan öğrenciyi yakalar.")

t(tip="veriye dayalı akıl yürütme",kalip="görselli",z="zor",g="P19",
  k="Avcı takımyıldızındaki Betelgeuse, yaşamının sonuna yaklaşmış bir kırmızı süperdevdir. Bilim insanları onun bir gün süpernova olarak patlayacağını öngörüyor. Seda, Betelgeuse ve Rigel ile ilgili bilgileri tabloya aktardı.\n\n**Tablodaki bilgilere göre Betelgeuse bugün patlasaydı bu patlama Dünya'dan ne zaman görülebilirdi?**",
  s=["Yaklaşık 550 yıl sonra","Hemen, aynı anda","Yaklaşık 8 dakika sonra","Yaklaşık 860 yıl sonra"],
  cel=[None,"Işık çok hızlıdır ama sonsuz hızlı değildir; 550 ışık yılı uzaklıktan gelen ışığın Dünya'ya ulaşması 550 yıl sürer.",
       "8 ışık dakikası Güneş'in uzaklığıdır.",
       "860 ışık yılı Rigel'in uzaklığıdır."],
  coz="Işık yılı, ışığın bir yılda aldığı yoldur. Betelgeuse yaklaşık 550 ışık yılı uzakta olduğuna göre ondan çıkan ışığın Dünya'ya ulaşması yaklaşık 550 yıl sürer. Bu nedenle bugün olan bir patlama ancak yaklaşık 550 yıl sonra görülür; tersine, bugün gördüğümüz Betelgeuse aslında yaklaşık 550 yıl önceki hâlidir. 'Hemen' çeldiricisi, ışığın yol almasının zaman gerektirdiğini düşünmeyen öğrenciyi yakalar.")

T.append({'tip': 'ölçek kurma',
 'kalip': 'görselli',
 'z': 'kolay',
 'g': 'P20',
 'kurgu': 'KG12',
 'islev': 'Öğrenci gök cisimlerinin çaplarını yalnız görselden alır.',
 'k': "Müzedeki gök cisimleri panosunu gören Lara, okulunda aynı ölçekte bir sergi kurmak istiyor. Bugünkü Güneş'i 140 cm çapında bir pilates topuyla gösterecek; buna "
      "göre modelinde 1 cm, gerçekte 10 000 km'ye karşılık geliyor.\n"
      '\n'
      "**Lara'nın bu ölçeğe uygun seçeceği cisim hangisidir?**",
 's': ['Beyaz cüce için 1,2 cm çapında bir bilye',
       'Beyaz cüce için 12 cm çapında bir top',
       'Nötron yıldızı için 2 cm çapında bir ceviz',
       'Kırmızı dev için 14 m çapında bir çadır'],
 'cel': [None,
         "12 000'i 10 000 yerine 1000'e böler; 12 000 : 10 000 = 1,2 cm'dir.",
         "20 km'yi 10 000'e bölmek yerine küçültmeden aktarır; bu ölçekte nötron yıldızı 0,002 cm olur, gözle görülemez.",
         "140 000 000 : 10 000 = 14 000 cm bulur ama bunu 14 m sanır; 14 000 cm, 140 m'dir."],
 'coz': "Panodaki her çap 10 000 km'ye bölünür. Beyaz cüce 12 000 : 10 000 = 1,2 cm olur ve bilyeyle gösterilebilir. Kırmızı dev evresindeki Güneş 140 000 000 : 10 000 "
        '= 14 000 cm = 140 m, nötron yıldızı 20 : 10 000 = 0,002 cm çıkar; bu ikisi için önerilen cisimler ölçeğe uymaz.'})

t(tip="veri yorumlama",kalip="görselli",z="kolay",g="P21",
  k="Bir planetaryum gösterisinde, Güneş'in yaşamı bir zaman çizelgesiyle anlatıldı. Kırmızı çizgi bugünü göstermektedir.\n\n**Zaman çizelgesine göre Güneş'in ana evresinin bitmesine yaklaşık ne kadar süre vardır?**",
  s=["5,4 milyar yıl","4,6 milyar yıl","10 milyar yıl","14,6 milyar yıl"],
  cel=[None,"4,6 milyar yıl, Güneş'in oluşumundan bugüne geçen süredir.",
       "10 milyar yıl, ana evrenin toplam süresidir; bunun bir bölümü geçmiştir.",
       "Bu değer geçen süre ile toplam ana evre süresinin toplanmasıyla bulunur; anlamlı değildir."],
  coz="Çizelgede ana evre 0'dan yaklaşık 10 milyar yıla kadar sürmekte, bugün ise 4,6 milyar yıl çizgisinde gösterilmektedir. Kalan süre 10 - 4,6 = 5,4 milyar yıldır. 4,6 milyar yıl en güçlü çeldiricidir; kırmızı çizginin geçen süreyi gösterdiğini fark etmeyen öğrenciyi yakalar.")

t(tip="gözlem yorumlama",kalip="görselli",z="zor",g="P22",
  k="Bir belgeselde Güneş'in bugünkü hâli ile gelecekte geçireceği bir evredeki hâli iç gezegenlerin yörüngeleriyle birlikte çizildi.\n\n**Çizime göre Güneş'in gelecekteki bu evresiyle ilgili hangisi söylenebilir?**",
  s=["Güneş kırmızı deve dönüşmüş, çapı Merkür ve Venüs'ün yörüngelerini içine alacak kadar büyümüştür.",
     "Güneş beyaz cüceye dönüşmüş, çapı Dünya kadar küçülmüştür.",
     "Güneş süpernova olarak patlamış, bütün gezegenleri yok etmiştir.",
     "Güneş kırmızı süperdeve dönüşmüş, ardından nötron yıldızı olacaktır."],
  cel=[None,"Çizimde Güneş küçülmemiş, Venüs'ün yörüngesini aşacak kadar büyümüştür.",
       "Çizimde Dünya'nın noktası hâlâ görünmektedir; ayrıca Güneş süpernova olacak kütlede değildir.",
       "Kırmızı süperdev ve nötron yıldızı büyük kütleli yıldızların evreleridir; Güneş küçük kütlelidir."],
  coz="Gelecekteki çizimde Güneş kırmızı-turuncu renkte ve kenarı Venüs'ün yörüngesini aşacak kadar büyüktür; Merkür ve Venüs görünmemektedir. Bu, Güneş'in kırmızı dev evresine geçtiğini gösterir. 'Kırmızı süperdev' çeldiricisi, çizimdeki büyümeyi görüp Güneş'in küçük kütleli olduğunu unutan öğrenciyi yakalar.")

t(tip="eksik evre bulma",kalip="görselli",z="kolay",g="P23",
  k="Fen öğretmeni, Güneş gibi küçük kütleli bir yıldızın yaşamındaki bazı evreleri sırasıyla çizdi; ancak 2 ve 3 numaralı çizimler arasındaki bir evreyi göstermedi.\n\n**Öğretmenin 2 ile 3 arasına koymadığı evre hangisidir?**",
  s=["Gezegenimsi bulutsu","Süpernova","Önyıldız","Kırmızı süperdev"],
  cel=[None,"Süpernova büyük kütleli yıldızların yaşamında görülür; küçük kütleli yıldız patlamaz.",
       "Önyıldız, yıldızın doğumundan önceki evredir; kırmızı devden sonra gelmez.",
       "Kırmızı süperdev büyük kütleli yıldızların evresidir."],
  coz="Çizimde 1 sarı yıldızı (ana evre), 2 kırmızı devi, 3 ise tek başına kalmış küçük beyaz cüceyi göstermektedir. Kırmızı dev, dış katmanlarını uzaya atarak gezegenimsi bulutsu oluşturur; ortada kalan çekirdek beyaz cücedir. Bu nedenle eksik evre gezegenimsi bulutsudur. 'Süpernova' çeldiricisi, her yıldızın yaşamının patlamayla bittiğini sanan öğrenciyi yakalar.")

t(tip="sınıflandırma",kalip="görselli",z="kolay",g="P24",
  k="Yapılandırılmış grid etkinliğinde öğrencilerden, yalnız büyük kütleli yıldızların yaşamında görülen kavramları bulmaları istendi.\n\n**Griddeki kavramlardan hangileri yalnız büyük kütleli yıldızların yaşamında görülür?**",
  s=["2, 4, 7 ve 9","1, 5, 7 ve 9","2, 3, 6 ve 8","3, 4, 6 ve 7"],
  cel=[None,"Bulutsu (1) ve önyıldız (5) bütün yıldızların doğumunda görülür.",
       "Beyaz cüce (3), gezegenimsi bulutsu (6) ve kırmızı dev (8) küçük kütleli yıldızlara özgüdür.",
       "Beyaz cüce (3) ve gezegenimsi bulutsu (6) küçük kütleli yıldızların evreleridir."],
  coz="Kırmızı süperdev (2), süpernova (4), nötron yıldızı (7) ve kara delik (9) yalnız büyük kütleli yıldızların yaşamında görülür. Bulutsu ve önyıldız bütün yıldızlarda ortaktır; kırmızı dev, gezegenimsi bulutsu ve beyaz cüce ise küçük kütleli yıldızlara özgüdür. '2, 3, 6 ve 8' çeldiricisi, kırmızı dev ile kırmızı süperdevi aynı yola koyan öğrenciyi yakalar.")

t(tip="kavram ilişkilendirme",kalip="görselli",z="zor",g="P25",
  k="Yıldızların yaşamını kavram haritasıyla özetleyen Arda, haritadaki üç kutuyu harflerle bıraktı.\n\n**Kavram haritasında K, L ve M yerine sırasıyla hangi kavramlar yazılmalıdır?**",
  s=["Küçük kütleli yıldız - Gezegenimsi bulutsu - Kırmızı süperdev",
     "Küçük kütleli yıldız - Süpernova - Kırmızı dev",
     "Büyük kütleli yıldız - Gezegenimsi bulutsu - Kırmızı süperdev",
     "Küçük kütleli yıldız - Kırmızı süperdev - Gezegenimsi bulutsu"],
  cel=[None,"Kırmızı devden sonra süpernova değil gezegenimsi bulutsu gelir; M ise büyük kütleli yıldızın kırmızı süperdev evresidir.",
       "K'ye giden ok 'kütlesi küçükse' biçimindedir; büyük kütleli yıldız haritanın alt kolunda zaten yazılıdır.",
       "L ve M ters yazılmıştır; kırmızı süperdev büyük kütleli yıldızın koluna aittir."],
  coz="Önyıldızdan çıkan üst kol 'kütlesi küçükse' diye etiketlenmiştir; K küçük kütleli yıldızdır. Bu yolda kırmızı devden sonra gezegenimsi bulutsu (L) ve beyaz cüce gelir. Alt kolda büyük kütleli yıldız süpernovadan önce kırmızı süperdeve (M) dönüşür. D seçeneği en güçlü çeldiricidir; doğru kavramları bulup yanlış kollara yerleştiren öğrenciyi yakalar.")

t(tip="neden-sonuç",kalip="görselli",z="zor",g="P26",
  k="Bilim insanları, vücudumuzdaki demirin ve Dünya'daki birçok ağır elementin çok önceden yaşamış yıldızlardan geldiğini söylüyor. Bir bilim dergisi bu düşünceyi bir döngü şemasıyla anlatıyor.\n\n**Döngü şemasına göre Güneş Sistemi'ndeki ağır elementlerin kaynağı hangisidir?**",
  s=["Güneş Sistemi oluşmadan önce süpernova olarak patlamış büyük kütleli yıldızlar",
     "Güneş'in bugün ana evrede ürettiği enerji",
     "Gelecekte Güneş'ten oluşacak beyaz cüce",
     "Dünya'nın içinde kendiliğinden oluşan yeni elementler"],
  cel=[None,"Güneş bugün ana evrededir; şemaya göre ağır elementleri uzaya saçan olay süpernova patlamasıdır.",
       "Beyaz cüce gelecekte oluşacaktır; Güneş Sistemi'nin bugün sahip olduğu elementlerin kaynağı olamaz.",
       "Şemada elementlerin yıldızlarda oluşup süpernovayla uzaya saçıldığı gösterilmektedir; Dünya'nın içinde oluşmaz."],
  coz="Döngüde büyük kütleli yıldızlar kırmızı süperdeve dönüşür, süpernova olarak patlar ve demir gibi ağır elementleri uzaya saçar. Bu elementler yeni gaz ve toz bulutlarına karışır; yeni yıldızlar ve gezegenler bu bulutlarda oluşur. Güneş Sistemi de böyle bir buluttan oluştuğu için ağır elementler, ondan önce patlamış yıldızlardan gelir. 'Gelecekteki beyaz cüce' çeldiricisi, döngüde zaman sırasını gözden kaçıran öğrenciyi yakalar.")

t(tip="karşılaştırma",kalip="görselli",z="kolay",g="P27",
  k="Kış gecesi Avcı takımyıldızını gözleyen Mert, takımyıldızdaki iki parlak yıldızın renklerinin farklı olduğunu fark etti ve bu yıldızları işaretledi.\n\n**Mert'in işaretlediği yıldızlar için hangisi söylenebilir?**",
  s=["Üçgen işaretli yıldızın yüzey sıcaklığı, yıldız işaretli olanınkinden yüksektir.",
     "Yıldız işaretli yıldızın yüzey sıcaklığı, üçgen işaretli olanınkinden yüksektir.",
     "İki yıldız aynı takımyıldızda olduğu için yüzey sıcaklıkları eşittir.",
     "Kırmızımsı renk, yıldızın Dünya'ya çok yakın olduğunu gösterir."],
  cel=[None,"Kırmızı renk, düşük yüzey sıcaklığını gösterir; mavimsi beyaz yıldız daha sıcaktır.",
       "Aynı takımyıldızda görünen yıldızların sıcaklıkları birbirinden çok farklı olabilir; renkleri de bunu gösterir.",
       "Yıldızın rengi uzaklığını değil, yüzey sıcaklığını gösterir."],
  coz="Yıldızın rengi yüzey sıcaklığıyla ilişkilidir: kırmızımsı yıldızlar daha soğuk, mavimsi beyaz yıldızlar daha sıcaktır. Yıldız işaretli kırmızımsı yıldızın (Betelgeuse) yüzeyi, üçgen işaretli mavimsi beyaz yıldızınkinden (Rigel) daha soğuktur. 'Aynı takımyıldızda olduğu için eşittir' çeldiricisi, takımyıldızdaki yıldızları birbirine benzer sanan öğrenciyi yakalar.")

T.append({'tip': 'karşılaştırma',
 'kalip': 'görselli',
 'z': 'kolay',
 'g': 'P28',
 'k': "Bilim şenliğindeki bir posterde, nötron yıldızı aynı ölçekte bir büyük şehrin haritası üzerine yerleştirilmiş, köşede de aynı ölçekteki Güneş'in yalnız küçük bir "
      'kenarı gösterilmiştir.\n'
      '\n'
      '**Çizimdeki karşılaştırmaya göre nötron yıldızı için hangisi söylenebilir?**',
 's': ['Çapı yaklaşık bir büyük şehir kadardır.', "Çapı Güneş'inkine eşittir.", "Çapı Güneş'inkinden çok büyüktür.", 'Çapı bir gezegen kadardır.'],
 'cel': [None,
         "Çizimde Güneş'in yalnız küçük bir kenarı sığabilmiştir; Güneş nötron yıldızından çok büyüktür.",
         'Nötron yıldızı şehrin haritasına sığmaktadır; Güneş ise görüntünün tamamından büyüktür.',
         'Nötron yıldızı bir şehrin alanını kaplayacak büyüklüktedir; gezegenler çok daha büyüktür.'],
 'coz': 'Çizimde nötron yıldızı tam olarak bir büyük şehrin haritasını kaplamaktadır; aynı ölçekteki Güneş ise o kadar büyüktür ki yalnız küçük bir kenarı görülebilir. '
        "Nötron yıldızı, büyük kütleli bir yıldızın çöken çekirdeğinden oluşur ve çok küçük bir hacimde çok büyük kütle taşır. 'Bir gezegen kadardır' çeldiricisi, "
        'nötron yıldızını Dünya büyüklüğündeki beyaz cüceyle karıştıran öğrenciyi yakalar.'})

t(tip="gözlem yorumlama",kalip="görselli",z="zor",g="P30",
  k="James Webb Uzay Teleskobu'nun çektiği bir bulutsu görüntüsünde dört bölge işaretlenmiştir.\n\n**Görüntüde yeni yıldızların oluşmakta olduğu bölge hangi işaretle gösterilmiştir?**",
  s=["Yıldız","Üçgen","Daire","Kare"],
  cel=[None,"Üçgen seyrek ve dağınık gazı gösterir; yıldız oluşumu için gazın büzülerek yoğunlaşması gerekir.",
       "Daire zaten ışık saçan genç mavi yıldızları gösterir; bu yıldızlar oluşumunu tamamlamıştır.",
       "Kare boş ve karanlık bir bölgeyi gösterir; orada yıldız oluşturacak gaz yoktur."],
  coz="Yıldızlar, bulutsudaki gaz ve tozun kütle çekimiyle büzülerek yoğunlaştığı yerlerde oluşur. Sütunların ucundaki yoğun, kızıl parlayan topaklar büzülmekte olan önyıldızlardır; bu bölge yıldızla işaretlenmiştir. Daire en güçlü çeldiricidir; genç yıldızlar yıldız oluşumunun ürünüdür, ancak oluşum orada sona ermiştir.")

t(tip="model-benzetme",kalip="görselli",z="orta",g="P31",
  k="Burak, ucu kapalı bir bisiklet pompasını hızla ve defalarca pompaladı. Pompanın ucuna bantladığı termometrenin ibresi yükseldi ve pompanın ucu ısındı.\n\n**Burak'ın gözlemi yıldızların yaşamındaki hangi olayı modellemeye uygundur?**",
  s=["Bulutsudaki gazın büzülerek önyıldızın merkezini ısıtması","Süpernova patlamasında maddenin uzaya saçılması",
     "Kırmızı devin dış katmanlarını uzaya atması","Beyaz cücenin zamanla soğuması"],
  cel=[None,"Süpernovada madde sıkışmaz, dışa doğru saçılır; pompada ise hava sıkıştırılmaktadır.",
       "Dış katmanların atılması genişlemedir; modelde gaz sıkıştırılıp ısınmaktadır.",
       "Modelde sıcaklık artmaktadır; beyaz cücenin soğuması sıcaklığın azalmasıdır."],
  coz="Pompada hava sıkıştırıldıkça ısınmaktadır. Bulutsuda da gaz ve toz kütle çekimiyle büzülüp sıkıştıkça ısınır; önyıldızın merkezi yeterince ısınınca enerji üretimi başlar ve yıldız doğar. 'Beyaz cücenin soğuması' çeldiricisi, modelde sıcaklığın arttığını değil yalnız değiştiğini fark eden öğrenciyi yakalar.")

T.append({'tip': 'sınıflandırma',
 'kalip': 'görselli',
 'z': 'kolay',
 'g': 'P72',
 'kurgu': 'KG8',
 'islev': 'Öğrenci gök cisimlerinin çap, renk ve çevre bilgisini yalnız görselden alır.',
 'k': 'Yıldızların yaşamını anlatan kısa bir film hazırlayan Defne, tek bir yıldızın farklı zamanlardaki hâllerini arka arkaya gösterecek. Elinde dört ayrı gök cismine '
      'ait gözlem kayıtları var; bunlardan biri filmdeki yıldızın yaşamında hiçbir zaman görülmez.\n'
      '\n'
      "**Defne'nin filmine hangi kayıt <u>alınmamalıdır</u>?**",
 's': ['L', 'K', 'M', 'N'],
 'cel': [None,
         'Sarı yıldızı ayırır; K, küçük kütleli bir yıldızın ana evredeki hâlidir ve M ile N bu yıldızın sonraki evreleridir.',
         "Büyüklüğü nedeniyle M'yi ayırır; küçük kütleli bir yıldız da yakıtı azalınca yaklaşık yüz katına şişerek kırmızı dev olur.",
         "Küçüklüğü nedeniyle N'yi ayırır; Dünya büyüklüğündeki bu cisim, gaz halkasının ortasında kalan beyaz cücedir."],
 'coz': 'K ana evredeki sarı yıldız, M şişmiş kırmızı dev, N ise dışa yayılan gaz halkasının (gezegenimsi bulutsu) ortasında kalan beyaz cücedir; üçü küçük kütleli tek '
        'bir yıldızın ardışık hâlleri olabilir. L, 20 km çapıyla süpernovadan sonra kalan nötron yıldızıdır; süpernova yalnız büyük kütleli yıldızlarda görülür.'})

t(tip="hipotez sınama",kalip="görselli",z="zor",g="P33",
  k="Ozan, \"Bir yıldız gökyüzünde ne kadar parlak görünüyorsa yüzey sıcaklığı o kadar yüksektir.\" hipotezini kurdu ve üç yıldızın bilgilerini tabloya aktardı.\n\n**Ozan'ın tablosundaki veriler hipotez için ne gösterir?**",
  s=["Hipotezi desteklemez; en sıcak yıldız (L) uzak olduğu için en sönük görünmektedir.",
     "Hipotezi destekler; en parlak görünen yıldız en sıcak olandır.",
     "Hipotezi destekler; kırmızı yıldızlar her zaman en parlak görünür.",
     "Hipotez hakkında bilgi vermez; çünkü tabloda renk bilgisi yoktur."],
  cel=[None,"En parlak görünen K'dir, ancak yüzey sıcaklığı en düşük olan da K'dir (3 500 °C).",
       "K yakın olduğu için parlak görünür; kırmızı yıldızların hep parlak göründüğünü gösteren bir veri yoktur.",
       "Tabloda renk sütunu bulunmaktadır."],
  coz="Tabloda en parlak görünen K'nin sıcaklığı 3 500 °C ile en düşük, en sönük görünen L'nin sıcaklığı 20 000 °C ile en yüksektir; veriler hipotezle çelişir. Yıldızın gökyüzünde ne kadar parlak göründüğü, uzaklığından da etkilenir: K 50, L 2 000 ışık yılı uzaktadır. 'Hipotezi destekler; en parlak en sıcaktır' çeldiricisi, tabloyu yalnız görünüş sütunuyla okuyan öğrenciyi yakalar.")

T.append({'tip': 'eksik evre bulma',
 'kalip': 'görselli',
 'z': 'kolay',
 'g': 'P73',
 'kurgu': 'KG17',
 'islev': 'Öğrenci her aşamadaki çap ve enerji üretimi bilgisini yalnız görselden alır.',
 'k': 'Ilgın, tabletindeki bir uygulamada küçük kütleli bir yıldızın yaşamını hızlandırarak izledi. Uygulama her aşamada yıldızın çapını ve merkezinde enerji üretilip '
      'üretilmediğini kaydetti; ikinci satırda ise evrenin adı görünmedi.\n'
      '\n'
      '**Uygulamada adı görünmeyen evre hangisidir?**',
 's': ['Önyıldız', 'Gezegenimsi bulutsu', 'Beyaz cüce', 'Kırmızı süperdev'],
 'cel': [None,
         'Adındaki bulutsu sözcüğüne bakar; gezegenimsi bulutsuda gaz büzülmez, dışa yayılır ve kırmızı devden sonra oluşur.',
         'Enerji üretiminin olmamasına bakar; beyaz cüce de enerji üretmez ama yaşamın sonunda kalır, ana evreden önce gelmez.',
         'Çap değişimini yanlış yorumlar; süperdev küçülmez, şişer ve yalnız büyük kütleli yıldızlarda görülür.'],
 'coz': 'İkinci satırdaki yapı bulutsudan sonra, ana evreden önce gelir; çapı küçülmekte, merkezi ısınmakta ama henüz enerji üretilmemektedir. Bu, büzülen gaz ve tozdan '
        'oluşan önyıldızdır. Merkez yeterince ısınınca enerji üretimi başlar ve üçüncü satırdaki ana evre yıldızı oluşur.'})

# ---- görselsiz sorular
t(tip="neden-sonuç",kalip="uzun şıklı",z="orta",
  k="Kütlesi Güneş'in 10 katı olan bir yıldızın, Güneş'ten çok daha fazla yakıtı vardır; ancak bu yıldız ana evresini Güneş'ten yüzlerce kat daha kısa sürede tamamlar.\n\n**Bu durumun nedeni hangisidir?**",
  s=["Büyük kütleli yıldızın merkezi çok daha sıcaktır ve yakıtını çok daha hızlı tüketir.",
     "Büyük kütleli yıldızın yakıtı, Güneş'in yakıtından daha az enerji verir.",
     "Büyük kütleli yıldızlar ana evreye başlamadan önce patlar.",
     "Büyük kütleli yıldızın yakıtının büyük bölümü uzaya kaçar ve kullanılamaz."],
  cel=[None,"Yıldızların yakıtı aynı türdendir; fark, yakıtın ne kadar hızlı tüketildiğindedir.",
       "Büyük kütleli yıldızlar da ana evreden geçer; patlama yaşamlarının sonunda olur.",
       "Yakıtın uzaya kaçması ana evrenin kısalmasının nedeni değildir."],
  coz="Büyük kütleli yıldızların merkezi daha sıkışık ve daha sıcaktır; bu nedenle yakıtlarını Güneş'e göre çok daha hızlı tüketirler. Daha fazla yakıtları olsa da tüketim hızı çok daha büyük olduğundan ana evreleri kısa sürer. 'Ana evreye başlamadan patlar' çeldiricisi, büyük kütleli yıldızların yaşam sırasını bilmeyen öğrenciyi yakalar.")

t(tip="öncüllü çıkarım",kalip="öncüllü",z="kolay",sira=True,dogru="I ve III",
  k="Rol oynama etkinliğinde \"Güneş\" rolünü alan Nehir, kendini şöyle tanıttı:\nI. Ben küçük kütleli bir yıldızım ve bir bulutsuda doğdum.\nII. Yaşamımın sonunda süpernova olarak patlayacağım.\nIII. Bir gün kırmızı deve dönüşeceğim.\n\n**Nehir'in söylediklerinden hangileri bilimsel olarak doğrudur?**",
  s=ONC,
  cel=["III de doğrudur; Güneş kırmızı dev evresinden geçecektir.","II yanlıştır; Güneş süpernova olacak kütlede değildir.",None,
       "II yanlıştır; I ise doğrudur."],
  coz="Güneş küçük kütleli bir yıldızdır ve bir gaz-toz bulutunda (bulutsu) doğmuştur (I doğru). Yakıtı azalınca kırmızı deve dönüşecektir (III doğru). Süpernova büyük kütleli yıldızlara özgüdür; Güneş yaşamını gezegenimsi bulutsu ve beyaz cüce evreleriyle bitirecektir (II yanlış). 'I ve II' çeldiricisi, yıldızların hepsinin patladığını sanan öğrenciyi yakalar.")

t(tip="öncüllü çıkarım",kalip="öncüllü",z="orta",sira=True,dogru="II ve III",
  k="Kütlesi Güneş'in 25 katı olan bir yıldız için öğrenciler şu tahminleri yaptı:\nI. Ana evresi Güneş'inkinden daha uzun sürer.\nII. Yaşamının sonuna doğru kırmızı süperdeve dönüşür.\nIII. Süpernova olarak patlar ve geride kara delik kalabilir.\n\n**Yapılan tahminlerden hangileri doğrudur?**",
  s=ONC,
  cel=["I yanlıştır; II ve III doğrudur.","I yanlıştır; büyük kütleli yıldızların ana evresi daha kısadır.",
       "I yanlıştır; II de doğrudur.",None],
  coz="Büyük kütleli yıldızlar yakıtlarını hızla tükettiği için ana evreleri Güneş'inkinden çok daha kısadır (I yanlış). Bu yıldızlar kırmızı süperdeve dönüşür (II doğru), süpernova olarak patlar ve kütleleri çok büyükse geride kara delik kalır (III doğru). 'I ve II' çeldiricisi, büyük yıldızın daha uzun yaşayacağını sanan öğrenciyi yakalar.")

t(tip="öncüllü çıkarım",kalip="öncüllü",z="zor",sira=True,dogru="Yalnız I",
  k="Kırmızı dev ve kırmızı süperdev ile ilgili şu ifadeler tartışılıyor:\nI. İkisi de yıldızın yakıtı azaldıktan sonra şişerek büyüdüğü evrelerdir.\nII. İkisinin de sonunda süpernova patlaması gerçekleşir.\nIII. İkisi de yaşamını beyaz cüce olarak bitirir.\n\n**Bu ifadelerden hangileri doğrudur?**",
  s=ONC,
  cel=[None,"II yanlıştır; kırmızı devden sonra süpernova değil gezegenimsi bulutsu oluşur.",
       "III yanlıştır; kırmızı süperdevden sonra beyaz cüce değil süpernova ve nötron yıldızı ya da kara delik gelir.",
       "II ve III yanlıştır; iki ifade de iki farklı yolu tek yol gibi anlatmaktadır."],
  coz="Kırmızı dev (küçük kütleli yıldızlarda) ve kırmızı süperdev (büyük kütleli yıldızlarda), yakıt azaldıktan sonra yıldızın şişerek büyüdüğü evrelerdir (I doğru). Ancak sonraki evreler farklıdır: kırmızı devden gezegenimsi bulutsu ve beyaz cüce, kırmızı süperdevden süpernova ve nötron yıldızı ya da kara delik oluşur. II ve III, iki yolu aynıymış gibi anlattığı için yanlıştır.")

t(tip="görüş değerlendirme",kalip="bağlam",z="orta",
  k="Gezegenimsi bulutsuların fotoğraflarını inceleyen öğrenciler şunları söyledi:\nYusuf: Adında \"gezegen\" geçtiğine göre burada gezegenler oluşuyor olmalı.\nNil: Bu bulutsular, küçük kütleli yıldızların dış katmanlarını uzaya atmasıyla oluşur.\nKaan: Bunlar büyük kütleli yıldızların süpernova patlamasından kalır.\n\n**Hangi öğrencinin görüşü doğrudur?**",
  s=["Nil","Yusuf","Kaan","Yusuf ve Kaan"],
  cel=[None,"Ad, eski teleskoplarda bu bulutsuların gezegen diskine benzemesinden gelir; gezegen oluşumuyla ilgisi yoktur.",
       "Süpernova kalıntısı büyük kütleli yıldızlardan kalır; gezegenimsi bulutsu küçük kütleli yıldızların son evresidir.",
       "İki görüş de yanlıştır."],
  coz="Gezegenimsi bulutsu, küçük kütleli bir yıldızın kırmızı dev evresinin sonunda dış katmanlarını uzaya atmasıyla oluşan parlak gaz kabuğudur; ortasında beyaz cüce kalır. Adı, eski küçük teleskoplarda gezegen diskine benzemesinden gelir. Yusuf'un görüşü en güçlü çeldiricidir; kavramın adına bakarak anlamını tahmin eden öğrenciyi yakalar.")

t(tip="görüş değerlendirme",kalip="bağlam",z="zor",
  k="Bir tartışmada iki öğrenci şu görüşleri savundu:\nBeren: Aynı bulutsuda aynı anda doğan iki yıldız, kütleleri farklı olsa da aynı evrelerden geçerek aynı sonuca ulaşır.\nTuna: Aynı bulutsuda doğsalar bile kütlesi büyük olan yıldız daha kısa yaşar ve yaşamını farklı bir biçimde bitirebilir.\n\n**Öğrencilerin görüşleriyle ilgili hangisi doğrudur?**",
  s=["Tuna'nın görüşü doğrudur; yıldızın yaşam yolu kütlesine bağlıdır.",
     "Beren'in görüşü doğrudur; doğdukları yer aynı olan yıldızların yaşamı da aynıdır.",
     "İki görüş de doğrudur; yalnız yaşam süreleri farklıdır.",
     "İki görüş de yanlıştır; yıldızların yaşamı doğdukları bulutsunun rengine bağlıdır."],
  cel=[None,"Doğum yeri aynı olsa da yaşam yolunu belirleyen kütledir.",
       "Beren iki yıldızın aynı sonuca ulaşacağını söylemektedir; kütleleri farklıysa sonuçları da farklı olabilir.",
       "Bulutsunun rengi yıldızın yaşam yolunu belirlemez."],
  coz="Aynı bulutsuda doğan yıldızların yaşam yolu, başlangıç kütlelerine bağlıdır. Kütlesi büyük olan yakıtını daha hızlı tüketir, daha kısa yaşar ve süpernova ile nötron yıldızı ya da kara delik olarak yaşamını bitirebilir; küçük kütleli olan ise beyaz cüce olur. 'İki görüş de doğru' çeldiricisi, yalnız yaşam süresinin farklı olacağını düşünen öğrenciyi yakalar.")

t(tip="varsayım",kalip="bağlam",z="orta",
  k="Fen dersinde öğretmen bir düşünce deneyi önerdi: \"Güneş'in kütlesi bugünkünün 30 katı olsaydı...\"\n\n**Bu varsayımda Güneş'in yaşamının sonu nasıl olurdu?**",
  s=["Kırmızı süperdeve dönüşür, süpernova olarak patlar ve geride kara delik kalabilirdi.",
     "Kırmızı deve dönüşür, gezegenimsi bulutsu oluşturur ve beyaz cüce olurdu.",
     "Hiç değişmeden sonsuza kadar ışık saçmayı sürdürürdü.",
     "Yeniden önyıldıza dönüşerek yaşamına baştan başlardı."],
  cel=[None,"Bu yol küçük kütleli yıldızlar içindir; 30 kat kütleli bir yıldız bu yolu izlemez.",
       "Her yıldızın yakıtı sınırlıdır; büyük kütleli yıldızlar yakıtlarını daha da hızlı tüketir.",
       "Yıldızlar yaşamlarını geriye doğru tekrarlamaz; önyıldız doğum öncesi evredir."],
  coz="Kütlesi Güneş'in 30 katı olan bir yıldız büyük kütleli yıldızdır. Yakıtı azalınca kırmızı süperdeve dönüşür, süpernova olarak patlar; kütlesi çok büyük olduğundan geride kara delik kalabilir. 'Kırmızı dev ve beyaz cüce' çeldiricisi, Güneş'in bugünkü yaşam yolunu varsayıma göre değiştirmeyen öğrenciyi yakalar.")

t(tip="varsayım",kalip="uzun şıklı",z="zor",
  k="Bir gezegenin, yakınındaki büyük kütleli bir yıldızın çevresinde dolandığı düşünülüyor.\n\n**Bu yıldız süpernova olarak patlasaydı, gezegenin bulunduğu bölge için hangisi beklenirdi?**",
  s=["Patlamada saçılan madde ve yoğun ışınım gezegeni etkiler; yıldızın yerinde nötron yıldızı ya da kara delik kalırdı.",
     "Gezegenin çevresinde gezegenimsi bulutsu oluşur, yıldızın yerinde beyaz cüce kalırdı.",
     "Yıldız kırmızı deve dönüşür, gezegen ise yeni bir yıldıza dönüşürdü.",
     "Patlama yalnız yıldızın içinde olduğu için gezegen hiç etkilenmezdi."],
  cel=[None,"Gezegenimsi bulutsu ve beyaz cüce, küçük kütleli yıldızların yaşam sonudur; süpernovadan sonra oluşmaz.",
       "Süpernova kırmızı devden sonra değil, kırmızı süperdevden sonra gerçekleşir; gezegenler yıldıza dönüşmez.",
       "Süpernovada yıldızın dış katmanları büyük bir hızla uzaya saçılır; çevredeki cisimler etkilenir."],
  coz="Süpernova, büyük kütleli bir yıldızın dış katmanlarını çok büyük bir enerjiyle uzaya saçtığı patlamadır; çevredeki gezegenler bu madde ve ışınımdan etkilenir. Patlamadan sonra yıldızın çöken çekirdeği nötron yıldızına ya da kütle çok büyükse kara deliğe dönüşür. 'Patlama yalnız yıldızın içinde olur' çeldiricisi, süpernovanın etki alanını küçümseyen öğrenciyi yakalar.")

T.append({'tip': 'hata bulma',
 'kalip': 'bağlam',
 'z': 'kolay',
 'k': 'Performans görevi raporunda Emre şu cümleyi yazdı: "Beyaz cüce, büyük kütleli yıldızların süpernova patlamasından sonra geride kalan çok küçük ve yoğun bir '
      'cisimdir."\n'
      '\n'
      "**Emre'nin cümlesindeki hata hangisidir?**",
 's': ['Beyaz cüce, süpernovadan değil gezegenimsi bulutsudan sonra kalır.',
       "Beyaz cüce çok küçük değil, Güneş'ten daha büyük bir cisimdir.",
       'Beyaz cüce son evre değil, yıldızların doğum evresidir.',
       "Beyaz cüce yalnız Güneş'in yaşamında görülür; başka yıldızlarda görülmez."],
 'cel': [None,
         "Beyaz cüce yaklaşık Dünya büyüklüğündedir; Güneş'ten çok küçüktür.",
         'Beyaz cüce bir son evredir; yıldız doğumu bulutsuda başlar.',
         'Güneş gibi bütün küçük kütleli yıldızlar yaşamını beyaz cüce olarak bitirir.'],
 'coz': 'Beyaz cüce, küçük kütleli bir yıldızın kırmızı dev evresinden sonra dış katmanlarını uzaya atmasıyla (gezegenimsi bulutsu) geride kalan küçük ve sıcak '
        'çekirdektir. Büyük kütleli yıldızların süpernovasından sonra kalan cisim ise nötron yıldızı ya da kara deliktir. Emre iki yolun son evrelerini karıştırmıştır. '
        "'Yalnız Güneş'te görülür' çeldiricisi, Güneş'i tek küçük kütleli yıldız sanan öğrenciyi yakalar."})

T.append({'tip': 'olumsuz kök',
 'kalip': 'bağlam',
 'z': 'kolay',
 'kurgu': 'KG9',
 'k': 'Gök bilim kampında bir ekip, uzaktaki bir yıldızın yaşamını nasıl bitireceğini tahmin edecek. Ekip, tahminine yardımcı olacak bilgileri ayırmak için dört '
      'araştırma konusu belirledi.\n'
      '\n'
      '**Bu tahmin için hangi bilgi işe <u>yaramaz</u>?**',
 's': ["Yıldızın Dünya'ya olan uzaklığı", 'Yıldızın başlangıçtaki kütlesi', 'Yıldızın ana evrede kaldığı süre', 'Yıldızın kırmızı dev mi kırmızı süperdev mi olduğu'],
 'cel': [None,
         'Kütlenin sonucu etkilemediğini sanır; yıldızın izleyeceği yolu belirleyen başlangıç kütlesidir.',
         'Sürenin kütleyle ilişkisini görmez; ana evresi kısa süren yıldız büyük kütlelidir, bu da sonunu tahmin ettirir.',
         'İki evreyi aynı sanır; kırmızı devden sonra beyaz cüce, kırmızı süperdevden sonra süpernova beklenir.'],
 'coz': 'Yıldızın yaşamının sonunu başlangıç kütlesi belirler. Ana evrede kalma süresi kütleyle ilişkili olduğu için, bugünkü evre de izlenen yolu gösterdiği için işe '
        "yarar. Dünya'ya uzaklık ise yalnız ışığının bize ne kadar sürede ulaştığını gösterir; yıldızın nasıl öleceği hakkında bilgi vermez."})

t(tip="olumsuz kök",kalip="uzun şıklı",z="zor",
  k="Okul bilim şenliğinde \"Süpernova\" istasyonunu hazırlayan grup, istasyon kartına bazı bilgiler yazdı.\n\n**Kartlardaki bilgilerden hangisi süpernova için <u>yanlıştır</u>?**",
  s=["Güneş gibi küçük kütleli yıldızların yaşamının sonunda görülen bir patlamadır.",
     "Büyük kütleli bir yıldızın dış katmanlarını büyük bir enerjiyle uzaya saçtığı patlamadır.",
     "Patlamadan sonra geride nötron yıldızı ya da kara delik kalabilir.",
     "Patlama sırasında yıldız kısa bir süre içinde çok parlak görünür."],
  cel=[None,"Bu bilgi doğrudur; süpernova büyük kütleli yıldızlara özgüdür.",
       "Bu bilgi doğrudur; çöken çekirdekten nötron yıldızı ya da kara delik oluşur.",
       "Bu bilgi doğrudur; süpernova kısa sürede çok büyük parlama gösterir."],
  coz="Süpernova, büyük kütleli yıldızların kırmızı süperdev evresinden sonra gerçekleşen, dış katmanların uzaya saçıldığı güçlü bir patlamadır; kısa süre çok parlak görünür ve geride nötron yıldızı ya da kara delik kalır. Güneş gibi küçük kütleli yıldızlar patlamaz; gezegenimsi bulutsu ve beyaz cüce evreleriyle yaşamını bitirir. 'Geride nötron yıldızı ya da kara delik kalır' seçeneği en güçlü çeldiricidir; iki son evreden yalnız birinin olabileceğini sanan öğrenciyi yakalar.")

t(tip="neden-sonuç",kalip="bağlam",z="kolay",
  k="Gece gökyüzüne bakan Ece, Güneş'in diğer yıldızlardan çok daha büyük ve parlak göründüğünü, oysa bazı yıldızların Güneş'ten çok daha büyük olduğunu öğrendi.\n\n**Güneş'in diğer yıldızlardan daha büyük ve parlak görünmesinin nedeni hangisidir?**",
  s=["Dünya'ya diğer yıldızlardan çok daha yakın olması","Evrendeki en büyük yıldız olması",
     "Yüzey sıcaklığının en yüksek olması","Rengi sarı olduğu için"],
  cel=[None,"Güneş orta büyüklükte bir yıldızdır; kırmızı devler ve süperdevler ondan çok daha büyüktür.",
       "Mavi ve beyaz yıldızların yüzey sıcaklığı Güneş'inkinden yüksektir.",
       "Sarı renk orta yüzey sıcaklığını gösterir; büyük görünmenin nedeni değildir."],
  coz="Güneş, Dünya'ya yaklaşık 8 ışık dakikası uzaklıktadır; en yakın diğer yıldız bile yaklaşık 4 ışık yılı uzaktadır. Bu büyük uzaklık farkı nedeniyle Güneş diğer yıldızlardan çok daha büyük ve parlak görünür. 'En büyük yıldız olması' çeldiricisi, görünen büyüklük ile gerçek büyüklüğü karıştıran öğrenciyi yakalar.")

T.append({'tip': 'sıralama-süreç',
 'kalip': 'bağlam',
 'z': 'zor',
 'kurgu': 'KG17',
 'k': "Aynı bulutsudan aynı dönemde A ve B yıldızları doğuyor. A'nın kütlesi Güneş'inki kadardır ve ana evresi yaklaşık 10 milyar yıl sürer. B'nin kütlesi Güneş'inkinin "
      '20 katıdır ve ana evresi yaklaşık 10 milyon yıl sürer. Bir astronom, yıldızların doğumundan 1 milyar yıl sonrasını canlandıracaktır.\n'
      '\n'
      '**Astronomun canlandırmasında iki yıldız hangi durumda olmalıdır?**',
 's': ["A ana evrededir; B'den geriye çok yoğun bir çekirdek kalmıştır.",
       'A beyaz cüce olmuştur; B ana evrede ışık saçmaktadır.',
       'A da B de ana evrededir; ikisi aynı bulutsuda doğmuştur.',
       'A kırmızı dev olmuştur; B ise henüz önyıldız evresindedir.'],
 'cel': [None,
         "Büyük kütleli yıldızın daha uzun yaşadığını sanır; B'nin ana evresi A'nınkinden yaklaşık bin kat kısadır.",
         "Birlikte doğan yıldızların aynı evrede kalacağını düşünür; B'nin 10 milyon yıllık ana evresi çoktan bitmiştir.",
         "Süreleri kullanmaz; A'nın ana evresinin yaklaşık onda biri geçmiştir, B ise yaşamını tamamlamıştır."],
 'coz': "1 milyar yıl, A'nın 10 milyar yıllık ana evresinden kısadır; A hâlâ ana evrededir. B'nin ana evresi 10 milyon yılda bitmiş, yıldız kırmızı süperdev olup "
        'süpernovayla patlamıştır. Geriye çöken çekirdekten oluşan nötron yıldızı ya da kara delik kalmıştır.'})

t(tip="karar",kalip="uzun şıklı",z="orta",
  k="Afiş hazırlayan bir grup, yıldızların yaşam süreçlerini tek bir bütün olarak göstermek istiyor.\n\n**Grubun afişinde yıldızların yaşamını en doğru biçimde gösteren düzen hangisidir?**",
  s=["Bulutsu ve önyıldızdan başlayan tek bir gövdenin, kütleye göre küçük ve büyük kütleli yıldız diye iki kola ayrılması",
     "Bütün yıldızların aynı evrelerden geçtiği, kollara ayrılmayan tek bir düz çizgi",
     "Küçük ve büyük kütleli yıldızların farklı bulutsularda başlayıp hiç kesişmeyen iki ayrı çizgi olarak gösterilmesi",
     "Süpernovadan başlayıp bulutsuyla biten, ters yönde ilerleyen bir çizgi"],
  cel=[None,"Yıldızlar kütlelerine göre farklı son evrelere ulaşır; tek düz çizgi bu farkı göstermez.",
       "Bütün yıldızlar bulutsu ve önyıldız evrelerinden geçer; iki yolun başlangıcı ortaktır.",
       "Yaşam süreci bulutsuda başlar; süpernova bazı yıldızların son evrelerindendir."],
  coz="Bütün yıldızlar bulutsuda doğar ve önyıldız evresinden geçer; bu ortak başlangıç tek bir gövdeyle gösterilmelidir. Ardından yol, yıldızın kütlesine göre ikiye ayrılır: küçük kütleli yıldızlar beyaz cüceye, büyük kütleli yıldızlar nötron yıldızı ya da kara deliğe ulaşır. 'İki ayrı çizgi' çeldiricisi, ortak başlangıcı gözden kaçıran öğrenciyi yakalar.")

t(tip="veriye dayalı tahmin",kalip="görselli",z="zor",g="P04",
  k="Bir gözlemevinin kataloğunda dört yıldızın rengi, başlangıç kütlesi ve bugün bulunduğu evre yer alıyor. Gözlemevi, süpernova patlamasını ilk olarak hangi yıldızda göreceğini tahmin etmek istiyor.\n\n**Katalog tablosuna göre süpernova patlamasının ilk olarak hangi yıldızda görülmesi beklenir?**",
  s=["R","S","T","U"],
  cel=[None,"S'nin kütlesi en büyüktür, ancak hâlâ ana evrededir; patlamadan önce kırmızı süperdev evresine geçmesi gerekir.",
       "T, Güneş kütlesinde bir yıldızdır; yaşamını süpernova ile değil beyaz cüce olarak bitirir.",
       "U kırmızı dev evresindedir; küçük kütleli olduğu için gezegenimsi bulutsu ve beyaz cüce evrelerine geçer, patlamaz."],
  coz="Süpernova, büyük kütleli yıldızların kırmızı süperdev evresinden sonra gerçekleşir. R hem büyük kütlelidir hem de kırmızı süperdev evresine ulaşmıştır; sıradaki evresi süpernovadır. S en güçlü çeldiricidir; kütlesi en büyük olsa da hâlâ ana evrededir ve önce kırmızı süperdeve dönüşmelidir.")

t(tip="grafik okuma",kalip="grafikli",z="orta",g="P05",
  k="Bir planetaryumun bilgi ekranında, Güneş'in çapının oluşumundan itibaren nasıl değişeceğini gösteren bir çizgi grafiği yer alıyor. Grafikteki I, II ve III numaralı aralıklar Güneş'in üç farklı evresine karşılık geliyor; aradaki kısa geçiş evresi gösterilmemiştir.\n\n**Çizgi grafiğindeki I, II ve III numaralı aralıklar Güneş'in hangi evrelerini gösterir?**",
  s=["Ana evre - Kırmızı dev - Beyaz cüce","Ana evre - Kırmızı süperdev - Nötron yıldızı",
     "Önyıldız - Ana evre - Kırmızı dev","Kırmızı dev - Ana evre - Beyaz cüce"],
  cel=[None,"Kırmızı süperdev ve nötron yıldızı büyük kütleli yıldızların evreleridir; Güneş küçük kütlelidir.",
       "I aralığı, Güneş'in oluşumundan bugüne ve milyarlarca yıl sonrasına uzanan, çapın neredeyse hiç değişmediği dönemdir; bu ana evredir.",
       "Güneş yaşamına kırmızı dev olarak başlamaz; çapın 100 katına çıktığı dönem ana evreden sonra gelir."],
  coz="I aralığında çap yaklaşık 10 milyar yıl boyunca bugünkü değerine yakın kalır; bu ana evredir. II aralığında çap bugünkünün yaklaşık 100 katına çıkar; Güneş kırmızı dev olmuştur. III aralığında çap çok küçülür; dış katmanlarını atan Güneş'in geride kalan çekirdeği beyaz cücedir. 'Kırmızı süperdev - nötron yıldızı' en güçlü çeldiricidir; büyümeyi görüp Güneş'in küçük kütleli olduğunu gözden kaçıran öğrenciyi yakalar.")

t(tip="gözlem yorumlama",kalip="görselli",z="kolay",g="P08",
  k="Kış gecesi Avcı takımyıldızını gözleyen Selin, kemer yıldızlarının hemen altında bulanık, soluk bir leke fark etti. Gözlem kulübünün teleskobuyla bakınca lekenin parlak bir gaz ve toz bulutu olduğunu, ortasında da birkaç çok parlak, genç mavi yıldız bulunduğunu gördü.\n\n**Selin'in teleskopla incelediği bölgede hangi olayın gerçekleşmesi beklenir?**",
  s=["Gaz ve toz bulutunda yeni yıldızlar doğmaktadır.","Büyük kütleli bir yıldız süpernova olarak patlamaktadır.",
     "Küçük kütleli bir yıldız dış katmanlarını uzaya atarak beyaz cüceye dönüşmektedir.","Bir kara delik çevresindeki gazı yutmaktadır."],
  cel=[None,"Süpernova kalıntısında madde dışa doğru düzensiz ipliklerle saçılır; burada genç yıldızlarla dolu bir bulut görülmektedir.",
       "Gezegenimsi bulutsunun ortasında tek bir küçük beyaz cüce bulunur; burada birden çok genç ve parlak yıldız vardır.",
       "Kara delik ışık yaymaz; teleskop görüntüsünde siyah bir bölge ve çevresinde dönen gaz diski yoktur."],
  coz="Yıldızlar gaz ve toz bulutlarında (bulutsu) doğar. Selin'in gördüğü parlak bulut ve ortasındaki genç mavi yıldızlar, bu bölgenin bir yıldız doğum yeri olduğunu gösterir. Gezegenimsi bulutsu seçeneği en güçlü çeldiricidir; iki yapı da parlak gaz bulutu gibi görünür, ancak gezegenimsi bulutsu bir yıldızın yaşamının sonunda oluşur ve ortasında tek bir beyaz cüce bulunur.")

T.append({'tip': 'model-benzetme',
 'kalip': 'görselli',
 'z': 'orta',
 'g': 'P09',
 'k': 'Fen dersinde Umut, büyük bir pamuk topunu terazide tarttı, ardından pamuğu avuçlarıyla sıkıştırarak bezelye büyüklüğünde sert bir topak hâline getirip yeniden '
      'tarttı. Terazi iki tartımda da aynı değeri gösterdi.\n'
      '\n'
      "**Umut'un modeli, nötron yıldızının hangi özelliğini anlamaya yardımcı olur?**",
 's': ['Büyük bir kütlenin çok küçük bir hacimde toplanması',
       'Yıldız çökerken kütlesinin büyük bölümünü kaybetmesi',
       'Yıldızın çökerek bulutsuya dönüşmesi',
       "Nötron yıldızının Dünya'dan daha büyük olması"],
 'cel': [None,
         'Modelde terazi iki tartımda aynı değeri göstermiştir; kütle değişmemiş, yalnız hacim küçülmüştür.',
         'Modelde pamuk yoğunlaşıp küçülmüştür; bulutsu ise geniş ve seyrek bir gaz ve toz bulutudur.',
         "Modelde topak çok küçülmüştür; nötron yıldızı da yaklaşık bir şehir büyüklüğündedir, Dünya'dan çok küçüktür."],
 'coz': 'Pamuk sıkıştırılınca kütlesi aynı kalmış, hacmi ise çok küçülmüştür; bu nedenle topak çok daha yoğundur. Büyük kütleli bir yıldızın çekirdeği de süpernovadan '
        "sonra çöker; Güneş'ten büyük olabilen bir kütle yaklaşık bir şehir büyüklüğüne sıkışır ve çok yoğun nötron yıldızı oluşur. 'Kütlesinin büyük bölümünü "
        "kaybetmesi' en güçlü çeldiricidir; terazinin aynı değeri gösterdiğini gözden kaçıran öğrenciyi yakalar."})

t(tip="D-Y değerlendirme",kalip="görselli",z="orta",g="P29",
  k="Fen öğretmeni dört öğrenciden, yıldızlarla ilgili dört ifadeyi doğru (D) ya da yanlış (Y) olarak işaretlemelerini istedi. Öğrencilerin işaretlemeleri tabloda verilmiştir.\n\n**Tablodaki öğrencilerden hangisi bütün ifadeleri doğru işaretlemiştir?**",
  s=["Aslı","Berk","Cem","Duru"],
  cel=[None,"Berk 2. ifadeyi yanlış saymıştır; oysa beyaz cüce gezegenimsi bulutsunun ortasında kalan çekirdektir.",
       "Cem 3. ifadeyi doğru saymıştır; oysa kara delik ışık saçmaz, ışık bile ondan kaçamaz.",
       "Duru 1. ifadeyi yanlış saymıştır; oysa yıldızın rengi yüzey sıcaklığı hakkında bilgi verir."],
  coz="Doğru işaretleme 1. D, 2. D, 3. Y, 4. D biçimindedir: yıldızın rengi yüzey sıcaklığını gösterir, beyaz cüce gezegenimsi bulutsunun ortasında kalır, kara delik ışık yaymaz, önyıldızın merkezinde henüz enerji üretimi başlamamıştır. Bu işaretlemeyi yalnız Aslı yapmıştır. Cem en güçlü çeldiricidir; bütün ifadelere D diyerek üç doğru yakalayan öğrencinin kara delik yanılgısını gösterir.")

t(tip="kanıt değerlendirme",kalip="bağlam",z="kolay",
  k="Bir haber sitesinde \"Güneş her an süpernova olarak patlayabilir!\" başlıklı bir haber yayımlandı. Haberi okuyan Kübra, bu bilginin yanlış olduğunu arkadaşlarına göstermek istiyor.\n\n**Kübra'nın kullanabileceği en güçlü bilimsel gerekçe hangisidir?**",
  s=["Güneş küçük kütleli bir yıldızdır; süpernova olarak patlamaz, yaşamını beyaz cüce olarak bitirir.",
     "Güneş Dünya'ya çok yakın olduğu için patlayamaz.",
     "Güneş sarı renkli olduğu için soğuk bir yıldızdır.",
     "Güneş patlasaydı bunu haber sitelerinden önce bilim insanları duyururdu."],
  cel=[None,"Bir yıldızın patlayıp patlamaması Dünya'ya uzaklığına değil, kütlesine bağlıdır.",
       "Sarı renk orta yüzey sıcaklığını gösterir; ayrıca sıcaklık süpernova olup olmamayı belirlemez.",
       "Bu bir bilimsel gerekçe değildir; habere kimin önce verdiğiyle ilgilidir."],
  coz="Süpernova, kütlesi büyük yıldızların yaşamının sonunda görülür. Güneş küçük kütleli bir yıldızdır; yakıtı azalınca kırmızı deve dönüşecek, ardından gezegenimsi bulutsu oluşturup beyaz cüce olacaktır. D seçeneği en güçlü çeldiricidir; kaynağı sorgulamak doğru bir tutumdur, ancak bilginin neden yanlış olduğunu bilimsel olarak açıklamaz.")

t(tip="karşılaştırma",kalip="uzun şıklı",z="orta",
  k="Ünite sonu tekrarında öğretmen, beyaz cüce ile nötron yıldızını karşılaştıran bir cümle yazmalarını istedi.\n\n**Beyaz cüce ile nötron yıldızının ortak özelliğini doğru veren cümle hangisidir?**",
  s=["İkisi de bir yıldızın yaşamının sonunda geride kalan, küçük hacimli ve çok yoğun bir çekirdektir.",
     "İkisi de büyük kütleli yıldızların süpernova patlamasından sonra oluşur.",
     "İkisi de yaklaşık Dünya büyüklüğündedir.",
     "İkisi de kütle çekimi nedeniyle ışığı yutan, siyah görünen cisimlerdir."],
  cel=[None,"Beyaz cüce süpernovadan değil, küçük kütleli yıldızın gezegenimsi bulutsu evresinden sonra kalır.",
       "Beyaz cüce yaklaşık Dünya büyüklüğünde, nötron yıldızı ise yaklaşık bir şehir büyüklüğündedir.",
       "Işığın bile kaçamadığı cisim kara deliktir; beyaz cüce ve nötron yıldızı ışık yayar."],
  coz="Beyaz cüce küçük kütleli yıldızların, nötron yıldızı ise büyük kütleli yıldızların yaşamının sonunda geride kalan çekirdektir; ikisi de küçük hacimde büyük kütle taşıdığı için çok yoğundur. Oluşum yolları ve büyüklükleri farklıdır. 'İkisi de süpernovadan sonra oluşur' en güçlü çeldiricidir; iki son evreyi aynı yola koyan öğrenciyi yakalar.")

# ---------------------------------------------------------------- OYSS
O=[]
def o(**k): O.append(k)

O.append({'tip': 'kavram yapılandırma',
 'z': 'orta',
 'g': 'P74',
 'kurgu': 'KG12',
 'islev': 'Öğrenci anahtardaki soruları ve çıkışları yalnız görselden alır.',
 'k': 'Bilim kampındaki bir grup, yıldızların yaşamının son dönemlerinde görülen gök cisimlerini tanımak için bir ayrım anahtarı hazırladı. Gök cismi en üstteki sorudan '
      'başlatılıyor, cevaplara göre bir çıkışa ulaşıyor. Üç çıkışın adı henüz yazılmadı.',
 'p': [('1, 3 ve 4 numaralı çıkışlara gelmesi gereken gök cisimlerinin adlarını yazınız.',
        '1: Kara delik, 3: Nötron yıldızı, 4: Beyaz cüce.',
        3,
        'Üç çıkıştan ikisini doğru yazan öğrenciye 2 puan, birini doğru yazan öğrenciye 1 puan verilir.'),
       ('Bugünkü Güneş bu anahtarda ilerletilirse hangi çıkışa ulaşır? İzlenen yolu ve sonucun neden yanlış olduğunu açıklayınız.',
        '4. çıkışa ulaşır: Güneş ışık yayar, çapı kendi bugünkü çapından büyük değildir, süpernovadan sonra kalmamıştır. Sonuç yanlıştır; Güneş bugün beyaz cüce değil, '
        'ana evredeki bir yıldızdır.',
        4,
        "4. çıkışı bulup izlenen yolu yazmayan öğrenciye 1 puan; yolu doğru izleyip Güneş'in ana evrede olduğunu belirtmeyen öğrenciye 3 puan verilir."),
       ('Bu yanlışlığı giderecek yeni bir soruyu, anahtarda ekleneceği yerle birlikte yazınız.',
        'Örneğin "Merkezinde enerji üretimi sürüyor mu?" sorusu 4. çıkıştan önce eklenir; Evet ise ana evredeki yıldız, Hayır ise beyaz cüce çıkışına gidilir.',
        3,
        'Ana evredeki yıldızı beyaz cüceden ayıran bir soru yazıp yerini belirtmeyen öğrenciye 2 puan; yalnız renk ya da uzaklık soran öğrenciye 0 puan verilir.')]})

O.append({'tip': 'kavram yapılandırma',
 'z': 'zor',
 'g': 'P38',
 'k': 'Bir gözlemevi, kütleleri ve bugünkü evreleri farklı dört yıldızı izliyor. Bilgiler tabloda verilmiştir.',
 'p': [('X ve T yıldızları yaşamlarının sonunda hangi gök cismine dönüşür? Gerekçesiyle yazınız.',
        'İkisi de beyaz cüceye dönüşür; çünkü ikisi de Güneş gibi küçük kütleli yıldızlardır (kütleleri 1 ve 0,9).',
        3,
        'Doğru sonucu yazıp kütle gerekçesini belirtmeyen öğrenciye 2 puan verilir.'),
       ('T yıldızının bir sonraki evresini ve bu evrede ne olacağını yazınız.',
        'Gezegenimsi bulutsu; yıldız dış katmanlarını uzaya atar, ortada küçük ve sıcak bir çekirdek kalır.',
        3,
        'Evrenin adını yazıp ne olduğunu açıklamayan öğrenciye 2 puan verilir.'),
       ('Y ve Z yıldızlarının ikisi de kırmızı süperdevdir. Bu iki yıldızın yaşamlarının sonunda oluşacak gök cisimleri farklı olabilir mi? Açıklayınız.',
        "Olabilir. İkisi de süpernova olarak patlar; kütlesi daha küçük olan Y'nin çekirdeğinden nötron yıldızı, kütlesi çok büyük olan Z'nin çekirdeğinden kara delik "
        'oluşabilir.',
        4,
        "'Olabilir' deyip yalnız süpernovayı yazan öğrenciye 2 puan; nötron yıldızı ve kara deliği yazıp hangi yıldızdan oluşacağını eşleştirmeyen öğrenciye 3 puan "
        'verilir.')]})

o(tip="ürün tasarlama",z="orta",
  k="Fen öğretmeni öğrencilerden, Güneş'in doğumundan ölümüne kadar geçireceği evreleri anlatan bir afiş hazırlamalarını istiyor. Afiş, ders kitabını hiç okumamış bir kişinin de anlayabileceği biçimde olmalıdır.",
  p=[("Afişte yer alması gereken evreleri doğru sırayla yazınız.",
      "Bulutsu → Önyıldız → Güneş (küçük kütleli yıldız, ana evre) → Kırmızı dev → Gezegenimsi bulutsu → Beyaz cüce.",4,
      "Evreleri eksiksiz yazıp bir sıralama hatası yapan öğrenciye 3 puan; bir evreyi eksik bırakıp sırayı doğru veren öğrenciye 3 puan; iki ya da daha fazla hata yapana 1 puan verilir."),
     ("Afişe evrelerin yanına yazılacak birer kısa açıklama hazırlayınız (en az üç evre için).",
      "Bulutsu: Yıldızın doğduğu gaz ve toz bulutu. Önyıldız: Büzülerek ısınan, henüz enerji üretmeyen yapı. Kırmızı dev: Yakıtı azalan yıldızın şişerek büyüdüğü evre. Gezegenimsi bulutsu: Dış katmanların uzaya atılmasıyla oluşan gaz kabuğu. Beyaz cüce: Geride kalan küçük, sıcak çekirdek.",3,
      "İki evre için doğru açıklama yazan öğrenciye 2 puan, bir evre için yazana 1 puan verilir."),
     ("Afişin bilimsel doğruluğunu artırmak için neye dikkat edersiniz? Bir öneri yazınız.",
      "Örneğin: Güneş'in süpernova olarak patlamayacağını, beyaz cüce olacağını vurgularım; bilgileri güvenilir kaynaklardan (ders kitabı, bilim kurumu siteleri) alırım; evrelerin sürelerini 'yaklaşık' olarak belirtirim.",3,
      "Genel bir öneri ('düzgün yazarım') yazan öğrenciye puan verilmez; bilimsel doğrulukla ilgili bir öneriyi gerekçesiz yazana 2 puan verilir.")])

O.append({'tip': 'veri yorumlama',
 'z': 'orta',
 'g': 'P40',
 'k': 'Gözlem kulübünün el kitabında yıldızların renkleri ile yaklaşık yüzey sıcaklıkları bir grafikte gösterilmiştir.',
 'p': [('Grafiğe göre yıldızın yüzey sıcaklığı arttıkça renginin nasıl değiştiğini yazınız.',
        'Sıcaklık arttıkça renk kırmızıdan turuncuya, sarıya, sarımsı beyaza, beyaza ve maviye doğru değişir.',
        3,
        'Değişimin yönünü (kırmızıdan maviye) doğru yazıp ara renkleri sıralamayan öğrenciye 2 puan verilir.'),
       ('Yüzey sıcaklığı yaklaşık 4 000 °C olan bir yıldızın rengi için tahmininizi grafiğe dayanarak yazınız.',
        'Kırmızı (3 000 °C) ile turuncu (4 500 °C) arasında olduğu için kırmızımsı turuncu renkte olması beklenir.',
        3,
        "Tahmini yalnız 'kırmızı' ya da yalnız 'turuncu' olarak yazıp gerekçelendiren öğrenciye 2 puan; gerekçesiz yazana 1 puan verilir."),
       ("Güneş grafikte hangi renk grubundadır? Güneş'ten daha sıcak bir yıldızın rengi için bir örnek veriniz.",
        "Güneş sarı renk grubundadır (yaklaşık 5 500 °C). Örneğin beyaz ya da mavi yıldızlar Güneş'ten sıcaktır.",
        3,
        "Güneş'in rengini doğru yazıp örneği yanlış veren öğrenciye 1 puan verilir.")]})

O.append({'tip': 'gözlem yorumlama',
 'z': 'orta',
 'g': 'P70',
 'kurgu': 'KG12',
 'islev': 'Öğrenci balon patlamadan önceki ve sonraki durumu yalnız görselden alır.',
 'k': "Zerrin, içine küçük bir bilye koyduğu kırmızı balonu şişirdi, sonra patlattı. Bu iki aşamayla Güneş'in çok uzak gelecekteki iki evresini ve aralarındaki değişimi "
      'sınıfına anlatmak istiyor.',
 'p': [("Birinci aşamadaki şişmiş balon ile ikinci aşamada ortada kalan bilyenin Güneş'in hangi evrelerini temsil ettiğini yazınız.",
        'Şişmiş kırmızı balon kırmızı devi, ortada kalan bilye beyaz cüceyi temsil eder.',
        3,
        'Yalnız bir evreyi doğru yazan öğrenciye 1 puan; evreleri doğru yazıp hangisinin balon, hangisinin bilye olduğunu belirtmeyen öğrenciye 2 puan verilir.'),
       ('Arkadaşı Tuna, "Balon patladığına göre bu model süpernovayı gösterir." diyor. Tuna\'nın yorumunu Güneş\'in kütlesini kullanarak değerlendiriniz.',
        'Tuna yanılır. Güneş küçük kütleli bir yıldızdır, süpernova geçirmez; dış katmanlarını uzaya atarak gezegenimsi bulutsu oluşturur. Balonun patlaması yalnız dış '
        'katmanların merkezden ayrılmasını anlatır.',
        4,
        "Güneş'in süpernova geçirmeyeceğini yazıp kütle gerekçesini vermeyen öğrenciye 2 puan; kütleyi yazıp dış katmanların atılmasından söz etmeyen öğrenciye 3 puan "
        'verilir.'),
       ('Modelin gerçeği yansıtmayan bir yönünü ve nedenini yazınız.',
        "Örneğin balon bir anda patlar; Güneş'in dış katmanlarını atması ise binlerce yıl sürer. Ya da bilye baştan beri aynı kalır; gerçekte çekirdek zamanla küçülüp "
        'yoğunlaşır.',
        3,
        'Sınırlılığı yazıp gerçekte ne olduğunu belirtmeyen öğrenciye 1 puan verilir.')]})

O.append({'tip': 'deney tasarlama',
 'z': 'zor',
 'g': 'P37',
 'k': 'Yıldızların rengi ile yüzey sıcaklığı arasındaki ilişkiyi modellemek isteyen Melis, akkor telli eski bir ampulü ayarlı bir anahtara bağladı. Anahtarı çevirdikçe '
      'telin rengi değişiyor.',
 'p': [("Melis'in modelinde ampulün teli neyi temsil eder? Bağımsız ve bağımlı değişkenleri yazınız.",
        'Tel, yıldızın yüzeyini temsil eder. Bağımsız değişken: telin sıcaklığı (anahtarın ayarı). Bağımlı değişken: telin rengi.',
        3,
        'Temsili doğru yazıp değişkenlerden yalnız birini belirten öğrenciye 2 puan verilir.'),
       ("Melis'in deneyi nasıl yapması gerektiğini adım adım yazınız.",
        'Oda karartılır. Anahtar en düşük ayardan başlayarak kademe kademe artırılır. Her kademede telin rengi not edilir ve kızılötesi termometreyle ampulün yüzey '
        'sıcaklığı ölçülür. Sonuçlar renk-sıcaklık tablosuna yazılır.',
        4,
        "Kademe kademe artırma ve renk kaydını içeren ama sıcaklık ölçümünü belirtmeyen plana 3 puan; yalnız 'anahtarı çevirip bakar' yazana 1 puan verilir."),
       ('Deneyin beklenen sonucunu yıldızların rengiyle ilişkilendiriniz ve modelin bir sınırlılığını yazınız.',
        'Sıcaklık arttıkça tel kırmızıdan turuncuya, sarıya ve beyaza döner. Yıldızlarda da yüzey sıcaklığı arttıkça renk kırmızıdan maviye doğru değişir. Sınırlılık: '
        'Ampul teli mavi renge ulaşacak kadar ısıtılamaz; yıldızların sıcaklıkları çok daha yüksektir.',
        3,
        'Sonucu ve ilişkilendirmeyi yazıp sınırlılığı yazmayan öğrenciye 2 puan verilir.')]})

O.append({'tip': 'deney tasarlama',
 'z': 'orta',
 'g': 'P42',
 'k': 'Bulutsunun büzülürken ısınmasını modellemek isteyen bir grup, ucu kapalı bir bisiklet pompasını farklı sayıda pompaladı ve pompanın ucundaki sıcaklığı ölçtü.',
 'p': [('Tablodaki verilere göre pompalama sayısı ile sıcaklık arasındaki ilişkiyi yazınız.',
        'Pompalama sayısı arttıkça sıcaklık artmıştır: 0 pompalamada 22 °C, 40 pompalamada 36 °C ölçülmüştür.',
        3,
        'İlişkiyi doğru yazıp verilerden örnek vermeyen öğrenciye 2 puan verilir.'),
       ('Bu modelde pompanın içindeki havanın sıkıştırılmasının gerçekte neyi temsil ettiğini açıklayınız.',
        'Bulutsudaki gaz ve tozun kütle çekimiyle büzülüp sıkışmasını; sıkışan gazın ısınması önyıldızın merkezinin ısınmasını temsil eder.',
        3,
        'Büzülmeyi yazıp ısınma ile ilişkilendirmeyen öğrenciye 2 puan verilir.'),
       ('Grup, sıcaklığın pompalama hızına bağlı olup olmadığını da araştırmak istiyor. Bu araştırma için bir deney planı yazınız.',
        'Pompalama sayısı (ör. 30) sabit tutulur; bir denemede yavaş (ör. 1 dakikada), diğerinde hızlı (ör. 15 saniyede) pompalanır. Aynı termometreyle başlangıç ve son '
        'sıcaklıklar ölçülüp karşılaştırılır; denemeler arasında pompa oda sıcaklığına soğutulur.',
        4,
        'Hızı değiştirip pompalama sayısının sabit tutulacağını belirtmeyen plana 2 puan; başlangıç sıcaklığının eşitlenmesini belirtmeyen ama diğer koşulları doğru '
        'veren plana 3 puan verilir.')]})

O.append({'tip': 'karşılaştırma',
 'z': 'zor',
 'g': 'P39',
 'k': 'Uzay temalı bir sergideki iki panelde, büyük kütleli yıldızların yaşamının sonunda oluşabilen iki gök cismi çizilmiştir. Panellerin altına karşılaştırma için '
      'Dünya da çizilmiştir (büyüklükler tam ölçekli değildir).',
 'p': [('1 ve 2 numaralı panellerde gösterilen gök cisimlerinin adlarını yazınız.',
        '1: Kara delik, 2: Nötron yıldızı.',
        2,
        'Yalnız birini doğru yazan öğrenciye 1 puan verilir.'),
       ('İki gök cismini oluşum ve görünüş bakımından karşılaştırınız.',
        'İkisi de büyük kütleli yıldızların süpernova patlamasından sonra çöken çekirdekten oluşur. Kara delik, kütlesi daha büyük yıldızlardan oluşur ve ışık bile '
        'kaçamadığı için siyah görünür; nötron yıldızı ise küçük, çok yoğun ve ışın yayan bir cisimdir.',
        4,
        'Ortak oluşumu yazıp farkı yazmayan ya da yalnız farkı yazan öğrenciye 2 puan verilir.'),
       ('Panellerdeki Dünya çizimini kullanarak nötron yıldızının büyüklüğünü yorumlayınız ve bu durumun yoğunluğu hakkında ne gösterdiğini yazınız.',
        "Nötron yıldızı Dünya'dan çok küçüktür (yaklaşık bir şehir büyüklüğünde). Buna karşın kütlesi Güneş'inkinden fazla olabildiği için çok yoğun bir cisimdir.",
        4,
        'Büyüklüğü doğru yazıp yoğunlukla ilişkilendirmeyen öğrenciye 2 puan verilir.')]})

O.append({'tip': 'hata bulma',
 'z': 'orta',
 'g': 'P41',
 'k': 'Sınıf panosuna asılan bir afişte, yıldızların yaşamı yalnız resimler ve oklarla anlatılmıştır. Afişin üst sırası büyük kütleli, alt sırası küçük kütleli '
      'yıldızların yaşamını göstermektedir.',
 'p': [('Afişin üst sırasındaki resimleri sırasıyla adlandırınız.',
        'Bulutsu → Önyıldız → Büyük kütleli (mavi) yıldız → Kırmızı süperdev → Süpernova → Nötron yıldızı.',
        4,
        'Altı resimden dördünü ya da beşini doğru adlandıran öğrenciye 3 puan, ikisini ya da üçünü doğru adlandırana 2 puan verilir.'),
       ('Afişin alt sırasının hangi evreden ayrıldığını ve bunun nedenini yazınız.',
        'Önyıldız evresinden ayrılmaktadır; çünkü yıldızın izleyeceği yol başlangıçtaki kütlesine bağlıdır.',
        3,
        'Ayrıldığı evreyi doğru yazıp nedeni yazmayan öğrenciye 1 puan verilir.'),
       ('Afişte kara delik gösterilmemiştir. Afişi daha eksiksiz hâle getirmek için kara deliği nereye ve nasıl eklersiniz?',
        "Süpernova resminden çıkan ikinci bir okla, nötron yıldızının yanına eklenir; okun yanına 'kütle çok büyükse' açıklaması konur.",
        3,
        'Kara deliği süpernovadan sonra ekleyip kütle koşulunu belirtmeyen öğrenciye 2 puan verilir.')]})

O.append({'tip': 'veri yorumlama',
 'z': 'kolay',
 'g': 'P44',
 'k': "Bir planetaryum broşüründe, Güneş'in bugünkü hâli ile gelecekte geçireceği iki evredeki yaklaşık çapları ve yüzey renkleri verilmiştir.",
 'p': [("Tablodaki verilere göre Güneş'in çapının kırmızı dev ve beyaz cüce evrelerinde nasıl değişeceğini yazınız.",
        "Kırmızı dev evresinde bugünkünün yaklaşık 100 katına çıkacak, beyaz cüce evresinde ise bugünkünün yaklaşık 100'de 1'ine (0,01) inecektir.",
        3,
        "Yalnız bir evredeki değişimi doğru yazan öğrenciye 1 puan; yönleri doğru ('büyür', 'küçülür') yazıp oranları vermeyen öğrenciye 2 puan verilir."),
       ("Kırmızı dev evresinde Güneş'in yüzey renginin kırmızıya dönmesinin yüzey sıcaklığı hakkında ne gösterdiğini açıklayınız.",
        'Yüzey sıcaklığının bugünkünden düşük olacağını gösterir; kırmızı yıldızların yüzey sıcaklığı sarı yıldızlarınkinden düşüktür.',
        3,
        "'Değişir' deyip yönünü belirtmeyen öğrenciye puan verilmez; yönü doğru yazıp gerekçesiz bırakan öğrenciye 2 puan verilir."),
       ('Kırmızı dev ile beyaz cüce evreleri arasında yer alan evreyi ve bu evrede ne olduğunu yazınız.',
        'Gezegenimsi bulutsu; Güneş dış katmanlarını uzaya atar ve ortada beyaz cüce olacak çekirdek kalır.',
        3,
        'Evrenin adını yazıp açıklamayan öğrenciye 2 puan verilir.')]})

O.append({'tip': 'ışık yılı yorumlama',
 'z': 'zor',
 'g': 'P75',
 'kurgu': 'KG1',
 'islev': 'Öğrenci süpernovaların görüldüğü yılları ve uzaklıklarını yalnız görselden alır.',
 'k': 'Bilim tarihi kitabında Dünya\'dan gözlenmiş üç süpernovanın kayıtlarını bulan Ayaz, bunları görüldükleri yıla göre sıraladı ve "İlk patlayan yıldız K\'dir." diye '
      'not düştü.',
 'p': [('K süpernovasının 1054 yılında görülen ışığının yıldızdan yaklaşık kaç yıl önce yola çıktığını, ışık yılı kavramını kullanarak açıklayınız.',
        "1054'ten yaklaşık 6 500 yıl önce yola çıkmıştır. Işık yılı, ışığın bir yılda aldığı yoldur; 6 500 ışık yılı uzaktan gelen ışık bu yolu 6 500 yılda alır.",
        3,
        '6 500 yılı yazıp ışık yılının uzaklık olduğunu belirtmeyen öğrenciye 2 puan verilir.'),
       ("Ayaz'ın notunu tablodaki uzaklıkları kullanarak değerlendiriniz ve üç yıldızı gerçekte patladıkları sıraya koyunuz.",
        'Not yanlıştır; önce görülmek önce patlamak anlamına gelmez. Işığı en uzun yoldan gelen M yaklaşık 12 milyon yıl, L yaklaşık 168 000 yıl, K yaklaşık 7 500 yıl '
        'önce patlamıştır. Sıra: M, L, K.',
        4,
        'Notun yanlış olduğunu gerekçesiyle yazıp sıralamayı yapmayan öğrenciye 2 puan; yalnız doğru sırayı yazan öğrenciye 2 puan verilir.'),
       ('Bu üç yıldızın patlamadan önceki kütlesiyle ilgili ortak bir çıkarımı, gerekçesiyle yazınız.',
        'Üçü de büyük kütleliydi; kütlesi büyük yıldızlar yaşamlarının sonunda süpernova olarak patlar, Güneş gibi küçük kütleli yıldızlar bu yolu izlemez.',
        3,
        'Büyük kütleli olduklarını yazıp süpernovayla ilişkilendirmeyen öğrenciye 1 puan verilir.')]})

O.append({'tip': 'görüş değerlendirme',
 'z': 'kolay',
 'kurgu': 'KG18',
 'k': 'Bir bilim dergisinin internet sayfasında "Yıldızlar ölünce ne olur?" yazısının altına iki okur yorum bıraktı.\n'
      'Cemre: "Ölen yıldızın maddesi tamamen yok olur, uzayda ondan hiçbir şey kalmaz."\n'
      'Poyraz: "Yıldızın maddesinin bir bölümü uzaya karışır ve yeni bir yıldızın yapısına katılabilir."',
 'p': [('Bilimsel bilgiyle uyumlu olan yorumu seçiniz ve gerekçenizi yazınız.',
        "Poyraz'ın yorumu uyumludur. Yıldızın dış katmanları gezegenimsi bulutsu ya da süpernova ile uzaya yayılır; bu gaz ve toz yeni bulutsulara karışıp yeni "
        'yıldızlara katılabilir.',
        3,
        "Poyraz'ı seçip maddenin uzaya nasıl yayıldığını yazmayan öğrenciye 1 puan verilir."),
       ("Cemre'nin yorumunu çürüten iki örneği, biri küçük biri büyük kütleli yıldız için olmak üzere yazınız.",
        'Küçük kütleli yıldızdan geriye beyaz cüce ve çevresinde yayılan gaz kabuğu kalır. Büyük kütleli yıldızdan geriye nötron yıldızı ya da kara delik ve süpernova '
        'kalıntısı kalır.',
        4,
        'Yalnız bir kütle için doğru örnek yazan öğrenciye 2 puan; iki cismi yazıp hangi kütleye ait olduğunu belirtmeyen öğrenciye 2 puan verilir.'),
       ("Cemre'nin yorumunu bilimsel bilgiye uygun tek bir cümleyle yeniden yazınız.",
        'Örneğin: "Ölen yıldızın maddesinin bir bölümü uzaya yayılır, kalan bölümü küçük ve yoğun bir gök cismi oluşturur."',
        2,
        'Yalnız uzaya yayılan bölümü ya da yalnız geride kalan cismi yazan öğrenciye 1 puan verilir.')]})

O.append({'tip': 'kavram yapılandırma',
 'z': 'orta',
 'kurgu': 'KG8',
 'k': 'Nil ile Eren "Yıldız Yolu" adlı kart oyununu oynuyor. Kazanmak için eldeki altı kartla bir yıldızın doğumundan ölümüne kadar eksiksiz bir yol kurmak gerekiyor; '
      "her oyuncu bir kez kart değiştirebiliyor. Nil'in elindeki kartlar şunlar: beyaz cüce, kırmızı süperdev, bulutsu, küçük kütleli yıldız, gezegenimsi bulutsu, "
      'önyıldız.',
 'p': [("Nil'in değiştirmesi gereken kartı ve yerine alması gereken kartı gerekçesiyle yazınız.",
        'Kırmızı süperdev kartını verip kırmızı dev kartını almalıdır; elindeki yol küçük kütleli yıldıza aittir, kırmızı süperdev ise büyük kütleli yıldızlarda '
        'görülür.',
        3,
        'Verilecek kartı doğru seçip yerine alınacak kartı yazmayan öğrenciye 1 puan; iki kartı doğru yazıp gerekçe vermeyen öğrenciye 2 puan verilir.'),
       ("Kart değişiminden sonra Nil'in kuracağı yolu baştan sona sıralayınız.",
        'Bulutsu, önyıldız, küçük kütleli yıldız, kırmızı dev, gezegenimsi bulutsu, beyaz cüce.',
        3,
        'Yalnız iki komşu kartın yerini karıştıran öğrenciye 2 puan; başlangıcı ve sonu doğru, ortası karışık olan sıraya 1 puan verilir.'),
       ("Eren büyük kütleli bir yıldızın yolunu kuruyor. Nil'in ilk elindeki kartlardan Eren'in de kullanabileceklerini nedeniyle yazınız.",
        'Bulutsu ve önyıldız, bütün yıldızların ortak başlangıcı olduğu için; kırmızı süperdev de büyük kütleli yıldızların evresi olduğu için kullanılabilir.',
        4,
        'Üç karttan ikisini nedeniyle yazan öğrenciye 3 puan, yalnız birini nedeniyle yazan öğrenciye 1 puan verilir.')]})

O.append({'tip': 'veriye dayalı tahmin',
 'z': 'zor',
 'g': 'P43',
 'k': 'Gök bilimciler, iki yıldız kümesinde ana evredeki yıldızları renklerine göre saydı. Her kümedeki yıldızlar aynı bulutsuda yaklaşık aynı zamanda doğmuştur. Ana '
      'evredeki mavi yıldızlar büyük kütleli, turuncu ve kırmızı yıldızlar ise küçük kütleli yıldızlardır.',
 'p': [('Sütun grafiğine göre iki küme arasındaki en belirgin farkı yazınız.',
        'A kümesinde 12 mavi ve 20 beyaz yıldız vardır; B kümesinde mavi yıldız hiç yoktur, beyaz yıldız yalnız 2 tanedir.',
        3,
        "Farkı 'B'de mavi yıldız yok' biçiminde yazıp sayılarla desteklemeyen öğrenciye 2 puan verilir."),
       ('Hangi kümenin daha yaşlı olduğunu tahmin ediniz ve tahmininizi yıldızların kütlesi ile ana evre süresi arasındaki ilişkiye dayandırınız.',
        'B kümesi daha yaşlıdır. Büyük kütleli mavi yıldızlar yakıtlarını hızla tükettiği için ana evrede kısa kalır. B kümesindeki mavi yıldızlar ana evreyi çoktan '
        'bitirmiş olmalıdır; A kümesinde ise hâlâ ana evrededirler.',
        4,
        "B'yi seçip yalnız 'mavi yıldızı yok' diyen öğrenciye 2 puan; kütle ile yaşam süresi ilişkisini yazıp mavi yıldızların ana evreyi bitirdiği sonucunu açıkça "
        'bağlamayan öğrenciye 3 puan verilir.'),
       ('B kümesindeki mavi yıldızların bugün hangi evrelerde ya da hangi gök cismi olarak bulunabileceğini yazınız.',
        'Kırmızı süperdev evresinde olabilirler ya da süpernova olarak patlamış ve geride nötron yıldızı veya kara delik bırakmış olabilirler.',
        3,
        "Süpernovayı yazıp geride kalan gök cismini yazmayan öğrenciye 2 puan; yalnız 'öldüler' yazana puan verilmez.")]})

O.append({'tip': 'gözlem yorumlama',
 'z': 'orta',
 'g': 'P45',
 'k': 'Bir gözlemevi, gökyüzünün aynı küçük bölgesini yıllarca fotoğrafladı. Birinci fotoğrafta sönük kırmızımsı bir yıldız, bir yıl sonraki fotoğrafta aynı yerde '
      'çevresindeki bütün yıldızlardan parlak bir ışık, yirmi yıl sonraki fotoğrafta ise aynı yerde dışa doğru yayılan düzensiz bir gaz bulutu ve ortasında çok küçük '
      'bir nokta görülüyor.',
 'p': [('Fotoğraflardaki değişime göre bu bölgede hangi olay gerçekleşmiştir? Gerekçesiyle yazınız.',
        'Süpernova patlaması gerçekleşmiştir. Yıldız kısa sürede çevresindeki bütün yıldızlardan parlak hâle gelmiş, ardından dışa doğru yayılan gaz kalıntısı '
        'oluşmuştur.',
        3,
        'Olayın adını doğru yazıp fotoğraflardaki kanıtı (ani parlama ya da dışa yayılan gaz) belirtmeyen öğrenciye 1 puan verilir.'),
       ('Birinci fotoğraftaki kırmızımsı yıldızın patlamadan önce bulunduğu evreyi ve kütlesiyle ilgili çıkarımınızı yazınız.',
        'Kırmızı süperdev evresinde olabilir; süpernova olarak patladığına göre büyük kütleli bir yıldızdır.',
        3,
        "Büyük kütleli olduğunu yazıp evreyi 'kırmızı dev' olarak yazan öğrenciye 2 puan verilir."),
       ("Üçüncü fotoğraftaki küçük nokta ne olabilir? Güneş'in yaşamının sonunda böyle bir görüntünün oluşmayacağını açıklayınız.",
        'Çöken çekirdekten oluşan nötron yıldızı olabilir. Güneş küçük kütleli olduğu için süpernova olarak patlamaz; dış katmanlarını yavaşça atarak gezegenimsi '
        'bulutsu oluşturur ve geride beyaz cüce kalır.',
        4,
        "Noktayı doğru adlandırıp Güneş açıklamasını yapmayan öğrenciye 2 puan; Güneş açıklamasını yapıp noktayı 'beyaz cüce' olarak yazana 2 puan verilir.")]})
