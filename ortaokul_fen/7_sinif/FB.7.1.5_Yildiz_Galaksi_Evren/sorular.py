KOD="FB.7.1.5"; AD="Yıldız, galaksi ve evren kavramlarını açıklayarak yapılandırabilme"
from ciz import *
import textwrap
import numpy as np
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
def _ok(ax,a,b,c="#444"):
    ax.annotate("",b,a,arrowprops=dict(arrowstyle="-|>",lw=1.3,color=c),zorder=2)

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

def grid(hucre,sutun=3,gen=(6.2,3.0),w=16,fs=9):
    def f(ax):
        sat=(len(hucre)+sutun-1)//sutun
        ax.set_xlim(0,sutun); ax.set_ylim(0,sat); ax.axis("off")
        for i,t in enumerate(hucre):
            r,c=divmod(i,sutun)
            ax.add_patch(mp.Rectangle((c,sat-1-r),1,1,fc="#f5f9ff",ec="#37474f",lw=1.4))
            ax.text(c+.07,sat-1-r+.9,str(i+1),fontsize=9,weight="bold",va="top",bbox=dict(boxstyle="circle,pad=.2",fc="#fff9c4",ec="#555"))
            ax.text(c+.5,sat-1-r+.42,textwrap.fill(t,w),ha="center",va="center",fontsize=fs)
    return (f,gen)

def venn(sol,orta,sag,b1,b2,gen=(5.8,3.7)):
    def f(ax):
        ax.set_xlim(-3.7,3.7); ax.set_ylim(-2.2,2.5); ax.set_aspect("equal"); ax.axis("off")
        ax.add_patch(mp.Circle((-.95,0),1.95,fc="#fff59d",ec="#f9a825",alpha=.55,lw=1.5))
        ax.add_patch(mp.Circle((.95,0),1.95,fc="#90caf9",ec="#1565c0",alpha=.55,lw=1.5))
        ax.text(-1.7,2.15,b1,ha="center",fontsize=9.5,weight="bold"); ax.text(1.7,2.15,b2,ha="center",fontsize=9.5,weight="bold")
        for xs,L in ((-1.95,sol),(0,orta),(1.95,sag)):
            for i,t in enumerate(L): ax.text(xs,.95-.75*i,t,ha="center",va="center",fontsize=8.5)
    return (f,gen)

def eslestir(sol,sag,gen=(6.4,3.0)):
    def f(ax):
        n=len(sol); ax.set_xlim(0,10); ax.set_ylim(-.1,n); ax.axis("off")
        for i,t in enumerate(sol):
            _kutu(ax,1.4,n-i-.5,f"{i+1}. {t}",fc="#fff3e0",ec="#e65100",fs=9.5)
        for i,t in enumerate(sag):
            _kutu(ax,6.6,n-i-.5,f"{'abcd'[i]}) {t}",w=46,fs=8.6,fc="#e8f5e9",ec="#2e7d32",stil="round,pad=.4")
    return (f,gen)

def kavram_7115(bos=False):
    def f(ax):
        ax.set_xlim(-.3,10.5); ax.set_ylim(-.4,4.4); ax.axis("off")
        B=[("Evren",(1.0,3.6)),("K" if not bos else "1",(4.3,3.6)),("Samanyolu" if not bos else "2",(8.2,3.6)),("L" if not bos else "3",(8.2,.9)),
           ("M" if not bos else "4",(4.3,1.9)),("Güneş" if not bos else "5",(1.0,1.9)),("Dünya",(1.0,.2))]
        for t,(x,y) in B:
            harf=len(t)==1
            ax.text(x,y,t,ha="center",va="center",fontsize=12 if harf else 9.5,weight="bold",
                    bbox=dict(boxstyle="circle,pad=.45" if harf else "round,pad=.4",fc="#fff59d" if harf else "#e3f2fd",ec="#555",lw=1.2))
        def ok_(a,b,et,tx,ty,ha="center"):
            _ok(ax,a,b); ax.text(tx,ty,et,ha=ha,va="center",fontsize=8.3,style="italic",color="#333")
        ok_((1.75,3.6),(3.8,3.6),"çok sayıda içerir",2.75,3.88)
        ok_((4.8,3.6),(7.35,3.6),"bir örneği",6.1,3.88)
        ok_((8.2,3.25),(8.2,1.3),"en yakın büyük\nkomşusu",8.35,2.3,"left")
        ok_((7.45,3.3),(4.75,2.15),"yüz milyarlarca\niçerir",5.3,3.0)
        ok_((3.8,1.9),(1.65,1.9),"bunlardan biri",2.7,2.18)
        ok_((1.0,1.55),(1.0,.55),"çevresinde dolanan\ngezegenlerden biri",1.2,1.05,"left")
    return (f,(6.4,3.2))

def istasyon(notlar):
    def f(ax):
        ax.set_xlim(0,10); ax.set_ylim(0,6.2); ax.axis("off")
        for i,(baslik,t) in enumerate(notlar):
            r,c=divmod(i,2); x0=c*5+.1; y0=3.15-r*3.1
            ax.add_patch(mp.FancyBboxPatch((x0,y0),4.7,2.9,boxstyle="round,pad=0,rounding_size=.2",fc="#eceff1",ec="#455a64",lw=1.3))
            ax.text(x0+2.35,y0+2.6,baslik,ha="center",va="center",fontsize=9.5,weight="bold")
            ax.text(x0+2.35,y0+1.2,textwrap.fill(t,34),ha="center",va="center",fontsize=8.6,
                    bbox=dict(boxstyle="square,pad=.5",fc="#fff59d",ec="#f9a825"))
    return (f,(6.4,4.0))

def afis_akis(adim,baslik):
    def f(ax):
        n=len(adim); ax.set_xlim(-.2,n*2.6-.4); ax.set_ylim(-.9,1.2); ax.axis("off")
        ax.add_patch(mp.FancyBboxPatch((-.15,-.85),n*2.6-.35,2.0,boxstyle="round,pad=0,rounding_size=.15",fc="#fffde7",ec="#8d6e63",lw=1.4))
        ax.text((n*2.6-.6)/2,.88,baslik,ha="center",fontsize=9.5,weight="bold")
        for i,t in enumerate(adim):
            _kutu(ax,i*2.6+1.0,0,t,w=12,fs=9,fc="#e8eaf6",ec="#3949ab")
            if i<n-1: _ok(ax,(i*2.6+1.85,0),(i*2.6+2.2,0))
    return (f,(6.4,1.8))

def zaman_cizelgesi(olay):
    def f(ax):
        n=len(olay); ax.set_xlim(-.6,n-.4); ax.set_ylim(-2.3,2.3); ax.axis("off")
        _ok(ax,(-.5,0),(n-.45,0),c="#333")
        for i,(zam,t) in enumerate(olay):
            yuk=1 if i%2==0 else -1
            ax.plot(i,0,"o",ms=8,c="#5e35b1",zorder=3); ax.plot([i,i],[0,.35*yuk],c="#5e35b1",lw=1)
            ax.text(i,.45*yuk,zam,ha="center",va="bottom" if yuk>0 else "top",fontsize=9,weight="bold",color="#4527a0")
            ax.text(i,.95*yuk,textwrap.fill(t,17),ha="center",va="bottom" if yuk>0 else "top",fontsize=8.3)
        ax.text(n-.45,.15,"Bugün",ha="right",va="bottom",fontsize=8.5,weight="bold")
        ax.text(-.5,-2.25,"(Çizelge ölçekli değildir; olaylar yalnız sıraya göre yerleştirilmiştir.)",fontsize=8,color="#555")
    return (f,(6.4,3.3))

def zoom_paneller():
    def f(ax):
        ax.set_xlim(-.1,10.5); ax.set_ylim(-.75,2.3); ax.set_aspect("equal"); ax.axis("off"); rng=np.random.default_rng(5)
        for i,h in enumerate("KLMN"):
            x0=i*2.65; ax.add_patch(mp.Rectangle((x0,0),2.2,2.2,fc="#0b1026",ec="#333"))
            ax.text(x0+1.1,-.4,h,ha="center",va="center",fontsize=12,weight="bold")
            cx,cy=x0+1.1,1.1
            if h=="K":
                for _ in range(22):
                    ax.add_patch(mp.Ellipse((x0+.18+rng.random()*1.84,.18+rng.random()*1.84),.12+rng.random()*.2,.06+rng.random()*.08,
                                            angle=rng.random()*180,fc=rng.choice(["#fff3c4","#cfd8dc","#ffccbc","#bbdefb"]),ec="none"))
            elif h=="L":
                dunya(ax,cx,cy,.75)
            elif h=="M":
                for k in range(2):
                    t=np.linspace(.3,3.2,400); r=.11*np.exp(.55*t); a=t+k*np.pi
                    ax.scatter(cx+r*np.cos(a)+rng.normal(0,.04,400),cy+r*np.sin(a)+rng.normal(0,.04,400),s=.7,c="#cfd8dc")
                ax.scatter(cx+rng.normal(0,.07,150),cy+rng.normal(0,.07,150),s=.8,c="#fff3c4")
                ax.add_patch(mp.Circle((cx+.55,cy-.42),.09,fc="none",ec="#ff5252",lw=1.8))
            else:
                ax.add_patch(mp.Circle((cx,cy),.16,fc="#ffd54f",ec="#ff8f00"))
                for r,a in ((.38,1.2),(.6,3.6),(.85,5.4)):
                    ax.add_patch(mp.Circle((cx,cy),r,fc="none",ec="#90a4ae",lw=.8))
                    ax.plot(cx+r*np.cos(a),cy+r*np.sin(a),"o",ms=4 if r!=.6 else 5,c="#64b5f6" if r==.6 else "#bcaaa4")
                ax.add_patch(mp.Circle((cx+.6*np.cos(3.6),cy+.6*np.sin(3.6)),.11,fc="none",ec="#ff5252",lw=1.6))
    return (f,(6.4,2.0))

def gorus_hatti():
    def f(ax):
        ax.set_xlim(-.9,11.2); ax.set_ylim(-2.6,4.3); ax.axis("off")
        dunya(ax,0,0,.3); ax.text(0,-.45,"Dünya",ha="center",va="top",fontsize=9)
        Y=[("A",16,2.6,"80"),("B",8,7.6,"430"),("C",-1,4.2,"150"),("D",-11,6.2,"300")]
        ax.plot([9.6,9.6],[-2.4,3.4],c="#1565c0",lw=2.5); ax.text(9.6,4.25,"Gökyüzünde görünüş",fontsize=8.8,ha="center",va="top",color="#1565c0",weight="bold")
        P=[]
        for h,aci,d,u in Y:
            a=np.radians(aci); x,y=d*np.cos(a),d*np.sin(a); py=9.6*np.tan(a); P.append(py)
            ax.plot([.3,9.6],[.3*np.tan(a),py],ls="--",c="#9e9e9e",lw=.9)
            ax.plot(x,y,"*",ms=15,c="#ffb300",mec="#e65100"); ax.text(x,y+.32,f"{h} ({u} ışık yılı)",ha="center",fontsize=8.6)
            ax.plot(9.6,py,"*",ms=11,c="#ffb300",mec="#e65100"); ax.text(10.0,py,h,va="center",fontsize=9.5,weight="bold")
        ax.text(4.5,-2.45,"(Uzaklıklar ölçekli değildir.)",ha="center",fontsize=8,color="#555")
    return (f,(6.4,3.3))

def cift_ic_ice():
    def f(ax):
        ax.set_xlim(-8.6,8.6); ax.set_ylim(-3,2.9); ax.set_aspect("equal"); ax.axis("off")
        for x0,et,renk in ((-4.3,("Türkiye","Ankara","Çankaya ilçesi","Evim"),("#ffebee","#ffcdd2","#ef9a9a","#ffffff")),
                           (4.3,("Evren","Samanyolu Galaksisi","Güneş Sistemi","Dünya"),("#e8eaf6","#c5cae9","#fff59d","#90caf9"))):
            for i,(e,c) in enumerate(zip(et,renk)):
                w=8-i*1.9; h=5.2-i*1.25
                ax.add_patch(mp.FancyBboxPatch((x0-w/2,-h/2-i*.25),w,h,boxstyle="round,pad=0,rounding_size=.4",fc=c,ec="#333",lw=1.1))
                ax.text(x0,h/2-i*.25-.25,e,ha="center",va="top",fontsize=9,weight="bold")
        ax.text(0,0,"↔",ha="center",va="center",fontsize=20)
    return (f,(6.4,2.6))

def lamba_duzenek():
    def f(ax):
        ax.set_xlim(-.5,10.5); ax.set_ylim(-.6,5.2); ax.axis("off")
        ax.add_patch(mp.Rectangle((0,0),10,4.6,fc="#263238",ec="#111",lw=1.5))
        ax.text(5,4.85,"Karanlık oda (üstten görünüş)",ha="center",fontsize=9,weight="bold")
        ax.add_patch(mp.Circle((.6,2.3),.28,fc="#ffcc80",ec="#e65100")); ax.text(.6,1.75,"Gözlemci",ha="center",va="top",fontsize=8.6,color="w")
        for h,(x,y) in zip("KLMN",((3.2,3.2),(8.8,2.9),(5.5,1.9),(7.4,.9))):
            ax.plot([.88,x],[2.3,y],ls=":",c="#90a4ae",lw=.9)
            ax.plot(x,y,"o",ms=11,c="#fff59d",mec="#fbc02d"); ax.text(x,y+.32,h,ha="center",fontsize=10,weight="bold",color="w")
        ax.text(9.3,.25,"Masa lambaları",ha="right",fontsize=8.6,color="#fff59d")
    return (f,(6.0,3.0))


_TK={"buyukayi":([(0,.35),(0,-.45),(.95,-.6),(1.05,.05),(1.85,.3),(2.55,.38),(3.25,.05)],[(0,1),(1,2),(2,3),(3,0),(3,4),(4,5),(5,6)],12),
     "kucukayi":([(0,.9),(.45,.55),(.75,.15),(1.0,-.3),(1.65,-.2),(1.75,-.75),(1.1,-.85)],[(0,1),(1,2),(2,3),(3,4),(4,5),(5,6),(6,3)],8),
     "kralice":([(0,.4),(.6,-.4),(1.25,.05),(1.9,-.45),(2.5,.45)],[(0,1),(1,2),(2,3),(3,4)],11),
     "avci":([(0,1.0),(1.8,1.1),(.65,-.05),(.95,-.15),(1.25,-.25),(.2,-1.2),(1.95,-1.1)],[(0,2),(1,4),(2,3),(3,4),(2,5),(4,6),(0,1)],11)}
def takim_ozel(adlar,et):
    def f(ax):
        ax.set_facecolor("#0b1026"); ax.set_xticks([]); ax.set_yticks([]); x0=.4
        for a,e in zip(adlar,et):
            P,L,ms=_TK[a]; w=max(p[0] for p in P)
            for u,v in L: ax.plot([x0+P[u][0],x0+P[v][0]],[P[u][1],P[v][1]],c="#6f8fbf",lw=1.1)
            for x,y in P: ax.plot(x0+x,y,"*",ms=ms,c="w")
            ax.text(x0+w/2,-1.65,e,color="#fff59d",ha="center",fontsize=12,weight="bold")
            x0+=w+1.0
        ax.set_xlim(0,x0-.6); ax.set_ylim(-1.95,1.4); ax.set_aspect("equal")
    return f

