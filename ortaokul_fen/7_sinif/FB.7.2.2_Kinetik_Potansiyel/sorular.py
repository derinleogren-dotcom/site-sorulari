KOD="FB.7.2.2"; AD="Enerji çeşitlerinden kinetik ve potansiyel enerjiyi karşılaştırabilme"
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

def cizgi_kirik(x,y,xl,yl,etiket=True,gen=(5.4,3.0)):
    def f(ax):
        ax.plot(x,y,"-o",c="#1565c0")
        if etiket:
            for a,b in zip(x,y): ax.text(a,b+max(y)*.04,f"{b:g}",ha="center",fontsize=9)
        ax.set_xticks(x); ax.set_ylim(0,max(y)*1.18); ax.set_xlabel(xl); ax.set_ylabel(yl); ax.grid(alpha=.3)
        ax.spines[["top","right"]].set_visible(False)
    return (f,gen)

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


# ---------------------------------------------------------------- bu kazanıma özgü çizimler
def raflar(liste,gen=None):
    """liste: (et, h (m), kütle yazısı)"""
    def f(ax):
        n=len(liste); ax.plot([-.6,n*2.0],[0,0],c="#555",lw=2)
        for i,(e,h,m) in enumerate(liste):
            x=i*2.0+.5
            if h>0:
                ax.plot([x-.55,x+.55],[h,h],c="#795548",lw=4); ax.plot([x+.5,x+.5],[0,h],c="#a1887f",lw=1.5)
                ax.annotate("",(x-.7,h),(x-.7,0),arrowprops=dict(arrowstyle="<->",color="#666")); ax.text(x-.78,h/2,f"{h:g} m".replace(".",","),ha="right",va="center",fontsize=9,color="#333")
            ax.add_patch(Circle((x,h+.25),.25,fc="#90caf9",ec="#1565c0",lw=1.2))
            ax.text(x+.32,h+.32,m,ha="left",va="bottom",fontsize=9,weight="bold")
            ax.text(x,-.3,e,ha="center",va="top",fontsize=11,weight="bold")
        ax.set_xlim(-1.5,n*2.0); ax.set_ylim(-.8,max(c[1] for c in liste)+1.0); ax.set_aspect("equal"); ax.axis("off")
    return (f,gen or (min(1.5*len(liste)+.8,6),2.8))

def arabalar(liste,gen=None):
    """liste: (et, kütle yazısı, hız yazısı, ok uzunluğu)"""
    def f(ax):
        for i,(e,m,v,L) in enumerate(liste):
            y=-i*1.4
            ax.plot([-.3,5.6],[y-.05,y-.05],c="#777",lw=1.5)
            ax.add_patch(Rectangle((0,y+.15),1.5,.5,fc="#ef9a9a",ec="#b71c1c")); ax.add_patch(Rectangle((.3,y+.65),.85,.32,fc="#ef9a9a",ec="#b71c1c"))
            for wx in (.3,1.2): ax.add_patch(Circle((wx,y+.12),.13,fc="#333"))
            ax.text(.75,y+.4,m,ha="center",va="center",fontsize=9,weight="bold")
            ax.text(-.5,y+.4,e,ha="right",va="center",fontsize=12,weight="bold")
            if L>0: ax.annotate("",(1.7+L,y+.4),(1.7,y+.4),arrowprops=dict(arrowstyle="-|>",lw=2,color="#2e7d32")); ax.text(1.7+L/2,y+.6,v,ha="center",fontsize=9.5,color="#2e7d32")
            else: ax.text(2.0,y+.4,v,va="center",fontsize=9.5,color="#555")
        ax.set_xlim(-1.1,5.8); ax.set_ylim(-1.4*(len(liste)-1)-.4,1.3); ax.set_aspect("equal"); ax.axis("off")
    return (f,gen or (4.6,1.0+1.05*len(liste)))

def venn(sol,orta,sag,b1,b2):
    def f(ax):
        ax.set_xlim(-3.8,3.8); ax.set_ylim(-2.3,2.6); ax.set_aspect("equal"); ax.axis("off")
        ax.add_patch(mp.Circle((-1.0,0),2.05,fc="#bbdefb",ec="#1565c0",alpha=.55,lw=1.5))
        ax.add_patch(mp.Circle((1.0,0),2.05,fc="#ffe0b2",ec="#e65100",alpha=.55,lw=1.5))
        ax.text(-1.8,2.25,b1,ha="center",fontsize=10,weight="bold"); ax.text(1.8,2.25,b2,ha="center",fontsize=10,weight="bold")
        for xs,L in ((-1.95,sol),(0,orta),(1.95,sag)):
            n=len(L); 
            for i,t in enumerate(L): ax.text(xs,(n-1)*.5-i*1.0,t,ha="center",va="center",fontsize=9,linespacing=1.1)
    return (f,(6.0,3.9))

def enerji_kartlari(kart):
    """kart: (et, kinetik 0-3, potansiyel 0-3)"""
    def f(ax):
        for i,(e,k,p) in enumerate(kart):
            x0=i*2.6
            ax.add_patch(mp.FancyBboxPatch((x0,0),2.3,3.0,boxstyle="round,pad=.05",fc="#fafafa",ec="#607d8b"))
            ax.text(x0+1.15,2.7,e,ha="center",fontsize=11,weight="bold")
            for j,(ad,v,c) in enumerate((("Kinetik",k,"#ef6c00"),("Potansiyel",p,"#1565c0"))):
                xb=x0+.4+j*.95
                for s in range(3): ax.add_patch(Rectangle((xb,.3+s*.65),.6,.5,fc=c if s<v else "white",ec="#555",lw=.8))
        ax.add_patch(Rectangle((0,3.45),.4,.3,fc="#ef6c00",ec="#555")); ax.text(.5,3.6,"Kinetik enerji",va="center",fontsize=9)
        ax.add_patch(Rectangle((4.2,3.45),.4,.3,fc="#1565c0",ec="#555")); ax.text(4.7,3.6,"Çekim potansiyel enerjisi",va="center",fontsize=9)
        ax.set_xlim(-.2,len(kart)*2.6); ax.set_ylim(-.15,3.9); ax.set_aspect("equal"); ax.axis("off")
    return (f,(6.0,2.0))

def iki_yay_grafik():
    def f(ax):
        x=[0,1,2,3,4]
        ax.plot(x,[0,20,40,60,80],"-o",c="#2e7d32",label="A yayı"); ax.plot(x,[0,35,70,105,140],"-s",c="#6a1b9a",label="B yayı")
        ax.set_xticks(x); ax.set_ylim(0,155); ax.set_xlabel("Yayın sıkıştırılma miktarı (cm)"); ax.set_ylabel("Topun çıktığı yükseklik (cm)")
        ax.grid(alpha=.35); ax.legend(fontsize=9); ax.spines[["top","right"]].set_visible(False)
    return (f,(5.4,3.0))

def g2(c,gen): return (c[0],gen)

# ================================================================ TEST
# 1
CIZ["P01"]=arabalar([("K","1000 kg","20 km/h",1.2),("L","1000 kg","50 km/h",3.0)])
q("karşılaştırma","görselli","kolay",
"Bir sürücü kursunda iki özdeş otomobil, düz bir pistte farklı hızlarla ilerliyor. Eğitmen otomobillerin kütlelerini ve hızlarını şemaya işledi.\n\n**Şemadaki bilgilere göre hangi otomobilin kinetik enerjisi daha büyüktür?**",
["L; kütleleri eşitken hızı daha büyüktür.","K; hızı daha küçük olduğu için enerjisini korur.","İkisininki eşittir; kütleleri aynıdır.","L; pistte daha önde gittiği için."],
[None,"Kinetik enerji hız azaldıkça azalır; daha yavaş giden otomobilin kinetik enerjisi daha küçüktür.","Kinetik enerji yalnız kütleye değil hıza da bağlıdır.","Kinetik enerji cismin konumuna değil, kütlesine ve hızına bağlıdır."],
"Şemada iki otomobilin kütlesi de 1000 kg'dır; K 20 km/h, L 50 km/h hızla gitmektedir. Kütleleri eşit olan cisimlerden hızı büyük olanın kinetik enerjisi daha büyüktür; bu nedenle L'nin kinetik enerjisi büyüktür. 'İkisininki eşittir' çeldiricisi, kinetik enerjinin yalnız kütleye bağlı olduğunu sanan öğrenciyi yakalar.")

# 2
GEM["P02"]=("""Four equal square panels in one row, each with a thin grey border, scenes in a school playground. Panel 1: a child sits completely still at the very top of a tall slide, holding the side rails, not yet sliding. Panel 2: a boy runs fast across the flat ground of the playground, with small motion lines behind him. Panel 3: a girl stands on the ground holding a toy bow with the string pulled far back and the arrow ready, not yet released. Panel 4: a bicycle stands parked on its kickstand on the flat ground; nobody touches it. No text, letters or numbers; leave an empty band under the panels.""",["1","2","3","4"])
q("sınıflandırma","görselli","kolay",
"Beden eğitimi öğretmeni, okul bahçesinde fotoğrafladığı dört kareyi fen dersinde kullandı. Öğrencilerden yerden yüksekliği yerdeki konum kabul etmelerini istedi.\n\n**Fotoğraflardan hangisinde kişi ya da cisim yalnız hareketinden kaynaklanan bir enerjiye sahiptir?**",
["2","1","3","4"],
[None,"Kaydırağın tepesinde hareketsiz oturan çocuk yüksekte olduğu için potansiyel enerjiye sahiptir; kinetik enerjisi yoktur.","Gerilmiş yay esneklik potansiyel enerjisine sahiptir; ok henüz hareket etmemektedir.","Yerde park hâlindeki bisiklet hareket etmez ve yüksekte değildir."],
"Hareketinden dolayı sahip olunan enerji kinetik enerjidir. 2. karedeki çocuk düz zeminde koşmaktadır; hareketlidir ama yerden yüksekte değildir, bu yüzden yalnız kinetik enerjiye sahiptir. 1. kare en güçlü çeldiricidir; kaydırağın tepesindeki çocuğun enerjisi hareketinden değil konumundan (yükseklikten) kaynaklanır.")

# 3
CIZ["P03"]=tbl(["Cisim","Hareket ediyor mu?","Yerden yüksekte mi?","Esnemiş ya da sıkışmış mı?"],
 [["K: Düz yolda giden bisiklet","Evet","Hayır","Hayır"],["L: Raftaki vazo","Hayır","Evet","Hayır"],["M: Gökyüzünde uçan kuş","Evet","Evet","Hayır"],
  ["N: Gerilmiş lastik","Hayır","Hayır","Evet"],["P: Yerdeki taş","Hayır","Hayır","Hayır"]],gen=(6.0,2.2))
q("veri yorumlama","görselli","orta",
"Fen kulübü, beş cisim hakkındaki gözlemlerini bir matris tabloya kaydetti. Yükseklik için yer, başlangıç düzeyi kabul edildi.\n\n**Matris tablodaki kayıtlara göre hem kinetik hem çekim potansiyel enerjisine sahip olan cisim hangisidir?**",
["M","K","L","N"],
[None,"Bisiklet hareketlidir ama yerden yüksekte değildir; yalnız kinetik enerjisi vardır.","Raftaki vazo yüksekte durur ama hareket etmez; yalnız çekim potansiyel enerjisi vardır.","Gerilmiş lastiğin esneklik potansiyel enerjisi vardır; hareket etmez ve yüksekte değildir."],
"Kinetik enerji için cisim hareket etmeli, çekim potansiyel enerjisi için yerden yüksekte olmalıdır. Tabloda iki sütunu da 'Evet' olan tek cisim M'dir: uçan kuş hem hareketlidir hem yerden yüksektedir. L en güçlü çeldiricidir; vazonun yalnız konumundan kaynaklanan enerjisi vardır, hareket etmediği için kinetik enerjisi yoktur.")

# 4
CIZ["P04"]=raflar([("K",1,"2 kg"),("L",2,"2 kg"),("M",2,"4 kg"),("N",3,"4 kg")],gen=(6.0,2.8))
q("deney tasarımı","görselli","kolay",
"Zehra, çekim potansiyel enerjisinin yüksekliğe bağlı olup olmadığını araştırmak istiyor. Laboratuvardaki dört topun kütlelerini ve bulundukları rafların yüksekliklerini şemaya işledi.\n\n**Zehra, şemadaki toplardan hangi ikisini karşılaştırmalıdır?**",
["K ve L","L ve M","K ve N","M ve L"],
[None,"L ve M aynı yüksekliktedir, kütleleri farklıdır; bu ikili kütlenin etkisini gösterir.","K ve N'de hem kütle hem yükseklik farklıdır; sonuç hangi değişkene bağlanacağı belirsizdir.","M ve L aynı yükseklikte olduğundan yüksekliğin etkisini göstermez."],
"Yüksekliğin etkisini görmek için kütleleri eşit, yükseklikleri farklı iki top seçilmelidir. Şemada K (1 m) ve L (2 m) toplarının ikisi de 2 kg'dır; tek fark yüksekliktir. 'L ve M' en güçlü çeldiricidir; orada yükseklik aynı, kütle farklıdır ve kütlenin etkisi incelenir.")

# 5
GEM["P05"]=("""Single wide landscape scene, side view, flat textbook style: a large concrete dam wall in the middle holds back a big lake on the left side; the lake surface is high, near the top of the dam. On the right side, far below, a narrow river flows out from the bottom of the dam through a small opening and continues through a valley. A small power station building sits at the base of the dam on the right. Mountains in the background. No people. No text, letters or numbers.""",[])
q("neden-sonuç","görselli","kolay",
"Mühendislik gezisinde öğrenciler bir barajı inceledi. Rehber, suyun barajın arkasında yüksekte biriktirildiğini ve barajın dibindeki santrale doğru akıtıldığını anlattı.\n\n**Barajın arkasında biriken suyun enerji depolamasının nedeni nedir?**",
["Su yerden yüksekte tutulduğu için çekim potansiyel enerjisine sahiptir.",
 "Su gölde hareketsiz durduğu için kinetik enerjisi en büyüktür.",
 "Su sıkıştırıldığı için esneklik potansiyel enerjisine sahiptir.",
 "Suyun enerjisi yalnız santrale ulaştığında oluşur."],
[None,"Hareketsiz cismin kinetik enerjisi yoktur; kinetik enerji hareketten kaynaklanır.","Göldeki su sıkıştırılmış ya da esnetilmiş bir cisim değildir.","Su, santrale ulaşmadan önce de yüksekteki konumu nedeniyle enerjiye sahiptir."],
"Barajın arkasındaki göl, nehrin aktığı vadinin çok üstündedir. Yerden yüksekte bulunan cisimler konumlarından dolayı çekim potansiyel enerjisine sahiptir; baraj suyu yüksekte tutarak bu enerjiyi depolar. 'Hareketsiz durduğu için kinetik enerjisi en büyüktür' çeldiricisi, hareket ile kinetik enerji arasındaki ilişkiyi ters kuran öğrenciyi yakalar.")

