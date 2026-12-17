KOD="FB.5.1.2"; AD="Ay'ın özellikleri, dönme ve dolanma hareketleri"
import numpy as np
from matplotlib.patches import Circle, FancyArrowPatch, Rectangle, Wedge
ONC=["Yalnız I","I ve II","I ve III","II ve III"]; ONC2=["Yalnız II","I ve III","II ve III","I, II ve III"]
def bos(ax,x=(-1,1),y=(-1,1)): ax.set_xlim(*x); ax.set_ylim(*y); ax.set_aspect("equal"); ax.axis("off")
def ok(ax,a,b,c="k",cs="arc3,rad=0"): ax.add_patch(FancyArrowPatch(a,b,arrowstyle="-|>",mutation_scale=14,color=c,connectionstyle=cs,lw=1.6))
def ay(ax,x,y,r,leke=True,yuz=None):
    ax.add_patch(Circle((x,y),r,fc="#c9c9c9",ec="#555"))
    if leke:
        rng=np.random.RandomState(int(abs(x*100+y*10))+3)
        for _ in range(6):
            a,b=rng.uniform(-.55,.55,2); ax.add_patch(Circle((x+a*r,y+b*r),r*rng.uniform(.08,.18),fc="#a5a5a5",ec="#777",lw=.6))
    if yuz is not None:  # bayrak: Dünya'ya bakan yüz yönü (derece)
        t=np.radians(yuz); ax.plot([x+r*np.cos(t),x+1.6*r*np.cos(t)],[y+r*np.sin(t),y+1.6*r*np.sin(t)],c="r",lw=2)
def dunya(ax,x,y,r): ax.add_patch(Circle((x,y),r,fc="#4a90d9",ec="#1f4f7f")); ax.add_patch(Circle((x-.3*r,y+.2*r),.35*r,fc="#5cb85c",ec="none"))
def yorunge(konum,bayrak=True,etiket=True,ok_yon=1,baslik=""):
    def f(ax):
        bos(ax,(-1.5,1.5),(-1.4,1.4)); dunya(ax,0,0,.25)
        t=np.linspace(0,2*np.pi,200); ax.plot(np.cos(t),np.sin(t),"--",c="#888",lw=1)
        for i,(ad,a) in enumerate(konum):
            r=np.radians(a); ay(ax,np.cos(r),np.sin(r),.13,leke=False,yuz=(a+180) if bayrak else None)
            if etiket: ax.text(1.32*np.cos(r),1.32*np.sin(r),ad,ha="center",va="center",fontsize=12,weight="bold")
        ok(ax,(np.cos(.3),np.sin(.3)) if ok_yon>0 else (np.cos(.9),np.sin(.9)),(np.cos(.9),np.sin(.9)) if ok_yon>0 else (np.cos(.3),np.sin(.3)),cs=f"arc3,rad={.15*ok_yon}")
        ax.text(0,-.42,"Dünya",ha="center",fontsize=9)
        if baslik: ax.set_title(baslik,fontsize=10)
    return f
def tablo(baslik,satir,gen=(5.4,2.2),renk=None):
    def f(ax):
        ax.axis("off"); t=ax.table(cellText=satir,colLabels=baslik,loc="center",cellLoc="center")
        t.auto_set_font_size(False); t.set_fontsize(10); t.scale(1,1.6)
        for (i,j),c in t.get_celld().items():
            if i==0: c.set_facecolor("#dbe8f5"); c.set_text_props(weight="bold")
    return (f,gen)
def cubuk(ad,de,yl,renk="#4a90d9",ylim=None,yatay=None):
    def f(ax):
        ax.bar(ad,de,color=renk,ec="k"); ax.set_ylabel(yl); ax.spines[["top","right"]].set_visible(False)
        if ylim: ax.set_ylim(*ylim)
        if yatay is not None: ax.axhline(yatay,c="k",lw=.8)
        for i,v in enumerate(de): ax.text(i,v+(max(de)-min(0,min(de)))*.03 if v>=0 else v-(max(de)-min(de))*.08,str(v),ha="center",fontsize=9)
    return (f,(5,3))
def cizgi(x,ys,etik,xl,yl,stil=("-o","-s")):
    def f(ax):
        for y,e,s in zip(ys,etik,stil): ax.plot(x,y,s,label=e)
        ax.set_xlabel(xl); ax.set_ylabel(yl); ax.grid(alpha=.3); ax.legend(fontsize=8); ax.spines[["top","right"]].set_visible(False)
    return (f,(5.2,3))
def yuzey(ayak=True,krater=True,gok="black",bayrak=False):
    def f(ax):
        bos(ax,(0,10),(0,5)); ax.add_patch(Rectangle((0,0),10,5,fc=gok))
        ax.add_patch(Rectangle((0,0),10,1.6,fc="#9a9a9a"))
        if krater:
            for x,w in [(2,1.6),(6.5,2.4),(8.8,1)]: ax.add_patch(Wedge((x,1.6),w/2,180,360,fc="#777",ec="#555"))
        if ayak:
            for i in range(5): ax.add_patch(Rectangle((3.6+i*.55,1.1+(i%2)*.18),.35,.14,fc="#666"))
        if bayrak: ax.plot([5,5],[1.6,3.6],c="w",lw=2); ax.add_patch(Rectangle((5,3),1.1,.6,fc="#d33"))
        if gok=="black":
            rng=np.random.RandomState(1); ax.scatter(rng.uniform(0,10,40),rng.uniform(2,5,40),s=2,c="w")
            dunya(ax,8.3,4,.45)
    return (f,(5,2.5))
def gunes_dunya_ay(ay_aci=0,isik=True):
    def f(ax):
        bos(ax,(-3.2,1.6),(-1.2,1.2)); ax.add_patch(Circle((-2.8,0),.5,fc="#f5c518",ec="#d49b00")); ax.text(-2.8,-.75,"Güneş",ha="center",fontsize=9)
        dunya(ax,0,0,.25); r=np.radians(ay_aci); x,y=np.cos(r),np.sin(r)
        ax.add_patch(Circle((x,y),.13,fc="#222",ec="#555")); ax.add_patch(Wedge((x,y),.13,90,270,fc="#eee",ec="#555"))
        if isik:
            for yy in (-.6,0,.6): ok(ax,(-2.2,yy),(-1.2,yy),c="#e6a700")
        ax.text(x,y-.28,"Ay",ha="center",fontsize=9)
    return (f,(5,2.4))
def kure_terazi(d_kg,ay_kg):
    def f(ax):
        bos(ax,(0,10),(0,4))
        for x,ad,v,c in [(2.5,"Dünya'da",d_kg,"#4a90d9"),(7.5,"Ay'da",ay_kg,"#999")]:
            ax.add_patch(Rectangle((x-1.3,.3),2.6,.9,fc="#eee",ec="k")); ax.text(x,.75,f"{v} N",ha="center",va="center",fontsize=12,weight="bold")
            ax.add_patch(Rectangle((x-.6,1.2),1.2,1.2,fc="#c66",ec="k")); ax.text(x,2.9,ad,ha="center",fontsize=10)
    return (f,(5,2.2))
def ay_bayrak_dizi(n=4,yuzler=(270,270,270,270),aci=(0,90,180,270)):
    return yorunge([(str(i+1),a) for i,a in enumerate(aci)])