# ---------------------------------------------------------------- kodla çizilen veri görselleri
CIZ={
 "P01":ic_ice(("K","Samanyolu Galaksisi","L","Dünya")),
 "P02":tablo(["Kerem'in Türkiye'deki adresi","Dünya'nın evrendeki adresi"],
             [["Evi","Dünya"],["Evinin bulunduğu mahalle","Güneş Sistemi"],["Türkiye","Samanyolu Galaksisi"],["Bütün ülkeleri içine alan Dünya","Evren"]],gen=(5.6,2.4),w=22),
 "P03":(cubuk(["Proxima\nCentauri","Sirius","Altair","Vega","Arcturus"],[4.2,8.6,17,25,37],"Dünya'ya uzaklık (ışık yılı)",
              renk=["#ffab91","#eceff1","#fff9c4","#b3e5fc","#ffcc80"])[0],(5.6,3.2)),
 "P04":(takim_ozel(["buyukayi","kucukayi","kralice","avci"],["1","2","3","4"]),(6.4,1.9)),
 "P05":galaksi_ciz((1.4,-.9),"Güneş Sistemi"),
 "P06":galaksi_ciz(yan=True),
 "P07":grid(["Güneş","Ay","Kutup Yıldızı","Venüs (Çoban Yıldızı)","Andromeda","Mars","Sirius","Kayan yıldız","Samanyolu"]),
 "P08":eslestir(["Yıldız","Takımyıldız","Galaksi","Evren"],
                ["Gökyüzünde belirli bir şekil oluşturuyormuş gibi görünen yıldız topluluğu",
                 "Bütün galaksileri, gök cisimlerini, maddeyi ve enerjiyi kapsayan bütün",
                 "Kendi ışığını ve ısısını üreten, gazdan oluşan gök cismi",
                 "Kütle çekimiyle bir arada tutulan milyarlarca yıldız, gaz ve toz"]),
 "P09":agac(["Güneş bir yıldızdır.","Güneş Sistemi, Samanyolu Galaksisi'nin içindedir.","Güneş bir gezegendir.",
             "Andromeda, Samanyolu'nda bulunan bir yıldızdır.","Samanyolu, Güneş Sistemi'nin bir parçasıdır.",
             "Ay kendi ışığını üretir.","Evren yalnız Samanyolu'ndan oluşur."]),
 "P10":venn(["Gaz ve toz içerir","Kütle çekimiyle\nbir arada durur","Örneği: Samanyolu"],["Yıldızlar\niçerir"],
            ["Gökyüzündeki\ngörünüşe göre\nadlandırılır","Yıldızları birbirinden\nçok uzak olabilir","Örneği: Andromeda"],"Galaksi","Takımyıldız"),
 "P11":kavram_7115(),
 "P13":(cizgi([0,1,2,3,4],[[0,9.5,19,28.5,38]],["Işığın aldığı yol"],"Işığın yolculuk süresi (yıl)","Işığın aldığı yol\n(trilyon km)",stil=("-o",))[0],(5.4,3.2)),
 "P14":istasyon([("1. istasyon: Yıldız","Kendi ışığını ve ısısını üreten gök cismidir. Örnek: Güneş, Sirius."),
                 ("2. istasyon: Takımyıldız","Gökyüzünde birbirine yakın görünen yıldızların oluşturduğu şekildir. Örnek: Kraliçe."),
                 ("3. istasyon: Galaksi","Kütle çekimiyle bir arada duran milyarlarca yıldız, gaz ve tozdur. Örnek: Andromeda."),
                 ("4. istasyon: Evren","Samanyolu Galaksisi'nin içindeki bütün gök cisimlerinin oluşturduğu bütündür.")]),
 "P15":afis_akis(["Dünya","Samanyolu Galaksisi","Güneş Sistemi","Evren"],"Evrendeki adresim (küçükten büyüğe)"),
 "P16":tablo(["Yıldız","Avcı'daki yeri","Dünya'ya yaklaşık uzaklığı"],
             [["Bellatrix","Omuz","250 ışık yılı"],["Betelgeuse","Omuz","550 ışık yılı"],["Rigel","Ayak","860 ışık yılı"],
              ["Alnitak","Kemer","1 200 ışık yılı"],["Alnilam","Kemer","2 000 ışık yılı"]],gen=(5.2,2.4)),
 "P22":tablo(["Gözlenen","Melis'in notu","Melis'in sınıflandırması"],
             [["Avcı'nın ortasında, bir çizgi boyunca dizilmiş üç parlak nokta","Takımyıldızın kemeri","Yıldız"],
              ["Kraliçe'nin yakınında soluk, bulanık bir leke","Dürbünle oval görünüyor","Galaksi"],
              ["Akşamları batıda çok parlak bir nokta","Halk arasında Çoban Yıldızı deniyor; haftalar içinde yıldızlara göre yeri değişti","Yıldız"],
              ["Küçükayı'nın kuyruğunun ucundaki parlak nokta","Gece boyunca yeri neredeyse hiç değişmiyor","Yıldız"]],gen=(6.4,3.2),w=16,fs=8.6),
 "P29":zaman_cizelgesi([("66 milyon yıl önce","Dinozorlar yok oldu."),("2,5 milyon yıl önce","Andromeda'dan bu gece gelen ışık yola çıktı."),
                        ("300 bin yıl önce","İlk modern insanlar ortaya çıktı."),("26 bin yıl önce","Samanyolu'nun merkezinden bu gece gelen ışık yola çıktı."),
                        ("430 yıl önce","Kutup Yıldızı'ndan bu gece gelen ışık yola çıktı."),("8 dakika önce","Güneş'ten şu an gelen ışık yola çıktı.")]),
 "P30":grid(["Güneş, Samanyolu Galaksisi'ndeki yıldızlardan biridir.","Andromeda, Samanyolu'na en yakın büyük galaksilerden biridir.",
             "Evrende yalnız iki galaksi vardır: Samanyolu ve Andromeda.","Işık yılı bir zaman birimidir.",
             "Bir takımyıldızdaki yıldızlar Dünya'dan farklı uzaklıklarda olabilir.","Güneş Sistemi, Samanyolu'nun tam merkezindedir."],gen=(6.4,2.8),w=20,fs=8.8),
 "P32":tablo(["Adım","Işığın yolculuk süresi","İşlem","Işığın aldığı yol (km)"],
             [["1","1 saniye","Verilen bilgi","300 000"],["2","1 dakika","300 000 × 60","18 000 000"],["3","1 saat","18 000 000 × 60","1 080 000 000"],
              ["4","1 gün","1 080 000 000 × 12","12 960 000 000"],["5","1 yıl","12 960 000 000 × 365","yaklaşık 4,7 trilyon"]],gen=(6.4,2.6),w=14),
 "P33":zoom_paneller(),
 "P34":gorus_hatti(),
 # OYSS
 "P37":tablo(["Gök cismi","Dünya'ya yaklaşık uzaklığı","Samanyolu'nun içinde mi?"],
             [["Ay","1,3 ışık saniyesi","?"],["Güneş","8 ışık dakikası","?"],["Sirius","8,6 ışık yılı","?"],["Andromeda","2 500 000 ışık yılı","?"]],gen=(6.0,2.2)),
 "P41":(cubuk(["Dubhe","Merak","Phecda","Megrez","Alioth","Mizar","Alkaid"],[123,79,84,81,83,83,104],"Dünya'ya uzaklık (ışık yılı)",renk="#90caf9")[0],(6.0,3.2)),
 "P42":lamba_duzenek(),
 "P44":tablo(["İstasyon","Konu","Grubun yapacağı iş","Kullanılacak malzeme"],
             [["1","Yıldız","Yıldız ile gezegeni karşılaştıran bir tablo hazırlamak","Kaynak metin, tablo kâğıdı"],
              ["2","Takımyıldız","Büyükayı, Küçükayı, Kraliçe ve Avcı'yı gök atlasında bulup çizmek","Gök atlası, siyah karton, yıldız etiketi"],
              ["3","Galaksi","Samanyolu ve Andromeda için bilgi kartı hazırlamak","Fotoğraflar, bilgi kartı"],
              ["4","Evren","?","?"]],gen=(6.4,2.8),w=14,fs=8.6),
 }

# ---------------------------------------------------------------- Gemini istemleri
_ISARET="Markers are small solid light-grey geometric symbols with a dark outline (star, triangle, circle, square), each placed beside the object with a thin light-grey leader line whose end touches the indicated object; use each symbol only once."
GEM={
 "P17":("Two equal panels side by side, flat textbook illustration style, same hillside viewpoint looking up at the same clear moonless night sky. Panel 1: a dark village with a few small dim house lights; the sky is full of stars and a broad, soft, milky band of faint light with darker patches crosses the whole sky diagonally. Panel 2: the same scene seen from a brightly lit city with streetlights, illuminated buildings and an orange glow above the horizon; only a handful of bright stars are visible and the milky band cannot be seen at all. No text, letters or numbers; leave an empty band under the panels.",["Köyde","Şehirde"]),
 "P18":("Two panels side by side, flat textbook style. Panel 1: a dark autumn night sky over a simple hill silhouette; the Cassiopeia constellation drawn as five stars forming a clear W shape with faint connecting lines; below and to the right of the W, a tiny faint elongated fuzzy smudge. "+_ISARET+" Place a star marker pointing at the faint smudge. Panel 2: a view through binoculars (two overlapping black circles framing the view): the smudge now looks like a soft, elongated oval glow with a brighter centre, among scattered sharp point-like foreground stars. No text, letters or numbers; leave an empty band under the panels.",["Çıplak gözle","Dürbünle"]),
 "P19":("Single image, flat textbook style on a plain light background: a set of four Russian nesting dolls (matryoshka) shown side by side from largest on the left to smallest on the right, each opened slightly to show that the next one fits inside; the dolls have simple space-themed paintings: the largest is painted dark blue with tiny scattered spiral galaxies, the second with a single large spiral galaxy, the third with a yellow Sun and planet orbits, the smallest with a blue-green Earth. No text, letters or numbers; leave an empty band under the dolls.",["1","2","3","4"]),
 "P20":("Single image, flat textbook style: a clear night sky above a dark field silhouette, facing north. The Big Dipper (seven stars forming a saucepan shape: a four-star bowl and a three-star curved handle) is in the lower right. A dashed line starts from the two stars at the outer edge of the bowl and extends upward about five times their separation to a single moderately bright star. That star is the end of the handle of the Little Dipper, a smaller, fainter seven-star saucepan shape. A few random faint stars elsewhere. "+_ISARET+" Place a star marker pointing at the star where the dashed line ends, a triangle marker pointing at one of the two outer bowl stars of the Big Dipper, a circle marker pointing at a random bright star far to the left, and a square marker pointing at the middle star of the Big Dipper's handle. No text, letters or numbers.",[]),
 "P21":("Single image, flat textbook illustration style: a very deep space photograph of a tiny patch of sky, completely black background filled with hundreds of small galaxies of many shapes, sizes and colours: spiral, oval, irregular, edge-on streaks, reddish, white and bluish smudges, some extremely tiny. Only two or three objects are point-like foreground stars with four thin cross-shaped light spikes. No text, letters or numbers.",[]),
 "P23":("Single image, flat textbook style: a summer night sky over a calm dark lake with a short wooden pier silhouette. The Big Dipper (seven stars, saucepan shape) is clearly visible in the upper left. Across the middle of the sky a single short, thin, bright straight streak of light with a glowing head and fading tail crosses quickly (a meteor). "+_ISARET+" Place a star marker pointing at the meteor streak and a triangle marker pointing at one star of the Big Dipper. No text, letters or numbers.",[]),
 "P24":("Single scene, flat textbook style, indoors: a large black umbrella is held open and upside-down above a seated student (seen from behind, no face). On the inner black fabric of the umbrella, small white dots are painted forming recognizable constellation shapes (a seven-star saucepan shape and a five-star W shape), connected with thin chalk lines; all the dots lie on the curved fabric. A small torch lights the inside of the umbrella. No text, letters or numbers.",[]),
 "P25":("Single image, flat textbook style: a long-exposure night photograph above a traditional round felt nomad tent (yurt) on a steppe, facing north. The stars have left many concentric circular arcs of light (star trails) all centred on one point in the sky. At the exact centre of the circles there is a single bright star that left almost no trail, only a short dot. Two horses are tied to a wooden post next to the tent. "+_ISARET+" Place a star marker pointing at the bright central star and a triangle marker pointing at one of the long circular star trails. No text, letters or numbers.",[]),
 "P31":("Single image, flat textbook style: a very dark moonless sky above the white dome of a mountaintop observatory, with the Milky Way rising as a bright, broad band of countless stars. Running along the middle of the bright band are irregular dark lanes and patches where the background stars are hidden. "+_ISARET+" Place a star marker pointing at the brightest, densest part of the band, and a triangle marker pointing at one of the dark lanes inside the band. No text, letters or numbers.",[]),
 # OYSS
 "P38":("Single image, flat textbook style: a clear moonless summer night over a high-altitude observatory with two white domes on a rocky mountain top in eastern Anatolia (snowy peaks in the background, no city lights). The Milky Way arches across the whole sky as a broad, glowing band of countless stars with darker dusty patches. A few students with a small telescope stand beside the domes (silhouettes only). No text, letters or numbers.",[]),
 "P40":("Single scene, flat textbook style, a dark bedroom: on a desk, an empty tin can standing UPSIDE DOWN, so its closed flat bottom is on top facing the ceiling; that top disc has exactly seven small punched holes arranged in a saucepan shape; a lit torch is hidden inside under the can (only a faint glow at the lower rim); seven thin light beams rise only from the seven holes; the side wall of the can has no holes and nothing sticks out of the can. On the ceiling, bright dots of light form a pattern of seven dots in a saucepan shape. A hammer and a thick nail lie beside the can on the desk. No text, letters or numbers.",[]),
 "P43":("Single image, flat textbook style, dark navy space background: the Andromeda galaxy seen at an angle as a large, elongated oval spiral of soft white-blue light with a very bright yellowish centre and dark dusty spiral lanes. Two small, faint, roundish fuzzy companion glows sit just outside the oval (one above, one below). Several sharp point-like stars are scattered in front of the whole scene. "+_ISARET+" Place a star marker pointing at the bright centre of the large oval, a triangle marker pointing at one of the sharp foreground point stars, and a circle marker pointing at one of the small fuzzy companion glows. No text, letters or numbers.",[]),
 "P46":("Single image, flat textbook style: a student-made classroom poster pinned to a cork board. On the poster, a spiral galaxy is drawn seen from above with two bright arms. A small yellow dot is drawn exactly at the very centre of the galaxy. Around the galaxy, the dark background of the poster is completely empty: no other galaxies or objects. "+_ISARET+" Place a star marker pointing at the small yellow dot at the centre and a triangle marker pointing at the empty dark background area of the poster. No text, letters or numbers.",[]),
}

# ---------------------------------------------------------------- TEST
T=[]
def t(**k): T.append(k)

# ---- v3 denetim (22.12.2026): yeni görseller

CIZ["P10"]=venn(["Gaz ve toz içerir","Kütle çekimiyle\nbir arada durur","Örneği: Samanyolu"],["Yıldızlar\niçerir"],["Gökyüzündeki\ngörünüşe göre\nadlandırılır","Dünya'dan bakınca\nbir şekle benzetilir","Örneği: Andromeda"],"Galaksi","Takımyıldız")
CIZ["P70"]=tablo(["Galaksi","Çapı","Samanyolu'na uzaklığı"],
    [["Samanyolu","100 000 ışık yılı","-"],["Andromeda","220 000 ışık yılı","2 500 000 ışık yılı"],["Üçgen","60 000 ışık yılı","2 700 000 ışık yılı"],["Büyük Macellan","30 000 ışık yılı","160 000 ışık yılı"]],w=24,gen=(6.0,2.4))
def _klasor():
    def f(ax):
        S=[(0,"Evren",1),(1,"Samanyolu Galaksisi",1),(2,"Güneş Sistemi",1),(3,"Dünya",0),(3,"Mars",0),(3,"Kutup Yıldızı",0),(2,"Sirius",0),(2,"Andromeda",0)]
        ax.set_xlim(-.3,8.2); ax.set_ylim(-len(S)+.3,.7); ax.axis("off")
        for i,(d,t,kl) in enumerate(S):
            x=d*1.1; y=-i
            if d:
                u=max(j for j in range(i) if S[j][0]==d-1); ax.plot([x-.78,x-.78,x-.1],[-u-.3,y,y],c="#888",lw=1.1,zorder=1)
            if kl:
                ax.add_patch(Rectangle((x,y-.25),.6,.46,fc="#ffe082",ec="#8d6e63",lw=1.1)); ax.add_patch(Rectangle((x,y+.21),.28,.1,fc="#ffe082",ec="#8d6e63",lw=1.1))
            else:
                ax.add_patch(Rectangle((x+.08,y-.28),.44,.56,fc="white",ec="#1565c0",lw=1.1)); ax.plot([x+.18,x+.42],[y+.08,y+.08],c="#1565c0",lw=1); ax.plot([x+.18,x+.42],[y-.08,y-.08],c="#1565c0",lw=1)
            ax.text(x+.8,y,t,va="center",fontsize=10,weight="bold" if kl else "normal")
        ax.add_patch(Rectangle((6.2,-1.25),.5,.4,fc="#ffe082",ec="#8d6e63")); ax.text(6.85,-1.05,"klasör",va="center",fontsize=9)
        ax.add_patch(Rectangle((6.25,-2.28),.4,.5,fc="white",ec="#1565c0")); ax.text(6.85,-2.03,"fotoğraf",va="center",fontsize=9)
    return (f,(5.8,3.4))
CIZ["P71"]=_klasor()
CIZ["P72"]=tablo(["Satırdaki yapı, sütundaki yapıyı kapsar mı?","K","L","M","N"],
    [["K","-","Hayır","Evet","Hayır"],["L","Evet","-","Evet","Evet"],["M","Hayır","Hayır","-","Hayır"],["N","Evet","Hayır","Evet","-"]],w=22,gen=(5.8,2.4))
CIZ["P73"]=tablo(["Sinyalin gönderildiği yer","Dünya'ya uzaklığı"],
    [["Ay","1,3 ışık saniyesi"],["Mars (mesajın gönderildiği gün)","12 ışık dakikası"],["Proxima Centauri yıldızı","4,2 ışık yılı"]],w=32,gen=(5.4,1.9))
CIZ["P74"]=tablo(["Yer","Aynı yedi yıldıza verilen ad"],
    [["Eski Türkler","Yedigen"],["Fransa","Tencere"],["İngiltere","Saban"],["Kuzey Amerika","Büyük Kepçe"]],w=30,gen=(4.8,2.1))


t(tip="hiyerarşi kurma",kalip="görselli",z="kolay",g="P01",
  k="Fen dersinde Duru, Dünya'nın evrendeki yerini iç içe kutularla gösteren bir çizim yaptı; iki kutunun adını yazmak yerine K ve L harflerini kullandı.\n\n**Duru'nun çiziminde K ve L ile gösterilen yapılar sırasıyla hangileridir?**",
  s=["Evren - Güneş Sistemi","Güneş Sistemi - Evren","Evren - Andromeda Galaksisi","Takımyıldız - Güneş Sistemi"],
  cel=[None,"Güneş Sistemi, Samanyolu Galaksisi'nin içindedir; Samanyolu'nu kapsayan en dış kutu olamaz.",
       "Andromeda ayrı bir galaksidir; Samanyolu'nun içinde değildir ve Dünya'yı kapsamaz.",
       "Takımyıldız, gökyüzündeki görünüşe göre adlandırılan yıldız topluluğudur; galaksileri kapsayan bir yapı değildir."],
  coz="En dıştaki K kutusu Samanyolu Galaksisi'ni de içine aldığına göre bütün galaksileri kapsayan evrendir. Samanyolu ile Dünya arasındaki L kutusu, Güneş'i ve çevresinde dolanan gezegenleri içeren Güneş Sistemi'dir. 'Güneş Sistemi - Evren' en güçlü çeldiricidir; harflerin yerini karıştırıp büyükten küçüğe sırayı ters kuran öğrenciyi yakalar.")

T.append({'tip': 'model-benzetme',
 'kalip': 'görselli',
 'z': 'zor',
 'g': 'P02',
 'k': "Kerem, evinin Türkiye'deki konumu ile Dünya'nın evrendeki konumu arasında bir benzetme kurdu ve bunu tabloya aktardı. Tablonun her satırında birbirine karşılık "
      'gelen yapılar yer alıyor.\n'
      '\n'
      "**Kerem'in tablosundaki benzetmeye göre Türkiye'deki diğer mahallelerin evrendeki karşılığı hangisidir?**",
 's': ["Samanyolu'ndaki başka yıldız sistemleri", "Güneş Sistemi'ndeki diğer gezegenler", 'Evrendeki diğer galaksiler', "Dünya'nın uydusu Ay"],
 'cel': [None,
         "Diğer gezegenler, mahalledeki diğer evlere karşılık gelir; çünkü Dünya da Güneş Sistemi'ndeki gezegenlerden biridir.",
         "Diğer galaksiler, Türkiye'nin karşılığı Samanyolu olduğuna göre Dünya'daki diğer ülkelere karşılık gelir.",
         "Ay, Dünya'nın çevresinde dolanır; benzetmede evin bir parçası ya da bahçesi gibi düşünülebilir, başka bir mahalle değildir."],
 'coz': "Tabloda mahalle Güneş Sistemi'ne, Türkiye ise Samanyolu Galaksisi'ne karşılık gelmektedir. Türkiye'de birçok mahalle olduğu gibi Samanyolu'nda da Güneş gibi "
        "çok sayıda yıldız ve bu yıldızların çevresindeki gök cisimleri vardır. 'Güneş Sistemi'ndeki diğer gezegenler' en güçlü çeldiricidir; benzetmede bir basamak "
        'aşağıda kalarak mahalleyi değil evleri karşılaştıran öğrenciyi yakalar.'})