# 6
CIZ["P06"]=yay_ciz([("K","normal",""),("L","sikisik","2 cm sıkışık"),("M","cok_sikisik","4 cm sıkışık")])
q("karşılaştırma","görselli","orta",
"Bir oyuncak tasarımcısı, özdeş üç yayın önüne birer tahta blok koyup yayları farklı miktarlarda sıkıştırdı. Kesikli çizgi yayların serbest uzunluğunu göstermektedir.\n\n**Şemadaki yayların esneklik potansiyel enerjileri için hangisi doğrudur?**",
["K'nin esneklik potansiyel enerjisi yoktur, en büyük enerji M'dedir.","Üç yayın esneklik potansiyel enerjisi eşittir.",
 "K'nin enerjisi en büyüktür; çünkü en uzun yaydır.","M'nin enerjisi en küçüktür; çünkü en kısa yaydır."],
[None,"Yaylar özdeş olsa da farklı miktarlarda sıkışmıştır; enerjileri de farklıdır.","K serbest uzunluğundadır; esnemediği ve sıkışmadığı için esneklik potansiyel enerjisi yoktur.","Yay ne kadar çok sıkışırsa o kadar çok enerji depolar; en kısa olan M en çok sıkışandır."],
"Esneklik potansiyel enerjisi, esnek bir cismin sıkışması ya da gerilmesiyle depolanır ve sıkışma miktarı arttıkça artar. K kesikli çizgiye kadar uzanır; sıkışmamıştır, bu yüzden esneklik potansiyel enerjisi yoktur. M, 4 cm ile en çok sıkışan yaydır. 'K'nin enerjisi en büyüktür' çeldiricisi, uzunluğu enerjiyle karıştıran öğrenciyi yakalar.")

# 7
q("görüş değerlendirme","bağlam","kolay",
"Ders sırasında masanın üstünde duran bir elma hakkında öğrenciler şu görüşleri bildirdi:\nAsli: Elma hareket etmediği için hiç enerjisi yoktur.\nTaylan: Elma, yere göre yüksekte olduğu için çekim potansiyel enerjisine sahiptir.\nGizem: Elmanın kinetik enerjisi, potansiyel enerjisinden büyüktür.\nUfuk: Elma yuvarlak olduğu için esneklik potansiyel enerjisi vardır.\n\n**Yer, başlangıç düzeyi kabul edildiğinde hangi öğrencinin görüşü doğrudur?**",
["Taylan","Asli","Gizem","Ufuk"],
[None,"Hareketsiz cisimlerin kinetik enerjisi yoktur ama konumlarından dolayı potansiyel enerjileri olabilir.","Elma hareket etmediği için kinetik enerjisi sıfırdır.","Esneklik potansiyel enerjisi biçimin yuvarlak olmasından değil, sıkışma ya da gerilmeden kaynaklanır."],
"Masadaki elma yere göre yüksektedir; bu konum nedeniyle çekim potansiyel enerjisine sahiptir. Elma hareket etmediğinden kinetik enerjisi yoktur, sıkışmış ya da gerilmiş de değildir. Asli'nin görüşü en güçlü çeldiricidir; 'duran cismin enerjisi olmaz' yanılgısı potansiyel enerjiyi gözden kaçırır.")

# 8
CIZ["P07"]=g2(cubuk(["0,5 m","1 m","1,5 m","2 m"],[1.2,2.3,3.5,4.6],"Kumda oluşan çukurun derinliği (cm)",renk="#ffcc80",ylim=(0,5.5)),(5.0,3.0))
q("deney yorumlama","grafikli","orta",
"Bir laboratuvar çalışmasında aynı demir bilye, kum havuzuna farklı yüksekliklerden bırakıldı. Bilyenin kumda açtığı çukurun derinliği, bilyenin bırakıldığı andaki çekim potansiyel enerjisinin göstergesi olarak kullanıldı. Sütun grafiğinin altındaki değerler bırakma yüksekliklerini göstermektedir.\n\n**Grafikteki verilerden hangi sonuç çıkarılabilir?**",
["Bilye daha yüksekten bırakıldıkça çekim potansiyel enerjisi artmıştır.","Bilyenin kütlesi arttıkça potansiyel enerjisi artmıştır.",
 "Yükseklik, potansiyel enerjiyi etkilememiştir.","Bilye daha alçaktan bırakıldıkça daha derin çukur açmıştır."],
[None,"Deneyde aynı bilye kullanılmıştır; kütle değiştirilmemiştir.","Yükseklik arttıkça derinlik 1,2 cm'den 4,6 cm'ye çıkmıştır; etki açıktır.","Grafikte en derin çukur en yüksekten (2 m) bırakmada oluşmuştur."],
"Grafikte bırakma yüksekliği 0,5 m'den 2 m'ye çıktıkça çukur derinliği 1,2 cm'den 4,6 cm'ye artmıştır. Aynı bilye kullanıldığı için bu artış yalnız yüksekliğe bağlanabilir: daha yüksekteki bilyenin çekim potansiyel enerjisi daha büyüktür. 'Kütle arttıkça' çeldiricisi, deneyde sabit tutulan değişkeni değişmiş sanan öğrenciyi yakalar.")

# 9
CIZ["P08"]=tbl(["Bilye","Kütle (g)","Bırakma yüksekliği (m)","Çukur derinliği (cm)"],[["Cam","20","1","1,1"],["Çelik","60","1","2,8"],["Kurşun","120","1","4,9"]],gen=(5.4,1.6))
q("hipotez sınama","görselli","orta",
"Volkan, 'Aynı yükseklikteki cisimlerden kütlesi büyük olanın çekim potansiyel enerjisi daha büyüktür.' hipotezini sınamak için üç bilyeyi kum havuzuna bıraktı ve sonuçları tabloya yazdı.\n\n**Volkan'ın tablosu, hipotezi için ne göstermektedir?**",
["Hipotezi destekler; kütle arttıkça aynı yükseklikten bırakılan bilyenin açtığı çukur derinleşmiştir.",
 "Hipotezi desteklemez; bilyeler farklı maddelerden yapıldığı için sonuç değerlendirilemez.",
 "Hipotezi destekler; yükseklik arttıkça çukur derinleşmiştir.",
 "Hipotezi desteklemez; en hafif bilye en derin çukuru açmıştır."],
[None,"Bilyelerin maddesi farklıdır ama hipotez kütleyle ilgilidir; kütle farkı bu maddelerle sağlanmıştır.","Bu deneyde yükseklik 1 m'de sabittir; değişen kütledir.","Tabloya göre en derin çukuru en ağır olan kurşun bilye açmıştır."],
"Tabloda üç bilye de 1 m'den bırakılmıştır; yükseklik sabittir. Kütle 20 g'dan 120 g'a çıktıkça çukur derinliği 1,1 cm'den 4,9 cm'ye artmıştır. Bu, aynı yükseklikte kütlesi büyük olan cismin çekim potansiyel enerjisinin daha büyük olduğunu gösterir ve hipotezi destekler. 'Yükseklik arttıkça' çeldiricisi, sabit tutulan değişkeni değişen sanan öğrenciyi yakalar.")

# 10
GEM["P09"]=("""Two equal panels side by side, side view, in a carpentry workshop. In both panels a carpenter's hand holds the same hammer above the same nail standing upright in a wooden board on a workbench; only the height of the hammer head differs. Panel 1: the hammer head is held a short distance (about one hand-width) above the nail head. Panel 2: the hammer head is raised high, about three times higher than in panel 1, above the same nail. A faint dashed vertical line from the nail head up to the hammer head in each panel. No text, letters or numbers; leave an empty band under the panels.""",["1. konum","2. konum"])
q("varsayım","görselli","orta",
"Marangoz Necati, çiviyi tahtaya çakmadan önce çekici iki farklı konumda tutuyor. Her iki konumda da çekici serbest bırakıp çivinin üstüne düşürecek.\n\n**Çekiç 2. konumdan bırakılırsa 1. konuma göre ne olması beklenir?**",
["Çekicin çekim potansiyel enerjisi daha büyük olduğu için çivi tahtaya daha çok girer.",
 "Çekicin kütlesi arttığı için çivi tahtaya daha çok girer.",
 "Çekiç daha uzun yol aldığı için enerjisi azalır ve çivi daha az girer.",
 "Yükseklik çekicin enerjisini değiştirmediği için çivi aynı miktarda girer."],
[None,"Aynı çekiç kullanılmaktadır; çekicin kütlesi değişmez.","Daha yüksekteki çekicin çekim potansiyel enerjisi daha büyüktür; enerji azalmaz.","Çekim potansiyel enerjisi yüksekliğe bağlıdır; yükseklik arttıkça artar."],
"2. konumda çekiç başı çivinin çok daha yukarısındadır. Kütlesi aynı olan bir cismin yüksekliği arttıkça çekim potansiyel enerjisi artar; bu nedenle 2. konumdan bırakılan çekiç çiviyi tahtaya daha fazla sokar. 'Yükseklik enerjiyi değiştirmez' çeldiricisi, potansiyel enerjinin yüksekliğe bağlı olduğunu bilmeyen öğrenciyi yakalar.")

# 11
q("öncüllü çıkarım","öncüllü","kolay",
"Fen öğretmeni Burcu Hanım, kinetik ve potansiyel enerjinin benzer özelliklerini listelemek için tahtaya şu bilgileri yazdı:\nI. İkisinin de birimi joule'dür.\nII. Kinetik enerji ve çekim potansiyel enerjisi cismin kütlesine bağlıdır.\nIII. Hareketsiz duran bir cismin kinetik enerjisi vardır.\n\n**Tahtadaki bilgilerden hangileri doğrudur?**",
ONC,
["II de doğrudur; iki enerji türü de kütle arttıkça artar.",None,"III yanlıştır; hareketsiz cismin kinetik enerjisi yoktur.","III yanlıştır; I ise doğrudur."],
"Kinetik ve potansiyel enerji, enerjinin iki türüdür ve ikisinin de birimi joule'dür (I). Kinetik enerji kütle ve hıza, çekim potansiyel enerjisi kütle ve yüksekliğe bağlıdır; kütle ikisinde de ortak etkendir (II). Kinetik enerji hareketten kaynaklandığı için hareketsiz cismin kinetik enerjisi yoktur (III yanlış). 'I ve III' çeldiricisi, duran cisimlerin de kinetik enerjisi olduğunu sanan öğrenciyi yakalar.",sira=True,dogru="I ve II")

# 12
CIZ["P10"]=venn(["Hareketten\nkaynaklanır","Duran cisimde\nsıfırdır"],["Birimi\njoule'dür","Kütleye\nbağlıdır","Yükseklikle\nartar"],["Konumdan ya da\nbiçim\ndeğişikliğinden\nkaynaklanır"],"Kinetik enerji","Potansiyel enerji")
q("hata bulma","görselli","zor",
"İlayda, kinetik ve potansiyel enerjinin benzer ve farklı özelliklerini bir Venn şemasına yerleştirdi. Öğretmeni, ortak bölgeye yazılan özelliklerden birinin yanlış yerde olduğunu söyledi.\n\n**İlayda'nın şemasındaki hatalı özellik hangisidir ve nereye yazılmalıdır?**",
["'Yükseklikle artar'; yalnız potansiyel enerji bölümüne yazılmalıdır.",
 "'Birimi joule'dür'; yalnız kinetik enerji bölümüne yazılmalıdır.",
 "'Kütleye bağlıdır'; yalnız potansiyel enerji bölümüne yazılmalıdır.",
 "'Kütleye bağlıdır'; yalnız kinetik enerji bölümüne yazılmalıdır."],
[None,"İki enerji türünün de birimi joule'dür; ortak bölgede doğru yerdedir.","Kinetik enerji de kütleye bağlıdır; bu özellik ortak bölgede doğru yerdedir.","Çekim potansiyel enerjisi de kütleye bağlıdır; ortak bölgeden çıkarılmamalıdır."],
"Şemanın ortak bölgesinde üç özellik vardır. 'Birimi joule'dür' ve 'Kütleye bağlıdır' iki enerji türü için de doğrudur. 'Yükseklikle artar' ise yalnız çekim potansiyel enerjisinin özelliğidir; kinetik enerji yüksekliğe değil hıza bağlıdır. Bu özellik potansiyel enerji bölümüne taşınmalıdır. 'Kütleye bağlıdır' çeldiricileri, kütlenin yalnız bir enerji türünü etkilediğini sanan öğrenciyi yakalar.")

# 13
GEM["P11"]=("""Three equal panels in one row at an outdoor skate park, side view, showing the same teenage skateboarder in helmet and pads on a U-shaped ramp. Panel 1: the skater stands completely still on his board on the flat platform at the top edge of the ramp, holding the railing, not yet moving. Panel 2: the skater is rolling down the curved slope, halfway down, with motion lines behind him. Panel 3: the skater rolls fast across the flat bottom of the ramp, with long motion lines. No text, letters or numbers; leave an empty band under the panels.""",["1. kare","2. kare","3. kare"])
q("karşılaştırma","görselli","orta",
"Kaykay parkındaki Tuna'nın üç anı görüntülenmiştir. Rampanın en alt düzlüğü başlangıç düzeyi kabul edilmektedir.\n\n**Karelere göre Tuna'nın kinetik enerjisinin olmadığı ve çekim potansiyel enerjisinin olmadığı anlar sırasıyla hangileridir?**",
["1. kare – 3. kare","3. kare – 1. kare","2. kare – 3. kare","1. kare – 2. kare"],
[None,"Sıra ters verilmiştir; 3. karede Tuna hızla hareket etmektedir.","2. karede Tuna yokuştan inerken hareketlidir; kinetik enerjisi vardır.","2. karede Tuna rampanın ortasındadır, alt düzlükten yüksektedir; potansiyel enerjisi vardır."],
"1. karede Tuna rampanın tepesinde hareketsiz durduğu için kinetik enerjisi yoktur, yüksekte olduğu için potansiyel enerjisi vardır. 3. karede Tuna başlangıç düzeyi olan alt düzlükte hızla ilerlediği için kinetik enerjisi vardır, çekim potansiyel enerjisi yoktur. 2. karede iki enerji de vardır. 'Ters sıra' çeldiricisi, hareket ile konum kavramlarını karıştıran öğrenciyi yakalar.")