CIZ={
 "G01":yuzey(), "G02":tablo(["Özellik","Dünya","Ay"],[["Atmosfer","Var","Yok"],["Sıvı su","Var","Yok"],["Kendi ışığı","Yok","Yok"]]),
 "G03":cubuk(["Dünya","Ay"],[12742,3474],"Çap (km)"),
 "G04":cizgi([6,9,12,15,18,21,24],[[14,18,22,24,20,16,13],[-150,40,120,110,60,-100,-160]],["Dünya","Ay"],"Saat","Sıcaklık (°C)"),
 "G05":yorunge([("K",0),("L",90),("M",180),("N",270)]), "G06":gunes_dunya_ay(0),
 "G07":kure_terazi(600,100), "G08":yuzey(ayak=False,krater=True,bayrak=True),
 "G09":tablo(["Hareket","Süre"],[["Ay'ın kendi ekseni etrafında dönmesi","? gün"],["Ay'ın Dünya etrafında dolanması","yaklaşık 27,3 gün"]],gen=(5.6,1.6)),
 "G10":cubuk(["Dünya","Mars","Ay"],[1,2,1],"Doğal uydu sayısı",renk=["#4a90d9","#c1440e","#999"]),
 "G11":yorunge([("1",0),("2",90),("3",180),("4",270)],ok_yon=1,baslik="Kuzeyden bakış"),
 "G12":tablo(["Gözlem günü","Ay'da görülen büyük krater"],[["1. gün","Sağ üstte"],["8. gün","Sağ üstte"],["15. gün","Sağ üstte"],["22. gün","Sağ üstte"]]),
 "G13":cubuk(["Dünya","Ay"],[60,10],"Sıçrama yüksekliği (cm)",renk=["#4a90d9","#999"]),
 "G14":cizgi([0,7,14,21,28],[[0,90,180,270,360],[0,90,180,270,360]],["Dolanma (derece)","Dönme (derece)"],"Gün","Açı (derece)",stil=("-o","--s")),
 "G15":yuzey(ayak=True,krater=False,gok="black"),
 "G16":tablo(["Gök cismi","Işık kaynağı mı?"],[["Güneş","Evet"],["Ay","?"],["Ateş böceği","Evet"],["Ayna","Hayır"]]),
 "G17":cubuk(["Gündüz","Gece"],[120,-170],"Ay yüzeyi sıcaklığı (°C)",renk=["#e6a700","#335"],yatay=0),
 "G18":gunes_dunya_ay(60), "G19":yorunge([("P",45),("R",225)],bayrak=True),
 "G20":tablo(["Deney","Sonuç"],[["Vakum fanusunda çalan zil","Ses duyulmadı"],["Hava dolu fanusta çalan zil","Ses duyuldu"]],gen=(5.6,1.6)),
 "G21":cubuk(["Dünya","Ay"],[0,0],"Göktaşı çarpma izi (örnek bölge)",renk=["#4a90d9","#999"]),
 "G22":yorunge([("1",0),("2",120),("3",240)],bayrak=True,ok_yon=-1),
 "G23":tablo(["","Atmosfer","Sıvı su","Kendi ışığı"],[["X","Var","Var","Yok"],["Y","Yok","Yok","Yok"],["Z","Yok","Yok","Var"]]),
 "G24":cizgi([1,2,3,4,5],[[384,384,384,384,384]],["Dünya-Ay uzaklığı"],"Ölçüm","Uzaklık (bin km)",stil=("-o",)),
 "G25":yuzey(ayak=True,krater=True,gok="black",bayrak=True),
 "G26":cubuk(["Dünya","Ay"],[24,655],"Bir gündüz + gece süresi (saat)",renk=["#4a90d9","#999"]),
 "G27":gunes_dunya_ay(-15), "G28":kure_terazi(300,50),
 "G29":tablo(["Öğrenci","Ay'ın dönme süresi","Ay'ın dolanma süresi"],[["Ali","1 gün","27,3 gün"],["Banu","27,3 gün","27,3 gün"],["Can","27,3 gün","365 gün"],["Derya","365 gün","27,3 gün"]],gen=(5.8,2)),
 "G30":yorunge([("A",30),("B",150),("C",270)],bayrak=False),
 "G31":cubuk(["Dünya","Ay"],[24,655],"Kendi ekseni etrafında dönme süresi (saat)",renk=["#4a90d9","#999"]),
 "O1":yuzey(ayak=True,krater=True), "O2":cizgi([6,12,18,24],[[15,25,18,12],[-120,120,40,-170]],["Dünya","Ay"],"Saat","Sıcaklık (°C)"),
 "O3":yorunge([("1",0),("2",90),("3",180),("4",270)]), "O4":gunes_dunya_ay(90), "O5":kure_terazi(480,80),
 "O6":tablo(["Gözlem","Not"],[["1. gece","Ay'da tavşana benzeyen leke görüldü"],["7. gece","Aynı leke aynı yerde"],["14. gece","Aynı leke aynı yerde"]]),
 "O7":yuzey(ayak=False,krater=True,gok="black"), "O8":cubuk(["Dünya","Ay"],[3,1],"Gezgin aracın çektiği fotoğrafta görülen bulut sayısı",renk=["#4a90d9","#999"]),
 "O9":yorunge([("K",0),("L",180)],bayrak=True),
}
T=[]
def t(**k): T.append(k)
# --- A: Ay'ın yüzeyi ve atmosferi (mantık: gözlem-çıkarım) ---
t(tip="görselden çıkarım",kalip="görselli",z="kolay",g="G01",
  k="Ay'a giden astronotların yüzeyde bıraktığı ayak izleri, aradan uzun yıllar geçmesine rağmen hâlâ görseldeki gibi bozulmadan durmaktadır.\n\n**Ayak izlerinin bozulmadan kalmasının nedeni aşağıdakilerden hangisidir?**",
  s=["Ay'da atmosfer olmadığı için rüzgâr ve yağmur oluşmaması","Ay'ın kendi ekseni etrafında dönmemesi","Ay'ın Güneş'ten ışık alamaması","Ay yüzeyinin tamamen buzla kaplı olması"],
  cel=[None,"Ay kendi ekseni etrafında döner.","Ay, Güneş ışığını alır ve yansıtır.","Ay yüzeyi kayalık ve tozludur."],
  coz="Rüzgâr ve yağmur atmosferle oluşur. Ay'da atmosfer olmadığından izleri silecek bir etken yoktur.")
t(tip="karşılaştırma tablosu",kalip="görselli",z="kolay",g="G02",
  k="Elif, Dünya ve Ay'ın bazı özelliklerini karşılaştırarak tablodaki gibi kaydetti.\n\n**Elif'in tablosuna bakarak aşağıdakilerden hangisi söylenebilir?**",
  s=["Ay'da canlıların yaşaması için gereken hava ve sıvı su yoktur.","Ay, Dünya gibi kendi ışığını üretir.","Dünya'nın atmosferi yoktur.","Ay'da sıvı su bulunur."],
  cel=[None,"Tabloda ikisinin de kendi ışığı yok.","Tabloda Dünya'da atmosfer var.","Tabloda Ay'da sıvı su yok."],
  coz="Tabloya göre Ay'da atmosfer ve sıvı su yoktur; bunlar canlılar için gereklidir.")
t(tip="grafik okuma",kalip="grafikli",z="orta",g="G03",
  k="Grafikte Dünya ve Ay'ın çapları verilmiştir.\n\n**Grafiğe göre aşağıdaki yargılardan hangisi doğrudur?**",
  s=["Dünya'nın çapı, Ay'ın çapının yaklaşık 4 katıdır.","Ay'ın çapı, Dünya'nın çapından büyüktür.","Dünya ile Ay'ın çapları birbirine eşittir.","Ay'ın çapı, Dünya'nın çapının yaklaşık 2 katıdır."],
  cel=[None,"Grafik ters okunmuş.","Çubuklar farklı yükseklikte.","Oran ters ve yanlış kurulmuş."],
  coz="12 742 ÷ 3474 ≈ 3,7, yani yaklaşık 4 kattır.")
t(tip="grafik okuma",kalip="grafikli",z="orta",g="G04",
  k="Bir bilim insanı, Dünya ve Ay yüzeyinde aynı gün içinde ölçülen sıcaklıkları grafikteki gibi gösterdi.\n\n**Grafikteki verilere göre Ay'daki sıcaklık değişiminin çok büyük olmasının nedeni aşağıdakilerden hangisidir?**",
  s=["Ay'da ısıyı tutacak bir atmosfer bulunmaması","Ay'ın Güneş'e Dünya'dan çok daha yakın olması","Ay'ın kendi ışığını üretmesi","Ay yüzeyinin denizlerle kaplı olması"],
  cel=[None,"Ay ile Dünya Güneş'e yaklaşık aynı uzaklıktadır.","Ay ışık kaynağı değildir.","Ay'da sıvı su yoktur."],
  coz="Atmosfer, gündüz ısınmayı ve gece soğumayı yumuşatır. Ay'da atmosfer olmadığı için gündüz çok sıcak, gece çok soğuktur.")
t(tip="öncüllü yargı",kalip="öncüllü",z="kolay",sira=True,dogru="I ve III",
  k="Ay'ın yüzeyi ile ilgili şu bilgiler veriliyor:\n\nI. Yüzeyde çok sayıda krater bulunur.\nII. Yüzeyin büyük bölümü sıvı su ile kaplıdır.\nIII. Yüzey kayalık ve tozludur.\n\n**Verilen bilgilerden hangileri doğrudur?**",
  s=ONC,cel=["III de doğrudur.","II yanlıştır; Ay'da sıvı su yoktur.",None,"II yanlıştır."],
  coz="Ay'da kraterler vardır ve yüzey kayalık, tozludur. Ay'da sıvı su yoktur.")