t(tip="veri yorumlama",kalip="grafikli",z="orta",g="P03",
  k="On üç yaşındaki Nisa, gözlem kulübünde beş yıldızın Dünya'ya uzaklığını sütun grafiğine aktardı. Işık yılı, ışığın bir yılda aldığı yoldur.\n\n**Nisa'nın grafiğine göre bu gece Nisa'nın gözüne ulaşan ışığı, Nisa doğmadan önce yola çıkmış olan yıldızlar hangileridir?**",
  s=["Altair, Vega ve Arcturus","Proxima Centauri ve Sirius","Yalnız Arcturus","Sirius, Altair, Vega ve Arcturus"],
  cel=[None,"Bu iki yıldızın ışığı 4,2 ve 8,6 yılda gelir; yani Nisa doğduktan sonra yola çıkmıştır.",
       "Uzaklığı 13 ışık yılından fazla olan tek yıldız Arcturus değildir; Altair (17) ve Vega (25) da bu koşulu sağlar.",
       "Sirius 8,6 ışık yılı uzaktadır; ışığı yaklaşık 8,6 yıl önce, Nisa doğduktan sonra yola çıkmıştır."],
  coz="Bir yıldız kaç ışık yılı uzaktaysa ondan gelen ışık o kadar yılda Dünya'ya ulaşır. Nisa 13 yaşında olduğuna göre uzaklığı 13 ışık yılından fazla olan yıldızların ışığı o doğmadan önce yola çıkmıştır: Altair (17), Vega (25) ve Arcturus (37). 'Sirius, Altair, Vega ve Arcturus' en güçlü çeldiricidir; grafikte orta yükseklikteki Sirius'un değerini 13 ile karşılaştırmadan seçen öğrenciyi yakalar.")

t(tip="sınıflandırma",kalip="görselli",z="kolay",g="P04",
  k="Gök atlasından dört takımyıldızın çizimini çıkaran Selim, bunları numaralandırarak panoya astı.\n\n**Selim'in panosundaki takımyıldızlardan hangisi Kutup Yıldızı'nı içerir, hangisinin ortasında yan yana dizilmiş üç yıldızdan oluşan bir kemer vardır?**",
  s=["2 ve 4","1 ve 4","2 ve 3","1 ve 3"],
  cel=[None,"1 Büyükayı'dır; kepçe biçimindedir, ancak Kutup Yıldızı Küçükayı'nın kuyruğunun ucundadır.",
       "3 Kraliçe'dir; W harfine benzer, ortasında kemer yoktur.",
       "1 Büyükayı, 3 Kraliçe'dir; ikisinde de istenen özellikler yoktur."],
  coz="Kutup Yıldızı, Küçükayı takımyıldızının kuyruğunun ucundaki yıldızdır; bu takımyıldız 2 numaralı çizimdir. Ortasında bir çizgi boyunca dizilmiş üç yıldızdan oluşan kemer, Avcı takımyıldızının (4) en bilinen özelliğidir. '1 ve 4' en güçlü çeldiricidir; Büyükayı ile Küçükayı'nın kepçe biçimlerini birbirine karıştıran öğrenciyi yakalar.")

t(tip="model yorumlama",kalip="görselli",z="kolay",g="P05",
  k="Fen kitabında Samanyolu Galaksisi'nin üstten görünüşü temsilî olarak çizilmiş ve Güneş Sistemi'nin yeri işaretlenmiştir. Kitapta Güneş Sistemi'nin galaksinin merkezine yaklaşık 26 000 ışık yılı uzaklıkta olduğu da yazıyor.\n\n**Temsilî çizime göre Güneş Sistemi'nin Samanyolu'ndaki konumu için hangisi doğrudur?**",
  s=["Galaksinin merkezinde değil, merkezden uzakta, sarmal kollardan birinin üzerindedir.",
     "Galaksinin tam merkezindedir.","Galaksinin dışında, ona uzaktan bakan bir konumdadır.",
     "Galaksinin merkezindeki yıldız Güneş'tir; gezegenler kollarda dolanır."],
  cel=[None,"İşaret merkezde değil, merkezin sağ altında, kollardan birinin üzerindedir.",
       "İşaret galaksinin içindeki yıldızların arasındadır; Güneş Sistemi Samanyolu'nun bir parçasıdır.",
       "Galaksinin merkezinde Güneş değil, çok sayıda yıldızın yoğun olarak bulunduğu bir bölge vardır."],
  coz="Çizimde Güneş Sistemi'ni gösteren işaret, galaksinin merkezinden uzakta, sarmal kollardan birinin üzerindedir; kitaptaki 26 000 ışık yılı bilgisi de merkezden uzak olduğunu gösterir. Güneş Sistemi, Samanyolu'ndaki yüz milyarlarca yıldızdan birinin çevresinde oluşmuş küçük bir sistemdir. 'Galaksinin tam merkezindedir' en güçlü çeldiricidir; Güneş'i evrenin ya da galaksinin merkezi sanan öğrenciyi yakalar.")

t(tip="neden-sonuç",kalip="görselli",z="zor",g="P06",
  k="Gök bilimcilere göre Samanyolu Galaksisi yandan bakıldığında çizimdeki gibi ince ve geniş bir diske benzer; Güneş Sistemi de bu diskin içinde yer alır. Karanlık bir gecede ise Samanyolu gökyüzünde uzun, soluk bir ışık şeridi gibi görünür.\n\n**Samanyolu'nun gökyüzünde bir şerit gibi görünmesinin nedeni hangisidir?**",
  s=["Diskin içinden disk boyunca baktığımızda çok sayıda yıldızın ışığı aynı doğrultuda üst üste gelir.",
     "Samanyolu yalnız bir sıra hâlinde dizilmiş yıldızlardan oluşur.",
     "Güneş Sistemi galaksinin dışında olduğu için galaksiyi karşıdan görürüz.",
     "Samanyolu, Dünya'nın atmosferinde oluşan ince bir bulut tabakasıdır."],
  cel=[None,"Çizime göre Samanyolu geniş bir disktir; yıldızlar tek sıra hâlinde dizilmez, diskin her yerine dağılmıştır.",
       "Güneş Sistemi diskin içindedir; galaksiyi dışarıdan göremeyiz.",
       "Samanyolu şeridi atmosferde değil, galaksideki yıldızların ışığından oluşur; teleskopla bakıldığında tek tek yıldızlar görülür."],
  coz="Güneş Sistemi galaksinin diskinin içindedir. Diskin düzlemi boyunca baktığımızda bakış doğrultumuzda çok sayıda yıldız bulunduğundan ışıkları birleşerek uzun bir şerit oluşturur; diske dik doğrultularda ise daha az yıldız görürüz. 'Galaksiyi karşıdan görürüz' en güçlü çeldiricidir; şeridi galaksinin dışarıdan çekilmiş bir fotoğrafı gibi düşünen öğrenciyi yakalar.")

t(tip="sınıflandırma",kalip="görselli",z="kolay",g="P07",
  k="Yapılandırılmış grid etkinliğinde öğrencilerden, dokuz kutudaki gök cisimleri arasından yıldız olanları bulmaları istendi.\n\n**Griddeki kutulardan hangileri yalnız yıldızları gösterir?**",
  s=["1, 3 ve 7","1, 3, 4 ve 7","1, 3, 7 ve 8","3, 5, 7 ve 9"],
  cel=[None,"Venüs'e halk arasında Çoban Yıldızı denir, ancak kendi ışığını üretmeyen bir gezegendir.",
       "Kayan yıldız, atmosfere giren küçük bir taş ya da toz parçasının yanarken bıraktığı ışıklı izdir; yıldız değildir.",
       "Andromeda (5) ve Samanyolu (9) birer galaksidir; milyarlarca yıldızdan oluşurlar ama tek bir yıldız değildirler."],
  coz="Yıldızlar kendi ışığını ve ısısını üreten gök cisimleridir: Güneş (1), Kutup Yıldızı (3) ve Sirius (7). Ay ve gezegenler (Venüs, Mars) Güneş'ten aldıkları ışığı yansıtır; Andromeda ile Samanyolu galaksidir. '1, 3, 4 ve 7' en güçlü çeldiricidir; adında 'yıldız' geçen Venüs'ü yıldız sanan öğrenciyi yakalar.")

T.append({'tip': 'eşleştirme',
 'kalip': 'görselli',
 'z': 'kolay',
 'g': 'P08',
 'k': 'Fen dersinde kart eşleştirme oyunu oynanıyor. Takımlar, üzerinde kavram yazan numaralı kartları, üzerinde tanım yazan harfli kartlarla eşleştirip öğretmene tek '
      'bir cevap söyleyecek.\n'
      '\n'
      '**Kartlar doğru eşleştirildiğinde hangisi elde edilir?**',
 's': ['1-c, 2-a, 3-d, 4-b', '1-c, 2-d, 3-a, 4-b', '1-a, 2-c, 3-d, 4-b', '1-c, 2-a, 3-b, 4-d'],
 'cel': [None,
         'Takımyıldız kütle çekimiyle bir arada duran bir yapı değildir; d tanımı galaksiye aittir.',
         'a tanımı takımyıldıza aittir; yıldız kendi ışığını üreten tek bir gök cismidir (c).',
         'Galaksiler evrenin içindeki yapılardır; bütün galaksileri kapsayan b tanımı evrene aittir.'],
 'coz': 'Yıldız kendi ışığını ve ısısını üreten gök cismidir (c). Takımyıldız gökyüzünde bir şekil oluşturuyormuş gibi görünen yıldız topluluğudur (a). Galaksi kütle '
        "çekimiyle bir arada tutulan milyarlarca yıldız, gaz ve tozdur (d); evren ise bütün galaksileri kapsar (b). '1-c, 2-d, 3-a, 4-b' en güçlü çeldiricidir; "
        'takımyıldızı gerçek bir yıldız topluluğu sanıp galaksiyle karıştıran öğrenciyi yakalar.'})

T.append(dict(tip="D-Y değerlendirme",kalip="görselli",z="zor",g="P09",kurgu="KG5",
 k="Planetaryum çıkışında Öykü arkadaşına şöyle diyor: \"Samanyolu, gezegenlerin arasında uzanan bir bulut kuşağı; yani Güneş Sistemi'nin bir köşesinde duruyor.\" Öykü, gökyüzüyle ilgili öteki bilgileri doğru biliyor ve ağaçtaki her ifadeyi bu düşüncelerine göre değerlendiriyor.\n\n**Bu düşüncelerle ilerleyen Öykü hangi çıkışa ulaşır?**",
 s=["1",
 "2",
 "3",
 "4"],
 cel=["Öykü'nün sözü Andromeda ile ilgili sanılmıştır; oysa ikinci ifadede Y dediği için Andromeda kutusuna hiç gelmez.",
 "Öykü'nün sözü hesaba katılmadan bütün ifadeler bilimsel doğrulara göre değerlendirilmiştir.",
 None,
 "Öykü'nün sözü yalnız ikinci ifadeye uygulanmış, Samanyolu'nu Güneş Sistemi'nin parçası saydığı unutulmuştur."],
 coz="Öykü Güneş'in yıldız olduğunu bilir ve D okunu izler. Samanyolu'nu Güneş Sistemi'nin içinde sandığı için \"Güneş Sistemi, Samanyolu Galaksisi'nin içindedir.\" ifadesine Y der. Gelinen \"Samanyolu, Güneş Sistemi'nin bir parçasıdır.\" ifadesi tam onun düşündüğü şeydir; D der ve 3. çıkışa ulaşır. Gerçekte Güneş Sistemi, Samanyolu Galaksisi'nin içindedir.",
 islev="Öğrenci ifadeleri, okları ve çıkış numaralarını yalnız görselden alır.",
 sira=True,dogru="3"))

T.append({'tip': 'karşılaştırma',
 'kalip': 'görselli',
 'z': 'orta',
 'g': 'P10',
 'k': 'Can, galaksi ile takımyıldızı karşılaştırmak için bir Venn şeması hazırladı; ancak bir bilgiyi yanlış bölüme yazdı.\n'
      '\n'
      "**Can'ın Venn şemasında yanlış bölüme yazılmış bilgi hangisidir?**",
 's': ['Örneği: Andromeda', 'Yıldızlar içerir', 'Örneği: Samanyolu', "Dünya'dan bakınca bir şekle benzetilir"],
 'cel': [None,
         'Hem galaksiler hem takımyıldızlar yıldızlardan oluştuğu için bu bilgi kesişimde doğru yerdedir.',
         'Samanyolu bir galaksidir; yalnız galaksi bölümünde olması doğrudur.',
         "Bir şekle benzetilme yalnız takımyıldızın özelliğidir; galaksi, Dünya'dan nasıl göründüğüne bağlı olmayan gerçek bir yapıdır."],
 'coz': 'Andromeda, Samanyolu gibi milyarlarca yıldız, gaz ve tozdan oluşan bir galaksidir; yalnız galaksi bölümüne yazılmalıdır. Takımyıldızlar ise gökyüzündeki '
        "görünüşe göre adlandırılan yıldız topluluklarıdır; örneğin Kraliçe ya da Avcı. 'Yıldızlar içerir' en güçlü çeldiricidir; takımyıldızı tek bir gök cismi sanan "
        'öğrenci bu bilgiyi kesişimden çıkarmak ister.'})

t(tip="kavram ilişkilendirme",kalip="görselli",z="zor",g="P11",
  k="Yıldız, galaksi ve evren kavramları arasındaki ilişkileri kavram haritasıyla gösteren Ece, üç kutuyu harflerle bıraktı.\n\n**Ece'nin kavram haritasında K, L ve M yerine sırasıyla hangi kavramlar yazılmalıdır?**",
  s=["Galaksiler - Andromeda - Yıldızlar","Yıldızlar - Andromeda - Galaksiler",
     "Galaksiler - Güneş Sistemi - Takımyıldızlar","Takımyıldızlar - Kraliçe - Yıldızlar"],
  cel=[None,"K ile M yer değiştirmiştir; Samanyolu K'nin bir örneğidir ve Samanyolu bir galaksidir.",
       "Güneş Sistemi Samanyolu'nun komşusu değil, içindedir; ayrıca Güneş, takımyıldızların değil yıldızların bir örneğidir.",
       "Samanyolu bir takımyıldız değil galaksidir; Kraliçe de Samanyolu'nun komşusu değil, gökyüzündeki bir yıldız topluluğudur."],
  coz="Evren çok sayıda galaksi (K) içerir; Samanyolu bunların bir örneğidir. Samanyolu'na en yakın büyük komşu galaksi Andromeda'dır (L). Samanyolu yüz milyarlarca yıldız (M) içerir; Güneş bunlardan biridir ve Dünya Güneş'in çevresinde dolanır. 'Takımyıldızlar - Kraliçe - Yıldızlar' en güçlü çeldiricidir; gökyüzünde gördüğümüz yıldız topluluklarını galaksiyle karıştıran öğrenciyi yakalar.")

T.append({'tip': 'veriye dayalı çıkarım',
 'kalip': 'görselli',
 'z': 'orta',
 'g': 'P70',
 'kurgu': 'KG12',
 'islev': 'Öğrenci galaksilerin çapını ve uzaklığını yalnız görselden alır.',
 'k': "Spor salonunda galaksi maketi kuracak bir sınıf, Samanyolu'nu 10 cm çapında bir karton diskle gösterecek. Bu maketteki 1 cm, gerçekte 10 000 ışık yılına karşılık "
      'geliyor. Öteki galaksiler de aynı ölçekle kesilip yerleştirilecek.\n'
      '\n'
      '**Maketteki hangi yerleştirme ölçeğe uygundur?**',
 's': ["Andromeda için 22 cm'lik disk, 2,5 m uzağa",
       "Andromeda için 2,2 cm'lik disk, 25 cm uzağa",
       "Üçgen için 6 cm'lik disk, 27 cm uzağa",
       "Büyük Macellan için 3 cm'lik disk, 1,6 m uzağa"],
 'cel': [None,
         "Çapı da uzaklığı da 10 000 yerine 100 000'e böler; iki değer de on kat küçük çıkar.",
         "Diski doğru keser ama 2 700 000 : 10 000 = 270 cm'yi 27 cm okur; doğrusu 2,7 m'dir.",
         "Diski doğru keser ama 160 000 : 10 000 = 16 cm'yi 1,6 m sanır; bu galaksi Samanyolu'na çok yakındır."],
 'coz': "Her değer 10 000'e bölünür. Andromeda'nın çapı 220 000 : 10 000 = 22 cm, uzaklığı 2 500 000 : 10 000 = 250 cm = 2,5 m olur. Üçgen 270 cm, Büyük Macellan 16 cm "
        'uzağa konmalıdır. Maket, galaksilerin ayrı yapılar olduğunu ve aralarındaki uzaklığın çaplarından çok büyük olabildiğini gösterir.'})

t(tip="veriye dayalı tahmin",kalip="grafikli",z="orta",g="P13",
  k="Matematik ve fen öğretmenleri birlikte, ışığın 1, 2, 3 ve 4 yılda aldığı yolu çizgi grafiğinde gösterdi. Güneş'e en yakın yıldız olan Proxima Centauri, Dünya'dan yaklaşık 4,2 ışık yılı uzaktadır.\n\n**Çizgi grafiğindeki verilere göre Proxima Centauri'nin Dünya'ya uzaklığı yaklaşık kaç kilometredir?**",
  s=["Yaklaşık 40 trilyon km","Yaklaşık 4,2 trilyon km","Yaklaşık 9,5 trilyon km","Yaklaşık 400 trilyon km"],
  cel=[None,"4,2 ışık yılını doğrudan trilyon km gibi okumak birimi yok saymaktır; 1 ışık yılı bile 9,5 trilyon km'dir.",
       "9,5 trilyon km yalnız 1 ışık yılına karşılık gelir.",
       "Grafiğe göre 4 yılda ışık yaklaşık 38 trilyon km yol alır; 4,2 yıl için 400 trilyon km çok büyüktür."],
  coz="Grafikte ışık 4 yılda yaklaşık 38 trilyon km yol almaktadır ve her yıl yaklaşık 9,5 trilyon km eklenmektedir. 4,2 ışık yılı, 4 yıldan biraz fazla olduğundan uzaklık yaklaşık 40 trilyon km'dir (4,2 × 9,5 ≈ 40). 'Yaklaşık 4,2 trilyon km' en güçlü çeldiricidir; ışık yılının bir uzaklık birimi olduğunu bilmeyip sayıyı olduğu gibi aktaran öğrenciyi yakalar.")

