KOD="F.8.1.2.1"; AD="İklim ve hava olayları arasındaki farkı açıklar."
from ciz import *
import math, textwrap
from matplotlib.patches import Polygon, Rectangle, Circle, Ellipse, FancyBboxPatch

# ---------------------------------------------------------------- bu kazanıma özgü çizim yardımcıları
AY=["O","Ş","M","N","M","H","T","A","E","E","K","A"]
def klimagram(sic,yag,baslik="",gen=(4.6,3.0),ylim_s=(-10,30),ylim_y=(0,250)):
    def f(ax):
        x=np.arange(12); ax2=ax.twinx()
        ax2.bar(x,yag,color="#90caf9",ec="#1565c0",width=.65,zorder=1); ax2.set_ylim(*ylim_y); ax2.set_ylabel("Ortalama yağış (mm)",color="#1565c0",fontsize=9)
        ax.plot(x,sic,"-o",c="#e53935",ms=4,zorder=3); ax.set_ylim(*ylim_s); ax.set_ylabel("Ortalama sıcaklık (°C)",color="#c62828",fontsize=9)
        ax.set_zorder(ax2.get_zorder()+1); ax.patch.set_visible(False)
        ax.set_xticks(x); ax.set_xticklabels(["Oca","Şub","Mar","Nis","May","Haz","Tem","Ağu","Eyl","Eki","Kas","Ara"],fontsize=8,rotation=45)
        ax.axhline(0,c="#999",lw=.6); ax.grid(alpha=.25)
        if baslik: ax.set_title(baslik,fontsize=9.5)
    return (f,gen)
def klimagramlar(veri,gen=(6.6,2.6)):
    """veri: [(başlık, sıcaklık, yağış)]"""
    def f(ax):
        fig=ax.figure; ax.remove(); n=len(veri)
        for i,(b,s,y) in enumerate(veri):
            a=fig.add_subplot(1,n,i+1); x=np.arange(12); a2=a.twinx()
            a2.bar(x,y,color="#90caf9",ec="#1565c0",width=.65); a2.set_ylim(0,260)
            a.plot(x,s,"-o",c="#e53935",ms=3); a.set_ylim(min(-10,min(min(v[1]) for v in veri)-3),30); a.set_zorder(a2.get_zorder()+1); a.patch.set_visible(False)
            a.set_xticks([0,3,6,9]); a.set_xticklabels(["Oca","Nis","Tem","Eki"],fontsize=7.5); a.set_title(b,fontsize=10,weight="bold"); a.axhline(0,c="#999",lw=.6)
            a.tick_params(axis="y",labelsize=7.5,colors="#c62828"); a2.tick_params(axis="y",labelsize=7.5,colors="#1565c0")
            if i==0: a.set_ylabel("Sıcaklık (°C)",fontsize=8,color="#c62828")
            if i==n-1: a2.set_ylabel("Yağış (mm)",fontsize=8,color="#1565c0")
    return (f,gen)
def _ok(ax,a,b,c="#333",lw=1.8,rad=0): ax.annotate("",b,a,arrowprops=dict(arrowstyle="-|>",lw=lw,color=c,connectionstyle=f"arc3,rad={rad}"))
def meltem(gunduz=True,et_basinc=False,et_harf=None,gen=(5,2.6)):
    def f(ax):
        ax.add_patch(Rectangle((-4,-1),4,1,fc="#64b5f6",ec="none")); ax.add_patch(Rectangle((0,-1),4,1.15,fc="#a1887f",ec="none"))
        ax.text(-2,-.55,"Deniz",ha="center",fontsize=10,weight="bold",color="white"); ax.text(2,-.45,"Kara",ha="center",fontsize=10,weight="bold",color="white")
        if gunduz: ax.add_patch(Circle((3.4,2.6),.3,fc="#ffd54f",ec="#f57f17"))
        else: ax.add_patch(Circle((3.4,2.6),.28,fc="#eeeeee",ec="#9e9e9e")); ax.add_patch(Circle((3.52,2.68),.24,fc="white",ec="none"))
        y0,y1=.45,2.1
        if gunduz:
            _ok(ax,(-2.2,y0),(1.8,y0)); _ok(ax,(2,y0+.1),(2,y1-.1)); _ok(ax,(1.8,y1),(-2.2,y1)); _ok(ax,(-2.4,y1-.1),(-2.4,y0+.1))
        else:
            _ok(ax,(1.8,y0),(-2.2,y0)); _ok(ax,(-2.4,y0+.1),(-2.4,y1-.1)); _ok(ax,(-2.2,y1),(1.8,y1)); _ok(ax,(2,y1-.1),(2,y0+.1))
        if et_harf:
            for (t,x,y) in zip(et_harf,(-2.4,2.0),(1.3,1.3)): ax.text(x+(.35 if x<0 else .35),y,t,fontsize=12,weight="bold",color="#b71c1c")
        ax.set_xlim(-4,4); ax.set_ylim(-1,3.0); ax.set_aspect("equal"); ax.axis("off")
    return (f,gen)
def basinc_harita(merk,oklar=(),gen=(4.6,2.8),xl=(-3,3),yl=(-1.8,1.8)):
    """merk: [(x,y,'Y'/'A',etiket)], oklar: [(x0,y0,x1,y1,et)]"""
    def f(ax):
        ax.add_patch(Rectangle((xl[0],yl[0]),xl[1]-xl[0],yl[1]-yl[0],fc="#f1f8e9",ec="#999"))
        for x,y,t,e in merk:
            ax.add_patch(Circle((x,y),.42,fc="#ef9a9a" if t=="A" else "#90caf9",ec="#333",zorder=3))
            ax.text(x,y,t,ha="center",va="center",fontsize=14,weight="bold",zorder=4)
            if e: ax.text(x,y-.62,e,ha="center",va="top",fontsize=9)
        for x0,y0,x1,y1,e in oklar:
            _ok(ax,(x0,y0),(x1,y1),c="#1565c0",lw=1.6); dik=abs(x0-x1)<.01; ax.text((x0+x1)/2+(.25 if dik else 0),(y0+y1)/2+(0 if dik else .2),e,ha="center",va="center" if dik else "bottom",fontsize=10.5,weight="bold",color="#0d47a1")
        ax.text(xl[0]+.1,yl[1]-.15,"Y: yüksek basınç   A: alçak basınç",fontsize=8,va="top")
        ax.set_xlim(*xl); ax.set_ylim(*yl); ax.set_aspect("equal"); ax.axis("off")
    return (f,gen)
def kartlar(gunler,gen=(6,1.9)):
    """gunler: [(gün, durum, en yüksek, en düşük)]"""
    def f(ax):
        n=len(gunler)
        for i,(g,d,h,l) in enumerate(gunler):
            ax.add_patch(FancyBboxPatch((i*1.25,0),1.1,1.6,boxstyle="round,pad=.03",fc="#e3f2fd",ec="#1565c0"))
            ax.text(i*1.25+.55,1.4,g,ha="center",fontsize=9,weight="bold"); ax.text(i*1.25+.55,.95,textwrap.fill(d,9),ha="center",va="center",fontsize=8)
            ax.text(i*1.25+.55,.42,f"{h}°",ha="center",fontsize=10,color="#c62828",weight="bold"); ax.text(i*1.25+.55,.14,f"{l}°",ha="center",fontsize=9,color="#1565c0")
        ax.set_xlim(-.1,n*1.25); ax.set_ylim(-.1,1.7); ax.set_aspect("equal"); ax.axis("off")
    return (f,gen)
def agac(ifade):
    def kutu(ax,x,y,t): ax.text(x,y,textwrap.fill(t,18),ha="center",va="center",fontsize=8.3,bbox=dict(boxstyle="round,pad=.35",fc="#e3f2fd",ec="#1565c0",lw=1.2),zorder=3)
    def f(ax):
        ax.set_xlim(-.4,12.4); ax.set_ylim(.2,7.8); ax.axis("off")
        X=[1.3,5.0,8.7]; ys=[[4],[6,2],[7,5,3,1]]; k=0
        for lv in range(3):
            for j,y in enumerate(ys[lv]):
                kutu(ax,X[lv],y,ifade[k]); k+=1
                hed=[(X[lv+1]-1.3,yy) for yy in ys[lv+1][2*j:2*j+2]] if lv<2 else [(11.2,y+.42),(11.2,y-.42)]
                for nn,((tx,ty),e) in enumerate(zip(hed,("D","Y"))):
                    a=(X[lv]+1.3,y); ax.annotate("",(tx,ty),a,arrowprops=dict(arrowstyle="-|>",lw=1.1,color="#555"))
                    ax.text((a[0]+tx)/2,(a[1]+ty)/2+(.2 if e=="D" else -.2),e,ha="center",va="center",fontsize=9,weight="bold",color="#2e7d32" if e=="D" else "#c62828")
                    if lv==2: ax.text(tx+.45,ty,str(2*j+nn+1),ha="center",va="center",fontsize=9,weight="bold",bbox=dict(boxstyle="circle,pad=.25",fc="#fff9c4",ec="#555"))
        ax.text(11.65,7.7,"Çıkış",ha="center",fontsize=9,weight="bold")
    return (f,(6,4.6))
def vir(c):
    import matplotlib.ticker as mt
    fn,gen=c
    def f(ax): fn(ax); ax.yaxis.set_major_formatter(mt.FuncFormatter(lambda v,_: f"{v:g}".replace(".",",")))
    return (f,gen)

CIZ={}; GEM={}; T=[]; O=[]
def q(tip,kalip,z,k,s,cel,coz,g=None,**e):
    d=dict(tip=tip,kalip=kalip,z=z,k=k,s=s,cel=cel,coz=coz); d.update(e)
    if g: d["g"]=g
    T.append(d)

# ===================== TEST =====================
# 1
CIZ["P01"]=klimagram([10,11,13,16,20,25,28,28,25,20,15,11],[230,150,90,45,25,8,3,4,15,70,140,240])
q("grafik_yorumlama","grafikli","kolay",
"Bir coğrafya öğretmeni, bir kıyı şehrinin 30 yıllık aylık ortalama sıcaklık ve yağış değerlerini aynı grafikte gösteriyor.\n\n**Grafiğe göre bu şehrin iklimi için hangisi doğrudur?**",
["Yazları sıcak ve kurak, kışları ılık ve yağışlıdır.","Yazları serin ve yağışlı, kışları soğuk ve karlıdır.","Her mevsim bol yağış alır, sıcaklık farkı azdır.","Yazları sıcak ve yağışlı, kışları soğuk ve kurak geçer."],
[None,"Grafikte Temmuz-Ağustos ortalaması 28 °C'dir; yazlar serin değildir. Kış ortalaması da 0 °C'nin üstündedir.",
 "Yaz aylarında yağış 3-8 mm'ye kadar düşer; her mevsim bol yağış alan bir iklim değildir.",
 "Yağış yazın değil kışın fazladır; ilişki ters kurulmuştur."],
"Grafikte yaz aylarında ortalama sıcaklık 25-28 °C, yağış ise 3-8 mm'dir; yazlar sıcak ve kurak geçer. Kış aylarında sıcaklık 10-11 °C civarında kalır ve yağış 230-240 mm'ye çıkar; kışlar ılık ve yağışlıdır. Bu özellikler 30 yıllık ortalamalardan çıkarıldığı için bir hava durumunu değil şehrin iklimini anlatır.","P01")
# 2
q("kavram_tanima","bağlam","kolay",
"Akşam haberlerini izleyen Derya, coğrafya ödevi için bir yerin iklimini anlatan bir cümle arıyor. Sunucunun söylediği dört cümleyi defterine not ediyor.\n\n**Derya'nın ödevinde kullanabileceği cümle aşağıdakilerden hangisidir?**",
["Antalya'da yazlar genellikle sıcak ve kurak geçer.","Yarın İstanbul'da öğleden sonra sağanak yağış bekleniyor.","Bu sabah Erzurum'da sıcaklık −18 °C'ye kadar düştü.","Hafta sonu Ege kıyılarında rüzgâr kuvvetli esecek."],
[None,"Yarın beklenen yağış kısa süreli bir hava olayıdır; tahmin bilgisidir.","Bir sabaha ait ölçüm, o anki hava durumunu anlatır.","Hafta sonuna ait rüzgâr bilgisi kısa süreli bir hava tahminidir."],
"İklim, geniş bir alanda uzun yıllar boyunca görülen hava olaylarının ortalamasıdır. \"Antalya'da yazlar genellikle sıcak ve kurak geçer.\" cümlesi uzun süreli ve genel bir durumu anlattığı için iklim bilgisidir. Diğer cümleler belirli bir güne, sabaha ya da hafta sonuna ait kısa süreli hava olaylarını anlatır.",kurgu="KG18")
# 3
def _p02(ax):
    s=["06","08","10","12","14","16","18","20","22"]; v=[9,12,17,21,24,23,19,15,12]
    ax.plot(s,v,"-o",c="#e53935"); ax.set_xlabel("Saat"); ax.set_ylabel("Hava sıcaklığı (°C)"); ax.set_ylim(0,28); ax.grid(alpha=.3); ax.spines[["top","right"]].set_visible(False)
    for i,x in enumerate(v): ax.text(i,x+1,str(x),ha="center",fontsize=8.5)
CIZ["P02"]=(_p02,(4.8,2.8))
q("veri_yorumlama","grafikli","kolay",
"Konya'da yaşayan Ahmet, 12 Mayıs günü okul bahçesindeki termometreden iki saatte bir hava sıcaklığını okuyup grafiğe işliyor. Ardından \"Bu grafik Konya'nın iklimini gösteriyor.\" diyor.\n\n**Ahmet'in yorumunun neden yanlış olduğunu en iyi açıklayan ifade hangisidir?**",
["Grafik yalnız bir güne ait ölçümlerden oluştuğu için hava durumunu gösterir, iklimi göstermez.",
 "Grafikte en yüksek sıcaklık öğleden sonra ölçüldüğü için grafik güvenilir değildir.",
 "İklimi belirlemek için sıcaklık değil yalnız yağış ölçülmelidir.",
 "Grafik gece saatlerini içermediği için iklimi göstermez; gece ölçümü eklenirse gösterir."],
[None,"En yüksek sıcaklığın öğleden sonra ölçülmesi beklenen bir durumdur; ölçümün güvenilirliğiyle ilgili değildir.",
 "İklim sıcaklık, yağış, nem, rüzgâr gibi birçok öğenin uzun yıllık ortalamasıyla belirlenir; sıcaklık da gereklidir.",
 "Gece ölçümleri eklense de veri yine tek bir güne ait olur; iklim için uzun yıllık veri gerekir."],
"Grafik, 12 Mayıs gününe ait iki saatlik ölçümleri göstermektedir; sıcaklık sabah 9 °C'den öğleden sonra 24 °C'ye çıkıp akşam düşmüştür. Bu, Konya'da o gün yaşanan hava durumudur. İklimden söz edebilmek için aynı yerde uzun yıllar (en az 30 yıl) boyunca toplanan verilerin ortalaması gerekir. D seçeneği eksikliğin gece saatlerinde olduğunu sanan öğrencinin seçeneğidir; asıl eksik, verinin süresidir.","P02")
# 4
GEM["P03"]=("""One panel: a small fenced meteorological observation station on short green grass, side view, clear day. Four instruments are spread out clearly with space between them, left to right: (1) a white wooden louvered Stevenson screen box on four legs (thermometer shelter); (2) a tall pole with a cup anemometer (three rotating cups) at the top; (3) a separate shorter pole with a wind vane (arrow-shaped weather vane) at the top; (4) a cylindrical metal rain gauge standing on the ground. No people, no text, no numbers, no letters on the wind vane.""",["1","2","3","4"])
q("esleştirme","görselli","orta",
"Bir meteoroloji istasyonunu ziyaret eden öğrencilere görevli, istasyondaki dört ölçüm düzeneğini gösteriyor.\n\n**İstasyondaki düzenekler ile ölçtükleri büyüklükler hangi seçenekte doğru eşleştirilmiştir?**",
["1: sıcaklık ve nem — 2: rüzgârın hızı — 3: rüzgârın yönü — 4: yağış miktarı",
 "1: yağış miktarı — 2: rüzgârın yönü — 3: rüzgârın hızı — 4: sıcaklık ve nem",
 "1: sıcaklık ve nem — 2: rüzgârın yönü — 3: rüzgârın hızı — 4: yağış miktarı",
 "1: hava basıncı — 2: rüzgârın hızı — 3: rüzgârın yönü — 4: sıcaklık"],
[None,"Beyaz panjurlu kutu (1) termometre ve nem ölçeri güneşten koruyan meteoroloji kafesidir; yağış ölçülmez.",
 "Dönen kepçeler (2) rüzgârın hızını, ok biçimli rüzgâr gülü (3) yönünü gösterir; ikisi yer değiştirmiştir.",
 "4 numaralı silindir yağmur ölçerdir; sıcaklık ölçmez. Basınç da kafeste değil barometreyle ölçülür."],
"1 numaralı beyaz panjurlu kutu, içine termometre ve nem ölçer konan meteoroloji kafesidir. 2 numaralı kepçeli düzenek (anemometre) rüzgârın hızını, 3 numaralı ok biçimli rüzgâr gülü rüzgârın yönünü ölçer. 4 numaralı silindir biçimli kap yağmur ölçerdir. C seçeneği en güçlü çeldiricidir; rüzgâr hızını ve yönünü ölçen düzenekleri karıştırır.","P03")
# 5
CIZ["P04"]=kartlar([("Pzt","Yağmurlu",14,8),("Sal","Yağmurlu",13,7),("Çar","Sağanak",12,7),("Per","Bulutlu",15,8),("Cum","Yağmurlu",14,9)])
q("olumsuz_kok","görselli","orta",
"Trabzon'da yaşayan Ayşe, telefonundaki hava durumu uygulamasında bir haftanın beş gününe ait tahmin kartlarını inceliyor.\n\n**Kartlardaki bilgilere dayanarak aşağıdakilerden hangisi <u>söylenemez</u>?**",
["Trabzon'un iklimi her mevsim yağışlıdır.","Hafta boyunca yağışlı günler çoğunluktadır.","Bu hafta günlük en yüksek sıcaklıklar 12-15 °C arasındadır.","Çarşamba günü en yüksek sıcaklık haftanın en düşük değeridir."],
[None,"Beş günün dördünde yağmur ya da sağanak vardır; bu kartlardan söylenebilir.","Kartlardaki en yüksek değerler 12 ile 15 °C arasındadır.","Çarşamba en yüksek sıcaklık 12 °C ile haftanın en düşüğüdür."],
"Kartlar yalnız bir haftalık hava tahminini gösterir; bu bilgilerden o haftanın hava durumu hakkında çıkarım yapılabilir. Bir yerin \"her mevsim yağışlı\" olduğu ise iklimle ilgili bir yargıdır ve ancak uzun yıllar boyunca toplanan verilerle söylenebilir. Bu bilgi Trabzon için gerçekte doğru olsa da bu kartlardan çıkarılamaz.","P04")
# 6
q(tip="hata_bulma",kalip="bağlam",z="orta",kurgu="KG11",
k="Elif, okul bahçesinde hava sıcaklığını ölçmek için termometreyi öğle güneşi alan beton duvara asıyor ve 38 °C okuyor. Aynı anda okulun yanındaki meteoroloji istasyonu hava sıcaklığını 29 °C olarak bildiriyor. Elif, termometresinin bozuk olmadığından emin.\n\n**Elif'in hava sıcaklığını doğru ölçmek için yapması gereken değişiklik hangisidir?**",
s=["Termometreyi gölgede, hava alan beyaz bir kutuya koymak","Termometreyi güneş alan siyah bir levhaya asmak","Ölçümü aynı duvarda daha uzun süre bekleyerek yapmak","Otuz yıl boyunca aynı duvarda ölçüm yapmak"],
cel=[None,"Koyu yüzeyin sıcaklığı daha iyi gösterdiğini düşünür; siyah levha güneşte havadan daha çok ısınır.",
"Farkın beklemeyle kapanacağını düşünür; güneş alan duvar ısınmayı sürdürdüğü için değer düşmez.",
"İklim için gereken süreyi anlık ölçüme uygular; ölçümün yeri yanlışsa yıllarca yinelenmesi hatayı gidermez."],
coz="Termometre güneş ışınlarını doğrudan aldığında ve ısınmış betona değdiğinde havanın değil, kendisinin ve duvarın sıcaklığını gösterir. Bu yüzden 38 °C, 29 °C'lik hava sıcaklığından yüksektir. Hava sıcaklığını ölçmek için termometre güneşten korunmalı, çevresinde hava dolaşmalıdır. Meteoroloji istasyonlarında bu amaçla içi hava alan beyaz siperler kullanılır.")