t(tip="neden-sonuç",kalip="bağlam",z="orta",
  k="Göktaşları Dünya'ya yaklaştığında çoğu havayla sürtünerek yanar ve yere ulaşmadan yok olur. Ay'da ise yüzeye çarpan göktaşları büyük çukurlar oluşturur.\n\n**Ay yüzeyinde çok sayıda krater bulunmasının nedeni aşağıdakilerden hangisidir?**",
  s=["Göktaşlarını yakacak bir atmosferin olmaması","Ay'da rüzgârın çok şiddetli esmesi","Ay'ın Dünya etrafında dolanması","Ay yüzeyinde sıvı su bulunması"],
  cel=[None,"Ay'da rüzgâr yoktur.","Dolanma krater oluşumunun nedeni değildir.","Ay'da sıvı su yoktur."],
  coz="Atmosfer olmadığı için göktaşları yanmadan yüzeye çarpar ve krater oluşturur.")
t(tip="görselden çıkarım",kalip="görselli",z="kolay",g="G15",
  k="Görselde Ay yüzeyinde çekilmiş bir fotoğrafın çizimi verilmiştir. Fotoğraf gündüz çekilmesine rağmen gökyüzü siyah görünmektedir.\n\n**Bu durumun nedeni aşağıdakilerden hangisidir?**",
  s=["Ay'da ışığı dağıtacak bir atmosferin bulunmaması","Ay'a Güneş ışığının hiç ulaşmaması","Fotoğrafın Dünya'nın gölgesinde çekilmiş olması","Ay'ın kendi ışığının çok zayıf olması"],
  cel=[None,"Gündüz olduğu için yüzey aydınlıktır.","Dünya görselde aydınlık görünmektedir.","Ay ışık kaynağı değildir."],
  coz="Dünya'da gökyüzünün mavi görünmesi atmosferin ışığı dağıtmasından kaynaklanır. Ay'da atmosfer yoktur, gökyüzü siyah görünür.")
t(tip="deney-ilişkilendirme",kalip="görselli",z="zor",g="G20",
  k="Ece, sesin yayılmasıyla ilgili yaptığı deneyin sonuçlarını tablodaki gibi kaydetti. Vakum fanusunun içinde hava yoktur.\n\n**Ece, bu deneyin sonuçlarını kullanarak Ay ile ilgili aşağıdakilerden hangisini söyleyebilir?**",
  s=["Ay yüzeyindeki iki astronot, havasız ortamda birbirinin sesini doğrudan duyamaz.","Ay'da bir göktaşı çarptığında yüksek bir ses duyulur.","Ay'da ses, Dünya'dakinden daha hızlı yayılır.","Ay yüzeyinde rüzgâr sesi duyulur."],
  cel=[None,"Hava olmadığı için ses yayılmaz.","Havasız ortamda ses yayılmaz.","Ay'da rüzgâr yoktur."],
  coz="Deney, sesin havasız ortamda yayılmadığını gösteriyor. Ay'da atmosfer yoktur, ses havada yayılamaz; astronotlar telsizle konuşur.")
t(tip="kavram tanımlama",kalip="bağlam",z="kolay",
  k="Öğretmen, “Bir gezegenin etrafında dolanan gök cismine ne denir?” diye sordu. Selin, Dünya'nın etrafında dolanan bu gök cismine örnek olarak Ay'ı gösterdi.\n\n**Öğretmenin sorusunun cevabı aşağıdakilerden hangisidir?**",
  s=["Uydu","Yıldız","Göktaşı","Gezegen"],cel=[None,"Yıldız kendi ışığını üretir; Ay öyle değildir.","Göktaşı bir gezegenin etrafında dolanmaz.","Ay bir gezegen değildir."],
  coz="Bir gezegenin etrafında dolanan gök cismine uydu denir. Ay, Dünya'nın tek doğal uydusudur.")
t(tip="grafik okuma",kalip="grafikli",z="orta",g="G13",
  k="Bir bilim dergisinde, aynı astronotun aynı güçle zıpladığında Dünya'da ve Ay'da ulaşabileceği yükseklikler grafikteki gibi verilmiştir.\n\n**Grafikteki farkın nedeni aşağıdakilerden hangisidir?**",
  s=["Ay'ın kütle çekiminin Dünya'nınkinden az olması","Ay'da havanın Dünya'dakinden yoğun olması","Ay'ın Güneş'e daha yakın olması","Astronotun Ay'da daha güçlü olması"],
  cel=[None,"Ay'da hava yoktur.","Uzaklık yaklaşık aynıdır.","Aynı güçle zıpladığı belirtilmiştir."],
  coz="Ay'ın kütle çekimi Dünya'nınkinin yaklaşık altıda biridir. Bu yüzden astronot Ay'da daha yükseğe sıçrar.")
t(tip="sayısal çıkarım",kalip="görselli",z="zor",g="G07",
  k="Bir kutunun ağırlığı Dünya'da ve Ay'da ölçülüp görseldeki gibi kaydedilmiştir.\n\n**Buna göre Dünya'da 1200 N gelen bir uzay aracının Ay'daki ağırlığı yaklaşık kaç N olur?**",
  s=["200","100","600","1200"],cel=[None,"Oran 6 değil 12 alınmış.","Oran 2 alınmış.","Ağırlığın değişmediği sanılmış."],
  coz="600 N olan kutu Ay'da 100 N geliyor; ağırlık Ay'da altıda bire iner. 1200 ÷ 6 = 200 N.")
t(tip="ışık kaynağı",kalip="görselli",z="kolay",g="G06",
  k="Görselde Güneş, Dünya ve Ay'ın konumları gösterilmiştir. Ay'ın yalnızca Güneş'e bakan yarısı aydınlıktır.\n\n**Bu durum Ay ile ilgili hangi bilgiyi destekler?**",
  s=["Ay, Güneş'ten aldığı ışığı yansıtır.","Ay, kendi ışığını üretir.","Ay'ın atmosferi ışığı tutar.","Ay, Dünya'dan daha büyüktür."],
  cel=[None,"Kendi ışığı olsaydı her yanı aydınlık olurdu.","Ay'da atmosfer yoktur.","Görsel büyüklükle ilgili değildir."],
  coz="Yalnızca Güneş'e bakan yarı aydınlık olduğuna göre Ay ışığını Güneş'ten alır ve yansıtır.")
t(tip="sınıflandırma",kalip="görselli",z="orta",g="G16",
  k="Mert, bazı varlıkları ışık kaynağı olup olmamalarına göre tablodaki gibi sınıflandırdı ancak Ay'ın karşısını boş bıraktı.\n\n**Mert'in Ay'ın karşısına yazması gereken cevap ve gerekçesi aşağıdakilerden hangisidir?**",
  s=["Hayır; çünkü Güneş'ten aldığı ışığı yansıtır.","Evet; çünkü geceleri parlak görünür.","Evet; çünkü Güneş gibi bir yıldızdır.","Hayır; çünkü hiç ışık yansıtmaz."],
  cel=[None,"Parlak görünmek ışık kaynağı olmak değildir.","Ay yıldız değil, uydudur.","Ay ışık yansıtır; bu yüzden görünür."],
  coz="Ay kendi ışığını üretmez, Güneş ışığını yansıtır. Bu yüzden ışık kaynağı değildir; aynanın durumuna benzer.")
t(tip="grafik okuma",kalip="grafikli",z="kolay",g="G17",
  k="Grafikte Ay yüzeyinin aynı bölgesinde gündüz ve gece ölçülen sıcaklıklar verilmiştir.\n\n**Bu bölgede gündüz ile gece arasındaki sıcaklık farkı kaç °C'dir?**",
  s=["290","50","120","170"],cel=[None,"Sayılar çıkarılmış: 170 − 120.","Yalnız gündüz değeri alınmış.","Yalnız gece değeri alınmış."],
  coz="Fark: 120 − (−170) = 290 °C.")
t(tip="tablo kodlama",kalip="görselli",z="zor",g="G23",
  k="Tabloda X, Y ve Z gök cisimlerinin bazı özellikleri verilmiştir. Bu gök cisimleri Güneş, Dünya ve Ay'dır.\n\n**X, Y ve Z aşağıdakilerin hangisinde doğru eşleştirilmiştir?**",
  s=["X: Dünya, Y: Ay, Z: Güneş","X: Ay, Y: Dünya, Z: Güneş","X: Güneş, Y: Ay, Z: Dünya","X: Dünya, Y: Güneş, Z: Ay"],
  cel=[None,"Atmosferi ve suyu olan Dünya'dır.","Kendi ışığı olan Güneş'tir.","Güneş kendi ışığını üretir; Y olamaz."],
  coz="Atmosferi ve suyu olan X Dünya, kendi ışığı olan Z Güneş, hiçbirine sahip olmayan Y Ay'dır.")
