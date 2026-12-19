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
"Akşam haberlerinde sunucu dört farklı cümle söylüyor.\n\n**Sunucunun cümlelerinden hangisi bir iklim bilgisidir?**",
["Antalya'da yazlar genellikle sıcak ve kurak geçer.","Yarın İstanbul'da öğleden sonra sağanak yağış bekleniyor.","Bu sabah Erzurum'da sıcaklık −18 °C'ye kadar düştü.","Hafta sonu Ege kıyılarında rüzgâr kuvvetli esecek."],
[None,"Yarın beklenen yağış kısa süreli bir hava olayıdır; tahmin bilgisidir.","Bir sabaha ait ölçüm, o anki hava durumunu anlatır.","Hafta sonuna ait rüzgâr bilgisi kısa süreli bir hava tahminidir."],
"İklim, geniş bir alanda uzun yıllar boyunca görülen hava olaylarının ortalamasıdır. \"Antalya'da yazlar genellikle sıcak ve kurak geçer.\" cümlesi uzun süreli ve genel bir durumu anlattığı için iklim bilgisidir. Diğer cümleler belirli bir güne, sabaha ya da hafta sonuna ait kısa süreli hava olaylarını anlatır.")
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
q("hata_bulma","bağlam","orta",
"Elif, fen defterine şu notu yazıyor: \"Dün Rize'de bütün gün yağmur yağdı. Bu da Rize'nin ikliminin yağışlı olduğunu gösterir.\" Öğretmeni notun sonucu doğru olsa da gerekçesinin hatalı olduğunu söylüyor.\n\n**Öğretmenin hatalı bulduğu nokta aşağıdakilerden hangisidir?**",
["Bir günlük yağışın bir yerin iklimini belirlemek için yeterli sayılması",
 "Rize'nin ikliminin yağışlı olarak nitelendirilmesi",
 "Yağmurun bir hava olayı olarak kabul edilmesi",
 "İklim hakkında yağışa bakılarak bilgi edinilmeye çalışılması"],
[None,"Öğretmen sonucun doğru olduğunu söylemiştir; Rize gerçekten her mevsim yağış alan bir iklime sahiptir.",
 "Yağmur gerçekten bir hava olayıdır; bu bilgi doğrudur.",
 "Yağış, iklimi belirleyen öğelerden biridir; yağışa bakmak doğru bir yaklaşımdır."],
"Yağmur yağması bir günlük, kısa süreli bir hava olayıdır. Bir yerin iklimi ise uzun yıllar boyunca toplanan verilerin ortalamasıyla belirlenir. Elif'in sonucu (Rize'nin yağışlı bir iklime sahip olması) doğrudur, ancak bunu tek bir güne dayandırması hatalıdır; kurak bir iklime sahip bir yerde de bir gün yağmur yağabilir.")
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
["Bölgede yıl boyunca bol yağış düşmesi ve suyun çatıda birikmeden akması gereği",
 "Bölgede yazların çok sıcak ve kurak geçmesi",
 "Bölgede yıl boyunca hiç yağış görülmemesi",
 "O gün fotoğraf çekilirken yağmur yağıyor olması"],
[None,"Sıcak ve kurak bölgelerde çatılar genellikle düz yapılır; 2 numaralı ev buna örnektir.",
 "Görselde 1 numaralı evin çevresi yemyeşildir ve çay bahçeleri vardır; bu bitki örtüsü bol yağışlı bir iklime işaret eder.",
 "Evler bir günün hava durumuna göre değil, bölgenin uzun yıllık iklimine göre inşa edilir."],
"1 numaralı ev, çay bahçeleri ve yoğun ormanlarla çevrili, bol yağış alan bir bölgededir. Dik çatı, yağmur ve kar sularının çatıda birikmeden hızla akmasını sağlar. Evlerin yapısı o günkü hava olayına göre değil, bölgenin uzun yıllar boyunca süren iklimine göre biçimlenir; D seçeneği bu farkı gözden kaçırır. 2 numaralı evin düz damı ve kalın duvarları ise sıcak ve kurak iklime uyumu gösterir.","P06")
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
["Kara ile deniz arasında sıcaklık ve basınç farkı oluşmayacağı için bu rüzgâr esmezdi.","Rüzgâr ters yönde, denizden karaya eserdi.","Rüzgâr aynı yönde ama daha kuvvetli eserdi.","Rüzgâr gündüz de karadan denize eserdi."],
[None,"Rüzgârın yönünü basınç farkı belirler; fark ortadan kalkarsa rüzgâr da ters dönmez, oluşmaz.",
 "Sıcaklık farkı ortadan kalkınca basınç farkı da kalkar; rüzgâr kuvvetlenmez.",
 "Gündüz de iki yüzey eşit ısınacağı için hiçbir yönde meltem oluşmaz."],