t(tip="hata bulma",kalip="görselli",z="orta",g="P14",
  k="İstasyon tekniğiyle çalışan bir grup, her istasyonda öğrendiklerini bir not kâğıdına yazıp istasyona bıraktı. Öğretmen notlardan birinde bilimsel bir hata olduğunu söyledi.\n\n**Grubun bıraktığı notlardan hangisi hatalıdır?**",
  s=["4. istasyondaki not","1. istasyondaki not","2. istasyondaki not","3. istasyondaki not"],
  cel=[None,"Yıldız kendi ışığını ve ısısını üretir; Güneş ve Sirius doğru örneklerdir.",
       "Takımyıldız gökyüzünde birbirine yakın görünen yıldızların oluşturduğu şekildir; Kraliçe doğru bir örnektir.",
       "Galaksi tanımı ve Andromeda örneği doğrudur."],
  coz="Evren yalnız Samanyolu'nun içindeki gök cisimlerinden oluşmaz; Samanyolu, Andromeda ve sayısız diğer galaksiyle birlikte bütün madde ve enerjiyi kapsar. Bu nedenle 4. istasyondaki not hatalıdır. 2. istasyondaki not en güçlü çeldiricidir; 'birbirine yakın görünen' ifadesindeki 'görünen' kelimesinin önemini fark etmeyen öğrenci bu notu hatalı sanabilir.")

t(tip="hata bulma",kalip="görselli",z="kolay",g="P15",
  k="Okul koridoruna asılan \"Evrendeki adresim\" afişinde yapılar küçükten büyüğe doğru sıralanmak istenmiş; ancak iki kutunun yeri karışmıştır.\n\n**Afişteki sıralamanın doğru olması için hangi iki kutunun yer değiştirmesi gerekir?**",
  s=["Samanyolu Galaksisi ile Güneş Sistemi","Dünya ile Samanyolu Galaksisi","Güneş Sistemi ile Evren","Dünya ile Evren"],
  cel=[None,"Bu değişiklikle sıralama Samanyolu - Dünya - Güneş Sistemi - Evren olur; yine yanlıştır.",
       "Evren en büyük yapıdır ve en sonda doğru yerdedir.",
       "Dünya en küçük yapıdır ve en başta doğru yerdedir."],
  coz="Küçükten büyüğe doğru sıralama Dünya → Güneş Sistemi → Samanyolu Galaksisi → Evren biçimindedir. Afişte Samanyolu Galaksisi, Güneş Sistemi'nden önce yazılmıştır; bu iki kutunun yer değiştirmesi gerekir. 'Dünya ile Samanyolu Galaksisi' en güçlü çeldiricidir; sırayı yalnız ilk kutuya bakarak düzeltmeye çalışan öğrenciyi yakalar.")

t(tip="veri yorumlama",kalip="görselli",z="zor",g="P16",
  k="Kış gökyüzünde kolayca tanınan Avcı takımyıldızının bazı yıldızlarının Dünya'ya uzaklıkları bir tabloda verilmiştir. Gökyüzünde bu yıldızlar birbirine yakınmış gibi görünür.\n\n**Tablodaki verilerden hangi sonuca ulaşılabilir?**",
  s=["Bir takımyıldızdaki yıldızlar gökyüzünde yan yana görünse de Dünya'dan çok farklı uzaklıklarda olabilir.",
     "Avcı'nın kemerindeki yıldızlar uzayda birbirine en yakın yıldızlardır.",
     "Avcı'daki yıldızların bir bölümü Samanyolu Galaksisi'nin dışındadır.",
     "Gökyüzünde en parlak görünen yıldız Dünya'ya en yakın olandır."],
  cel=[None,"Kemerdeki Alnitak yaklaşık 1 200, Alnilam yaklaşık 2 000 ışık yılı uzaktadır; aralarında yaklaşık 800 ışık yılı fark olabilir.",
       "Tablodaki en büyük uzaklık 2 000 ışık yılıdır; Samanyolu'nun çapı (yaklaşık 100 000 ışık yılı) yanında küçüktür, yıldızların hepsi galaksinin içindedir.",
       "Tabloda yıldızların parlaklığına ilişkin bir veri yoktur."],
  coz="Tabloda Avcı'nın yıldızlarının uzaklıkları 250 ile 2 000 ışık yılı arasında değişmektedir. Bu yıldızlar gökyüzünde aynı şeklin parçası gibi görünse de Dünya'dan çok farklı uzaklıklardadır; takımyıldız, yıldızların Dünya'dan bakıldığındaki görünüşüne göre oluşturulmuş bir şekildir. 'Kemerdeki yıldızlar birbirine en yakın yıldızlardır' en güçlü çeldiricidir; gökyüzündeki yakınlığı uzaydaki yakınlık sanan öğrenciyi yakalar.")

t(tip="gözlem yorumlama",kalip="görselli",z="kolay",g="P17",
  k="Yaz tatilinde köyüne giden Arda, aynı gece hem köyde hem de dönüşte şehirde gökyüzünün fotoğrafını çekti. Köyde gökyüzünü boydan boya geçen soluk bir ışık şeridi görmüş, şehirde ise görememişti.\n\n**Arda'nın fotoğraflarıyla ilgili hangisi doğrudur?**",
  s=["Köyde görülen şerit Samanyolu'dur; şehirde yapay ışıklar bu soluk şeridi görmeyi engeller.",
     "Köyde görülen şerit bir buluttur; şehirde bulut olmadığı için görülmez.",
     "Köyde görülen şerit Andromeda Galaksisi'dir; şehirden yalnız Samanyolu görülebilir.",
     "Şehirde Samanyolu görülmez, çünkü şehir Samanyolu'nun dışında kalır."],
  cel=[None,"Şerit atmosferdeki bir bulut değildir; içinde bulunduğumuz galaksideki çok sayıda yıldızın ışığından oluşur.",
       "Andromeda çıplak gözle ancak çok soluk, küçük bir leke olarak görülebilir; gökyüzünü boydan boya geçen bir şerit oluşturmaz.",
       "Dünya'nın her yeri, köyü de şehri de Samanyolu Galaksisi'nin içindedir; görememenin nedeni ışık kirliliğidir."],
  coz="Gökyüzünü boydan boya geçen soluk ışık şeridi, içinde bulunduğumuz Samanyolu Galaksisi'nin diskindeki çok sayıda yıldızın ışığıdır. Şehirdeki sokak lambaları ve binaların ışıkları gökyüzünü aydınlatır; bu ışık kirliliği soluk şeridi görmemizi engeller. 'Şehir Samanyolu'nun dışında kalır' en güçlü çeldiricidir; Samanyolu'nu Dünya'nın belirli yerlerinin içinde olduğu bir yapı sanan öğrenciyi yakalar.")

t(tip="gözlem yorumlama",kalip="görselli",z="orta",g="P18",
  k="Sonbahar gecesi Kraliçe takımyıldızının yakınında soluk bir leke fark eden Elçin, dürbünle bakınca lekenin ortası parlak, oval bir ışık bulutu olduğunu gördü. Gözlem kulübündeki kitapta bu gök cisminin yaklaşık 2,5 milyon ışık yılı uzaklıktaki Andromeda olduğu yazıyor.\n\n**Elçin'in dürbünle gördüğü gök cismiyle ilgili hangisi doğrudur?**",
  s=["Samanyolu'nun dışında, milyarlarca yıldızdan oluşan ayrı bir galaksidir.",
     "Kraliçe takımyıldızının en parlak yıldızıdır.",
     "Samanyolu'nun içinde yer alan bir gaz ve toz bulutudur.",
     "Güneş Sistemi'ne ait, Güneş ışığını yansıtan bir gök cismidir."],
  cel=[None,"Andromeda gökyüzünde Kraliçe'nin yakınında görünür, ancak bir yıldız değil, ayrı bir galaksidir; Kraliçe'nin yıldızları ise Samanyolu'ndadır.",
       "2,5 milyon ışık yılı uzaklık, çapı yaklaşık 100 000 ışık yılı olan Samanyolu'nun çok dışındadır.",
       "Güneş Sistemi'ndeki gök cisimleri ışık yılları değil, ışık dakikaları ya da saatleri kadar uzaktadır."],
  coz="Andromeda, Samanyolu'na en yakın büyük galaksilerden biridir; milyarlarca yıldız, gaz ve tozdan oluşur. Çok uzakta olduğu için çıplak gözle yalnız soluk bir leke, dürbünle oval bir ışık bulutu olarak görülür. 'Kraliçe takımyıldızının en parlak yıldızıdır' en güçlü çeldiricidir; gökyüzünde yan yana görünen cisimleri aynı topluluğun parçası sanan öğrenciyi yakalar.")

T.append({'tip': 'model-benzetme',
 'kalip': 'görselli',
 'z': 'zor',
 'g': 'P19',
 'k': "Ada, Dünya'nın evrendeki yerini anlatmak için iç içe geçen dört matruşka bebeğini kullandı: 1 numaralı en büyük bebek evreni, 2 Samanyolu'nu, 3 Güneş Sistemi'ni, "
      "4 ise Dünya'yı temsil ediyor.\n"
      '\n'
      "**Ada'nın matruşka modelinin gerçeği yansıtmayan yönü hangisidir?**",
 's': ['Her bebekte tek bebek vardır; evrende ise çok sayıda galaksi bulunur.',
       "En küçük bebek Dünya'yı temsil etmektedir.",
       'En büyük bebek bütün yapıları içine alan evreni temsil etmektedir.',
       'Bebekler, yapıların birbirinin içinde olduğunu göstermektedir.'],
 'cel': [None,
         "Modeldeki yapılar arasında en küçüğü Dünya'dır; bu yönü gerçeğe uygundur.",
         'Evren bütün galaksileri kapsar; en dıştaki bebekle gösterilmesi gerçeğe uygundur.',
         "Dünya Güneş Sistemi'nin, Güneş Sistemi Samanyolu'nun, Samanyolu evrenin içindedir; iç içelik gerçeğe uygundur."],
 'coz': 'Matruşka modeli, yapıların birbirinin içinde olduğunu ve büyüklük sırasını iyi gösterir. Ancak her bebeğin içinde yalnız bir bebek vardır; gerçekte evrende '
        "sayısız galaksi, Samanyolu'nda yüz milyarlarca yıldız, Güneş Sistemi'nde de birden çok gezegen bulunur. 'Bebekler yapıların birbirinin içinde olduğunu "
        "gösterir' en güçlü çeldiricidir; modelin güçlü yönünü sınırlılık sanan öğrenciyi yakalar."})

t(tip="karar",kalip="görselli",z="kolay",g="P20",
  k="Kamp gecesi pusulasını kaybeden Barış, gökyüzünden yararlanarak kuzey yönünü bulmak istiyor. Büyükayı'nın kepçesinin ucundaki iki yıldızdan çizilen kesikli çizgi bir yıldıza ulaşıyor.\n\n**Kuzey yönünü bulmak için Barış'ın hangi işaretli yıldıza bakması gerekir?**",
  s=["Yıldız","Üçgen","Daire","Kare"],
  cel=[None,"Üçgen, Büyükayı'nın kepçesinin ucundaki yıldızlardan biridir; Kutup Yıldızı'nı bulmak için kullanılır, ama kendisi kuzeyi göstermez.",
       "Daire, gökyüzündeki rastgele parlak bir yıldızdır; parlak olması kuzeyi gösterdiği anlamına gelmez.",
       "Kare, Büyükayı'nın kuyruğundaki bir yıldızdır; kuzey yönünü göstermez."],
  coz="Büyükayı'nın kepçesinin ucundaki iki yıldızı birleştiren çizgi uzatıldığında Küçükayı'nın kuyruğunun ucundaki Kutup Yıldızı'na ulaşılır. Kutup Yıldızı gökyüzünde neredeyse hep aynı yerde, kuzey yönünde görünür; çizimde yıldız işaretiyle gösterilmiştir. Üçgen en güçlü çeldiricidir; Kutup Yıldızı'nı bulmaya yarayan yıldızı Kutup Yıldızı'nın kendisi sanan öğrenciyi yakalar.")

t(tip="gözlem yorumlama",kalip="görselli",z="zor",g="P21",
  k="Hubble Uzay Teleskobu, gökyüzünün kol uzunluğunda tutulan bir toplu iğne başından bile küçük, karanlık bir bölgesini günlerce fotoğrafladı. Gök bilimciler fotoğraftaki ışık lekelerinin hemen hepsinin tek bir yıldız değil, bir galaksi olduğunu belirledi.\n\n**Bu fotoğraftan evrenle ilgili hangi sonuca ulaşılabilir?**",
  s=["Evrende çok sayıda galaksi vardır; Samanyolu bunlardan yalnız biridir.",
     "Fotoğraftaki lekeler Samanyolu'ndaki yıldızlardır.","Evrendeki bütün galaksiler aynı büyüklükte ve aynı biçimdedir.",
     "Gökyüzünün karanlık bölgelerinde hiçbir gök cismi yoktur."],
  cel=[None,"Gök bilimciler lekelerin hemen hepsinin galaksi olduğunu belirlemiştir; yalnız birkaç nokta yıldızdır.",
       "Fotoğraftaki galaksilerin biçimleri, büyüklükleri ve renkleri birbirinden farklıdır.",
       "Çıplak gözle karanlık görünen bölge, teleskopla bakıldığında yüzlerce galaksiyle doludur."],
  coz="Gökyüzünün çok küçük ve karanlık görünen bir bölgesinde bile yüzlerce galaksi görülmüştür. Gökyüzünün tamamı düşünüldüğünde evrende sayılamayacak kadar çok galaksi olduğu, Samanyolu'nun bunlardan yalnız biri olduğu sonucuna ulaşılır. 'Gökyüzünün karanlık bölgelerinde hiçbir gök cismi yoktur' en güçlü çeldiricidir; çıplak gözle göremediği şeyin var olmadığını düşünen öğrenciyi yakalar.")

t(tip="hata bulma",kalip="görselli",z="orta",g="P22",
  k="Gözlem kulübü üyesi Melis, bir gece gözlediği dört gök cismini notlarıyla birlikte sınıflandırdı. Öğretmeni sınıflandırmalardan birinin yanlış olduğunu söyledi.\n\n**Melis'in gözlem formundaki sınıflandırmalardan hangisi yanlıştır?**",
  s=["Çoban Yıldızı denilen parlak noktanın yıldız olarak sınıflandırılması",
     "Kemerdeki üç noktanın yıldız olarak sınıflandırılması",
     "Kraliçe'nin yakınındaki bulanık lekenin galaksi olarak sınıflandırılması",
     "Küçükayı'nın kuyruğunun ucundaki noktanın yıldız olarak sınıflandırılması"],
  cel=[None,"Avcı'nın kemerindeki üç parlak nokta, takımyıldızın parçası olan yıldızlardır.",
       "Kraliçe'nin yakınında görülen soluk, oval leke Andromeda Galaksisi'dir.",
       "Küçükayı'nın kuyruğunun ucundaki, gece boyunca yeri pek değişmeyen nokta Kutup Yıldızı'dır."],
  coz="Halk arasında Çoban Yıldızı denilen parlak nokta Venüs gezegenidir; kendi ışığını üretmez, Güneş ışığını yansıtır. Melis'in notundaki 'haftalar içinde yıldızlara göre yeri değişti' gözlemi de onun bir gezegen olduğunu gösterir. 'Kraliçe'nin yakınındaki lekenin galaksi olarak sınıflandırılması' en güçlü çeldiricidir; bulanık lekeyi bir bulut ya da yıldız sanan öğrenciyi yakalar.")

t(tip="karşılaştırma",kalip="görselli",z="kolay",g="P23",
  k="Göl kıyısında kamp yapan Toprak, Büyükayı'yı izlerken gökyüzünde bir anda kayıp giden parlak bir iz gördü ve \"Bir yıldız kaydı!\" diye bağırdı.\n\n**Toprak'ın gördüğü iz ile Büyükayı'daki yıldızlar hakkında hangisi doğrudur?**",
  s=["Kayan iz bir yıldız değildir; Büyükayı'daki yıldızlar ise kendi ışığını üreten, çok uzaktaki gök cisimleridir.",
     "Kayan iz, Büyükayı'dan kopan bir yıldızdır.",
     "Kayan iz ile Büyükayı'daki yıldızlar aynı türden gök cisimleridir; yalnız uzaklıkları farklıdır.",
     "Büyükayı'daki yıldızlar da zamanla kayarak gökyüzünden kaybolur."],
  cel=[None,"Yıldızlar Güneş gibi çok büyük gök cisimleridir; Dünya'ya düşüp birkaç saniyede kaybolmazlar.",
       "Kayan iz, atmosfere giren küçük bir taş ya da toz parçasının yanarken bıraktığı izdir; yıldızlarla aynı türden değildir.",
       "Büyükayı'nın yıldızları yüzyıllar boyunca aynı şekli oluşturacak biçimde görünmüştür; kayıp gitmezler."],
  coz="Halk arasında 'kayan yıldız' denilen iz, atmosfere giren küçük bir taş ya da toz parçasının sürtünmeyle yanarken bıraktığı kısa süreli ışıktır; bir yıldız değildir. Büyükayı'daki yıldızlar ise kendi ışığını üreten ve Dünya'dan ışık yılları uzaktaki gök cisimleridir. 'Kayan iz Büyükayı'dan kopan bir yıldızdır' en güçlü çeldiricidir; adına bakarak olayı yorumlayan öğrenciyi yakalar.")

t(tip="model-benzetme",kalip="görselli",z="zor",g="P24",
  k="Gök atlası modeli hazırlayan Zehra, siyah bir şemsiyenin iç yüzüne beyaz boyayla Büyükayı ve Kraliçe takımyıldızlarının yıldızlarını çizdi. Şemsiyenin altına oturup yukarı bakan kişi takımyıldızları gökyüzündeki gibi görüyor.\n\n**Zehra'nın şemsiye modeli takımyıldızlarla ilgili hangi durumu gerçeğe uygun biçimde göstermez?**",
  s=["Yıldızların Dünya'ya farklı uzaklıklarda olmasını","Takımyıldızların gökyüzündeki şekillerini",
     "Takımyıldızların gökyüzünde birbirine göre konumlarını","Yıldızların Dünya'dan bakıldığında bir şekil oluşturuyormuş gibi görünmesini"],
  cel=[None,"Şemsiyedeki noktalar Büyükayı'nın kepçe, Kraliçe'nin W şeklini göstermektedir.",
       "Noktalar, gökyüzündeki konumlarına uygun olarak yerleştirilmiştir.",
       "Model, yıldızların Dünya'dan bakıldığında oluşturduğu görünüşü göstermek için yapılmıştır; bu yönü gerçeğe uygundur."],
  coz="Şemsiyedeki bütün noktalar aynı yüzeyde, yani gözlemciden yaklaşık aynı uzaklıktadır. Gerçekte bir takımyıldızdaki yıldızlar Dünya'dan çok farklı uzaklıklardadır; yalnız Dünya'dan bakıldığında yan yana görünürler. D seçeneği en güçlü çeldiricidir; modelin amacını ve güçlü yönünü sınırlılığıyla karıştıran öğrenciyi yakalar.")