t(tip="öncüllü yargı",kalip="öncüllü",z="zor",sira=True,dogru="I, II ve III",
  k="Ay'da atmosfer bulunmaması ile ilgili şu sonuçlar yazılmıştır:\n\nI. Gece ile gündüz arasındaki sıcaklık farkı çok büyüktür.\nII. Gökyüzü gündüz de siyah görünür.\nIII. Yüzeydeki ayak izleri uzun süre bozulmaz.\n\n**Bu sonuçlardan hangileri atmosferin olmamasıyla açıklanabilir?**",
  s=ONC2,cel=["I ve III de açıklanır.","II de açıklanır.","I de açıklanır.",None],
  coz="Üçü de atmosfer olmamasının sonucudur: ısı tutulmaz, ışık dağılmaz, rüzgâr ve yağmur yoktur.")
t(tip="hata bulma",kalip="bağlam",z="kolay",
  k="Kerem, Ay ile ilgili bir sunum hazırladı. Sunumunda şu cümleler vardı:\n\n• Ay, Dünya'nın tek doğal uydusudur.\n• Ay'ın yüzeyinde çok sayıda krater vardır.\n• Ay'da gündüz gökyüzü maviye boyanır.\n• Ay, Güneş'ten aldığı ışığı yansıtır.\n\n**Öğretmen bu cümlelerden birinin yanlış olduğunu söyledi. Kerem hangi cümleyi düzeltmelidir?**",
  s=["Ay'da gündüz gökyüzü maviye boyanır.","Ay, Dünya'nın tek doğal uydusudur.","Ay'ın yüzeyinde çok sayıda krater vardır.","Ay, Güneş'ten aldığı ışığı yansıtır."],
  cel=[None,"Bu cümle doğrudur.","Bu cümle doğrudur.","Bu cümle doğrudur."],
  coz="Gökyüzünün mavi görünmesi atmosferle ilgilidir. Ay'da atmosfer olmadığı için gökyüzü siyahtır.")
t(tip="görselden çıkarım",kalip="görselli",z="orta",g="G08",
  k="Görselde Ay yüzeyine dikilmiş bir bayrak çizilmiştir. Astronotlar, bayrağın Dünya'daki gibi dalgalanmayacağını bildikleri için üst kenarına yatay bir çubuk taktılar.\n\n**Astronotların bu önlemi almasının nedeni aşağıdakilerden hangisidir?**",
  s=["Ay'da rüzgâr oluşturacak hava bulunmaması","Ay'ın kütle çekiminin hiç olmaması","Ay yüzeyinin çok sıcak olması","Ay'da sürekli gece yaşanması"],
  cel=[None,"Ay'ın kütle çekimi vardır; azdır.","Sıcaklık bayrağın dalgalanmasıyla ilgili değildir.","Ay'da gündüz de yaşanır."],
  coz="Bayrağın dalgalanması rüzgârla olur; rüzgâr havanın hareketidir. Ay'da hava olmadığı için bayrak sarkardı.")
t(tip="uzun şıklı yorum",kalip="uzun şıklı",z="zor",
  k="Bir uzay ajansı, Ay'da kısa süreli bir araştırma üssü kurmayı planlıyor.\n\n**Bu üssün tasarımında Ay'ın özelliklerine göre alınması gereken önlemlerin en doğru birlikte verildiği seçenek hangisidir?**",
  s=["Solunum için hava tankları taşınmalı, üs çok sıcak ve çok soğuğa dayanıklı yapılmalı, iletişim için telsiz kullanılmalıdır.","Su ihtiyacı Ay'daki göllerden karşılanmalı, üs yalnızca soğuğa karşı yalıtılmalıdır.","Üs açık havada kurulmalı, çünkü Ay'ın havası Dünya'nınkine benzer ve sıcaklık hep ılıktır.","Astronotlar dışarıda birbirine seslenerek iletişim kurmalı, üsse rüzgâr türbini yerleştirilmelidir."],
  cel=[None,"Ay'da göl yoktur; sıcaklık da çok yükselir.","Ay'da hava yoktur, sıcaklık farkı çok büyüktür.","Ses havasız ortamda yayılmaz, rüzgâr yoktur."],
  coz="Ay'da hava yok (hava tankı, telsiz), sıcaklık gündüz çok yüksek gece çok düşüktür (çift yönlü yalıtım).")
# --- B: dönme-dolanma ---
t(tip="süre ilişkisi",kalip="görselli",z="kolay",g="G09",
  k="Defne, Ay'ın hareketlerini tablodaki gibi kaydetti ancak dönme süresini yazmayı unuttu. Öğretmen, Ay'ın Dünya'dan bakıldığında hep aynı yüzünün göründüğünü hatırlattı.\n\n**Defne'nin tablodaki boşluğa yazması gereken süre aşağıdakilerden hangisidir?**",
  s=["Yaklaşık 27,3 gün","1 gün","Yaklaşık 365 gün","Yaklaşık 7 gün"],
  cel=[None,"Dünya'nın dönme süresiyle karıştırılmış.","Dünya'nın Güneş etrafındaki dolanma süresiyle karıştırılmış.","Bir evre aralığıyla karıştırılmış."],
  coz="Hep aynı yüzün görünmesi, dönme süresinin dolanma süresine eşit olmasındandır: yaklaşık 27,3 gün.")
t(tip="neden-sonuç",kalip="bağlam",z="orta",
  k="Dünya'daki gözlemciler, Ay'ı hangi gece gözlemlerse gözlemlesin Ay'ın üzerindeki lekelerin hep aynı düzende olduğunu görür.\n\n**Bu gözlemin nedeni aşağıdakilerden hangisidir?**",
  s=["Ay'ın kendi ekseni etrafında dönme süresi ile Dünya etrafında dolanma süresinin eşit olması","Ay'ın kendi ekseni etrafında hiç dönmemesi","Ay'ın Dünya'dan çok uzak olması","Ay'ın kendi ışığını üretmesi"],
  cel=[None,"Ay döner; dönmeseydi farklı yüzleri görülürdü.","Uzaklık bu durumu açıklamaz.","Ay ışık kaynağı değildir."],
  coz="Ay bir tur dolanırken kendi ekseni etrafında da bir tur döner, bu yüzden hep aynı yüzü Dünya'ya bakar.")
t(tip="model okuma",kalip="görselli",z="orta",g="G05",
  k="Görselde Ay'ın Dünya etrafında dolanırken bulunduğu dört konum gösterilmiştir. Ay üzerindeki kırmızı işaret, Ay'ın aynı noktasını göstermektedir.\n\n**Görseldeki modele göre aşağıdakilerden hangisi söylenebilir?**",
  s=["Ay'ın işaretli noktası her konumda Dünya'ya bakmaktadır.","Ay, Dünya etrafında dolanırken kendi ekseni etrafında dönmez.","Ay'ın işaretli noktası yalnızca K konumunda Dünya'ya bakar.","Ay, Dünya etrafında saat yönünde dolanır."],
  cel=[None,"İşaret döndüğü için Ay kendi etrafında döner.","İşaret her konumda Dünya'ya yöneliktir.","Ok saat yönünün tersini göstermektedir."],
  coz="İşaret her konumda Dünya'ya bakıyor. Bu, Ay'ın dolanırken aynı sürede kendi etrafında da döndüğünü gösterir.")
t(tip="yön belirleme",kalip="görselli",z="orta",g="G11",
  k="Görselde Dünya ve Ay kuzeyden bakılarak çizilmiştir. Ok, Ay'ın dolanma yönünü göstermektedir.\n\n**Ay'ın dolanma yönü ile ilgili aşağıdakilerden hangisi doğrudur?**",
  s=["Saat yönünün tersine, yani batıdan doğuya doğrudur.","Saat yönündedir, yani doğudan batıya doğrudur.","Bazen saat yönünde bazen tersinedir.","Ay dolanmaz, yalnızca Dünya döner."],
  cel=[None,"Ok saat yönünün tersini gösteriyor.","Ay'ın dolanma yönü değişmez.","Ay, Dünya etrafında dolanır."],
  coz="Kuzeyden bakıldığında Ay, Dünya etrafında saat yönünün tersine, yani batıdan doğuya dolanır.")
t(tip="gözlem kaydı yorumlama",kalip="görselli",z="kolay",g="G12",
  k="Sena, dört farklı gecede teleskopla Ay'ı gözlemledi ve büyük bir kraterin yerini tabloya kaydetti.\n\n**Sena'nın kayıtlarından ulaşılabilecek en doğru sonuç aşağıdakilerden hangisidir?**",
  s=["Ay'ın Dünya'ya hep aynı yüzü bakmaktadır.","Ay'ın kendi ekseni etrafında dönme süresi 1 gündür.","Kraterler Ay yüzeyinde yer değiştirmektedir.","Ay, Dünya etrafında dolanmamaktadır."],
  cel=[None,"Bu durumda farklı yüzler görülürdü.","Kraterler yer değiştirmez.","Ay dolanır; kayıtlar bunu göstermez."],
  coz="Kraterin her gece aynı yerde görülmesi, Ay'ın hep aynı yüzünü Dünya'ya gösterdiğini kanıtlar.")