"Gece kara denizden hızlı soğur; kara üzerindeki soğuk hava yüksek basınç, deniz üzerindeki görece ılık hava alçak basınç oluşturur ve rüzgâr karadan denize eser. Bu rüzgârın nedeni kara ile denizin farklı hızlarda ısınıp soğumasıdır. İki yüzey eşit hızda ısınıp soğusaydı aralarında sıcaklık, dolayısıyla basınç farkı oluşmaz ve meltem esmezdi.","P10")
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
q("dallanmis_agac","görselli","zor",
"Bir öğretmen, iklim ve hava olaylarıyla ilgili bir dallanmış ağaç etkinliği hazırlıyor. Öğrenciler ilk ifadeden başlayıp ifadeyi doğru bulursa D, yanlış bulursa Y okunu izliyor.\n\n**Bütün ifadeleri doğru değerlendiren öğrenci hangi çıkışa ulaşır?**",
["2","1","3","4"],
[None,"Bir haftalık hava tahminini iklim bilgisi sanan öğrenci üçüncü kutuda D'yi seçer ve 1. çıkışa ulaşır.",
 "Hava olaylarının kısa sürede değişebildiğini bilmeyen öğrenci ikinci kutuda Y'yi seçer; sisi de bir iklim türü sanırsa 3. çıkışa ulaşır.",
 "İkinci kutuda Y'yi seçen ve sisin iklim türü olmadığını doğru bilen öğrenci 4. çıkışa ulaşır."],
"İlk ifade iklimin doğru tanımıdır (D). D oku \"Hava olayları dar bir alanda kısa sürede değişebilir.\" ifadesine gider; bu da doğrudur (D). Sonraki \"Bir haftalık hava tahmini, bir şehrin iklimini gösterir.\" ifadesi yanlıştır, çünkü bir haftalık veri iklimi göstermez; Y oku 2. çıkışa ulaşır. 1. çıkış en güçlü çeldiricidir ve hava tahmini ile iklimi karıştıran öğrencinin ulaştığı çıkıştır.","P15")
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
q("gorus_degerlendirme","bağlam","orta",
"Nisan ortasında Ankara'ya beklenmedik bir kar yağıyor. Pencereden karı izleyen iki öğrenci konuşuyor.\nEmre: \"Nisan'da kar yağdığına göre Ankara'nın iklimi değişti.\"\nZeynep: \"Bu kar bir hava olayı; Ankara'nın iklimini anlamak için uzun yılların Nisan ortalamalarına bakmak gerekir.\"\n\n**Öğrencilerin görüşleriyle ilgili hangisi doğrudur?**",
["Zeynep haklıdır; tek bir kar yağışı iklimin değiştiğini göstermez.","Emre haklıdır; Nisan'da kar yağması iklim değişikliğinin kanıtıdır.","İkisi de haklıdır; kar hem hava olayı hem iklimdir.","İkisi de haksızdır; kar yağışı ne hava olayıdır ne iklimle ilgilidir."],
[None,"Tek bir olaydan iklim hakkında genelleme yapılamaz; iklim uzun yıllık verilerle belirlenir.",
 "Kar yağışı bir hava olayıdır; iklim ise bu olayların uzun yıllık ortalamasıdır, ikisi aynı şey değildir.",
 "Kar yağışı bir hava olayıdır; Zeynep bunu doğru belirtmiştir."],
"Kar yağışı kısa süreli ve dar bir alanda görülen bir hava olayıdır. Bir yerin iklimi ise uzun yıllar boyunca toplanan verilerin ortalamasıyla belirlenir; tek bir Nisan karı bu ortalamayı belirlemez. Zeynep hava olayı ile iklim arasındaki farkı doğru ortaya koymuştur. Emre'nin görüşü, tek bir olaydan genel bir sonuca varan aşırı genellemedir.")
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
CIZ["P20"]=(_p20,(4.6,2.6))
q("model_benzetme","görselli","kolay",
"Kış günü kaloriferin yandığı bir odada, perdeleri hareket ettiren hava akımının yönü oklarla gösteriliyor. Kırmızı oklar ılık, mavi oklar serin havayı temsil ediyor.\n\n**Odadaki hava döngüsü doğadaki hangi olayın en iyi modelidir?**",
["Isınma farkından doğan basınç farkıyla rüzgârın oluşması","Su buharının yoğuşarak sis oluşturması","Bulut içinde dolunun oluşması","Kışın göllerin yüzeyinden donması"],
[None,"Modelde su buharı ya da yoğuşma gösterilmemiştir.","Dolu oluşumu için donma ve buz katmanlarının büyümesi gerekir; modelde yoktur.","Modelde donma olayı yoktur; yalnız hava hareketi gösterilmiştir."],
"Kalorifer üzerindeki hava ısınıp yükselir (1), tavan boyunca ilerler (2), soğuk pencerenin önünde soğuyup alçalır (3) ve zemin boyunca kalorifere geri döner (4). Isınan havanın yükseldiği, soğuyan havanın alçaldığı bu döngü, doğada sıcaklık farkının basınç farkı oluşturmasına ve havanın yüksek basınçtan alçak basınca hareket etmesine, yani rüzgâra karşılık gelir.","P20")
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
q("karsilastirma","uzun şıklı","kolay",
"Bir öğrenci, hava olayları ile iklimi karşılaştıran bir kavram tablosu hazırlıyor.\n\n**Öğrencinin tablosuna yazabileceği en doğru karşılaştırma aşağıdakilerden hangisidir?**",
["Hava olayları dar alanda ve kısa sürede görülür; iklim geniş alanda uzun yılların ortalamasıdır.",
 "Hava olayları geniş alanda uzun yıllar sürer; iklim dar alanda kısa sürede değişir.",
 "Hava olayları yalnız yağışı, iklim ise yalnız sıcaklığı kapsar.",
 "Hava olayları ile iklim aynı şeydir; yalnız farklı sözcüklerle ifade edilir."],
[None,"İki kavramın özellikleri yer değiştirmiştir.",
 "Hava olayları sıcaklık, nem, rüzgâr, yağış ve basıncı; iklim de bunların uzun yıllık ortalamalarını kapsar.",
 "İki kavram farklıdır; biri anlık durumu, öteki uzun yıllık ortalamayı anlatır."],
"Hava olayları belirli bir yerde kısa süre içinde gözlenen sıcaklık, nem, rüzgâr, yağış ve basınç durumlarıdır; saatler içinde değişebilir. İklim ise geniş bir alanda uzun yıllar boyunca görülen hava olaylarının ortalamasıdır. B seçeneği iki kavramın özelliklerini yer değiştirerek yazar.")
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
["Gece soğuyan yere yakın havadaki su buharı yoğuşup sis oluşturmuş, Güneş havayı ısıtınca damlacıklar buharlaşıp sis dağılmıştır.",
 "Sabah yağmur bulutları vadiye inmiş, öğleye doğru yağmur yağıp bulutlar boşalmıştır.",
 "Gece vadide kar yağmış, sabah güneşte eriyip görünmez olmuştur.",
 "Sis, havanın ısınmasıyla oluşan bir duman tabakasıdır; hava soğuyunca kaybolmuştur."],