# 14
CIZ["P12"]=cizgi_kirik([1,2,3,4,5],[3,12,27,48,75],"Arabanın çarpma hızı (m/s)","Bloğun kayma uzaklığı (cm)",gen=(5.4,3.0))
q("hipotez sınama","grafikli","orta",
"Melih, 'Bir cismin hızı arttıkça kinetik enerjisi de artar.' hipotezini sınamak için aynı oyuncak arabayı farklı hızlarla bir tahta bloğa çarptırdı. Bloğun kayma uzaklığını, arabanın kinetik enerjisinin göstergesi olarak kullandı.\n\n**Melih'in grafiği hipotez için ne göstermektedir?**",
["Hipotezi destekler; çarpma hızı arttıkça blok daha uzağa kaymıştır.",
 "Hipotezi desteklemez; blok her seferinde aynı uzaklığa kaymıştır.",
 "Hipotezi destekler; arabanın kütlesi arttıkça blok daha uzağa kaymıştır.",
 "Hipotez sınanamaz; çünkü deneyde hep aynı araba kullanılmıştır."],
[None,"Kayma uzaklığı 3 cm'den 75 cm'ye çıkmıştır; uzaklık değişmiştir.","Deneyde aynı araba kullanılmıştır; kütle değişmemiştir.","Aynı arabanın kullanılması kütleyi sabit tutar; hızın etkisini ayırmak için gereklidir."],
"Grafikte araba 1 m/s hızla çarptığında blok 3 cm, 5 m/s hızla çarptığında 75 cm kaymıştır. Aynı araba kullanıldığı için kütle sabittir; bloğun daha uzağa kayması, hız arttıkça arabanın kinetik enerjisinin arttığını gösterir. 'Sınanamaz' çeldiricisi, kontrol değişkenini deneyin eksiği sanan öğrenciyi yakalar.")

# 15
CIZ["P13"]=kartlar([("K","Topu farklı yüksekliklerden kum havuzuna bırakmak"),("L","Kumu düzleyip yüzeyini pürüzsüz hâle getirmek"),
                    ("M","Çukurların derinliklerini cetvelle ölçüp tabloya yazmak"),("N","Yükseklik arttıkça çukurun nasıl değiştiğine karar vermek")])
q("süreç sıralama","görselli","kolay",
"Okulun bilim şenliğinde Cansu, çekim potansiyel enerjisinin yüksekliğe bağlılığını gösteren bir deney yapacak. Deney adımlarını kartlara yazdı ama kartlar karıştı.\n\n**Cansu'nun kartları hangi sırayla uygulaması gerekir?**",
["L - K - M - N","K - L - M - N","L - M - K - N","L - K - N - M"],
[None,"Kum düzlenmeden bırakılan topun açtığı çukur doğru ölçülemez.","Çukurlar, top bırakılmadan ölçülemez.","Karar, ölçümler tabloya yazıldıktan sonra verilir."],
"Önce kum düzlenir (L), sonra top farklı yüksekliklerden bırakılır (K). Oluşan çukurların derinlikleri ölçülüp tabloya yazılır (M) ve en son verilerden sonuç çıkarılır (N). 'L - K - N - M' çeldiricisi, ölçüm yapmadan sonuca varmaya çalışan öğrenciyi yakalar.")

# 16
GEM["P14"]=("""Four equal square panels in one row, each with a thin grey border, each showing one toy or object on a plain white table, side view. Panel 1: a wooden slingshot held by a child's hand with the rubber band pulled far back holding a small soft ball. Panel 2: a closed jack-in-the-box toy with the lid latched shut; a cut-away window on its side shows the coiled spring squeezed tightly inside. Panel 3: a wind-up toy car with its large key turned; a cut-away window shows a tightly wound flat spiral spring. Panel 4: a soft sponge ball simply lying on the table, round and not squeezed by anything. No text, letters or numbers; leave an empty band under the panels.""",["1","2","3","4"])
q("olumsuz kök","görselli","orta",
"Bir oyuncakçı vitrininde dört oyuncak fotoğraflandı. Fen öğretmeni, fotoğrafları esneklik potansiyel enerjisi konusunda kullandı.\n\n**Hangi fotoğraftaki cisimde esneklik potansiyel enerjisi <u>yoktur</u>?**",
["4","1","2","3"],
[None,"Sapanın lastiği gerilmiştir; gerilen esnek cisim esneklik potansiyel enerjisi depolar.","Kutunun içindeki yay sıkıştırılmıştır; enerji depolar.","Kurulmuş oyuncağın içindeki yay sıkıca sarılmıştır; enerji depolar."],
"Esneklik potansiyel enerjisi, esnek bir cismin gerilmesi, sıkıştırılması ya da bükülmesiyle depolanır. 4. fotoğraftaki sünger top esnek bir cisimdir ama hiçbir şey onu sıkıştırmadığı için biçimi değişmemiştir; esneklik potansiyel enerjisi yoktur. Çeldiriciler, cismin esnek olmasının tek başına enerji depolamak için yeterli olduğunu düşünen öğrenciyi yakalar.")

# 17
CIZ["P15"]=arabalar([("K","800 kg","60 km/h",2.4),("L","1600 kg","30 km/h",1.2),("M","1600 kg","60 km/h",2.4)])
q("deney tasarımı","görselli","orta",
"Trafik güvenliği dersinde öğretmen, üç aracın kütlelerini ve hızlarını şemada gösterdi. Öğrencilerden kinetik enerjinin kütleye bağlı olduğunu gösterecek iki aracı seçmelerini istedi.\n\n**Öğrenciler şemadaki hangi iki aracı seçmelidir?**",
["K ve M","K ve L","L ve M","Üç araç da gereklidir."],
[None,"K ve L'de hem kütle hem hız farklıdır; etki ayrılamaz.","L ve M'nin kütleleri aynıdır, hızları farklıdır; bu ikili hızın etkisini gösterir.","Kütlenin etkisini görmek için yalnız kütlesi farklı, hızı aynı iki araç yeterlidir."],
"Kütlenin etkisini göstermek için hızları eşit, kütleleri farklı iki araç karşılaştırılmalıdır. K ve M'nin hızları 60 km/h'tir; kütleleri 800 kg ve 1600 kg'dır. 'L ve M' en güçlü çeldiricidir; bu ikilide kütle sabit, hız farklı olduğundan hızın etkisi incelenir.")

# 18
CIZ["P16"]=tbl(["No","İfade","Ozan'ın cevabı"],
 [["1","Uçan bir uçağın hem kinetik hem çekim potansiyel enerjisi vardır.","D"],["2","Sıkıştırılmış yay esneklik potansiyel enerjisi depolar.","D"],
  ["3","Aynı hızla giden kamyonun kinetik enerjisi bisikletinkinden küçüktür.","D"],["4","Raftaki bir kitap daha yüksek rafa konursa potansiyel enerjisi artar.","Y"],
  ["5","Kinetik enerji cismin hareketinden kaynaklanır.","D"]],gen=(6.0,2.3))
q("D-Y değerlendirme","görselli","zor",
"Ozan, kinetik ve potansiyel enerji ile ilgili beş ifadeyi doğru (D) ya da yanlış (Y) olarak değerlendirip tabloya yazdı.\n\n**Ozan'ın hangi ifadeleri yanlış değerlendirdiği tablodan anlaşılmaktadır?**",
["3 ve 4","Yalnız 3","Yalnız 4","1 ve 3"],
[None,"4. ifade doğrudur; Ozan'ın Y demesi de hatalıdır.","3. ifade yanlıştır; Ozan'ın D demesi de hatalıdır.","1. ifade doğrudur; uçak hem hareketli hem yüksektedir."],
"3. ifade yanlıştır: aynı hızla giden kamyonun kütlesi daha büyük olduğu için kinetik enerjisi bisikletinkinden büyüktür; Ozan D demiştir. 4. ifade doğrudur: yükseklik arttıkça çekim potansiyel enerjisi artar; Ozan Y demiştir. Diğer ifadeler doğru ve D işaretlidir. 'Yalnız 3' çeldiricisi, Y işaretli satırın da hatalı olabileceğini gözden kaçırır.")

# 19
q("varsayım","bağlam","zor",
"Bir alışveriş merkezindeki asansör, içindeki yolcularla birlikte sabit hızla yukarı çıkıyor. Zemin kat başlangıç düzeyi kabul ediliyor.\n\n**Asansör aynı yolcularla aynı sabit hızla aşağı insaydı yolcuların enerjileri yolculuk boyunca nasıl değişirdi?**",
["Kinetik enerjileri değişmez, çekim potansiyel enerjileri azalırdı.","Kinetik enerjileri azalır, çekim potansiyel enerjileri artardı.",
 "İki enerji de değişmezdi.","Kinetik enerjileri artar, çekim potansiyel enerjileri değişmezdi."],
[None,"Hız sabit olduğu için kinetik enerji değişmez; aşağı inildiği için potansiyel enerji azalır.","Yükseklik azaldığı için çekim potansiyel enerjisi değişmeden kalamaz.","Hız sabit kaldığı için kinetik enerji artmaz; azalan yükseklik potansiyel enerjiyi değiştirir."],
"Kinetik enerji kütle ve hıza bağlıdır; yolcuların kütlesi ve asansörün hızı değişmediğinden kinetik enerjileri sabit kalır. Çekim potansiyel enerjisi yüksekliğe bağlıdır; asansör aşağı indikçe yükseklik, dolayısıyla potansiyel enerji azalır. 'İki enerji de değişmezdi' çeldiricisi, sabit hızı her şeyin sabit kalması sanan öğrenciyi yakalar.")

# 20
CIZ["P17"]=tbl(["Deneme","Lastiğin gerilme miktarı (cm)","Kâğıt topun gittiği uzaklık (m)"],[["1","2","0,9"],["2","4","1,8"],["3","6","2,6"],["4","8","3,5"]],gen=(5.4,1.9))
q("deney yorumlama","görselli","orta",
"Bilim kulübünden Serkan, aynı lastiği farklı miktarlarda gerip aynı kâğıt topu fırlattı. Topun gittiği uzaklığı, gerilmiş lastikte depolanan enerjinin göstergesi olarak kullandı.\n\n**Serkan'ın tablosundaki ölçümlerden hangi sonuç çıkarılabilir?**",
["Lastik daha çok gerildikçe depoladığı esneklik potansiyel enerjisi artmıştır.","Topun kütlesi arttıkça gittiği uzaklık artmıştır.",
 "Lastiğin gerilme miktarı topun gittiği uzaklığı etkilememiştir.","Lastik az gerildiğinde daha çok enerji depolamıştır."],
[None,"Her denemede aynı kâğıt top kullanılmıştır; kütle değişmemiştir.","Gerilme 2 cm'den 8 cm'ye çıkınca uzaklık 0,9 m'den 3,5 m'ye çıkmıştır.","En az gerilmede top en kısa uzaklığa gitmiştir."],
"Tabloda gerilme miktarı arttıkça topun gittiği uzaklık da düzenli olarak artmıştır. Aynı lastik ve aynı top kullanıldığı için bu artış gerilme miktarına bağlanır: lastik daha çok gerildikçe daha çok esneklik potansiyel enerjisi depolar. 'Kütle arttıkça' çeldiricisi, sabit tutulan değişkeni değişmiş sanan öğrenciyi yakalar.")

# 21
GEM["P18"]=("""Two equal panels side by side in an orchard, side view, same apple tree. Panel 1: a ripe red apple hangs still on a branch high in the tree, well above the ground. Panel 2: the same kind of apple lies still on the grass directly under the tree. A boy and a girl stand next to the tree in both panels, looking at the apple. No motion lines anywhere. No text, letters or numbers; leave an empty band under the panels.""",["1. kare","2. kare"])
q("görüş değerlendirme","görselli","orta",
"Bahçede iki kareyi inceleyen öğrenciler, yerin başlangıç düzeyi kabul edildiği durumda elmanın enerjisi hakkında konuştu:\nBora: 1. karedeki elmanın çekim potansiyel enerjisi vardır, 2. karedekinin yoktur.\nSude: İki karedeki elma da hareketsiz olduğu için ikisinin de hiç enerjisi yoktur.\nEkin: 1. karedeki elmanın kinetik enerjisi vardır, çünkü dalda sallanabilir.\nTan: 2. karedeki elma yere değdiği için potansiyel enerjisi en büyüktür.\n\n**Karelere göre hangi öğrencinin görüşü doğrudur?**",
["Bora","Sude","Ekin","Tan"],
[None,"Daldaki elma hareketsiz olsa da yüksekte olduğu için potansiyel enerjiye sahiptir.","1. karedeki elma hareketsizdir; sallanma olasılığı kinetik enerji kazandırmaz.","Yerdeki elma başlangıç düzeyindedir; çekim potansiyel enerjisi yoktur."],
"1. karede elma dalda, yerden yüksekte asılıdır; konumundan dolayı çekim potansiyel enerjisine sahiptir. 2. karede elma yerdedir; yer başlangıç düzeyi olduğundan çekim potansiyel enerjisi yoktur. İki karede de elma hareketsiz olduğu için kinetik enerji yoktur. Sude'nin görüşü en güçlü çeldiricidir; duran cisimlerin de konumdan kaynaklanan enerjisi olabilir.")

# 22
CIZ["P19"]=tbl(["Yay","Sıkıştırma miktarı (cm)","Topun fırlatıldığı uzaklık (m)"],[["A","2","1,0"],["A","4","2,1"],["B","2","1,8"],["B","4","3,9"]],gen=(5.2,1.9))
q("karar-tercih","görselli","zor",
"Bir oyuncak fabrikasında mühendis Derya, top fırlatan bir oyuncak için iki farklı yay türünü (A ve B) denedi. Hedef, oyuncağın topu en az sıkıştırmayla en az 1,5 m uzağa fırlatmasıdır.\n\n**Tablodaki deney sonuçlarına göre Derya hangi seçimi yapmalıdır?**",
["B yayını 2 cm sıkıştırmak","A yayını 2 cm sıkıştırmak","A yayını 4 cm sıkıştırmak","B yayını 4 cm sıkıştırmak"],
[None,"A yayı 2 cm sıkıştırıldığında top yalnız 1,0 m gitmiştir; hedefe ulaşmaz.","A yayı 4 cm sıkıştırılınca hedef aşılır ama daha az sıkıştırmayla hedefe ulaşan seçenek vardır.","B yayını 4 cm sıkıştırmak hedefi aşar ama gereğinden fazla sıkıştırma ister."],
"Tabloda hedefi (1,5 m) geçen denemeler A-4 cm (2,1 m), B-2 cm (1,8 m) ve B-4 cm (3,9 m)'dir. Bunlardan en az sıkıştırma gerektiren B-2 cm'dir. Aynı sıkıştırmada B yayı topu daha uzağa fırlattığı için B'nin esneklik potansiyel enerjisi aynı sıkışmada daha büyüktür; yay türü de bu enerjiyi etkiler. 'A yayını 4 cm' çeldiricisi, yalnız sıkıştırma miktarına bakıp yay türünü gözden kaçıran öğrenciyi yakalar.")