t(tip="grafik okuma",kalip="grafikli",z="zor",g="G14",
  k="Grafikte Ay'ın 28 günlük sürede Dünya etrafında dolanırken taradığı açı ile kendi ekseni etrafında dönerken taradığı açı gösterilmiştir.\n\n**Grafikten çıkarılabilecek en doğru sonuç aşağıdakilerden hangisidir?**",
  s=["Ay'ın dönme ve dolanma hareketleri aynı sürede tamamlanır.","Ay, dolanmayı dönmeden iki kat hızlı tamamlar.","Ay'ın dönme hareketi 7 günde tamamlanır.","Ay'ın dolanma hareketi 1 günde tamamlanır."],
  cel=[None,"İki çizgi üst üstedir.","7. günde yalnız 90 derece dönmüştür.","1 günde 360 derece dolanmaz."],
  coz="İki çizgi aynı sürede 360 dereceye ulaşır; dönme ve dolanma süreleri eşittir.")
t(tip="varsayım (olsaydı)",kalip="bağlam",z="zor",
  k="Bir öğrenci şu soruyu sordu: “Ay, Dünya etrafında dolanırken kendi ekseni etrafında hiç dönmeseydi Dünya'dan nasıl görünürdü?”\n\n**Bu sorunun cevabı aşağıdakilerden hangisidir?**",
  s=["Bir dolanma süresince Ay'ın farklı yüzleri Dünya'dan görülebilirdi.","Ay'ın hep aynı yüzü görülmeye devam ederdi.","Ay Dünya'dan hiç görülmezdi.","Ay kendi ışığını üretmeye başlardı."],
  cel=[None,"Aynı yüzün görünmesi dönme ile dolanmanın eşitliğine bağlıdır.","Ay Güneş ışığını yansıttığı için görülmeye devam ederdi.","Dönme, ışık üretmeyi sağlamaz."],
  coz="Dönme olmasaydı Ay dolanırken Dünya'ya farklı yüzlerini çevirirdi.")
t(tip="model değerlendirme",kalip="görselli",z="zor",g="G22",
  k="Ozan, Ay'ın hareketlerini göstermek için görseldeki modeli çizdi. Ay üzerindeki kırmızı işaret aynı noktadır. Öğretmen, modelde bir yanlışlık olduğunu söyledi.\n\n**Ozan'ın modelindeki yanlışlık aşağıdakilerden hangisidir?**",
  s=["Dolanma yönünü gösteren ok saat yönünde çizilmiştir.","Ay'ın işaretli noktası her konumda Dünya'ya bakmaktadır.","Ay, Dünya'dan küçük çizilmiştir.","Ay'ın yörüngesi Dünya'nın çevresinde çizilmiştir."],
  cel=[None,"Bu doğrudur; hep aynı yüz Dünya'ya bakar.","Ay Dünya'dan küçüktür; doğrudur.","Ay Dünya etrafında dolanır; doğrudur."],
  coz="Kuzeyden bakıldığında Ay saat yönünün tersine dolanır. Ozan oku ters çizmiştir.")
t(tip="tablo değerlendirme",kalip="görselli",z="orta",g="G29",
  k="Dört öğrenci, Ay'ın dönme ve dolanma sürelerini tablodaki gibi yazdı.\n\n**Hangi öğrencinin yazdıkları doğrudur?**",
  s=["Banu","Ali","Can","Derya"],cel=[None,"Dönme süresi 1 gün değildir.","Dolanma süresi 365 gün değildir.","Dönme süresi 365 gün değildir."],
  coz="Ay'ın dönme ve dolanma süreleri eşittir ve yaklaşık 27,3 gündür.")
t(tip="öncüllü yargı",kalip="öncüllü",z="orta",sira=True,dogru="I ve II",
  k="Ay'ın hareketleri ile ilgili şu bilgiler veriliyor:\n\nI. Ay, kendi ekseni etrafında döner.\nII. Ay, Dünya etrafında dolanır.\nIII. Ay, Dünya'dan bağımsız olarak tek başına Güneş etrafında dolanır.\n\n**Bu bilgilerden hangileri doğrudur?**",
  s=ONC,cel=["II de doğrudur.",None,"III yanlıştır; Ay, Dünya ile birlikte hareket eder.","I doğru, III yanlıştır."],
  coz="Ay kendi ekseni etrafında döner ve Dünya etrafında dolanır. Güneş etrafındaki hareketini Dünya ile birlikte yapar.")
t(tip="model okuma",kalip="görselli",z="orta",g="G19",
  k="Görselde Ay'ın Dünya etrafındaki iki konumu (P ve R) gösterilmiştir. Kırmızı işaret Ay üzerindeki aynı noktadır.\n\n**Ay P konumundan R konumuna gelinceye kadar kendi ekseni etrafında yaklaşık ne kadar dönmüştür?**",
  s=["Yarım tur","Hiç dönmemiştir","Çeyrek tur","Bir tam tur"],cel=[None,"İşaret yön değiştirmiştir.","Ay yarım tur dolanmıştır; dönme de yarım turdur.","Bir tam tur için başladığı konuma dönmesi gerekir."],
  coz="P'den R'ye yarım tur dolanmıştır. Dönme ve dolanma eşit olduğundan kendi etrafında da yarım tur dönmüştür.")
t(tip="sayısal çıkarım",kalip="bağlam",z="zor",
  k="Ay, Dünya etrafında bir turunu yaklaşık 27 günde tamamlar.\n\n**Ay'ın kendi ekseni etrafında 3 tur dönmesi için yaklaşık kaç gün geçmesi gerekir?**",
  s=["81","27","9","3"],cel=[None,"Yalnız 1 tur süresi alınmış.","27 sayısı 3'e bölünmüş.","Tur sayısı gün sanılmış."],
  coz="Dönme süresi dolanma süresine eşittir, yaklaşık 27 gün. 3 tur için 3 × 27 = 81 gün.")
t(tip="grafik okuma",kalip="grafikli",z="orta",g="G31",
  k="Grafikte Dünya'nın ve Ay'ın kendi ekseni etrafında bir kez dönme süreleri saat olarak verilmiştir.\n\n**Grafiğe göre aşağıdakilerden hangisi söylenebilir?**",
  s=["Ay, kendi ekseni etrafındaki bir turunu Dünya'dan çok daha uzun sürede tamamlar.","Ay ile Dünya kendi eksenleri etrafında aynı sürede döner.","Dünya, kendi ekseni etrafındaki bir turunu Ay'dan daha uzun sürede tamamlar.","Ay, kendi ekseni etrafında dönmez."],
  cel=[None,"Çubuklar çok farklıdır.","Grafik ters okunmuş.","Ay'ın dönme süresi grafikte vardır."],
  coz="Dünya 24 saatte, Ay yaklaşık 655 saatte (27,3 gün) bir tur döner.")
t(tip="kavram tanımlama",kalip="bağlam",z="kolay",
  k="Öğretmen tahtaya şunu yazdı: “Bir gök cisminin başka bir gök cisminin etrafında belirli bir yolda hareket etmesi.”\n\n**Öğretmenin tarif ettiği hareket aşağıdakilerden hangisidir?**",
  s=["Dolanma","Dönme","Yansıma","Kırılma"],cel=[None,"Dönme, kendi ekseni etrafındaki harekettir.","Yansıma ışıkla ilgilidir.","Kırılma ışıkla ilgilidir."],
  coz="Başka bir gök cisminin etrafında hareket etmek dolanmadır; Ay Dünya etrafında dolanır.")
t(tip="etkinlik yorumlama",kalip="görselli",z="zor",g="G30",
  k="Sınıfta bir etkinlik yapıldı. Ortada duran Aras Dünya'yı, onun etrafında yürüyen Bora Ay'ı temsil etti. Bora, A, B ve C noktalarından geçerken yüzünü hep Aras'a dönük tuttu.\n\n**Bora bir turu tamamladığında aşağıdakilerden hangisi gerçekleşmiş olur?**",
  s=["Bora, kendi etrafında da bir tur dönmüş olur.","Bora, kendi etrafında hiç dönmemiş olur.","Bora, kendi etrafında iki tur dönmüş olur.","Aras, Bora'nın sırtını görmüş olur."],
  cel=[None,"Yüzü hep Aras'a dönük kaldıysa bir tur dönmüştür.","Dönme ile dolanma eşittir.","Yüzü hep Aras'a dönüktü."],
  coz="Yüzünü hep merkeze dönük tutan Bora, bir tur dolanırken kendi etrafında da bir tur döner. Ay'da da böyledir.")