[None,"Fotoğraflarda yağmur yağdığına dair bir ipucu yoktur; vadideki beyaz tabaka yere yakın sistir.",
 "Görsellerde kar yoktur; çimenlerdeki damlacıklar ve beyaz tabaka sis olayına işaret eder.",
 "Sis duman değil, yoğuşmuş su damlacıklarıdır; ısınmayla oluşmaz, soğumayla oluşur."],
"Gece yeryüzü ve yere yakın hava soğur; rüzgârsız havada su buharı yoğuşarak yere yakın küçük su damlacıkları oluşturur. Bu damlacıkların oluşturduğu tabaka sistir ve 07.00 fotoğrafındaki vadide görülmektedir. Güneş yükseldikçe hava ısınır, damlacıklar buharlaşır ve 11.00'de sis dağılmıştır. D seçeneği oluşum koşulunu ters kurmuştur.","P31")
# 44
q("surec_siralama","öncüllü","zor",
"Bir meteorolog, yaz aylarında görülen dolu yağışının oluşumunu anlatmak için aşağıdaki aşamaları karışık sırayla yazıyor.\n\n1. Buz tanesi güçlü hava akımıyla tekrar yukarı taşınır, üzerine yeni su damlaları donar.\n2. Bulut içindeki su damlası güçlü yükselici hava akımıyla soğuk katmanlara taşınıp donar.\n3. Yeterince ağırlaşan buz tanesi yere dolu olarak düşer.\n4. Donmuş tane aşağı inerken üzerine su damlaları yapışır.\n\n**Aşamaların doğru sırası aşağıdakilerden hangisidir?**",
["2, 4, 1, 3","2, 1, 4, 3","4, 2, 1, 3","2, 4, 3, 1"],
[None,"Tane önce aşağı inip su damlalarıyla kaplanır, sonra yeniden yukarı taşınıp bu su donar; 4, 1'den önce gelir.",
 "Su damlası önce donmalıdır; donmamış damlanın üzerine yapışma ile dolu tanesi oluşmaz.",
 "Tane yere düşmeden önce yukarı-aşağı hareketlerle büyür; düşme son aşamadır."],
"Dolu, güçlü dikey hava akımlarının olduğu bulutlarda oluşur. Önce su damlası yükselici akımla soğuk katmanlara taşınıp donar (2). Aşağı inerken üzerine su damlaları yapışır (4); yeniden yukarı taşındığında bu su donar ve tane katman katman büyür (1). Tane, akımın taşıyamayacağı kadar ağırlaşınca yere dolu olarak düşer (3).")
# 45
CIZ["P32"]=basinc_harita([(-2.0,.6,"Y","K bölgesi"),(1.9,.6,"A","L bölgesi")],gen=(4.6,2.4),yl=(-1.0,1.8))
q("varsayim","görselli","zor",
"Hafta sonu için hazırlanan basınç haritasında K bölgesinde yüksek, L bölgesinde alçak basınç merkezi gösterilmiştir. Meteorolog, ertesi gün K'deki basıncın daha da artacağını, L'deki basıncın ise daha da azalacağını öngörüyor.\n\n**Meteoroloğun öngörüsü gerçekleşirse K ile L arasında esen rüzgâr için hangisi beklenir?**",
["K'den L'ye doğru esmeye devam eder ve hızı artar.","L'den K'ye doğru esmeye başlar.","K'den L'ye doğru eser ama hızı azalır.","İki bölge arasında rüzgâr esmez."],
[None,"Basınç farkının yönü değişmemektedir; rüzgâr yine yüksek basınçtan alçak basınca, K'den L'ye eser.",
 "Basınç farkı büyüdükçe rüzgârın hızı azalmaz, artar.",
 "Basınç farkı ortadan kalkmamakta, tersine büyümektedir; rüzgâr eser."],
"Rüzgâr yüksek basınçtan alçak basınca doğru eser; bu yüzden şu anda K'den L'ye esmektedir. K'nin basıncı artar, L'ninki azalırsa iki bölge arasındaki basınç farkı büyür. Basınç farkı büyüdükçe rüzgârın hızı da artar; rüzgâr aynı yönde, daha kuvvetli eser.","P32")
# 46
q("onculu","öncüllü","kolay",
"Bir fen öğretmeni hava olaylarının özelliklerini tahtaya yazıyor.\n\nI. Kısa süre içinde değişebilir.\nII. Dar bir alanda görülebilir.\nIII. Uzun yıllık ortalamalar alınarak belirlenir.\n\n**Tahtadaki özelliklerden hangileri hava olaylarına aittir?**",
ONC,["II de hava olaylarına aittir; örneğin bir mahallede yağmur yağarken yanındakinde yağmayabilir.",
 None,
 "III iklime ait bir özelliktir; hava olayları anlık olarak gözlenir.",
 "I de hava olaylarına aittir; ayrıca III iklime aittir."],
"Hava olayları saatler içinde değişebilir (I) ve dar bir alanda görülebilir (II); örneğin şehrin bir semtinde sağanak yağarken başka bir semtinde güneş açık olabilir. Uzun yıllık ortalamalar alınarak belirlenen şey ise iklimdir (III).",sira=True,dogru="I ve II")
# 47
q("karar_tercih","bağlam","kolay",
"Bir tarım uzmanı, yeni kurulacak bir çay bahçesi için Türkiye'de uygun bir yer araştırıyor.\n\n**Uzmanın bu kararında esas alması gereken bilgi aşağıdakilerden hangisidir?**",
["Aday yerlerin uzun yıllık sıcaklık ve yağış ortalamaları","Aday yerlerin yarınki hava tahmini","Aday yerlerde geçen hafta ölçülen en yüksek sıcaklık","Aday yerlerde bugün yağmur yağıp yağmadığı"],
[None,"Yarınki hava tahmini yalnız bir günün hava olaylarını gösterir.","Bir haftalık ölçüm o haftanın hava durumudur.","Bugünkü yağış kısa süreli bir hava olayıdır."],
"Çay bitkisi uzun yıllar yaşar ve yıl boyunca bol yağış ile ılık kışlar ister. Bu nedenle uzman, aday yerlerin kısa süreli hava durumuna değil, uzun yıllık sıcaklık ve yağış ortalamalarına, yani iklimine bakmalıdır.")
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
q("karsilastirma","bağlam","kolay",
"İki arkadaştan Sena, \"Bugün Erzurum'da hava −15 °C.\" derken Kerem, \"Erzurum'da kışlar uzun ve çok soğuk geçer.\" diyor.\n\n**İki arkadaşın cümlelerinin karşılaştırılmasıyla ilgili hangisi doğrudur?**",
["Sena hava durumundan, Kerem iklimden söz etmektedir.","Sena iklimden, Kerem hava durumundan söz etmektedir.","İkisi de iklimden söz etmektedir.","İkisi de hava durumundan söz etmektedir."],
[None,"Kavramlar ters eşleştirilmiştir; belirli bir güne ait ölçüm hava durumunu anlatır.",
 "Sena'nın cümlesi yalnız bugüne aittir; iklim bilgisi değildir.",
 "Kerem'in cümlesi uzun yıllar boyunca görülen genel bir durumu anlatır; iklim bilgisidir."],
"Sena belirli bir gündeki sıcaklığı söylemektedir; bu kısa süreli bir hava durumudur. Kerem ise Erzurum'da kışların genellikle nasıl geçtiğini, yani uzun yıllar boyunca tekrarlanan bir durumu anlatmaktadır; bu bir iklim bilgisidir.")

