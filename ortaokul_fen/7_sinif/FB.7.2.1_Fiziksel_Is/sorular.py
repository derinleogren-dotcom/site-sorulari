KOD="FB.7.2.1"; AD="Fiziksel anlamda yapılan işin bağlı olduğu faktörlere ilişkin bilimsel çıkarım yapabilme"
from ciz import *
import textwrap
import matplotlib.patches as mp

# ---------------------------------------------------------------- yardımcı çizimler (yalnız bu kazanım)
def _kutu(ax,x,y,t,fc="#e3f2fd",ec="#1565c0",fs=9,w=None,stil="round,pad=.35"):
    ax.text(x,y,t if w is None else textwrap.fill(t,w),ha="center",va="center",fontsize=fs,
            bbox=dict(boxstyle=stil,fc=fc,ec=ec,lw=1.2),zorder=3)
def _ok(ax,a,b,et=None,fs=9,c="#444",dy=0):
    ax.annotate("",b,a,arrowprops=dict(arrowstyle="-|>",lw=1.3,color=c),zorder=2)
    if et: ax.text((a[0]+b[0])/2,(a[1]+b[1])/2+dy,et,ha="center",va="center",fontsize=fs,style="italic",color="#333",
                   bbox=dict(fc="white",ec="none",pad=.6),zorder=4)

def tbl(baslik,satir,gen=(6.0,2.0),gw=None,fs=9):
    """Sarmalı tablo: hücre metni sütun genişliğine göre satıra bölünür, taşma olmaz."""
    W=gen[0]-.25; n=len(baslik); R=[list(map(str,baslik))]+[list(map(str,r)) for r in satir]
    if gw is None: gw=[min(max(max(len(r[j]) for r in R),5),34) for j in range(n)]
    cw=[W*g/sum(gw) for g in gw]; cpi=72/(fs*.62)
    rows=[["\n".join(textwrap.wrap(c,max(4,int((cw[j]-.12)*cpi)))) or "" for j,c in enumerate(r)] for r in R]
    lh=fs*1.22/72; rh=[max(c.count("\n")+1 for c in r)*lh+.13 for r in rows]; H=sum(rh)
    def f(ax):
        ax.set_xlim(0,W); ax.set_ylim(-H,0); ax.axis("off"); y=0
        for i,r in enumerate(rows):
            x=0
            for j,c in enumerate(r):
                ax.add_patch(Rectangle((x,y-rh[i]),cw[j],rh[i],fc="#dbe8f5" if i==0 else "white",ec="#333",lw=.9))
                ax.text(x+cw[j]/2,y-rh[i]/2,c,ha="center",va="center",fontsize=fs,weight="bold" if i==0 else "normal",linespacing=1.1)
                x+=cw[j]
            y-=rh[i]
    return (f,(W+.25,H+.25))

def agac(ifade):
    """Tanılayıcı dallanmış ağaç: 7 ifade (BFS sırası), 8 çıkış."""
    def f(ax):
        ax.set_xlim(-.2,12.4); ax.set_ylim(.2,7.8); ax.axis("off")
        X=[1.5,5.0,8.5]; ys=[[4],[6,2],[7,5,3,1]]; k=0
        for lv in range(3):
            for j,y in enumerate(ys[lv]):
                _kutu(ax,X[lv],y,ifade[k],w=14,fs=9); k+=1
                hed=[(X[lv+1]-1.05,yy) for yy in ys[lv+1][2*j:2*j+2]] if lv<2 else [(11.2,y+.42),(11.2,y-.42)]
                for n,((tx,ty),et) in enumerate(zip(hed,("D","Y"))):
                    a=(X[lv]+1.05,y); ax.annotate("",(tx,ty),a,arrowprops=dict(arrowstyle="-|>",lw=1.1,color="#555"))
                    ax.text((a[0]+tx)/2,(a[1]+ty)/2+(.2 if et=="D" else -.2),et,ha="center",va="center",fontsize=9,weight="bold",
                            color="#2e7d32" if et=="D" else "#c62828")
                    if lv==2: ax.text(tx+.45,ty,str(2*j+n+1),ha="center",va="center",fontsize=9,weight="bold",
                                      bbox=dict(boxstyle="circle,pad=.25",fc="#fff9c4",ec="#555"))
        ax.text(11.65,7.65,"Çıkış",ha="center",fontsize=9,weight="bold")
    return (f,(6.0,4.6))

def _sahne(ax,x0,y0,kuvvet=None,hareket=None,duvar=False,et=None,yazi=None,renk="#ffcc80"):
    ax.plot([x0-.2,x0+3.4],[y0,y0],c="#555",lw=2)
    for i in range(15): ax.plot([x0-.1+i*.24,x0-.25+i*.24],[y0,y0-.15],c="#888",lw=.8)
    bx=x0+1.0; cx,cy=bx+.5,y0+.4
    if duvar: ax.add_patch(Rectangle((x0+2.0,y0),.35,1.9,fc="#bcaaa4",ec="#5d4037",hatch="//"))
    ax.add_patch(Rectangle((bx,y0),1.0,.8,fc=renk,ec="#e65100",lw=1.4))
    if yazi: ax.text(cx,cy,yazi,ha="center",va="center",fontsize=9,weight="bold")
    if kuvvet:
        d,lab=kuvvet
        if d=="sag": ax.annotate("",(bx,cy),(bx-.95,cy),arrowprops=dict(arrowstyle="-|>",lw=2.2,color="#d32f2f")); ax.text(bx-.5,cy+.18,lab,color="#d32f2f",fontsize=10,weight="bold",ha="center")
        if d=="yukari": ax.annotate("",(cx,y0+1.75),(cx,y0+.8),arrowprops=dict(arrowstyle="-|>",lw=2.2,color="#d32f2f")); ax.text(cx-.12,y0+1.35,lab,color="#d32f2f",fontsize=10,weight="bold",ha="right")
    if hareket:
        d,lab=hareket
        if d=="sag": ax.annotate("",(cx+1.1,y0-.45),(cx-1.1,y0-.45),arrowprops=dict(arrowstyle="-|>",lw=1.5,ls="--",color="#1565c0")); ax.text(cx,y0-.8,lab,ha="center",color="#1565c0",fontsize=9.5)
        if d=="yukari": ax.annotate("",(bx+1.35,y0+1.6),(bx+1.35,y0+.2),arrowprops=dict(arrowstyle="-|>",lw=1.5,ls="--",color="#1565c0")); ax.text(bx+1.45,y0+.9,lab,color="#1565c0",fontsize=9.5)
        if d=="yok": ax.text(cx,y0-.6,lab,ha="center",color="#1565c0",fontsize=9.5)
    if et: ax.text(x0+1.6,y0+2.15,et,ha="center",fontsize=11,weight="bold")