t(tip="neden-sonuç",kalip="görselli",z="orta",g="P25",
  k="Bozkırdaki bir çadırın üzerinde gece boyunca uzun pozlamayla çekilen fotoğrafta yıldızlar daire biçiminde izler bırakmış; yıldız işaretli tek bir yıldız ise neredeyse hiç iz bırakmamış. Eski Türkler bu yıldıza \"Demir Kazık\" adını vermiştir.\n\n**Fotoğraftaki yıldız işaretli gök cismi hangisidir ve ona neden \"Demir Kazık\" denmiş olabilir?**",
  s=["Kutup Yıldızı'dır; gökyüzünde yeri neredeyse hiç değişmediği için yere çakılı bir kazığa benzetilmiştir.",
     "Güneş'tir; gece de gökyüzünde sabit durduğu için bu adı almıştır.",
     "Kutup Yıldızı'dır; gökyüzündeki en parlak yıldız olduğu için bu adı almıştır.",
     "Venüs'tür; demir renginde parladığı için bu adı almıştır."],
  cel=[None,"Güneş gece gökyüzünde görülmez; fotoğraf gece çekilmiştir.",
       "Kutup Yıldızı gökyüzündeki en parlak yıldız değildir; adını parlaklığından değil, yerinin neredeyse değişmemesinden alır.",
       "Venüs bir gezegendir ve gece boyunca gökyüzünde yer değiştirir; fotoğraftaki sabit nokta bir yıldızdır."],
  coz="Fotoğrafta bütün yıldızlar tek bir noktanın çevresinde daireler çizmiş, ortadaki yıldız ise neredeyse hiç hareket etmemiş gibi görünmektedir. Bu yıldız, kuzey yönünde bulunan Kutup Yıldızı'dır; yeri değişmediği için eski Türkler onu atların bağlandığı kazığa benzeterek 'Demir Kazık' demiştir. 'En parlak yıldız olduğu için' seçeneği en güçlü çeldiricidir; Kutup Yıldızı'nı gökyüzünün en parlak yıldızı sanan yaygın yanılgıyı yakalar.")

t(tip="veri yorumlama",kalip="görselli",z="orta",g="P29",
  k="Bilim şenliğindeki bir zaman çizelgesinde, bazı gök cisimlerinden bu gece gözümüze ulaşan ışığın ne zaman yola çıktığı, Dünya tarihindeki bazı olaylarla birlikte sıralanmıştır.\n\n**Zaman çizelgesine göre hangisi doğrudur?**",
  s=["Andromeda'dan bu gece gelen ışık yola çıktığında Dünya'da henüz modern insanlar yoktu.",
     "Andromeda'dan bu gece gelen ışık yola çıktığında dinozorlar yaşıyordu.",
     "Kutup Yıldızı'ndan bu gece gelen ışık, Samanyolu'nun merkezinden gelen ışıktan önce yola çıktı.",
     "Bu gece gördüğümüz yıldızların hepsinin ışığı aynı anda yola çıkmıştır."],
  cel=[None,"Dinozorlar 66 milyon yıl önce yok olmuştur; Andromeda'nın ışığı ise 2,5 milyon yıl önce yola çıkmıştır.",
       "Çizelgede Kutup Yıldızı'nın ışığı 430 yıl önce, Samanyolu merkezinin ışığı ise 26 bin yıl önce yola çıkmıştır.",
       "Çizelgede her gök cisminin ışığı farklı zamanlarda yola çıkmıştır; uzaklık arttıkça ışığın yolculuğu uzar."],
  coz="Çizelgeye göre Andromeda'dan bu gece gelen ışık yaklaşık 2,5 milyon yıl önce yola çıkmıştır; ilk modern insanlar ise yaklaşık 300 bin yıl önce ortaya çıkmıştır. Işık yola çıktığında Dünya'da henüz modern insanlar yoktu. 'Dinozorlar yaşıyordu' en güçlü çeldiricidir; iki büyük sayıyı (66 milyon ve 2,5 milyon) karşılaştırmadan 'çok eski' diye eşleştiren öğrenciyi yakalar.")

T.append({'tip': 'D-Y değerlendirme',
 'kalip': 'görselli',
 'z': 'orta',
 'g': 'P30',
 'k': 'Destek odasındaki yapılandırılmış grid etkinliğinde altı kutuya yıldız, galaksi ve evrenle ilgili birer ifade yazılmıştır. Öğrenciler yalnız bilimsel olarak '
      'doğru ifadelerin kutularını boyayacaktır.\n'
      '\n'
      '**Griddeki ifadelerden hangileri doğrudur?**',
 's': ['1, 2 ve 5', '1, 2, 4 ve 5', '2, 3 ve 6', '1, 5 ve 6'],
 'cel': [None,
         'Işık yılı bir zaman değil, uzaklık birimidir; ışığın bir yılda aldığı yoldur.',
         'Evrende yalnız iki değil, sayılamayacak kadar çok galaksi vardır; Güneş Sistemi de galaksinin merkezinde değildir.',
         "Güneş Sistemi Samanyolu'nun merkezinden yaklaşık 26 000 ışık yılı uzaktadır."],
 'coz': "Güneş Samanyolu'daki yıldızlardan biridir (1), Andromeda Samanyolu'na en yakın büyük galaksilerdendir (2) ve takımyıldızlardaki yıldızlar Dünya'dan farklı "
        'uzaklıklarda olabilir (5). Evrende çok sayıda galaksi vardır (3 yanlış), ışık yılı uzaklık birimidir (4 yanlış), Güneş Sistemi galaksinin merkezinde değildir '
        "(6 yanlış). '1, 2, 4 ve 5' en güçlü çeldiricidir; adındaki 'yıl' kelimesi nedeniyle ışık yılını zaman birimi sanan öğrenciyi yakalar."})

t(tip="gözlem yorumlama",kalip="görselli",z="zor",g="P31",
  k="Bir gözlemevinin yakınında çekilen fotoğrafta Samanyolu, gökyüzünde parlak bir şerit olarak görülüyor. Şeridin ortasında ise yer yer yıldızların görünmediği karanlık bölgeler var.\n\n**Fotoğraftaki üçgen işaretli karanlık bölgeler için en uygun açıklama hangisidir?**",
  s=["Galaksideki gaz ve toz bulutları, arkalarındaki yıldızların ışığını engellemektedir.",
     "Bu bölgelerde Samanyolu bitmiş, galaksinin dışına bakılmaktadır.",
     "Bu bölgeler Dünya atmosferindeki yağmur bulutlarıdır.",
     "Bu bölgelerde bulunan yıldızlar sönmüştür."],
  cel=[None,"Karanlık bölgeler şeridin tam ortasındadır; galaksinin diskine bakılan doğrultudadır, dışına değil.",
       "Fotoğraf açık bir gecede çekilmiştir; karanlık bölgeler şeridin yapısına uyan, yıldızların arasındaki biçimlerdir.",
       "Birçok yıldızın aynı bölgede aynı anda sönmesi beklenmez; ayrıca çevredeki yıldızlar parlamaktadır."],
  coz="Galaksiler yalnız yıldızlardan değil, gaz ve tozdan da oluşur. Samanyolu'nun diskindeki yoğun gaz ve toz bulutları, arkalarındaki yıldızların ışığını engellediği için şeridin içinde karanlık bölgeler oluşturur. 'Samanyolu bitmiş, galaksinin dışına bakılmaktadır' en güçlü çeldiricidir; galaksiyi yalnız yıldızlardan oluşan bir yapı sanan öğrenciyi yakalar.")

t(tip="hata bulma",kalip="görselli",z="zor",g="P32",
  k="Matematik dersinde ışık yılının kaç kilometre olduğunu hesaplayan Kevser, işlemlerini adım adım tabloya yazdı. Işık 1 saniyede yaklaşık 300 000 km yol alır.\n\n**Kevser'in tablosunda ilk hata hangi adımda yapılmıştır?**",
  s=["4. adım","2. adım","3. adım","5. adım"],
  cel=[None,"1 dakika 60 saniyedir; 300 000 × 60 = 18 000 000 doğrudur.",
       "1 saat 60 dakikadır; 18 000 000 × 60 = 1 080 000 000 doğrudur.",
       "5. adımdaki işlem (günlük yol × 365) doğru kurulmuştur; sonucun yanlış çıkması 4. adımdaki hatadan kaynaklanır."],
  coz="1 gün 24 saattir; bu nedenle 4. adımda 1 080 000 000 sayısı 12 ile değil 24 ile çarpılmalıdır (25 920 000 000 km). Bu hata 5. adıma da taşınmış ve sonuç gerçek değerin (yaklaşık 9,5 trilyon km) yarısı çıkmıştır. '5. adım' en güçlü çeldiricidir; yanlış sonucu gören, ancak hatanın ilk nerede yapıldığını geriye doğru izlemeyen öğrenciyi yakalar.")

t(tip="sıralama-süreç",kalip="görselli",z="kolay",g="P33",
  k="Bir belgeselin açılışında kamera Dünya'dan başlayıp giderek uzaklaşıyor ve dört sahne gösteriyor. Sahneler karışık sırayla K, L, M ve N harfleriyle verilmiştir; kırmızı halka her sahnede bir önceki sahnenin bulunduğu yeri işaretliyor.\n\n**Sahneler kameranın uzaklaşma sırasına göre dizilirse doğru sıralama hangisi olur?**",
  s=["L - N - M - K","L - M - N - K","N - L - M - K","K - M - N - L"],
  cel=[None,"Kameranın Dünya'dan sonra Güneş Sistemi'ni (N), ardından galaksiyi (M) göstermesi gerekir; M ile N yer değiştirmiştir.",
       "Kamera Dünya'dan (L) başlamaktadır; N'deki Güneş Sistemi ondan sonra gelir.",
       "Bu sıralama büyükten küçüğe doğrudur; kamera ise Dünya'dan başlayıp uzaklaşmaktadır."],
  coz="Kamera Dünya'dan (L) başlayıp uzaklaştıkça önce Güneş'i ve çevresindeki gezegenleri (N), sonra içinde Güneş Sistemi'nin işaretlendiği sarmal galaksiyi (M), en sonunda da çok sayıda galaksinin görüldüğü evreni (K) gösterir. 'L - M - N - K' en güçlü çeldiricidir; Güneş Sistemi ile galaksinin büyüklük sırasını karıştıran öğrenciyi yakalar.")

t(tip="model yorumlama",kalip="görselli",z="zor",g="P34",
  k="Fen öğretmeni, dört yıldızın uzaydaki gerçek konumları ile Dünya'dan bakıldığında gökyüzünde nasıl göründüklerini bir modelle çizdi. Kesikli çizgiler Dünya'dan her yıldıza bakış doğrultusunu gösteriyor.\n\n**Öğretmenin modeli takımyıldızlarla ilgili hangi bilgiyi açıklamaya en uygundur?**",
  s=["Gökyüzünde birbirine yakın görünen yıldızlar uzayda birbirinden çok uzak olabilir.",
     "Takımyıldızdaki yıldızlar Dünya'ya eşit uzaklıktadır.",
     "Dünya'ya en yakın yıldız gökyüzünde en yukarıda görünür.",
     "Bir takımyıldızdaki yıldızlar kütle çekimiyle birbirine bağlıdır."],
  cel=[None,"Modelde A 80, B 430 ışık yılı uzaktadır; yıldızların uzaklıkları birbirinden çok farklıdır.",
       "En yukarıda görünen A en yakındır, ancak B ikinci sırada görünüp en uzaktır; gökyüzündeki yükseklik uzaklığı göstermez.",
       "Modelde yıldızlar arasında bir bağ gösterilmemiştir; yalnız Dünya'dan bakış doğrultuları çizilmiştir."],
  coz="Modelde A, B, C ve D yıldızları Dünya'dan 80 ile 430 ışık yılı arasında çok farklı uzaklıklardadır; ancak Dünya'dan bakıldığında gökyüzünde aynı bölgede, bir şekil oluşturuyormuş gibi görünürler. Takımyıldızlar da yıldızların yalnız Dünya'dan görünüşüne göre oluşturulmuş şekillerdir. 'Kütle çekimiyle birbirine bağlıdır' en güçlü çeldiricidir; takımyıldızı galaksiyle karıştıran öğrenciyi yakalar.")

# ---- görselsiz sorular
t(tip="öncüllü çıkarım",kalip="öncüllü",z="orta",sira=True,dogru="Yalnız I",
  k="İstasyon tekniği sırasında \"Galaksi\" istasyonundaki grup şu notları aldı:\nI. Galaksiler, kütle çekimiyle bir arada tutulan yıldız, gaz ve toz topluluklarıdır.\nII. Güneş Sistemi, Samanyolu Galaksisi'nin tam merkezinde bulunur.\nIII. Andromeda, Samanyolu Galaksisi'nin içinde yer alır.\n\n**Grubun aldığı notlardan hangileri doğrudur?**",
  s=ONC,
  cel=[None,"II yanlıştır; Güneş Sistemi galaksinin merkezinden yaklaşık 26 000 ışık yılı uzaktadır.",
       "III yanlıştır; Andromeda, Samanyolu'nun dışındaki ayrı bir galaksidir.",
       "II ve III yanlıştır; I ise doğrudur."],
  coz="Galaksiler, kütle çekimiyle bir arada tutulan milyarlarca yıldız, gaz ve tozdan oluşur (I doğru). Güneş Sistemi Samanyolu'nun merkezinde değil, merkezden uzakta, kollardan birindedir (II yanlış). Andromeda, Samanyolu'na en yakın büyük galaksilerden biridir; Samanyolu'nun içinde değildir (III yanlış). 'I ve II' en güçlü çeldiricidir; Güneş'i galaksinin merkezi sanan öğrenciyi yakalar.")

t(tip="öncüllü çıkarım",kalip="öncüllü",z="orta",sira=True,dogru="I ve II",
  k="Işık yılı kavramıyla ilgili şu ifadeler tahtaya yazıldı:\nI. Işık yılı, ışığın bir yılda aldığı yoldur ve uzaklık birimidir.\nII. 4,2 ışık yılı uzaktaki Proxima Centauri'den çıkan ışık Dünya'ya yaklaşık 4,2 yılda ulaşır.\nIII. Işık yılı, Dünya'nın Güneş çevresinde bir turu sırasında aldığı yoldur.\n\n**Tahtadaki ifadelerden hangileri doğrudur?**",
  s=ONC,
  cel=["II de doğrudur; uzaklık ışık yılı cinsinden verilince ışığın yolculuk süresi de yıl olarak bulunur.",None,
       "III yanlıştır; ışık yılı Dünya'nın değil, ışığın bir yılda aldığı yoldur.",
       "III yanlıştır; I ise doğrudur."],
  coz="Işık yılı, ışığın bir yılda aldığı yoldur ve yaklaşık 9,5 trilyon km'ye eşit bir uzaklık birimidir (I doğru). Bir yıldız kaç ışık yılı uzaktaysa ışığı Dünya'ya o kadar yılda ulaşır (II doğru). Dünya'nın Güneş çevresindeki yörüngesi ışık yılı ile ilgili değildir (III yanlış). 'I ve III' en güçlü çeldiricidir; 'yıl' kelimesini Dünya'nın Güneş çevresindeki turuyla ilişkilendiren öğrenciyi yakalar.")

t(tip="öncüllü çıkarım",kalip="öncüllü",z="zor",sira=True,dogru="I ve III",
  k="Takımyıldızlarla ilgili bir tartışmada şu ifadeler ileri sürüldü:\nI. Takımyıldızlar, yıldızların Dünya'dan bakıldığında oluşturduğu görünüşe göre adlandırılmıştır.\nII. Bir takımyıldızdaki yıldızlar uzayda birbirine çok yakındır ve birlikte hareket eden bir galaksi oluşturur.\nIII. Büyükayı, Küçükayı, Kraliçe ve Avcı'daki yıldızlar Samanyolu Galaksisi'nde bulunur.\n\n**Bu ifadelerden hangileri doğrudur?**",
  s=ONC,
  cel=["III de doğrudur; çıplak gözle tek tek gördüğümüz yıldızların hepsi Samanyolu'ndadır.",
       "II yanlıştır; takımyıldızdaki yıldızlar Dünya'dan çok farklı uzaklıklarda olabilir ve bir galaksi oluşturmaz.",None,
       "II yanlıştır; I ise doğrudur."],
  coz="Takımyıldızlar, Dünya'dan bakıldığında yan yana görünen yıldızların oluşturduğu hayalî şekillerdir (I doğru). Bu yıldızlar uzayda birbirinden çok uzak olabilir ve bir galaksi oluşturmaz; galaksi milyarlarca yıldızın kütle çekimiyle bir arada durduğu çok daha büyük bir yapıdır (II yanlış). Çıplak gözle tek tek görülebilen yıldızların hepsi Samanyolu'ndadır (III doğru). 'I ve II' en güçlü çeldiricidir; takımyıldız ile galaksiyi karıştıran öğrenciyi yakalar.")

t(tip="görüş değerlendirme",kalip="bağlam",z="kolay",
  k="Sınıftaki tartışmada üç öğrenci şu görüşleri savundu:\nEfe: Samanyolu ile Güneş Sistemi aynı şeyin iki farklı adıdır.\nİrem: Güneş Sistemi, Samanyolu Galaksisi'nin çok küçük bir parçasıdır.\nKaya: Samanyolu, Güneş Sistemi'ndeki gezegenlerden biridir.\n\n**Hangi öğrencinin görüşü doğrudur?**",
  s=["İrem","Efe","Kaya","Efe ve İrem"],
  cel=[None,"Güneş Sistemi bir yıldız ve çevresindeki gök cisimlerinden, Samanyolu ise yüz milyarlarca yıldızdan oluşur; aynı yapı değildir.",
       "Samanyolu bir gezegen değil, Güneş Sistemi'ni de içine alan bir galaksidir.",
       "Efe'nin görüşü yanlıştır; iki yapı farklı büyüklüktedir."],
  coz="Güneş Sistemi; Güneş ile onun çevresinde dolanan gezegenler ve diğer gök cisimlerinden oluşur. Samanyolu ise yüz milyarlarca yıldız, gaz ve tozdan oluşan bir galaksidir; Güneş Sistemi onun çok küçük bir parçasıdır. Efe'nin görüşü en güçlü çeldiricidir; adları birlikte sık duyulan iki yapıyı aynı sanan öğrenciyi yakalar.")