# ===================== OYSS =====================
def o(tip,z,k,p,g=None):
    d=dict(tip=tip,z=z,k=k,p=p)
    if g: d["g"]=g
    O.append(d)
# O1 — deney tasarlatan
GEM["P33"]=("""One panel: materials laid out on a white classroom table, seen from slightly above, all objects clearly separated. A clear plastic box with a transparent lid that has two round holes cut in it, a short white candle, a box of matches, a small bowl of ice cubes, two incense sticks, two small stick thermometers and a roll of tape. No people, no text, no numbers readable.""",["malzemeler"])
o("deney_tasarimi","orta",
"Fen kulübü, rüzgârın neden oluştuğunu bir modelle göstermek istiyor. Masada kapağında iki delik bulunan şeffaf bir kutu, mum, kibrit, bir kâse buz, tütsü, iki termometre ve bant var. Kulüp, kutunun içinde sıcak ve soğuk bölgeler oluşturup hava hareketini tütsü dumanıyla izleyecek.",
[("Mumu ve buz kâsesini kutunun neresine koymalıdır? Bu yerleştirmenin amacını yazınız.","Mum bir deliğin tam altına, buz kâsesi diğer deliğin altına konur. Böylece kutunun bir tarafında sıcak (alçak basınçlı), diğer tarafında soğuk (yüksek basınçlı) bir bölge oluşur.",2,
  "Yerleştirmeyi doğru yapıp sıcaklık ya da basınç farkı oluşturma amacını yazmayan cevap 1 puan."),
 ("Yanan tütsü hangi deliğin üstünde tutulmalıdır? Dumanın kutunun içinde izleyeceği yolu tarif ediniz.","Tütsü buzun bulunduğu deliğin üstünde tutulur. Duman bu delikten aşağı iner, kutunun tabanı boyunca mumun bulunduğu tarafa ilerler ve mumun üstündeki delikten yükselerek çıkar.",3,
  "Tütsünün yerini doğru verip dumanın yolunu yalnız kısmen (yalnız iniş ya da yalnız çıkış) tarif eden cevap 2 puan; yalnız tütsünün yerini doğru veren cevap 1 puan."),
 ("Modeldeki duman hareketi doğadaki rüzgârla nasıl ilişkilendirilir?","Rüzgâr, sıcaklık farkının oluşturduğu basınç farkı nedeniyle havanın yüksek basınçlı (soğuk) bölgeden alçak basınçlı (sıcak) bölgeye doğru hareket etmesidir; kutunun tabanındaki duman hareketi bu yatay hava akımını temsil eder.",2,
  "Havanın soğuk bölgeden sıcak bölgeye aktığını yazıp basınç farkından söz etmeyen cevap 1 puan.")],"P33")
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
[("2012 ve 2018 yıllarının diğer yıllardan farkı nedir?","2012 yılı ortalamanın belirgin biçimde altında (yaklaşık 12,4 °C), 2018 yılı ise belirgin biçimde üstünde (yaklaşık 15,6 °C) kalmıştır; bu iki yıl olağan dışı soğuk ve sıcak geçmiştir.",2,
  "Yıllardan yalnız birinin farkını doğru açıklayan cevap 1 puan."),
 ("Bir öğrenci 2018 verisine bakarak \"İlçenin iklimi sıcaklaştı.\" diyor. Grafiğin tamamına göre bu yorumu değerlendiriniz.","Yorum doğru değildir. 2018'den sonraki yıllarda sıcaklık yeniden ortalama çevresine dönmüştür; tek bir sıcak yıl iklimin değiştiğini göstermez. İklimin değiştiğini söylemek için uzun yıllar boyunca süren bir eğilim görülmelidir.",3,
  "Yorumun yanlış olduğunu belirtip yalnız \"tek yıl yetmez\" diyen ve grafikteki sonraki yıllara değinmeyen cevap 2 puan; yalnız \"yanlış\" diyen cevap 1 puan."),
 ("Bu ilçenin iklimini tanımlarken hangi değeri kullanmak daha doğru olur? Nedenini yazınız.","Yaklaşık 14,0 °C olan 30 yıllık ortalamayı kullanmak daha doğrudur; çünkü iklim uzun yıllar boyunca görülen hava koşullarının ortalamasıdır ve tek tek yıllardaki sapmalardan etkilenmez.",2,
  "30 yıllık ortalamayı seçip nedenini açıklamayan cevap 1 puan.")],"P35")