# 7
def _p05(ax):
    fig=ax.figure; ax.remove()
    a=fig.add_subplot(1,2,1); g=np.arange(1,32); rng=np.random.RandomState(4); v=np.round(4+3*np.sin(g/3)+rng.uniform(-3,3,31))
    a.bar(g,v,color="#ef9a9a",ec="#c62828",width=.8); a.set_title("A: 2024 Ocak, günlük öğle sıcaklığı",fontsize=9); a.set_xlabel("Gün",fontsize=8.5); a.set_ylabel("°C",fontsize=8.5); a.tick_params(labelsize=7.5); a.set_ylim(-4,12)
    b=fig.add_subplot(1,2,2); y=np.arange(1991,2021); rng=np.random.RandomState(7); w=np.round(4.2+rng.uniform(-1.2,1.2,30),1)
    b.plot(y,w,"-o",ms=2.5,c="#1565c0"); b.axhline(w.mean(),c="#333",ls="--",lw=1); b.text(1991,8.5,f"30 yıllık ortalama ≈ {w.mean():.1f} °C".replace(".",","),fontsize=8)
    b.set_title("B: 1991-2020 Ocak ortalamaları",fontsize=9); b.set_xlabel("Yıl",fontsize=8.5); b.set_ylabel("°C",fontsize=8.5); b.tick_params(labelsize=7.5); b.set_ylim(-4,12)
CIZ["P05"]=(_p05,(6,2.6))
q("veri_yorumlama","grafikli","zor",
"Bir meteoroloji mühendisi aynı şehre ait iki grafik hazırlıyor: A grafiğinde 2024 yılının Ocak ayındaki her günün öğle sıcaklığı, B grafiğinde 1991-2020 yılları arasındaki her Ocak ayının ortalama sıcaklığı yer alıyor.\n\n**Grafiklerle ilgili hangi yorum doğrudur?**",
["Şehrin Ocak ayındaki iklimini B grafiği gösterir; A grafiği o ayın hava durumunun nasıl değiştiğini gösterir.",
 "Şehrin Ocak ayındaki iklimini A grafiği gösterir; çünkü her gün ayrı ayrı ölçülmüştür.",
 "İki grafik de iklimi gösterir; çünkü ikisinde de sıcaklık ölçülmüştür.",
 "A grafiğindeki günlük dalgalanmalar şehrin ikliminin çok değişken olduğunu gösterir."],
[None,"Günlük ölçüm sayısının çok olması verinin uzun süreyi kapsadığı anlamına gelmez; A yalnız bir aya aittir.",
 "Ölçülen büyüklüğün aynı olması yeterli değildir; iklim için verinin uzun yılları kapsaması gerekir.",
 "Günlük dalgalanmalar hava olaylarının kısa sürede değişebildiğini gösterir; iklim uzun yıllık ortalamalarla belirlenir."],
"A grafiği tek bir Ocak ayına ait günlük ölçümlerdir; sıcaklığın günden güne inip çıkması hava olaylarının kısa sürede değişebildiğini gösterir. B grafiği ise 30 yılın Ocak ortalamalarını içerir; uzun yıllık veriler ve bunların ortalaması (yaklaşık 4 °C) şehrin Ocak ayı iklimini anlatır. D seçeneği, hava olaylarının değişkenliğini iklimin değişkenliği sanan öğrencinin seçeneğidir.","P05")
# 8
GEM["P06"]=("""Three panels side by side, each a traditional rural house in a different region of Turkey, side view, natural colours. Panel 1: a two-storey wooden house in the green, rainy eastern Black Sea mountains with a very steep pitched roof, wide eaves, surrounded by tea bushes and dense green forest, light rain falling. Panel 2: a single-storey mud-brick (adobe) house in hot, dry south-eastern Turkey with a flat roof, very thick walls and small windows, dry yellow land and bright sun. Panel 3: a stone house in cold, snowy eastern Anatolia, low and compact, thick stone walls, small windows, deep snow around it and on the roof, a chimney with smoke. No people necessary, no text, no numbers.""",["1","2","3"])
q("neden_sonuc","görselli","orta",
"Türkiye'nin farklı bölgelerini gezen bir mimarlık öğrencisi, geleneksel evlerin fotoğraflarını çekiyor ve evlerin yapısındaki farklılıkları not ediyor.\n\n**1 numaralı evin çatısının çok dik yapılmasının en olası nedeni aşağıdakilerden hangisidir?**",
["Bölgede yıl boyunca bol yağış düşmesi",
 "Bölgede yazların çok sıcak ve kurak geçmesi",
 "Bölgede yıl boyunca hiç yağış görülmemesi",
 "O gün fotoğraf çekilirken yağmur yağıyor olması"],
[None,"Sıcak ve kurak bölgelerde çatılar genellikle düz yapılır; 2 numaralı ev buna örnektir.",
 "Görselde 1 numaralı evin çevresi yemyeşildir ve çay bahçeleri vardır; bu bitki örtüsü bol yağışlı bir iklime işaret eder.",
 "Evler bir günün hava durumuna göre değil, bölgenin uzun yıllık iklimine göre inşa edilir."],
"1 numaralı ev, çay bahçeleri ve yoğun ormanlarla çevrili, bol yağış alan bir bölgededir. Dik çatı, yağmur ve kar sularının çatıda birikmeden hızla akmasını sağlar. Evlerin yapısı o günkü hava olayına göre değil, bölgenin uzun yıllar boyunca süren iklimine göre biçimlenir; D seçeneği bu farkı gözden kaçırır. 2 numaralı evin düz damı ve kalın duvarları ise sıcak ve kurak iklime uyumu gösterir.","P06",kurgu="KG17",islev="Öğrenci evin çatısı ve çevresindeki bitki örtüsü bilgisini yalnız görselden alır.")
# 9
CIZ["P07"]=basinc_harita([(-1.9,0,"Y",""),(1.9,0,"A","")],[(-.6,1.05,.6,1.05,"1"),(.6,-1.15,-.6,-1.15,"2"),(-.55,-.6,-.55,.6,"3"),(.45,.6,.45,-.6,"4")])
q("cizim_yorumlama","görselli","kolay",
"Bir hava durumu haritasında, birbirine yakın iki bölgedeki basınç merkezleri gösterilmiş ve aralarında esebilecek rüzgârın yönü için dört ok çizilmiştir.\n\n**Bu iki merkez arasında esen rüzgârın yönünü hangi ok doğru gösterir?**",
["1","2","3","4"],
[None,"2 numaralı ok alçak basınçtan yüksek basınca doğrudur; rüzgâr bu yönde esmez.",
 "3 numaralı ok iki merkezi birleştiren yönde değildir; basınç farkının yönünü göstermez.",
 "4 numaralı ok da iki merkez arasındaki yönde değildir."],
"Rüzgâr, hava basıncının yüksek olduğu yerden alçak olduğu yere doğru hareket eden havadır. Haritada yüksek basınç (Y) solda, alçak basınç (A) sağdadır; rüzgâr soldan sağa, yani 1 numaralı okun yönünde eser. 2 numaralı ok, rüzgârın alçak basınçtan yüksek basınca estiğini sanan öğrencinin seçeneğidir.","P07",sira=True,dogru="1")
# 10
def _p08(ax):
    ax.add_patch(Rectangle((-2,0),4,1.6,fc="#fafafa",ec="#333",lw=1.6))
    for x in (-1.2,1.2): ax.add_patch(Rectangle((x-.3,1.6),.6,1.2,fc="#fafafa",ec="#333",lw=1.6)); ax.plot([x-.3,x+.3],[1.6,1.6],c="#fafafa",lw=2.2)
    ax.add_patch(Rectangle((-1.28,.15),.16,.55,fc="#fff8e1",ec="#333")); ax.add_patch(Ellipse((-1.2,.82),.13,.26,fc="#ff9800",ec="#e65100"))
    ax.plot([1.7,1.35],[3.4,3.0],c="#6d4c41",lw=2.5); ax.add_patch(Circle((1.33,2.97),.05,fc="#ff5722"))
    for p in ((1.2,2.9),(1.2,2.2),(1.15,1.4),(.5,.9),(-.5,.9),(-1.0,1.3),(-1.2,2.2),(-1.2,3.0)):
        ax.add_patch(Circle(p,.09,fc="#9e9e9e",alpha=.7,ec="none"))
    _ok(ax,(1.2,2.75),(1.2,1.75),c="#555"); _ok(ax,(1.0,1.15),(-.8,1.15),c="#555"); _ok(ax,(-1.2,1.75),(-1.2,2.9),c="#555")
    ax.text(-1.2,3.05,"K",fontsize=12,weight="bold",ha="center",va="bottom",color="#b71c1c"); ax.text(1.2,3.45,"L",fontsize=12,weight="bold",ha="center",color="#b71c1c")
    ax.text(-1.0,.35,"Mum",fontsize=8.5,ha="left"); ax.text(1.85,3.5,"Tütsü",fontsize=8.5)
    ax.set_xlim(-2.4,2.6); ax.set_ylim(-.1,3.9); ax.set_aspect("equal"); ax.axis("off")
CIZ["P08"]=(_p08,(3.4,2.8))
q("model_benzetme","görselli","orta",
"İki bacalı, ön yüzü camlı bir kutunun K bacasının altında mum yakılıyor, L bacasının ağzına yanan bir tütsü tutuluyor. Tütsü dumanının L'den kutuya girip K'den çıktığı gözleniyor.\n\n**Bu deneyde K bacasının bulunduğu bölge, doğadaki hangi duruma karşılık gelir?**",
["Isınan havanın yükseldiği alçak basınç alanı","Soğuyan havanın alçaldığı yüksek basınç alanı","Rüzgârın hiç esmediği durgun hava alanı","Yağışın oluştuğu soğuk hava alanı"],
[None,"Havanın alçaldığı yer L bacasıdır; dışarıdaki serin hava buradan kutuya iner.",
 "Kutuda sürekli bir hava akımı vardır; durgun bölge yoktur.",
 "Deneyde yağış oluşumu modellenmemiştir; model rüzgârın oluşumunu gösterir."],
"Mum, K bacasının altındaki havayı ısıtır; ısınan hava genleşir, hafifler ve yükselir. Burada hava basıncı azalır ve alçak basınç alanı oluşur. Dışarıdaki daha serin hava L bacasından kutuya dolar; tütsü dumanı bu hava hareketini görünür kılar. Bu, doğada sıcak bölgelerde havanın yükselip alçak basınç oluşturmasına ve rüzgârın yüksek basınçtan alçak basınca esmesine karşılık gelir.","P08")
# 11
CIZ["P09"]=meltem(gunduz=True,et_harf=("X","Y"))
q("neden_sonuc","görselli","orta",
"Bir sahil kasabasındaki yelken okulunun eğitmeni, güneşli bir günde öğleden sonra kara ile deniz arasındaki hava hareketini tahtaya çiziyor.\n\n**Çizimdeki hava hareketinin oluşmasının nedeni aşağıdakilerden hangisidir?**",
["Gündüz karanın denizden daha hızlı ısınması ve kara üzerinde alçak basınç oluşması",
 "Gündüz denizin karadan daha hızlı ısınması ve deniz üzerinde alçak basınç oluşması",
 "Gündüz karanın denizden daha hızlı ısınması ve kara üzerinde yüksek basınç oluşması",
 "Deniz suyunun buharlaşarak karaya doğru itilmesi"],
[None,"Su karadan daha geç ısınır; gündüz deniz kara kadar ısınmaz.",
 "Isınan hava yükselir ve yerde basınç azalır; kara üzerinde yüksek değil alçak basınç oluşur.",
 "Rüzgârı buharlaşma değil, ısınma farkından doğan basınç farkı oluşturur."],
"Gündüz güneş ışığı alan kara, denizden daha hızlı ısınır. Kara üzerindeki ısınan hava yükselir (Y) ve yerde alçak basınç oluşur; deniz üzerindeki daha serin hava ise yüksek basınç oluşturur ve alçalır (X). Yerde hava denizden karaya doğru hareket eder; bu rüzgâra deniz meltemi denir. C seçeneği karanın hızlı ısındığını doğru bilir ama ısınan havanın alçak basınç oluşturduğunu gözden kaçırır.","P09")
# 12
CIZ["P10"]=meltem(gunduz=False)
q("varsayim","görselli","zor",
"Bir kıyı kasabasında balıkçılar, gece denize açılırken rüzgârın karadan denize doğru estiğini biliyor. Bir fen öğretmeni, bu gece rüzgârını gösteren çizimi sınıfa getiriyor.\n\n**Kara ve deniz eşit hızda ısınıp soğusaydı çizimdeki durumla ilgili ne olurdu?**",
["İki yüzey arasında basınç farkı oluşmaz, rüzgâr esmezdi.","Rüzgâr ters yönde, denizden karaya eserdi.","Rüzgâr aynı yönde ama daha kuvvetli eserdi.","Rüzgâr gündüz de karadan denize eserdi."],
[None,"Rüzgârın yönünü basınç farkı belirler; fark ortadan kalkarsa rüzgâr da ters dönmez, oluşmaz.",
 "Sıcaklık farkı ortadan kalkınca basınç farkı da kalkar; rüzgâr kuvvetlenmez.",
 "Gündüz de iki yüzey eşit ısınacağı için hiçbir yönde meltem oluşmaz."],
"Gece kara denizden hızlı soğur; kara üzerindeki soğuk hava yüksek basınç, deniz üzerindeki görece ılık hava alçak basınç oluşturur ve rüzgâr karadan denize eser. Bu rüzgârın nedeni kara ile denizin farklı hızlarda ısınıp soğumasıdır. İki yüzey eşit hızda ısınıp soğusaydı aralarında sıcaklık, dolayısıyla basınç farkı oluşmaz ve meltem esmezdi.","P10",kurgu="KG5",islev="Öğrenci gece esen rüzgârın yönü bilgisini yalnız görselden alır.")
# 13
CIZ["P11"]=tablo(["Şehir","Hava sıcaklığı (°C)","Bağıl nem (%)","Rüzgâr hızı (km/sa)","Gökyüzü"],[["Rize","18","88","8","Yağmurlu"],["Konya","24","32","14","Açık"],["İzmir","27","55","22","Az bulutlu"],["Van","12","41","30","Parçalı bulutlu"]],gen=(6,1.9))
q("veri_yorumlama","tablolu","orta",
"Bir haber sitesi, 15 Ekim günü saat 14.00'te dört şehirde yapılan ölçümleri bir tabloda yayımlıyor.\n\n**Tablodaki ölçümlere göre aşağıdakilerden hangisi söylenebilir?**",
["Ölçüm anında bağıl nem en yüksek Rize'de, rüzgâr en kuvvetli Van'da ölçülmüştür.",
 "Konya'nın iklimi kurak olduğu için yıl boyunca bağıl nem %32'dir.",
 "İzmir'de yıl boyunca rüzgâr 22 km/sa hızla eser.",
 "Van, ölçülen değerlere göre Türkiye'nin en soğuk iklimine sahip şehirdir."],
[None,"Tek bir ölçüm Konya'nın yıl boyunca nem değerini göstermez; bu bir iklim yargısıdır.",
 "Bir andaki rüzgâr hızı yıl boyunca aynı değildir; rüzgâr hızı kısa sürede değişebilir.",
 "Tek bir andaki sıcaklık, bir şehrin iklimini karşılaştırmak için yeterli değildir."],
"Tablo, 15 Ekim saat 14.00'teki tek bir ölçümü gösterir; bu veriler o anki hava durumu hakkında bilgi verir. Tabloya göre bağıl nem en yüksek Rize'de (%88), rüzgâr hızı en yüksek Van'da (30 km/sa) ölçülmüştür. Diğer seçenekler tek bir ölçümden yıl boyunca geçerli olan iklim yargılarına ulaşmaktadır; bu yargılar için uzun yıllık veri gerekir.","P11")
# 14
def _p12(ax):
    t=[0,5,10,15,20]; ax.plot(t,[20,26,31,35,38],"-o",c="#8d6e63",label="Kum"); ax.plot(t,[20,22,24,26,27.5],"-s",c="#1e88e5",label="Su")
    ax.set_xticks(t); ax.set_xlabel("Lamba altında geçen süre (dk)"); ax.set_ylabel("Sıcaklık (°C)"); ax.set_ylim(15,40); ax.legend(fontsize=8.5); ax.grid(alpha=.3); ax.spines[["top","right"]].set_visible(False)