def sahneler(liste,sutun=2,gen=None):
    def f(ax):
        for i,d in enumerate(liste): _sahne(ax,(i%sutun)*4.2,-(i//sutun)*3.5,**d)
        sat=(len(liste)-1)//sutun+1
        ax.set_xlim(-.4,sutun*4.2-.4); ax.set_ylim(-(sat-1)*3.5-1.1,2.5); ax.set_aspect("equal"); ax.axis("off")
    sat=(len(liste)-1)//sutun+1
    return (f,gen or (2.3*sutun+.6,2.0*sat+.4))

def merdiven():
    def f(ax):
        n=6; w=5/n*0.8; h=3/n
        xs=[0]; ys=[0]
        for i in range(n): xs+= [xs[-1],xs[-1]+w]; ys+=[ys[-1]+h,ys[-1]+h]
        ax.fill(xs+[xs[-1],0],ys+[0,0],fc="#e0e0e0",ec="#616161",lw=1.4)
        ax.plot([-0.5,xs[-1]+1.6],[0,0],c="#555",lw=2); ax.plot([xs[-1],xs[-1]+1.6],[3,3],c="#555",lw=2)
        ax.annotate("",(xs[-1],3),(0,0),arrowprops=dict(arrowstyle="<->",color="#1565c0",lw=1.3))
        ax.text(1.55,1.85,"merdiven boyunca 5 m",color="#1565c0",fontsize=9.5,rotation=37,ha="center")
        ax.annotate("",(xs[-1]+1.2,3),(xs[-1]+1.2,0),arrowprops=dict(arrowstyle="<->",color="#c62828",lw=1.3))
        ax.text(xs[-1]+1.3,1.5,"yükseklik\n3 m",color="#c62828",fontsize=9.5,va="center")
        ax.add_patch(Rectangle((-0.75,0),.55,.45,fc="#ffcc80",ec="#e65100")); ax.text(-.47,.65,"50 N",ha="center",fontsize=9,weight="bold")
        ax.add_patch(Rectangle((xs[-1]+.2,3),.55,.45,fc="#ffcc80",ec="#e65100",ls="--"))
        ax.text(-.47,-.35,"ilk konum",ha="center",fontsize=9); ax.text(xs[-1]+.47,3.6,"son konum",ha="center",fontsize=9)
        ax.set_xlim(-1,xs[-1]+2.6); ax.set_ylim(-.6,4.0); ax.set_aspect("equal"); ax.axis("off")
    return (f,(5.0,3.0))

def kareli_model(dik):
    """dik: (et, x_kare, y_kare, x0)"""
    def f(ax):
        nx,ny=18,7
        for i in range(nx+1): ax.plot([i,i],[0,ny],c="#ccc",lw=.6)
        for j in range(ny+1): ax.plot([0,nx],[j,j],c="#ccc",lw=.6)
        R=["#90caf9","#a5d6a7","#ffcc80"]
        for (et,a,b,x0),c in zip(dik,R):
            ax.add_patch(Rectangle((x0,0),a,b,fc=c,ec="#333",lw=1.4)); ax.text(x0+a/2,b+.35,et,ha="center",fontsize=11,weight="bold")
        ax.text(nx/2,-.6,"Yatay kenar: yer değiştirme (1 kare = 1 m)   Dikey kenar: kuvvet (1 kare = 10 N)",ha="center",va="top",fontsize=9)
        ax.set_xlim(-.3,nx+.3); ax.set_ylim(-1.5,ny+.3); ax.set_aspect("equal"); ax.axis("off")
    return (f,(6.0,3.0))

def kartlar(liste,gen=(6.0,2.6),sutun=2,w=26):
    def f(ax):
        n=len(liste); sat=(n-1)//sutun+1
        for i,(et,t) in enumerate(liste):
            x=(i%sutun)*5.2; y=-(i//sutun)*1.5
            ax.add_patch(mp.FancyBboxPatch((x,y-.55),4.8,1.1,boxstyle="round,pad=.05",fc="#fffde7",ec="#f9a825",lw=1.3))
            ax.text(x+.35,y,et,ha="center",va="center",fontsize=11,weight="bold",color="#e65100")
            ax.text(x+.7,y,textwrap.fill(t,w),va="center",fontsize=9)
        ax.set_xlim(-.2,sutun*5.2-.2); ax.set_ylim(-(sat-1)*1.5-.75,.75); ax.axis("off")
    return (f,gen)

def dinamometre_cetvel():
    def f(ax):
        ax.add_patch(Rectangle((-1,0),12,.3,fc="#d7ccc8",ec="#6d4c41"))
        for c in range(0,101,10):
            x=c/10; ax.plot([x,x],[-.05,-.3],c="#333",lw=1); ax.text(x,-.45,str(c),ha="center",va="top",fontsize=9)
            if c<100:
                for k in range(1,10,1): ax.plot([x+k/10,x+k/10],[-.05,-.15],c="#555",lw=.5)
        ax.plot([-0.5,10.5],[-.05,-.05],c="#333",lw=1)
        ax.text(10.7,-.45,"cm",fontsize=9,va="top")
        ax.add_patch(Rectangle((1.0-1.0,.3),1.0,.8,fc="none",ec="#e65100",ls="--",lw=1.2)); ax.text(.5,1.3,"ilk konum",ha="center",fontsize=9)
        ax.plot([1.0,1.0],[.3,-.05],c="#e65100",ls=":",lw=1)
        ax.add_patch(Rectangle((5.0,.3),1.0,.8,fc="#ffcc80",ec="#e65100",lw=1.4)); ax.text(5.5,1.3,"son konum",ha="center",fontsize=9)
        ax.plot([6.0,6.0],[.3,-.05],c="#e65100",ls=":",lw=1)
        ax.plot([6.0,6.6],[.7,.7],c="#333",lw=1.2)
        ax.add_patch(Rectangle((6.6,.45),3.2,.5,fc="#eceff1",ec="#37474f",lw=1.2))
        for k in range(11):
            x=6.8+k*.28; ax.plot([x,x],[.95,1.1],c="#333",lw=.8)
            if k%2==0: ax.text(x,1.15,str(k),ha="center",fontsize=8.5)
        ax.text(8.2,1.55,"Dinamometre (N)",ha="center",fontsize=9)
        ax.plot([6.8+6*.28]*2,[.5,.95],c="#c62828",lw=2.2)
        xs=np.linspace(6.65,6.8+6*.28,40); ax.plot(xs,.7+.12*np.sin((xs-6.65)*28),c="#607d8b",lw=1)
        ax.plot([9.8,10.4],[.7,.7],c="#333",lw=1.2); ax.text(10.45,.7,"çekme\nyönü →",fontsize=9,va="center")
        ax.set_xlim(-1.2,11.6); ax.set_ylim(-1.0,1.9); ax.set_aspect("equal"); ax.axis("off")
    return (f,(6.0,1.9))

def sim_ekranlar(ekran):
    """ekran: [(baslik, F, x, W)] — simülasyon ekranı görüntüleri"""
    def f(ax):
        for i,(b,F,x,W) in enumerate(ekran):
            x0=i*4.3
            ax.add_patch(mp.FancyBboxPatch((x0,0),3.9,3.4,boxstyle="round,pad=.06",fc="#263238",ec="#111"))
            ax.text(x0+1.95,3.05,b,ha="center",color="white",fontsize=9.5,weight="bold")
            for j,(ad,v,m,s) in enumerate((("Kuvvet",F,50,"N"),("Yer değiştirme",x,10,"m"))):
                y=2.35-j*.95; ax.text(x0+.2,y+.22,f"{ad}: {v} {s}",color="#e0f7fa",fontsize=9)
                ax.add_patch(Rectangle((x0+.2,y-.12),3.5,.14,fc="#546e7a",ec="none"))
                ax.add_patch(Rectangle((x0+.2,y-.12),3.5*v/m,.14,fc="#4dd0e1",ec="none")); ax.add_patch(Circle((x0+.2+3.5*v/m,y-.05),.12,fc="white"))
            ax.add_patch(Rectangle((x0+.6,.2),2.7,.55,fc="#fff59d",ec="#f9a825")); ax.text(x0+1.95,.47,f"İş: {W} J",ha="center",va="center",fontsize=10,weight="bold")
        ax.set_xlim(-.2,len(ekran)*4.3-.2); ax.set_ylim(-.2,3.6); ax.set_aspect("equal"); ax.axis("off")
    return (f,(6.0,1.9))

def cizgi_kirik(x,y,xl,yl,etiket=True,gen=(5.4,3.0)):
    def f(ax):
        ax.plot(x,y,"-o",c="#1565c0")
        if etiket:
            for a,b in zip(x,y): ax.text(a,b+max(y)*.04,f"{b:g}",ha="center",fontsize=9)
        ax.set_xticks(x); ax.set_ylim(0,max(y)*1.18); ax.set_xlabel(xl); ax.set_ylabel(yl); ax.grid(alpha=.3)
        ax.spines[["top","right"]].set_visible(False)
    return (f,gen)

def iki_dogru():
    def f(ax):
        x=[0,1,2,3,4]
        ax.plot(x,[0,30,60,90,120],"-o",c="#c62828",label="K kutusu"); ax.plot(x,[0,15,30,45,60],"-s",c="#1565c0",label="L kutusu")
        ax.set_xticks(x); ax.set_yticks(range(0,131,15)); ax.set_ylim(0,130); ax.set_xlabel("Yer değiştirme (m)"); ax.set_ylabel("Yapılan iş (J)")
        ax.grid(alpha=.35); ax.legend(fontsize=9); ax.spines[["top","right"]].set_visible(False)
    return (f,(5.2,3.0))

CIZ={}; GEM={}; T=[]; O=[]
_KUL=set()
def _yeni(g):
    # soru, kendinden hemen önce tanımlanan (henüz kullanılmamış) görseli alır
    if g is None:
        y=[a for a in list(CIZ)+list(GEM) if a not in _KUL]
        assert len(y)<=1, y
        g=y[0] if y else None
    if g: _KUL.add(g)
    return g
def q(tip,kalip,z,k,s,cel,coz,g=None,**e):
    d=dict(tip=tip,kalip=kalip,z=z,k=k,s=s,cel=cel,coz=coz); d.update(e)
    g=_yeni(g)
    if g: d["g"]=g
    T.append(d)
def o(tip,z,k,p,g=None):
    d=dict(tip=tip,z=z,k=k,p=p)
    g=_yeni(g)
    if g: d["g"]=g
    O.append(d)

# ================================================================ TEST
# 1
CIZ["P01"]=cizgi_kirik([0,1,2,3,4],[0,35,70,105,140],"Kolinin yer değiştirmesi (m)","Hakan'ın koliye yaptığı iş (J)")
q("veri yorumlama","grafikli","orta",
"Bir markette çalışan Hakan, ağır bir su kolisini depo zemininde hep aynı büyüklükteki kuvvetle iterek kaydırıyor. Koli her metre ilerlediğinde Hakan'ın koliye yaptığı iş hesaplanıp grafiğe işleniyor.\n\n**Grafikteki verilere göre Hakan'ın koliye uyguladığı kuvvet kaç newtondur?**",
["35","140","4","105"],
[None,"140 J, koli 4 m ilerlediğinde yapılan toplam iştir; kuvvet değildir.","4, kolinin toplam yer değiştirmesidir (m); kuvvetle karıştırılmıştır.","105 J, 3 m sonundaki iştir; kuvvet bulunurken işin yer değiştirmeye bölünmesi gerekir."],
"Grafikte koli 1 m ilerlediğinde iş 35 J, 2 m'de 70 J, 4 m'de 140 J'dür; iş her metrede 35 J artmaktadır. İş, kuvvet ile kuvvet yönündeki yer değiştirmenin çarpımı olduğundan kuvvet 140 J ÷ 4 m = 35 N bulunur. En güçlü çeldirici 140'tır; grafikteki en büyük değeri kuvvet sanan öğrenci işi kuvvetle karıştırmıştır.")

# 2
GEM["P02"]=("""Four equal square panels in one row, each with a thin grey border, each showing one everyday scene with a different person. Panel 1: a boy stands on a pavement and pushes with both hands, leaning forward with effort, against a solid brick wall of a building; the wall obviously does not move. Panel 2: a girl in a classroom has lifted a cardboard box from the floor and is raising it toward the top of a table; show the box halfway between the floor and the table top, with a short curved dashed motion arrow going from the floor up toward the table top. Panel 3: an adult man stands still at a bus stop holding a heavy suitcase by its handle, the suitcase hanging just above the ground; his feet are together and nothing suggests motion. Panel 4: a student sits at a desk reading an open book, with her chin resting on one hand. No text, letters or numbers; leave an empty band under the panels.""",["1. sahne","2. sahne","3. sahne","4. sahne"])
q("karşılaştırma","görselli","kolay",
"Fen öğretmeni, günlük yaşamdan dört sahneyi tahtaya yansıttı ve öğrencilerden kişinin fiziksel anlamda iş yaptığı sahneyi bulmalarını istedi.\n\n**Sahnelerden hangisinde kişi, tuttuğu ya da ittiği cisme fiziksel anlamda iş yapmaktadır?**",
["2. sahne","1. sahne","3. sahne","4. sahne"],
[None,"Çocuk duvara kuvvet uygulasa da duvar yer değiştirmez; yorulmak fiziksel iş yapıldığını göstermez.","Adam bavula yukarı yönde kuvvet uygular ama bavul hareketsizdir; yer değiştirme olmadığı için iş yapılmaz.","Kitap okumak zihinsel bir çabadır; ortada kuvvet yönünde yer değiştiren bir cisim yoktur."],
"Fiziksel anlamda iş için cisme kuvvet uygulanmalı ve cisim bu kuvvetin doğrultusunda yer değiştirmelidir. 2. sahnede kız kutuya yukarı yönde kuvvet uygulamakta ve kutu yerden masaya doğru yukarı yer değiştirmektedir. En güçlü çeldirici 1. sahnedir; çocuğun çok çaba harcaması günlük dilde 'iş' sayılsa da duvar kıpırdamadığı için fiziksel iş sıfırdır.")

# 3
CIZ["P03"]=tbl(["Durum","Kuvvet uygulandı mı?","Cisim yer değiştirdi mi?","Yer değiştirme kuvvetle aynı doğrultuda mı?"],
 [["K: Alışveriş arabasını iterek ilerletmek","Evet","Evet","Evet"],["L: Park hâlindeki otomobili itmeye çalışmak","Evet","Hayır","—"],
  ["M: Buzda kendi kendine kayan disk","Hayır","Evet","—"],["N: Kovayı kuyudan iple yukarı çekmek","Evet","Evet","Evet"],
  ["P: Tepsiyi elde tutup düz koridorda yürümek","Evet (yukarı)","Evet (yatay)","Hayır"]],gen=(6.0,2.4))
q("veri yorumlama","görselli","orta",
"Fen kulübü öğrencileri, okul çevresinde gözlemledikleri beş durumu bir matris tabloya kaydetti.\n\n**Matris tablodaki kayıtlara göre hangi durumlarda fiziksel anlamda iş yapılmıştır?**",
["K ve N","K, N ve P","K, M ve N","L, N ve P"],
[None,"P'de tepsiyi tutan kuvvet yukarı, yer değiştirme yataydır; doğrultular farklı olduğu için bu kuvvet iş yapmaz.","M'de disk hareket etse de ona hareket yönünde uygulanan bir kuvvet yoktur.","L'de otomobil yer değiştirmemiştir; kuvvet uygulanması tek başına yetmez."],
"Tabloda üç sütunun da 'Evet' olduğu satırlar K ve N'dir: bu durumlarda kuvvet uygulanmış ve cisim kuvvetle aynı doğrultuda yer değiştirmiştir. P'de iki koşul sağlansa da son sütun 'Hayır'dır; tepsiyi tutan yukarı yönlü kuvvet yatay harekete iş yapmaz. Bu nedenle 'K, N ve P' en güçlü çeldiricidir.")

# 4
CIZ["P04"]=tbl(["Deneme","Kuvvet (N)","Yer değiştirme (m)","Yapılan iş (J)"],[["1","10","2","20"],["2","10","4","40"],["3","20","2","40"],["4","30","3","90"]],gen=(5.0,2.0))
q("deney tasarımı","görselli","kolay",
"Selin, yapılan işin yer değiştirmeye bağlı olup olmadığını sınamak istiyor. Laboratuvar defterinde dört denemenin kayıtları bulunuyor.\n\n**Selin, tablodaki denemelerden hangi ikisini karşılaştırmalıdır?**",
["1 ve 2","1 ve 3","2 ve 3","3 ve 4"],
[None,"1 ve 3'te yer değiştirme aynıdır, kuvvet değişmiştir; bu ikili kuvvetin etkisini gösterir.","2 ve 3'te hem kuvvet hem yer değiştirme farklıdır; sonuçtaki farkın nedeni ayrılamaz.","3 ve 4'te iki değişken birlikte değişmiştir; karşılaştırma adil olmaz."],
"Bir değişkenin etkisini görmek için yalnız o değişken değiştirilmeli, ötekiler sabit tutulmalıdır. 1 ve 2. denemelerde kuvvet 10 N'da sabit, yer değiştirme 2 m'den 4 m'ye çıkmıştır; iş de 20 J'den 40 J'ye artmıştır. '1 ve 3' en güçlü çeldiricidir; orada sabit tutulan yer değiştirme, değişen ise kuvvettir.")

# 5
GEM["P05"]=("""Two equal panels side by side showing the same male weightlifter in a plain sports outfit on a competition platform, side view. Panel 1: the lifter is in the middle of lifting a barbell: the bar is at chest height, moving upward, with a short dashed curved arrow beside the bar pointing up. Panel 2: the lifter stands completely upright and still with straight arms locked above his head, holding the barbell motionless above his head; a referee in a dark suit stands at the side of the platform watching; nothing indicates motion. Same barbell, same plates in both panels. No text, letters or numbers; leave an empty band under the panels.""",["1. fotoğraf","2. fotoğraf"])
q("neden-sonuç","görselli","kolay",
"Bir halter sporcusu yarışmada halteri önce yerden başının üstüne kaldırıyor, ardından hakem işaret verene kadar haltere dokunduğu hâlde onu kıpırdatmıyor. Bir fotoğrafçı bu iki anı görüntüledi.\n\n**Sporcunun 2. fotoğraftaki anda haltere fiziksel anlamda iş yapmamasının nedeni nedir?**",
["Halter, kuvvet uygulandığı hâlde yer değiştirmemektedir.","Sporcu bu anda haltere hiç kuvvet uygulamamaktadır.","Sporcu bu anda yorgunluk hissetmemektedir.","Halterin ağırlığı bu anda sıfır olmuştur."],
[None,"Halteri havada tutabilmek için sporcu ona yukarı yönde kuvvet uygulamak zorundadır.","Yorgunluk günlük dildeki çabayla ilgilidir; fiziksel işin ölçütü değildir.","Halterin ağırlığı değişmez; tutulmasının nedeni sporcunun kuvvetidir."],
"2. fotoğrafta sporcu halteri başının üstünde hareketsiz tutmaktadır; haltere yukarı yönde kuvvet uygular ama halter yer değiştirmez. İş, kuvvet ile kuvvet yönündeki yer değiştirmeye bağlı olduğundan yer değiştirme sıfırsa iş de sıfırdır. 'Hiç kuvvet uygulamamaktadır' çeldiricisi en güçlüsüdür; kuvvet vardır, eksik olan yer değiştirmedir.")

# 6
CIZ["P06"]=sahneler([dict(kuvvet=("sag","F"),hareket=("sag","3 m"),et="K"),dict(kuvvet=("yukari","F"),hareket=("sag","3 m"),et="L"),
                     dict(kuvvet=("sag","F"),duvar=True,hareket=("yok","hareket yok"),et="M"),dict(kuvvet=("yukari","F"),hareket=("yukari","1 m"),et="N")])
q("karşılaştırma","görselli","orta",
"Fen kitabındaki bir etkinlikte dört kutu çizilmiştir. Kırmızı oklar kutulara uygulanan F kuvvetini, mavi kesikli oklar kutuların yer değiştirmesini göstermektedir.\n\n**Kitaptaki şemalara göre F kuvveti hangi kutulara fiziksel anlamda iş yapmıştır?**",
["K ve N","Yalnız K","K, L ve N","L ve M"],
[None,"N'de kuvvet yukarı, yer değiştirme de yukarıdır; doğrultular aynı olduğu için N'de de iş yapılmıştır.","L'de kuvvet yukarı, yer değiştirme yataydır; F kuvveti bu yer değiştirmeye iş yapmaz.","L'de doğrultular farklıdır, M'de ise yer değiştirme yoktur; ikisinde de iş sıfırdır."],
"K'de kuvvet ve yer değiştirme sağa doğrudur; N'de ikisi de yukarı doğrudur. Bu iki kutuda cisim kuvvetle aynı doğrultuda yer değiştirdiği için iş yapılmıştır. L'de kutu 3 m yer değiştirse de F yukarı yönlüdür; M'de ise kutu duvara dayalı olduğundan kıpırdamamıştır. En güçlü çeldirici 'K, L ve N'dir; L'de yer değiştirme olduğu için iş var sanılır.")

# 7
q("görüş değerlendirme","bağlam","kolay",
"Sınav haftasında dört arkadaş 'iş' sözcüğünün anlamını tartışıyor:\nMelis: Üç saat ders çalıştım; fiziksel anlamda çok iş yaptım.\nOnur: Dolabı itmeye çalıştım, dolap kıpırdamadı ama yorulduğum için yine de iş yaptım.\nDefne: Çantamı yerden alıp sıranın üstüne koyduğumda çantaya fiziksel anlamda iş yaptım.\nBerk: Fiziksel iş için cismin çok hızlı hareket etmesi gerekir.\n\n**Hangi öğrencinin görüşü fiziksel iş kavramıyla uyumludur?**",
["Defne","Melis","Onur","Berk"],
[None,"Ders çalışmak günlük dilde iştir; cisme kuvvet uygulanıp yer değiştirmesi söz konusu değildir.","Dolap yer değiştirmediği için yorgunluğa rağmen fiziksel iş sıfırdır.","İş, cismin hızına değil, kuvvete ve kuvvet yönündeki yer değiştirmeye bağlıdır."],
"Defne çantaya yukarı yönde kuvvet uygulamış, çanta da yukarı yer değiştirmiştir; iki koşul birlikte sağlandığı için fiziksel iş yapılmıştır. Onur'un görüşü en güçlü çeldiricidir: harcanan çaba ve yorgunluk günlük dildeki işi anlatır, fiziksel işin ölçütü ise yer değiştirmedir.")

# 8
CIZ["P07"]=merdiven()
q("hata bulma","görselli","zor",
"Kargo görevlisi Tuncay, ağırlığı 50 N olan bir paketi bir kattan üst kata merdivenle taşıdı. Bir öğrenci, Tuncay'ın paketi taşırken yukarı yönlü kuvvetiyle pakete yaptığı işi '50 N × 5 m = 250 J' diye hesapladı.\n\n**Şemadaki ölçülere göre öğrencinin hesabındaki hata nedir?**",
["Kuvvet yukarı yönlü olduğundan 5 m yerine 3 m'lik yükseklik kullanılmalıdır; iş 150 J'dür.",
 "Paketin ağırlığı yerine kütlesi kullanılmalıdır; iş 25 J'dür.",
 "Kuvvet ile yol çarpılmaz, toplanır; iş 55 J'dür.",
 "İki uzunluk toplanıp kuvvetle çarpılmalıdır; iş 400 J'dür."],
[None,"İş hesabında kuvvet newton cinsinden kullanılır; 50 N paketi yukarıda tutmak için gereken kuvvettir.","İş, kuvvet ile kuvvet yönündeki yer değiştirmenin çarpımıdır; toplama yapılmaz.","Yatay ilerleme yukarı yönlü kuvvetin doğrultusunda değildir; yalnız 3 m'lik yükseklik hesaba girer."],
"Paketi taşımak için uygulanan kuvvet yukarı yönlüdür ve büyüklüğü paketin ağırlığına (50 N) eşittir. Bu kuvvetin doğrultusundaki yer değiştirme, şemadaki 3 m'lik yüksekliktir; merdiven boyunca alınan 5 m'lik yolun bir kısmı yatay ilerlemedir. Doğru hesap 50 N × 3 m = 150 J'dür. 'İki uzunluk toplanmalı' seçeneği, yatay ilerlemenin de işe katıldığını sanan öğrenciyi yakalar.")

# 9
CIZ["P08"]=tbl(["Yük","Ağırlık (N)","Kaldırıldığı yükseklik (m)"],[["K","2000","6"],["L","1500","10"],["M","3000","4"],["N","4000","3"]],gen=(4.8,2.0))
q("veri yorumlama","görselli","orta",
"Bir inşaat alanındaki kule vinci, gün içinde dört farklı yükü sabit hızla yukarı kaldırdı. Şantiye şefi her yükün ağırlığını ve kaldırıldığı yüksekliği kaydetti.\n\n**Şefin tablosuna göre vinç hangi yüke en çok iş yapmıştır?**",
["L","N","M","K"],
[None,"N en ağır yüktür ama yalnız 3 m kaldırılmıştır; 4000 × 3 = 12 000 J'dür.","M'ye yapılan iş 3000 × 4 = 12 000 J'dür; L'ye yapılandan azdır.","K'ye yapılan iş 2000 × 6 = 12 000 J'dür."],
"Vincin yüke yaptığı iş, yükün ağırlığı ile kaldırıldığı yüksekliğin çarpımıdır. K, M ve N için iş 12 000 J, L için ise 1500 × 10 = 15 000 J'dür. En güçlü çeldirici N'dir; en ağır yüke en çok iş yapıldığını düşünen öğrenci yer değiştirmenin de işi belirlediğini gözden kaçırır.")

# 10
GEM["P09"]=("""Two equal panels side by side on a smooth indoor ice rink, side view, white ice as a flat strip. Panel 1: a young ice-hockey player in helmet and gloves leans forward and pushes a black puck along the ice with the blade of his stick; the stick blade is touching the puck; a short dashed arrow in front of the puck points to the right. Panel 2: the same puck alone, sliding to the right in the middle of the empty ice, far away from the player, who now stands upright at the far left edge of the panel with his stick lifted off the ice; a short dashed arrow in front of the puck points to the right; nothing touches the puck. No text, letters or numbers; leave an empty band under the panels.""",["1. kare","2. kare"])
q("varsayım","görselli","orta",
"Buz hokeyi antrenmanında Kaan, diski sopasıyla bir süre itiyor; sonra disk pistte tek başına ilerliyor. Antrenör, iki anı gösteren kareleri öğrencilere dağıttı.\n\n**Pistte hiç sürtünme olmasaydı, 2. karedeki disk ilerlerken diske hareket yönünde fiziksel anlamda iş yapılır mıydı?**",
["Hayır; diske hareket yönünde uygulanan bir kuvvet yoktur.","Evet; disk yer değiştirdiği için iş yapılır.",
 "Evet; Kaan'ın önceden uyguladığı kuvvet iş yapmaya devam eder.","Hayır; disk sabit hızla gittiği için yer değiştirmez."],
[None,"Yer değiştirme tek başına yetmez; hareket yönünde bir kuvvet de gerekir.","Sopa diske artık değmemektedir; kuvvet ancak temas sürerken uygulanır.","Sabit hızla giden cisim de yer değiştirir; iş yapılmamasının nedeni kuvvetin olmamasıdır."],
"2. karede sopa diskten ayrılmıştır; sürtünme de yoksa diske hareket yönünde uygulanan hiçbir kuvvet kalmaz. Disk yer değiştirse bile kuvvet olmadığı için fiziksel iş yapılmaz. 'Önceden uygulanan kuvvet iş yapmaya devam eder' çeldiricisi, kuvvetin cisimde depolanıp taşındığı yanılgısına dayanır; iş yalnız kuvvet uygulandığı süre boyunca yapılır.")

# 11
q("öncüllü çıkarım","öncüllü","kolay",
"Fen öğretmeni Gül Hanım, fiziksel anlamda iş için şu bilgileri tahtaya yazdı ve öğrencilerden doğru olanları seçmelerini istedi:\nI. İş yapılması için cisme kuvvet uygulanmalıdır.\nII. Cisim, uygulanan kuvvetin doğrultusunda yer değiştirmelidir.\nIII. Fiziksel işin birimi newtondur.\n\n**Tahtadaki bilgilerden hangileri doğrudur?**",
ONC,
["I doğrudur ama tek başına yetmez; II de doğrudur.",None,"III yanlıştır; newton kuvvetin birimidir, işin birimi joule'dür.","II doğru, III yanlıştır; I de doğrudur."],
"İş yapılması için iki koşul birlikte gerekir: cisme kuvvet uygulanması (I) ve cismin bu kuvvet doğrultusunda yer değiştirmesi (II). Fiziksel işin birimi newton değil joule'dür (J); 1 J, 1 N'luk kuvvetin cismi kendi doğrultusunda 1 m yer değiştirmesiyle yapılan iştir. 'I ve III' seçeneği, kuvvet ile işin birimlerini karıştıran öğrenciyi yakalar.",sira=True,dogru="I ve II")

# 12
CIZ["P10"]=kareli_model([("K",4,3,1),("L",2,6,7),("M",3,5,12)])
q("model-benzetme","görselli","zor",
"Kerem, fiziksel işi kareli kâğıtta dikdörtgenlerle modelledi: Dikdörtgenin yatay kenarı cismin yer değiştirmesini, dikey kenarı uygulanan kuvveti gösteriyor. Kerem'e göre dikdörtgenin alanı yapılan işi temsil ediyor.\n\n**Kerem'in modeline göre hangi iki durumda yapılan iş eşittir?**",
["K ve L","K ve M","L ve M","Üç durumda da eşittir."],
[None,"K'de 30 N × 4 m = 120 J, M'de 50 N × 3 m = 150 J'dür; eşit değildir.","L ve M'nin çevreleri eşittir ama alanları (120 J ve 150 J) farklıdır.","M'nin alanı 15 kare olduğundan 150 J'lik iş gösterir; ötekilerden fazladır."],
"Kareli kâğıtta K 4 m'ye 30 N (4 × 3 = 12 kare), L 2 m'ye 60 N (2 × 6 = 12 kare), M 3 m'ye 50 N (3 × 5 = 15 kare) gösterir. Her kare 1 m × 10 N = 10 J'lük işe karşılık gelir; K ve L'de iş 120 J, M'de 150 J'dür. 'L ve M' en güçlü çeldiricidir: iki dikdörtgenin çevresi eşittir, ama modelde işi çevre değil alan temsil eder.")

# 13
GEM["P11"]=("""Three equal panels in one row showing the same young waiter in a white shirt and dark apron in a small restaurant, side view, carrying the same round tray with three glasses. Panel 1: the waiter stands next to the counter and lifts the tray from the counter top up to his shoulder height; a short dashed arrow next to the tray points straight up. Panel 2: the waiter walks across a flat restaurant floor holding the tray steadily at shoulder height; a short dashed arrow next to the tray points horizontally to the right; the tray stays at the same height. Panel 3: the waiter climbs a staircase leading up to a terrace while holding the tray at shoulder height; a short dashed arrow next to the tray points diagonally up and to the right along the stairs. No text, letters or numbers; leave an empty band under the panels.""",["1. an","2. an","3. an"])
q("karşılaştırma","görselli","orta",
"Bir restoranda çalışan garsonun tepsiyle ilgili üç anı görüntülenmiştir. Garsonun eli tepsiye yalnız yukarı yönde kuvvet uygulamaktadır.\n\n**Garsonun tepsiyi tutan kuvveti, görüntülerdeki hangi anlarda tepsiye fiziksel anlamda iş yapmıştır?**",
["1 ve 3","Yalnız 1","1, 2 ve 3","2 ve 3"],
[None,"3. anda tepsi merdivende yükselmektedir; yukarı yönlü kuvvetin doğrultusunda yer değiştirme olduğu için iş yapılır.","2. anda tepsi yalnız yatay ilerler; yukarı yönlü kuvvet bu harekete iş yapmaz.","2. anda tepsinin yüksekliği değişmez; yukarı yönlü kuvvetin doğrultusunda yer değiştirme yoktur."],
"Tepsiyi tutan kuvvet yukarı yönlüdür; bu kuvvet ancak tepsi yukarı doğru yer değiştirdiğinde iş yapar. 1. anda tepsi tezgâhtan omuz hizasına kalkar, 3. anda merdivende yükselir; iki anda da iş yapılır. 2. anda tepsi aynı yükseklikte yatay ilerler, yukarı yönde yer değiştirme olmaz. 'Yalnız 1' çeldiricisi, merdivende yükselmenin de yukarı yönde yer değiştirme olduğunu gözden kaçırır.")

# 14
CIZ["P12"]=cizgi_kirik([0,10,20,30,40],[0,20,40,60,80],"Uygulanan kuvvet (N)","Yapılan iş (J)",gen=(5.2,3.0))
q("hipotez sınama","grafikli","orta",
"Ahmet, 'Yer değiştirme aynı kalırsa kuvvet iki katına çıktığında yapılan iş de iki katına çıkar.' hipotezini sınamak için bir kutuyu farklı kuvvetlerle hep 2 m çekti ve sonuçları grafiğe aktardı.\n\n**Ahmet'in grafiği, hipotezi için ne göstermektedir?**",
["Hipotezi destekler; kuvvet 10 N'dan 20 N'a çıkınca iş 20 J'den 40 J'ye çıkmıştır.",
 "Hipotezi desteklemez; kuvvet arttıkça yapılan iş azalmıştır.",
 "Hipotezi destekler; çünkü yer değiştirme arttıkça iş artmıştır.",
 "Hipotez sınanamaz; çünkü grafikte yer değiştirme hiç değişmemektedir."],
[None,"Grafikte kuvvet arttıkça iş de artmaktadır; azalma yoktur.","Bu deneyde yer değiştirme 2 m'de sabittir; değişen kuvvettir.","Yer değiştirmenin sabit tutulması bir eksiklik değil, kuvvetin etkisini ayırmak için gereken kontroldür."],
"Grafikte kuvvet 10 N iken iş 20 J, 20 N iken 40 J, 40 N iken 80 J'dür; kuvvet iki katına çıktığında iş de iki katına çıkmaktadır. Yer değiştirme 2 m'de sabit tutulduğu için bu değişim yalnız kuvvete bağlanabilir ve hipotez desteklenir. 'Sınanamaz' çeldiricisi, sabit tutulan değişkeni deneyin eksiği sanan öğrenciyi yakalar.")

# 15
CIZ["P13"]=kartlar([("K","Kuvvet değeri ile ölçülen yolu çarparak işi hesaplamak"),("L","Arabanın başlangıç noktasını bantla işaretlemek"),
                    ("M","Arabayı sabit hızla çekerken dinamometredeki değeri okumak"),("N","Arabanın başlangıç noktasından aldığı yolu metreyle ölçmek")])
q("süreç sıralama","görselli","kolay",
"Fen laboratuvarında Damla, oyuncak bir arabayı dinamometreyle çekerek arabaya yaptığı işi bulmak istiyor. Yapacaklarını dört karta yazdı ama kartlar karıştı.\n\n**Damla'nın kartları hangi sırayla uygulaması gerekir?**",
["L - M - N - K","M - L - N - K","L - N - M - K","L - M - K - N"],
[None,"Başlangıç noktası çekmeden önce işaretlenmelidir; aksi hâlde yol ölçülemez.","Yol, araba çekilmeden ölçülemez; önce çekme ve kuvvet okuma yapılmalıdır.","İş hesabı için yol ölçümü gereklidir; hesap en son yapılır."],
"Önce arabanın başlangıç noktası işaretlenir (L). Araba çekilirken dinamometredeki kuvvet okunur (M), ardından arabanın aldığı yol ölçülür (N). Son olarak kuvvet ile yol çarpılarak iş hesaplanır (K). 'L - M - K - N' çeldiricisi, yol ölçülmeden hesap yapılamayacağını gözden kaçırır.")

# 16
GEM["P14"]=("""Four equal panels in one row, each with a thin grey border, all showing scenes from a family's moving day in front of a small apartment building. Panel 1: two men lift a sofa from the pavement up into the back of an open moving truck; the sofa is in the air at waist height; a short dashed arrow next to the sofa points up. Panel 2: a man pushes hard with both hands against the back of the same parked truck, which stands on the road with a large stone block wedged in front of its front wheel; the truck does not move; no motion lines. Panel 3: a woman pulls a large cardboard box sliding on the pavement using a rope that is held horizontally; a short dashed arrow under the box points in the direction she is walking. Panel 4: a boy pushes a smaller box across the floor of the empty hall of the building; a short dashed arrow under the box points forward. No text, letters or numbers; leave an empty band under the panels.""",["1","2","3","4"])
q("olumsuz kök","görselli","orta",
"Taşınma gününde ailenin komşusu, yapılan işlerden dört kareyi fotoğrafladı.\n\n**Komşunun fotoğraflarından hangisinde kişinin uyguladığı kuvvet cisme fiziksel anlamda iş <u>yapmamıştır</u>?**",
["2","1","3","4"],
[None,"Kanepe yukarı yönlü kuvvetle yukarı kaldırılmaktadır; iş yapılmıştır.","Kutu, ipin çekme yönünde kaymaktadır; iş yapılmıştır.","Kutu, itme kuvvetinin yönünde ilerlemektedir; iş yapılmıştır."],
"2. fotoğrafta kamyonun tekerleğinin önünde bir taş vardır ve kamyon kıpırdamamaktadır. Adam kuvvet uygulasa da kamyon yer değiştirmediği için yaptığı fiziksel iş sıfırdır. Diğer karelerde cisimler uygulanan kuvvetin doğrultusunda yer değiştirmektedir. Çeldiricilerin çekiciliği, 'çaba gösteren her kişi iş yapar' yanılgısından gelir.")

# 17
CIZ["P15"]=iki_dogru()
q("veri yorumlama","grafikli","orta",
"Bir kargo deposunda K ve L kutuları, her biri hep aynı büyüklükte bir kuvvetle zeminde itilerek kaydırılıyor. Depo sorumlusu yapılan işleri grafikte gösterdi.\n\n**Grafiğe göre K kutusuna uygulanan kuvvet, L kutusuna uygulanan kuvvetin kaç katıdır?**",
["2","1/2","3","1"],
[None,"Oran ters kurulmuştur; aynı yer değiştirmede K'ye yapılan iş L'ninkinin iki katıdır.","3 m'deki 90 J ile 30 J karşılaştırılmış olabilir; ama aynı yer değiştirmeler karşılaştırılmalıdır.","Kutular aynı yolu aldığı için kuvvetlerin eşit olduğu sanılmıştır; işler farklıdır."],
"Grafikte 2 m yer değiştirmede K'ye 60 J, L'ye 30 J iş yapılmıştır. Yer değiştirme aynıyken iş kuvvetle doğru orantılı olduğundan K'ye uygulanan kuvvet 30 N, L'ye uygulanan 15 N'dur; oran 2'dir. '1/2' çeldiricisi, oranı ters kuran öğrenciyi yakalar.")

# 18
CIZ["P16"]=tbl(["No","İfade","Nehir'in cevabı"],
 [["1","Duvarı iten çocuk duvara fiziksel iş yapmaz.","D"],["2","Kutuyu 10 N'luk kuvvetle kuvvet yönünde 3 m iten kişi 30 J iş yapar.","D"],
  ["3","Çantayı omzunda taşıyıp düz yolda yürüyen öğrenci, çantayı tutan kuvvetiyle çantaya iş yapar.","D"],
  ["4","1 J, 1 N'luk kuvvetin cismi kendi doğrultusunda 1 m yer değiştirmesiyle yapılan iştir.","Y"],
  ["5","Kuvvet aynı kalırken yer değiştirme artarsa yapılan iş artar.","D"]],gen=(6.0,2.4))
q("D-Y değerlendirme","görselli","zor",
"Nehir, fiziksel iş konusundaki beş ifadeyi doğru (D) ya da yanlış (Y) olarak değerlendirdi ve cevaplarını tabloya yazdı.\n\n**Nehir'in tablosunda hangi ifadeler yanlış değerlendirilmiştir?**",
["3 ve 4","Yalnız 3","1 ve 3","4 ve 5"],
[None,"4. ifade joule'ün doğru tanımıdır; Nehir'in Y demesi de hatalıdır.","1. ifade doğrudur; duvar yer değiştirmediği için iş yapılmaz.","5. ifade doğrudur; kuvvet sabitken iş yer değiştirmeyle artar."],
"3. ifade yanlıştır: çantayı tutan kuvvet yukarı yönlü, yürüyüş yataydır; bu kuvvet çantaya iş yapmaz, Nehir'in D demesi hatalıdır. 4. ifade joule'ün doğru tanımıdır; Nehir'in Y demesi de hatalıdır. Diğer ifadeler doğrudur ve D işaretlenmiştir. 'Yalnız 3' en güçlü çeldiricidir; birim tanımını yanlış işaretleyen 4. satır gözden kaçmıştır.")

# 19
q("varsayım","bağlam","zor",
"Bir depo görevlisi, bir yük arabasını 20 N'luk kuvvetle kuvvet yönünde 6 m iterek arabaya 120 J iş yapıyor. Ertesi gün aynı arabaya daha fazla yük konuyor ve görevli arabayı 40 N'luk kuvvetle itiyor.\n\n**Görevli ikinci gün de arabaya yine 120 J iş yapmış olsaydı araba kaç metre yer değiştirirdi?**",
["3","12","6","2"],
[None,"Kuvvet artınca yolun da arttığı düşünülmüştür; iş aynı kaldığında kuvvet iki katına çıkarsa yol yarıya iner.","Yer değiştirmenin değişmeyeceği varsayılmıştır; bu durumda iş 240 J olurdu.","Kuvvetler arasındaki farka göre hesap yapılmıştır; doğru hesap 120 ÷ 40'tır."],
"İş, kuvvet ile kuvvet yönündeki yer değiştirmenin çarpımıdır: 120 J = 40 N × yer değiştirme. Buradan yer değiştirme 3 m bulunur. Kuvvet iki katına çıkıp iş aynı kaldığına göre yol yarıya inmiştir. '12 m' çeldiricisi, kuvvet artınca yolun da artacağını düşünen öğrenciyi yakalar.")

# 20
CIZ["P17"]=dinamometre_cetvel()
q("deney yorumlama","görselli","orta",
"Laboratuvarda Elif, tahta bir takozu dinamometreyle masa üzerinde sabit hızla çekti. Çekme boyunca dinamometre hep aynı değeri gösterdi; takozun ilk ve son konumu cetvel üzerinde belirlendi.\n\n**Dinamometre ve cetvele göre Elif'in takoza yaptığı iş kaç joule'dür?**",
["3","300","30","0,6"],
[None,"Yer değiştirme santimetre (50 cm) olarak kullanılmıştır; iş hesabında metre (0,5 m) kullanılır.","Kuvvet 6 N alınmış ama yer değiştirme 5 m sanılmıştır; cetvel 50 cm'lik ilerleme gösterir.","Son konum (60 cm) ile ilk konum (10 cm) karıştırılmış ve yol 10 cm alınmıştır."],
"Dinamometrenin göstergesi 6 N'dadır. Takozun ön yüzü cetvelde 10 cm'den 60 cm'ye gelmiştir; yer değiştirme 50 cm = 0,5 m'dir. İş = 6 N × 0,5 m = 3 J bulunur. '300' çeldiricisi en güçlüsüdür; birim dönüştürmeyi atlayan öğrenci 6 × 50 işlemini yapar.")

# 21
GEM["P18"]=("""Single scene on a quiet village road, side view: a teenage girl in casual clothes pushes with both hands and great effort against the back of a small old car; she leans forward, her feet slipping slightly. A large grey rock lies on the road directly in front of the car's front wheel and touches the tyre, blocking it. The car's wheels are not turning; there are no motion lines anywhere. Three other students stand at the roadside watching. No text, letters or numbers.""",[])
q("görüş değerlendirme","görselli","orta",
"Bir köy yolunda Sena'nın arabayı ittiği an fotoğraflanmış. Fotoğrafı inceleyen öğrenciler şu yorumları yaptı:\nTolga: Sena çok yorulduğu için arabaya iş yapmıştır.\nHira: Sena arabaya kuvvet uygulamıştır ama arabaya yaptığı fiziksel iş sıfırdır.\nYasin: Sena arabaya hiç kuvvet uygulamadığı için iş yapılmamıştır.\nAlya: Taş kaldırılıp araba itme yönünde ilerlese bile Sena arabaya iş yapmış olmaz.\n\n**Fotoğraftaki durumla ilgili hangi öğrencinin yorumu doğrudur?**",
["Hira","Tolga","Yasin","Alya"],
[None,"Yorgunluk günlük dildeki çabayı anlatır; araba yer değiştirmediği için fiziksel iş yoktur.","Sena'nın arabayı ittiği, eğilmiş duruşundan bellidir; kuvvet vardır ama yer değiştirme yoktur.","Taş kaldırılıp araba kuvvet yönünde ilerlerse Sena arabaya iş yapmış olur."],
"Fotoğrafta tekerleğin önündeki taş arabayı durdurmaktadır; tekerlekler dönmez, hareket çizgisi yoktur. Sena kuvvet uygulamakta ama araba yer değiştirmemektedir; bu yüzden fiziksel iş sıfırdır. Tolga'nın yorumu en güçlü çeldiricidir; çaba ve yorgunluk fiziksel işin ölçütü değildir.")

# 22
CIZ["P19"]=tbl(["Görev","Kuvvet (N)","Kuvvet yönünde yer değiştirme (m)"],[["1","20","2"],["2","15","4"],["3","25","2"],["4","30","3"]],gen=(5.0,2.0))
q("karar-tercih","görselli","zor",
"Bir fabrikadaki depo robotunun pili, şarj edildikten sonra tam 100 J'lük iş yapmaya yetecek enerji veriyor. Mühendis Sibel, robotun yapacağı görevleri tabloya yazdı ve robota iki görev verecek.\n\n**Robotun pilinin iki görevin sonunda tam olarak bitmesi için Sibel hangi görevleri seçmelidir?**",
["1 ve 2","1 ve 3","2 ve 3","3 ve 4"],
[None,"1 ve 3. görevlerde 40 J + 50 J = 90 J iş yapılır; pilde 10 J'lük enerji kalır.","2 ve 3. görevlerde 60 J + 50 J = 110 J iş gerekir; pil yetmez.","3 ve 4. görevlerde 50 J + 90 J = 140 J iş gerekir; pil yetmez."],
"Her görev için iş, kuvvet ile yer değiştirmenin çarpımıdır: 1. görev 40 J, 2. görev 60 J, 3. görev 50 J, 4. görev 90 J. Toplamı tam 100 J eden ikili yalnız 1 ve 2'dir. '1 ve 3' en güçlü çeldiricidir; pilin yetmesi yeterli sanılmış, tam bitme koşulu gözden kaçmıştır.")

# 23
q("olumsuz kök","uzun şıklı","kolay",
"Kariyer gününde farklı meslek sahipleri, iş günlerinden birer anı öğrencilere anlattı.\n\n**Hangi meslek sahibinin anlattığı anda fiziksel anlamda iş <u>yapılmamıştır</u>?**",
["Mimar, masasında saatlerce yeni bir binanın planı üzerine düşündü.",
 "Kargocu, koliyi yerden kaldırıp aracın kasasına yerleştirdi.",
 "Bahçıvan, el arabasını iterek toprağı bahçenin öbür ucuna taşıdı.",
 "Marangoz, rendeyi tahtanın üzerinde ileri doğru sürdü."],
[None,"Koli, yukarı yönlü kuvvetle yukarı yer değiştirmiştir; iş yapılmıştır.","El arabası itme kuvvetinin yönünde yer değiştirmiştir; iş yapılmıştır.","Rende, uygulanan kuvvetin yönünde ilerlemiştir; iş yapılmıştır."],
"Mimarın düşünmesi zihinsel bir çabadır; herhangi bir cisme kuvvet uygulanıp cismin bu kuvvet doğrultusunda yer değiştirmesi söz konusu değildir. Diğer üç anda koli, el arabası ve rende uygulanan kuvvetin doğrultusunda yer değiştirmiştir. Günlük dilde mimarın da 'çok iş yaptığı' söylenir; bu, günlük dildeki iş ile fiziksel iş arasındaki farktır.")

# 24
GEM["P20"]=("""Three equal panels in one row inside a school library, front view, showing the same boy and the same bookcase in each panel. The bookcase has three clearly separated shelves: a low shelf at the boy's knee height, a middle shelf at his waist height, and a high shelf just above his head. In each panel the boy, standing on the floor, holds the same stack of four identical hardcover books with both hands and places it on a different shelf: Panel 1: on the middle shelf; Panel 2: on the high shelf (arms stretched up); Panel 3: on the low shelf (bending his knees). In every panel an identical empty book cart stands on the floor next to him, showing that the books were taken from the floor-level cart. No text, letters or numbers; leave an empty band under the panels.""",["1","2","3"])
q("karşılaştırma","görselli","kolay",
"Kütüphane kolunda görevli Emre, yerdeki kitap arabasından aldığı özdeş kitap destelerini farklı raflara yerleştiriyor. Her seferinde desteyi sabit hızla yukarı kaldırıyor.\n\n**Fotoğraflara göre Emre'nin kitap destesine en çok iş yaptığı an hangisidir?**",
["2","1","3","Üçünde de eşittir"],
[None,"Orta raf, en üst raftan alçaktadır; deste daha az yükseltilmiştir.","Alt raf en alçak raftır; deste en az bu durumda yükseltilir.","Desteler özdeş olsa da kaldırıldıkları yükseklikler farklıdır; yapılan işler de farklıdır."],
"Desteyi kaldırmak için gereken kuvvet, destenin ağırlığına eşittir ve üç durumda aynıdır. İş, bu kuvvetin doğrultusundaki yer değiştirmeye, yani yükseltilme miktarına bağlıdır. Fotoğraflarda en yüksek raf 2. fotoğraftaki raftır; en çok iş bu durumda yapılır. 'Üçünde de eşittir' çeldiricisi, yalnız aynı kitapların kullanıldığına bakıp yüksekliği gözden kaçıran öğrenciyi yakalar.")

# 25
GEM["P21"]=("""Three equal panels in one row on a grass football pitch, side view, showing the same boy in a plain football kit and the same white ball. Panel 1: the boy's right foot is in contact with the ball and pushes it forward at the moment of the kick; the ball is squashed slightly against the foot. Panel 2: the ball flies through the air in an arc to the right, clearly separated from the boy, who stands behind with his kicking leg lowered; a dashed curved line shows the ball's path. Panel 3: the ball rolls along the grass far to the right near the goal; the boy is far behind and not touching it. No text, letters or numbers; leave an empty band under the panels.""",["1. kare","2. kare","3. kare"])
q("neden-sonuç","görselli","kolay",
"Beden eğitimi dersinde Arda'nın şutu ardışık üç karede görüntülendi.\n\n**Karelere göre Arda'nın ayağı topa hangi karede fiziksel anlamda iş yapmaktadır?**",
["Yalnız 1. karede","Yalnız 2. karede","1. ve 2. karelerde","Üç karede de"],
[None,"2. karede ayak toptan ayrılmıştır; topa kuvvet uygulanmadığı için ayak iş yapmaz.","Top havada ilerlerken ayakla teması yoktur; ayağın kuvveti yalnız 1. karede vardır.","3. karede top yuvarlanırken Arda ona dokunmamaktadır."],
"Ayağın topa kuvvet uygulayabilmesi için topa değmesi gerekir. 1. karede ayak topa değip onu ileri iterken top bu kuvvetin yönünde yer değiştirir; iş yapılır. 2. ve 3. karelerde top ilerlese de ayak topa değmez; kuvvet olmadığı için ayak iş yapmaz. '1. ve 2. karelerde' çeldiricisi, kuvvetin vuruştan sonra da topla birlikte gittiğini sanan öğrenciyi yakalar.")

# 26
GEM["P22"]=("""Single scene on a school sports field, side view: a tug-of-war between two teams of four students each, all wearing similar plain sports clothes. The thick rope is stretched tight and perfectly horizontal; a red ribbon tied at the middle of the rope is exactly above a white line painted on the ground. Both teams lean back with equal effort, feet firmly planted; nobody is stepping or sliding. A teacher stands beside the white line watching. No text, letters or numbers.""",[])
q("görüş değerlendirme","görselli","orta",
"Okulun spor şenliğindeki halat çekme yarışından bir fotoğraf, fen dersinde tartışmaya açıldı. Fotoğraf çekildiği sırada ip birkaç saniyedir aynı konumdaydı.\nCem: İki takım da çok güç harcadığı için ipe çok iş yapmıştır.\nZeynep: Fotoğraftaki anda takımlar ipe kuvvet uyguluyor ama ip yer değiştirmediği için ipe yapılan iş sıfırdır.\nBaran: Kuvvetler eşit olduğu için takımlar ipe hiç kuvvet uygulamamaktadır.\nNil: İp gergin olduğu için ipe iş yapılmaktadır.\n\n**Fotoğraftaki ana göre hangi öğrencinin görüşü bilimsel olarak doğrudur?**",
["Zeynep","Cem","Baran","Nil"],
[None,"Harcanan çaba günlük dildeki işi gösterir; ip yer değiştirmedikçe fiziksel iş yoktur.","İki takım da ipi kendine doğru çekmektedir; kuvvetler vardır ama birbirini dengeler.","İpin gergin olması kuvvet uygulandığını gösterir; iş için yer değiştirme de gerekir."],
"Fotoğrafta ipin ortasındaki kurdele yerdeki beyaz çizginin tam üstündedir; takımların ayakları sabittir. İp kuvvetlerin etkisinde olduğu hâlde yer değiştirmediği için ipe yapılan fiziksel iş sıfırdır. Cem'in görüşü en güçlü çeldiricidir; büyük çaba günlük dilde iş sayılır, fiziksel işin koşulu ise kuvvet doğrultusunda yer değiştirmedir.")

# 27
GEM["P23"]=("""Single top-down view of materials laid out neatly on a white laboratory table: a toy truck with an open cargo bed; a spring scale (force meter) with a hook; a rolled measuring tape; five identical small metal weights; a roll of coloured masking tape; and a digital stopwatch. Each object is separate with space around it. No people, no hands. No text, letters or numbers readable anywhere.""",[])
q("deney tasarımı","görselli","kolay",
"Ceyda, oyuncak kamyona yaptığı işi hesaplayacağı bir deney için masaya bazı malzemeler hazırladı.\n\n**Masadaki malzemelerden hangisi, Ceyda'nın kamyona yaptığı işi hesaplaması için gerekli <u>değildir</u>?**",
["Kronometre","Dinamometre","Şerit metre","Bant"],
[None,"Kamyona uygulanan kuvvet dinamometreyle ölçülür; iş hesabı için gereklidir.","Kamyonun yer değiştirmesi şerit metreyle ölçülür; iş hesabı için gereklidir.","Bant, başlangıç ve bitiş noktalarını işaretlemeye yarar; yol ölçümü için gereklidir."],
"İş, kuvvet ile kuvvet doğrultusundaki yer değiştirmenin çarpımıdır. Kuvvet dinamometreyle, yer değiştirme şerit metreyle ölçülür; bant başlangıç ve bitiş noktalarını belirler. Süre ise iş hesabına girmez; kronometre bu deney için gereksizdir. Ağırlıklar kuvveti değiştirmek için kullanılabilir. Dinamometre seçeneği, kuvvetin iş için gerekli olduğunu unutan öğrenciyi yakalar.")

# 28
GEM["P24"]=("""Three equal panels side by side, each showing the same long wooden lab table from the side. On each table there is a start line (a strip of tape) on the left and a finish line (a strip of tape) on the right at exactly the same positions in all panels. In each panel a student's hand pulls a stack of identical wooden blocks from the start line toward the finish line with a spring scale (force meter) held horizontally. Panel 1: a stack of one block. Panel 2: a stack of two blocks. Panel 3: a stack of three blocks. The blocks in every panel are shown just reaching the finish line. No text, letters or numbers; leave an empty band under the panels.""",["1. düzenek","2. düzenek","3. düzenek"])
q("deney tasarımı","görselli","orta",
"Fen kulübünden Mete, özdeş tahta takozları üst üste koyarak her düzenekte takozları dinamometreyle sabit hızla çekiyor. Takoz sayısı arttıkça dinamometrenin gösterdiği değer de artıyor.\n\n**Mete'nin düzenekleriyle hangi değişkenin yapılan işe etkisi incelenmektedir?**",
["Uygulanan kuvvetin","Yer değiştirmenin","Çekme süresinin","Masa yüzeyinin cinsinin"],
[None,"Başlangıç ve bitiş çizgileri üç düzenekte aynı yerdedir; yer değiştirme sabit tutulmuştur.","Süre ölçülmemektedir ve iş süreye bağlı değildir.","Üç düzenekte de aynı masa kullanılmıştır; yüzey sabit tutulan değişkendir."],
"Düzeneklerde başlangıç ve bitiş çizgileri aynı konumdadır; yani yer değiştirme sabittir. Takoz sayısı arttıkça onları çekmek için gereken kuvvet artmaktadır; değiştirilen değişken uygulanan kuvvettir. 'Yer değiştirmenin' çeldiricisi, takozların hepsinin hareket ettiğini görüp sabit tutulan mesafeyi gözden kaçıran öğrenciyi yakalar.")

# 29
GEM["P25"]=("""Three equal panels in one row at a building construction site, side view, showing the same construction worker in a hard hat carrying a stack of red bricks in a wooden hod on his right shoulder, holding it with one hand. Panel 1: the worker climbs a vertical ladder leaning against a scaffold, halfway up; a short dashed arrow beside him points up. Panel 2: the worker walks along the flat wooden platform of the scaffold at the top; a short dashed arrow beside him points horizontally to the right. Panel 3: the worker stands still on the same platform talking to a foreman who points at a drawing; no motion lines. The bricks stay on the shoulder in all panels. No text, letters or numbers; leave an empty band under the panels.""",["1. kare","2. kare","3. kare"])
q("öncüllü çıkarım","öncüllü","zor",
"Bir inşaat işçisi, omzundaki tuğlaları iskeleye taşıyor. İşçinin tuğlaları tutan kuvveti yukarı yönlüdür. Bir öğrenci üç kareyi inceleyip şu çıkarımları yaptı:\nI. 1. karede tuğlaları tutan kuvvet tuğlalara iş yapar.\nII. 2. karede işçi yürüdüğü için tuğlaları tutan kuvvet tuğlalara iş yapar.\nIII. 3. karede tuğlaları tutan kuvvetin yaptığı iş sıfırdır.\n\n**Karelere göre öğrencinin çıkarımlarından hangileri doğrudur?**",
ONC,
["III de doğrudur; 3. karede tuğlalar hiç yer değiştirmez.","II yanlıştır; 2. karede yer değiştirme yatay, tutan kuvvet yukarı yönlüdür.",None,"II yanlış, I ise doğrudur; 1. karede tuğlalar yukarı yer değiştirir."],
"1. karede işçi merdivenden çıkarken tuğlalar yukarı yönlü kuvvetin doğrultusunda yükselir; I doğrudur. 2. karede tuğlalar yalnız yatay ilerler, yukarı yönlü kuvvetin doğrultusunda yer değiştirme yoktur; II yanlıştır. 3. karede tuğlalar hareketsizdir; iş sıfırdır, III doğrudur. 'I ve II' çeldiricisi, işçinin yürüyerek yorulmasını tuğlalara yapılan iş sanan öğrenciyi yakalar.",sira=True,dogru="I ve III")

# 30
GEM["P26"]=("""Two equal panels side by side in a school music room, side view, showing the same upright piano standing on small wheels on a smooth floor. Panel 1: two students stand on the LEFT side of the piano and both push it to the right with both hands; the piano rolls to the right; a short dashed arrow under the piano points right. Panel 2: one student stands on the LEFT side pushing the piano to the right and the other student stands on the RIGHT side pushing it to the left; both lean forward with similar effort; the piano does not move; no motion lines. No text, letters or numbers; leave an empty band under the panels.""",["1. durum","2. durum"])
q("neden-sonuç","görselli","kolay",
"Müzik sınıfındaki tekerlekli piyano için iki öğrencinin iki farklı anı görüntülendi.\n\n**2. durumda öğrencilerin piyanoya fiziksel anlamda iş yapmamasının nedeni nedir?**",
["Öğrencilerin kuvvetleri birbirini dengelediği için piyano yer değiştirmemiştir.",
 "Öğrenciler bu durumda piyanoya hiç kuvvet uygulamamıştır.",
 "Piyanoya iki kişi kuvvet uyguladığı için iş ikiye bölünmüştür.",
 "Piyano tekerlekli olduğu için onu itmek kuvvet gerektirmez."],
[None,"İki öğrenci de eğilip itmektedir; kuvvet vardır ama birbirini dengeler.","1. durumda da iki kişi itmiştir ve iş yapılmıştır; sorun kişi sayısı değil yer değiştirmenin olmamasıdır.","Tekerlek sürtünmeyi azaltır ama piyanoyu hareket ettirmek için yine kuvvet gerekir."],
"2. durumda öğrenciler piyanoyu zıt yönlerden, benzer büyüklükte kuvvetlerle itmektedir; kuvvetler dengelendiği için piyano kıpırdamaz. Yer değiştirme olmadığından öğrenciler piyanoya fiziksel iş yapmaz. 'Hiç kuvvet uygulamamıştır' çeldiricisi, dengelenmiş kuvvetleri kuvvetin olmaması sanan öğrenciyi yakalar.")

# 31
q("görüş değerlendirme","uzun şıklı","kolay",
"Fen dersinde öğretmen, '1 joule ne demektir?' diye sordu ve dört öğrenci farklı cevaplar verdi.\n\n**Öğrencilerden hangisinin cevabı joule biriminin anlamını doğru açıklamaktadır?**",
["Ezgi: 1 N'luk kuvvet bir cismi kendi doğrultusunda 1 m yer değiştirdiğinde yapılan iştir.",
 "Kutay: 1 N'luk kuvvetin bir cisme 1 saniye boyunca uygulanmasıyla yapılan iştir.",
 "Lale: Kütlesi 1 kg olan bir cismi 1 m yatay taşırken yapılan iştir.",
 "Oğuz: Bir cisme 1 m uzaklıktan 1 N'luk kuvvet uygulanmasıdır."],
[None,"İş süreye değil, kuvvet doğrultusundaki yer değiştirmeye bağlıdır.","Yatay taşırken tutan kuvvet yukarı yönlüdür; ayrıca kuvvet newtonla, kütle kilogramla ölçülür.","Uzaktan kuvvet uygulanması yer değiştirmeyi içermez; iş için cismin kuvvet doğrultusunda yer değiştirmesi gerekir."],
"İş, kuvvet ile kuvvet doğrultusundaki yer değiştirmenin çarpımıdır; birimi newton × metre, yani joule'dür. Bu nedenle 1 J, 1 N'luk kuvvetin cismi kendi doğrultusunda 1 m yer değiştirmesiyle yapılan iştir. Kutay'ın cevabı en güçlü çeldiricidir; süre iş hesabına girmez.")

# 32
def karar_akis():
    def f(ax):
        ax.set_xlim(-.3,10.6); ax.set_ylim(-.3,6.3); ax.axis("off")
        S=[(2.6,5.5,"Cisme kuvvet uygulanıyor mu?"),(2.6,3.6,"Cisim yer değiştiriyor mu?"),(2.6,1.7,"Yer değiştirme kuvvetin\ndoğrultusunda mı?")]
        for x,y,t in S: _kutu(ax,x,y,t,fc="#fff9c4",ec="#f9a825",fs=9,stil="round4,pad=.4")
        C=[(8.6,5.5,"1. çıkış: İş yapılmaz"),(8.6,3.6,"2. çıkış: İş yapılmaz"),(8.6,1.7,"3. çıkış: İş yapılmaz"),(2.6,0.1,"4. çıkış: İş yapılır")]
        for i,(x,y,t) in enumerate(C): _kutu(ax,x,y,t,fc="#ffebee" if i<3 else "#e8f5e9",ec="#c62828" if i<3 else "#2e7d32",fs=9)
        for i in range(3):
            _ok(ax,(4.9,S[i][1]),(6.9,S[i][1]),"Hayır",dy=.25)
        _ok(ax,(2.6,5.05),(2.6,4.05),"Evet"); _ok(ax,(2.6,3.15),(2.6,2.25),"Evet"); _ok(ax,(2.6,1.15),(2.6,.45),"Evet")
    return (f,(6.0,3.4))
CIZ["P27"]=karar_akis()
q("sınıflandırma","görselli","orta",
"Duru, okul servisinde koltuğunda otururken çantasını kucağında tutuyor; servis düz bir yolda ilerliyor. Duru, çantayı tutan kuvvetinin çantaya iş yapıp yapmadığını öğretmeninin hazırladığı karar şemasıyla belirlemek istiyor.\n\n**Duru karar şemasını doğru kullanırsa hangi çıkışa ulaşır?**",
["3","2","4","1"],
[None,"Çanta servisle birlikte yolda ilerlediği için yer değiştirmektedir.","Çanta yatay ilerlemektedir; Duru'nun yukarı yönlü kuvvetiyle aynı doğrultuda değildir.","Duru çantayı düşmesin diye yukarı yönde tutmaktadır; kuvvet vardır."],
"Duru çantaya yukarı yönde kuvvet uygular (ilk soru: Evet). Çanta servisle birlikte yolda ilerlediği için yer değiştirir (ikinci soru: Evet). Ancak bu yer değiştirme yataydır, kuvvet ise yukarı yönlüdür (üçüncü soru: Hayır); şema 3. çıkışa götürür. En güçlü çeldirici 2'dir; Duru oturduğu için çantanın yer değiştirmediğini sanan öğrenci servisin hareketini gözden kaçırır.")

# 33
CIZ["P28"]=agac(["İşin birimi joule'dür.","Duvarı iten çocuk duvara iş yapar.","Hızlı kaldırılan kutuya daha çok iş yapılır.",
                 "Yorulan kişi her zaman iş yapmıştır.","Kuvvet ve yer değiştirme aynıyken iş de aynıdır.",
                 "Garson tepsiyi yatay taşırken tepsiye iş yapar.","Kitabı yerden rafa koyan öğrenci kitaba iş yapar."])
q("dallanmış ağaç","görselli","zor",
"Fen öğretmeni bir tanılayıcı dallanmış ağaç hazırladı. Öğrenci ilk ifadeden başlıyor; ifadeyi doğru bulursa D, yanlış bulursa Y okunu izleyerek bir çıkışa ulaşıyor.\n\n**Bütün ifadeleri doğru değerlendiren bir öğrenci ağaçta hangi çıkışa ulaşır?**",
["3","4","2","7"],
[None,"'Kuvvet ve yer değiştirme aynıyken iş de aynıdır.' ifadesine Y diyen öğrenci 4'e ulaşır; ifade doğrudur.","Duvarı iten çocuğun iş yaptığını düşünen öğrenci ikinci ifadeye D der ve 1 ya da 2'ye gider.","İşin biriminin joule olmadığını düşünen öğrenci ilk ifadede Y yoluna sapar."],
"İlk ifade doğrudur (işin birimi joule); D okuyla 'Duvarı iten çocuk duvara iş yapar.' ifadesine gidilir. Duvar yer değiştirmediği için bu ifade yanlıştır; Y okuyla 'Kuvvet ve yer değiştirme aynıyken iş de aynıdır.' ifadesine ulaşılır. Bu ifade doğru olduğundan D okuyla 3. çıkışa varılır. 2. çıkış en güçlü çeldiricidir; çabayı fiziksel işle karıştıran öğrenci duvar ifadesine D der.")

# 34
CIZ["P29"]=cizgi_kirik([0,15,30,45],[0,45,90,135],"El arabasına uygulanan kuvvet (N)","Yapılan iş (J)",gen=(5.2,3.0))
q("varsayım","grafikli","zor",
"Bahçede çalışan Umut, el arabasını farklı kuvvetlerle iterek her seferinde aynı uzaklığa götürdü ve yaptığı işleri grafiğe aktardı.\n\n**Umut aynı deneyi her seferinde iki kat uzaklığa giderek yapsaydı, 30 N'luk kuvvetle yaptığı iş kaç joule olurdu?**",
["180","90","45","360"],
[None,"90 J, grafikteki ilk uzaklık için 30 N'luk kuvvetle yapılan iştir; uzaklık iki katına çıkınca iş de iki katına çıkar.","45 J, 15 N'luk kuvvetle yapılan iştir; kuvvet ile işin eşleştirmesi karışmıştır.","Hem kuvvetin hem uzaklığın iki katına çıktığı düşünülmüştür; kuvvet 30 N'da kalır."],
"Grafikte 30 N'luk kuvvetle yapılan iş 90 J'dür; buna göre el arabası her seferinde 90 ÷ 30 = 3 m ilerlemiştir. Uzaklık iki katına (6 m) çıkarsa iş 30 N × 6 m = 180 J olur. '90' çeldiricisi, grafikteki değeri doğrudan okuyup varsayımdaki değişikliği hesaba katmayan öğrenciyi yakalar.")

# 35
CIZ["P30"]=tbl(["Kutu","Ağırlık (N)","Kaldırıldığı yükseklik (m)","Yapılan iş (J)"],[["K","40","3","120"],["L","60","1","60"],["M","80","2","160"]],gen=(5.4,1.8))
q("hipotez sınama","görselli","zor",
"Eda, 'Daha ağır bir kutuyu kaldırırken her zaman daha çok iş yapılır.' hipotezini ileri sürdü. Arkadaşları üç kutuyla yaptıkları ölçümleri tabloya yazdı.\n\n**Tablodaki hangi iki kutunun ölçümleri Eda'nın hipotezini çürütür?**",
["K ve L","K ve M","L ve M","Hiçbir ikili çürütmez."],
[None,"M, K'den ağırdır ve M'ye daha çok iş yapılmıştır; bu ikili hipotezle çelişmez.","M, L'den ağırdır ve M'ye daha çok iş yapılmıştır; bu ikili hipotezle çelişmez.","L, K'den ağır olduğu hâlde L'ye daha az iş yapılmıştır; bu ikili hipotezi çürütür."],
"Bir hipotezi çürütmek için onunla çelişen tek bir örnek yeterlidir. L (60 N), K'den (40 N) daha ağırdır ama L'ye 60 J, K'ye 120 J iş yapılmıştır; çünkü K 3 m, L yalnız 1 m kaldırılmıştır. Diğer ikililerde ağır olana daha çok iş yapıldığı için hipotezle çelişki yoktur. 'Hiçbir ikili çürütmez' çeldiricisi, işin yüksekliğe de bağlı olduğunu gözden kaçırır.")

# 36
CIZ["P31"]=tbl(["Satır","Durum","Ceren'in kararı"],[["1","Kitabı yerden alıp rafa koymak","İş var"],["2","Sırt çantasıyla düz koridorda yürümek (çantayı tutan kuvvet)","İş yok"],
 ["3","Ağır kapıyı itip açmak","İş yok"],["4","Kar topunu iterek yuvarlamak","İş var"],["5","Tavandaki lambayı tutan kablo","İş yok"]],gen=(6.0,2.3))
q("hata bulma","görselli","kolay",
"Ceren, beş durumda fiziksel iş yapılıp yapılmadığına karar verip tablosuna yazdı. Öğretmeni, tablodaki kararlardan yalnız birinin hatalı olduğunu söyledi.\n\n**Ceren'in tablosunda hangi satırdaki karar hatalıdır?**",
["3","2","4","5"],
[None,"Çantayı tutan kuvvet yukarı, yürüyüş yataydır; 'İş yok' kararı doğrudur.","Kar topu itme kuvvetinin yönünde ilerlemektedir; 'İş var' kararı doğrudur.","Lamba hareketsizdir; kablonun kuvveti yer değiştirme oluşturmadığı için 'İş yok' doğrudur."],
"Kapıyı itip açarken kapıya kuvvet uygulanır ve kapı bu kuvvetin yönünde hareket eder; bu durumda fiziksel iş yapılır. Ceren 3. satıra 'İş yok' yazdığı için bu karar hatalıdır. 2. satır en güçlü çeldiricidir; yürürken çok çaba harcandığı hâlde çantayı tutan yukarı yönlü kuvvet yatay harekete iş yapmaz.")

# 37
CIZ["P32"]=sahneler([dict(kuvvet=("sag","20 N"),hareket=("sag","6 m"),et="K"),dict(kuvvet=("sag","40 N"),hareket=("sag","3 m"),et="L"),
                     dict(kuvvet=("sag","30 N"),hareket=("sag","5 m"),et="M")],sutun=3,gen=(6.0,2.0))
q("karşılaştırma","görselli","orta",
"Spor salonundaki üç öğrenci, minderleri farklı kuvvetlerle iterek farklı uzaklıklara götürdü. Antrenör kuvvetleri ve yer değiştirmeleri şemaya işledi.\n\n**Antrenörün şemasına göre hangi mindere en çok iş yapılmıştır?**",
["M","L","K","Üçüne de eşit iş yapılmıştır."],
[None,"L'ye en büyük kuvvet uygulanmıştır ama 40 × 3 = 120 J iş yapılmıştır.","K en uzağa gitmiştir ama 20 × 6 = 120 J iş yapılmıştır.","K ve L'ye yapılan işler eşittir; M'ye yapılan iş daha büyüktür."],
"Her minder için iş, kuvvet ile kuvvet yönündeki yer değiştirmenin çarpımıdır: K için 20 × 6 = 120 J, L için 40 × 3 = 120 J, M için 30 × 5 = 150 J. En çok iş M'ye yapılmıştır. 'L' çeldiricisi, işi yalnız kuvvetin büyüklüğüne bağlayan öğrenciyi yakalar.")

# 38
q("karar-tercih","uzun şıklı","zor",
"Batu ile Kerim, her biri 100 N ağırlığındaki 10 koliyi yerden 1 m yükseklikteki kamyonet kasasına yükleyecek. Batu kolileri birer birer, Kerim ise ikişer ikişer kaldırmayı öneriyor; iki yöntemde de koliler sabit hızla kaldırılacak.\n\n**Kardeşlerin kolilere yapacağı toplam iş için hangisi doğrudur?**",
["İki yöntemde de toplam iş 1000 J'dür; kolileri ikişer kaldırmak toplam işi değiştirmez.",
 "İkişer kaldırırken kuvvet iki katına çıktığı için toplam iş 2000 J olur.",
 "Birer birer kaldırırken daha çok kez kaldırma yapıldığı için toplam iş daha fazla olur.",
 "İkişer kaldırırken daha az kez kaldırma yapıldığı için toplam iş 500 J olur."],
[None,"Kuvvet iki katına çıkar ama kaldırma sayısı yarıya iner; toplam iş değişmez.","Her kaldırmada kuvvet daha küçüktür; 10 × 100 J yine 1000 J eder.","Kaldırma sayısı yarıya inse de her kaldırmada iş iki katına çıkar (200 J)."],
"Birer birer kaldırmada her kaldırma 100 N × 1 m = 100 J'dür; 10 kaldırmada 1000 J iş yapılır. İkişer kaldırmada her kaldırma 200 N × 1 m = 200 J'dür; 5 kaldırmada yine 1000 J yapılır. Toplam iş, toplam ağırlık ve yükseklik aynı olduğu için değişmez. '2000 J' çeldiricisi, kuvvet artışını görüp kaldırma sayısının azaldığını unutan öğrenciyi yakalar.")

# 39
CIZ["P33"]=cubuk(["K","L","M","N"],[800,1200,600,1000],"Palete yapılan iş (J)",renk="#90a4ae",ylim=(0,1400))
q("veri yorumlama","grafikli","zor",
"Bir lojistik deposunda dört forklift, birer paleti yerden 2 m yükseklikteki rafa sabit hızla kaldırdı. Depo şefi forkliftlerin paletlere yaptığı işleri sütun grafiğinde gösterdi.\n\n**Grafiğe göre en ağır paleti hangi forklift kaldırmıştır ve bu paletin ağırlığı kaç newtondur?**",
["L – 600 N","L – 1200 N","K – 400 N","N – 500 N"],
[None,"1200 J, L'nin yaptığı iştir; ağırlık için iş yüksekliğe (2 m) bölünmelidir.","K'nin paleti 400 N'dur ama en ağır palet K'de değildir.","N'nin paleti 500 N'dur; L'nin paleti daha ağırdır."],
"Bütün paletler aynı yüksekliğe (2 m) kaldırıldığı için en çok iş yapılan palet en ağır olandır: L (1200 J). Paletin ağırlığı = iş ÷ yükseklik = 1200 J ÷ 2 m = 600 N'dur. 'L – 1200 N' çeldiricisi, işi kuvvetle karıştıran öğrenciyi yakalar.")

# 40
GEM["P34"]=("""Single wide view of a long school corridor floor, seen from the side. Three identical toy cars stand side by side behind one common start line (a strip of tape on the floor) on the left. In front of each car, along its own lane, a small triangular flag on a stand marks the finish point: the flag of the top lane is near the start line, the flag of the middle lane is about twice as far, and the flag of the bottom lane is about three times as far. Each car has an identical spring scale (force meter) hooked to its front, lying on the floor pointing toward its flag. No people. No text, letters or numbers; leave an empty band under the image.""",[])
q("hipotez sınama","görselli","kolay",
"Barış, üç özdeş oyuncak arabayı aynı büyüklükteki kuvvetle, şeritlerindeki bayraklara kadar çekecek ve her arabaya yaptığı işi hesaplayacak. Hazırladığı düzenek fotoğraflandı.\n\n**Barış'ın düzeneğiyle hangi hipotez sınanabilir?**",
["Kuvvet aynıyken yer değiştirme arttıkça yapılan iş artar.","Arabanın kütlesi arttıkça yapılan iş artar.",
 "Yüzey pürüzlüleştikçe yapılan iş artar.","Araba hızlandıkça yapılan iş azalır."],
[None,"Arabalar özdeştir; kütle bu düzenekte değişmemektedir.","Üç araba da aynı koridor zemininde çekilmektedir; yüzey sabittir.","Düzenekte hız ölçülmemektedir; ayrıca iş hıza bağlı değildir."],
"Fotoğrafta üç araba aynı başlangıç çizgisinden başlamakta, bayraklar ise farklı uzaklıklarda durmaktadır; değiştirilen değişken yer değiştirmedir. Arabalar özdeş, zemin aynı ve kuvvet aynı olduğu için bu düzenek yalnız yer değiştirmenin işe etkisini sınar. 'Kütle' çeldiricisi, düzenekte sabit tutulan bir değişkeni bağımsız değişken sanan öğrenciyi yakalar.")

# 41
q("hipotez sınama","bağlam","kolay",
"Yağmur, 'Bir cisme kuvvet uygulanıyorsa o cisme mutlaka fiziksel iş yapılır.' hipotezini ileri sürdü. Arkadaşları bu hipotezi günlük yaşam gözlemleriyle sınamak istiyor.\n\n**Hangi gözlem Yağmur'un hipotezini çürütür?**",
["Bir öğrencinin, sıkışmış pencereyi bütün gücüyle ittiği hâlde pencerenin açılmaması",
 "Bir işçinin el arabasını iterek bahçenin öbür ucuna götürmesi",
 "Bir annenin bebek arabasını parkta iterek ilerletmesi",
 "Bir çocuğun uçurtmasını ipinden çekerek kendine yaklaştırması"],
[None,"El arabası itme yönünde ilerlemiştir; bu gözlem hipotezle çelişmez.","Bebek arabası kuvvet yönünde yer değiştirmiştir; hipotezle çelişmez.","Uçurtma çekme yönünde yaklaşmıştır; hipotezle çelişmez."],
"Hipotezi çürütmek için kuvvet uygulandığı hâlde iş yapılmayan bir örnek gerekir. Sıkışmış pencereye kuvvet uygulanmış ama pencere yer değiştirmemiştir; fiziksel iş sıfırdır. Diğer üç gözlemde cisim kuvvet yönünde yer değiştirdiği için iş yapılmıştır; bunlar hipotezi desteklese de onu kanıtlamaz.")

# 42
CIZ["P35"]=sim_ekranlar([("1. ekran",20,3,60),("2. ekran",20,6,120),("3. ekran",40,3,120)])
q("model-benzetme","görselli","orta",
"Pınar, bir bilgisayar simülasyonunda kuvvet ve yer değiştirme sürgülerini kaydırarak bir kutuya yapılan işi inceliyor. Denediği üç ayarın ekran görüntülerini kaydetti.\n\n**Ekran görüntülerine göre Pınar kuvveti 40 N, yer değiştirmeyi 6 m yaparsa iş göstergesinde hangi değer görünür?**",
["240 J","120 J","160 J","46 J"],
[None,"120 J, yalnız bir değişkenin iki katına çıktığı ayarlarda görülür; burada iki değişken birlikte iki katına çıkmıştır.","İki ekrandaki işler toplanıp bir fazlası alınmıştır; iş kuvvet ile yer değiştirmenin çarpımıdır.","Kuvvet ile yer değiştirme toplanmıştır."],
"1. ekranla 2. ekran karşılaştırıldığında yer değiştirme iki katına çıkınca iş 60 J'den 120 J'ye; 1. ekranla 3. ekran karşılaştırıldığında kuvvet iki katına çıkınca iş yine iki katına çıkmıştır. Kuvvet de yer değiştirme de iki katına çıkarsa iş dört katına çıkar: 60 J × 4 = 240 J (40 N × 6 m). '120 J' çeldiricisi, iki değişikliğin etkisini birleştiremeyen öğrenciyi yakalar.")

# 43
CIZ["P36"]=cizgi_kirik([0,1,2,3,4,5,6],[0,50,100,150,200,200,200],"Kızağın yer değiştirmesi (m)","Deniz'in kızağa yaptığı iş (J)",gen=(5.4,3.0))
q("veri yorumlama","grafikli","zor",
"Kar tatilinde Deniz, kızağını karlı düz bir yolda iple hep aynı büyüklükteki kuvvetle çekiyor. Bir noktada ipi bırakıyor ve kızak bir süre kendi başına kayıyor. Deniz'in kızağa yaptığı iş grafikte gösterilmiştir.\n\n**Grafiğe göre Deniz'in kızağa uyguladığı kuvvet ve ipi bıraktığı yer hangi seçenekte doğru verilmiştir?**",
["50 N – 4. metre","200 N – 6. metre","50 N – 6. metre","200 N – 4. metre"],
[None,"200 J toplam iştir, kuvvet değildir; ayrıca iş 4. metreden sonra artmamıştır.","Kuvvet doğru bulunmuş ama 4-6 m arasında işin artmadığı gözden kaçmıştır.","Toplam iş kuvvet sanılmıştır."],
"Grafikte iş, ilk 4 metrede her metre için 50 J artmıştır; kuvvet 50 N'dur. 4. metreden sonra kızak ilerlediği hâlde iş 200 J'de sabit kalmıştır; bu, Deniz'in artık kuvvet uygulamadığını, yani ipi 4. metrede bıraktığını gösterir. '50 N – 6. metre' çeldiricisi, yer değiştirmenin sürdüğünü görüp işin de sürdüğünü sanan öğrenciyi yakalar.")

# 44
q("hata bulma","bağlam","kolay",
"Mina ödevinde şu çözümü yazdı: 'Kutuya 25 N'luk kuvvet uygulandı ve kutu kuvvet yönünde 4 m ilerledi. Yapılan iş = 25 + 4 = 29 N.'\n\n**Mina'nın çözümündeki hatalar için hangisi doğrudur?**",
["Kuvvet ile yer değiştirme çarpılmalı ve sonuç joule ile yazılmalıdır; iş 100 J'dür.",
 "Yalnız birim yanlıştır; iş 29 J'dür.",
 "Yalnız işlem yanlıştır; iş 100 N'dur.",
 "Kuvvet yer değiştirmeye bölünmelidir; iş 6,25 J'dür."],
[None,"İşlem de yanlıştır; iş toplamayla değil çarpmayla bulunur.","Birim de yanlıştır; newton kuvvetin birimidir.","Bölme işlemi kuvveti ya da yolu bulmak için kullanılır; iş çarpımla bulunur."],
"İş, kuvvet ile kuvvet yönündeki yer değiştirmenin çarpımıdır: 25 N × 4 m = 100 J. Mina hem toplama yapmış hem de sonucu kuvvetin birimi olan newtonla yazmıştır. 'Yalnız birim yanlıştır' çeldiricisi, işlemdeki hatayı fark etmeyen öğrenciyi yakalar.")

# 45
GEM["P37"]=("""Two equal panels side by side in a garage, side view. Both panels show an identical metal wall shelf mounted at exactly the same height (at about the chest height of an adult) and an identical closed cardboard box. Panel 1: a tall adult man lifts the box quickly from the floor onto the shelf; show a few short speed lines next to the box to suggest fast motion. Panel 2: a 12-year-old boy lifts the identical box slowly from the floor onto the identical shelf, standing on his toes; no speed lines. Keep the shelf height the same in both panels and draw a faint horizontal dashed line across both panels at the shelf height. No text, letters or numbers; leave an empty band under the panels.""",["Babası","Ege"])
q("karşılaştırma","görselli","orta",
"Ege ile babası, özdeş kutuları yerden alıp garajdaki raflara koydu. Babası kutuyu hızlıca, Ege ise yavaşça kaldırdı.\n\n**Fotoğraflara göre Ege ile babasının kutulara yaptığı işler için hangisi doğrudur?**",
["Kutular aynı yüksekliğe kaldırıldığı için işler eşittir.","Babası daha hızlı kaldırdığı için daha çok iş yapmıştır.",
 "Ege daha uzun süre uğraştığı için daha çok iş yapmıştır.","Babası daha güçlü olduğu için daha çok iş yapmıştır."],
[None,"İş, hıza bağlı değildir; kuvvete ve kuvvet doğrultusundaki yer değiştirmeye bağlıdır.","Süre iş hesabına girmez.","Kişinin gücü değil, kutuya uygulanan kuvvet ve kutunun yükseldiği miktar işi belirler."],
"Kutular özdeş olduğu için ikisini de kaldırmak için gereken kuvvet aynıdır. Fotoğraflarda raflar aynı yüksekliktedir; kutular aynı miktarda yükseltilmiştir. Kuvvet ve yer değiştirme aynı olduğundan işler eşittir. 'Babası daha hızlı kaldırdığı için' çeldiricisi, işi hız ya da süreyle ilişkilendiren öğrenciyi yakalar.")

# 46
CIZ["P38"]=sahneler([dict(kuvvet=("yukari","30 N"),hareket=("sag","4 m"),et="K"),dict(kuvvet=("sag","30 N"),hareket=("sag","4 m"),et="L"),
                     dict(kuvvet=("yukari","30 N"),hareket=("yukari","2 m"),et="M")],sutun=3,gen=(6.0,2.1))
q("karşılaştırma","görselli","zor",
"Bir fizik etkinliğinde üç özdeş kutuya 30 N'luk kuvvetler uygulanıyor. Şemalarda kırmızı oklar kuvveti, mavi kesikli oklar kutunun yer değiştirmesini gösteriyor.\n\n**Şemalardaki 30 N'luk kuvvetlerin kutulara yaptığı işler büyükten küçüğe nasıl sıralanır?**",
["L, M, K","K = L, M","M, L, K","L, K, M"],
[None,"K'de kuvvet yukarı, yer değiştirme yataydır; K'deki iş sıfırdır, L'ye eşit değildir.","M'de yer değiştirme 2 m'dir; L'deki 4 m'den küçük olduğu için iş de küçüktür.","K'deki iş sıfırdır; M'deki 60 J'den büyük olamaz."],
"L'de kuvvet ve yer değiştirme sağa doğrudur: 30 × 4 = 120 J. M'de ikisi de yukarı doğrudur: 30 × 2 = 60 J. K'de kuvvet yukarı, yer değiştirme yatay olduğu için bu kuvvetin yaptığı iş sıfırdır. Sıralama L, M, K'dir. 'K = L, M' çeldiricisi, K'deki 4 m'lik yer değiştirmeyi kuvvetin doğrultusuna bakmadan hesaba katan öğrenciyi yakalar.")

# 47
GEM["P39"]=("""Two equal panels side by side showing the same astronaut in a white spacesuit with helmet. Panel 1: on the grey, cratered surface of the Moon under a black sky, the astronaut lifts a closed metal sample box from the ground onto the flat cargo platform of a lunar rover; the platform is at the astronaut's waist height. Panel 2: in a bright training hall on Earth, the same astronaut lifts an identical metal box from the floor onto an identical platform of a rover model; the platform is at the same waist height. Draw a faint horizontal dashed line across both panels at the platform height to show they are equal. No text, letters or numbers; leave an empty band under the panels.""",["Ay","Dünya"])
q("neden-sonuç","görselli","zor",
"Bir astronot, Ay'daki görevinde ve Dünya'daki eğitiminde özdeş örnek kutularını yerden araç platformuna sabit hızla kaldırdı. Ay'da bir cismin ağırlığı, Dünya'dakinin yaklaşık altıda biridir.\n\n**Astronotun Ay'da kutuya yaptığı işin Dünya'dakinden az olmasının nedeni nedir?**",
["Ay'da kutuyu kaldırmak için daha küçük bir kuvvet gerekir.","Ay'da kutu daha az yükseğe kaldırılır.",
 "Ay'da kutunun kütlesi daha küçüktür.","Ay'da astronot kutuyu daha yavaş kaldırır."],
[None,"Görüntülerde platformlar aynı yüksekliktedir; yer değiştirme eşittir.","Kütle her yerde aynıdır; Ay'da azalan ağırlıktır.","İş hıza bağlı değildir; hız işi değiştirmez."],
"Kutuyu sabit hızla kaldırmak için ağırlığı kadar kuvvet uygulanır. Ay'da ağırlık Dünya'dakinin yaklaşık altıda biri olduğundan gereken kuvvet de küçüktür. Görüntülerde iki platform aynı yükseklikte olduğu için yer değiştirme eşittir; işteki fark yalnız kuvvetten kaynaklanır. 'Kütlesi daha küçüktür' çeldiricisi, kütle ile ağırlığı karıştıran öğrenciyi yakalar.")

# 48
q("varsayım","bağlam","zor",
"Bir mobilya mağazasında çalışan Levent, bir dolabı 30 N'luk kuvvetle kuvvet yönünde 4 m iterek dolaba 120 J iş yapıyor.\n\n**Levent kuvveti iki katına çıkarıp dolabı kuvvet yönünde yarı uzaklığa itseydi yaptığı iş nasıl değişirdi?**",
["Değişmezdi; yine 120 J olurdu.","İki katına çıkardı; 240 J olurdu.","Yarıya inerdi; 60 J olurdu.","Dört katına çıkardı; 480 J olurdu."],
[None,"Kuvvetin artması dikkate alınmış, yer değiştirmenin yarıya indiği unutulmuştur.","Yer değiştirmenin azalması dikkate alınmış, kuvvetin arttığı unutulmuştur.","İki değişken de artıyormuş gibi hesap yapılmıştır."],
"Yeni durumda kuvvet 60 N, yer değiştirme 2 m olur: 60 N × 2 m = 120 J. Kuvvet iki katına çıkıp yer değiştirme yarıya indiğinde iş değişmez. '240 J' çeldiricisi, yalnız kuvvetteki değişime bakan öğrenciyi yakalar.")

# 49
CIZ["P40"]=tbl(["Yüzey","Dinamometredeki değer (N)","Yer değiştirme (m)","Yapılan iş (J)"],[["Cam","4","2","8"],["Tahta","6","2","12"],["Halı","10","2","20"]],gen=(5.6,1.8))
q("deney yorumlama","görselli","zor",
"Gökay, aynı takozu üç farklı yüzeyde dinamometreyle sabit hızla çekti ve ölçümlerini tabloya yazdı.\n\n**Tablodaki ölçümlere göre aşağıdaki çıkarımlardan hangisi doğrudur?**",
["Takoz halıda 3 m çekilseydi yapılan iş 30 J olurdu.",
 "Takoz camda 5 m çekilseydi yapılan iş, halıda 2 m çekilmesindeki işten az olurdu.",
 "Yüzey değiştiği hâlde takoza yapılan iş değişmemiştir.",
 "Takoza en çok iş, en küçük kuvvet gereken yüzeyde yapılmıştır."],
[None,"Camda 5 m için iş 4 × 5 = 20 J olur; halıdaki 20 J'ye eşittir, az değildir.","Tabloda iş 8 J'den 20 J'ye değişmiştir.","En küçük kuvvet camda gerekmiştir ve en az iş de camda yapılmıştır."],
"Halıda takozu çekmek için 10 N gerekmiştir; takoz 3 m çekilseydi iş 10 N × 3 m = 30 J olurdu. Camda 5 m çekme 4 × 5 = 20 J eder ve halıdaki 2 m'lik çekmeyle eşittir. Tablo, aynı yer değiştirme için daha büyük kuvvet gereken yüzeyde daha çok iş yapıldığını gösterir. 'Camda 5 m' çeldiricisi, cam kaygan olduğu için her zaman daha az iş yapılacağını sanan öğrenciyi yakalar.")

# 50
CIZ["P41"]=kartlar([("K","Kuvvetin ve hareketin yönlerini matris tabloya kaydetmek"),("L","Günlük yaşam görsellerindeki örnekleri incelemek"),
                    ("M","Tablodaki verilere göre hangi örneklerde iş yapıldığına karar vermek"),("N","Fiziksel iş ile günlük dildeki iş arasındaki farkı tartışmak")])
q("süreç sıralama","görselli","kolay",
"Fen dersinde Ayşe'nin grubu, fiziksel işle ilgili bir etkinliğin basamaklarını kartlara yazdı. Kartlar masaya karışık sırayla dizildi.\n\n**Grubun etkinlik basamaklarını hangi sırayla yürütmesi uygun olur?**",
["L - K - M - N","K - L - M - N","L - M - K - N","N - L - K - M"],
[None,"Örnekler incelenmeden tabloya veri kaydedilemez.","Karar, tabloya kaydedilen verilere dayanmalıdır; kayıt karardan önce gelir.","Fark tartışması, veriler toplanıp yorumlandıktan sonra yapılır."],
"Önce günlük yaşam örnekleri incelenir (L), gözlenen kuvvet ve hareket yönleri matris tabloya kaydedilir (K). Ardından tablodaki verilere bakılarak hangi örneklerde iş yapıldığına karar verilir (M). En son, fiziksel iş ile günlük dildeki iş arasındaki fark tartışılır (N). 'L - M - K - N' çeldiricisi, veriyi kaydetmeden karar vermeye çalışan öğrenciyi yakalar.")

# ================================================================ OYSS
# O1 — deney tasarlatan
GEM["P42"]=("""Single top-down view of materials laid out on a white laboratory table, each object separate with space around it: a wooden block with a small metal hook screwed into one end; a long smooth wooden board; a spring scale (force meter) with a hook; a one-metre wooden metre stick; a roll of masking tape; three identical small sand bags. No people, no hands. No text, letters or numbers readable anywhere.""",[])
o("deney tasarımı","orta",
"Fen kulübünden Tülin, 'Kuvvet aynı kalırken yer değiştirme artarsa yapılan iş nasıl değişir?' sorusunu araştırmak istiyor. Kulüp dolabından aldığı malzemeler fotoğraflandı.",
[("Tülin'in araştırması için sınanabilir bir hipotez yazınız.","Takoz aynı kuvvetle çekildiğinde yer değiştirme arttıkça takoza yapılan iş artar.",2,
  "İş ile yer değiştirme arasındaki ilişkinin yönünü verip kuvvetin sabit tutulacağını belirtmeyen cevap 1 puan alır."),
 ("Fotoğraftaki malzemelere göre deneyin bağımsız, bağımlı ve kontrol değişkenlerini yazınız.","Bağımsız: takozun çekildiği uzaklık (yer değiştirme). Bağımlı: takoza yapılan iş. Kontrol: takozun kendisi ve üzerindeki kum torbası sayısı (dolayısıyla çekme kuvveti), tahtanın yüzeyi, dinamometrenin yatay tutulması.",4,
  "Bağımsız değişkeni yer değiştirme olarak yazan 1 puan, bağımlı değişkeni iş olarak yazan 1 puan alır; kontrol değişkenlerinden en az ikisini (aynı takoz/kum torbası sayısı, aynı yüzey, kuvvetin yatay uygulanması) yazan 2 puan, yalnız birini yazan 1 puan alır."),
 ("Deneyin adımlarını sırasıyla yazınız ve işi nasıl hesaplayacağınızı belirtiniz.","1) Başlangıç noktasını bantla işaretlemek. 2) Takozu dinamometreyle yatay ve sabit hızla çekip dinamometredeki değeri okumak. 3) Takozu 0,5 m, 1 m ve 1,5 m çekip her seferinde yolu metreyle ölçmek. 4) Her deneme için iş = kuvvet × yer değiştirme hesabını yapıp sonuçları tabloya yazmak.",4,
  "Uzaklığın değiştirildiği ve kuvvetin ölçüldüğü adımlar doğru sıralanmış ama iş hesabı (kuvvet × yer değiştirme) yazılmamışsa 2 puan; yalnız 'takozu çekip ölçerim' düzeyinde kalan cevap 1 puan alır.")],"P42")

# O2
CIZ["P43"]=tbl(["Deneme","Kuvvet (N)","Yer değiştirme (m)"],[["1","12","1"],["2","12","2"],["3","12","3"],["4","24","1"],["5","36","1"]],gen=(4.4,2.2))
o("veri yorumlama","orta",
"Bir okul laboratuvarında öğrenciler bir kutuyu dinamometreyle sabit hızla çekerek beş deneme yaptı ve ölçümleri tabloya kaydetti.",
[("Her denemede kutuya yapılan işi hesaplayınız.","1: 12 J, 2: 24 J, 3: 36 J, 4: 24 J, 5: 36 J.",3,
  "Beş sonuçtan dördünü doğru hesaplayan 2 puan; iki ya da üçünü doğru hesaplayan 1 puan alır. Birimi newton yazan cevaplarda en çok 2 puan verilir."),
 ("Yer değiştirmenin işe etkisini görmek için hangi denemeler karşılaştırılmalıdır? Bu denemelerden çıkan ilişkiyi yazınız.","1, 2 ve 3. denemeler; kuvvet sabitken yer değiştirme 2 ve 3 katına çıkınca iş de 2 ve 3 katına çıkmıştır; iş yer değiştirmeyle doğru orantılıdır.",3,
  "Doğru denemeleri seçip ilişkiyi yalnız 'artar' diye yazan 2 puan; denemelerden birini yanlış seçip ilişkiyi doğru yazan 1 puan alır."),
 ("2 ve 4. denemelerde yapılan işlerin eşit çıkmasını açıklayınız.","2. denemede kuvvet 12 N, yer değiştirme 2 m; 4. denemede kuvvet 24 N, yer değiştirme 1 m'dir. Birinde kuvvet, ötekinde yer değiştirme iki katı olduğundan çarpımları (24 J) eşittir.",4,
  "İki denemenin çarpımlarının eşit olduğunu gösterip kuvvet ve yer değiştirmenin yer değiştirdiğine değinmeyen cevap 2 puan; yalnız 'ikisi de 24 J' diyen cevap 1 puan alır.")],"P43")

# O3
GEM["P44"]=("""Three equal panels in one row inside a supermarket storeroom, side view, showing the same worker in a work vest. Panel 1: he lifts a plastic crate full of apples from the floor up onto a metal shelf at chest height; a short dashed arrow beside the crate points up. Panel 2: he pushes a manual pallet jack loaded with boxes along a long straight aisle; a short dashed arrow under the pallet points forward. Panel 3: he stands still next to a closed door holding the same apple crate in both arms at waist height, waiting; no motion lines. No text, letters or numbers; leave an empty band under the panels.""",["1. kare","2. kare","3. kare"])
o("gözlem yorumlama","orta",
"Bir markette depo görevlisi olarak çalışan Rıza'nın gün içindeki üç anı görüntülenmiştir. Elma kasasının ağırlığı 80 N'dur ve kasa 1,5 m yükseklikteki rafa konmuştur. Rıza transpaleti 200 N'luk kuvvetle iterek 10 m ilerletmiştir.",
[("Karelerden hangilerinde Rıza'nın uyguladığı kuvvet cisme fiziksel anlamda iş yapmıştır? Her kare için gerekçesini yazınız.","1. ve 2. karelerde iş yapılmıştır; cisimler uygulanan kuvvetin doğrultusunda yer değiştirmiştir. 3. karede kasa hareketsiz olduğundan iş yapılmamıştır.",4,
  "1 ve 2. kareleri doğru seçip yalnız birinin gerekçesini yazan 2 puan; iki kareyi doğru seçip gerekçe yazmayan 2 puan; 3. kareyi de iş yapılan kare sayan cevap en çok 1 puan alır."),
 ("1. ve 2. karelerde yapılan işleri hesaplayınız.","1. kare: 80 N × 1,5 m = 120 J. 2. kare: 200 N × 10 m = 2000 J.",4,
  "İki hesaptan yalnız birini doğru yapan 2 puan; işlemi doğru kurup birimi yanlış yazan her hesap için 1 puan verilir."),
 ("3. karede Rıza'nın yorulmasına rağmen kasaya iş yapmamasını açıklayınız.","Yorulmak günlük dildeki iştir; fiziksel işte kuvvet uygulanan cismin bu kuvvet doğrultusunda yer değiştirmesi gerekir. Kasa yer değiştirmediği için yapılan iş sıfırdır.",2,
  "Yalnız 'kasa hareket etmiyor' diyen cevap 1 puan alır.")],"P44")

# O4
def iki_robot():
    def f(ax):
        x=[0,1,2,3,4]
        ax.plot(x,[0,25,50,75,100],"-o",c="#6a1b9a",label="A robotu"); ax.plot(x,[0,40,80,120,160],"-s",c="#ef6c00",label="B robotu")
        ax.set_xticks(x); ax.set_yticks(range(0,181,20)); ax.set_ylim(0,180); ax.set_xlabel("Kutunun yer değiştirmesi (m)"); ax.set_ylabel("Kutuya yapılan iş (J)")
        ax.grid(alpha=.35); ax.legend(fontsize=9); ax.spines[["top","right"]].set_visible(False)
    return (f,(5.2,3.0))
CIZ["P45"]=iki_robot()
o("grafik yorumlama","zor",
"Bir robotik yarışmasında A ve B robotları, birer kutuyu hep aynı büyüklükteki kuvvetle iterek kaydırıyor. Hakemler robotların kutulara yaptığı işleri grafikte gösterdi.",
[("Grafiğe göre her robotun kutuya uyguladığı kuvveti hesaplayınız.","A: 100 J ÷ 4 m = 25 N. B: 160 J ÷ 4 m = 40 N.",3,
  "Bir robotun kuvvetini doğru bulan 1 puan, ikisini doğru bulup birimi yazmayan 2 puan alır."),
 ("B robotunun kutuya 100 J iş yapması için kutuyu kaç metre itmesi gerekir? İşleminizi gösteriniz.","100 J ÷ 40 N = 2,5 m.",3,
  "Doğru sonucu işlem göstermeden yazan 2 puan; grafikten yaklaşık değer (2-3 m arası) okuyup hesap yapmayan 1 puan alır."),
 ("Yarışmada 'aynı yer değiştirmede kutuya daha çok iş yapan robot kazanır' kuralı uygulanıyor. Hangi robot kazanır? Grafikten bir kanıtla açıklayınız.","B robotu kazanır; örneğin 2 m'de B 80 J, A 50 J iş yapmıştır. B daha büyük kuvvet uyguladığı için aynı yer değiştirmede daha çok iş yapar.",4,
  "B'yi seçip grafikten kanıt göstermeyen 2 puan; kanıt gösterip kuvvet farkına değinmeyen 3 puan alır.")],"P45")

# O5
o("görüş değerlendirme","kolay",
"Akşam yemeğinde dede, torunu Doruk'a şöyle diyor: 'Bugün bahçede bütün gün iş yaptım: önce el arabasıyla toprak taşıdım, sonra ağır bir kayayı yerinden oynatmaya çalıştım ama kaya kıpırdamadı, en sonunda da gölgede oturup gazete okudum.'",
[("Dedenin anlattığı üç etkinliği fiziksel anlamda iş yapılan ve yapılmayan olarak ayırınız.","İş yapılan: el arabasıyla toprak taşımak. İş yapılmayan: kayayı oynatmaya çalışmak, gazete okumak.",3,
  "Üç etkinlikten ikisini doğru sınıflandıran 2 puan, yalnız birini doğru sınıflandıran 1 puan alır."),
 ("Kayayı oynatmaya çalışan dedenin kayaya iş yapmamasının nedenini açıklayınız.","Dede kayaya kuvvet uygulamıştır ama kaya yer değiştirmemiştir; fiziksel iş için cismin kuvvet doğrultusunda yer değiştirmesi gerekir.",3,
  "Yalnız 'kaya hareket etmedi' diyen cevap 2 puan; 'dede yoruldu ama' gibi yalnız çabaya değinen cevap 1 puan alır."),
 ("Dedenin 'iş' sözcüğünü kullanış biçimiyle fen bilimlerindeki iş kavramını karşılaştırınız.","Dede 'iş'i günlük dilde harcanan çaba ve uğraş anlamında kullanmıştır. Fen bilimlerinde iş, bir cisme uygulanan kuvvetin cismi kendi doğrultusunda yer değiştirmesiyle yapılır ve joule ile ölçülür.",4,
  "İki anlamdan yalnız birini doğru açıklayan 2 puan; ikisini açıklayıp birimden ya da yer değiştirme koşulundan söz etmeyen 3 puan alır.")])

# O6
def bina():
    def f(ax):
        for k in range(5):
            ax.add_patch(Rectangle((0,k*1.0),3.2,1.0,fc="#eceff1",ec="#607d8b",lw=1.2))
            ax.text(-.15,k+.5,f"{k}. kat" if k else "Zemin kat",ha="right",va="center",fontsize=9)
        ax.add_patch(Rectangle((3.3,0),.9,5.0,fc="#fafafa",ec="#455a64",lw=1.2))
        ax.add_patch(Rectangle((3.4,.08),.7,.84,fc="#ffcc80",ec="#e65100",lw=1.4)); ax.text(3.75,.5,"Kabin",ha="center",va="center",fontsize=8.5)
        ax.annotate("",(4.6,1.0),(4.6,0),arrowprops=dict(arrowstyle="<->",lw=1.2,color="#c62828")); ax.text(4.7,.5,"3 m",fontsize=9.5,color="#c62828",va="center")
        ax.text(4.7,4.3,"Her kat\narası 3 m",fontsize=9,va="center")
        ax.set_xlim(-1.4,6.0); ax.set_ylim(-.2,5.2); ax.set_aspect("equal"); ax.axis("off")
    return (f,(4.0,3.4))
CIZ["P46"]=bina()
o("hesaplama-yorum","orta",
"Bir apartmanın yük asansörü, toplam ağırlığı 2000 N olan eşyaları zemin kattan yukarı katlara sabit hızla taşıyor. Apartmanın kesit şemasında katlar ve kat yüksekliği verilmiştir.",
[("Asansör eşyaları zemin kattan 4. kata çıkarırken eşyalara kaç joule iş yapar?","4 kat × 3 m = 12 m; 2000 N × 12 m = 24 000 J.",4,
  "Yüksekliği doğru bulup çarpımda hata yapan 2 puan; kat sayısını yükseklik yerine kullanan (2000 × 4) cevap 1 puan alır."),
 ("Aynı eşyalar 2. kata çıkarılsaydı yapılan iş 4. kata çıkarmadaki işin kaçta kaçı olurdu? Gerekçesiyle yazınız.","Yarısı (12 000 J) olurdu; kuvvet aynı, yükseklik 6 m ile yarıya iner, iş de yarıya iner.",3,
  "'Yarısı' deyip gerekçe yazmayan 2 puan alır."),
 ("Asansör 4. katta kapıları açık beklerken eşyalara iş yapar mı? Açıklayınız.","Yapmaz; asansör eşyaları yukarıda tutmak için kuvvet uygulasa da eşyalar yer değiştirmediği için iş sıfırdır.",3,
  "'Yapmaz' deyip gerekçesini yalnız 'asansör duruyor' diye yazan 2 puan alır.")],"P46")

# O7 — deney tasarlatan
GEM["P47"]=("""Single top-down view of materials laid out on a white laboratory table, each object separate: one wooden block with a small metal hook; three equal-size flat boards lying side by side, the first covered with coarse sandpaper, the second covered with carpet, the third covered with a smooth glass sheet; a spring scale (force meter); a measuring tape; a roll of masking tape. No people, no hands. No text, letters or numbers readable anywhere.""",[])
o("deney tasarımı","zor",
"Yunus, 'Bir takoz farklı yüzeylerde aynı uzaklığa çekildiğinde takoza yapılan iş değişir mi?' sorusunu araştırmak istiyor. Hazırladığı malzemeler fotoğraflandı.",
[("Yunus'un deneyinde bağımsız, bağımlı ve kontrol değişkenleri neler olmalıdır?","Bağımsız: yüzeyin cinsi (zımpara, halı, cam). Bağımlı: takoza yapılan iş (ölçülen kuvvet ile uzaklıktan hesaplanır). Kontrol: aynı takoz, aynı çekme uzaklığı, dinamometrenin yatay tutulması, sabit hızla çekme.",4,
  "Bağımsız ve bağımlı değişkenleri doğru yazan 2 puan; kontrol değişkenlerinden ikisini yazan 2 puan, birini yazan 1 puan alır."),
 ("Yunus her yüzeyde takoza yapılan işi nasıl bulmalıdır? Ölçmesi gereken iki büyüklüğü ve kullanacağı araçları yazınız.","Takozu sabit hızla çekerken dinamometreden kuvveti okur, takozun aldığı yolu şerit metreyle ölçer; iş = kuvvet × yer değiştirme ile hesaplar.",3,
  "İki büyüklükten birini aracıyla doğru yazan 1 puan; ikisini yazıp hesaplama yöntemini belirtmeyen 2 puan alır."),
 ("Deney sonunda en çok işin hangi yüzeyde yapılmasını beklersiniz? Nedenini açıklayınız.","Zımpara kaplı yüzeyde; sürtünme en fazla olduğundan takozu çekmek için en büyük kuvvet gerekir. Uzaklık aynı olduğu için en çok iş burada yapılır.",3,
  "Zımparayı seçip gerekçeyi yalnız 'pürüzlü' diye veren 2 puan; halıyı seçip sürtünmeyle gerekçelendiren 1 puan alır.")],"P47")

# O8
def defter():
    def f(ax):
        ax.add_patch(Rectangle((0,0),10,5.4,fc="#fffef5",ec="#bdbdbd"))
        for y in np.arange(.5,5.2,.6): ax.plot([0,10],[y,y],c="#bbdefb",lw=.8)
        ax.plot([1.0,1.0],[0,5.4],c="#ef9a9a",lw=1)
        sat=["Soru: Ağırlığı 40 N olan saksı, yerden 2 m yükseklikteki",
             "balkon korkuluğuna sabit hızla kaldırılıyor; sonra saksı",
             "korkuluk üzerinde 3 m yatay kaydırılıyor (itme kuvveti 10 N).",
             "Kaya'nın çözümü:  1) Kaldırma: İş = 40 ÷ 2 = 20 J",
             "2) Kaydırma: İş = 40 N × 3 m = 120 J",
             "3) Toplam iş = 20 + 120 = 140 N"]
        for i,t in enumerate(sat): ax.text(1.2,4.95-i*.75,t,fontsize=9,va="center",color="#1a237e" if i>=3 else "#333",style="italic" if i>=3 else "normal")
        ax.set_xlim(-.1,10.1); ax.set_ylim(-.1,5.5); ax.axis("off")
    return (f,(6.0,3.2))
CIZ["P48"]=defter()
o("hata bulma","zor",
"Kaya, defterindeki bir soruyu çözdü; öğretmeni çözümün üç satırında da hata olduğunu söyledi.",
[("Kaya'nın 1. satırdaki hatasını bulunuz ve doğru hesabı yazınız.","Kuvvet yüksekliğe bölünmüştür; çarpılmalıdır: 40 N × 2 m = 80 J.",3,
  "Hatayı doğru gösterip hesabı yazmayan 2 puan; yalnız doğru sonucu yazan 2 puan alır."),
 ("2. satırdaki hatayı açıklayınız ve doğru hesabı yazınız.","Yatay kaydırmada kullanılan kuvvet saksının ağırlığı değil, 10 N'luk itme kuvvetidir: 10 N × 3 m = 30 J.",4,
  "Yanlış kuvvetin kullanıldığını fark edip hesabı yapmayan 2 puan; doğru sonucu gerekçesiz yazan 2 puan alır."),
 ("3. satırdaki hatayı belirtip toplam işi doğru biçimde yazınız.","Birim newton değil joule olmalıdır; toplam iş 80 J + 30 J = 110 J.",3,
  "Yalnız birim hatasını belirten 1 puan; birim hatasını belirtip toplamı Kaya'nın yanlış sayılarıyla yazan 2 puan alır.")],"P48")

# O9
GEM["P49"]=("""Two equal panels side by side showing the same girl in a school uniform at the heavy iron gate of a school garden, side view. Panel 1: she pushes the closed gate with both hands, leaning forward with effort; the gate's lower edge is stuck against a raised paving stone, and the gate stays closed; no motion lines. Panel 2: the paving stone has been removed and lies to the side; she pushes the gate and it swings open away from her; a short curved dashed arrow shows the gate's motion in the direction of her push. No text, letters or numbers; leave an empty band under the panels.""",["1. an","2. an"])
o("neden-sonuç","orta",
"Okul bahçesinin ağır demir kapısını açmaya çalışan Asya'nın iki farklı anı görüntülenmiştir.",
[("Hangi anda Asya kapıya fiziksel anlamda iş yapmıştır? Görüntülerden kanıt göstererek açıklayınız.","2. anda; kapı Asya'nın itme yönünde açılmıştır, yani kuvvet doğrultusunda yer değiştirmiştir. 1. anda kapı taşa takıldığı için kıpırdamamıştır.",4,
  "2. anı seçip kanıt göstermeyen 2 puan; iki anı karşılaştırıp yalnız birini açıklayan 3 puan alır."),
 ("1. anda Asya'nın kapıya yaptığı iş neden sıfırdır?","Asya kuvvet uygulamış ama kapı yer değiştirmemiştir; yer değiştirme olmadan iş yapılmaz.",3,
  "Yalnız 'kapı açılmadı' diyen cevap 2 puan alır."),
 ("Asya kapıyı daha geniş açarak aynı kuvvetle daha uzun bir yol boyunca itseydi kapıya yaptığı iş nasıl değişirdi?","Artardı; kuvvet aynı kalırken kuvvet doğrultusundaki yer değiştirme arttığı için iş artar.",3,
  "'Artar' deyip gerekçe yazmayan 2 puan alır.")],"P49")

# O10
CIZ["P50"]=tbl(["Durum","Kuvvetin yönü","Cismin hareketi"],[["1. Kovayı kuyudan çekmek","Yukarı","Yukarı"],["2. Sırt çantasıyla düz yolda yürümek (çantayı tutan kuvvet)","Yukarı","Yatay"],
 ["3. Kapıyı itip açmak","İleri","İleri"],["4. Kitabı elde hareketsiz tutmak","Yukarı","Hareket yok"],["5. Alışveriş arabasını çekmek","İleri","İleri"]],gen=(6.0,2.3))
o("sınıflandırma","kolay",
"Fen dersinde öğrenciler, günlük yaşamdan beş durumu gözlemleyip kuvvetin yönünü ve cismin hareketini bir matris tabloya kaydetti.",
[("Matris tablodaki verilere göre fiziksel anlamda iş yapılan durumları yazınız.","1, 3 ve 5. durumlar.",3,
  "Üç durumdan ikisini yazan ya da üçünü yazıp yanlış bir durum ekleyen 2 puan; yalnız birini yazan 1 puan alır."),
 ("2. durumda iş yapılmamasının nedenini tablodaki verilere dayanarak açıklayınız.","Çantayı tutan kuvvet yukarı, çantanın hareketi yataydır; cisim kuvvetin doğrultusunda yer değiştirmediği için bu kuvvet iş yapmaz.",4,
  "Yönlerin farklı olduğunu belirtip doğrultu koşuluna değinmeyen 2 puan; yalnız 'yürümek iş değildir' diyen 0 puan alır."),
 ("4. durumu iş yapılan bir duruma dönüştürmek için ne yapılmalıdır?","Kitap yukarı doğru kaldırılmalıdır (örneğin raftan daha yüksek bir rafa konmalıdır); böylece kitap kuvvet yönünde yer değiştirir.",3,
  "Kitabın hareket ettirilmesi gerektiğini söyleyip yönü belirtmeyen 2 puan alır.")],"P50")

# O11
o("hesaplama-karar","zor",
"Bir okulda sınıflar 3. kattadır ve zemin kat ile 3. kat arasındaki yükseklik 9 m'dir. Okul aile birliği, öğrencilerin her gün sırtlarında taşıdıkları çantaların ağırlığını tartışıyor. Ağırlığı 40 N olan bir çanta ile 25 N olan bir çanta karşılaştırılacaktır.",
[("40 N'luk çantayı zemin kattan 3. kata çıkaran öğrencinin çantaya yaptığı işi hesaplayınız.","40 N × 9 m = 360 J.",3,
  "İşlemi doğru kurup birimi yazmayan ya da yanlış yazan 2 puan alır."),
 ("Öğrenci çantasını 25 N'a hafifletirse beş günlük okul haftasında (her gün bir kez çıkış) çantaya yaptığı toplam iş ne kadar azalır?","Günlük fark: (40 − 25) × 9 = 135 J; haftalık azalma 135 × 5 = 675 J.",4,
  "Günlük farkı doğru bulup haftalığa çevirmeyen 2 puan; iki çantanın haftalık işini ayrı ayrı doğru bulup farkı almayan 3 puan alır."),
 ("Öğrenci 3. kattaki koridorda çantasıyla 20 m yürüdüğünde çantaya ek iş yapar mı? Açıklayınız.","Yapmaz; çantayı tutan kuvvet yukarı yönlü, koridordaki hareket yataydır. Çanta kuvvet doğrultusunda yer değiştirmediği için iş yapılmaz.",3,
  "'Yapmaz' deyip doğrultu farkına değinmeyen 1 puan alır.")])

# O12
GEM["P51"]=("""Three equal panels in one row at a bowling alley, side view. Panel 1: a young woman in casual clothes swings a bowling ball forward in her hand just before release; her arm is moving forward; a short dashed arrow beside the ball points forward. Panel 2: the ball rolls alone along the polished wooden lane, halfway to the pins; the woman stands far behind at the line with her arm lowered; nothing touches the ball. Panel 3: the ball hits the front pins; several pins are being knocked backward and flying apart, with small motion lines. No text, letters or numbers; leave an empty band under the panels.""",["1. kare","2. kare","3. kare"])
o("gözlem yorumlama","zor",
"Bovling oynayan Melek'in atışı üç karede görüntülenmiştir.",
[("Melek'in topa fiziksel anlamda iş yaptığı kareyi belirtip açıklayınız.","1. kare; Melek topa ileri doğru kuvvet uygular ve top bu kuvvetin yönünde yer değiştirir.",3,
  "1. kareyi seçip açıklama yapmayan 2 puan alır."),
 ("2. karede top ilerlediği hâlde Melek'in topa iş yapmamasının nedenini açıklayınız.","Top Melek'in elinden çıkmıştır; Melek topa artık kuvvet uygulamaz. Kuvvet olmadan yer değiştirme iş oluşturmaz.",3,
  "Yalnız 'top elden çıktı' diyen ama kuvvetin olmadığını belirtmeyen cevap 2 puan alır."),
 ("3. karede topun lobutlara iş yapıp yapmadığını açıklayınız.","Yapar; top lobutlara çarparak onlara kuvvet uygular ve lobutlar bu kuvvetin yönünde yer değiştirir (devrilip savrulur).",4,
  "'Yapar' deyip yalnız 'lobutlar hareket etti' diyen 2 puan; yalnız 'top çarptı' diyen 1 puan alır.")],"P51")

# O13
CIZ["P52"]=kareli_model([("K",3,4,1)])
o("model-benzetme","orta",
"Kerem'in fiziksel işi kareli kâğıtta dikdörtgenle modellediği çalışma tahtaya asıldı. Modelde dikdörtgenin yatay kenarı yer değiştirmeyi, dikey kenarı kuvveti, alanı ise yapılan işi temsil ediyor. Tahtadaki kâğıtta yalnız K durumu çizilmiş.",
[("K durumundaki kuvveti, yer değiştirmeyi ve yapılan işi yazınız.","Kuvvet 40 N, yer değiştirme 3 m, iş 40 × 3 = 120 J.",3,
  "Kuvveti ve yer değiştirmeyi doğru okuyup işi hesaplamayan 2 puan; birinden birini yanlış okuyup işi buna göre doğru hesaplayan 1 puan alır."),
 ("Aynı işi 6 m'lik yer değiştirmeyle gösteren dikdörtgenin kenarlarını kare sayısıyla belirtiniz. Bu durumda kuvvet kaç newton olur?","Yatay kenar 6 kare, dikey kenar 2 kare; kuvvet 20 N olur (20 × 6 = 120 J).",4,
  "Kuvveti doğru bulup kare sayılarını yazmayan 2 puan; kare sayılarını doğru yazıp kuvveti yazmayan 3 puan alır."),
 ("Modelde iş neden dikdörtgenin çevresiyle değil alanıyla temsil edilir?","İş kuvvet ile yer değiştirmenin çarpımıdır; dikdörtgenin alanı da iki kenarın çarpımıdır. Çevre ise kenarların toplamıdır, işe karşılık gelmez.",3,
  "Yalnız 'iş çarpımdır' diyen 2 puan alır.")],"P52")

# O14 — deney tasarlatan
GEM["P53"]=("""Single scene in a school laboratory, front view: a wooden shelf fixed on the wall at about the chest height of a student; on the floor in front of it, two identical closed cardboard boxes side by side; on the table next to them, a spring scale (force meter), a metre stick and a digital stopwatch. Two students stand ready next to the boxes, one tall and one short. No text, letters or numbers readable anywhere.""",[])
o("deney tasarımı","zor",
"Sınıfta 'Bir kutuyu hızlı kaldıran kişi, yavaş kaldırana göre kutuya daha çok iş yapar.' görüşü ortaya atıldı. İrem bu görüşü sınamak için laboratuvarda bir düzenek hazırladı.",
[("İrem'in sınayacağı görüşü bir hipotez olarak yazınız ve bağımsız, bağımlı değişkenleri belirtiniz.","Hipotez: Kutunun kaldırılma hızı arttıkça kutuya yapılan iş artar. Bağımsız: kaldırma hızı (süresi). Bağımlı: kutuya yapılan iş.",3,
  "Hipotezi yazıp değişkenlerden yalnız birini doğru belirten 2 puan; yalnız değişkenleri yazan 1 puan alır."),
 ("Laboratuvardaki malzemelerle bu hipotezi sınayan bir deneyin adımlarını yazınız; sabit tutulması gerekenleri belirtiniz.","Özdeş kutular aynı rafa kaldırılır; bir öğrenci kutuyu hızlı, öteki yavaş kaldırır, süreler kronometreyle ölçülür. Kutunun ağırlığı dinamometreyle, raf yüksekliği metreyle ölçülür ve iş = ağırlık × yükseklik ile hesaplanır. Sabit: kutu ağırlığı, raf yüksekliği.",4,
  "Hız farkı yaratılıp işin ağırlık × yükseklikle hesaplanacağı yazılmış ama sabit tutulanlar belirtilmemişse 2 puan; yalnız 'biri hızlı biri yavaş kaldırır' diyen 1 puan alır."),
 ("Deneyin sonucunda hipotez desteklenir mi? Nedenini açıklayınız.","Desteklenmez; iki durumda da kuvvet (kutunun ağırlığı) ve yükseklik aynı olduğu için iş eşit çıkar. İş, hıza ya da süreye bağlı değildir.",3,
  "'Desteklenmez' deyip gerekçe yazmayan 1 puan alır.")],"P53")

# O15
CIZ["P54"]=(cubuk(["Pazartesi","Salı","Çarşamba","Perşembe","Cuma"],[9000,6750,0,11250,4500],"Çuvallara yapılan iş (J)",renk="#a1887f",ylim=(0,13000))[0],(6.0,3.0))
o("veri yorumlama","zor",
"Bir değirmende çalışan Hasan, her biri 300 N ağırlığındaki un çuvallarını yerden 1,5 m yükseklikteki kamyon kasasına sabit hızla kaldırıyor. Değirmen sahibi, Hasan'ın bir hafta boyunca çuvallara yaptığı işleri sütun grafiğinde gösterdi.",
[("Bir çuvalı kasaya kaldırırken yapılan işi hesaplayınız ve buna göre Pazartesi günü kaç çuval kaldırıldığını bulunuz.","Bir çuval: 300 N × 1,5 m = 450 J. Pazartesi: 9000 ÷ 450 = 20 çuval.",4,
  "Bir çuvalın işini doğru bulup çuval sayısını hesaplamayan 2 puan; çuval sayısını işlem göstermeden doğru yazan 2 puan alır."),
 ("Çarşamba günü grafikte iş sıfır görünmektedir. Bu durumu açıklayabilecek iki farklı olası neden yazınız.","Hasan o gün hiç çuval kaldırmamış olabilir (izinli olabilir); ya da çuvalları yalnız yerde tutmuş, kaldırmadan beklemiş olabilir; yer değiştirme olmadığı için iş sıfırdır.",3,
  "Tek bir olası neden yazan 2 puan alır; 'Hasan çalıştı ama iş sıfır' çelişkisini açıklamadan bırakan cevap 1 puan alır."),
 ("Cuma günü kasa 3 m yükseklikte olsaydı aynı sayıda çuval için yapılan iş kaç joule olurdu?","Cuma 4500 ÷ 450 = 10 çuval; her çuval için 300 × 3 = 900 J; toplam 9000 J.",3,
  "Yüksekliğin iki katına çıktığını görüp işi iki katına çıkaran (9000 J) ama çuval sayısını yazmayan cevap da tam puan alır; çuval sayısını doğru bulup işi yanlış hesaplayan 1 puan alır.")],"P54")