# 23
q("olumsuz kök","uzun şıklı","kolay",
"Sınıfta kinetik enerjinin özelliklerini listeleyen öğrenciler tahtaya dört cümle yazdı.\n\n**Tahtaya yazılan cümlelerden hangisi kinetik enerjinin bir özelliği <u>değildir</u>?**",
["Cismin yerden yüksekliği arttıkça kinetik enerjisi artar.",
 "Hareket eden her cismin kinetik enerjisi vardır.",
 "Aynı hızla giden cisimlerden kütlesi büyük olanın kinetik enerjisi büyüktür.",
 "Kütleleri eşit cisimlerden hızlı olanın kinetik enerjisi büyüktür."],
[None,"Bu cümle kinetik enerjinin tanımına uygundur.","Kinetik enerji kütleye bağlıdır; cümle doğrudur.","Kinetik enerji hıza bağlıdır; cümle doğrudur."],
"Kinetik enerji cismin hareketinden kaynaklanır; kütleye ve hıza bağlıdır. Yükseklik ise çekim potansiyel enerjisini belirler; yerden yüksekte duran bir cismin kinetik enerjisi yükseklik arttı diye artmaz. Bu cümle, kinetik ve potansiyel enerjinin bağlı olduğu etkenleri karıştırmaktadır.")

# 24
GEM["P20"]=("""Single scene on a straight city road, side view: a large city bus and a bicycle with a rider move side by side at the same speed, their fronts exactly aligned, with equal short motion lines behind both. A pedestrian waits at the roadside. No text, letters or numbers; no writing on the bus.""",[])
q("karşılaştırma","görselli","kolay",
"Trafik polisi Hülya, öğrencilere kinetik enerjiyi anlatırken yolda yan yana aynı hızla ilerleyen iki aracın fotoğrafını gösterdi.\n\n**Fotoğraftaki araçların kinetik enerjileri için hangisi doğrudur?**",
["Otobüsün kinetik enerjisi daha büyüktür; çünkü kütlesi daha büyüktür.","Bisikletin kinetik enerjisi daha büyüktür; çünkü daha hafiftir.",
 "Kinetik enerjileri eşittir; çünkü hızları aynıdır.","Otobüsün kinetik enerjisi daha büyüktür; çünkü daha yüksektir."],
[None,"Hafiflik kinetik enerjiyi büyütmez; aynı hızda kütlesi küçük olanın kinetik enerjisi küçüktür.","Kinetik enerji hızla birlikte kütleye de bağlıdır.","Kinetik enerji yüksekliğe değil kütle ve hıza bağlıdır."],
"Fotoğrafta otobüs ve bisiklet yan yana, aynı hızla ilerlemektedir. Hızları eşit olan cisimlerden kütlesi büyük olanın kinetik enerjisi daha büyüktür; otobüsün kütlesi bisikletinkinden çok büyüktür. 'Kinetik enerjileri eşittir' çeldiricisi, kinetik enerjinin yalnız hıza bağlı olduğunu sanan öğrenciyi yakalar.")

# 25
GEM["P21"]=("""Single scene on a green hill, side view: three tall white wind turbines; their blades are visibly rotating, shown with curved motion lines. Small leaves and a few strands of grass are blown sideways in the same direction, and short wavy wind lines approach the turbines from the left. No people. No text, letters or numbers.""",[])
q("neden-sonuç","görselli","kolay",
"Bir enerji santralini gezen öğrenciler, rüzgâr türbinlerinin kanatlarını döndüren etkiyi tartıştı.\n\n**Türbinlerin kanatlarını döndüren havanın sahip olduğu enerji türü ve nedeni hangi seçenekte doğru verilmiştir?**",
["Kinetik enerji; hava hareket hâlindedir.","Çekim potansiyel enerjisi; hava yerden yüksektedir.",
 "Esneklik potansiyel enerjisi; hava sıkışmıştır.","Kinetik enerji; kanatlar yerden yüksektedir."],
[None,"Kanatları iten şey havanın yüksekliği değil hareketidir.","Rüzgârdaki hava sıkıştırılmış bir yay gibi değildir; hareketi önemlidir.","Enerji türü doğru, gerekçe yanlıştır; kinetik enerji yükseklikten değil hareketten kaynaklanır."],
"Rüzgâr, hareket eden havadır. Hareket eden her cisim gibi rüzgâr da kinetik enerjiye sahiptir ve bu enerjiyle türbin kanatlarını döndürür. Son seçenek en güçlü çeldiricidir: enerji türünü doğru bulan ama kinetik enerjiyi yükseklikle açıklayan öğrenciyi yakalar.")

# 26
GEM["P22"]=("""Single scene in a gymnastics hall, side view: a round trampoline with a black elastic bed. A girl in a sports outfit is at the lowest point of her bounce: her feet press the bed deeply downward so that the bed is stretched into a deep V shape, the springs around the frame are visibly stretched long. She is momentarily still at this lowest point, knees bent; no motion lines. A coach stands nearby. No text, letters or numbers.""",[])
q("görüş değerlendirme","görselli","orta",
"Jimnastik salonunda trampolinde zıplayan Defne'nin en alt noktadaki anı fotoğraflandı. Fotoğrafı inceleyen öğrenciler şu yorumları yaptı:\nArın: Trampolinin gerilmiş yatağı ve yayları esneklik potansiyel enerjisi depolamıştır.\nBeril: Defne hareketsiz göründüğü için trampolinde hiç enerji depolanmamıştır.\nCan: Trampolin gerildiği için kinetik enerjisi en büyük değerindedir.\nDuygu: Esneklik potansiyel enerjisi yalnız yaylarda olur, yatakta olmaz.\n\n**Fotoğraftaki ana göre hangi öğrencinin yorumu doğrudur?**",
["Arın","Beril","Can","Duygu"],
[None,"Fotoğrafta yatak ve yaylar gerilmiştir; gerilmiş esnek cisimler enerji depolar.","Gerilme konumla ilgilidir; trampolinin kendisi hareket etmez, kinetik enerjisi en büyük değildir.","Esnek yatak da gerildiğinde enerji depolar; esneklik yalnız yaylara özgü değildir."],
"Fotoğrafta trampolin yatağı derin bir V biçimine gerilmiş, çevredeki yaylar da uzamıştır. Esnek cisimler gerildiğinde ya da sıkıştırıldığında esneklik potansiyel enerjisi depolar. Beril'in yorumu en güçlü çeldiricidir; o anda hareket olmaması enerji olmadığı anlamına gelmez.")

# 27
GEM["P23"]=("""Single top-down view of materials neatly arranged on a white laboratory table, each separate: a shallow tray of smooth damp sand; three balls of exactly the same size but different materials (a steel ball, a wooden ball, a plastic ball); a vertical metre stick on a small stand; a ruler; a stopwatch; a small thermometer. No people, no hands. No text, letters or numbers readable anywhere.""",[])
q("deney tasarımı","görselli","kolay",
"Hande, kütlenin çekim potansiyel enerjisine etkisini kum havuzu deneyiyle incelemek istiyor. Masaya hazırladığı malzemeler fotoğraflandı.\n\n**Hande bu deneyde hangi değişkeni sabit tutmalıdır?**",
["Topların bırakıldığı yüksekliği","Topların kütlesini","Çukurların derinliğini","Topların yapıldığı maddeyi"],
[None,"Kütle bu deneyin bağımsız değişkenidir; değiştirilmesi gerekir.","Çukur derinliği ölçülen bağımlı değişkendir; sabit tutulamaz.","Topların maddesi kütleyi değiştirmek için farklı seçilmiştir."],
"Deneyde kütlenin etkisi incelenecektir; bu yüzden kütleleri farklı toplar (çelik, tahta, plastik) kullanılır. Ölçülen değişken çukur derinliğidir. Sonucun yalnız kütleye bağlanabilmesi için toplar aynı yükseklikten bırakılmalıdır; metre çubuğu bu amaçla masadadır. Kronometre ve termometre bu deney için gereksizdir. 'Topların kütlesini' çeldiricisi, bağımsız değişkeni kontrol değişkeni ile karıştırır.")

# 28
GEM["P24"]=("""Three equal panels in one row, side view, each showing the same shallow tray of smooth sand on the floor and a vertical metre stick standing beside it. In each panel one ball of the same size hangs from a hand exactly at the same height next to the metre stick, about to be dropped into the sand: Panel 1: a shiny steel ball; Panel 2: a light-brown wooden ball; Panel 3: a white plastic ball. A thin dashed horizontal line runs across all three panels at the release height. No text, letters or numbers; leave an empty band under the panels.""",["Çelik","Tahta","Plastik"])
q("deney tasarımı","görselli","orta",
"Fen kulübünden Sarp, aynı büyüklükteki üç topu kum havuzuna bırakıp oluşan çukurların derinliğini ölçecek. Hazırladığı düzenekler fotoğraflandı.\n\n**Sarp'ın düzenekleriyle çekim potansiyel enerjisinin hangi değişkene bağlılığı incelenmektedir?**",
["Kütleye","Yüksekliğe","Hıza","Topun büyüklüğüne"],
[None,"Kesikli çizgi üç topun aynı yükseklikten bırakılacağını göstermektedir; yükseklik sabittir.","Toplar serbest bırakılacaktır; hız bu düzenekte değiştirilen bir değişken değildir.","Toplar aynı büyüklüktedir; büyüklük sabit tutulmuştur."],
"Fotoğraflarda üç top aynı büyüklüktedir ve kesikli çizgiyle gösterilen aynı yükseklikte tutulmaktadır. Toplar çelik, tahta ve plastikten yapıldığı için kütleleri farklıdır; değiştirilen değişken kütledir. 'Yüksekliğe' çeldiricisi, düzenekte sabit tutulan yüksekliği bağımsız değişken sanan öğrenciyi yakalar.")

# 29
GEM["P25"]=("""Three equal panels in one row, each with a thin grey border. Panel 1: a colourful kite flying high in the sky above a field, its string slanting down out of the panel, small motion lines behind the kite showing it is moving. Panel 2: a small car parked with its handbrake on at the very top of a steep hill, no driver visible, no motion lines; the road goes down the hill to the right. Panel 3: an archer standing on flat ground at a target range, holding a bow with the string pulled far back and the arrow not yet released. No text, letters or numbers; leave an empty band under the panels.""",["1","2","3"])
q("öncüllü çıkarım","öncüllü","zor",
"Fen öğretmeni üç fotoğraf gösterdi ve yerin, tepenin eteğindeki düzlüğün başlangıç düzeyi kabul edilmesini istedi. Bir öğrenci fotoğraflar için şu çıkarımları yaptı:\nI. 1. fotoğraftaki uçurtma hem kinetik hem çekim potansiyel enerjisine sahiptir.\nII. 2. fotoğraftaki otomobil hareketsiz olduğu için hiç enerjisi yoktur.\nIII. 3. fotoğraftaki gerilmiş yay esneklik potansiyel enerjisine sahiptir.\n\n**Fotoğraflara göre öğrencinin çıkarımlarından hangileri doğrudur?**",
ONC,
["III de doğrudur; gerilmiş yay enerji depolar.","II yanlıştır; tepedeki otomobilin çekim potansiyel enerjisi vardır.",None,"II yanlıştır; I ise doğrudur."],
"1. fotoğrafta uçurtma hem hareket etmekte hem de yerden yüksekte bulunmaktadır; iki enerji türüne de sahiptir (I doğru). 2. fotoğrafta otomobil hareketsizdir ama tepenin üstündedir; çekim potansiyel enerjisi vardır (II yanlış). 3. fotoğraftaki gerilmiş yay esneklik potansiyel enerjisi depolar (III doğru). 'I ve II' çeldiricisi, duran cisimlerin enerjisi olmadığını düşünen öğrenciyi yakalar.",sira=True,dogru="I ve III")

# 30
GEM["P26"]=("""Two equal panels side by side at a building demolition site, side view. In both panels a large crane holds a heavy round iron wrecking ball on a chain next to an old brick wall. Panel 1: the wrecking ball hangs completely still, a short distance away from the wall; no motion lines. Panel 2: the wrecking ball swings fast toward the same wall, with curved motion lines behind it, just touching the wall where bricks begin to break and fly. No people visible except a small worker far away wearing a hard hat. No text, letters or numbers; leave an empty band under the panels.""",["1. an","2. an"])
q("neden-sonuç","görselli","kolay",
"Eski bir binanın yıkımında kullanılan yıkım topunun iki anı fotoğraflandı.\n\n**2. anda yıkım topunun duvarı yıkabilmesi, topun hangi özelliğinden kaynaklanır?**",
["Hareket ettiği için kinetik enerjiye sahip olmasından","Zincirin gerilip esneklik potansiyel enerjisi depolamasından",
 "Topun duvara değdiği için kütlesinin artmasından","Topun hareketsiz olduğu için enerjisini korumasından"],
[None,"Duvarı yıkan şey zincir değil, hızla çarpan toptur.","Kütle çarpışmayla artmaz; topun kütlesi sabittir.","2. anda top hareketsiz değildir; hızla duvara doğru gitmektedir."],
"2. fotoğrafta top hızla duvara doğru sallanmaktadır. Hareket eden cisimler kinetik enerjiye sahiptir; büyük kütleli ve hızlı top bu enerjiyle duvarı yıkar. 1. fotoğrafta hareketsiz asılı duran topun kinetik enerjisi yoktur. Zincirle ilgili çeldirici, enerjinin topta değil asıldığı yerde olduğunu sanan öğrenciyi yakalar.")

# 31
q("görüş değerlendirme","uzun şıklı","kolay",
"Fen öğretmeni, 'Potansiyel enerji nedir?' diye sordu ve dört öğrenci cevap verdi.\n\n**Hangi öğrencinin cevabı potansiyel enerjiyi doğru açıklamaktadır?**",
["Kerim: Cismin konumundan ya da biçiminin değişmesinden dolayı sahip olduğu enerjidir.",
 "Lara: Cismin hareketinden dolayı sahip olduğu enerjidir.",
 "Mert: Yalnız yerden yüksekte duran cisimlerin sahip olduğu, kütleye bağlı olmayan enerjidir.",
 "Nur: Yalnız hareketsiz cisimlerin sahip olabildiği, birimi newton olan enerjidir."],
[None,"Hareketten kaynaklanan enerji kinetik enerjidir.","Esneklik potansiyel enerjisi de vardır; ayrıca çekim potansiyel enerjisi kütleye bağlıdır.","Hareket eden cisimlerin de potansiyel enerjisi olabilir; enerjinin birimi joule'dür."],
"Potansiyel enerji, bir cismin konumundan (çekim potansiyel enerjisi) ya da sıkışma, gerilme gibi biçim değişikliğinden (esneklik potansiyel enerjisi) dolayı sahip olduğu enerjidir. Kerim'in cevabı iki türü de kapsar. Mert'in cevabı en güçlü çeldiricidir; esneklik potansiyel enerjisini dışarıda bırakır ve kütlenin etkisini yok sayar.")