t(tip="görüş değerlendirme",kalip="bağlam",z="zor",
  k="Bir tartışmada iki öğrenci şu görüşleri savundu:\nOnur: Evren, Samanyolu Galaksisi ile ondan sonra gelen boşluktan oluşur; Samanyolu evrendeki tek galaksidir.\nSude: Evren; bütün galaksileri, yıldızları, gezegenleri, gaz ve tozu, aradaki boşluğu ve enerjiyi kapsayan bütündür.\n\n**Öğrencilerin görüşleriyle ilgili hangisi doğrudur?**",
  s=["Sude'nin görüşü doğrudur; Samanyolu evrendeki sayısız galaksiden yalnız biridir.",
     "Onur'un görüşü doğrudur; Samanyolu'nun dışında yalnız boşluk vardır.",
     "İki görüş de doğrudur; ikisi evreni farklı sözcüklerle anlatmıştır.",
     "İki görüş de yanlıştır; evren yalnız yıldızlardan oluşur."],
  cel=[None,"Samanyolu'nun dışında Andromeda gibi çok sayıda galaksi vardır.",
       "Onur, Samanyolu'nu evrendeki tek galaksi saymaktadır; bu Sude'nin görüşüyle çelişir.",
       "Evrende yıldızların yanında gezegenler, gaz, toz ve enerji de bulunur."],
  coz="Evren; bütün galaksileri, yıldızları, gezegenleri, gaz ve tozu, aradaki boşluğu ve enerjiyi kapsayan en büyük bütündür. Samanyolu bunlardan yalnız biridir; Andromeda gibi sayısız başka galaksi de vardır. 'İki görüş de doğrudur' en güçlü çeldiricidir; iki tanımın aynı şeyi söylediğini sanıp Onur'un 'tek galaksi' iddiasını gözden kaçıran öğrenciyi yakalar.")

t(tip="neden-sonuç",kalip="uzun şıklı",z="orta",
  k="Andromeda Galaksisi, Samanyolu'ndan daha fazla yıldız içerdiği hâlde gökyüzünde çıplak gözle ancak çok karanlık yerlerde soluk, küçük bir leke olarak görülebilir.\n\n**Andromeda'nın gökyüzünde bu kadar soluk ve küçük görünmesinin nedeni hangisidir?**",
  s=["Dünya'dan yaklaşık 2,5 milyon ışık yılı gibi çok büyük bir uzaklıkta olması",
     "Yıldızlarının kendi ışığını üretmeyip Güneş ışığını yansıtması",
     "Samanyolu'nun içinde, başka yıldızların arkasında kalması",
     "Yalnız gaz ve tozdan oluşup hiç yıldız içermemesi"],
  cel=[None,"Andromeda'daki yıldızlar da Güneş gibi kendi ışığını üretir.",
       "Andromeda Samanyolu'nun içinde değil, dışında ayrı bir galaksidir.",
       "Andromeda milyarlarca yıldız içerir; soru kökünde de Samanyolu'ndan fazla yıldız içerdiği belirtilmiştir."],
  coz="Bir ışık kaynağı ne kadar uzaktaysa o kadar sönük ve küçük görünür. Andromeda, yaklaşık 2,5 milyon ışık yılı uzaklıktaki ayrı bir galaksidir; bu çok büyük uzaklık nedeniyle milyarlarca yıldızının ışığı bize soluk bir leke olarak ulaşır. 'Samanyolu'nun içinde başka yıldızların arkasında kalması' en güçlü çeldiricidir; Andromeda'yı Samanyolu'nun bir parçası sanan öğrenciyi yakalar.")

T.append({'tip': 'varsayım',
 'kalip': 'uzun şıklı',
 'z': 'zor',
 'kurgu': 'KG5',
 'k': "Bir gök bilim öyküsünde yazar, Güneş Sistemi'nin yerini değiştiriyor: Güneş Sistemi artık Samanyolu'nun diskinin içinde değil, diskin çok yukarısında ve "
      "galaksinin dışındadır. Dünya'daki öykü kahramanı gece başını kaldırıp Samanyolu'nu arıyor.\n"
      '\n'
      '**Öyküdeki gökyüzünde Samanyolu nasıl görünürdü?**',
 's': ['Merkezi parlak, kolları seçilen yuvarlak bir disk gibi',
       'Gökyüzünü boydan boya geçen daha parlak bir şerit gibi',
       'Birbirine çok yakın duran birkaç parlak yıldız gibi',
       'Görünmezdi; galaksiyi görmek için içinde olmak gerekir'],
 'cel': [None,
         'Şerit görüntüsünü galaksinin kendi biçimi sanır; şerit, diske içinden baktığımız için oluşur.',
         'Galaksiyi takımyıldız gibi düşünür; Samanyolu yüz milyarlarca yıldızdan oluşur, birkaç yıldızla görünmez.',
         "Dışarıdaki galaksilerin görülemeyeceğini sanır; Samanyolu'nun dışındaki Andromeda buradan görülebilmektedir."],
 'coz': 'Samanyolu ince ve geniş bir disktir; merkezi yoğun, çevresi sarmal kolludur. Bugün diskin içinde olduğumuz için yıldızları üst üste gelen bir şerit görürüz. '
        'Diskin yukarısından bakan biri ise diski karşıdan görür; merkezdeki parlak bölge ve kollar seçilebilir.'})

t(tip="varsayım",kalip="bağlam",z="zor",
  k="Bir bilim kurgu öyküsünde, Andromeda Galaksisi'nde yaşayan gök bilimciler çok güçlü bir teleskopla Dünya'yı gözlüyor. Andromeda, Dünya'dan yaklaşık 2,5 milyon ışık yılı uzaktadır.\n\n**Öyküdeki gök bilimciler bugün Dünya'ya baksaydı ne görürlerdi?**",
  s=["Dünya'nın yaklaşık 2,5 milyon yıl önceki hâlini; şehirleri ve modern insanları göremezlerdi.",
     "Dünya'nın bugünkü hâlini; şehirleri ve yolları görürlerdi.",
     "Dünya'nın 2,5 milyon yıl sonraki hâlini görürlerdi.",
     "Dünya'yı hiç göremezlerdi, çünkü Dünya Samanyolu'nun dışındadır."],
  cel=[None,"Dünya'dan çıkan ışığın Andromeda'ya ulaşması 2,5 milyon yıl sürer; bugün ulaşan ışık 2,5 milyon yıl önce yola çıkmıştır.",
       "Işık geçmişten gelir; hiçbir gözlemci geleceği göremez.",
       "Dünya, Samanyolu Galaksisi'nin içindedir."],
  coz="Işığın Dünya'dan Andromeda'ya ulaşması yaklaşık 2,5 milyon yıl sürer. Bu nedenle oradaki gözlemcilere bugün ulaşan ışık, Dünya'dan 2,5 milyon yıl önce çıkmıştır; o dönemde Dünya'da henüz modern insanlar ve şehirler yoktu. 'Dünya'nın bugünkü hâlini' en güçlü çeldiricidir; ışığın yolculuğunun zaman aldığını yalnız Dünya'dan bakarken düşünen öğrenciyi yakalar.")

T.append({'tip': 'hata bulma',
 'kalip': 'bağlam',
 'z': 'kolay',
 'k': 'Performans görevi raporunda Ahmet şu cümleyi yazdı: "Güneş Sistemi\'nde milyarlarca galaksi bulunur; Samanyolu Galaksisi de bunlardan biridir."\n'
      '\n'
      "**Ahmet'in cümlesindeki hata hangisidir?**",
 's': ["Galaksiler Güneş Sistemi'nde değil, evrende bulunur.",
       'Samanyolu bir galaksi değil, bir takımyıldızdır.',
       'Evrende milyarlarca değil, yalnız birkaç galaksi vardır.',
       'Galaksiler yıldız değil, yalnız gezegen içerir.'],
 'cel': [None,
         'Samanyolu, yüz milyarlarca yıldız içeren bir galaksidir; takımyıldız değildir.',
         'Evrende sayılamayacak kadar çok galaksi vardır.',
         'Galaksiler milyarlarca yıldız, gaz ve toz içerir.'],
 'coz': "Ahmet büyüklük sırasını ters kurmuştur: Güneş Sistemi, Samanyolu Galaksisi'nin içinde yer alan küçük bir sistemdir; milyarlarca galaksi ise evrende bulunur. "
        "Doğru cümle 'Evrende milyarlarca galaksi bulunur; Samanyolu da bunlardan biridir.' olmalıdır. 'Samanyolu bir takımyıldızdır' en güçlü çeldiricidir; "
        'gökyüzündeki görünüşleri nedeniyle iki kavramı karıştıran öğrenciyi yakalar.'})

T.append({'tip': 'olumsuz kök',
 'kalip': 'bağlam',
 'z': 'kolay',
 'kurgu': 'KG10',
 'k': 'Yayla kampında gökyüzünü izleyen Asil, "Geceleyin gördüğümüz her ışıklı nokta bir yıldızdır." dedi. Ablası bu genellemenin yanlış olduğunu göstermek için '
      'gökyüzünden örnekler veriyor.\n'
      '\n'
      "**Hangi örnek Asil'in genellemesini <u>çürütmez</u>?**",
 's': ['Sirius', 'Venüs', 'Andromeda', 'Uluslararası Uzay İstasyonu'],
 'cel': [None,
         "Çoban Yıldızı adına bakıp Venüs'ü yıldız sayar; Venüs ışığı yansıtan bir gezegendir, genellemeyi çürütür.",
         'Soluk lekeyi tek bir yıldız sanır; Andromeda milyarlarca yıldızdan oluşan bir galaksidir, genellemeyi çürütür.',
         'Gökyüzünde kayan parlak noktayı yıldız sanır; istasyon Güneş ışığını yansıtan bir araçtır, genellemeyi çürütür.'],
 'coz': 'Genellemeyi çürütmek için ışıklı görünen ama yıldız olmayan bir örnek gerekir. Venüs bir gezegen, Andromeda bir galaksi, Uluslararası Uzay İstasyonu ise insan '
        'yapımı bir araçtır; üçü de genellemeyi çürütür. Sirius kendi ışığını üreten bir yıldız olduğu için genellemeye uyar, onu çürütmez.'})

t(tip="olumsuz kök",kalip="uzun şıklı",z="orta",
  k="Okul gazetesi için Andromeda Galaksisi'ni tanıtan bir yazı hazırlayan Tuğçe, yazısına bazı bilgiler ekledi.\n\n**Tuğçe'nin eklediği bilgilerden hangisi <u>yanlıştır</u>?**",
  s=["Andromeda, Kraliçe takımyıldızını oluşturan yıldızlardan biridir.",
     "Andromeda, Samanyolu'na en yakın büyük galaksilerden biridir.",
     "Andromeda'dan bu gece gelen ışık yaklaşık 2,5 milyon yıl önce yola çıkmıştır.",
     "Andromeda, çok karanlık yerlerde çıplak gözle soluk bir leke olarak görülebilir."],
  cel=[None,"Bu bilgi doğrudur; Andromeda Samanyolu'nun en yakın büyük komşusudur.",
       "Bu bilgi doğrudur; Andromeda yaklaşık 2,5 milyon ışık yılı uzaklıktadır.",
       "Bu bilgi doğrudur; Andromeda karanlık gecelerde soluk bir leke gibi görülebilen en uzak gök cisimlerindendir."],
  coz="Andromeda, milyarlarca yıldızdan oluşan ayrı bir galaksidir; tek bir yıldız değildir. Gökyüzünde Kraliçe takımyıldızının yakınında görünür, ancak Kraliçe'nin yıldızları Samanyolu'nda, Andromeda ise çok daha uzaktadır. 'Işığı 2,5 milyon yıl önce yola çıkmıştır' en güçlü çeldiricidir; ışık yılı ile ışığın yolculuk süresi arasındaki ilişkiyi kuramayan öğrenciyi yakalar.")

T.append({'tip': 'karar',
 'kalip': 'uzun şıklı',
 'z': 'kolay',
 'kurgu': 'KG8',
 'k': 'Bilim müzesindeki yeni sergide üç salon var: Yıldızlar, Takımyıldızlar ve Galaksiler. Gönüllü rehber Umay, fotoğrafların altındaki açıklamaları okuyarak '
      'Galaksiler salonuna asılacak fotoğrafı seçecek.\n'
      '\n'
      '**Umay hangi açıklamanın bulunduğu fotoğrafı bu salona asmalıdır?**',
 's': ['Kütle çekimiyle bir arada duran milyarlarca yıldız, gaz ve toz',
       "Dünya'dan bakıldığında W harfine benzeyen beş parlak yıldız",
       'Çevresinde gezegenler dolanan, kendi ışığını üreten gök cismi',
       'Kuzey yönünde, gece boyunca hemen hemen aynı yerde görünen yıldız'],
 'cel': [None,
         'Birden çok yıldızı galaksi için yeterli sayar; W biçimli beş yıldız Kraliçe takımyıldızıdır.',
         'Gezegenlerin varlığını galaksi olma ölçütü sanır; bu açıklama Güneş gibi tek bir yıldızı anlatır.',
         "Ünlü bir gök cismini galaksiyle karıştırır; anlatılan cisim Kutup Yıldızı'dır ve Samanyolu'nun içindedir."],
 'coz': 'Galaksi; milyarlarca yıldızın, gazın ve tozun kütle çekimiyle bir arada durduğu yapıdır. W biçiminde görünen beş yıldız bir takımyıldız, çevresinde gezegenler '
        "dolanan ve ışık üreten cisim tek bir yıldızdır. Kuzeyde yeri değişmeyen yıldız da Kutup Yıldızı'dır; bunlar öteki salonlara aittir."})

T.append({'tip': 'kavram tanımlama',
 'kalip': 'uzun şıklı',
 'z': 'kolay',
 'kurgu': 'KG9',
 'k': 'Sözlük hazırlayan bir grup, evren maddesine şu cümleyi yazdı: "Evren, bütün galaksilerin toplamıdır." Danışman öğretmen cümlenin yanlış olmadığını ama eksik '
      'kaldığını, bir cümle daha eklenmesi gerektiğini söyledi.\n'
      '\n'
      '**Tanımı bilimsel olarak tamamlayan cümle hangisidir?**',
 's': ['Galaksilerin arasındaki boşluk ve enerji de evrene dâhildir.',
       'Galaksilerin arasındaki boşluk evrenin dışında kalır.',
       "Evrenin en büyük galaksisi Samanyolu, merkezi de Güneş'tir.",
       'Evrene yalnız çıplak gözle görülebilen galaksiler dâhildir.'],
 'cel': [None,
         'Evreni yalnız gök cisimlerinden oluşmuş sayar; galaksilerin arasındaki boşluk da evrenin parçasıdır.',
         "Bulunduğumuz yeri merkez sanır; Güneş, Samanyolu'nun bile merkezinde değildir ve Andromeda Samanyolu'ndan büyüktür.",
         'Görmediğini yok sayar; teleskoplar çıplak gözle görülmeyen sayısız galaksiyi göstermiştir.'],
 'coz': 'Evren; bütün galaksileri, yıldızları, gezegenleri, gaz ve tozu, bunların arasındaki boşluğu ve enerjiyi kapsayan bütündür. Grubun cümlesi yalnız galaksileri '
        'saydığı için boşluk ve enerji dışarıda kalmıştır. Eklenmesi gereken cümle bu eksikliği giderir; öteki cümleler tanıma yanlış bilgi katar.'})

T.append({'tip': 'karşılaştırma',
 'kalip': 'uzun şıklı',
 'z': 'orta',
 'k': 'Fen öğretmeni, galaksi ile takımyıldız arasındaki temel farkı tek bir cümleyle yazmalarını istedi.\n'
      '\n'
      '**Galaksi ile takımyıldız arasındaki temel farkı doğru veren cümle hangisidir?**',
 's': ["Galaksi kütle çekimiyle bir arada durur; takımyıldız ise Dünya'dan görünen bir şekildir.",
       'Galaksi yalnız gaz ve tozdan, takımyıldız ise yalnız yıldızlardan oluşur.',
       'Takımyıldızlar galaksilerden daha büyük yapılardır.',
       'Galaksiler yalnız teleskopla, takımyıldızlar ise yalnız çıplak gözle görülebilir.'],
 'cel': [None,
         'Galaksiler milyarlarca yıldızı da içerir; yalnız gaz ve tozdan oluşmaz.',
         "Takımyıldızdaki yıldızların hepsi Samanyolu Galaksisi'nin içindedir; takımyıldız galaksiden çok küçüktür.",
         'Samanyolu ve Andromeda çıplak gözle görülebilir; ayrıca bu bir görülme yolu farkıdır, yapıların temel farkı değildir.'],
 'coz': "Galaksi; milyarlarca yıldız, gaz ve tozun kütle çekimiyle bir arada durduğu gerçek bir yapıdır. Takımyıldız ise Dünya'dan bakıldığında yan yana görünen "
        "yıldızlara insanların verdiği addır; bu yıldızlar uzayda birbirinden çok uzak olabilir. 'Takımyıldızlar galaksilerden büyüktür' en güçlü çeldiricidir; "
        'gökyüzünde geniş bir alanı kaplayan takımyıldızı gerçekte de büyük sanan öğrenciyi yakalar.'})

t(tip="model-benzetme",kalip="bağlam",z="orta",
  k="Kıyıda kum tanelerine bakan Furkan, öğretmeninin \"Güneş, Samanyolu'nda bu plajdaki kum tanelerinden biri gibidir.\" sözünü hatırladı.\n\n**Öğretmenin benzetmesi Güneş ile ilgili hangi bilgiyi anlatmaya uygundur?**",
  s=["Güneş, Samanyolu'ndaki yüz milyarlarca yıldızdan yalnız biridir.",
     "Güneş, Samanyolu'ndaki en büyük yıldızdır.",
     "Güneş, Samanyolu'nun merkezinde bulunur.",
     "Güneş bir yıldız değil, küçük bir gök taşıdır."],
  cel=[None,"Benzetmede Güneş sıradan bir kum tanesine benzetilmiştir; en büyük olduğu anlatılmamaktadır.",
       "Benzetme Güneş'in konumunu değil, galaksideki çok sayıda yıldızdan biri olduğunu anlatmaktadır.",
       "Kum tanesi benzetmesi Güneş'in sayıca çok olan yıldızlardan biri olduğunu anlatır; Güneş bir yıldızdır."],
  coz="Plajda sayılamayacak kadar çok kum tanesi vardır ve her biri bunlardan yalnız biridir. Güneş de Samanyolu'ndaki yüz milyarlarca yıldızdan biridir; galaksinin içinde sıradan bir yıldızdır. 'Güneş Samanyolu'nun merkezindedir' en güçlü çeldiricidir; Güneş'i Güneş Sistemi'nin merkezinde gördüğü için galaksinin de merkezinde sanan öğrenciyi yakalar.")