# O4
def _p36(ax):
    ax.add_patch(Rectangle((-4,-1),4,1,fc="#64b5f6",ec="none")); ax.add_patch(Rectangle((0,-1),4,1.15,fc="#a1887f",ec="none"))
    ax.text(-2,-.6,"Deniz",ha="center",fontsize=10,weight="bold",color="white"); ax.text(2,-.5,"Kara",ha="center",fontsize=10,weight="bold",color="white")
    ax.add_patch(Circle((3.4,2.5),.28,fc="#eeeeee",ec="#9e9e9e")); ax.add_patch(Circle((3.52,2.58),.24,fc="white",ec="none"))
    for x,t in ((-2,"Hava: 19 °C"),(2,"Hava: 11 °C")): ax.text(x,.9,t,ha="center",fontsize=10,bbox=dict(boxstyle="round",fc="white",ec="#555"))
    ax.text(-3.9,2.6,"Saat 03.00",fontsize=9.5,style="italic")
    ax.set_xlim(-4,4); ax.set_ylim(-1,3.0); ax.set_aspect("equal"); ax.axis("off")
CIZ["P36"]=(_p36,(5,2.6))
o("neden_sonuc","orta",
"Antalya kıyısındaki bir otelin bahçesinde gece saat 03.00'te deniz üzerindeki ve kara üzerindeki hava sıcaklıkları ölçülüyor. Gündüz ise kara, denizden daha sıcaktı.",
[("Bu saatte hangi bölgenin üzerinde alçak basınç oluşur? Gerekçesiyle yazınız.","Deniz üzerinde alçak basınç oluşur. Deniz üzerindeki hava daha sıcaktır; ısınan hava yükselir ve yerdeki basınç azalır.",2,
  "Bölgeyi doğru verip gerekçeyi yazmayan cevap 1 puan."),
 ("Yer yüzeyine yakın esen rüzgârın yönünü yazınız ve bu rüzgârın adını belirtiniz.","Rüzgâr karadan denize doğru eser; bu rüzgâra kara meltemi denir.",2,
  "Yönü doğru verip adını yazmayan ya da adını doğru verip yönü ters yazan cevap 1 puan."),
 ("Gündüz ile gece rüzgâr yönünün değişmesinin nedeni nedir?","Kara gündüz denizden çabuk ısınır, gece de çabuk soğur. Bu yüzden gündüz kara, gece deniz daha sıcak olur; alçak basınç bölgesi yer değiştirdiği için rüzgârın yönü de değişir.",3,
  "Kara ile denizin farklı ısınıp soğuduğunu yazıp basınç merkezinin yer değiştirdiğini belirtmeyen cevap 2 puan; yalnız \"sıcaklık değişir\" diyen cevap 1 puan.")],"P36")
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
 ("Kış sabahlarında aynı bahçede bazen çiy, bazen kırağı görülmesinin nedeni nedir?","Belirleyici olan yüzeyin sıcaklığıdır. Yüzey sıcaklığı 0 °C'nin üstündeyse su buharı sıvı damlalara dönüşür (çiy), 0 °C'nin altındaysa buz kristallerine dönüşür (kırağı).",2,
  "Sıcaklığın etkili olduğunu yazıp 0 °C sınırını belirtmeyen cevap 1 puan.")],"P38")