# 32
CIZ["P27"]=enerji_kartlari([("K",3,0),("L",0,2),("M",2,3),("N",0,0)])
q("model-benzetme","görselli","orta",
"Bir eğitim oyununda her cisim, iki göstergeli bir kartla temsil ediliyor: turuncu kareler kinetik, mavi kareler çekim potansiyel enerjisini gösteriyor; dolu kare sayısı arttıkça enerji artıyor. Yer, başlangıç düzeyidir.\n\n**Oyundaki kartlardan hangisi 'yerde hızla yuvarlanan bir top' için uygundur?**",
["K","L","M","N"],
[None,"L'de yalnız potansiyel enerji vardır; yüksekte duran hareketsiz bir cismi temsil eder.","M'de iki enerji de vardır; yerden yüksekte hareket eden bir cismi temsil eder.","N'de iki gösterge de boştur; yerde duran hareketsiz bir cismi temsil eder."],
"Yerde yuvarlanan top hareketli olduğu için kinetik enerjiye sahiptir; başlangıç düzeyi olan yerde bulunduğu için çekim potansiyel enerjisi yoktur. Bu duruma kinetik göstergesi dolu, potansiyel göstergesi boş olan K kartı uyar. M kartı en güçlü çeldiricidir; o kart hem hareket eden hem de yüksekte bulunan bir cismi, örneğin uçan bir kuşu temsil eder.")

# 33
CIZ["P28"]=agac(["Hareketsiz cismin kinetik enerjisi yoktur.","Gerilmiş lastik enerji depolar.","Kinetik enerji yalnız kütleye bağlıdır.",
                 "Çekim potansiyel enerjisi yükseklikle azalır.","Aynı hızda ağır cismin kinetik enerjisi büyüktür.",
                 "Yerdeki taşın potansiyel enerjisi en büyüktür.","Uçan kuşun kinetik enerjisi vardır."])
q("dallanmış ağaç","görselli","zor",
"Fen öğretmeni bir tanılayıcı dallanmış ağaç hazırladı. Öğrenci ilk ifadeden başlayıp ifadeyi doğru bulursa D, yanlış bulursa Y okunu izliyor.\n\n**İfadelerin hepsini doğru değerlendiren öğrenci ağaçta hangi çıkışa ulaşır?**",
["2","1","3","7"],
[None,"'Çekim potansiyel enerjisi yükseklikle azalır.' ifadesine D diyen öğrenci 1'e ulaşır; oysa yükseklik arttıkça bu enerji artar.","'Gerilmiş lastik enerji depolar.' ifadesine Y diyen öğrenci alt kola geçer ve 3 ya da 4'e ulaşır.","İlk ifadeyi yanlış bulan öğrenci ağacın alt yarısına sapar."],
"İlk ifade doğrudur: hareketsiz cismin kinetik enerjisi yoktur; D okuyla 'Gerilmiş lastik enerji depolar.' ifadesine gidilir. Bu ifade de doğrudur (esneklik potansiyel enerjisi); D okuyla 'Çekim potansiyel enerjisi yükseklikle azalır.' ifadesine ulaşılır. Yükseklik arttıkça çekim potansiyel enerjisi arttığı için bu ifade yanlıştır; Y okuyla 2. çıkışa varılır. 1. çıkış en güçlü çeldiricidir; yükseklik ile potansiyel enerji ilişkisini ters kuran öğrenciyi yakalar.")

# 34
CIZ["P29"]=cizgi_kirik([0.5,1.0,1.5,2.0],[0.8,1.6,2.4,3.2],"Bırakma yüksekliği (m)","Çukur derinliği (cm)",gen=(5.2,3.0))
q("varsayım","grafikli","zor",
"Ahu, kütlesi 100 g olan bir bilyeyi kum havuzuna farklı yüksekliklerden bıraktı ve çukur derinliklerini grafiğe işledi.\n\n**Ahu aynı büyüklükteki 200 g'lık bir bilyeyi 1 m yükseklikten bıraksaydı, grafikteki verilere göre hangi sonuç beklenirdi?**",
["Çukur, 100 g'lık bilyenin 1 m'den açtığı çukurdan daha derin olurdu.",
 "Çukur, 100 g'lık bilyenin 1 m'den açtığı çukurla aynı derinlikte olurdu.",
 "Çukur, 100 g'lık bilyenin 0,5 m'den açtığı çukurdan daha sığ olurdu.",
 "Bilye kum havuzunda hiç çukur açmazdı."],
[None,"Yükseklik aynı olsa da kütle iki katına çıkmıştır; çekim potansiyel enerjisi daha büyük olur.","200 g'lık bilyenin 1 m'deki enerjisi, 100 g'lık bilyenin 0,5 m'deki enerjisinden küçük olamaz.","Yerden yüksekte bırakılan her cisim çekim potansiyel enerjisine sahiptir; çukur açar."],
"Grafikte 100 g'lık bilye 1 m'den bırakıldığında 1,6 cm derinliğinde çukur açmıştır. Aynı yükseklikte kütlesi daha büyük olan cismin çekim potansiyel enerjisi daha büyüktür; bu nedenle 200 g'lık bilye daha derin bir çukur açar. 'Aynı derinlikte' çeldiricisi, potansiyel enerjinin yalnız yüksekliğe bağlı olduğunu düşünen öğrenciyi yakalar.")

# 35
CIZ["P30"]=tbl(["Araba","Kütle (kg)","Hız (m/s)","Bloğun kayma uzaklığı (cm)"],[["K","1","2","4"],["L","4","1,5","9"],["M","1","4","16"]],gen=(5.4,1.7))
q("hipotez sınama","görselli","zor",
"Gamze, 'Hızı büyük olan cismin kinetik enerjisi her zaman daha büyüktür.' hipotezini ileri sürdü. Arkadaşları üç arabayı bir bloğa çarptırıp bloğun kayma uzaklıklarını ölçtü.\n\n**Tablodaki hangi iki arabanın ölçümleri Gamze'nin hipotezini çürütür?**",
["K ve L","K ve M","L ve M","Hiçbir ikili çürütmez."],
[None,"M, K'den hızlıdır ve bloğu daha uzağa itmiştir; hipotezle çelişmez.","M, L'den hızlıdır ve bloğu daha uzağa itmiştir; bu ikili hipotezle çelişmez.","K, L'den hızlı olduğu hâlde bloğu daha az kaydırmıştır; çürüten ikili vardır."],
"K'nin hızı (2 m/s) L'ninkinden (1,5 m/s) büyüktür; ama K bloğu 4 cm, L ise 9 cm kaydırmıştır. Daha hızlı olan K'nin kinetik enerjisi daha küçük çıkmıştır; çünkü L'nin kütlesi çok daha büyüktür. Bu ikili, kinetik enerjinin yalnız hıza değil kütleye de bağlı olduğunu gösterir ve hipotezi çürütür. 'K ve M' çeldiricisi hipotezle uyumlu bir ikilidir.")

# 36
CIZ["P31"]=tbl(["Satır","Durum","Aylin'in yazdığı enerji türü"],[["1","Gerilmiş okçu yayı","Esneklik potansiyel"],["2","Yokuş aşağı yuvarlanan top","Kinetik ve çekim potansiyel"],
 ["3","Sıkıştırılmış yatak yayı","Kinetik"],["4","Düz yolda koşan at","Kinetik"],["5","Tavanda asılı lamba","Çekim potansiyel"]],gen=(6.0,2.2))
q("hata bulma","görselli","kolay",
"Aylin, beş durumdaki cisimlerin sahip olduğu enerji türlerini tablosuna yazdı. Yer, başlangıç düzeyi kabul edilmiştir. Öğretmeni, tablodaki satırlardan yalnız birinin hatalı olduğunu söyledi.\n\n**Aylin'in tablosunda hangi satır hatalıdır?**",
["3","2","4","5"],
[None,"Yokuştan inen top hem hareketli hem yerden yüksektedir; yazılan doğrudur.","Düz yolda koşan at hareketlidir, yüksekte değildir; yazılan doğrudur.","Tavandaki lamba yüksekte asılı ve hareketsizdir; yazılan doğrudur."],
"Sıkıştırılmış yatak yayı hareket etmez; biçimi değiştiği için esneklik potansiyel enerjisi depolar. Aylin bu satıra kinetik enerji yazdığı için 3. satır hatalıdır. 2. satır en güçlü çeldiricidir; yokuş aşağı yuvarlanan top aynı anda hem hareketli hem de yerden yüksekte olduğu için iki enerji türüne de sahiptir.")

# 37
CIZ["P32"]=raflar([("K",2,"3 kg"),("L",4,"1 kg"),("M",4,"3 kg")],gen=(5.0,3.0))
q("karşılaştırma","görselli","orta",
"Bir depodaki raflarda üç koli bulunuyor. Depo görevlisi kolilerin kütlelerini ve raf yüksekliklerini şemaya işledi.\n\n**Şemaya göre çekim potansiyel enerjisi en büyük olan koli hangisidir?**",
["M","L","K","K ile L eşittir, en büyüktür."],
[None,"L, M ile aynı yüksekliktedir ama kütlesi daha küçüktür.","K, M ile aynı kütlededir ama daha alçaktadır.","M hem en yüksekte hem de en büyük kütleli kolidir; K ve L ondan küçüktür."],
"Çekim potansiyel enerjisi kütle ve yükseklik arttıkça artar. M, L ile aynı yükseklikte (4 m) ama daha büyük kütlededir; K ile aynı kütlede (3 kg) ama daha yüksektedir. Bu yüzden M'nin enerjisi hem K'den hem L'den büyüktür. 'L' çeldiricisi, yalnız yüksekliğe bakıp kütleyi gözden kaçıran öğrenciyi yakalar.")

# 38
q("karar-tercih","uzun şıklı","zor",
"Okçuluk kulübündeki Batuhan, aynı yayla atışlarında okunun daha hızlı fırlamasını istiyor. Antrenörü ona dört öneride bulundu.\n\n**Batuhan'ın okun daha hızlı fırlaması için hangi öneriyi uygulaması uygun olur?**",
["Yay ipini atıştan önce daha fazla geri çekerek yayı daha çok germek",
 "Yay ipini daha az geri çekip oku daha uzun süre nişanda tutmak",
 "Atışı, yayı yerden daha yüksekte tutarak yapmak",
 "Yay ipini çekmeden oku eliyle ileri itmek"],
[None,"Az gerilen yay daha az esneklik potansiyel enerjisi depolar; nişan süresi enerjiyi artırmaz.","Yayı yüksekte tutmak yayda depolanan esneklik enerjisini değiştirmez.","Yay gerilmezse esneklik potansiyel enerjisi depolanmaz."],
"Okun hızı, gerilmiş yayda depolanan esneklik potansiyel enerjisine bağlıdır. Yay ne kadar çok gerilirse o kadar çok enerji depolar ve bu enerji oka aktarılır; ok daha hızlı fırlar. Nişan süresi ya da yayın yüksekliği yayda depolanan enerjiyi artırmaz. 'Yayı yüksekte tutmak' çeldiricisi, esneklik ve çekim potansiyel enerjisini karıştıran öğrenciyi yakalar.")

# 39
CIZ["P33"]=g2(cubuk(["K\n1 kg, 2 m/s","L\n2 kg, 2 m/s","M\n1 kg, 4 m/s","N\n2 kg, 1 m/s"],[5,10,20,2.5],"Bloğun kayma uzaklığı (cm)",renk="#ffab91",ylim=(0,24)),(6.0,3.2))
q("veri yorumlama","grafikli","zor",
"Bir fizik etkinliğinde dört oyuncak araba aynı tahta bloğa çarptırıldı; arabaların kütleleri ve çarpma hızları sütunların altına yazıldı. Bloğun kayma uzaklığı arabanın kinetik enerjisinin göstergesidir.\n\n**Grafikteki verilere göre hangi çıkarım doğrudur?**",
["K ile M karşılaştırıldığında hızın, K ile L karşılaştırıldığında kütlenin kinetik enerjiyi artırdığı görülür.",
 "L ile M karşılaştırıldığında yalnız kütlenin etkisi görülür.",
 "N'nin kütlesi K'ninkinden büyük olduğu için N'nin kinetik enerjisi daha büyüktür.",
 "Kütlesi en büyük olan arabalar bloğu her zaman en uzağa kaydırmıştır."],
[None,"L ile M'de hem kütle hem hız farklıdır; tek bir değişkenin etkisi ayrılamaz.","N'nin hızı K'ninkinin yarısıdır; grafikte N bloğu K'den daha az kaydırmıştır.","En uzun kayma, kütlesi küçük ama hızı büyük olan M'ye aittir."],
"K ve M'nin kütleleri eşittir (1 kg); hız 2 m/s'den 4 m/s'ye çıkınca kayma 5 cm'den 20 cm'ye artmıştır. K ve L'nin hızları eşittir (2 m/s); kütle 1 kg'dan 2 kg'a çıkınca kayma 5 cm'den 10 cm'ye artmıştır. 'N'nin kütlesi büyük' çeldiricisi, kinetik enerjinin hıza da bağlı olduğunu gözden kaçıran öğrenciyi yakalar.")

# 40
GEM["P34"]=("""Single scene on a laboratory table, side view: three identical toy ball launchers stand side by side, each made of a short transparent tube with a spring inside and a small identical ball resting on the spring. Launcher 1: the spring inside is pressed down only a little. Launcher 2: the spring is pressed down about twice as much. Launcher 3: the spring is pressed down about three times as much. A tall vertical measuring stick stands behind the launchers. No people. No text, letters or numbers; leave an empty band under the image.""",["1. fırlatıcı","2. fırlatıcı","3. fırlatıcı"])
q("hipotez sınama","görselli","kolay",
"Tuğçe, özdeş üç top fırlatıcının yaylarını farklı miktarlarda sıkıştırdı. Toplar fırlatıldığında çıktıkları yükseklikleri arkadaki ölçüm çubuğuyla ölçecek.\n\n**Tuğçe'nin düzeneğiyle hangi hipotez sınanabilir?**",
["Yay daha çok sıkıştırıldıkça depolanan esneklik potansiyel enerjisi artar.","Topun kütlesi arttıkça kinetik enerjisi artar.",
 "Yay türü değiştikçe esneklik potansiyel enerjisi değişir.","Fırlatıcı daha yükseğe konursa top daha hızlı fırlar."],
[None,"Toplar özdeştir; kütle bu düzenekte değişmemektedir.","Fırlatıcılar özdeştir; yay türü sabit tutulmuştur.","Üç fırlatıcı da aynı masada durmaktadır; yükseklik değiştirilmemiştir."],
"Fotoğrafta fırlatıcılar ve toplar özdeştir; tek fark yayların sıkıştırılma miktarıdır. Bu düzenek, sıkıştırma miktarının yayda depolanan esneklik potansiyel enerjisine etkisini sınar. 'Yay türü' çeldiricisi, özdeş yaylarda sabit tutulan değişkeni bağımsız değişken sanan öğrenciyi yakalar.")