CIZ["P12"]=vir((_p12,(4.6,2.8)))
q("deney_yorumlama","grafikli","zor",
"Eda, aynı büyüklükteki iki kaba eşit kütlede kum ve su koyuyor; iki kabı aynı lambanın altında eşit uzaklıkta ısıtıp her beş dakikada bir sıcaklıklarını ölçüyor.\n\n**Eda'nın grafiği, doğadaki hangi olayın nedenini açıklamaya en çok yardımcı olur?**",
["Kıyılarda gündüz denizden karaya doğru esen meltemin","Yüksek dağlarda karın yaz aylarında da erimemesinin","Kışın göl yüzeylerinin donmasının","Yağmurun gökyüzündeki bulutlardan düşmesinin"],
[None,"Grafikte yükseklik değişkeni yoktur; dağlardaki karın erimemesini açıklamaz.",
 "Grafikte soğuma ve donma incelenmemiştir.",
 "Grafik yağış oluşumuyla ilgili bilgi içermez."],
"Grafikte aynı sürede kumun sıcaklığı 20 °C'den 38 °C'ye, suyun sıcaklığı ise yalnız 27,5 °C'ye çıkmıştır; kum sudan daha hızlı ısınır. Doğada da gündüz kara denizden hızlı ısınır, kara üzerinde ısınan hava yükselir ve alçak basınç oluşur. Bu yüzden gündüz rüzgâr denizden karaya eser; Eda'nın deneyi bu meltemin nedenini modeller.","P12")
# 15
def _p13(ax):
    adim=[("K","Bulut damlacıkları birleşip büyür ve yağmur olarak düşer."),("L","Güneş'in ısıttığı denizden su buharlaşır."),
          ("M","Yükselen nemli hava soğur."),("N","Su buharı yoğuşarak bulutu oluşturan küçük damlacıklara dönüşür."),("P","Nemli hava yükselir.")]
    for i,(h,t) in enumerate(adim):
        x=i%3*2.6; y=1.25 if i<3 else 0
        if i>=3: x=1.3+(i-3)*2.6
        ax.text(x,y,textwrap.fill(t,20),ha="center",va="center",fontsize=8.5,bbox=dict(boxstyle="round,pad=.4",fc="#e3f2fd",ec="#1565c0"))
        ax.text(x-1.15,y+.42,h,fontsize=10,weight="bold",ha="center",va="center",bbox=dict(boxstyle="circle,pad=.2",fc="#fff9c4",ec="#555"))
    ax.set_xlim(-1.4,6.6); ax.set_ylim(-.6,1.85); ax.axis("off")
CIZ["P13"]=(_p13,(6,2.3))
q("surec_siralama","görselli","orta",
"Bir hava durumu sunucusu, yağmurun oluşumunu anlatan beş kartı izleyicilere karışık sırada gösteriyor.\n\n**Kartlardaki olayların oluş sırası aşağıdakilerden hangisidir?**",
["L, P, M, N, K","L, M, P, N, K","P, L, M, N, K","L, P, N, M, K"],
[None,"Havanın soğuyabilmesi için önce yükselmesi gerekir; M, P'den sonra gelir.",
 "Yükselen hava önce buharlaşmayla nem kazanmalıdır; ilk olay buharlaşmadır (L).",
 "Yoğuşma, hava soğuduktan sonra gerçekleşir; N, M'den sonra gelir."],
"Önce Güneş'in ısıttığı denizden su buharlaşır (L). Nemli hava yükselir (P) ve yükseldikçe soğur (M). Soğuyan havadaki su buharı yoğuşarak bulutu oluşturan küçük damlacıklara dönüşür (N). Damlacıklar birleşip büyüyünce ağırlaşır ve yağmur olarak düşer (K). D seçeneği yoğuşmanın soğumadan önce olduğunu sanan öğrencinin seçeneğidir.","P13")
# 16
GEM["P14"]=("""Four panels in a row, each a close or medium view of a different weather phenomenon in nature, natural colours. Panel 1: early winter morning, grass blades and leaves covered with white, feathery ice crystals (hoar frost), frozen puddle nearby, no snow falling. Panel 2: early summer morning, green grass blades and a spider web covered with many round, clear liquid water droplets (dew), sun rising, no ice. Panel 3: a valley in the morning filled with a thick white low cloud lying on the ground (fog) so that the trees and houses in the valley are barely visible, hill tops clear. Panel 4: a street during a summer storm with white round ice balls (hailstones) of marble size bouncing on the ground and on a parked car, dark storm clouds above. No text, no numbers.""",["1","2","3","4"])
q("esleştirme","görselli","orta",
"Bir doğa fotoğrafçısı, farklı günlerde çektiği dört hava olayı fotoğrafını bir sergide yan yana koyuyor. Fotoğrafların altına olayların nasıl oluştuğunu anlatan kartlar yerleştirilecek.\n\n**\"Havadaki su buharının, sıcaklığı 0 °C'nin altındaki yüzeylerde doğrudan buz kristallerine dönüşmesiyle oluşur.\" kartı hangi fotoğrafın altına konmalıdır?**",
["1","2","3","4"],
[None,"2 numaralı fotoğraftaki çiy, su buharının 0 °C'nin üstündeki yüzeylerde sıvı damlacıklara dönüşmesiyle oluşur.",
 "3 numaralı fotoğraftaki sis, yere yakın havadaki su buharının yoğuşmasıyla oluşan küçük su damlacıklarıdır.",
 "4 numaralı fotoğraftaki dolu, bulut içinde yükselip alçalan su damlalarının donup katman katman büyümesiyle oluşur; yer yüzeyinde oluşmaz."],
"Kartta anlatılan olay kırağıdır: su buharı 0 °C'nin altındaki soğuk yüzeylere değince sıvı hâle geçmeden buz kristallerine dönüşür. 1 numaralı fotoğrafta çimen ve yapraklar tüy gibi beyaz buz kristalleriyle kaplıdır; bu kırağıdır. 2 numaralı fotoğraftaki çiy en güçlü çeldiricidir; iki olay da yer yüzeyinde oluşur ama çiy sıvı damlacıklardan oluşur.","P14",sira=True,dogru="1")
# 17
q("dy_dizisi","D-Y","orta",
"Bir etkinlikte öğrencilerden aşağıdaki ifadeleri doğru (D) ya da yanlış (Y) olarak değerlendirmeleri isteniyor.\n\n1. Hava olayları kısa sürede değişebilir.\n2. İklim, bir yerde bir gün içinde görülen hava olaylarının ortalamasıdır.\n3. Rüzgâr, yüksek basınçtan alçak basınca doğru eser.\n4. İklim belirlenirken en az 30 yıllık veriler kullanılır.\n5. Kırağı ve çiy hava olaylarıdır.\n\n**İfadeleri doğru değerlendiren öğrencinin cevapları sırasıyla hangisidir?**",
["D, Y, D, D, D","D, D, D, D, D","D, Y, Y, D, D","D, Y, D, Y, D"],
[None,"İklim bir günün değil uzun yılların ortalamasıdır; 2. ifade yanlıştır.",
 "Rüzgâr yüksek basınçtan alçak basınca eser; 3. ifade doğrudur.",
 "İklim için uzun yıllık (genellikle 30 yıllık) veriler kullanılır; 4. ifade doğrudur."],
"Hava olayları saatler ya da günler içinde değişebilir (D). İklim bir günün değil, uzun yıllar boyunca geniş bir alanda görülen hava olaylarının ortalamasıdır (Y). Rüzgâr yüksek basınçtan alçak basınca doğru eser (D). İklim belirlenirken genellikle 30 yıllık veriler kullanılır (D). Kırağı ve çiy, su buharının yoğuşması ya da donmasıyla oluşan hava olaylarıdır (D).")
# 18
CIZ["P15"]=agac(["İklim, uzun yıllar boyunca geniş bir alanda görülen hava olaylarının ortalamasıdır.",
                 "Hava olayları dar bir alanda kısa sürede değişebilir.","Hava olayları ile iklim aynı anlama gelir.",
                 "Bir haftalık hava tahmini, bir şehrin iklimini gösterir.","Sis, bir iklim türüdür.",
                 "Rüzgâr alçak basınçtan yüksek basınca doğru eser.","Isınan hava yükselir."])
T.append(dict(tip="dallanmis_agac",kalip="görselli",z="zor",g="P15",kurgu="KG5",
 k="Sinop'ta oturan Barış, \"Bu haftaki yağmur tahminine bakarak şehrimizin ikliminin yağışlı olduğunu söyleyebilirim.\" diyor. Barış iklimin tanımını ezberlemiş; havanın dar bir alanda kısa sürede değişebildiğini de biliyor.\n\n**Barış, ağaçta bu düşünceleriyle ilerlerse hangi çıkışa ulaşır?**",
 s=["1",
 "2",
 "3",
 "4"],
 cel=[None,
 "Barış'ın bir haftaya bakıp iklim hakkında karar verdiği gözden kaçmış, son ifadeye Y dediği sanılmıştır.",
 "Barış'ın hava olaylarının kısa sürede değiştiğini bilmediği ve sisi iklim türü saydığı sanılmıştır; sözleri bunu göstermez.",
 "İkinci ifadeye Y dendiği varsayılmış, ardından sis ifadesi doğru değerlendirilmiştir; Barış'ın yolu sis kutusundan geçmez."],
 coz="Barış iklimin tanımını bildiği için ilk ifadeye, havanın çabuk değiştiğini bildiği için ikinci ifadeye D der. \"Bir haftalık hava tahmini, bir şehrin iklimini gösterir.\" ifadesi kendi düşüncesidir; ona da D diyerek 1. çıkışa ulaşır. İklim, uzun yılların verisiyle belirlenir; doğru yol 2. çıkışa gider.",
 islev="Öğrenci ifadeleri, okları ve çıkış numaralarını yalnız görselden alır.",
 sira=True,dogru="1"))
# 19
CIZ["P16"]=klimagramlar([("K",[6,7,8,11,15,20,22,22,19,15,11,8],[220,190,150,110,90,80,70,90,150,220,230,240]),
                          ("L",[10,11,13,16,20,25,28,28,25,20,15,11],[210,140,90,45,25,8,3,4,15,70,140,220]),
                          ("M",[-8,-6,0,8,13,17,21,21,16,9,2,-5],[25,25,40,55,60,40,20,15,20,35,30,30])])
q("karar_tercih","görselli","zor",
"Bir tarım danışmanı, zeytin bahçesi kurmak isteyen bir girişimciye üç bölgenin 30 yıllık sıcaklık ve yağış grafiklerini gösteriyor. Zeytin, kışı ılık geçen ve yaz kuraklığına dayanıklı bir bitkidir; şiddetli don olaylarından zarar görür.\n\n**Danışmanın girişimciye önermesi en uygun bölge hangisidir?**",
["L","K","M","K ve M"],
[None,"K'de kışlar ılıktır ama yazın da bol yağış düşer; yaz kuraklığı yoktur ve bu bölge zeytinden çok yağışı seven bitkilere uygundur.",
 "M'de kış ortalamaları 0 °C'nin altına iner; şiddetli don zeytine zarar verir.",
 "M'nin kışları zeytin için çok soğuktur; K ise zeytinin özelliklerine en uygun bölge değildir."],
"Zeytin için kışı ılık, yazı sıcak ve kurak bir iklim gerekir. L grafiğinde kış ortalamaları 10-11 °C, yaz ortalamaları 25-28 °C'dir ve yaz yağışı 3-8 mm'ye düşer; bu özellikler zeytine uygundur. K'de yaz yağışı da fazladır; M'de ise kış ortalamaları −8 °C'ye kadar düşer. Danışman kararını tek bir yılın hava durumuna değil, 30 yıllık iklim verilerine dayandırmıştır.","P16")
# 20
def _p17(ax):
    g=["Pzt","Sal","Çar","Per","Cum","Cmt","Paz"]; v=[31,33,34,32,35,36,33]
    ax.bar(g,v,color="#ffab91",ec="#bf360c",width=.6,label="Bu haftanın günlük ortalaması"); ax.axhline(26,c="#1565c0",ls="--",lw=1.6,label="30 yıllık ortalama (26 °C)")
    for i,x in enumerate(v): ax.text(i,x+.4,str(x),ha="center",fontsize=8.5)
    ax.set_ylim(20,40); ax.set_ylabel("Sıcaklık (°C)"); ax.legend(fontsize=8,loc="upper left"); ax.spines[["top","right"]].set_visible(False)
CIZ["P17"]=(_p17,(4.8,2.8))
q("hipotez_sinama","grafikli","zor",
"Bir şehirde yaşayan Kaan, \"Bu hafta sıcaklıklar mevsim normallerinin üzerinde seyretti.\" haberini duyuyor. Haberi kontrol etmek için o haftanın günlük ortalama sıcaklıklarını, aynı haftanın 30 yıllık ortalamasıyla karşılaştıran bir grafik hazırlıyor.\n\n**Kaan'ın grafiğine göre aşağıdakilerden hangisi doğrudur?**",
["Haber doğrudur; haftanın bütün günlerinde sıcaklık 30 yıllık ortalamanın üzerindedir.",
 "Haber doğrudur ve bu durum şehrin ikliminin değiştiğini kesin olarak gösterir.",
 "Haber yanlıştır; sıcaklıkların hep aynı kalması gerekirdi.",
 "Haber yanlıştır; çünkü 30 yıllık ortalama bir hava olayıdır."],
[None,"Bir haftalık sıcak hava dalgası bir hava olayıdır; iklimin değiştiğini söylemek için uzun yıllık veriler gerekir.",
 "Hava olayları günden güne değişir; mevsim normali günlük değerlerin sabit olması anlamına gelmez.",
 "30 yıllık ortalama hava olayı değil, iklimi yansıtan bir değerdir."],
"Mevsim normali, o döneme ait uzun yıllık (30 yıllık) ortalamadır; grafikte kesikli çizgiyle 26 °C olarak gösterilmiştir. Haftanın bütün günlerinde ortalama sıcaklık 31-36 °C arasında, yani normalin üzerindedir; haber doğrudur. Ancak bir haftalık sıcak hava, şehrin ikliminin değiştiğini göstermeye yetmez; B seçeneği hava olayını iklim değişimi sanan öğrencinin seçeneğidir.","P17")
# 21
q(tip="gorus_degerlendirme",kalip="bağlam",z="orta",kurgu="KG18",
k="Teleferikle dağa çıkan dört arkadaş, aşağıdan bulut olarak gördükleri beyaz kümenin içine girince çevrelerini göremez oluyor ve gözlüklerinin camı ıslanıyor.\nEmre: \"Bulut su buharından oluşur; ıslaklık buradan gelmez.\"\nZeynep: \"Bulut küçük su damlacıklarından oluşur; yere değen buluta sis denir.\"\nBora: \"Bulut dumandır; içine girince camlarımızı kirletti.\"\nSu: \"Bulutun içinde her zaman yağmur yağar; gözlüklerimiz bu yüzden ıslandı.\"\n\n**Gözlemi bilimsel olarak açıklayan öğrenci hangisidir?**",
s=["Zeynep","Emre","Bora","Su"],
cel=[None,"Su buharının görünmez bir gaz olduğunu atlar; beyaz görünen, yoğuşmuş su damlacıklarıdır.",
"Beyaz görüntüyü dumana benzetir; dumanın içinde camda su birikmesi beklenmez.",
"Islanmayı yalnız yağışla açıklar; bulut damlacıkları düşmeden havada asılı kalabilir."],
coz="Su buharı görünmez. Hava soğuyunca su buharı yoğuşur ve havada asılı kalan küçük su damlacıkları oluşur; bulutun beyaz görünmesinin nedeni bu damlacıklardır. Damlacıklar gözlük camına değince camı ıslatır. Aynı oluşum yeryüzüne yakın olduğunda sis adını alır. Bu açıklamayı yapan öğrenci Zeynep'tir.")