t(tip="öncüllü yargı",kalip="öncüllü",z="zor",sira=True,dogru="II ve III",
  k="Ay'ın Dünya'ya hep aynı yüzünü göstermesi ile ilgili üç öğrenci şunları söyledi:\n\nI. Arda: Ay kendi etrafında dönmez.\nII. Burcu: Ay'ın dönme ve dolanma süreleri eşittir.\nIII. Cem: Ay'ın Dünya'dan görünmeyen yüzü de Güneş ışığı alır.\n\n**Hangi öğrencilerin söyledikleri doğrudur?**",
  s=ONC,cel=["Arda yanlıştır; Ay döner.","Arda yanlıştır.","Arda yanlıştır.",None],
  coz="Ay döner ve dönme süresi dolanma süresine eşittir. Görünmeyen yüz de dönme sırasında Güneş ışığı alır.")
t(tip="grafik okuma",kalip="grafikli",z="kolay",g="G26",
  k="Grafikte Dünya'da ve Ay'da bir noktada bir gündüz ve bir gecenin toplam süresi saat olarak verilmiştir.\n\n**Grafiğe göre aşağıdakilerden hangisi doğrudur?**",
  s=["Ay'da bir gündüz ve gece, Dünya'dakinden çok daha uzun sürer.","Dünya'da bir gündüz ve gece, Ay'dakinden daha uzun sürer.","İkisinde de gündüz ve gece aynı sürer.","Ay'da gece olmaz."],
  cel=[None,"Grafik ters okunmuş.","Çubuklar farklıdır.","Grafikte Ay için gündüz ve gece süresi verilmiştir."],
  coz="Dünya'da 24 saat, Ay'da yaklaşık 655 saattir.")
t(tip="uzun şıklı yorum",kalip="uzun şıklı",z="zor",
  k="Bir çizgi filmde, Ay'da yaşayan bir karakter her sabah uyanıp penceresinden Dünya'nın gökyüzünde yükselişini izliyor ve bir gün içinde Ay'ın gece tarafına geçtiğini söylüyor.\n\n**Bu sahnede bilimsel olarak düzeltilmesi gereken durumu en doğru açıklayan seçenek hangisidir?**",
  s=["Ay'da bir noktada gündüz ve gece yaklaşık ikişer hafta sürer; ayrıca Ay hep aynı yüzünü Dünya'ya gösterdiği için Dünya, Ay'ın gökyüzünde neredeyse aynı yerde durur.","Ay kendi ekseni etrafında hiç dönmediği için karakter hiç gece yaşamaz.","Ay'da gündüz ve gece Dünya'daki gibi 24 saat sürdüğü için sahnede bir yanlış yoktur.","Ay'da sabah olmaz, çünkü Ay Güneş ışığı almaz ve hep karanlıktır."],
  cel=[None,"Ay döner ve gece yaşanır.","Ay'ın dönme süresi yaklaşık 27,3 gündür.","Ay Güneş ışığı alır."],
  coz="Ay yaklaşık 27,3 günde döndüğü için gündüz ve gece uzun sürer. Ay hep aynı yüzü Dünya'ya gösterdiğinden Dünya Ay'ın gökyüzünde neredeyse sabit görünür.")
t(tip="sayısal çıkarım",kalip="görselli",z="orta",g="G24",
  k="Bir öğrenci, ders kitabındaki ölçümlere göre Dünya ile Ay arasındaki uzaklığı grafiğe aktardı.\n\n**Bir uzay aracı saatte 4000 km hızla Dünya'dan Ay'a düz bir yolda gitseydi yaklaşık kaç saatte varırdı?**",
  s=["96","48","384","4"],cel=[None,"Yarı yol hesaplanmış.","Uzaklık bin km cinsinden alınıp süre sanılmış.","Birimler karıştırılmış."],
  coz="Uzaklık yaklaşık 384 000 km. 384 000 ÷ 4000 = 96 saat.")
t(tip="neden-sonuç",kalip="görselli",z="zor",g="G18",
  k="Görselde Güneş, Dünya ve Ay'ın bir andaki konumları verilmiştir.\n\n**Görsele göre Ay'ın aydınlık ve karanlık yarılarının oluşmasının nedeni aşağıdakilerden hangisidir?**",
  s=["Güneş ışığının Ay'ın yalnızca Güneş'e bakan yarısına ulaşması","Ay'ın bir yarısının kendi ışığını üretmesi","Dünya'nın gölgesinin Ay'ın yarısını sürekli kaplaması","Ay'ın atmosferinin yarısında ışığı tutması"],
  cel=[None,"Ay ışık üretmez.","Dünya'nın gölgesi sürekli Ay'ın üzerinde değildir.","Ay'da atmosfer yoktur."],
  coz="Işık Güneş'ten gelir; Ay'ın Güneş'e bakan yarısı aydınlık, diğer yarısı karanlıktır.")
t(tip="görselden çıkarım",kalip="görselli",z="orta",g="G25",
  k="Görselde Ay yüzeyinde ayak izleri, kraterler, dikilmiş bir bayrak ve uzakta Dünya çizilmiştir.\n\n**Görseldeki hangi öge, Ay'ın yüzeyine göktaşlarının yanmadan çarptığının kanıtıdır?**",
  s=["Kraterler","Ayak izleri","Bayrak","Dünya"],cel=[None,"Ayak izleri astronotlara aittir.","Bayrak insanlar tarafından dikilmiştir.","Dünya'nın görünmesi göktaşıyla ilgili değildir."],
  coz="Kraterler, atmosferde yanmadan yüzeye çarpan göktaşlarının izleridir.")
t(tip="sınıflandırma",kalip="görselli",z="kolay",g="G10",
  k="Grafikte bazı gezegenlerin doğal uydu sayıları gösterilmiştir.\n\n**Grafikte Dünya'ya ait bilgiye göre aşağıdakilerden hangisi doğrudur?**",
  s=["Dünya'nın bir doğal uydusu vardır ve bu uydu Ay'dır.","Dünya'nın hiç doğal uydusu yoktur.","Ay'ın bir doğal uydusu vardır ve bu uydu Dünya'dır.","Dünya'nın üç doğal uydusu vardır."],
  cel=[None,"Grafikte 1 uydu görülüyor.","Dünya, Ay'ın uydusu değildir.","3 değer başka gezegene aittir."],
  coz="Dünya'nın tek doğal uydusu Ay'dır.")
t(tip="veri kaydetme",kalip="görselli",z="kolay",g="G28",
  k="Bir öğrenci, bir taşın ağırlığını Dünya'da ölçtü ve aynı taşın Ay'daki ağırlığını kaynaktan bularak görseldeki gibi kaydetti.\n\n**Öğrencinin kaydettiği verilerden yapılabilecek en doğru çıkarım aşağıdakilerden hangisidir?**",
  s=["Aynı cismin Ay'daki ağırlığı Dünya'dakinin yaklaşık altıda biridir.","Cisimler Ay'da Dünya'dakinden daha ağırdır.","Ay'da cisimlerin ağırlığı yoktur.","Ay'da ağırlık Dünya'dakinin yarısıdır."],
  cel=[None,"Değerler ters okunmuş.","Ay'da ağırlık 50 N'dir, sıfır değildir.","300'ün yarısı 150'dir."],
  coz="300 N ÷ 50 N = 6; Ay'da ağırlık yaklaşık altıda birdir.")
t(tip="bilgi doğrulama",kalip="bağlam",z="orta",
  k="Yiğit, internette “Ay'ın karanlık yüzü hiç Güneş ışığı almaz.” diye bir cümle okudu ve bu bilgiyi doğrulamak istedi.\n\n**Yiğit'in bu bilgiyi doğrulamak için yapacağı en uygun iş ve ulaşacağı sonuç aşağıdakilerden hangisidir?**",
  s=["Bir bilim kurumunun kaynağına bakar; Ay döndüğü için Dünya'dan görünmeyen yüzün de Güneş ışığı aldığını öğrenir.","Bir arkadaşına sorar; bilginin doğru olduğunu öğrenir.","Bir çizgi filme bakar; Ay'ın bir yüzünün hep karanlık olduğunu görür.","Hiçbir yere bakmaz; bilginin doğru olduğunu kabul eder."],
  cel=[None,"Güvenilir kaynak değildir ve sonuç yanlıştır.","Çizgi film bilimsel kaynak değildir.","Bilgi doğrulanmamıştır."],
  coz="Güvenilir kaynak bilim kurumudur. Ay döndüğü için her yüzü sırayla Güneş ışığı alır.")