# 41
q("hipotez sınama","bağlam","orta",
"Kaan, 'Hareket etmeyen cisimlerin hiç enerjisi yoktur.' hipotezini ileri sürdü. Arkadaşları bu hipotezi günlük yaşamdan gözlemlerle sınamak istiyor.\n\n**Hangi gözlem Kaan'ın hipotezini çürütür?**",
["Masada bekleyen, kurulmuş yaylı bir oyuncağın bırakıldığında hareket etmeye başlaması",
 "Durmakta olan bir bisikletin, pedal çevrilmedikçe hareket etmemesi",
 "Yerde duran bir taşın kendiliğinden yuvarlanmaması",
 "Park hâlindeki bir otomobilin motoru çalıştırılmadan yerinde durması"],
[None,"Bu gözlem hareketsiz bisikletin kendiliğinden hareket etmediğini gösterir; hipotezle çelişmez.","Yerdeki taşın enerjisi olmadığı düşünülebilir; hipotezle çelişmez.","Düz yolda park hâlindeki otomobil hipotezle çelişen bir enerji göstermez."],
"Kurulmuş yaylı oyuncak masada hareketsiz beklerken içindeki sıkıca sarılmış yayda esneklik potansiyel enerjisi depolanmıştır. Oyuncak bırakılınca bu enerjiyle hareket etmeye başlar; demek ki hareketsizken de enerjisi vardır. Diğer gözlemler hipotezle çelişen bir kanıt sunmaz.")

# 42
CIZ["P35"]=tbl(["Cisim","Durumu"],[["Bükülmüş cetvel","Ucundan tutulup aşağı bükülmüş, hareketsiz"],["Şişirilmiş balon","Ağzı bağlı, masada duruyor"],
 ["Yerdeki kitap","Üst üste dizilmiş, hareketsiz"],["Sıkıştırılmış zıpzıp","Avuçta sıkılmış, hareketsiz"],["Raftaki saksı","Duvar rafında, hareketsiz"]],gen=(5.6,2.2))
q("sınıflandırma","görselli","orta",
"Selim, sınıftaki bazı cisimlerin durumlarını tabloya yazdı ve bu cisimleri sahip oldukları potansiyel enerji türüne göre ayırmak istiyor. Yer, başlangıç düzeyidir.\n\n**Tablodaki cisimlerden kaç tanesi esneklik potansiyel enerjisine sahiptir?**",
["3","2","4","5"],
[None,"Şişirilmiş balonun lastiği gerilmiştir; o da esneklik potansiyel enerjisi depolar.","Raftaki saksının enerjisi esneklikten değil yükseklikten kaynaklanır.","Yerdeki kitaplar ne gerilmiş ne sıkışmıştır; yükseklikleri de başlangıç düzeyindedir."],
"Esneklik potansiyel enerjisi, esnek cisimlerin bükülmesi, gerilmesi ya da sıkıştırılmasıyla depolanır. Bükülmüş cetvel, gerilmiş balon lastiği ve sıkıştırılmış zıpzıp bu enerjiye sahiptir; toplam 3 cisim. Raftaki saksı yüksekte olduğu için çekim potansiyel enerjisine sahiptir. '2' çeldiricisi, şişirilmiş balonun gerilmiş lastiğini gözden kaçıran öğrenciyi yakalar.")

# 43
CIZ["P36"]=iki_yay_grafik()
q("veri yorumlama","grafikli","zor",
"Mühendislik kulübünde A ve B yayları farklı miktarlarda sıkıştırılıp aynı top yukarı doğru fırlatıldı. Topun çıktığı yükseklik, yayda depolanan esneklik potansiyel enerjisinin göstergesidir.\n\n**Grafikteki verilere göre hangisi doğrudur?**",
["Aynı sıkıştırma miktarında B yayı daha çok esneklik potansiyel enerjisi depolar.",
 "İki yayda da sıkıştırma miktarı arttıkça depolanan enerji azalır.",
 "A yayı 2 cm sıkıştırıldığında, B yayının 2 cm sıkıştırılmasından daha çok enerji depolar.",
 "Yayların depoladığı enerji yalnız sıkıştırma miktarına bağlıdır; yay türü etkili değildir."],
[None,"İki doğru da yukarı doğru gitmektedir; sıkıştırma arttıkça yükseklik artar.","2 cm sıkıştırmada A ile top 40 cm, B ile 70 cm çıkmıştır; B daha çok enerji depolar.","Aynı sıkıştırmada iki yay farklı yükseklik verdiği için yay türü de etkilidir."],
"Grafikte her sıkıştırma miktarında B yayıyla fırlatılan top daha yükseğe çıkmıştır; örneğin 2 cm'de A ile 40 cm, B ile 70 cm. Bu, aynı sıkışmada B'nin daha çok esneklik potansiyel enerjisi depoladığını gösterir. Ayrıca iki yayda da sıkıştırma arttıkça yükseklik artmıştır. 'Yay türü etkili değildir' çeldiricisi grafikteki iki farklı doğruyu açıklayamaz.")

# 44
q("hata bulma","bağlam","kolay",
"Ece, enerji konusunun özetini çıkarırken defterine şu cümleyi yazdı: 'Kinetik enerji cismin konumundan, potansiyel enerji ise cismin hareketinden kaynaklanır.'\n\n**Ece'nin cümlesindeki hata nedir?**",
["Enerji türlerinin kaynakları yer değiştirmiştir; kinetik enerji hareketten, potansiyel enerji konumdan kaynaklanır.",
 "Cümlede hata yoktur; iki enerji türü de doğru tanımlanmıştır.",
 "Yalnız kinetik enerjinin tanımı yanlıştır; potansiyel enerji gerçekten hareketten kaynaklanır.",
 "Kinetik enerji de potansiyel enerji de yalnız konumdan kaynaklanır."],
[None,"Kinetik enerji konumdan kaynaklanmaz; tanımlar ters verilmiştir.","Potansiyel enerji hareketten değil konumdan ya da biçim değişikliğinden kaynaklanır.","Kinetik enerji konumdan değil hareketten kaynaklanır."],
"Kinetik enerji, cismin hareketinden dolayı sahip olduğu enerjidir. Potansiyel enerji ise cismin konumundan (yükseklik) ya da biçim değişikliğinden (sıkışma, gerilme) dolayı sahip olduğu enerjidir. Ece iki enerji türünün kaynaklarını yer değiştirmiştir.")

# 45
GEM["P37"]=("""Three equal panels in one row showing the front of the same apartment building, side by side views. Panel 1: a SMALL flower pot sits on the railing of a balcony on the fifth floor. Panel 2: a LARGE flower pot sits on the railing of a balcony on the fifth floor. Panel 3: a LARGE flower pot, identical to the one in panel 2, sits on the railing of a balcony on the second floor. The building and floors are drawn identically in all three panels, with the floors clearly countable (ground floor plus five floors). The selected balcony is outlined with a thin dark line. No people. No text, letters or numbers; leave an empty band under the panels.""",["1","2","3"])
q("karşılaştırma","görselli","zor",
"Apartman yönetimi, balkon korkuluklarına konan saksıların düşme tehlikesine dikkat çekmek için üç fotoğraf hazırladı. 2 ve 3. fotoğraflardaki büyük saksılar özdeştir; 1. fotoğraftaki küçük saksı onlardan hafiftir.\n\n**Fotoğraflara göre saksıların çekim potansiyel enerjileri için kesin olarak hangisi söylenebilir?**",
["2. fotoğraftaki saksının enerjisi hem 1. hem 3. fotoğraftakinden büyüktür.",
 "1. fotoğraftaki saksının enerjisi 3. fotoğraftakinden büyüktür.",
 "3. fotoğraftaki saksının enerjisi 1. fotoğraftakinden büyüktür.",
 "1. ve 2. fotoğraflardaki saksıların enerjileri eşittir."],
[None,"1. saksı daha yüksekte ama daha hafiftir; 3. saksı daha ağır ama daha alçaktadır. Kesin karşılaştırma yapılamaz.","Aynı nedenle 3 ile 1 arasında da kesin bir sıralama yapılamaz.","1 ve 2 aynı kattadır ama kütleleri farklıdır; enerjileri eşit olamaz."],
"2. fotoğraftaki saksı, 1. fotoğraftakiyle aynı yükseklikte (5. kat) ama daha ağırdır; 3. fotoğraftakiyle aynı kütlede ama daha yüksektedir. Bu nedenle 2. saksının enerjisi ikisinden de kesin olarak büyüktür. 1 ile 3 arasında biri yükseklik, öteki kütle bakımından üstün olduğundan, sayısal değerler olmadan kesin karşılaştırma yapılamaz.")

# 46
CIZ["P38"]=yay_ciz([("K","normal",""),("L","gergin","2 cm gerilmiş"),("M","sikisik","2 cm sıkışmış"),("N","cok_sikisik","4 cm sıkışmış")])
q("karşılaştırma","görselli","zor",
"Özdeş dört yay bir duvara tutturulmuş ve uçlarına birer blok bağlanmıştır. Kesikli çizgi, yayların serbest uzunluğunu göstermektedir.\n\n**Şemadaki yaylar için hangisi doğrudur?**",
["K'de esneklik potansiyel enerjisi yoktur; N'nin enerjisi M'ninkinden büyüktür.",
 "Yalnız sıkışan yaylar enerji depolar; L'nin enerjisi yoktur.",
 "L en uzun yay olduğu için enerjisi en büyüktür.",
 "Yaylar özdeş olduğu için dördünün de enerjisi eşittir."],
[None,"Gerilen yay da esneklik potansiyel enerjisi depolar.","Enerji yayın uzunluğuna değil, serbest uzunluğundan ne kadar gerildiğine ya da sıkıştığına bağlıdır.","Özdeş yaylar farklı miktarlarda biçim değiştirdiğinde farklı enerji depolar."],
"K serbest uzunluğundadır; biçim değişikliği olmadığı için esneklik potansiyel enerjisi yoktur. L gerilmiş, M ve N sıkışmıştır; hepsi enerji depolar. Aynı yaylarda biçim değişikliği arttıkça enerji arttığından 4 cm sıkışan N, 2 cm sıkışan M'den daha çok enerji depolar. 'Yalnız sıkışan yaylar' çeldiricisi, gerilmenin de enerji depoladığını bilmeyen öğrenciyi yakalar.")

# 47
GEM["P39"]=("""Single scene at the top of a ski-jumping tower, side view: two skiers in identical ski suits and helmets sit side by side on the same starting bench at the very top of the in-run ramp, both completely still, waiting. One skier is clearly larger and heavier-built than the other. The long ramp slopes down to the right toward the valley far below. No motion lines. No text, letters or numbers; no numbers on the suits.""",[])
q("neden-sonuç","görselli","zor",
"Kayakla atlama yarışmasında Selen (50 kg) ile Ahmet (75 kg), kulenin tepesindeki aynı başlangıç bankında hareketsiz bekliyor. Vadi tabanı başlangıç düzeyidir.\n\n**Fotoğraftaki anda Ahmet'in çekim potansiyel enerjisinin Selen'inkinden büyük olmasının nedeni nedir?**",
["Aynı yükseklikte bulunmalarına karşın Ahmet'in kütlesinin daha büyük olması",
 "Ahmet'in Selen'den daha hızlı hareket ediyor olması",
 "Ahmet'in kayaklarının daha çok gerilmiş olması",
 "Ahmet'in kuleye Selen'den önce çıkmış olması"],
[None,"Fotoğrafta iki sporcu da hareketsizdir; kinetik enerjileri yoktur.","Kayakların gerilmesi söz konusu değildir; enerji yükseklikten kaynaklanır.","Kuleye çıkış sırası enerjiyi değiştirmez; konum ve kütle belirleyicidir."],
"Fotoğrafta iki sporcu aynı bankta, yani aynı yükseklikte hareketsiz oturmaktadır. Yükseklikleri eşit olduğu için çekim potansiyel enerjilerindeki fark yalnız kütleden kaynaklanır; kütlesi büyük olan Ahmet'in enerjisi daha büyüktür. 'Daha hızlı hareket ediyor' çeldiricisi, potansiyel enerjiyi kinetik enerjiyle karıştıran öğrenciyi yakalar.")

# 48
q("varsayım","bağlam","zor",
"Dünya'da yerden 2 m yükseklikteki bir rafta duran 3 kg'lık bir kutu var. Ay'da bir cismin ağırlığı, Dünya'dakinin yaklaşık altıda biridir.\n\n**Aynı kutu Ay'daki bir üssün aynı yükseklikteki rafına konsaydı kutunun çekim potansiyel enerjisi Dünya'dakine göre nasıl olurdu?**",
["Daha küçük olurdu; çünkü Ay'da kutunun ağırlığı daha küçüktür.","Aynı olurdu; çünkü kutunun kütlesi ve yüksekliği değişmemiştir.",
 "Daha büyük olurdu; çünkü Ay'da cisimler daha hafiftir.","Sıfır olurdu; çünkü Ay'da yer çekimi yoktur."],
[None,"Kütle aynıdır ama çekim potansiyel enerjisi cismi aşağı çeken etkiye, yani ağırlığa da bağlıdır.","Hafiflik enerjiyi artırmaz; ağırlık azaldıkça çekim potansiyel enerjisi azalır.","Ay'ın da çekim etkisi vardır; yalnız Dünya'nınkinden küçüktür."],
"Çekim potansiyel enerjisi, cismin yere doğru çekilmesinden kaynaklanır; bu yüzden ağırlığa ve yüksekliğe bağlıdır. Ay'da kutunun kütlesi değişmez ama ağırlığı yaklaşık altıda birine iner; aynı yükseklikte çekim potansiyel enerjisi de küçülür. 'Aynı olurdu' çeldiricisi, kütle ile ağırlığı karıştıran öğrenciyi yakalar.")

# 49
CIZ["P40"]=tbl(["Deneme","Lastiğin gerilme miktarı (cm)","Fırlatılan topun kütlesi (g)","Topun gittiği uzaklık (m)"],[["1","5","10","4,0"],["2","5","20","2,0"],["3","10","10","8,1"],["4","10","20","4,0"]],gen=(6.0,1.9))
q("deney yorumlama","görselli","zor",
"Rüzgâr, aynı lastikle farklı kütlelerdeki topları fırlatıp ölçümlerini tabloya yazdı.\n\n**Tablodaki ölçümlere göre hangi çıkarım doğrudur?**",
["Gerilme miktarının etkisi 1 ve 3. denemelerden, topun kütlesinin etkisi 1 ve 2. denemelerden anlaşılır.",
 "1 ve 4. denemelerde uzaklık eşit olduğu için lastikte depolanan enerjiler eşittir.",
 "Gerilme miktarı arttıkça lastikte depolanan esneklik potansiyel enerjisi azalır.",
 "2 ve 3. denemeler karşılaştırılarak gerilmenin etkisi anlaşılır."],
[None,"4. denemede lastik 10 cm, 1. denemede 5 cm gerilmiştir; depolanan enerji 4. denemede daha büyüktür, ama daha ağır top fırlatılmıştır.","Gerilme 5 cm'den 10 cm'ye çıkınca aynı top iki kat uzağa gitmiştir; enerji artmıştır.","2 ve 3. denemelerde hem gerilme hem kütle farklıdır; tek değişkenin etkisi ayrılamaz."],
"1 ve 3. denemelerde top kütlesi (10 g) aynı, gerilme farklıdır: gerilme artınca uzaklık 4,0 m'den 8,1 m'ye çıkmıştır. 1 ve 2. denemelerde gerilme (5 cm) aynı, kütle farklıdır. 1 ve 4. denemelerin uzaklıkları eşit olsa da 4. denemede lastik daha çok gerildiği için daha çok enerji depolamıştır. Bu çeldirici, gidilen uzaklığı tek başına enerji ölçüsü sanan öğrenciyi yakalar.")