# 22
q("karar_tercih","uzun şıklı","orta",
"Günlük yaşamda bazı kararlar o günün hava durumuna, bazı kararlar ise bir yerin iklimine göre verilir.\n\n**Aşağıdaki kararlardan hangisi iklim bilgisine dayanarak verilmelidir?**",
["Bir belediyenin, yeni yapılacak bir barajın kapasitesini bölgenin uzun yıllık yağış ortalamasına göre belirlemesi",
 "Bir öğrencinin, sabah pencereden yağmuru görünce şemsiyesini yanına alması",
 "Bir balıkçının, ertesi gün fırtına uyarısı yapıldığı için denize açılmaması",
 "Bir ailenin, hafta sonu yapılacak pikniği yağmur tahmini nedeniyle ertelemesi"],
[None,"Şemsiye kararı o sabahki hava olayına göre verilmiştir.","Fırtına uyarısı kısa süreli bir hava tahminidir.","Hafta sonuna ait yağmur tahmini bir hava durumu bilgisidir."],
"Baraj onlarca yıl kullanılacağı için kapasitesi tek bir yılın yağışına göre değil, bölgenin uzun yıllık yağış ortalamasına, yani iklimine göre belirlenmelidir. Diğer kararlar birkaç saat ya da birkaç gün içinde gerçekleşecek hava olaylarına göre verilmiştir; bunlar için hava tahmini kullanılır.")
# 23
def _p18(ax):
    ay=["Oca","Şub","Mar","Nis","May","Haz","Tem","Ağu","Eyl","Eki","Kas","Ara"]; x=np.arange(12)
    P=[40,35,40,50,55,35,10,8,20,30,35,40]; R=[180,150,120,90,80,60,55,70,110,160,190,200]
    ax.bar(x-.2,P,.4,color="#ffcc80",ec="#333",label="P şehri"); ax.bar(x+.2,R,.4,color="#81d4fa",ec="#333",label="R şehri")
    ax.set_xticks(x); ax.set_xticklabels(ay,fontsize=8.5); ax.set_ylabel("30 yıllık ortalama yağış (mm)"); ax.legend(fontsize=8.5); ax.spines[["top","right"]].set_visible(False)
CIZ["P18"]=(_p18,(5.6,2.8))
q("grafik_yorumlama","grafikli","kolay",
"Bir su yönetimi uzmanı, P ve R şehirlerinin 30 yıllık aylık ortalama yağış miktarlarını karşılaştıran bir grafik hazırlıyor.\n\n**Grafiğe göre aşağıdakilerden hangisi söylenebilir?**",
["R şehri, P şehrine göre her ay daha fazla yağış alır.","P şehri, en fazla yağışı kış aylarında alır.","R şehrinde en kurak mevsim kıştır.","İki şehrin de yağış miktarı her ay birbirine eşittir."],
[None,"P'de en çok yağış Nisan-Mayıs'tadır (ilkbahar); kış aylarındaki yağış daha azdır.",
 "R'de kış aylarında yağış en yüksektir (180-200 mm); en kurak dönem yazdır.",
 "Her ay R'nin yağışı P'ninkinden açıkça fazladır."],
"Grafikte her ay R şehrine ait sütun P'ye ait sütundan uzundur; R her ay daha fazla yağış alır. P şehrinde en fazla yağış ilkbaharda (Nisan-Mayıs, 50-55 mm), en az yağış yazın düşmektedir. Grafik 30 yıllık ortalamaları gösterdiği için iki şehrin iklimleri hakkında bilgi verir.","P18")
# 24
GEM["P19"]=("""One panel, an open seaside harbour scene, side view, on a windy day. The left side of the picture is WEST, the right side is EAST. Show four objects spread out: a flag on a tall pole with the flag flying stretched out toward the RIGHT; a red-and-white windsock on a short pole stretched out toward the RIGHT; a factory chimney with its smoke plume bending and drifting toward the RIGHT; a tall slim poplar tree whose top is bent toward the RIGHT. Small waves on the sea. No people, no text, no letters, no compass, no numbers.""",["Batı","Doğu"])
q("gozlem_yorumlama","görselli","kolay",
"Bir liman işletmesindeki görevli, gemilerin rüzgâr durumunu kontrol etmek için limandaki nesnelerin fotoğrafını çekiyor. Fotoğrafın sol tarafı batıyı, sağ tarafı doğuyu göstermektedir.\n\n**Fotoğraftaki ipuçlarına göre rüzgâr hangi yönden esmektedir?**",
["Batıdan","Doğudan","Kuzeyden","Güneyden"],
[None,"Bayrak ve duman doğuya (sağa) doğru savrulmaktadır; rüzgâr doğudan değil, savrulmanın tersi yönden, batıdan gelir.",
 "Fotoğrafta nesneler kuzey-güney doğrultusunda değil doğuya doğru savrulmaktadır.",
 "Fotoğrafta nesneler doğuya doğru savrulmaktadır; güney yönüyle ilgili bir ipucu yoktur."],
"Bayrak, rüzgâr çorabı, baca dumanı ve kavak ağacının tepesi aynı yöne, doğuya doğru savrulmaktadır. Rüzgâr nesneleri estiği yöne doğru iter; bu yüzden rüzgâr savrulmanın tersi yönden, yani batıdan gelmektedir. Rüzgârın yönü, rüzgârın geldiği yönle adlandırılır; B seçeneği bunu ters okuyan öğrencinin seçeneğidir.","P19",sira=True,dogru="Batıdan")
# 25
def _p20(ax):
    ax.add_patch(Rectangle((0,0),6,3.2,fc="#fffde7",ec="#333",lw=1.6)); ax.add_patch(Rectangle((.15,.1),.5,1.3,fc="#bdbdbd",ec="#555"))
    for k in range(5): ax.plot([.2,.6],[.25+k*.25,.25+k*.25],c="#555",lw=.8)
    ax.text(.8,.95,"Kalorifer",fontsize=8.5,ha="left")
    ax.add_patch(Rectangle((5.95,1.3),.1,1.3,fc="#b3e5fc",ec="#555")); ax.text(6.15,1.95,"Pencere",fontsize=8.5,rotation=90,va="center")
    _ok(ax,(.5,1.5),(.5,2.85),c="#e53935"); _ok(ax,(.7,3.0),(5.4,3.0),c="#e53935"); _ok(ax,(5.6,2.8),(5.6,.6),c="#1e88e5"); _ok(ax,(5.4,.35),(.9,.35),c="#1e88e5")
    for t,(x,y) in {"1":(.15,2.2),"2":(3,2.75),"3":(5.15,1.5),"4":(3,.55)}.items(): ax.text(x,y,t,fontsize=10,weight="bold",bbox=dict(boxstyle="circle,pad=.2",fc="#fff9c4",ec="#555"))
    ax.set_xlim(-.2,6.5); ax.set_ylim(-.2,3.4); ax.set_aspect("equal"); ax.axis("off")

CIZ["P71"]=cubuk(["Göl","Orman","Çayır","Sürülmüş\ntarla"],[19,23,27,34],"Yüzey sıcaklığı (°C)",ylim=(0,40),renk="#ffcc80")
q(tip="karar_tercih",kalip="grafikli",z="orta",g="P71",kurgu="KG15",islev="Öğrenci yüzeylerin öğle saatindeki sıcaklıklarını yalnız görselden alır.",
k="Yamaç paraşütü pilotu Mert, daha yükseğe çıkmak için yükselen hava akımı bulmak istiyor. Kalkıştan önce, uçacağı bölgedeki dört yüzeyin öğle saatindeki sıcaklıklarını gösteren grafiği inceliyor. Yüzeylerin üzerindeki hava, altındaki yüzeyle birlikte ısınıyor.\n\n**Mert'in yükselen hava akımını bulma olasılığının en yüksek olduğu yer hangisinin üzeridir?**",
s=["Sürülmüş tarla","Göl","Orman","Çayır"],
cel=[None,"Serin havanın yükseldiğini düşünür; soğuk hava ağırlaşarak alçalır.",
"Ağaçların yüksek olmasını hava akımının yönüyle karıştırır; orman üzerindeki hava tarladakinden daha serindir.",
"Sıcak yüzeyi arar ama grafiği sonuna kadar karşılaştırmaz; 34 °C'lik tarla çayırdan daha sıcaktır."],
coz="Isınan hava genleşir, yoğunluğu azalır ve yükselir; bu bölgede alçak basınç oluşur. Dört yüzey içinde sıcaklığı en yüksek olan 34 °C ile sürülmüş tarladır. Üzerindeki hava çevresindekinden daha çok ısındığı için yükselen hava akımının en güçlü olması beklenen yer burasıdır. Göl üzerinde ise hava daha serindir ve alçalma eğilimindedir.")

# 26
q("onculu","öncüllü","kolay",
"Bir ders kitabında iklimle ilgili üç ifade yer alıyor.\n\nI. İklim, en az 30 yıllık hava olaylarının ortalamasıyla belirlenir.\nII. İklim, geniş bir alanı kapsar.\nIII. Bir yerin iklimi her gün değişir.\n\n**Ders kitabındaki ifadelerden hangileri doğrudur?**",
ONC,["II de doğrudur; iklim geniş alanlar için tanımlanır.",
 None,
 "III yanlıştır; her gün değişebilen şey hava olaylarıdır, iklim değil.",
 "I de doğrudur; ayrıca III yanlıştır."],
"İklim, geniş bir alanda uzun yıllar boyunca (genellikle en az 30 yıl) görülen hava olaylarının ortalamasıdır; I ve II doğrudur. Her gün değişebilen şey o günkü hava olaylarıdır; bir yerin iklimi her gün değişmez. Bu yüzden III yanlıştır.",sira=True,dogru="I ve II")
# 27
CIZ["P21"]=tablo(["Şehir","Ocak ortalaması (°C)","Temmuz ortalaması (°C)"],[["Antalya","10","28"],["Erzurum","−9","19"],["Trabzon","7","23"],["İzmir","9","28"]],gen=(5.4,1.9))
q("veri_yorumlama","tablolu","kolay",
"Bir turizm şirketi, dört şehrin 30 yıllık Ocak ve Temmuz ortalama sıcaklıklarını bir tabloda karşılaştırıyor.\n\n**Tabloya göre yaz ile kış arasındaki sıcaklık farkı en büyük olan şehir hangisidir?**",
["Erzurum","Antalya","Trabzon","İzmir"],
[None,"Antalya'da fark 18 °C'dir.","Trabzon'da fark 16 °C'dir.","İzmir'de fark 19 °C'dir."],
"Her şehir için Temmuz ortalamasından Ocak ortalaması çıkarılır: Antalya 28 − 10 = 18 °C, Erzurum 19 − (−9) = 28 °C, Trabzon 23 − 7 = 16 °C, İzmir 28 − 9 = 19 °C. Fark en büyük Erzurum'dadır; bu, kışları çok soğuk ve yazları ılık geçen karasal iklimin bir özelliğidir. İzmir'i seçen öğrenci yalnız Temmuz değerine bakmıştır.","P21")
# 28
q("olumsuz_kok","bağlam","kolay",
"Bir sosyal bilgiler ve fen ortak projesinde öğrenciler, iklimin insanların yaşamını nasıl etkilediğine dair örnekler topluyor.\n\n**Aşağıdakilerden hangisi iklimin insan yaşamına etkisine örnek <u>değildir</u>?**",
["Bir öğrencinin, sabah yağmur yağdığı için okula yağmurluk giyerek gitmesi","Karadeniz'de evlerin çatılarının dik yapılması","Rize'de çay, Ege'de zeytin tarımının yaygın olması","Doğu Anadolu'da evlerin duvarlarının kalın yapılması"],
[None,"Dik çatılar bölgenin uzun yıllar boyunca bol yağış almasına uyum sağlar.","Ürün çeşitliliği bölgelerin uzun yıllık sıcaklık ve yağış koşullarına bağlıdır.","Kalın duvarlar uzun ve sert geçen kışlara karşı yalıtım sağlar."],
"Bir öğrencinin o sabah yağmur yağdığı için yağmurluk giymesi, kısa süreli bir hava olayına verilen tepkidir. Dik çatılar, bölgesel tarım ürünleri ve kalın duvarlar ise uzun yıllar boyunca süren iklim koşullarına uyumun sonuçlarıdır.")
# 29
GEM["P22"]=("""Three panels side by side, each showing an agricultural landscape in Turkey, natural colours. Panel 1: a steep, very green hillside covered with neat rows of tea bushes, low clouds and mist on the mountains, light drizzle. Panel 2: a sunny, dry hillside olive grove with grey-green olive trees, rocky soil, dry yellow grass, the Aegean sea visible in the distance, bright summer sun. Panel 3: a vast flat golden wheat field on a high plateau ready for harvest, a combine harvester far away, wide open sky with a few clouds. No people necessary, no text, no numbers.""",["1","2","3"])
q("neden_sonuc","görselli","kolay",
"Bir tarım fuarında, Türkiye'nin farklı bölgelerinde yetiştirilen ürünlerin tarlalarını gösteren üç büyük fotoğraf sergileniyor.\n\n**1 numaralı fotoğraftaki ürünün yetiştiği bölgenin iklimi için hangisi doğrudur?**",
["Her mevsim bol yağış alır, kışları ılık geçer.","Yazları sıcak ve kurak, kışları ılık ve yağışlı geçer.","Kışları çok soğuk ve karlı, yazları kurak geçer.","Yıl boyunca çok az yağış alır."],
[None,"Bu özellikler 2 numaralı fotoğraftaki zeytinin yetiştiği Akdeniz iklimine aittir.",
 "Bu özellikler 3 numaralı fotoğraftaki buğday tarlalarının bulunduğu iç bölgelere aittir.",
 "Çay, yıl boyunca bol yağış isteyen bir bitkidir; az yağış alan bir bölgede yetişmez."],
"1 numaralı fotoğrafta, sisli ve yağmurlu dağ yamaçlarında çay bahçeleri görülmektedir. Çay, her mevsim bol yağış alan ve kışları ılık geçen bir iklim ister; bu Karadeniz ikliminin özelliğidir. B seçeneği zeytinin yetiştiği Akdeniz iklimini, C seçeneği ise karasal iklimi anlatmaktadır. Ürünlerin bölgelere göre dağılımı, iklimin insan yaşamına etkisinin bir örneğidir.","P22")
# 30
def _p23(ax):
    s=["06","09","12","15","18","21"]; T_=[12,17,24,27,22,16]; N=[85,66,42,34,48,70]
    ax.plot(s,T_,"-o",c="#e53935",label="Sıcaklık (°C)"); ax.set_ylabel("Sıcaklık (°C)",color="#c62828"); ax.set_ylim(0,35); ax.set_xlabel("Saat")
    a2=ax.twinx(); a2.plot(s,N,"-s",c="#1e88e5",label="Bağıl nem (%)"); a2.set_ylabel("Bağıl nem (%)",color="#1565c0"); a2.set_ylim(0,100)
    ax.grid(alpha=.3); h1,l1=ax.get_legend_handles_labels(); h2,l2=a2.get_legend_handles_labels(); ax.legend(h1+h2,l1+l2,fontsize=8,loc="lower center",ncol=2)