T.append({'tip': 'hiyerarşi kurma',
 'kalip': 'bağlam',
 'z': 'kolay',
 'kurgu': 'KG5',
 'k': 'Planetaryum tabletindeki uygulama bütün evreni göstererek açılıyor. Her dokunuş, dokunulan yapının içine girip onu oluşturan yapıları gösteriyor. İpek ilk '
      "dokunuşta Andromeda'yı seçti; ikinci dokunuşta ekrandaki yapılardan birine girecek.\n"
      '\n'
      "**İpek'in ikinci dokunuşta seçebileceği yapı hangisidir?**",
 's': ["Andromeda'daki bir yıldız", 'Güneş Sistemi', 'Kutup Yıldızı', 'Samanyolu Galaksisi'],
 'cel': [None,
         "Her galaksinin içinde Güneş Sistemi olduğunu sanır; Güneş Sistemi Andromeda'nın değil Samanyolu'nun içindedir.",
         "Gökyüzünde gördüğü yıldızı Andromeda'ya ait sayar; Kutup Yıldızı Samanyolu'ndaki yıldızlardandır.",
         'İki galaksiyi iç içe düşünür; Samanyolu ile Andromeda evrende ayrı ayrı duran komşu galaksilerdir.'],
 'coz': 'Uygulama her dokunuşta bir basamak içeri girer: evrenden galaksiye, galaksiden yıldızlara. İlk dokunuşta Andromeda seçildiğine göre ekranda yalnız '
        "Andromeda'nın içindeki yıldızlar, gaz ve toz vardır. Güneş Sistemi ve Kutup Yıldızı Samanyolu'nun içindedir; Samanyolu ise Andromeda'nın dışındaki başka bir "
        'galaksidir.'})

T.append({'tip': 'deney tasarımı',
 'kalip': 'uzun şıklı',
 'z': 'zor',
 'k': "Samanyolu'nun neden gökyüzünde bir şerit gibi göründüğünü sınıfa göstermek isteyen bir grup, farklı model önerileri hazırladı.\n"
      '\n'
      '**Grubun önerilerinden hangisi bu amaca en uygundur?**',
 's': ['Boncukları yuvarlak, düz bir tepsiye yayıp tepsinin ortasından, tepsi düzleminde bakmak',
       'Bir topun yüzeyine boncukları eşit aralıklarla yapıştırıp topu uzaktan incelemek',
       'Boncukları tek bir düz çizgi boyunca dizip çizginin ucundan bakmak',
       'Boncukları bir kavanoza rastgele doldurup kavanoza yukarıdan bakmak'],
 'cel': [None,
         'Gözlemci topun dışında kalır; ayrıca Samanyolu top değil, ince bir disktir.',
         'Samanyolu tek sıra yıldızdan oluşmaz; bu model her yönde yalnız tek bir boncuk sırası gösterir.',
         'Kavanozdaki boncuklar her yöne aynı biçimde dağılır; disk biçimi ve gözlemcinin diskin içinde olması gösterilemez.'],
 'coz': 'Samanyolu ince bir disktir ve Güneş Sistemi bu diskin içindedir. Tepsi modelinde göz diskin içine ve düzlemine konduğunda tepsi doğrultusunda çok sayıda boncuk '
        'üst üste görünür, tepsiye dik doğrultularda ise hiç boncuk görülmez; bu, gökyüzündeki şeridi modellemeye uygundur. Tek çizgi modeli en güçlü çeldiricidir; '
        "'şerit' görüntüsünü yıldızların tek sıra hâlinde dizilmesi sanan öğrenciyi yakalar."})

T.append({'tip': 'sınıflandırma',
 'kalip': 'uzun şıklı',
 'z': 'orta',
 'kurgu': 'KG8',
 'k': 'Kelime oyununda sunucu üç ipucu veriyor: "Aradığım gök cisimleri Samanyolu\'nun içindedir. Güneş Sistemi\'nin dışındadır. Her biri kendi ışığını üreten tek bir '
      'gök cismidir." Takımlar üç cisimlik bir liste yazacak.\n'
      '\n'
      '**Üç ipucuna birden uyan liste hangisidir?**',
 's': ['Sirius, Vega, Kutup Yıldızı', 'Güneş, Vega, Kutup Yıldızı', 'Sirius, Venüs, Kutup Yıldızı', 'Sirius, Vega, Andromeda'],
 'cel': [None,
         "İkinci ipucunu atlar; Güneş bir yıldızdır ama Güneş Sistemi'nin içindedir.",
         "Çoban Yıldızı adına bakar; Venüs Güneş Sistemi'nde bulunan ve kendi ışığını üretmeyen bir gezegendir.",
         "Andromeda'yı yıldız sanır; Andromeda Samanyolu'nun dışında, milyarlarca yıldızdan oluşan bir galaksidir."],
 'coz': "Üç ipucu birlikte Samanyolu'nda, Güneş'ten başka bir yıldızı anlatır. Sirius, Vega ve Kutup Yıldızı bu koşulları sağlar. Güneş ikinci ipucuna, Venüs ikinci ve "
        'üçüncü ipuçlarına, Andromeda ise birinci ve üçüncü ipuçlarına uymaz.'})

T.append({'tip': 'karşılaştırma',
 'kalip': 'bağlam',
 'z': 'kolay',
 'k': "Gece gökyüzünde Kutup Yıldızı'nı bulan Yiğit, gündüz gördüğü Güneş ile bu yıldızın ortak bir özelliği olup olmadığını merak etti.\n"
      '\n'
      "**Güneş ile Kutup Yıldızı'nın ortak özelliği hangisidir?**",
 's': ['İkisi de kendi ışığını üreten yıldızlardır.',
       "İkisi de Güneş Sistemi'nin içinde yer alır.",
       "İkisi de Dünya'ya eşit uzaklıktadır.",
       "İkisi de Güneş'ten aldığı ışığı yansıtır."],
 'cel': [None,
         "Kutup Yıldızı Güneş Sistemi'nin dışında, yaklaşık 430 ışık yılı uzaklıktaki başka bir yıldızdır.",
         'Güneş yaklaşık 8 ışık dakikası, Kutup Yıldızı ise yaklaşık 430 ışık yılı uzaktadır.',
         'Yıldızlar ışığı yansıtmaz, kendileri üretir; Güneş ışığını yansıtan gök cisimleri gezegenler ve uydulardır.'],
 'coz': "Güneş ve Kutup Yıldızı, kendi ışığını ve ısısını üreten yıldızlardır ve ikisi de Samanyolu Galaksisi'nde bulunur. Güneş, Dünya'ya çok yakın olduğu için gündüz "
        "gökyüzünü aydınlatır; Kutup Yıldızı ise çok uzak olduğu için küçük bir nokta gibi görünür. 'İkisi de Güneş Sistemi'nin içinde yer alır' en güçlü çeldiricidir; "
        "gökyüzünde gördüğü her yıldızı Güneş Sistemi'nin parçası sanan öğrenciyi yakalar."})

# ---------------------------------------------------------------- OYSS
O=[]
def o(**k): O.append(k)

O.append({'tip': 'kavram yapılandırma',
 'z': 'orta',
 'g': 'P71',
 'kurgu': 'KG4',
 'islev': 'Öğrenci hangi fotoğrafın hangi klasörde olduğunu yalnız görselden alır.',
 'k': 'Uzay fotoğraflarını bilgisayarında saklayan Deniz, klasörleri gerçek evrendeki gibi iç içe açtı: Bir yapı hangi yapının içindeyse klasörü de onun klasörünün '
      'içinde olmalı. Fotoğrafları yerleştirirken ikisini yanlış klasöre koydu.',
 'p': [('Yanlış klasördeki iki fotoğrafı ve taşınmaları gereken klasörleri gerekçesiyle yazınız.',
        "Kutup Yıldızı, Güneş Sistemi'nin dışında bir yıldızdır; Samanyolu Galaksisi klasörüne taşınmalıdır. Andromeda ayrı bir galaksidir; doğrudan Evren klasörüne "
        'taşınmalıdır.',
        4,
        'Bir fotoğrafı doğru yere gerekçesiyle taşıyan öğrenciye 2 puan; iki fotoğrafı bulup yeni klasörleri yazmayan öğrenciye 2 puan verilir.'),
       ('Deniz, Avcı takımyıldızının fotoğrafını hangi klasöre koymalıdır? Yıldızlarının yerini düşünerek açıklayınız.',
        "Samanyolu Galaksisi klasörüne koymalıdır; takımyıldızı oluşturan yıldızların hepsi Samanyolu'nun içinde, Güneş Sistemi'nin dışındadır.",
        3,
        'Doğru klasörü yazıp yıldızların yerini belirtmeyen öğrenciye 1 puan verilir.'),
       ("Deniz'in klasörlerinde Evren klasörünü içine alan başka bir klasör açılmamasının nedenini yazınız.",
        'Evren bütün galaksileri, maddeyi, boşluğu ve enerjiyi kapsar; onu içine alan daha büyük bir yapı tanımlanmaz.',
        2,
        'Evrenin en büyük yapı olduğunu yazıp neleri kapsadığını belirtmeyen öğrenciye 1 puan verilir.')]})

O.append({'tip': 'veri yorumlama',
 'z': 'orta',
 'g': 'P37',
 'k': "Gözlem kulübündeki Batuhan, bazı gök cisimlerinin Dünya'ya uzaklıklarını ışığın yolculuk süresiyle gösteren bir tablo hazırladı; son sütunu ise boş bıraktı.",
 'p': [("Tablonun son sütununu doldurunuz. Samanyolu'nun çapının yaklaşık 100 000 ışık yılı olduğunu kullanarak Andromeda için kararınızı gerekçelendiriniz.",
        "Ay, Güneş ve Sirius Samanyolu'nun içindedir. Andromeda'nın uzaklığı (2 500 000 ışık yılı) Samanyolu'nun çapından çok büyük olduğu için Andromeda Samanyolu'nun "
        'dışında ayrı bir galaksidir.',
        4,
        "Dört satırı doğru doldurup Andromeda için gerekçe yazmayan öğrenciye 2 puan; yalnız Andromeda'yı doğru gerekçeyle açıklayana 2 puan verilir."),
       ("Bu gece Sirius'a baktığımızda gördüğümüz ışık yıldızdan ne zaman çıkmıştır? Açıklayınız.",
        'Yaklaşık 8,6 yıl önce çıkmıştır; çünkü Sirius 8,6 ışık yılı uzaktadır ve ışık bir yılda 1 ışık yılı yol alır.',
        3,
        "'8,6 yıl önce' yazıp ışık yılı kavramıyla açıklamayan öğrenciye 1 puan verilir."),
       ("Güneş'te şu anda olan bir değişikliği Dünya'dan ne zaman fark edeceğimizi gerekçesiyle yazınız.",
        "Yaklaşık 8 dakika sonra; Güneş'ten çıkan ışık Dünya'ya yaklaşık 8 dakikada ulaşır.",
        3,
        "'Hemen' yazan öğrenciye puan verilmez; süreyi doğru yazıp gerekçesiz bırakan öğrenciye 2 puan verilir.")]})

o(tip="gözlem yorumlama",z="orta",g="P38",
  k="Doğu Anadolu'daki bir gözlemevini ziyaret eden öğrenciler, Ay'sız bir gecede gökyüzünü boydan boya geçen parlak bir ışık şeridi gördü. Şehirde yaşayan öğrencilerin çoğu bu şeridi ilk kez görüyordu.",
  p=[("Öğrencilerin gördüğü ışık şeridi nedir? Şeridin neden bir şerit biçiminde göründüğünü açıklayınız.",
      "Samanyolu Galaksisi'dir. Güneş Sistemi galaksinin disk biçimli yapısının içindedir; disk boyunca baktığımızda çok sayıda yıldızın ışığı üst üste gelerek şerit gibi görünür.",4,
      "Şeridin Samanyolu olduğunu yazıp şerit biçimini açıklamayan öğrenciye 2 puan; açıklamada yalnız 'çok yıldız var' diyen öğrenciye 3 puan verilir."),
     ("Öğrencilerin çoğunun bu şeridi şehirde hiç görememesinin nedenini yazınız.",
      "Şehirlerdeki yapay ışıklar (sokak lambaları, binalar, reklam panoları) gökyüzünü aydınlatır; bu ışık kirliliği soluk Samanyolu şeridini görmeyi engeller.",3,
      "Nedeni 'şehir ışıkları' olarak yazıp gökyüzünün aydınlanmasıyla ilişkilendirmeyen öğrenciye 2 puan verilir."),
     ("Gözlemevlerinin şehirlerden uzak, yüksek dağlara kurulmasının bu gözlemle ilişkisini açıklayınız.",
      "Şehirden uzak yerlerde ışık kirliliği azdır; yüksek yerlerde ise havadaki toz, nem ve bulut daha az olduğundan soluk gök cisimleri daha net görülür.",3,
      "Yalnız ışık kirliliğini ya da yalnız yüksekliğin etkisini yazan öğrenciye 2 puan verilir.")])

O.append({'tip': 'kavram yapılandırma',
 'z': 'zor',
 'g': 'P72',
 'kurgu': 'KG7',
 'islev': 'Öğrenci hangi yapının hangisini kapsadığını yalnız görselden alır.',
 'k': 'Şifre çözme etkinliğinde Dünya, Güneş Sistemi, Samanyolu Galaksisi ve Evren yerine K, L, M ve N harfleri yazıldı. Öğrencilere yalnız hangi yapının hangisini '
      'kapsadığını gösteren bir çizelge verildi.',
 'p': [('K, L, M ve N harflerinin hangi yapıları gösterdiğini yazınız.',
        'L: Evren, N: Samanyolu Galaksisi, K: Güneş Sistemi, M: Dünya.',
        3,
        'Yalnız iki harfin yerini karıştıran öğrenciye 2 puan, yalnız bir harfi doğru bulan öğrenciye 1 puan verilir.'),
       ('L ile M\'yi nasıl bulduğunuzu çizelgedeki "Evet" sayılarını kullanarak açıklayınız.',
        'L satırında üç "Evet" vardır; öteki üç yapıyı kapsadığı için evrendir. M satırında hiç "Evet" yoktur; hiçbirini kapsamadığı için Dünya\'dır.',
        3,
        'İki harften yalnız birini satırındaki verilerle açıklayan öğrenciye 2 puan verilir.'),
       ('Çizelgeye Andromeda için P satırı ve P sütunu eklenirse hangi kutulara "Evet" yazılacağını gerekçesiyle belirtiniz.',
        'Yalnız L satırının P sütununa "Evet" yazılır; Andromeda\'yı evren kapsar. P satırında "Evet" olmaz, çünkü Andromeda ne Samanyolu\'nu ne Güneş Sistemi\'ni ne de '
        "Dünya'yı içine alır.",
        4,
        'L satırını doğru yazıp P satırını değerlendirmeyen öğrenciye 2 puan; Samanyolu satırına da "Evet" yazan öğrenciye 1 puan verilir.')]})

O.append({'tip': 'ürün tasarlama',
 'z': 'orta',
 'g': 'P40',
 'k': 'Hilal, boş bir konserve kutusunun tabanına çivi ve çekiçle delikler açıp kutunun içine bir el feneri koydu. Karanlık odada ışık deliklerden geçerek tavanda bir '
      'takımyıldızın şeklini oluşturdu.',
 'p': [("Hilal'in kutunun tabanına şeklini deldiği takımyıldızı ve kuzey yönünü bulmak için modele eklemesi gereken takımyıldızı yazınız.",
        "Büyükayı takımyıldızını delmiştir. Kuzey yönünü bulmak için Kutup Yıldızı'nın bulunduğu Küçükayı'yı da eklemesi gerekir.",
        3,
        "Takımyıldızı doğru adlandırıp eklenmesi gereken takımyıldızı yazmayan öğrenciye 1 puan; Küçükayı yerine yalnız 'Kutup Yıldızı' yazana 2 puan verilir."),
       ('Hilal, gökyüzünde daha parlak görünen yıldızları modelinde nasıl gösterebilir? Bir öneri yazınız.',
        'Parlak görünen yıldızlar için daha büyük delikler, sönük görünenler için daha küçük delikler açabilir.',
        3,
        'Öneriyi yazıp hangi yıldızlara uygulanacağını belirtmeyen öğrenciye 2 puan verilir.'),
       ("Hilal'in modelinin takımyıldızlarla ilgili gerçeği yansıtmayan bir yönünü yazınız.",
        "Tavandaki bütün noktalar aynı yüzeyde, yani gözlemciden aynı uzaklıkta görünür; gerçekte takımyıldızdaki yıldızlar Dünya'dan çok farklı uzaklıklardadır.",
        4,
        "'Noktalar gerçek yıldız değildir' gibi genel bir sınırlılık yazan öğrenciye 1 puan; uzaklık farkını yazıp gerekçelendirmeyen öğrenciye 2 puan verilir.")]})

O.append({'tip': 'veri yorumlama',
 'z': 'zor',
 'g': 'P41',
 'k': "Büyükayı takımyıldızının kepçesini oluşturan yedi yıldızın Dünya'ya yaklaşık uzaklıkları sütun grafiğinde verilmiştir. Bu yıldızlar gökyüzünde birbirine yakın "
      'görünür.',
 'p': [("Grafiğe göre Dünya'ya en yakın ve en uzak yıldızları bulup aralarındaki uzaklık farkını hesaplayınız.",
        "En yakın Merak (79 ışık yılı), en uzak Dubhe'dir (123 ışık yılı). Fark yaklaşık 44 ışık yılıdır.",
        3,
        'Yıldızları doğru bulup farkı hesaplamayan ya da yanlış hesaplayan öğrenciye 2 puan verilir.'),
       ('Grafikteki beş yıldızın uzaklıkları birbirine yakındır (79-84 ışık yılı). Merak ile Dubhe ise gökyüzünde yan yana görünür. Bu verilerin takımyıldızlar hakkında '
        'ne gösterdiğini açıklayınız.',
        "Takımyıldızlar, Dünya'dan bakıldığında yan yana görünen yıldızlardan oluşur; bu yıldızların bazıları uzayda birbirine görece yakın olabilir, bazıları ise "
        'birbirinden çok uzak olabilir. Takımyıldız bir görünüştür.',
        4,
        "Yalnız 'uzaklıkları farklı' yazıp takımyıldızın bir görünüş olduğu sonucuna ulaşmayan öğrenciye 2 puan verilir."),
       ("Dubhe'den bu gece gelen ışık yola çıktığında Dünya'da yaşayan insanlar için yaklaşık kaç yıl önce olduğunu yazınız ve nedenini açıklayınız.",
        "Yaklaşık 123 yıl önce; çünkü Dubhe 123 ışık yılı uzaktadır ve ışığı Dünya'ya 123 yılda ulaşır.",
        3,
        'Sayıyı doğru yazıp nedenini açıklamayan öğrenciye 1 puan verilir.')]})