# O7
GEM["P39"]=("""Two panels side by side showing the same parked car windshield and the same garden hedge behind it, early morning, the same viewpoint. Panel 1 (a cold winter morning, clear sky): the windshield and the hedge leaves are covered with white, feathery ice crystals, a scraper lies on the bonnet, breath vapour visible from a person's mouth at the edge of the frame. Panel 2 (a mild autumn morning, clear sky): the windshield and hedge leaves are covered with many small round clear water droplets, some droplets running down the glass. Natural colours, realistic.""",["Kış sabahı","Sonbahar sabahı"])
o("gozlem_yorumlama","kolay",
"Bir apartman görevlisi, açık havada park edilmiş aynı arabanın camını iki farklı sabah fotoğraflıyor. İki gece de gökyüzü açık ve rüzgârsızdır.",
[("Fotoğraflarda arabanın camında görülen olayların adlarını yazınız.","1. fotoğrafta kırağı, 2. fotoğrafta çiy görülmektedir.",2,
  "Olaylardan yalnız birini doğru adlandıran cevap 1 puan."),
 ("Bu iki olay için havadaki su buharının nereden geldiğini ve neden camda toplandığını açıklayınız.","Su buharı çevredeki havada bulunur. Gece cam ve yapraklar ısı kaybederek havadan daha çok soğur; soğuk yüzeye değen su buharı yoğuşur ya da donar ve yüzeyde toplanır.",2,
  "Su buharının havadan geldiğini yazıp yüzeyin soğuk olmasıyla ilişkilendirmeyen cevap 1 puan."),
 ("Bu olaylar bir hava olayı mıdır, yoksa iklim özelliği midir? Gerekçesiyle yazınız.","Hava olayıdır; çünkü belirli bir sabah, dar bir alanda ve kısa süreli olarak görülürler. Bir yerin iklimi ise uzun yıllar boyunca görülen hava olaylarının ortalamasıyla belirlenir.",2,
  "Hava olayı olduğunu yazıp gerekçede süre ya da alan ölçütünü kullanmayan cevap 1 puan.")],"P39")
# O8 — deney tasarlatan
o("deney_tasarimi","zor",
"Ayaz adlı öğrenci, çiyin havadaki su buharının soğuk bir yüzeyde yoğuşmasıyla oluştuğunu sınıfta göstermek istiyor. Elinde iki özdeş metal bardak, buz, oda sıcaklığında su, bir termometre ve bir kâğıt havlu bulunuyor.",
[("Kuracağı düzeneği deney ve kontrol düzeneği olarak tarif ediniz.","Deney düzeneği: Birinci bardağa buzlu su konur. Kontrol düzeneği: İkinci bardağa aynı miktarda oda sıcaklığında su konur. Bardakların dışı önce kâğıt havluyla kurulanır ve ikisi aynı ortamda bekletilir.",3,
  "İki düzeneği doğru tarif edip bardakların dışının kurulanmasından ya da aynı ortamda bekletilmesinden söz etmeyen cevap 2 puan; yalnız buzlu su bardağını tarif eden cevap 1 puan."),
 ("Bu deneyde bağımsız, bağımlı ve kontrol edilen değişkenleri yazınız.","Bağımsız değişken: Bardağın yüzey sıcaklığı. Bağımlı değişken: Bardağın dış yüzeyinde su damlacıklarının oluşup oluşmaması. Kontrol edilen değişkenler: Bardakların cinsi ve büyüklüğü, su miktarı, ortam ve bekleme süresi.",3,
  "Değişkenlerden ikisini doğru yazan cevap 2 puan, birini doğru yazan cevap 1 puan."),
 ("Bir arkadaşı, buzlu bardağın dışındaki damlaların bardağın içinden sızdığını söylüyor. Bu iddianın yanlış olduğunu deneyden yararlanarak nasıl gösterebilir?","İçine boya katılmış buzlu su kullanılabilir; dıştaki damlalar renksiz olursa içeriden sızmadığı anlaşılır. Ayrıca kontrol bardağında da su olduğu hâlde dışında damla oluşmaması, damlaların bardağın soğukluğundan kaynaklandığını gösterir.",2,
  "Geçerli tek bir yol (boyalı su ya da kontrol bardağıyla karşılaştırma) öneren ama sonucun nasıl yorumlanacağını yazmayan cevap 1 puan.")])
# O9
CIZ["P40"]=kartlar([("Cmt","Güneşli",24,13),("Paz","Gök gürültülü sağanak",17,11),("Pzt","Parçalı bulutlu",21,12),("Sal","Güneşli",25,14)],gen=(5,1.9))
o("gunluk_yasam","kolay",
"Bir okulun gezi komitesi, Mayıs ayında Kapadokya'ya yapılacak iki günlük gezi için hazırlık yapıyor. Komite bir hava tahmini uygulamasından dört günlük tahmini alıyor; ayrıca bölgenin iklimi hakkında bir ders kitabından bilgi topluyor.",
[("Gezi hafta sonu yapılacaksa tahmine göre hangi gün için ek önlem alınmalıdır? Hangi önlemi önerirsiniz?","Pazar günü gök gürültülü sağanak beklendiği için ek önlem alınmalıdır. Öğrencilerin yağmurluk ya da şemsiye getirmesi ve açık hava etkinliklerinin o gün kapalı mekâna alınması önerilebilir.",2,
  "Günü doğru belirleyip önlem önermeyen cevap 1 puan."),
 ("Komitenin ders kitabından topladığı bilgi ile uygulamadan aldığı bilgi arasındaki fark nedir?","Ders kitabındaki bilgi bölgenin iklimini, yani uzun yıllar boyunca görülen hava koşullarının ortalamasını anlatır. Uygulamadaki tahmin ise yalnız birkaç günlük hava durumunu gösterir.",2,
  "Bir bilginin iklimle, diğerinin hava durumuyla ilgili olduğunu yazıp farkı açıklamayan cevap 1 puan."),
 ("Gezi altı ay sonraya ertelenseydi komite hangi bilgi kaynağına güvenerek hazırlık yapmalıydı? Nedenini yazınız.","İklim bilgisine güvenmeliydi. Hava tahmini yalnız yakın günler için yapılabilir; altı ay sonrası için bölgenin o mevsimdeki iklim özellikleri (sıcaklık ve yağış ortalamaları) yol gösterir.",3,
  "İklim bilgisini seçip nedenini yalnız \"uzun süreli\" diye açıklayan cevap 2 puan; yalnız kaynağı doğru seçen cevap 1 puan.")],"P40")