CIZ["P23"]=(_p23,(4.8,2.8))
q("hipotez_sinama","grafikli","zor",
"Bir öğrenci, \"Gün içinde hava sıcaklığı arttıkça bağıl nem azalır.\" hipotezini sınamak için bir gün boyunca aynı yerde sıcaklık ve bağıl nemi ölçüyor.\n\n**Öğrencinin grafiği bu hipotez için ne söyler?**",
["Hipotezi destekler; sıcaklığın en yüksek olduğu 15.00'te bağıl nem en düşüktür.",
 "Hipotezi çürütür; sıcaklık arttıkça bağıl nem de artmıştır.",
 "Hipotezi destekler ve bu sonuç her yerde, her mevsimde kesinlikle geçerlidir.",
 "Hipotezle ilgili bilgi vermez; çünkü sıcaklık ve nem aynı grafikte gösterilmiştir."],
[None,"Grafikte sıcaklık 12 °C'den 27 °C'ye çıkarken bağıl nem %85'ten %34'e düşmüştür; iki değer ters yönde değişmiştir.",
 "Bir günlük, tek bir yerdeki ölçüm hipotezi destekler ama her yer ve her mevsim için kesin bir genelleme yapmaya yetmez.",
 "İki büyüklüğün aynı grafikte gösterilmesi karşılaştırmayı kolaylaştırır; hipotezi sınamak için kullanılabilir."],
"Grafikte sıcaklık sabahtan 15.00'e kadar artıp 27 °C'ye ulaşırken bağıl nem %85'ten %34'e düşmüştür; akşam sıcaklık azalınca nem yeniden artmıştır. Bu veriler hipotezi destekler. Ancak tek bir gün ve tek bir yerde yapılan ölçüm, sonucun her yer ve her mevsim için geçerli olduğunu kanıtlamaz; C seçeneği bu aşırı genellemeyi yapar.","P23")
# 31
q("neden_sonuc","bağlam","kolay",
"Bir öğrenci, kâğıttan kestiği sarmal bir şeridi ipe bağlayıp yanan bir masa lambasının üstünde tutuyor. Bir süre sonra sarmal kendi kendine dönmeye başlıyor.\n\n**Sarmalın dönmesinin nedeni aşağıdakilerden hangisidir?**",
["Lambanın ısıttığı havanın yükselmesi","Lambanın ışığının kâğıdı itmesi","Soğuk havanın lambaya doğru yükselmesi","Kâğıdın ısınınca hafiflemesi"],
[None,"Işık kâğıdı döndürecek kadar itme etkisi yapmaz; dönmeye hava hareketi yol açar.",
 "Soğuk hava yükselmez, alçalır; yükselen lambanın ısıttığı havadır.",
 "Kâğıdın kütlesi ısınınca değişmez; dönme hava akımından kaynaklanır."],
"Lamba üstündeki hava ısınır, genleşir ve yükselir. Yükselen hava sarmalın eğik yüzeylerine çarparak onu döndürür. Bu, doğada ısınan havanın yükselmesiyle oluşan hava hareketlerinin, dolayısıyla rüzgârın oluşumunun basit bir modelidir.")
# 32
CIZ["P24"]=tablo(["Gün","Tahmin","Gerçekleşen"],[["Pazartesi","Güneşli","Güneşli"],["Salı","Yağmurlu","Yağmurlu"],["Çarşamba","Güneşli","Parçalı bulutlu"],["Perşembe","Karlı","Karlı"],["Cuma","Yağmurlu","Güneşli"]],gen=(4.4,2.1))
q("deney_yorumlama","tablolu","orta",
"Fen kulübü, hava tahminlerinin ne kadar doğru çıktığını öğrenmek için bir hafta boyunca televizyondaki tahminleri ve okul bahçesindeki gözlemlerini bir tabloda karşılaştırıyor.\n\n**Kulübün tablosuna göre hangi yorum doğrudur?**",
["Beş günün üçünde tahmin gerçekleşmiştir; hava tahminleri olasılığa dayandığı için her zaman tutmayabilir.",
 "Beş günün beşinde de tahmin gerçekleşmiştir; hava tahminleri kesin bilgilerdir.",
 "Tahminlerin bir kısmı tutmadığına göre meteoroloji ölçümleri bilimsel değildir.",
 "Tablo, okulun bulunduğu şehrin iklimini gösterir."],
[None,"Çarşamba ve Cuma günleri tahmin ile gözlem farklıdır.",
 "Hava tahminleri bilimsel ölçümlere dayanır ama atmosferdeki değişimler nedeniyle olasılık içerir; bazılarının tutmaması bilimsel olmadıklarını göstermez.",
 "Bir haftalık veri iklimi değil o haftanın hava durumunu gösterir."],
"Tabloda Pazartesi, Salı ve Perşembe tahminler gerçekleşmiş; Çarşamba ve Cuma farklı hava olayları gözlenmiştir. Hava tahminleri sıcaklık, basınç, nem ve rüzgâr ölçümlerine dayanan bilimsel öngörülerdir; ancak hava olayları kısa sürede değişebildiği için tahminler olasılık içerir. C seçeneği tutmayan tahminleri bilimin geçersizliği olarak yorumlayan aşırı bir genellemedir.","P24")
# 33
q("varsayim","bağlam","zor",
"Bir bilim insanı öğrencilere şu soruyu soruyor: \"Atmosferde hiç su buharı bulunmasaydı hangi hava olayları görülmezdi?\"\n\n**Bu durumda aşağıdakilerden hangisi görülmeye devam ederdi?**",
["Rüzgâr","Sis","Kırağı","Kar"],
[None,"Sis, yere yakın havadaki su buharının yoğuşmasıyla oluşur; su buharı olmasaydı oluşmazdı.",
 "Kırağı, su buharının soğuk yüzeylerde donmasıyla oluşur.",
 "Kar, bulutlardaki su buharının buz kristallerine dönüşmesiyle oluşur."],
"Sis, kırağı ve kar; su buharının yoğuşması ya da donmasıyla oluşan hava olaylarıdır. Atmosferde su buharı olmasaydı bunların hiçbiri oluşmazdı. Rüzgâr ise yerler arasındaki sıcaklık farkının oluşturduğu basınç farkından kaynaklanır; su buharı olmasa da Güneş yeryüzünü farklı ısıttığı için rüzgâr esmeye devam ederdi.")
# 34
def _p25(ax):
    ax.add_patch(Rectangle((0,0),8,4,fc="#f1f8e9",ec="#999"))
    for (x,y,ad,ik,t) in ((1.4,2.9,"K","Yağmur","14 °C"),(5.8,3.0,"L","Kar","−3 °C"),(2.0,1.0,"M","Güneşli","22 °C"),(6.4,1.0,"N","Sis","9 °C")):
        ax.add_patch(FancyBboxPatch((x-.9,y-.6),1.8,1.2,boxstyle="round,pad=.05",fc="white",ec="#1565c0"))
        ax.text(x,y+.3,ad+" şehri",ha="center",fontsize=9,weight="bold"); ax.text(x,y-.05,ik,ha="center",fontsize=9); ax.text(x,y-.38,t,ha="center",fontsize=9,color="#c62828")
    ax.text(.1,3.85,"Saat 10.00 itibarıyla gözlemler",fontsize=8.5,va="top",style="italic")
    ax.set_xlim(-.1,8.1); ax.set_ylim(-.1,4.1); ax.set_aspect("equal"); ax.axis("off")
CIZ["P25"]=(_p25,(4.8,2.5))
q("onculu","görselli","orta",
"Bir haber kanalının hava durumu haritasında aynı saatte dört şehirde yapılan gözlemler gösterilmiştir.\n\nI. Aynı anda farklı şehirlerde farklı hava olayları görülebilir.\nII. L şehrinin iklimi karlıdır.\nIII. Saat 10.00'da en yüksek sıcaklık M şehrinde ölçülmüştür.\n\n**Haritaya göre yukarıdaki yargılardan hangileri doğrudur?**",
ONC,["II'nin yanlış olduğu doğru bulunmuş ama III de doğrudur; M'de 22 °C ölçülmüştür.",
 "II yanlıştır; tek bir andaki kar yağışı L'nin iklimi hakkında bilgi vermez.",
 None,
 "I de doğrudur; dört şehirde aynı anda farklı hava olayları görülmektedir."],
"Haritada aynı saatte K'de yağmur, L'de kar, M'de güneşli hava, N'de sis görülmektedir; hava olayları aynı anda farklı yerlerde farklı olabilir (I). En yüksek sıcaklık 22 °C ile M şehrindedir (III). L'de o saatte kar yağması bir hava olayıdır; şehrin iklimi hakkında yargıda bulunmak için uzun yıllık veriler gerekir, bu yüzden II yanlıştır.","P25",sira=True,dogru="I ve III")
# 35
q("hata_bulma","bağlam","zor",
"Bir öğrenci, sunumunda şunları söylüyor: \"Rüzgâr, hava basıncının alçak olduğu yerden yüksek olduğu yere doğru eser. Isınan hava alçalır ve yerde yüksek basınç oluşturur.\" Öğretmeni sunumda düzeltilmesi gereken noktalar olduğunu belirtiyor.\n\n**Öğrencinin sunumunun doğru hâli aşağıdakilerden hangisidir?**",
["Rüzgâr yüksek basınçtan alçak basınca doğru eser; ısınan hava yükselir ve yerde alçak basınç oluşturur.",
 "Rüzgâr yüksek basınçtan alçak basınca doğru eser; ısınan hava alçalır ve yerde yüksek basınç oluşturur.",
 "Rüzgâr alçak basınçtan yüksek basınca doğru eser; ısınan hava yükselir ve yerde alçak basınç oluşturur.",
 "Rüzgâr alçak basınçtan yüksek basınca doğru eser; soğuyan hava yükselir ve yerde alçak basınç oluşturur."],
[None,"Rüzgârın yönü düzeltilmiş ama ısınan havanın hareketi hâlâ yanlıştır; ısınan hava yükselir.",
 "Isınan havanın hareketi düzeltilmiş ama rüzgârın yönü hâlâ terstir.",
 "Hem rüzgârın yönü hem soğuyan havanın hareketi yanlıştır; soğuyan hava alçalır."],
"Sunumda iki hata vardır. Birincisi, rüzgâr yüksek basınçtan alçak basınca doğru eser. İkincisi, ısınan hava genleşip hafifler ve yükselir; yükselen hava yerde alçak basınç oluşturur. Soğuyan hava ise alçalır ve yüksek basınç oluşturur. B ve C seçenekleri hatalardan yalnız birini düzelten öğrencilerin seçenekleridir.")
# 36
GEM["P26"]=("""Two panels side by side photographed at the same moment in the same region. Panel 1: a sunny Mediterranean seaside beach town in spring, people in T-shirts walking on the promenade, a few people swimming, palm trees, clear blue sky. Panel 2: a high mountain ski area only a short drive inland from the same beach, the same moment, heavy snowfall, skiers in thick jackets, snow-covered pine trees, grey cloudy sky. In the corner of panel 2, the distant sea can be seen far below. No text, no numbers.""",["1. fotoğraf","2. fotoğraf"])
q("gozlem_yorumlama","görselli","zor",
"Antalya'da yaşayan Deniz, bir Mart günü saat 11.00'de sahilde fotoğraf çekerken, aynı anda birkaç kilometre içerideki yüksek dağda bulunan arkadaşı da bir fotoğraf gönderiyor.\n\n**İki fotoğraftan çıkarılabilecek en uygun sonuç aşağıdakilerden hangisidir?**",
["Hava olayları birbirine yakın yerlerde bile aynı anda farklı olabilir.","Antalya'nın iklimi kışın karlı geçer.","Sahil ile dağın iklimleri aynı olduğu için hava olayları da aynıdır.","Hava olayları bir bölgede her yerde aynı anda aynı biçimde görülür."],
[None,"Dağdaki kar yağışı o anki bir hava olayıdır; sahildeki Antalya'nın iklimi hakkında bilgi vermez.",
 "Fotoğraflar aynı anda iki yerde çok farklı hava olayları göstermektedir.",
 "Fotoğraflar bu genellemenin tersini göstermektedir."],
"Fotoğraflar aynı saatte, birbirine yakın iki yerde çekilmiştir: sahilde güneşli ve ılık bir hava varken dağda kar yağmaktadır. Hava olayları dar alanlarda ve kısa sürede değişebildiği için yakın yerlerde bile aynı anda farklı olabilir. B seçeneği, dağdaki anlık kar yağışından sahil şehrinin iklimine genelleme yapmaktadır.","P26")
# 37
CIZ["P27"]=tablo(["Veri seti","Kapsadığı süre","İçerik"],[["1","Dün (24 saat)","Saatlik sıcaklık ve yağış"],["2","Geçen ay","Günlük sıcaklık ve yağış"],["3","Geçen yıl","Aylık ortalama sıcaklık ve yağış"],["4","1991-2020","Aylık ortalama sıcaklık ve yağış"]],gen=(5.2,1.9))
q("deney_tasarimi","tablolu","kolay",
"Bir öğrenci, yaşadığı ilçenin iklimini belirlemek için bir araştırma yapacak. İlçedeki meteoroloji istasyonundan dört farklı veri setine ulaşabiliyor.\n\n**Öğrencinin araştırması için kullanması en uygun veri seti hangisidir?**",
["4","1","2","3"],
[None,"Bir günlük veri o günün hava durumunu gösterir.","Bir aylık veri o ayın hava olaylarını gösterir; iklim için çok kısadır.","Bir yıllık ortalamalar o yılın koşullarını yansıtır; o yıl alışılmadık sıcak ya da yağışlı geçmiş olabilir."],
"İklim, uzun yıllar boyunca toplanan verilerin ortalamasıyla belirlenir; bu süre genellikle 30 yıldır. 4 numaralı veri seti 1991-2020 yıllarını, yani 30 yılı kapsadığı için ilçenin iklimini en iyi yansıtır. 3 numaralı veri seti ortalama içerdiği için çekicidir, ancak tek bir yıla aittir.","P27",sira=True,dogru="4")
# 38
q("neden_sonuc","bağlam","zor",
"Doğu Anadolu'daki bir yaylada kamp yapan izciler, gündüz tişörtle dolaşırken gece montla uyumak zorunda kalıyor. Sahildeki bir kamp alanında ise gece ile gündüz arasındaki sıcaklık farkı daha az hissediliyor.\n\n**Yayladaki gece-gündüz sıcaklık farkının daha büyük olmasının nedenlerinden biri aşağıdakilerden hangisidir?**",
["Yayladaki havanın nemsiz olması nedeniyle gece ısının hızla kaybedilmesi","Yaylada Güneş'in gece de görülmesi","Yaylada gündüzlerin geceden çok daha kısa olması","Deniz kıyısının Güneş'e daha uzak olması"],
[None,"Güneş gece hiçbir yerde gökyüzünde değildir; Türkiye'de gece yarısı güneşi görülmez.",
 "Gündüz ile gece süreleri yayla ile sahil için mevsime göre benzerdir; aradaki fark büyük sıcaklık farkını açıklamaz.",
 "Uzaklık farkı önemsizdir; iki yer de Güneş'e hemen hemen eşit uzaklıktadır."],
"Su buharı ve deniz suyu ısıyı tutarak sıcaklık değişimlerini yumuşatır. İç bölgelerdeki yüksek yaylalarda hava kuru olduğu için gündüz yeryüzü hızla ısınır, gece ise ısı hızla kaybedilir; bu yüzden gece ile gündüz arasındaki sıcaklık farkı büyüktür. Kıyıdaki nemli hava ve deniz bu farkı azaltır.")
# 39
def _p28(ax):
    fig=ax.figure; ax.remove()
    a=fig.add_subplot(1,2,1); a.bar(["X","Y","Z"],[6.1,8.4,7.0],color="#a5d6a7",ec="#333",width=.55)
    for i,v in enumerate([6.1,8.4,7.0]): a.text(i,v+.15,f"{v}".replace(".",","),ha="center",fontsize=8.5)
    a.set_title("30 yıllık ortalama rüzgâr hızı",fontsize=9); a.set_ylabel("m/s",fontsize=8.5); a.set_ylim(0,11)
    b=fig.add_subplot(1,2,2); b.bar(["X","Y","Z"],[9.5,5.2,6.0],color="#ffcc80",ec="#333",width=.55)
    for i,v in enumerate([9.5,5.2,6.0]): b.text(i,v+.15,f"{v}".replace(".",","),ha="center",fontsize=8.5)
    b.set_title("Geçen haftanın ortalama rüzgâr hızı",fontsize=9); b.set_ylim(0,11)
CIZ["P28"]=(_p28,(5.6,2.5))
q("karar_tercih","görselli","zor",
"Bir enerji şirketi, en az 25 yıl çalışacak bir rüzgâr santralini X, Y ve Z bölgelerinden birine kuracak. Şirketin elinde her bölge için iki ayrı veri grafiği bulunuyor.\n\n**Şirketin santral için seçmesi en uygun bölge ve gerekçesi hangisidir?**",
["Y; uzun yıllık ortalamaya göre rüzgâr en kuvvetli bu bölgede eser.","X; geçen hafta rüzgâr en kuvvetli bu bölgede esmiştir.","Z; iki grafikte de orta değerlere sahiptir.","X; iki grafiğin toplamı en büyük olan bölgedir."],
[None,"Bir haftalık veri o haftanın hava durumunu gösterir; 25 yıllık bir yatırım için yeterli değildir.",
 "Santral için uzun yıllık verilerde en yüksek değeri veren bölge seçilmelidir; orta değer bir ölçüt değildir.",
 "Farklı süreleri kapsayan iki veriyi toplamak anlamlı değildir; uzun yıllık veri esas alınmalıdır."],
"Santral uzun yıllar çalışacağı için bölgenin rüzgâr iklimine, yani uzun yıllık ortalamalara bakılmalıdır. 30 yıllık ortalamada en yüksek rüzgâr hızı 8,4 m/s ile Y bölgesindedir. Geçen haftanın verisi kısa süreli bir hava olayını yansıtır; X'te o hafta güçlü rüzgâr esmiş olması bölgenin genelde rüzgârlı olduğunu göstermez.","P28")
# 40
GEM["P29"]=("""Three panels side by side, each showing a different weather observation tool in use, natural colours. Panel 1: two meteorologists on open grassland releasing a large white weather balloon with a small instrument box hanging below it, rising into the sky. Panel 2: a weather radar station: a tall tower topped with a large white spherical radome, on a hill. Panel 3: a weather satellite with solar panels orbiting high above the Earth, the curved Earth with cloud swirls below. No text, no numbers, no logos.""",["1","2","3"])
q("olumsuz_kok","görselli","orta",
"Meteoroloji genel müdürlüğünü ziyaret eden öğrencilere, hava tahmini için veri toplayan üç farklı yöntem tanıtılıyor.\n\n**Bu araçlarla yapılan ölçümlerden doğrudan elde edilemeyecek bilgi aşağıdakilerden hangisidir?**",
["Bir bölgenin 30 yıllık iklim özellikleri","Atmosferin üst katmanlarındaki o anki sıcaklık ve nem","Yağış bulutlarının o anki konumu ve hareketi","Geniş bir alandaki bulutların o anki dağılımı"],
[None,"1 numaralı fotoğraftaki balona bağlı ölçüm kutusu yükseldikçe sıcaklık ve nem ölçer.",
 "2 numaralı radar, yağış bulutlarının yerini ve hareketini izler.",
 "3 numaralı uydu, geniş alanlardaki bulut dağılımını görüntüler."],
"Fotoğraflardaki meteoroloji balonu, radar ve uydu, atmosferin o anki durumuyla ilgili veriler toplar; bu veriler kısa süreli hava tahminlerinde kullanılır. Bir bölgenin iklim özellikleri ise bu tür ölçümlerin 30 yıl gibi uzun bir süre boyunca kaydedilip ortalamalarının alınmasıyla belirlenir; tek bir ölçümden doğrudan elde edilemez.","P29")
# 41
def _p72(ax):
    ay=["O","Ş","M","N","M","H","T","A","E","E","K","A"]; A=[8,9,11,13,17,20,24,23,20,17,13,10]; B=[0,2,8,14,20,26,30,29,23,16,11,6]
    for v,e,c,m in ((A,"A şehri (yıllık ortalama 15,4 °C)","#1565c0","-o"),(B,"B şehri (yıllık ortalama 15,4 °C)","#c62828","-s")):
        ax.plot(range(12),v,m,c=c,ms=4.5,label=e)
    for i in (0,6):
        ax.text(i+(.25 if i==0 else 0),A[i]+(1 if i==0 else -3.2),str(A[i]),fontsize=9,color="#1565c0",ha="center"); ax.text(i+(.35 if i==0 else 0),B[i]+(-1.6 if i==0 else 1),str(B[i]),fontsize=9,color="#c62828",ha="center")
    ax.set_xticks(range(12)); ax.set_xticklabels(ay); ax.set_ylim(-3,41); ax.set_xlabel("Aylar",fontsize=9.5); ax.set_ylabel("30 yıllık ortalama\nsıcaklık (°C)",fontsize=9.5); ax.grid(alpha=.3); ax.legend(fontsize=8.5,loc="upper left"); ax.spines[["top","right"]].set_visible(False)