O.append({'tip': 'deney tasarlama',
 'z': 'zor',
 'g': 'P42',
 'k': "Burcu, takımyıldızdaki yıldızların Dünya'dan farklı uzaklıklarda olmasına karşın neden yan yana göründüğünü modellemek istiyor. Karanlık bir odaya dört masa "
      'lambasını farklı uzaklıklara yerleştirip tek bir noktadan bakacak.',
 'p': [("Burcu'nun modelinde gözlemcinin, lambaların ve lambaların gözlemciye uzaklıklarının neyi temsil ettiğini yazınız.",
        "Gözlemci Dünya'yı (Dünya'daki gözlemciyi), lambalar yıldızları, lambaların gözlemciye uzaklıkları ise yıldızların Dünya'ya uzaklıklarını temsil eder.",
        3,
        'Üç öğeden ikisini doğru eşleştiren öğrenciye 2 puan, birini doğru eşleştirene 1 puan verilir.'),
       ('Lambalar yan yana görünecek ama farklı uzaklıklarda olacak biçimde deneyin nasıl kurulacağını ve gözlemin nasıl yapılacağını adım adım yazınız.',
        'Gözlemci odanın bir ucunda sabit bir noktaya oturur ve tek gözle bakar. Lambalar ona farklı uzaklıklara konur ama hepsi aynı bakış alanında, birbirine yakın '
        'doğrultularda yerleştirilir. Oda karartılır; gözlemci yalnız ışıkları görür ve bir şekil oluşturup oluşturmadıklarını not eder. Sonra yandan bakılarak '
        'lambaların gerçek uzaklıkları ölçülüp karşılaştırılır.',
        4,
        'Gözlemcinin sabit noktadan bakmasını ve odanın karartılmasını içeren ama uzaklıkların sonradan ölçülüp karşılaştırılmasını belirtmeyen plana 3 puan; yalnız '
        "'lambaları farklı yerlere koyar' yazana 1 puan verilir."),
       ('Burcu, sönük ama yakın bir lamba ile parlak ama uzak bir lambanın gözlemciye aynı parlaklıkta görünebileceğini fark etti. Bu gözlemin gerçek yıldızlarla ilgili '
        'neyi gösterdiğini açıklayınız.',
        "Bir yıldızın gökyüzünde ne kadar parlak göründüğüne bakarak Dünya'ya ne kadar uzak olduğuna karar verilemez; görünen parlaklık hem yıldızın gerçek parlaklığına "
        'hem de uzaklığına bağlıdır.',
        3,
        "'Parlaklık uzaklığı göstermez' yazıp iki etkenden yalnız birini belirten öğrenciye 2 puan verilir.")]})

o(tip="gözlem yorumlama",z="orta",g="P43",
  k="Bir uzay teleskobunun Andromeda Galaksisi'ni gösteren temsilî görüntüsünde üç gök cismi işaretlenmiştir. Andromeda, Dünya'dan yaklaşık 2,5 milyon ışık yılı uzaktadır.",
  p=[("Yıldız işaretli parlak bölge ile üçgen işaretli keskin ışık noktası sırasıyla neyi gösterir? Üçgen işaretli noktanın hangi galaksiye ait olduğunu gerekçesiyle yazınız.",
      "Yıldız: Andromeda Galaksisi'nin yoğun ve parlak merkezi. Üçgen: Samanyolu'ndaki bir yıldız; tek tek keskin nokta olarak görülen yıldızlar bize çok daha yakın olan Samanyolu yıldızlarıdır, Andromeda'nın önünde görünürler.",4,
      "İki işareti doğru adlandırıp üçgenin Samanyolu'na ait olduğunu gerekçelendirmeyen öğrenciye 2 puan verilir."),
     ("Daire işaretli soluk ve yuvarlak ışık bulutu tek bir yıldız mıdır? Görüntüdeki ipuçlarına dayanarak açıklayınız.",
      "Tek bir yıldız değildir. Keskin bir nokta değil, bulanık ve geniş bir ışık bulutu olarak görünmektedir; Andromeda'nın yakınındaki küçük bir galaksi gibi çok sayıda yıldızın birleşik ışığıdır.",3,
      "'Değildir' deyip gerekçe yazmayan öğrenciye 1 puan verilir."),
     ("Andromeda ile Samanyolu arasında bir benzerlik yazınız. Andromeda'nın görüntüdeki hâli onun bugünkü hâli midir? Açıklayınız.",
      "Benzerlik: İkisi de milyarlarca yıldız, gaz ve tozdan oluşan, kütle çekimiyle bir arada duran galaksilerdir. Görüntü bugünkü hâli değildir; ışık 2,5 milyon yılda geldiği için Andromeda'nın yaklaşık 2,5 milyon yıl önceki hâlini görürüz.",3,
      "İki bölümden yalnız birini doğru yanıtlayan öğrenciye 1 puan; ikisini yanıtlayıp ışık yılı gerekçesini yazmayan öğrenciye 2 puan verilir.")])

o(tip="ürün tasarlama",z="orta",g="P44",
  k="Fen öğretmeni, yıldız, galaksi ve evren konusunu istasyon tekniğiyle işlemek için bir plan hazırladı. Planın 4. istasyonu ise henüz boş.",
  p=[("4. istasyon (Evren) için grubun yapacağı bir iş ve kullanılacak malzemeleri yazınız. Görev, diğer istasyonlardaki bilgileri bir araya getirmelidir.",
      "Örnek: Grup, iç içe geçen kartonlarla Dünya'dan evrene uzanan bir 'evrendeki adresimiz' modeli yapar ve her katmana o yapı hakkında bir bilgi kartı yapıştırır. Malzeme: Farklı boyutlarda renkli kartonlar, makas, yapıştırıcı, önceki istasyonların bilgi kartları.",4,
      "Uygun bir görev yazıp önceki istasyonlarla ilişkilendirmeyen öğrenciye 2 puan; görev ve ilişkilendirme doğru, malzeme eksikse 3 puan verilir."),
     ("2. istasyonda gruplar takımyıldızları gök atlasında bulacak. Bu istasyona takımyıldızların bir görünüş olduğunu anlamaya yardım edecek bir soru ekleyiniz.",
      "Örneğin: 'Bulduğunuz takımyıldızdaki yıldızların Dünya'ya uzaklıklarını kaynaklardan araştırınız. Uzaklıklar birbirine eşit mi? Bu ne anlama gelir?'",3,
      "Takımyıldızla ilgili ama uzaklık ya da görünüş konusuna değinmeyen bir soru yazan öğrenciye 1 puan verilir."),
     ("İstasyon çalışması sonunda grupların birbirini değerlendirmesi için akran değerlendirme formuna yazılacak iki ölçüt öneriniz.",
      "Örneğin: 'Grubun ürünündeki bilgiler bilimsel olarak doğru mu?' ve 'Grup üyeleri çalışırken birbirlerini dinleyip olumlu bir dil kullandı mı?'",3,
      "Bir ölçütü uygun yazan öğrenciye 1 puan; iki ölçüt yazıp ikisi de yalnız görünüşle ilgili (ör. 'renkli mi?') olan öğrenciye 1 puan verilir.")])

O.append({'tip': 'hesaplama',
 'z': 'kolay',
 'g': 'P73',
 'kurgu': 'KG15',
 'islev': 'Öğrenci mesajın gideceği yerlerin uzaklığını yalnız görselden alır.',
 'k': 'Telsizle uzaya mesaj gönderen bir kulüp, mesajın üç farklı yere ne kadar sürede ulaşacağını merak ediyor. Telsiz sinyalleri uzayda ışıkla aynı hızda, yani '
      'saniyede yaklaşık 300 000 km yol alır.',
 'p': [("Mesajın gönderildiği gün Mars'ın Dünya'ya uzaklığını kilometre olarak hesaplayınız.",
        '12 dakika = 12 × 60 = 720 saniye; 720 × 300 000 = 216 000 000 km.',
        4,
        "Dakikayı saniyeye doğru çevirip çarpmada hata yapan öğrenciye 2 puan; 12 ile 300 000'i doğrudan çarpan öğrenciye 1 puan verilir."),
       ("Proxima Centauri'den mesaja hemen cevap verildiğini düşünerek cevabın, mesajın gönderilmesinden kaç yıl sonra Dünya'ya ulaşacağını açıklayınız.",
        'Mesaj 4,2 yılda gider, cevap 4,2 yılda döner; toplam 8,4 yıl sonra ulaşır.',
        3,
        'Yalnız gidiş süresini (4,2 yıl) yazan öğrenciye 1 puan; 8,4 yılı işlemsiz yazan öğrenciye 2 puan verilir.'),
       ('Kulüp üyelerinden biri ışık yılının bir süre birimi olduğunu söylüyor. Bu görüşü tablodan yararlanarak düzeltiniz.',
        "Işık yılı bir uzaklık birimidir; ışığın bir yılda aldığı yoldur. Tabloda da 4,2 ışık yılı, Proxima Centauri'nin Dünya'ya uzaklığı olarak verilmiştir.",
        2,
        'Uzaklık birimi olduğunu yazıp tabloyla ya da tanımla desteklemeyen öğrenciye 1 puan verilir.')]})

o(tip="hata bulma",z="kolay",g="P46",
  k="Sınıf panosuna asılan \"Galaksimiz ve evren\" afişinde Samanyolu Galaksisi üstten çizilmiş, Güneş Sistemi sarı bir noktayla gösterilmiştir. Afişte galaksinin çevresi boş bırakılmıştır.",
  p=[("Yıldız işaretli sarı noktanın konumundaki hatayı yazınız ve doğrusunu açıklayınız.",
      "Güneş Sistemi galaksinin tam merkezinde gösterilmiştir. Doğrusu: Güneş Sistemi merkezden uzakta (yaklaşık 26 000 ışık yılı), sarmal kollardan birinin üzerinde yer alır.",4,
      "Hatayı bulup doğru konumu yazmayan öğrenciye 2 puan verilir."),
     ("Üçgen işaretli boş alanla ilgili afişteki eksikliği yazınız.",
      "Afişte Samanyolu evrendeki tek galaksiymiş gibi gösterilmiştir. Evrende Andromeda gibi sayısız başka galaksi vardır; çevreye başka galaksiler de çizilmelidir.",3,
      "Eksikliği yazıp evrende çok sayıda galaksi olduğunu belirtmeyen öğrenciye 1 puan verilir."),
     ("Afişin başlığına uygun olarak afişe eklenebilecek bir bilgi kartı yazınız (en fazla iki cümle).",
      "Örneğin: 'Samanyolu, yüz milyarlarca yıldız, gaz ve tozdan oluşan bir galaksidir; Güneş bu yıldızlardan biridir. Samanyolu da evrendeki sayısız galaksiden yalnız biridir.'",3,
      "Bilimsel olarak doğru ama yalnız bir kavrama (yalnız yıldız ya da yalnız galaksi) değinen karta 2 puan verilir.")])

O.append({'tip': 'neden-sonuç',
 'z': 'orta',
 'g': 'P74',
 'kurgu': 'KG18',
 'islev': 'Öğrenci aynı yıldızlara verilen adları yalnız görselden alır.',
 'k': 'Uluslararası mektuplaşma projesinde farklı ülkelerden öğrenciler, Büyükayı takımyıldızının en parlak yedi yıldızına kendi kültürlerinde verilen adları birbirine '
      'yazdı. Duygu, gelen adları bir çizelgede topladı.',
 'p': [('Aynı yedi yıldıza farklı adlar verilmesinin nedenini açıklayınız.',
        "Takımyıldızlar, yıldızların Dünya'dan görünen dizilişine insanların verdiği adlardır; her toplum aynı dizilişi kendi yaşamındaki bir nesneye benzetmiştir.",
        3,
        'Yalnız kültürlerin farklı olduğunu yazıp adların görünüşe göre verildiğini belirtmeyen öğrenciye 2 puan verilir.'),
       ('Bu yedi yıldızın bir galaksi sayılıp sayılamayacağını gerekçesiyle yazınız.',
        "Sayılamaz. Bu adlar yalnız Dünya'dan görünüşü anlatır; yedi yıldızın hepsi Samanyolu'nun içindedir. Galaksi ise milyarlarca yıldızın, gazın ve tozun kütle "
        'çekimiyle bir arada durduğu yapıdır.',
        4,
        'Sayılamayacağını yazıp yalnız görünüşten söz eden öğrenciye 2 puan; galaksinin tanımını da yazıp karşılaştırmayan öğrenciye 3 puan verilir.'),
       ('Eski Türklerin kuzeyi bulurken bu yedi yıldızdan nasıl yararlanabileceğini yazınız.',
        "Kepçenin ucundaki iki yıldızı birleştiren doğru uzatılınca Kutup Yıldızı'na ulaşılır; Kutup Yıldızı kuzey yönünde görünür.",
        3,
        "Kutup Yıldızı'nın kuzeyi gösterdiğini yazıp iki yıldızdan nasıl bulunduğunu belirtmeyen öğrenciye 1 puan verilir.")]})

o(tip="görüş değerlendirme",z="kolay",
  k="Sınıftaki tartışmada iki öğrenci şu görüşleri savundu:\nMert: \"Gece gördüğümüz yıldızlar, Güneş Sistemi'nin içindeki küçük ışık kaynaklarıdır.\"\nAyşe: \"Gece gördüğümüz yıldızların çoğu Güneş gibi, hatta ondan büyük yıldızlardır; çok uzakta oldukları için küçük görünürler.\"",
  p=[("Hangi öğrencinin görüşü doğrudur? Gerekçesiyle yazınız.",
      "Ayşe'nin görüşü doğrudur; yıldızlar Güneş gibi kendi ışığını üreten büyük gök cisimleridir ve ışık yılları uzaklıkta oldukları için nokta gibi görünürler.",3,
      "Ayşe'yi seçip gerekçe yazmayan öğrenciye 1 puan verilir."),
     ("Mert'in görüşünü düzelterek yeniden yazınız.",
      "\"Gece gördüğümüz yıldızlar Güneş Sistemi'nin dışında, Samanyolu Galaksisi'nin içinde bulunan, kendi ışığını üreten gök cisimleridir.\"",3,
      "Yıldızların Güneş Sistemi'nin dışında olduğunu yazıp Samanyolu'yla ilişkilendirmeyen öğrenciye 2 puan verilir."),
     ("Güneş Sistemi'nin içinde olup gece gökyüzünde yıldız gibi görünen bir gök cismi örneği veriniz ve onu yıldızdan ayıran özelliği yazınız.",
      "Örneğin Venüs ya da Jüpiter. Bu gezegenler kendi ışığını üretmez, Güneş ışığını yansıtır.",2,
      "Örneği doğru verip ayırt edici özelliği yazmayan öğrenciye 1 puan verilir.")])

o(tip="ürün tasarlama",z="orta",
  k="Destekleme çalışmasında öğretmen, öğrencilerden yıldız, takımyıldız, galaksi ve evren kavramlarını öğretecek bir kart eşleştirme oyunu tasarlamalarını istiyor. Oyun 7. sınıftaki bir arkadaşın kavramları karıştırmadan öğrenmesine yardım etmelidir.",
  p=[("Oyun için dört kavram kartı ve bunlarla eşleşecek dört tanım ya da örnek kartı yazınız.",
      "Yıldız - 'Kendi ışığını ve ısısını üretir; örnek: Güneş.' Takımyıldız - 'Dünya'dan bakınca bir şekil oluşturan yıldızlar; örnek: Kraliçe.' Galaksi - 'Kütle çekimiyle bir arada duran milyarlarca yıldız, gaz ve toz; örnek: Andromeda.' Evren - 'Bütün galaksileri, madde ve enerjiyi kapsayan bütün.'",4,
      "Dört eşleşmeden üçünü bilimsel olarak doğru yazan öğrenciye 3 puan, ikisini doğru yazana 2 puan verilir."),
     ("Oyuncuların en çok karıştırabileceği iki kavramı belirleyiniz ve bu karışıklığı önlemek için oyuna eklenecek bir \"ipucu kartı\" yazınız.",
      "Örneğin galaksi ile takımyıldız karıştırılabilir. İpucu kartı: 'Takımyıldızdaki yıldızlar yalnız Dünya'dan bakınca yan yana görünür; galaksideki yıldızlar ise kütle çekimiyle gerçekten bir arada durur.'",3,
      "İki kavramı doğru belirleyip ipucu kartını yazmayan ya da bilimsel olarak hatalı yazan öğrenciye 1 puan verilir."),
     ("Oyunun öğrenmeye katkısını değerlendirmek için bir yöntem öneriniz.",
      "Örneğin: Oyundan önce ve sonra arkadaşlara aynı kısa testi uygulayıp doğru yanıt sayılarını karşılaştırmak.",3,
      "'Arkadaşıma sorarım' gibi ölçme içermeyen bir yöntem yazan öğrenciye 1 puan verilir.")])

o(tip="kavram yapılandırma",z="zor",
  k="Ünite sonunda öğretmen, öğrencilerden yıldız, galaksi ve evren kavramlarını birbirine bağlayan kısa bir metin yazmalarını istedi. Metinde Dünya'nın evrendeki yeri de anlatılmalıdır.",
  p=[("Yıldız, galaksi ve evren kavramlarını birbirine bağlayan en az üç cümlelik bir metin yazınız.",
      "Örnek: Yıldızlar, Güneş gibi kendi ışığını ve ısısını üreten gök cisimleridir. Milyarlarca yıldız, gaz ve toz kütle çekimiyle bir araya gelerek galaksileri oluşturur. Samanyolu ve Andromeda bu galaksilere örnektir; evren ise sayısız galaksiyi, madde ve enerjiyi kapsayan bütündür.",5,
      "Üç kavramı doğru tanımlayıp aralarındaki içerme ilişkisini kurmayan metne 3 puan; iki kavramı doğru ilişkilendiren metne 2 puan; kavramları yalnız sıralayan metne 1 puan verilir."),
     ("Metninize Dünya'nın evrendeki yerini anlatan bir cümle ekleyiniz.",
      "Dünya, Samanyolu Galaksisi'ndeki yüz milyarlarca yıldızdan biri olan Güneş'in çevresinde dolanan bir gezegendir.",3,
      "Dünya'yı doğru yapıya yerleştirip Güneş ile ilişkisini belirtmeyen öğrenciye 2 puan verilir."),
     ("\"Işık yılı\" kavramını metne uygun bir örnekle açıklayınız.",
      "Örneğin: Andromeda yaklaşık 2,5 milyon ışık yılı uzaktadır; yani ondan çıkan ışığın bize ulaşması yaklaşık 2,5 milyon yıl sürer.",2,
      "Işık yılını tanımlayıp örnek vermeyen öğrenciye 1 puan verilir.")])