# 50
CIZ["P41"]=kartlar([("K","Görsellerdeki enerjileri 'hareket' ve 'konum' olarak sınıflandırmak"),("L","Günlük yaşamdan enerji görsellerini incelemek"),
                    ("M","Benzer ve farklı özellikleri Venn şemasına yazmak"),("N","Sınıflandırma sonuçlarından iki enerji türünün özelliklerini belirlemek")])
q("süreç sıralama","görselli","kolay",
"Fen dersinde Çağla'nın grubu, kinetik ve potansiyel enerjiyi karşılaştırma etkinliğinin basamaklarını kartlara yazdı.\n\n**Grubun basamakları hangi sırayla yürütmesi uygun olur?**",
["L - K - N - M","K - L - N - M","L - N - K - M","L - K - M - N"],
[None,"Görseller incelenmeden sınıflandırma yapılamaz.","Özellikler, sınıflandırma sonuçlarından çıkarılır; sınıflandırma önce gelir.","Venn şemasına yazılacak benzerlik ve farklılıklar, özellikler belirlendikten sonra listelenir."],
"Önce günlük yaşam görselleri incelenir (L), görsellerdeki enerjiler hareket ve konuma göre sınıflandırılır (K). Sınıflandırmadan yararlanarak iki enerji türünün özellikleri belirlenir (N) ve en son benzer ve farklı özellikler Venn şemasında listelenir (M). 'L - K - M - N' çeldiricisi, özellikleri belirlemeden karşılaştırma yapmaya çalışan öğrenciyi yakalar.")

# ================================================================ OYSS
# O1 — deney tasarlatan
GEM["P42"]=("""Single top-down view of materials neatly arranged on a white laboratory table, each separate: a deep rectangular tray filled with smooth flour; one steel ball; a one-metre wooden measuring stick; a ruler; a small flat spatula for levelling the flour; a notebook and pencil. No people, no hands. No text, letters or numbers readable anywhere.""",[])
o("deney tasarımı","orta",
"Bilim kulübünden Merve, 'Bir cismin yerden yüksekliği çekim potansiyel enerjisini nasıl etkiler?' sorusunu araştırmak istiyor. Kullanabileceği malzemeler fotoğraflandı.",
[("Merve'nin araştırması için sınanabilir bir hipotez yazınız.","Bilye daha yüksekten bırakıldıkça çekim potansiyel enerjisi artar; unda daha derin çukur açar.",2,
  "Yükseklik ile enerji arasındaki ilişkinin yönünü verip ölçülecek göstergeyi (çukur) belirtmeyen cevap 1 puan alır."),
 ("Deneyin bağımsız, bağımlı ve kontrol değişkenlerini yazınız.","Bağımsız: bırakma yüksekliği. Bağımlı: unda oluşan çukurun derinliği. Kontrol: aynı bilye, aynı un tepsisi, unun her seferinde düzlenmesi.",4,
  "Bağımsız ve bağımlı değişkeni doğru yazan 2 puan alır; kontrol değişkenlerinden ikisini yazan 2, birini yazan 1 puan daha alır."),
 ("Deneyin adımlarını sırasıyla yazınız.","1) Unu spatulayla düzlemek. 2) Bilyeyi metre çubuğu yanında 25 cm yükseklikten bırakmak. 3) Çukurun derinliğini cetvelle ölçüp yazmak. 4) Unu yeniden düzleyip 50, 75 ve 100 cm yüksekliklerden tekrarlamak. 5) Sonuçları karşılaştırmak.",4,
  "Yüksekliğin değiştirildiği ve derinliğin ölçüldüğü adımlar sıralanmış ama unun her denemede düzlenmesi belirtilmemişse 3 puan; yalnız 'bilyeyi bırakıp ölçerim' düzeyindeki cevap 1 puan alır.")],"P42")

# O2
CIZ["P43"]=tbl(["Deneme","Bilye kütlesi (g)","Bırakma yüksekliği (cm)","Çukur derinliği (mm)"],[["1","50","40","6"],["2","50","80","12"],["3","100","40","12"],["4","100","80","24"],["5","150","40","18"]],gen=(5.8,2.2))
o("veri yorumlama","orta",
"Bir fen laboratuvarında öğrenciler farklı kütlelerdeki bilyeleri kum havuzuna farklı yüksekliklerden bırakıp çukur derinliklerini tabloya yazdı.",
[("Yüksekliğin çekim potansiyel enerjisine etkisini görmek için hangi denemeleri karşılaştırırsınız? Bu karşılaştırmadan çıkan sonucu yazınız.","1 ve 2 (ya da 3 ve 4). Kütle sabitken yükseklik artınca çukur derinleşmiştir; yükseklik arttıkça çekim potansiyel enerjisi artar.",4,
  "Doğru denemeleri seçip sonucu yazmayan 2 puan; sonucu doğru yazıp denemeleri yanlış seçen 1 puan alır."),
 ("Kütlenin etkisini gösteren denemeleri yazınız ve sonucu belirtiniz.","1, 3 ve 5 (yükseklik 40 cm sabit). Kütle arttıkça çukur derinleşmiştir; kütle arttıkça çekim potansiyel enerjisi artar.",3,
  "Üç denemeden ikisini doğru seçip sonucu yazan 2 puan alır."),
 ("2 ve 3. denemelerde çukur derinliklerinin eşit çıkmasını açıklayınız.","2. denemede bilye hafif ama daha yüksekten, 3. denemede ağır ama daha alçaktan bırakılmıştır; iki etki birbirini dengelediği için potansiyel enerjiler ve çukurlar eşit olmuştur.",3,
  "Yalnız 'biri yüksek biri ağır' diyen ama eşitliği enerjiyle ilişkilendirmeyen cevap 2 puan alır.")],"P43")

# O3
GEM["P44"]=("""Single busy scene in a city park, side view, flat textbook style, with five clearly separated elements, each marked by a small solid dark-grey geometric symbol placed beside it with a thin leader line (use each symbol once: star, triangle, circle, square, diamond). Star: a boy sitting still on a high branch of a tree. Triangle: a girl riding a bicycle fast along a flat path, with motion lines. Circle: a kite flying high in the sky with motion lines. Square: a toddler sitting still on the flat grass. Diamond: a child jumping on a small trampoline at the lowest point, the trampoline bed stretched down deeply. No text, letters or numbers.""",[])
o("sınıflandırma","kolay",
"Bir parkta çekilen fotoğrafta beş durum geometrik işaretlerle gösterilmiştir. Yer, başlangıç düzeyi kabul edilmektedir.",
[("Yalnız kinetik enerjiye sahip olan ve yalnız çekim potansiyel enerjisine sahip olan durumları işaretleriyle yazınız.","Yalnız kinetik: üçgen (bisiklet süren kız). Yalnız çekim potansiyel: yıldız (dalda oturan çocuk).",4,
  "İki durumdan yalnız birini doğru yazan 2 puan alır."),
 ("Hem kinetik hem çekim potansiyel enerjisine sahip olan durum hangisidir? Nedenini yazınız.","Daire (uçurtma); hem hareket etmekte hem de yerden yüksekte bulunmaktadır.",3,
  "Daireyi seçip gerekçe yazmayan 2 puan alır."),
 ("Baklava işaretiyle gösterilen trampolinde hangi enerji türü depolanmıştır? Karedeki çocuğun enerjisi hakkında ne söylenebilir?","Trampolinde esneklik potansiyel enerjisi depolanmıştır (yatak gerilmiştir). Çimde hareketsiz oturan çocuğun kinetik ve çekim potansiyel enerjisi yoktur.",3,
  "İki bölümden yalnız birini doğru yazan 1 puan; trampolin için 'potansiyel' deyip türünü belirtmeyen 2 puan alır.")],"P44")

# O4
CIZ["P45"]=venn(["Hareketten\nkaynaklanır"],["Birimi\njoule'dür"],["Konumdan\nkaynaklanır"],"Kinetik enerji","Potansiyel enerji")
o("karşılaştırma","orta",
"Defne, kinetik ve potansiyel enerjiyi karşılaştırmak için bir Venn şeması çizmeye başladı ve şemaya üç özellik yazdı.",
[("Ortak bölgeye eklenebilecek bir özellik daha yazınız ve nedenini açıklayınız.","Kütle arttıkça artar (kütleye bağlıdır); kinetik enerji ve çekim potansiyel enerjisi aynı koşullarda kütlesi büyük olan cisimde daha büyüktür. (Ya da: enerji türleridir, birbirine dönüşebilir.)",3,
  "Uygun özelliği yazıp gerekçe vermeyen 2 puan alır."),
 ("Kinetik enerji bölümüne, enerjinin bağlı olduğu etkenle ilgili bir özellik ekleyiniz.","Hız arttıkça artar; duran cisimde sıfırdır.",3,
  "'Hıza bağlıdır' deyip artış yönünü belirtmeyen 2 puan alır."),
 ("Potansiyel enerji bölümüne, potansiyel enerjinin iki çeşidini ve her birinin bağlı olduğu bir etkeni yazınız.","Çekim potansiyel enerjisi: yükseklik (ve kütle) arttıkça artar. Esneklik potansiyel enerjisi: sıkışma ya da gerilme miktarı arttıkça artar.",4,
  "İki çeşidi adlandırıp etkenlerini yazmayan 2 puan; bir çeşidi etkeniyle doğru yazan 2 puan alır.")],"P45")

# O5
o("görüş değerlendirme","orta",
"Bir bisikletli, tepenin üstünde durup soluklanıyor, sonra yokuş aşağı iniyor ve vadideki düz yolda hızla ilerliyor. Vadideki düz yol başlangıç düzeyidir. İki arkadaş şunları söylüyor:\nKuzey: Bisikletli tepede dururken hiç enerjisi yoktu.\nIrmak: Bisikletli düz yolda hızla giderken çekim potansiyel enerjisi vardır.",
[("Kuzey'in görüşünü değerlendirip düzeltiniz.","Yanlıştır. Bisikletli tepede dururken kinetik enerjisi yoktur ama yüksekte olduğu için çekim potansiyel enerjisi vardır.",4,
  "'Yanlış' deyip yalnız 'enerjisi vardı' diyen ama türünü belirtmeyen 2 puan alır."),
 ("Irmak'ın görüşünü değerlendirip düzeltiniz.","Yanlıştır. Düz yol başlangıç düzeyi olduğundan çekim potansiyel enerjisi yoktur; hareket ettiği için kinetik enerjisi vardır.",4,
  "'Yanlış' deyip gerekçede yalnız bir enerji türüne değinen 2 puan alır."),
 ("Bisikletlinin yokuştan inerken sahip olduğu enerji türlerini yazınız.","Hem kinetik (hareket ediyor) hem çekim potansiyel enerjisi (henüz vadi tabanından yüksekte).",2,
  "İki türden yalnız birini yazan 1 puan alır.")])

# O6
CIZ["P46"]=arabalar([("K","2 kg","3 m/s",1.5),("L","2 kg","6 m/s",3.0),("M","4 kg","3 m/s",1.5)],gen=(4.6,3.6))
o("karşılaştırma","orta",
"Bir oyuncak araba yarışında üç arabanın kütleleri ve hızları şemada gösterilmiştir.",
[("K ve L arabalarının kinetik enerjilerini karşılaştırınız ve gerekçesini yazınız.","L'nin kinetik enerjisi büyüktür; kütleleri eşit, L'nin hızı daha büyüktür.",3,
  "Doğru karşılaştırıp gerekçe yazmayan 2 puan alır."),
 ("K ve M arabalarının kinetik enerjilerini karşılaştırınız ve gerekçesini yazınız.","M'nin kinetik enerjisi büyüktür; hızları eşit, M'nin kütlesi daha büyüktür.",3,
  "Doğru karşılaştırıp gerekçe yazmayan 2 puan alır."),
 ("Kinetik enerjinin kütleye bağlılığını gösteren bir deney için hangi iki arabayı seçersiniz? Neden?","K ve M; hızları aynı, yalnız kütleleri farklı olduğu için sonuçtaki fark kütleye bağlanabilir.",4,
  "Doğru ikiliyi seçip gerekçe yazmayan 2 puan; L ve M'yi seçip kütlenin etkisini görmek istediğini yazan 1 puan alır.")],"P46")

# O7 — deney tasarlatan
GEM["P47"]=("""Single top-down view of materials neatly arranged on a white laboratory table, each separate: two springs of the same length but clearly different thickness (one made of thin wire, one made of thick wire); a short transparent vertical tube that a spring fits into; one small light plastic ball; a tall vertical measuring stick on a stand; a ruler. No people, no hands. No text, letters or numbers readable anywhere.""",[])
o("deney tasarımı","zor",
"Mühendislik kulübünden Kerem, 'Yayın türü, depolanan esneklik potansiyel enerjisini etkiler mi?' sorusunu araştırmak istiyor. Kulübün malzemeleri fotoğraflandı.",
[("Kerem'in deneyinde bağımsız, bağımlı ve kontrol değişkenlerini yazınız.","Bağımsız: yayın türü (ince ya da kalın telli yay). Bağımlı: topun çıktığı yükseklik (enerjinin göstergesi). Kontrol: aynı top, aynı sıkıştırma miktarı, aynı tüp, ölçümün aynı yöntemle yapılması.",4,
  "Bağımsız ve bağımlı değişkenleri yazan 2 puan; kontrol değişkenlerinden 'aynı sıkıştırma miktarı'nı yazan 1, bir başkasını yazan 1 puan daha alır."),
 ("Deneyin adımlarını yazınız.","1) İnce yayı tüpe yerleştirip cetvelle 2 cm sıkıştırmak. 2) Topu yayın üstüne koyup yayı serbest bırakmak, topun çıktığı yüksekliği ölçüm çubuğundan okumak. 3) Aynı işlemi kalın yayla aynı sıkıştırmayla yapmak. 4) Her yay için ölçümü üçer kez tekrarlayıp ortalamaları karşılaştırmak.",4,
  "Yayların aynı miktarda sıkıştırıldığı belirtilmeden adımlar yazılmışsa 2 puan; tekrar ve ortalama dışında her şey doğruysa 3 puan verilir."),
 ("Ölçümleri tekrarlamak neden önemlidir?","Tek ölçümde yapılabilecek okuma ya da bırakma hatalarının etkisini azaltmak ve sonucun güvenilir olmasını sağlamak için.",2,
  "Yalnız 'doğru sonuç için' diyen cevap 1 puan alır.")],"P47")