CIZ["P72"]=(_p72,(5.6,3.1))
q(tip="karsilastirma",kalip="grafikli",z="zor",g="P72",kurgu="KG10",islev="Öğrenci iki şehrin aylık ortalama sıcaklıklarını yalnız görselden alır.",
k="Bir gezi sitesinde şu cümle yazıyor: \"Yıllık ortalama sıcaklıkları aynı olan şehirlerin iklimi de aynıdır.\" Coğrafya öğrencisi Aslı, bu cümlenin yanlış olduğunu A ve B şehirlerinin 30 yıllık kayıtlarından hazırladığı grafikle göstermek istiyor.\n\n**Aslı'nın grafikten kanıt olarak göstermesi gereken bilgi hangisidir?**",
s=["Ocak ile Temmuz arasındaki farkın A'da 16, B'de 30 °C olması","En sıcak ayın her iki şehirde de Temmuz olması","Nisan ortalamalarının birbirine yakın olması","Yıllık ortalamanın iki şehirde de 15,4 °C olması"],
cel=[None,"İki şehrin benzeyen yönünü seçer; ortak özellik, iklimlerin farklı olduğunu göstermez.",
"Grafikte çizgilerin yaklaştığı yeri kanıt sanır; benzer değerler sitedeki cümleyi destekler.",
"Cümlenin çıkış noktasını kanıt olarak yineler; aynı ortalama farkı göstermez, gizler."],
coz="Sitedeki cümleyi çürütmek için ortalamaları aynı olan iki şehrin iklimlerinin farklı olduğunu gösteren bir veri gerekir. A'da Ocak ortalaması 8 °C, Temmuz ortalaması 24 °C'dir; fark 16 °C'dir. B'de ise 0 °C'den 30 °C'ye çıkılır; fark 30 °C'dir. B'nin kışı daha soğuk, yazı daha sıcaktır. İklim, tek bir ortalamayla değil, yıl içindeki değişimle birlikte tanımlanmalıdır.")

# 42
def _p30(ax):
    yk=["0 m\n(sahil)","1000 m","2000 m","3000 m"]; v=[24,18,12,6]
    ax.bar(yk,v,color=["#ffcc80","#ffe0b2","#e1f5fe","#b3e5fc"],ec="#333",width=.55)
    for i,x in enumerate(v): ax.text(i,x+.5,f"{x} °C",ha="center",fontsize=9)
    ax.set_ylim(0,28); ax.set_ylabel("Hava sıcaklığı (°C)"); ax.set_xlabel("Ölçümün yapıldığı yükselti"); ax.spines[["top","right"]].set_visible(False)
CIZ["P30"]=(_p30,(4.6,2.8))
q("veri_yorumlama","grafikli","orta",
"Bir dağcılık kulübü, Toros Dağları'na tırmanırken aynı gün, aynı saatte farklı yükseltilerdeki ekip üyelerinden hava sıcaklığı ölçümlerini topluyor.\n\n**Kulübün grafiğinden çıkarılabilecek sonuç aşağıdakilerden hangisidir?**",
["Bu ölçümlerde yükselti arttıkça hava sıcaklığı azalmıştır.","Yükselti arttıkça hava sıcaklığı artmıştır.","Sahilin iklimi dağın zirvesinin ikliminden kesinlikle daha sıcaktır.","Hava sıcaklığı yükseltiden etkilenmez."],
[None,"Sıcaklık 24 °C'den 6 °C'ye düşmüştür; ilişki ters kurulmuştur.",
 "Tek bir günün ölçümü iki yerin iklimini karşılaştırmak için yeterli değildir; iklim için uzun yıllık veri gerekir.",
 "Grafikte sıcaklık her 1000 m'de 6 °C azalmıştır; yükseltinin etkisi açıktır."],
"Grafikte deniz seviyesinde 24 °C olan sıcaklık, her 1000 metrede yaklaşık 6 °C azalarak 3000 metrede 6 °C'ye inmiştir. Bu ölçümler aynı gün ve aynı saatte yapıldığı için o anki hava sıcaklığının yükseltiyle azaldığını gösterir. C seçeneği tek bir günün verisinden iklim hakkında kesin bir yargıya varır.","P30")
# 43
GEM["P31"]=("""Two panels side by side showing the same river valley with a village, a bridge and poplar trees, the same viewpoint. Panel 1 (early morning, cool, calm, no wind): a thick white fog fills the bottom of the valley so the village, bridge and trees are barely visible, only the hill tops stick out into the sunlight; a few droplets on the grass in the foreground. Panel 2 (late morning of the same day): the Sun is higher and warm, the fog has disappeared completely, the village, river and bridge are clearly visible under a clear sky. No text, no numbers.""",["Sabah 07.00","Sabah 11.00"])
q("neden_sonuc","görselli","zor",
"Bir köy fotoğrafçısı, sonbaharda aynı vadiyi aynı gün iki farklı saatte fotoğraflıyor. Köyün yaşlıları, rüzgârsız ve serin sabahlarda bu durumun sık yaşandığını söylüyor.\n\n**Fotoğraflardaki değişimin nedeni en doğru hangi seçenekte açıklanmıştır?**",
["Gece soğuyan havadaki su buharı yoğuşup sis oluşturmuş, hava ısınınca sis dağılmıştır.",
 "Sabah yağmur bulutları vadiye inmiş, öğleye doğru yağmur yağıp bulutlar boşalmıştır.",
 "Gece vadide kar yağmış, sabah güneşte eriyip görünmez olmuştur.",
 "Sis, havanın ısınmasıyla oluşan bir duman tabakasıdır; hava soğuyunca kaybolmuştur."],
[None,"Fotoğraflarda yağmur yağdığına dair bir ipucu yoktur; vadideki beyaz tabaka yere yakın sistir.",
 "Görsellerde kar yoktur; çimenlerdeki damlacıklar ve beyaz tabaka sis olayına işaret eder.",
 "Sis duman değil, yoğuşmuş su damlacıklarıdır; ısınmayla oluşmaz, soğumayla oluşur."],
"Gece yeryüzü ve yere yakın hava soğur; rüzgârsız havada su buharı yoğuşarak yere yakın küçük su damlacıkları oluşturur. Bu damlacıkların oluşturduğu tabaka sistir ve 07.00 fotoğrafındaki vadide görülmektedir. Güneş yükseldikçe hava ısınır, damlacıklar buharlaşır ve 11.00'de sis dağılmıştır. D seçeneği oluşum koşulunu ters kurmuştur.","P31",kurgu="KG17",islev="Öğrenci vadinin iki saatteki görünümü bilgisini yalnız görselden alır.")
# 44
q("surec_siralama","öncüllü","zor",
"Bir meteorolog, yaz aylarında görülen dolu yağışının oluşumunu anlatmak için aşağıdaki aşamaları karışık sırayla yazıyor.\n\n1. Buz tanesi güçlü hava akımıyla tekrar yukarı taşınır, üzerine yeni su damlaları donar.\n2. Bulut içindeki su damlası güçlü yükselici hava akımıyla soğuk katmanlara taşınıp donar.\n3. Yeterince ağırlaşan buz tanesi yere dolu olarak düşer.\n4. Donmuş tane aşağı inerken üzerine su damlaları yapışır.\n\n**Aşamaların doğru sırası aşağıdakilerden hangisidir?**",
["2, 4, 1, 3","2, 1, 4, 3","4, 2, 1, 3","2, 4, 3, 1"],
[None,"Tane önce aşağı inip su damlalarıyla kaplanır, sonra yeniden yukarı taşınıp bu su donar; 4, 1'den önce gelir.",
 "Su damlası önce donmalıdır; donmamış damlanın üzerine yapışma ile dolu tanesi oluşmaz.",
 "Tane yere düşmeden önce yukarı-aşağı hareketlerle büyür; düşme son aşamadır."],
"Dolu, güçlü dikey hava akımlarının olduğu bulutlarda oluşur. Önce su damlası yükselici akımla soğuk katmanlara taşınıp donar (2). Aşağı inerken üzerine su damlaları yapışır (4); yeniden yukarı taşındığında bu su donar ve tane katman katman büyür (1). Tane, akımın taşıyamayacağı kadar ağırlaşınca yere dolu olarak düşer (3).")
# 45

CIZ["P70"]=tablo(["Gün","K limanı (birim)","L limanı (birim)"],[["Pazartesi","1012","1008"],["Salı","1020","1006"],["Çarşamba","1004","1018"],["Perşembe","1010","1010"]],gen=(4.8,2.0))
q(tip="karar_tercih",kalip="tablolu",z="zor",g="P70",kurgu="KG8",islev="Öğrenci iki limanın dört gündeki hava basınçlarını yalnız görselden alır.",
k="Yelken takımı, K limanından L limanına bir günde ulaşmayı deneyecek. Kaptan, arkadan esen ve olabildiğince kuvvetli bir rüzgâr istiyor. İki limandaki hava basıncı tahminlerini inceleyip yola çıkılacak günü seçiyor.\n\n**Kaptanın seçmesi gereken gün hangisidir?**",
sira=True,dogru="Salı",s=["Pazartesi","Salı","Çarşamba","Perşembe"],
cel=["Rüzgârın yönünü doğru bulur ama basınç farkını karşılaştırmaz; bu gün fark yalnız 4 birimdir.",None,
"En büyük farkı arar ama yönü önemsemez; basınç L'de yüksek olduğundan rüzgâr karşıdan eser.",
"Basıncın eşit olduğu günü uygun hava sayar; basınç farkı olmayınca iki liman arasında rüzgâr beklenmez."],
coz="Rüzgâr yüksek basınçtan alçak basınca doğru eser. K'den L'ye giderken rüzgârın arkadan gelmesi için basıncın K'de daha yüksek olması gerekir; bu koşulu pazartesi ve salı sağlar. Basınç farkı büyüdükçe rüzgâr kuvvetlenir. Pazartesi fark 1012 − 1008 = 4, salı 1020 − 1006 = 14 birimdir. Kaptan salı gününü seçmelidir.")

# 46
q(tip="onculu",kalip="öncüllü",z="orta",kurgu="KG3",
k="Bursa'da yaşayan Kerem'in telefonuna şu uyarı geliyor: \"Yarın 14.00-18.00 arasında kent merkezinde dolu bekleniyor. Sıcaklık, son 30 yılın mayıs ortalamasının 4 °C altında olacak.\" Kerem uyarıyla ilgili üç yorum yapıyor.\n\nI. Uyarıda kısa süreli ve dar bir alanda görülecek bir hava olayı bildirilmiştir.\nII. Uyarı hazırlanırken iklim verisinden de yararlanılmıştır.\nIII. Uyarı, Bursa'nın ikliminin soğuduğunu göstermektedir.\n\n**Kerem'in yorumlarından hangileri doğrudur?**",
sira=True,dogru="I ve II",s=["Yalnız I","I ve II","II ve III","I, II ve III"],
cel=["Uyarıyı yalnız hava durumu olarak görür; 30 yıllık mayıs ortalamasının bir iklim verisi olduğunu atlar.",None,
"Ortalamanın altında kalmayı iklim değişikliği sayar ve dolunun yerini, saatini bildiren bölümü gözden kaçırır.",
"Tek günlük sapmadan uzun süreli sonuç çıkarır; bir günün soğuk geçmesi 30 yıllık ortalamayı değiştirmez."],
coz="Dolu, dört saatlik bir aralıkta ve kent merkezinde beklenmektedir; kısa süreli ve dar alanlı bir hava olayıdır (I doğru). Son 30 yılın mayıs ortalaması uzun süreli ölçümlere dayanan bir iklim verisidir ve karşılaştırma için kullanılmıştır (II doğru). Bir günün ortalamadan soğuk olması hava olayıdır, iklimin soğuduğunu göstermez (III yanlış).")

# 47
q(tip="karar_tercih",kalip="bağlam",z="kolay",kurgu="KG8",
k="Belediyenin festival ekibi iki karar verecek. Birincisi, gelecek yıl yapılacak açık hava festivalinin hangi aya konacağıdır. İkincisi ise festivalden bir gün önce, sahnenin üstüne tente gerilip gerilmeyeceğidir.\n\n**Ekibin bu kararlarda sırasıyla yararlanması gereken bilgiler hangi seçenekte verilmiştir?**",
s=["Uzun yıllık yağış ortalamaları – ertesi günün hava tahmini","Ertesi günün hava tahmini – uzun yıllık yağış ortalamaları","Bu yılın bir haftalık gözlemi – uzun yıllık yağış ortalamaları","Ertesi günün hava tahmini – geçen yılın aynı günündeki hava"],
cel=[None,"Bilgi türlerini doğru seçer ama sırasını ters çevirir; bir günlük tahmin gelecek yılın ayını seçmeye yaramaz.",
"Kısa bir gözlemi bütün yıla geneller ve bir günlük karar için ortalamaya bakar; ortalama yarın yağış olup olmayacağını söylemez.",
"Geçen yıl aynı gün görülen havanın yineleneceğini düşünür; hava olayları yıldan yıla aynı günde değişebilir."],
coz="Gelecek yılın ayını seçmek için o yerde hangi ayların genellikle az yağışlı geçtiği bilinmelidir; bu, uzun yılların ortalamasına, yani iklim bilgisine dayanır. Tente kararı ise yalnız ertesi günün yağışına bağlıdır; bunun için kısa süreli hava tahminine bakılır. Bu yüzden sıra, iklim verisi ve ardından hava tahmini olmalıdır.")

# 48
q("deney_tasarimi","uzun şıklı","zor",
"Bir öğrenci, kara ve denizin farklı hızlarda ısındığını göstererek deniz melteminin nedenini açıklamak istiyor. Elinde iki özdeş cam kap, kum, su, iki termometre ve bir masa lambası var.\n\n**Öğrencinin kuracağı en uygun düzenek aşağıdakilerden hangisidir?**",
["Kaplardan birine kum, ötekine eşit kütlede su koyup ikisini lambanın altına eşit uzaklıkta yerleştirmek ve sıcaklıkları belirli aralıklarla ölçmek",
 "Kaplardan birine kum, ötekine su koyup kum kabını lambaya yakın, su kabını uzak yerleştirmek ve sıcaklıkları ölçmek",
 "İki kaba da kum koyup birini lambanın altına, ötekini gölgeye yerleştirmek ve sıcaklıkları ölçmek",
 "Kaplardan birine az, ötekine çok kum koyup ikisini lambanın altına yerleştirmek ve sıcaklıkları ölçmek"],
[None,"Uzaklık farklı olursa iki kabın aldığı enerji de farklı olur; farkın kum-su farkından mı uzaklıktan mı kaynaklandığı anlaşılamaz.",
 "İki kapta da kum olduğu için kara ile deniz karşılaştırılmamış olur.",
 "Bu düzenekte madde türü değişmemiştir; kum ile su karşılaştırılmamıştır."],
"Deneyde bağımsız değişken maddenin türü (kum ya da su) olmalıdır. Diğer değişkenler, yani madde miktarı, lambaya uzaklık ve ısıtma süresi, iki kapta eşit tutulmalıdır. A seçeneğindeki düzenek bu koşulları sağlar; ölçümler kumun sudan daha hızlı ısındığını gösterecektir. B seçeneği madde türünü doğru değiştirse de uzaklığı da değiştirdiği için güvenilir değildir.")
# 49
q("hata_bulma","bağlam","orta",
"Bir haber sitesinde şu başlık yer alıyor: \"Bu kış İzmir'e hiç kar yağmadı; İzmir'in iklimi değişti!\"\n\n**Bu başlıktaki bilimsel hata aşağıdakilerden hangisidir?**",
["Tek bir kışın hava olaylarına bakılarak iklim hakkında sonuca varılması","İzmir'de kışın kar yağmamasının haber yapılması","Kar yağışının bir hava olayı olarak ele alınması","İklim değişikliği diye bir kavramın kullanılması"],
[None,"Bir olayın haber yapılması bilimsel bir hata değildir.","Kar yağışı gerçekten bir hava olayıdır; bu doğru bir yaklaşımdır.","İklim değişikliği bilimsel bir kavramdır; hata kavramın kullanımında değil, kanıtın yetersizliğindedir."],
"İklim, en az 30 yıllık verilerin ortalamasıyla belirlenir. Tek bir kışta kar yağmaması bir hava olayıdır ve iklimin değiştiğini kanıtlamaz; üstelik İzmir'in iklimi zaten kışları ılık geçen ve kar yağışının seyrek görüldüğü bir iklimdir. Başlık, kısa süreli bir gözlemden uzun süreli bir sonuca varan aşırı bir genelleme yapmaktadır.")
# 50
def _p73(ax):
    g=["Pzt","Sal","Çar","Per","Cum"]; v=[1019,1016,1008,1001,1012]
    ax.plot(range(5),v,"-o",c="#283593",lw=1.8,ms=5)
    for i,b in enumerate(v): ax.text(i+(.0 if i!=3 else 0),b+(1.4 if i!=3 else -2.8),str(b),ha="center",fontsize=9)
    ax.set_xticks(range(5)); ax.set_xticklabels(["Pazartesi","Salı","Çarşamba","Perşembe","Cuma"],fontsize=9); ax.set_ylim(995,1025); ax.set_xlim(-.4,4.4); ax.set_ylabel("Hava basıncı (birim)",fontsize=9.5); ax.grid(alpha=.3); ax.spines[["top","right"]].set_visible(False)