t(tip="öncüllü yargı",kalip="öncüllü",z="kolay",sira=True,dogru="Yalnız I",
  k="Ay ile ilgili şu bilgiler veriliyor:\n\nI. Dünya'nın doğal uydusudur.\nII. Kendi ışığını üretir.\nIII. Yüzeyinde sıvı su bulunur.\n\n**Bu bilgilerden hangileri doğrudur?**",
  s=ONC,cel=[None,"II yanlıştır.","III yanlıştır.","II ve III yanlıştır."],
  coz="Ay Dünya'nın doğal uydusudur; kendi ışığı ve sıvı suyu yoktur.")
t(tip="karşılaştırma",kalip="bağlam",z="orta",
  k="Bir araştırmacı Dünya'daki ve Ay'daki aynı büyüklükte iki bölgede göktaşı çarpma izlerini saydı. Araştırmacının notunda şöyle yazıyor: “Ay'daki bölgede izler çok fazla, Dünya'daki bölgede neredeyse hiç yok.”\n\n**Bu farkın nedenleri ile ilgili aşağıdakilerden hangisi doğrudur?**",
  s=["Dünya'da göktaşlarının çoğu atmosferde yanar; oluşan izler de rüzgâr ve yağmurla zamanla silinir.","Ay'a daha çok göktaşı gelir, çünkü Ay Güneş'e daha yakındır.","Dünya'ya hiç göktaşı yaklaşmaz.","Ay'daki izler, Ay'da yaşayan canlılar tarafından açılmıştır."],
  cel=[None,"Ay ile Dünya Güneş'e yaklaşık aynı uzaklıktadır.","Dünya'ya da göktaşı yaklaşır.","Ay'da canlı yoktur."],
  coz="Atmosfer göktaşlarını yakar, yağmur ve rüzgâr izleri aşındırır. Ay'da bunlar olmadığı için izler birikir.")
t(tip="görselden çıkarım",kalip="görselli",z="zor",g="G27",
  k="Görselde Güneş, Dünya ve Ay'ın bir andaki konumu verilmiştir. Ay, Dünya'nın Güneş'e göre arka tarafındadır ve Dünya'nın gölgesinde değildir.\n\n**Bu konumda Dünya'dan bakan bir gözlemci Ay'ı nasıl görür?**",
  s=["Ay'ın aydınlık yüzünün tamamını görür.","Ay'ı hiç göremez, çünkü Ay ışık kaynağı değildir.","Ay'ın yalnızca karanlık yüzünü görür.","Ay'ı kırmızı renkte bir yıldız gibi görür."],
  cel=[None,"Ay Güneş ışığını yansıttığı için görülür.","Aydınlık yüz Dünya'ya bakmaktadır.","Ay yıldız değildir."],
  coz="Ay'ın Güneş'e bakan aydınlık yüzü bu konumda Dünya'ya da bakar; gözlemci aydınlık yüzün tamamını görür.")
t(tip="kavram ilişkilendirme",kalip="bağlam",z="kolay",
  k="Ay'ın yüzeyinde göktaşlarının çarpmasıyla oluşan çanak şeklindeki çukurlara özel bir ad verilir.\n\n**Bu çukurların adı aşağıdakilerden hangisidir?**",
  s=["Krater","Leke","Yörünge","Atmosfer"],cel=[None,"Leke Güneş yüzeyi için kullanılır.","Yörünge dolanma yoludur.","Atmosfer gaz katmanıdır."],
  coz="Göktaşı çarpmasıyla oluşan çanak biçimli çukurlara krater denir.")
t(tip="öncüllü yargı",kalip="öncüllü",z="orta",sira=True,dogru="I ve III",
  k="Ay'ın hareketleri ile ilgili şu bilgiler veriliyor:\n\nI. Ay'ın kendi ekseni etrafında bir kez dönmesi yaklaşık 27,3 gün sürer.\nII. Ay, Dünya etrafında 24 saatte bir tur atar.\nIII. Kuzeyden bakıldığında Ay, Dünya etrafında saat yönünün tersine dolanır.\n\n**Bu bilgilerden hangileri doğrudur?**",
  s=ONC,cel=["III de doğrudur.","II yanlıştır.",None,"II yanlıştır."],
  coz="Ay'ın dönmesi yaklaşık 27,3 gün sürer ve saat yönünün tersine dolanır. Dolanma 24 saat değil, yaklaşık 27,3 gündür.")
t(tip="uzun şıklı yorum",kalip="uzun şıklı",z="orta",
  k="Lara, Ay'ı bir ay boyunca gözlemledi ve gözlem günlüğüne bazı cümleler yazdı.\n\n**Lara'nın günlüğündeki cümlelerden hangisi Ay hakkındaki bilimsel bilgilerle uyumludur?**",
  s=["Ay'daki koyu renkli bölgelerin yeri gözlem boyunca değişmedi; bu, Ay'ın hep aynı yüzünü bize gösterdiğini düşündürüyor.","Ay her gece kendi ışığını biraz daha güçlü üretti, bu yüzden parlaklığı değişti.","Ay'daki bulutlar bazı geceler yüzeyi kapattı, bu yüzden kraterleri göremedim.","Ay, bir gecede kendi etrafında birkaç tur döndüğü için farklı yüzlerini gördüm."],
  cel=[None,"Ay ışık üretmez.","Ay'da atmosfer ve bulut yoktur.","Ay'ın dönme süresi yaklaşık 27,3 gündür; hep aynı yüz görünür."],
  coz="Ay'ın hep aynı yüzü görüldüğü için koyu bölgelerin yeri değişmez.")
t(tip="model değerlendirme",kalip="bağlam",z="zor",
  k="İki öğrenci, Ay'ın dönme hareketini modellemek için tartışıyor.\n\nAslı: Bir topu masanın etrafında dolaştırırken topun üzerindeki işareti hep masaya dönük tutarım.\nBaran: Topu masanın etrafında dolaştırırken işareti hep sınıfın kapısına dönük tutarım.\n\n**Hangi öğrencinin modeli Ay'ın hareketini doğru temsil eder ve nedeni nedir?**",
  s=["Aslı'nın; çünkü Ay hep aynı yüzünü Dünya'ya gösterir.","Baran'ın; çünkü Ay kendi etrafında dönmez.","Baran'ın; çünkü Ay'ın bir yüzü hep aynı yıldıza bakar.","İkisinin de; çünkü iki modelde de top dolanır."],
  cel=[None,"Ay kendi etrafında döner.","Böyle bir bilgi yoktur.","Yalnız dolanma yeterli değildir; dönme de doğru temsil edilmelidir."],
  coz="Ay hep aynı yüzünü Dünya'ya gösterir; işaretin masaya dönük kalması bunu temsil eder.")
# --- OYSS ---
O=[]
def o(**k): O.append(k)
K="Cevap, beklenen bilgiyi eksik ya da yalnızca bir kısmıyla içeriyorsa"
o(tip="görsel yorumlama",z="kolay",g="O1",k="Görselde Ay yüzeyinde ayak izleri ve kraterler görülmektedir.",
  p=[("Ayak izlerinin yıllarca bozulmadan kalmasının nedenini yazınız.","Ay'da atmosfer olmadığı için rüzgâr ve yağmur oluşmaz; izleri silecek etken yoktur.",3,"Yalnız “rüzgâr yok” ya da yalnız “atmosfer yok” yazılırsa 2 puan."),
     ("Kraterlerin nasıl oluştuğunu açıklayınız.","Atmosferde yanmayan göktaşları yüzeye çarparak çanak biçimli çukurlar oluşturur.",3,"Yalnız “göktaşı çarpması” yazılırsa, atmosfer bağlantısı kurulmazsa 2 puan.")])
o(tip="grafik yorumlama",z="orta",g="O2",k="Grafikte Dünya ve Ay yüzeyinde bir gün içinde ölçülen sıcaklıklar verilmiştir.",
  p=[("Ay'da en yüksek ve en düşük sıcaklık arasındaki farkı hesaplayınız.","120 − (−170) = 290 °C.",3,"İşlem doğru kurulup sonuç yanlışsa 1 puan."),
     ("Dünya'daki sıcaklık farkının Ay'dakinden küçük olmasının nedenini açıklayınız.","Dünya'nın atmosferi ısıyı tutar; gündüz aşırı ısınmayı ve gece aşırı soğumayı önler.",4,"Yalnız “atmosfer var” yazılıp etkisi açıklanmazsa 2 puan.")])
o(tip="model okuma",z="orta",g="O3",k="Görselde Ay'ın Dünya etrafındaki dört konumu verilmiştir. Kırmızı işaret Ay'ın aynı noktasıdır.",
  p=[("İşaretin her konumda Dünya'ya bakmasının nedenini yazınız.","Ay'ın kendi ekseni etrafında dönme süresi ile Dünya etrafında dolanma süresi eşittir.",4,"Yalnız “Ay döner” yazılırsa 2 puan."),
     ("Ay'ın 1. konumdan 3. konuma gelinceye kadar kendi etrafında ne kadar döndüğünü yazınız.","Yarım tur.",2,"Kısmi puan yoktur.")])