# O10
o("siniflandirma","orta",
"Meteoroloji Genel Müdürlüğünde çalışan bir meteorolog ile üniversitede çalışan bir iklim bilimci, okula gelerek mesleklerini tanıtıyor. Öğrencilere aşağıdaki görevler veriliyor:\n\nI. Yarın öğleden sonra kuvvetli rüzgâr için uyarı yayımlamak\nII. Son 60 yılda Türkiye'deki ortalama yağışın nasıl değiştiğini incelemek\nIII. Bu akşamki sağanak yağışın saatini tahmin etmek\nIV. Ağaç halkalarından geçmiş yüzyıllardaki kuraklık dönemlerini belirlemek",
[("Görevleri meteorolog ve iklim bilimciye göre ayırınız.","Meteorolog: I ve III. İklim bilimci: II ve IV.",2,
  "Görevlerden üçünü doğru eşleştiren cevap 1 puan."),
 ("Ayırma yaparken kullandığınız ölçütü açıklayınız.","Meteorolog kısa süreli hava olaylarını inceler ve birkaç günlük tahmin yapar. İklim bilimci ise uzun yıllara ait verileri inceleyerek bir bölgenin iklimini ve iklimdeki değişimleri araştırır.",2,
  "Ölçüt olarak yalnız \"süre\" yazıp hangi mesleğin hangi süreyle çalıştığını açıklamayan cevap 1 puan."),
 ("İki meslek grubunun da kullandığı ortak bir veri kaynağı yazınız ve bu verinin her meslekte nasıl farklı kullanıldığını açıklayınız.","Meteoroloji istasyonlarının sıcaklık ve yağış ölçümleri iki meslekte de kullanılır. Meteorolog güncel ölçümleri yakın günlerin tahmininde; iklim bilimci aynı ölçümlerin uzun yıllar boyunca biriken kayıtlarını ortalamaları ve değişimleri bulmak için kullanır.",3,
  "Ortak kaynağı doğru yazıp kullanım farkını yalnız bir meslek için açıklayan cevap 2 puan; yalnız ortak kaynağı yazan cevap 1 puan.")])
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
[("Modeldeki su tepsisi, kum tepsisi ve lamba gerçekte neyi temsil eder?","Su tepsisi denizi, kum tepsisi karayı, lamba Güneş'i temsil eder.",2,
  "Üç öğeden ikisini doğru eşleştiren cevap 1 puan."),
 ("Tütsü dumanının kum tepsisine doğru gidip yükselmesinin nedenini açıklayınız. Model hangi rüzgârı göstermektedir?","Kum sudan daha çabuk ısınır; kum üzerindeki hava ısınıp yükselir ve orada alçak basınç oluşur. Daha serin olan su üzerindeki hava kum tarafına doğru akar. Model gündüz esen deniz meltemini gösterir.",3,
  "Kumun daha çabuk ısındığını yazıp basınç farkını açıklamayan cevap 2 puan; yalnız rüzgârın adını doğru veren cevap 1 puan."),
 ("Lamba kapatılıp tepsiler uzun süre soğumaya bırakılırsa duman hareketinde nasıl bir değişiklik beklenir?","Kum sudan daha çabuk soğur; bir süre sonra su üzerindeki hava daha sıcak kalır. Bu durumda duman kum tarafından su tarafına doğru ilerler; bu, gece esen kara meltemini temsil eder.",2,
  "Yönün tersine döneceğini yazıp nedenini açıklamayan cevap 1 puan.")],"P42")
# O13
CIZ["P43"]=tablo(["Saat","Hava sıcaklığı (°C)","Bağıl nem (%)","Rüzgâr","Gözlem"],
    [["21.00","12","78","Hafif","Açık"],["00.00","9","88","Yok","Açık"],["03.00","7","96","Yok","Göl üstünde hafif pus"],["06.00","6","100","Yok","Yoğun sis"],["09.00","10","85","Hafif","Sis dağılıyor"],["12.00","15","62","Hafif","Açık"]],gen=(6,2.5))
o("veri_yorumlama","zor",
"Eğirdir Gölü kıyısındaki bir köyde yaşayan Kaan, sonbaharda bir gece boyunca evinin bahçesindeki küçük hava istasyonunun ölçümlerini ve kendi gözlemlerini bir tabloya kaydediyor.",
[("Sisin oluşmasına yol açan koşulları tablodaki iki veriyle açıklayınız.","Gece boyunca hava sıcaklığı 12 °C'den 6 °C'ye düşmüş, bağıl nem %100'e ulaşmıştır. Soğuyan havadaki su buharı yere yakın yerde yoğuşarak küçük su damlacıkları oluşturmuş ve sis meydana gelmiştir.",3,
  "Sıcaklık düşüşünü ve nem artışını yazıp yoğuşmadan söz etmeyen cevap 2 puan; verilerden yalnız birini kullanan cevap 1 puan."),
 ("Sabah 09.00'dan sonra sisin dağılmasının nedeni nedir?","Güneş'in ısıtmasıyla hava sıcaklığı artmış ve bağıl nem azalmıştır. Isınan havada damlacıklar yeniden buharlaşmış, ayrıca hafif rüzgâr sisi dağıtmıştır.",2,
  "Isınmayı yazıp nem azalmasını ya da buharlaşmayı belirtmeyen cevap 1 puan."),
 ("Kaan, \"Bizim köyün iklimi sislidir.\" diyor. Bu yargıya varabilmesi için nasıl bir veri toplaması gerekir?","Tek gecelik gözlem iklim hakkında yargı için yeterli değildir. Kaan'ın uzun yıllar boyunca (en az 30 yıl) sisli gün sayısını gösteren verilere, örneğin meteoroloji istasyonunun kayıtlarına bakması gerekir.",2,
  "Daha uzun süreli veri gerektiğini yazıp süre ya da veri kaynağı belirtmeyen cevap 1 puan.")],"P43")