CIZ["P73"]=(_p73,(5.0,2.9))
q(tip="grafik_yorumlama",kalip="grafikli",z="orta",g="P73",kurgu="KG17",islev="Öğrenci hava basıncının günlere göre değişimini yalnız görselden alır.",
k="Balıkçı Sena, teknesindeki barometreden her sabah hava basıncını okuyup beş günlük grafiğini çiziyor. Hafta boyunca yalnız bir gün kuvvetli yağış ve fırtına yaşanıyor.\n\n**Grafiğe göre fırtınanın yaşanmış olma olasılığı en yüksek gün ve nedeni hangi seçenekte verilmiştir?**",
s=["Perşembe; alçak basınçta yükselen hava soğuyup bulut oluşturur.","Perşembe; alçak basınçta alçalan hava ısınıp bulut oluşturur.","Pazartesi; yüksek basınçta yükselen hava soğuyup bulut oluşturur.","Pazartesi; yüksek basınçta alçalan hava yağışı artırır."],
cel=[None,"Günü doğru seçer ama hava hareketini ters kurar; alçak basınç alanında hava alçalmaz, yükselir.",
"Bulutun oluşumunu doğru anlatır ama bunu yüksek basınca bağlar; yüksek basınçta hava alçalır.",
"Basınç değerinin büyüklüğünü yağışın gücü sanır; alçalan havada bulut oluşumu zorlaşır, gökyüzü genellikle açıktır."],
coz="Basınç, 1001 birimle en düşük değerine perşembe günü inmiştir. Alçak basınç alanında hava yükselir; yükseldikçe soğur, içindeki su buharı yoğuşur ve bulutlar oluşur. Bu da yağış olasılığını artırır. Pazartesi basınç en yüksektir; yüksek basınçta hava alçaldığı için genellikle açık hava beklenir.")


# ===================== OYSS =====================
def o(tip,z,k,p,g=None,**e):
    d=dict(tip=tip,z=z,k=k,p=p); d.update(e)
    if g: d["g"]=g
    O.append(d)
# O1 — deney tasarlatan

o(tip="deney_tasarimi",z="orta",kurgu="KG11",
k="Aynı kentin Tepe ve Çay mahallelerinde oturan iki arkadaş, \"Aynı yağmur iki mahalleye eşit miktarda yağmayabilir.\" hipotezini sınamak istiyor. Ellerinde farklı ağız genişliklerinde kavanozlar, cetveller ve bant var. Yağmurun akşam başlayıp sabaha kadar süreceği bildiriliyor.",
p=[("Arkadaşların iki mahallede kullanacağı kavanozların ve ölçümün hangi yönlerden aynı olması gerektiğini yazınız. En az iki özellik belirtiniz.",
"Kavanozların ağız genişliği ve biçimi aynı olmalı, ikisi aynı anda dışarı konup aynı anda ölçülmelidir. Su yüksekliği aynı birimle ve aynı biçimde ölçülmelidir.",3,
"Yalnız bir özellik yazan cevap 1 puan; iki özelliği yazıp birini 'aynı renk' gibi sonucu etkilemeyen bir özellik seçen cevap 2 puan."),
("Kavanozların nereye yerleştirileceğini nedeniyle açıklayınız.",
"Ağaç, saçak ve duvar altından uzak, açık ve düz bir yere konmalıdır; aksi hâlde yağmur kavanoza ulaşamaz ya da yapraklardan ek su damlar ve ölçüm yanlış olur.",2,
"Açık alanı yazıp nedenini belirtmeyen cevap 1 puan."),
("Sabah Tepe'de 18 mm, Çay'da 7 mm su ölçülüyor. Bu sonuçla hangi konuda yargıya varılamayacağını bir örnekle yazınız.",
"Örnek: Tepe Mahallesi'nin ikliminin daha yağışlı olduğu söylenemez; tek gecelik ölçüm yalnız o geceki hava olayını gösterir. Hipotez ise desteklenmiştir.",2,
"İklim yargısına varılamayacağını yazıp ölçümün tek geceye ait olduğunu belirtmeyen cevap 1 puan.")])

# O2
CIZ["P34"]=klimagramlar([("K şehri",[5,6,9,13,17,21,24,24,20,15,10,7],[190,160,130,90,60,35,20,25,60,120,170,200]),
                         ("L şehri",[-12,-10,-4,5,11,15,19,19,14,7,-1,-8],[25,25,35,50,70,55,30,25,25,35,30,25])],gen=(6,2.6))
o("veri_yorumlama","orta",
"Coğrafya ve fen öğretmenleri ortak bir etkinlik hazırlıyor. Öğrencilere iki şehrin 1991-2020 yıllarına ait aylık ortalama sıcaklık ve yağış grafikleri veriliyor.",
[("Hangi şehrin kışları daha sert geçer? Grafikten iki veriyle destekleyiniz.","L şehrinin kışları daha sert geçer. L'de Ocak ortalaması −12 °C, Aralık ortalaması −8 °C'dir; K'de ise kış ortalamaları 5-7 °C'dir.",2,
  "Şehri doğru seçip yalnız bir veriyle destekleyen cevap 1 puan."),
 ("K şehrinde yağışın en çok ve en az olduğu mevsimleri yazınız.","K'de yağış en çok kışın (Aralık-Ocak, yaklaşık 190-200 mm), en az yazın (Temmuz, yaklaşık 20 mm) görülür.",2,
  "Mevsimlerden yalnız birini doğru yazan cevap 1 puan."),
 ("Geçen yıl 15 Ocak'ta K şehrinde sıcaklık −4 °C ölçülmüştür. Bu ölçüm, grafiklerin gösterdiği iklim bilgisini değiştirir mi? Açıklayınız.","Değiştirmez. −4 °C tek bir güne ait bir hava olayıdır; grafik ise 30 yıllık ortalamaları gösterir. Tek bir soğuk gün uzun yılların ortalamasını belirgin biçimde değiştirmez.",3,
  "Değiştirmeyeceğini yazıp gerekçede yalnız \"tek gün\" ya da yalnız \"30 yıllık ortalama\" fikrini kullanan cevap 2 puan; yalnız \"değiştirmez\" yazan cevap 1 puan.")],"P34")
# O3
def _p35(ax):
    y=np.arange(1995,2025); rng=np.random.default_rng(7); v=14.2+rng.normal(0,.35,len(y)); v[y==2012]=12.4; v[y==2018]=15.6
    ax.plot(y,v,"-o",ms=3,c="#1565c0"); ax.axhline(v.mean(),c="#333",ls="--",lw=1)
    ax.text(1995,15.95,f"30 yıllık ortalama ≈ {v.mean():.1f} °C".replace(".",","),fontsize=8)
    for yy in (2012,2018): ax.annotate(str(yy),(yy,v[y==yy][0]),(yy+1.2,v[y==yy][0]+(.35 if yy==2018 else -.35)),fontsize=8,arrowprops=dict(arrowstyle="-",lw=.7))
    ax.set_ylim(11.5,16.5); ax.set_xlabel("Yıl"); ax.set_ylabel("Yıllık ortalama sıcaklık (°C)",fontsize=8.5); ax.grid(alpha=.25)
CIZ["P35"]=vir((_p35,(5.2,2.8)))
o("grafik_yorumlama","zor",
"Belediyenin çevre biriminde çalışan bir uzman, ilçenin 1995-2024 yılları arasındaki yıllık ortalama sıcaklıklarını bir grafikte topluyor. Grafikte 2012 ve 2018 yılları ayrıca işaretlenmiştir.",
[("2012 ve 2018 yıllarının diğer yıllardan farkını grafikteki değerlerle açıklayınız.","2012 yılı ortalamanın belirgin biçimde altında (yaklaşık 12,4 °C), 2018 yılı ise belirgin biçimde üstünde (yaklaşık 15,6 °C) kalmıştır; bu iki yıl olağan dışı soğuk ve sıcak geçmiştir.",2,
  "Yıllardan yalnız birinin farkını doğru açıklayan cevap 1 puan."),
 ("Bir öğrenci 2018 verisine bakarak \"İlçenin iklimi sıcaklaştı.\" diyor. Grafiğin tamamına göre bu yorumu değerlendiriniz.","Yorum doğru değildir. 2018'den sonraki yıllarda sıcaklık yeniden ortalama çevresine dönmüştür; tek bir sıcak yıl iklimin değiştiğini göstermez. İklimin değiştiğini söylemek için uzun yıllar boyunca süren bir eğilim görülmelidir.",3,
  "Yorumun yanlış olduğunu belirtip yalnız \"tek yıl yetmez\" diyen ve grafikteki sonraki yıllara değinmeyen cevap 2 puan; yalnız \"yanlış\" diyen cevap 1 puan."),
 ("Bu ilçenin iklimini tanımlarken hangi değeri kullanmak daha doğru olur? Nedenini yazınız.","Yaklaşık 14,0 °C olan 30 yıllık ortalamayı kullanmak daha doğrudur; çünkü iklim uzun yıllar boyunca görülen hava koşullarının ortalamasıdır ve tek tek yıllardaki sapmalardan etkilenmez.",2,
  "30 yıllık ortalamayı seçip nedenini açıklamayan cevap 1 puan.")],"P35",kurgu="KG3",islev="Öğrenci yıllık ortalama sıcaklıklar bilgisini yalnız görselden alır.")
# O4
def _p36(ax):
    ax.add_patch(Rectangle((-4,-1),4,1,fc="#64b5f6",ec="none")); ax.add_patch(Rectangle((0,-1),4,1.15,fc="#a1887f",ec="none"))
    ax.text(-2,-.6,"Deniz",ha="center",fontsize=10,weight="bold",color="white"); ax.text(2,-.5,"Kara",ha="center",fontsize=10,weight="bold",color="white")
    ax.add_patch(Circle((3.4,2.5),.28,fc="#eeeeee",ec="#9e9e9e")); ax.add_patch(Circle((3.52,2.58),.24,fc="white",ec="none"))
    for x,t in ((-2,"Hava: 19 °C"),(2,"Hava: 11 °C")): ax.text(x,.9,t,ha="center",fontsize=10,bbox=dict(boxstyle="round",fc="white",ec="#555"))
    ax.text(-3.9,2.6,"Saat 03.00",fontsize=9.5,style="italic")
    ax.set_xlim(-4,4); ax.set_ylim(-1,3.0); ax.set_aspect("equal"); ax.axis("off")

o(tip="neden_sonuc",z="orta",kurgu="KG5",
k="Kayseri'nin üzerinde geniş bir bulut kümesi var. Aynı anda Erciyes Dağı'nın yüksek kesimindeki kayak merkezinde hava sıcaklığı −6 °C, kent merkezinde 5 °C ölçülüyor. Buluttan ayrılan kar taneleri iki yere doğru düşmeye başlıyor.",
p=[("Kayak merkezinde ve kent merkezinde görülmesi beklenen yağış türlerini nedeniyle yazınız.",
"Kayak merkezinde kar yağar, çünkü hava 0 °C'nin altındadır ve taneler erimez. Kent merkezinde yağmur görülür, çünkü taneler sıcaklığı 0 °C'nin üstündeki havadan geçerken erir.",3,
"İki yağışı doğru yazıp sıcaklıkla ilişkilendirmeyen cevap 1 puan; yalnız bir yeri nedeniyle açıklayan cevap 2 puan."),
("Gece kentte ve üzerindeki havada sıcaklık −3 °C'ye düşerse yağışta olacak değişikliği yazınız.",
"Kar taneleri artık erimeden yere ulaşacağı için kent merkezinde de kar yağar.",2,
"'Kar yağar' yazıp tanelerin erimemesine değinmeyen cevap 1 puan."),
("Kentte görülen bu değişikliğin bir hava olayı mı, iklim değişikliği mi olduğunu gerekçesiyle belirtiniz.",
"Hava olayıdır; birkaç saat içinde, sıcaklığın düşmesiyle ortaya çıkmıştır. İklim için uzun yılların verisi gerekir.",2,
"'Hava olayı' yazıp süre ölçütünü kullanmayan cevap 1 puan.")])

# O5
def _p37(ax):
    ax.add_patch(FancyBboxPatch((0,0),10,5.4,boxstyle="round,pad=.1",fc="#fffde7",ec="#f9a825",lw=1.6))
    ax.text(5,5.0,"HAVA MI, İKLİM Mİ?",ha="center",fontsize=11,weight="bold",color="#e65100")
    sat=["1. İklim, bir yerde birkaç gün boyunca görülen hava koşullarıdır.","2. Hava olayları dar bir alanda kısa sürede değişebilir.",
         "3. Dolu, havadaki su buharının yerdeki soğuk yüzeylerde donmasıyla oluşur.","4. Rüzgâr, alçak basınçtan yüksek basınca doğru eser.",
         "5. Sis, yere yakın havada yoğuşan küçük su damlacıklarından oluşur."]
    for i,t in enumerate(sat): ax.text(.4,4.2-i*.85,t,fontsize=8.8,va="center")
    ax.set_xlim(-.2,10.2); ax.set_ylim(-.2,5.6); ax.axis("off")
CIZ["P37"]=(_p37,(5.8,3.1))
o("hata_bulma","orta",
"Okul koridoruna asılacak bir bilgi panosu hazırlayan Defne, panoya beş cümle yazıyor. Öğretmeni panoyu okuyunca bazı cümlelerde bilimsel hata olduğunu söylüyor.",
[("Panodaki hatalı cümlelerin numaralarını yazınız.","1, 3 ve 4 numaralı cümleler hatalıdır.",3,
  "Hatalı cümlelerden ikisini doğru bulan cevap 2 puan, birini doğru bulan cevap 1 puan; doğru bir cümleyi hatalı sayan cevaptan 1 puan düşülür."),
 ("Hatalı cümleleri bilimsel olarak doğru hâle getirerek yeniden yazınız.","1. İklim, geniş bir alanda uzun yıllar (genellikle en az 30 yıl) boyunca görülen hava olaylarının ortalamasıdır. 3. Dolu, bulut içindeki su damlacıklarının donup buz katmanlarıyla büyümesiyle oluşan yağıştır (yerdeki soğuk yüzeylerde donmayla oluşan kırağıdır). 4. Rüzgâr, yüksek basınçtan alçak basınca doğru eser.",4,
  "Her doğru düzeltme 1 puan; üç cümlenin tamamını doğru düzelten ve dolu ile kırağı farkını belirten cevap 4 puan.")],"P37")
# O6
CIZ["P38"]=tablo(["Olay","Oluştuğu yer","Su buharının geçirdiği değişim"],
    [["Yağmur","Bulut","Yoğuşma (sıvı damla)"],["Kar","Bulut","Doğrudan buz kristali"],["Dolu","Bulut","Donan damlaların katmanla büyümesi"],
     ["Çiy","Yerdeki soğuk cisimler","Yoğuşma (sıvı damla)"],["Kırağı","Yerdeki soğuk cisimler","Doğrudan buz kristali"],["Sis","Yere yakın hava","Yoğuşma (küçük damlacıklar)"]],gen=(7,2.6))
o("karsilastirma","orta",
"Bir meteoroloji gözlem kampına katılan öğrenciler, yıl boyunca gözlemledikleri altı hava olayını oluştukları yere ve su buharının geçirdiği değişime göre bir tabloda topluyor.",
[("Tablodaki olaylardan hangileri yağış olarak sınıflandırılır? Sınıflandırmada kullandığınız ölçütü yazınız.","Yağmur, kar ve dolu yağıştır; çünkü bulutta oluşup yeryüzüne düşerler. Çiy, kırağı ve sis bulutta oluşup düşmez.",3,
  "Üç yağışı doğru seçip ölçütü yazmayan cevap 2 puan; yağışlardan ikisini doğru seçen cevap 1 puan."),
 ("Çiy ile kırağının benzer ve farklı yönlerini birer cümleyle yazınız.","Benzerlik: İkisi de su buharının yerdeki soğuk cisimlerin yüzeyinde oluşmasıyla meydana gelir. Fark: Çiy sıvı damlalardan oluşur; kırağı ise sıcaklık 0 °C'nin altındayken su buharının doğrudan buz kristallerine dönüşmesiyle oluşur.",2,
  "Benzerlik ya da farktan yalnız birini doğru yazan cevap 1 puan."),
 ("Kış sabahlarında aynı bahçede bazen çiy, bazen kırağı görülmesinin nedenini açıklayınız.","Belirleyici olan yüzeyin sıcaklığıdır. Yüzey sıcaklığı 0 °C'nin üstündeyse su buharı sıvı damlalara dönüşür (çiy), 0 °C'nin altındaysa buz kristallerine dönüşür (kırağı).",2,
  "Sıcaklığın etkili olduğunu yazıp 0 °C sınırını belirtmeyen cevap 1 puan.")],"P38",kurgu="KG1",islev="Öğrenci hava olaylarının oluşum özellikleri bilgisini yalnız görselden alır.")
# O7

GEM["P75"]=("Single wide panoramic illustration of one city seen from a high hill viewpoint. The LEFT half of the city is under a blue sunny sky with light buildings and dry streets. Over the RIGHT half of the city hangs one large dark grey rain cloud with visible slanting rain streaks falling on the buildings, wet dark streets. In the foreground on the hill a plain fabric wind-sock on a pole and a row of poplar trees are all clearly blown from the RIGHT toward the LEFT. No people, no landmarks. No arrows, no text, letters or numbers.",[])
o(tip="gozlem_yorumlama",z="kolay",g="P75",kurgu="KG5",islev="Öğrenci kentin iki yanındaki hava olaylarını ve rüzgârın yönünü yalnız görselden alır.",
k="Seyir terasından kentine bakan Nehir, evinin bulunduğu sol taraftaki mahallede çamaşırlarını balkona astığını hatırlıyor. Eve dönmesine bir saat var. Karşısındaki manzarayı inceleyip annesini arayıp aramamaya karar verecek.",
p=[("Kentin sol ve sağ yanında o anda görülen havayı karşılaştırınız.",
"Sol yanda hava güneşli ve kurudur; sağ yanda koyu bulutlar vardır ve yağmur yağmaktadır.",2,
"Yalnız bir yanı doğru anlatan cevap 1 puan."),
("Nehir'in mahallesinde bir saat içinde havanın nasıl değişebileceğini manzaradaki bir ipucuyla tahmin ediniz.",
"Yağmur başlayabilir; rüzgâr tulumu ve ağaçlar rüzgârın sağdan sola estiğini gösteriyor. Rüzgâr yağmur bulutunu Nehir'in mahallesine doğru taşıyabilir.",3,
"'Yağmur yağabilir' yazıp rüzgârın yönünden yararlanmayan cevap 1 puan; yönü yazıp bulutun taşınmasına bağlamayan cevap 2 puan."),
("Büyük kentlerde semtlere göre ayrı hava tahmini yapılmasının nedenini açıklayınız.",
"Hava olayları dar bir alanda görülebilir ve kısa sürede değişir; aynı anda bir semtte yağmur yağarken ötekinde güneş olabilir.",2,
"Dar alan ya da kısa süre özelliklerinden birini yazan cevap 1 puan.")])