o(tip="neden açıklama",z="kolay",g="O4",k="Görselde Güneş, Dünya ve Ay'ın konumları verilmiştir. Ay'ın yalnızca bir yarısı aydınlıktır.",
  p=[("Ay'ın ışık kaynağı olup olmadığını yazınız.","Ay ışık kaynağı değildir.",2,"Kısmi puan yoktur."),
     ("Ay'ın yalnızca bir yarısının aydınlık olmasının nedenini açıklayınız.","Ay, Güneş'ten aldığı ışığı yansıtır; yalnız Güneş'e bakan yarısı ışık alır.",4,"Yalnız “Güneş ışığı” yazılıp yansıtma ya da Güneş'e bakan yarı belirtilmezse 2 puan.")])
o(tip="hesaplama",z="orta",g="O5",k="Bir cismin Dünya'daki ve Ay'daki ağırlığı görselde verilmiştir.",
  p=[("Ay'daki ağırlığın Dünya'dakinin kaçta biri olduğunu bulunuz.","480 ÷ 80 = 6; altıda biri.",3,"Oran ters kurulursa 1 puan."),
     ("Dünya'da 900 N gelen bir astronotun Ay'daki ağırlığını hesaplayınız.","900 ÷ 6 = 150 N.",3,"İşlem doğru, birim eksikse 2 puan.")])
o(tip="gözlem yorumlama",z="orta",g="O6",k="Nil, Ay'ı üç farklı gecede gözlemleyip notlarını tablodaki gibi yazdı.",
  p=[("Nil'in gözlemlerinden Ay'ın Dünya'ya gösterdiği yüz hakkında hangi sonuca ulaşılır? Yazınız.","Ay, Dünya'ya hep aynı yüzünü gösterir.",3,"Kısmi puan yoktur."),
     ("Bu sonucu Ay'ın hareketleriyle açıklayınız.","Ay'ın dönme ve dolanma süreleri eşittir (yaklaşık 27,3 gün).",3,"Süreler belirtilmeden yalnız “dönme ile dolanma aynı” yazılırsa tam puan; yalnız “Ay döner” yazılırsa 1 puan.")])
o(tip="tasarım",z="zor",k="Bir ekip, Ay'da bir hafta kalacak astronotlar için bir yaşam çadırı tasarlayacaktır.",
  p=[("Ay'ın iki özelliğini yazınız ve her birine karşı çadırda alınacak bir önlem öneriniz.","Örnek: Atmosfer yok → kapalı, hava tanklı çadır; sıcaklık farkı çok büyük → ısı yalıtımı ve ısıtma-soğutma.",6,"Bir özellik ve önlemi doğru verilirse 3 puan; özellikler doğru, önlemler eksikse 2 puan."),
     ("Astronotların çadır dışında birbirleriyle nasıl iletişim kurması gerektiğini nedeniyle yazınız.","Telsizle; çünkü havasız ortamda ses yayılmaz.",3,"Yalnız “telsiz” yazılıp neden verilmezse 1 puan.")])
o(tip="karşılaştırma",z="kolay",k="Dünya ile Ay'ın bazı özellikleri karşılaştırılacaktır.",
  p=[("Ay'ın Dünya'dan farklı olan iki özelliğini yazınız.","Örnek: atmosferi yok, sıvı suyu yok, daha küçük, kütle çekimi az, çok krater var.",4,"Yalnız bir özellik doğruysa 2 puan."),
     ("Dünya ve Ay'ın ortak bir özelliğini yazınız.","Örnek: ikisi de kendi ışığını üretmez / ikisi de kendi ekseni etrafında döner.",2,"Kısmi puan yoktur.")])
o(tip="hata düzeltme",z="orta",k="Emir, Ay ile ilgili şu cümleyi yazdı: “Ay, Dünya etrafında 1 günde dolanır ve kendi etrafında hiç dönmez.”",
  p=[("Cümledeki iki hatayı bulup düzeltiniz.","Ay yaklaşık 27,3 günde dolanır; Ay kendi ekseni etrafında da yaklaşık 27,3 günde döner.",4,"Hatalardan yalnız biri düzeltilirse 2 puan."),
     ("Kuzeyden bakıldığında Ay'ın dolanma yönünü yazınız.","Saat yönünün tersine (batıdan doğuya).",2,"Kısmi puan yoktur.")])
o(tip="görsel yorumlama",z="orta",g="O7",k="Görselde Ay'da gündüz çekilmiş bir fotoğrafın çizimi verilmiştir.",
  p=[("Gökyüzünün siyah görünmesinin nedenini yazınız.","Ay'da ışığı dağıtacak atmosfer yoktur.",3,"Yalnız “hava yok” yazılırsa tam puan; “karanlık olduğu için” yazılırsa sıfır."),
     ("Aynı fotoğraf Dünya'da gündüz çekilseydi gökyüzünün nasıl görüneceğini nedeniyle yazınız.","Mavi; atmosfer Güneş ışığını dağıtır.",3,"Renk doğru, neden yoksa 1 puan.")])
o(tip="iddia değerlendirme",z="zor",g="O8",k="Bir öğrenci grafiği gösterip “Ay'da da bulut var ama az.” dedi.",
  p=[("Öğrencinin iddiasının doğru olup olmadığını yazınız.","Yanlıştır.",1,"Kısmi puan yoktur."),
     ("İddiayı Ay'ın bir özelliğiyle çürütünüz.","Bulut, atmosferdeki su buharıyla oluşur; Ay'da atmosfer ve su olmadığı için bulut oluşmaz.",4,"Yalnız “atmosfer yok” yazılırsa 2 puan."),
     ("Grafikteki verinin hatalı olabileceği bir neden öneriniz.","Örnek: fotoğraftaki leke merceğe ait olabilir, toz ya da yansıma bulut sanılmış olabilir.",2,"Akla yatkın ama açıklamasız öneri 1 puan.")])
o(tip="model kurma",z="zor",k="Bir top, bir lamba ve bir sandalye ile Ay'ın dönme ve dolanma hareketlerini gösteren bir model kurulacaktır.",
  p=[("Modelde her malzemenin neyi temsil ettiğini yazınız.","Lamba: Güneş, sandalye ya da ortadaki kişi: Dünya, top: Ay.",3,"İki eşleştirme doğruysa 2, biri doğruysa 1 puan."),
     ("Topun Dünya'ya hep aynı yüzünü göstermesi için topun nasıl hareket ettirileceğini açıklayınız.","Top sandalyenin etrafında saat yönünün tersine dolaştırılırken üzerindeki işaret hep sandalyeye dönük tutulur; böylece bir dolanmada bir kez döner.",4,"İşaretin dönük tutulması yazılıp yön belirtilmezse 3 puan; yalnız dolaştırma yazılırsa 1 puan.")])
o(tip="model okuma",z="kolay",g="O9",k="Görselde Ay'ın K ve L konumları verilmiştir. Kırmızı işaret Ay'ın aynı noktasıdır.",
  p=[("Ay'ın K'den L'ye kadar Dünya etrafında ne kadar dolandığını yazınız.","Yarım tur.",2,"Kısmi puan yoktur."),
     ("Bu sürede Ay'ın kendi etrafında ne kadar döndüğünü ve nedenini yazınız.","Yarım tur; çünkü dönme ve dolanma süreleri eşittir.",4,"Yalnız “yarım tur” yazılırsa 2 puan.")])
o(tip="tahmin",z="orta",k="Bir astronot Ay'da elindeki bir tüy ve bir taşı aynı yükseklikten aynı anda bırakıyor.",
  p=[("Hangisinin önce yere düşeceğini tahmin ediniz.","İkisi aynı anda düşer.",2,"Kısmi puan yoktur."),
     ("Tahmininizin nedenini açıklayınız.","Ay'da hava olmadığı için hava direnci yoktur; tüy yavaşlamaz.",4,"Yalnız “hava yok” yazılırsa 3 puan.")])
o(tip="sayısal çıkarım",z="zor",k="Ay'ın Dünya etrafında dolanma süresi yaklaşık 27 gündür.",
  p=[("Ay'ın kendi ekseni etrafında 2 tur dönmesi için gereken süreyi hesaplayınız.","2 × 27 = 54 gün.",3,"Dönme süresi doğru alınıp işlem hatalıysa 1 puan."),
     ("Ay'ın bir noktasında gündüzün yaklaşık kaç gün sürdüğünü tahmin ediniz ve nedenini yazınız.","Yaklaşık 14 gün (iki hafta); Ay bir turunu yavaş tamamladığı için gündüz ve gece yaklaşık eşit ve uzundur.",4,"Süre makul (13–15 gün) ama neden yoksa 2 puan.")])