# O8
def poster():
    def f(ax):
        ax.add_patch(mp.FancyBboxPatch((0,0),10,5.6,boxstyle="round,pad=.1",fc="#fff8e1",ec="#f9a825",lw=2))
        ax.text(5,5.15,"ENERJİ POSTERİ (Emir)",ha="center",fontsize=11,weight="bold",color="#e65100")
        sat=["1. Kinetik enerji: Cismin hareketinden kaynaklanır; kütle ve hız arttıkça artar.",
             "2. Çekim potansiyel enerjisi: Yükseklik arttıkça azalır.",
             "3. Esneklik potansiyel enerjisi: Yalnız sıkıştırılan yaylarda bulunur,",
             "    gerilen lastiklerde bulunmaz.",
             "4. Benzerlik: İki enerjinin de birimi newtondur.",
             "5. Farklılık: Hareketsiz cismin kinetik enerjisi yoktur."]
        for i,t in enumerate(sat): ax.text(.35,4.4-i*.75,t,fontsize=9,va="center")
        ax.set_xlim(-.2,10.2); ax.set_ylim(-.2,5.8); ax.axis("off")
    return (f,(6.0,3.4))
CIZ["P48"]=poster()
o("hata bulma","zor",
"Emir, kinetik ve potansiyel enerjinin özelliklerini anlatan bir poster hazırladı. Öğretmeni posterde üç hatalı bilgi olduğunu söyledi.",
[("Posterdeki hatalı bilgileri numaralarıyla yazınız.","2, 3 ve 4 numaralı bilgiler hatalıdır.",3,
  "Üç hatadan ikisini bulan 2 puan, birini bulan 1 puan alır; doğru bir bilgiyi hatalı sayan cevaptan 1 puan düşülür."),
 ("Bulduğunuz her hatayı düzeltiniz.","2: Çekim potansiyel enerjisi yükseklik arttıkça artar. 3: Esneklik potansiyel enerjisi gerilen, sıkışan ya da bükülen her esnek cisimde depolanır. 4: İki enerjinin de birimi joule'dür.",5,
  "Her doğru düzeltme için puan verilir: 2. bilgi 2 puan, 3. bilgi 2 puan, 4. bilgi 1 puan."),
 ("Postere eklenebilecek, iki enerji türü arasındaki bir farklılık daha yazınız.","Kinetik enerji hıza bağlıdır, potansiyel enerji hıza bağlı değildir. (Ya da: potansiyel enerji konum ve biçimden, kinetik enerji hareketten kaynaklanır.)",2,
  "Farklılığı tek enerji türü için yazıp karşılaştırma yapmayan cevap 1 puan alır.")],"P48")

# O9
GEM["P49"]=("""Three equal panels in one row, side view, showing the same girl in a park using the same wooden slingshot and the same small soft ball. Panel 1: she holds the slingshot with the rubber band not pulled at all, the ball resting in the pouch. Panel 2: she pulls the rubber band back a little, about half of her arm length. Panel 3: she pulls the rubber band back fully, as far as her arm can reach. A faint dashed vertical line marks the slingshot frame in each panel so the pull distance is comparable. No text, letters or numbers; leave an empty band under the panels.""",["1. kare","2. kare","3. kare"])
o("gözlem yorumlama","orta",
"Parkta sapanla hedefe yumuşak top atan Sinem'in atıştan hemen önceki üç farklı anı fotoğraflandı.",
[("Hangi karede sapanın lastiğinde esneklik potansiyel enerjisi depolanmamıştır? Nedenini yazınız.","1. karede; lastik gerilmemiştir, biçimi değişmediği için enerji depolanmaz.",3,
  "1. kareyi seçip gerekçe yazmayan 2 puan alır."),
 ("2. ve 3. karelerdeki lastiklerin depoladığı enerjileri karşılaştırınız.","3. karede lastik daha çok gerildiği için daha çok esneklik potansiyel enerjisi depolar.",3,
  "Doğru karşılaştırıp gerekçe yazmayan 2 puan alır."),
 ("Top bırakıldıktan sonra havada ilerlerken hangi enerji türlerine sahiptir? Gerekçesiyle yazınız.","Kinetik enerji (hareket ediyor) ve çekim potansiyel enerjisi (yerden yüksekte).",4,
  "İki türden yalnız birini gerekçesiyle yazan 2 puan; ikisini gerekçesiz yazan 2 puan alır.")],"P49")

# O10
CIZ["P50"]=tbl(["Cisim","Hareketli mi?","Yerden yüksekte mi?","Sıkışmış ya da gerilmiş mi?"],
 [["Kalkış pistinde hızlanan uçak","Evet","Hayır","Hayır"],["Duvardaki saat","Hayır","Evet","Hayır"],["Kurulmuş oyuncak araba (masada bekliyor)","Hayır","Evet","Evet"],
  ["Uçan arı","Evet","Evet","Hayır"],["Yerdeki kum torbası","Hayır","Hayır","Hayır"]],gen=(6.0,2.4))
o("sınıflandırma","kolay",
"Fen kulübü, beş cismin durumunu bir matris tabloya kaydetti. Yer, başlangıç düzeyidir.",
[("Kinetik enerjisi olan cisimleri yazınız.","Kalkış pistinde hızlanan uçak ve uçan arı.",2,
  "İki cisimden yalnız birini yazan 1 puan alır."),
 ("Masada bekleyen kurulmuş oyuncak arabanın sahip olduğu enerji türlerini tablodaki verilere dayanarak yazınız.","Çekim potansiyel enerjisi (masada, yerden yüksekte) ve esneklik potansiyel enerjisi (içindeki yay sıkışmış). Hareket etmediği için kinetik enerjisi yoktur.",4,
  "İki potansiyel enerji türünden yalnız birini yazan 2 puan; kinetik enerji de ekleyen cevaptan 1 puan düşülür."),
 ("Tablodaki hangi cismin hiçbir enerji türüne sahip olmadığı söylenebilir? Bu cisme çekim potansiyel enerjisi kazandırmak için ne yapılabilir?","Yerdeki kum torbası. Torba yerden yukarı kaldırılıp yüksek bir yere konursa çekim potansiyel enerjisi kazanır.",4,
  "Cismi doğru bulup öneri yazmayan 2 puan alır.")],"P50")

# O11
o("neden-sonuç","orta",
"Bir apartmanın girişine 'Balkon korkuluklarına saksı koymayınız!' uyarısı asılmıştır. Yönetici, uyarının fen bilimleriyle açıklanmasını istiyor.",
[("Korkuluktaki saksının sahip olduğu enerji türünü ve bu enerjinin kaynağını yazınız.","Çekim potansiyel enerjisi; saksının yerden yüksekte bulunmasından kaynaklanır.",3,
  "Yalnız 'potansiyel enerji' deyip kaynağını yazmayan 2 puan alır."),
 ("Aynı saksı daha üst kattaki bir balkonda olsaydı tehlike neden daha büyük olurdu?","Yükseklik arttıkça çekim potansiyel enerjisi artar; düşen saksının çarpma etkisi daha büyük olur.",3,
  "'Daha yüksek' deyip enerjiyle ilişkilendirmeyen 1 puan alır."),
 ("Aynı kattaki iki saksıdan hangisi daha tehlikelidir? Açıklayınız.","Kütlesi büyük olan saksı; aynı yükseklikte kütlesi büyük olan cismin çekim potansiyel enerjisi daha büyüktür.",4,
  "Büyük kütleli saksıyı seçip gerekçe yazmayan 2 puan alır.")])

# O12
GEM["P51"]=("""Two equal panels side by side, side view of the same mountain valley. Panel 1: a tall concrete dam holds a big lake; the lake surface is high, close to the top of the dam wall. Panel 2: the same dam during a long drought; the lake surface is very low, near the bottom of the dam wall, with dry cracked lake bed visible above the water. The small power station at the foot of the dam is the same in both panels. No people. No text, letters or numbers; leave an empty band under the panels.""",["Bahar","Kuraklık"])
o("karşılaştırma","zor",
"Bir hidroelektrik santralinin barajı, baharda ve uzun bir kuraklık döneminde fotoğraflanmıştır.",
[("Hangi fotoğraftaki barajda su daha çok çekim potansiyel enerjisi depolamaktadır? İki nedeniyle açıklayınız.","Bahar fotoğrafındaki; su seviyesi daha yüksektir ve barajda daha çok (daha büyük kütlede) su vardır.",4,
  "Doğru fotoğrafı seçip yalnız bir nedeni yazan 2 puan alır."),
 ("Göldeki durgun suyun kinetik enerjisi hakkında ne söylenebilir? Su santrale doğru aktığında bu durum nasıl değişir?","Durgun suyun kinetik enerjisi yoktur (ya da çok azdır); su aktığında hareket ettiği için kinetik enerji kazanır.",3,
  "İki bölümden yalnız birini doğru yazan 1 puan alır."),
 ("Kuraklık döneminde santralin daha az elektrik üretmesini enerji kavramıyla açıklayınız.","Barajdaki su azaldığı ve seviyesi düştüğü için depolanan çekim potansiyel enerjisi azalır; santrale aktarılabilecek enerji de azalır.",3,
  "'Su azaldı' deyip potansiyel enerjiyle ilişkilendirmeyen 1 puan alır.")],"P51")

# O13
CIZ["P52"]=g2(cizgi([0,1,2,3,4],[[0,15,30,45,60],[0,25,50,75,100]],["İnce telli yay","Kalın telli yay"],"Yayın gerilme miktarı (cm)","Fırlatılan bilyenin gittiği uzaklık (cm)"),(5.4,3.0))
o("grafik yorumlama","zor",
"Bir öğrenci aynı uzunluktaki ince ve kalın telli iki yayı farklı miktarlarda gerip aynı bilyeyi fırlattı. Bilyenin gittiği uzaklık, yayda depolanan esneklik potansiyel enerjisinin göstergesidir.",
[("Grafiğe göre gerilme miktarı ile depolanan enerji arasındaki ilişkiyi yazınız.","İki yayda da gerilme miktarı arttıkça bilye daha uzağa gitmiştir; gerilme arttıkça esneklik potansiyel enerjisi artar.",3,
  "İlişkiyi yalnız bir yay için yazan 2 puan alır."),
 ("Aynı gerilme miktarında hangi yay daha çok enerji depolar? Grafikten bir kanıt gösteriniz.","Kalın telli yay; örneğin 2 cm gerilmede bilye kalın telli yayla 50 cm, ince telli yayla 30 cm gitmiştir.",4,
  "Doğru yayı seçip kanıt göstermeyen 2 puan alır."),
 ("İnce telli yayla bilyeyi 75 cm uzağa fırlatmak için yayın yaklaşık ne kadar gerilmesi gerektiğini tahmin ediniz ve nasıl düşündüğünüzü yazınız.","Yaklaşık 5 cm; ince telli yayda her 1 cm gerilme bilyeyi yaklaşık 15 cm daha uzağa gönderir (60 cm'den 15 cm sonra 75 cm).",3,
  "4-6 cm arasında bir tahmin yazıp akıl yürütmeyi göstermeyen 2 puan alır.")],"P52")

# O14 — deney tasarlatan
GEM["P53"]=("""Single side-view scene on a long laboratory table: a short wooden ramp is placed at the left end of the table; its height can be changed by stacking books under its raised end (show two books under it now, and two more books lying next to it). A small toy cart sits at the top of the ramp. At the bottom of the ramp, on the flat table, a small wooden block rests a short distance in front of the ramp. A ruler lies along the table next to the block. No people. No text, letters or numbers readable anywhere.""",[])
o("deney tasarımı","zor",
"Ece, 'Bir cismin hızı arttıkça kinetik enerjisi artar mı?' sorusunu araştırmak istiyor. Hazırladığı düzenekte rampadan inen oyuncak araba, masadaki tahta bloğa çarpacak.",
[("Ece arabanın bloğa çarpma hızını nasıl değiştirebilir? Kinetik enerjinin göstergesi olarak neyi ölçmelidir?","Rampanın yüksekliğini (altındaki kitap sayısını) değiştirerek hızı değiştirebilir. Kinetik enerjinin göstergesi olarak bloğun kayma uzaklığını cetvelle ölçmelidir.",4,
  "İki bölümden yalnız birini doğru yazan 2 puan alır."),
 ("Deneyde sabit tutulması gereken en az üç değişkeni yazınız.","Aynı araba (kütle), aynı blok, bloğun rampadan uzaklığı, masanın yüzeyi, arabanın rampadaki başlangıç noktası.",3,
  "İki değişken yazan 2 puan, bir değişken yazan 1 puan alır."),
 ("Ece'nin hipotezi doğruysa ölçümlerde ne görmesi beklenir?","Rampa yükseldikçe (araba daha hızlı çarptıkça) blok daha uzağa kayar.",3,
  "Yalnız 'blok kayar' diyen, değişimin yönünü belirtmeyen cevap 1 puan alır.")],"P53")

# O15
CIZ["P54"]=g2(cubuk(["K\n0,5 kg","L\n1 kg","M\n1,5 kg","N\n2 kg"],[4,8,12,16],"Bloğun kayma uzaklığı (cm)",renk="#80cbc4",ylim=(0,19)),(5.4,3.0))
o("veri yorumlama","orta",
"Bir okul deneyinde kütleleri farklı dört araba, aynı rampanın aynı noktasından bırakılarak aynı hızla bir bloğa çarptırıldı. Bloğun kayma uzaklıkları sütun grafiğinde gösterilmiştir.",
[("Grafikteki verilere göre kütle ile kinetik enerji arasındaki ilişkiyi yazınız.","Hızları aynıyken kütle arttıkça bloğun kayma uzaklığı, dolayısıyla kinetik enerji artmıştır.",3,
  "İlişkiyi yazıp hızın aynı olduğuna değinmeyen 2 puan alır."),
 ("Arabaların aynı noktadan bırakılmasının deney için önemi nedir?","Arabaların bloğa aynı hızla çarpmasını sağlar; böylece sonuçtaki fark yalnız kütleye bağlanabilir.",3,
  "Yalnız 'adil olsun diye' diyen cevap 1 puan alır."),
 ("Kütlesi 2,5 kg olan bir araba aynı noktadan bırakılsaydı blok yaklaşık kaç cm kayardı? Nasıl tahmin ettiğinizi yazınız.","Yaklaşık 20 cm; her 0,5 kg artışta kayma 4 cm artmaktadır.",4,
  "18-22 cm arası bir tahmini gerekçesiz yazan 2 puan alır.")],"P54")