# O8 — deney tasarlatan
o("deney_tasarimi","zor",
"Ayaz adlı öğrenci, çiyin havadaki su buharının soğuk bir yüzeyde yoğuşmasıyla oluştuğunu sınıfta göstermek istiyor. Elinde iki özdeş metal bardak, buz, oda sıcaklığında su, bir termometre ve bir kâğıt havlu bulunuyor.",
[("Kuracağı düzeneği deney ve kontrol düzeneği olarak tarif ediniz.","Deney düzeneği: Birinci bardağa buzlu su konur. Kontrol düzeneği: İkinci bardağa aynı miktarda oda sıcaklığında su konur. Bardakların dışı önce kâğıt havluyla kurulanır ve ikisi aynı ortamda bekletilir.",3,
  "İki düzeneği doğru tarif edip bardakların dışının kurulanmasından ya da aynı ortamda bekletilmesinden söz etmeyen cevap 2 puan; yalnız buzlu su bardağını tarif eden cevap 1 puan."),
 ("Bu deneyde bağımsız, bağımlı ve kontrol edilen değişkenleri yazınız.","Bağımsız değişken: Bardağın yüzey sıcaklığı. Bağımlı değişken: Bardağın dış yüzeyinde su damlacıklarının oluşup oluşmaması. Kontrol edilen değişkenler: Bardakların cinsi ve büyüklüğü, su miktarı, ortam ve bekleme süresi.",3,
  "Değişkenlerden ikisini doğru yazan cevap 2 puan, birini doğru yazan cevap 1 puan."),
 ("Bir arkadaşı, buzlu bardağın dışındaki damlaların bardağın içinden sızdığını söylüyor. Bu iddianın yanlış olduğunu gösterecek bir deneme öneriniz.","İçine boya katılmış buzlu su kullanılabilir; dıştaki damlalar renksiz olursa içeriden sızmadığı anlaşılır. Ayrıca kontrol bardağında da su olduğu hâlde dışında damla oluşmaması, damlaların bardağın soğukluğundan kaynaklandığını gösterir.",2,
  "Geçerli tek bir yol (boyalı su ya da kontrol bardağıyla karşılaştırma) öneren ama sonucun nasıl yorumlanacağını yazmayan cevap 1 puan.")],kurgu="KG11")
# O9

CIZ["P74"]=cubuk(["05.00","06.00","07.00","08.00","09.00","10.00"],[6,8,9,14,21,28],"Tahmin edilen rüzgâr hızı (km/sa)",ylim=(0,33),renk="#a5d6a7")
o(tip="karar_tercih",z="kolay",g="P74",kurgu="KG13",islev="Öğrenci rüzgâr hızının saatlere göre tahminini yalnız görselden alır.",
k="Kapadokya'da sıcak hava balonu işleten bir firma, güvenlik için rüzgâr hızı 10 km/sa'in altındayken uçuş yapıyor. Uçuş bir saat sürüyor ve balon, inene kadar bu koşulun sağlandığı bir saatte kalkmak zorunda. Firma ertesi gün için hazırlanan rüzgâr tahminini inceliyor.",
p=[("Balonun bir saatlik uçuş için saat başlarından hangilerinde kalkabileceğini grafikteki değerlerle gerekçelendiriniz.",
"05.00 ve 06.00'da kalkabilir. 05.00, 06.00 ve 07.00'de hız 6, 8 ve 9 km/sa'tir. 07.00'de kalkan balon 08.00'de inerken hız 14 km/sa'e çıkmış olur.",3,
"07.00'yi de ekleyen cevap 2 puan; saatleri doğru yazıp değer kullanmayan cevap 2 puan; yalnız bir saati doğru yazan cevap 1 puan."),
("Güneş yükseldikçe rüzgârın kuvvetlenmesini sıcaklık ve basınç farkından yararlanarak açıklayınız.",
"Güneş yükseldikçe yeryüzünün farklı bölgeleri farklı miktarda ısınır; ısınan yerlerde hava yükselir, alçak basınç oluşur. Bölgeler arasındaki basınç farkı büyüdüğü için rüzgâr kuvvetlenir.",2,
"Isınma farkını yazıp basınç farkıyla ilişkilendirmeyen cevap 1 puan."),
("Firmanın gelecek yıl hangi aylarda uçuş programı açacağına karar verirken kullanması gereken bilgi türünü nedeniyle yazınız.",
"İklim bilgisi, yani bölgenin uzun yıllık rüzgâr ve yağış ortalamaları; yarınki tahmin gelecek yılın ayları için bilgi vermez.",2,
"'İklim' yazıp nedenini belirtmeyen cevap 1 puan.")])

# O10
o(tip="siniflandirma",z="orta",kurgu="KG9",
k="Bir tarım sigortası şirketine gün içinde dört soru geliyor:\n1. Yarın sabah bağların üzerini örtmeli miyiz?\n2. Dolu sigortasının ücreti bu ilçede ne kadar olmalı?\n3. Dün öğleden sonra köyümüzde dolu yağdığını nasıl kanıtlarız?\n4. Bu ilçeye portakal bahçesi kurarsak don zararı görür mü?",
p=[("Soruları, hava olaylarıyla ilgili kısa süreli bilgiyle cevaplanacaklar ve iklim verisiyle cevaplanacaklar olarak ayırınız.",
"Kısa süreli hava bilgisi: 1 (hava tahmini) ve 3 (o günkü gözlem kaydı). İklim verisi: 2 ve 4 (uzun yılların dolu ve don kayıtları).",3,
"Dört sorudan üçünü doğru yerleştiren cevap 2 puan; ikisini doğru yerleştiren cevap 1 puan."),
("2. sorunun geçen yaz yaşanan tek bir dolu yağışına bakılarak cevaplanmasının doğuracağı yanlışı açıklayınız.",
"Tek olay ilçede dolunun ne sıklıkta görüldüğünü göstermez. Ücret, olağan dışı bir yıla göre gereğinden yüksek ya da düşük belirlenebilir; uzun yılların kayıtları gerekir.",2,
"'Yeterli değil' yazıp nasıl bir yanlış doğacağını belirtmeyen cevap 1 puan."),
("Çiftçilerin sorabileceği, iklim verisi gerektiren yeni bir soru yazınız.",
"Örnek: 'Bu ilçede ilkbaharın son donu genellikle hangi haftada görülür?'",2,
"Belirli bir güne ya da haftaya ait hava tahmini isteyen soruya puan verilmez; konusu uygun ama uzun süre anlamı taşımayan soru 1 puan.")])

# O11
CIZ["P41"]=basinc_harita([(-2.0,.5,"Y","X bölgesi"),(1.9,.5,"A","Z bölgesi"),(0,-1.0,"Y","W bölgesi")],gen=(4.8,3.0),yl=(-1.9,1.8))
o("cizim_yorumlama","zor",
"Akşam bülteninde sunucu, sabah saatlerine ait bir basınç haritası gösteriyor. Haritada üç basınç merkezi işaretlenmiştir.",
[("Z bölgesine doğru esen rüzgârlar hangi bölgelerden gelir? Gerekçesiyle yazınız.","Rüzgârlar X ve W bölgelerinden Z bölgesine doğru eser; çünkü X ve W yüksek, Z alçak basınç merkezidir ve rüzgâr yüksek basınçtan alçak basınca doğru eser.",2,
  "Bölgelerden yalnız birini gerekçesiyle veren ya da ikisini gerekçesiz veren cevap 1 puan."),
 ("Sunucu, Z bölgesinde bulutlanma ve yağış beklendiğini söylüyor. Bu tahminin nedenini alçak basınç merkezindeki hava hareketiyle açıklayınız.","Alçak basınç merkezinde hava yükselir. Yükselen nemli hava soğur, içindeki su buharı yoğuşarak bulut oluşturur ve yağış görülebilir.",3,
  "Havanın yükseldiğini ve soğuduğunu yazıp yoğuşmadan söz etmeyen cevap 2 puan; yalnız \"hava yükselir\" yazan cevap 1 puan."),
 ("Bu harita bir hava durumu bilgisi midir, yoksa iklim bilgisi midir? Açıklayınız.","Hava durumu bilgisidir; çünkü belirli bir günün belirli saatlerindeki basınç merkezlerini gösterir. Basınç merkezlerinin yeri günler içinde değişebilir.",2,
  "Doğru sınıflandırıp gerekçe yazmayan cevap 1 puan.")],"P41")
# O12
GEM["P42"]=("""One panel: a classroom experiment on a table, side view. Two identical shallow metal trays sit side by side touching each other: the left tray is filled with water, the right tray is filled with dark sand. A desk lamp with a bright bulb shines down mainly on both trays from above. A burning incense stick is held at table level exactly at the line where the two trays meet, and its grey smoke drifts horizontally clearly toward the SAND tray and then rises above the sand. No people's faces, no text, no numbers.""",["Su","Kum"])
o("model_benzetme","orta",
"Fen öğretmeni, kıyılarda gün içinde esen bir rüzgârı sınıfta modellemek için yan yana duran su ve kum tepsilerini bir lambayla 20 dakika ısıtıyor. Ardından iki tepsinin birleştiği yerde yanan bir tütsü tutuyor.",
[("Modeldeki su tepsisinin, kum tepsisinin ve lambanın gerçekte neyi temsil ettiğini yazınız.","Su tepsisi denizi, kum tepsisi karayı, lamba Güneş'i temsil eder.",2,
  "Üç öğeden ikisini doğru eşleştiren cevap 1 puan."),
 ("Tütsü dumanının kum tepsisine doğru gidip yükselmesinin nedenini açıklayınız. Model hangi rüzgârı göstermektedir?","Kum sudan daha çabuk ısınır; kum üzerindeki hava ısınıp yükselir ve orada alçak basınç oluşur. Daha serin olan su üzerindeki hava kum tarafına doğru akar. Model gündüz esen deniz meltemini gösterir.",3,
  "Kumun daha çabuk ısındığını yazıp basınç farkını açıklamayan cevap 2 puan; yalnız rüzgârın adını doğru veren cevap 1 puan."),
 ("Lamba kapatılıp tepsiler uzun süre soğumaya bırakılırsa duman hareketinde beklenen değişikliği nedeniyle yazınız.","Kum sudan daha çabuk soğur; bir süre sonra su üzerindeki hava daha sıcak kalır. Bu durumda duman kum tarafından su tarafına doğru ilerler; bu, gece esen kara meltemini temsil eder.",2,
  "Yönün tersine döneceğini yazıp nedenini açıklamayan cevap 1 puan.")],"P42",kurgu="KG12",islev="Öğrenci tütsü dumanının izlediği yol bilgisini yalnız görselden alır.")
# O13
CIZ["P43"]=tablo(["Saat","Hava sıcaklığı (°C)","Bağıl nem (%)","Rüzgâr","Gözlem"],
    [["21.00","12","78","Hafif","Açık"],["00.00","9","88","Yok","Açık"],["03.00","7","96","Yok","Göl üstünde hafif pus"],["06.00","6","100","Yok","Yoğun sis"],["09.00","10","85","Hafif","Sis dağılıyor"],["12.00","15","62","Hafif","Açık"]],gen=(6,2.5))
o("veri_yorumlama","zor",
"Eğirdir Gölü kıyısındaki bir köyde yaşayan Kaan, sonbaharda bir gece boyunca evinin bahçesindeki küçük hava istasyonunun ölçümlerini ve kendi gözlemlerini bir tabloya kaydediyor.",
[("Sisin oluşmasına yol açan koşulları tablodaki iki veriyle açıklayınız.","Gece boyunca hava sıcaklığı 12 °C'den 6 °C'ye düşmüş, bağıl nem %100'e ulaşmıştır. Soğuyan havadaki su buharı yere yakın yerde yoğuşarak küçük su damlacıkları oluşturmuş ve sis meydana gelmiştir.",3,
  "Sıcaklık düşüşünü ve nem artışını yazıp yoğuşmadan söz etmeyen cevap 2 puan; verilerden yalnız birini kullanan cevap 1 puan."),
 ("Sabah 09.00'dan sonra sisin dağılmasının nedenini açıklayınız.","Güneş'in ısıtmasıyla hava sıcaklığı artmış ve bağıl nem azalmıştır. Isınan havada damlacıklar yeniden buharlaşmış, ayrıca hafif rüzgâr sisi dağıtmıştır.",2,
  "Isınmayı yazıp nem azalmasını ya da buharlaşmayı belirtmeyen cevap 1 puan."),
 ("Kaan, \"Bizim köyün iklimi sislidir.\" diyor. Bu yargıya varabilmesi için toplaması gereken veriyi belirtiniz.","Tek gecelik gözlem iklim hakkında yargı için yeterli değildir. Kaan'ın uzun yıllar boyunca (en az 30 yıl) sisli gün sayısını gösteren verilere, örneğin meteoroloji istasyonunun kayıtlarına bakması gerekir.",2,
  "Daha uzun süreli veri gerektiğini yazıp süre ya da veri kaynağı belirtmeyen cevap 1 puan.")],"P43",kurgu="KG17",islev="Öğrenci gece boyunca ölçülen değerler bilgisini yalnız görselden alır.")
# O14
o(tip="gorus_degerlendirme",z="orta",kurgu="KG18",
k="Kış turizmi üzerine çalışan iki öğrenci, bir kayak merkezinde üç gün boyunca tutulan kayıtları inceliyor:\n1. gün: sıcaklık −20 °C, nem çok düşük, kar kalınlığı artışı 1 cm\n2. gün: sıcaklık −3 °C, nem yüksek, kar kalınlığı artışı 25 cm\n3. gün: sıcaklık 4 °C, nem yüksek, yağmur yağdı\nBerk: \"Hava ne kadar soğuksa o kadar çok kar yağar.\"\nNil: \"Kar için havanın soğuk olması yetmez, yeterli su buharı da gerekir.\"",
p=[("Hangi öğrencinin görüşünün kayıtlarla desteklendiğini iki günü karşılaştırarak yazınız.",
"Nil'in görüşü desteklenir. 1. gün 2. günden çok daha soğuk olduğu hâlde nem düşük olduğu için yalnız 1 cm kar birikmiş, −3 °C'de nem yüksekken 25 cm birikmiştir.",3,
"Nil'i seçip yalnız bir günün verisini kullanan cevap 2 puan; veri kullanmayan cevap 1 puan."),
("3. gün nem yüksek olduğu hâlde kar yağmamasının nedenini açıklayınız.",
"Sıcaklık 0 °C'nin üstünde olduğu için yağış yere sıvı hâlde, yağmur olarak ulaşmıştır.",2,
"'Hava sıcaktı' yazıp yağışın sıvı hâlde düşmesine bağlamayan cevap 1 puan."),
("Bu üç günlük kayda dayanarak merkezin iklimiyle ilgili yargıya varılıp varılamayacağını gerekçesiyle belirtiniz.",
"Varılamaz; kayıtlar yalnız üç günün hava olaylarını gösterir. İklim için uzun yıllar boyunca tutulmuş kayıtların ortalaması gerekir.",2,
"'Varılamaz' yazıp süreye değinmeyen cevap 1 puan.")])

# O15 — deney/çözüm tasarlatan
o("deney_tasarimi","zor",
"Okul bahçesine bir hava istasyonu kuruldu. Fen kulübü, istasyonun ölçümlerini kullanarak \"Okulumuzun bulunduğu yerde hava olayları ile iklim arasındaki fark\" konulu bir proje yürütecek. Kulübün elinde istasyonun termometresi, yağış ölçeri, rüzgâr gülü ve ilçenin meteoroloji istasyonundan alınabilecek 30 yıllık kayıtlar var.",
[("Kulüp bir ay boyunca hangi ölçümleri, günde kaç kez ve nasıl kaydetmelidir? Bir veri toplama planı yazınız.","Her gün aynı saatlerde (örneğin 08.00, 14.00 ve 20.00'de) hava sıcaklığı, yağış miktarı ve rüzgâr yönü ölçülür. Ölçümler tarih ve saatle birlikte bir tabloya yazılır; gökyüzünün durumu (açık, bulutlu, sisli) da not edilir.",3,
  "Ölçülecek büyüklükleri ve düzenli ölçüm saatlerini yazıp kayıt biçimini belirtmeyen cevap 2 puan; yalnız ölçülecek büyüklükleri yazan cevap 1 puan."),
 ("Bir aylık ölçümler ile 30 yıllık kayıtların projede hangi amaçla ve nasıl karşılaştırılacağını açıklayınız.","Bir aylık ölçümler o ayın hava olaylarını gösterir. Bu ayın ortalama sıcaklığı ve toplam yağışı, 30 yıllık kayıtlardaki aynı ayın ortalamasıyla karşılaştırılır; böylece bu ayın havasının iklime göre daha sıcak, soğuk, yağışlı ya da kurak geçip geçmediği belirlenir.",3,
  "Karşılaştırmayı doğru kurup amacını (hava ile iklim farkını göstermek) yazmayan cevap 2 puan; yalnız \"karşılaştırılır\" diyen cevap 1 puan."),
 ("Projenin sonunda kulüp, kendi ölçümleriyle okulun bulunduğu yerin iklimini belirleyebilir mi? Açıklayınız.","Belirleyemez. Bir aylık ölçümler kısa süreli hava olaylarını gösterir; iklimi belirlemek için uzun yıllar (genellikle en az 30 yıl) boyunca toplanmış verilerin ortalamasına ihtiyaç vardır.",2,
  "Belirleyemeyeceğini yazıp gerekçede uzun yıllık veri gereğinden söz etmeyen cevap 1 puan.")],kurgu="KG11")