# O14
o("gorus_degerlendirme","orta",
"Ocak ayında Ankara'da hava sıcaklığı bir hafta boyunca 15 °C'nin üzerinde seyrediyor. Sınıfta iki öğrenci bu durumu tartışıyor.\n\nBerk: \"Bu hafta bu kadar ılık geçtiğine göre Ankara'nın iklimi değişmiş. Artık Ankara'da kış soğuk geçmiyor.\"\nNil: \"Bir haftalık ılık hava iklimin değiştiğini göstermez. Ama bu tür ılık haftalar uzun yıllar boyunca giderek sıklaşırsa bu durum iklimde bir değişime işaret edebilir.\"",
[("Hangi öğrencinin görüşü bilimsel olarak daha doğrudur? Gerekçesiyle yazınız.","Nil'in görüşü daha doğrudur. Bir haftalık sıcaklık bir hava olayıdır; iklim uzun yıllar boyunca görülen hava olaylarının ortalamasıyla belirlenir.",2,
  "Nil'i seçip gerekçe yazmayan cevap 1 puan."),
 ("Berk'in görüşündeki hatayı \"süre\" kavramını kullanarak açıklayınız.","Berk, kısa süreli (bir haftalık) bir hava olayından uzun süreli bir sonuç (iklimin değiştiği) çıkarmıştır. İklim hakkında yargıya varmak için birkaç günlük değil, en az 30 yıllık verilere bakılmalıdır.",2,
  "Kısa süreyi hatanın kaynağı olarak gösterip iklim için gereken süreyi belirtmeyen cevap 1 puan."),
 ("Nil'in görüşünü sınamak için hangi verileri toplamak ve nasıl karşılaştırmak gerekir?","Ankara'nın uzun yıllara ait Ocak ayı günlük sıcaklık kayıtları toplanır. Örneğin 1961-1990 ile 1991-2020 dönemlerinde 15 °C'yi aşan Ocak günlerinin sayısı karşılaştırılır; sayı belirgin biçimde artmışsa iklimde değişime işaret eder.",3,
  "Uzun yıllık kayıtları önerip iki dönemin nasıl karşılaştırılacağını yazmayan cevap 2 puan; yalnız \"daha çok veri\" yazan cevap 1 puan.")])
# O15 — deney/çözüm tasarlatan
o("deney_tasarimi","zor",
"Okul bahçesine bir hava istasyonu kuruldu. Fen kulübü, istasyonun ölçümlerini kullanarak \"Okulumuzun bulunduğu yerde hava olayları ile iklim arasındaki fark\" konulu bir proje yürütecek. Kulübün elinde istasyonun termometresi, yağış ölçeri, rüzgâr gülü ve ilçenin meteoroloji istasyonundan alınabilecek 30 yıllık kayıtlar var.",
[("Kulüp bir ay boyunca hangi ölçümleri, günde kaç kez ve nasıl kaydetmelidir? Bir veri toplama planı yazınız.","Her gün aynı saatlerde (örneğin 08.00, 14.00 ve 20.00'de) hava sıcaklığı, yağış miktarı ve rüzgâr yönü ölçülür. Ölçümler tarih ve saatle birlikte bir tabloya yazılır; gökyüzünün durumu (açık, bulutlu, sisli) da not edilir.",3,
  "Ölçülecek büyüklükleri ve düzenli ölçüm saatlerini yazıp kayıt biçimini belirtmeyen cevap 2 puan; yalnız ölçülecek büyüklükleri yazan cevap 1 puan."),
 ("Bir aylık ölçümler ile 30 yıllık kayıtlar projede hangi amaçla ve nasıl karşılaştırılmalıdır?","Bir aylık ölçümler o ayın hava olaylarını gösterir. Bu ayın ortalama sıcaklığı ve toplam yağışı, 30 yıllık kayıtlardaki aynı ayın ortalamasıyla karşılaştırılır; böylece bu ayın havasının iklime göre daha sıcak, soğuk, yağışlı ya da kurak geçip geçmediği belirlenir.",3,
  "Karşılaştırmayı doğru kurup amacını (hava ile iklim farkını göstermek) yazmayan cevap 2 puan; yalnız \"karşılaştırılır\" diyen cevap 1 puan."),
 ("Projenin sonunda kulüp, kendi ölçümleriyle okulun bulunduğu yerin iklimini belirleyebilir mi? Açıklayınız.","Belirleyemez. Bir aylık ölçümler kısa süreli hava olaylarını gösterir; iklimi belirlemek için uzun yıllar (genellikle en az 30 yıl) boyunca toplanmış verilerin ortalamasına ihtiyaç vardır.",2,
  "Belirleyemeyeceğini yazıp gerekçede uzun yıllık veri gereğinden söz etmeyen cevap 1 puan.")])
