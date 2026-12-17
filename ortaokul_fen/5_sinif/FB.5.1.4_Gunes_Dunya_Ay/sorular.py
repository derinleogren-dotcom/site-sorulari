KOD="FB.5.1.4"; AD="Güneş, Dünya ve Ay'ın hareketleri ve hacimsel büyüklükleri modeli"
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(__file__),"../../_arac")); from ciz import *
def sistem(etiket=("Güneş","Dünya","Ay"),ok_g=1,ok_a=1,harf=None,ay_ici=True):
    def f(ax):
        bos(ax,(-2.6,2.6),(-2.3,2.3)); ax.add_patch(Circle((0,0),.45,fc="#f5c518",ec="#d49b00"))
        tt=np.linspace(0,2*np.pi,200); ax.plot(1.9*np.cos(tt),1.9*np.sin(tt),"--",c="#999",lw=1)
        ex,ey=1.9*np.cos(np.radians(-30)),1.9*np.sin(np.radians(-30)); dunya(ax,ex,ey,.17)
        ax.plot(ex+.45*np.cos(tt),ey+.45*np.sin(tt),":",c="#777",lw=1); ax.add_patch(Circle((ex+.45*np.cos(1.2),ey+.45*np.sin(1.2)),.07,fc="#bbb",ec="#555"))
        a0,a1=(.2,.7) if ok_g>0 else (.7,.2); ok(ax,(1.9*np.cos(a0),1.9*np.sin(a0)),(1.9*np.cos(a1),1.9*np.sin(a1)),cs=f"arc3,rad={.12*ok_g}")
        b0,b1=(2.2,3.0) if ok_a>0 else (3.0,2.2); ok(ax,(ex+.45*np.cos(b0),ey+.45*np.sin(b0)),(ex+.45*np.cos(b1),ey+.45*np.sin(b1)),c="#555",cs=f"arc3,rad={.25*ok_a}")
        L=harf or etiket
        ax.text(0,-.7,L[0],ha="center",fontsize=10,weight="bold"); ax.text(ex+.1,ey-.4,L[1],ha="center",fontsize=10,weight="bold"); ax.text(ex+.45*np.cos(1.2)+.25,ey+.45*np.sin(1.2)+.12,L[2],fontsize=10,weight="bold")
    return (f,(4.2,3.8))
def toplar(adlar,capl,renk,baslik=""):
    def f(ax):
        x=0; m=max(capl); ax.set_aspect("equal"); ax.axis("off")
        for a,c,r in zip(adlar,capl,renk):
            ax.add_patch(Circle((x+c/2,m/2),c/2,fc=r,ec="k")); ax.text(x+c/2,-m*.12,a,ha="center",va="top",fontsize=10); x+=c+m*.15
        ax.set_xlim(-m*.05,x); ax.set_ylim(-m*.3,m*1.05)
        if baslik: ax.set_title(baslik,fontsize=10)
    return (f,(5,2.4))
def gok_disk():
    def f(ax):
        bos(ax,(0,10),(0,4)); ax.add_patch(Rectangle((0,0),10,4,fc="#0b1a3a"))
        ax.add_patch(Circle((2.5,2.3),.6,fc="#f5c518")); ax.add_patch(Circle((7.5,2.3),.6,fc="#ddd"))
        ax.text(2.5,1.1,"Güneş",ha="center",c="w",fontsize=10); ax.text(7.5,1.1,"Ay",ha="center",c="w",fontsize=10)
    return (f,(5,2))
def tutulma():
    def f(ax):
        bos(ax,(0,10),(0,4)); ax.add_patch(Rectangle((0,0),10,4,fc="#87b7e8")); ax.add_patch(Circle((5,2.1),1,fc="#f5c518")); ax.add_patch(Circle((5.15,2.15),.98,fc="#222"))
    return (f,(4,1.6))
CIZ={
 "G01":sistem(), "G02":toplar(["Güneş (kısmen)","Dünya","Ay"],[10,1,.27],["#f5c518","#4a90d9","#bbb"]),
 "G03":tablo(["Gök cismi","Hareket","Süre"],[["Dünya","Kendi ekseni etrafında dönme","1 gün"],["Dünya","Güneş etrafında dolanma","?"],["Ay","Dünya etrafında dolanma","yaklaşık 27,3 gün"]],gen=(5.8,1.8)),
 "G04":cubuk(["Güneş","Dünya","Ay"],[1392000,12742,3474],"Çap (km)",renk=["#f5c518","#4a90d9","#999"]),
 "G05":sistem(harf=("X","Y","Z")), "G06":gok_disk(),
 "G07":tablo(["Model malzemesi","Çap"],[["Karpuz","30 cm"],["Nohut","1 cm"],["Mercimek","0,3 cm"]],gen=(4.4,1.6)),
 "G08":sistem(ok_g=-1), "G09":cubuk(["Dünya-Ay","Dünya-Güneş"],[0.384,150],"Uzaklık (milyon km)",renk=["#999","#f5c518"]),
 "G10":toplar(["K","L","M"],[.27,1,3],["#bbb","#4a90d9","#f5c518"]),
 "G11":tablo(["Öğrenci","Merkezde","Ortada dolanan","En dışta dolanan"],[["Aylin","Dünya","Güneş","Ay"],["Bora","Güneş","Dünya","Ay (Dünya'nın çevresinde)"],["Cansu","Ay","Dünya","Güneş"]],gen=(6,1.6)),
 "G12":cizgi([0,3,6,9,12],[[0,90,180,270,360]],["Dünya'nın Güneş etrafındaki konumu"],"Ay","Açı (derece)",stil=("-o",)),
 "G13":sistem(ok_a=-1), "G14":cubuk(["Güneş","Dünya"],[1300000,1],"Hacim (Dünya = 1)",renk=["#f5c518","#4a90d9"]),
 "G15":tutulma(),
 "G16":tablo(["Model","Güneş","Dünya","Ay"],[["1","Basketbol topu","Tenis topu","Nohut"],["2","Büyük bir oda boyutunda balon","Nohut","Toplu iğne başı"],["3","Nohut","Basketbol topu","Tenis topu"]],gen=(6,1.6)),
 "G17":cubuk(["Dünya'nın dönmesi","Ay'ın dolanması","Dünya'nın dolanması"],[1,27.3,365],"Süre (gün)",renk=["#4a90d9","#999","#2e7d32"]),
 "G18":toplar(["Dünya","Ay"],[4,1],["#4a90d9","#bbb"]),
 "G19":sistem(harf=("1","2","3")),
 "G20":tablo(["Hareket","Yön (kuzeyden bakış)"],[["Dünya'nın dönmesi","Saat yönünün tersi"],["Dünya'nın dolanması","Saat yönünün tersi"],["Ay'ın dolanması","?"]],gen=(5,1.8)),
 "G21":cizgi([0,1,2,3,4],[[0,1,2,3,4],[0,13.4,26.8,40.2,53.6]],["Dünya'nın Güneş etrafındaki tur sayısı","Ay'ın Dünya etrafındaki tur sayısı"],"Yıl","Tur sayısı"),
 "G22":toplar(["P","R","S"],[1,4,.6],["#bbb","#4a90d9","#e88"]),
 "G23":cubuk(["Dünya","Ay"],[50,1],"Hacim (Ay = 1)",renk=["#4a90d9","#999"]),
 "G24":tablo(["Gözlem","Sonuç"],[["Güneş'in gökteki görünen büyüklüğü","Ay'ınkine yakın"],["Güneş'in gerçek çapı","Ay'ınkinin yaklaşık 400 katı"],["Güneş'in Dünya'ya uzaklığı","?"]],gen=(5.8,1.6)),
 "G25":sistem(harf=("Güneş","Ay","Dünya")),
 "G26":cubuk(["Güneş","Dünya","Ay"],[25,1,27.3],"Kendi ekseni etrafında dönme süresi (gün)",renk=["#f5c518","#4a90d9","#999"]),
 "G27":toplar(["Güneş modeli","Dünya modeli"],[10,10],["#f5c518","#4a90d9"]),
 "G28":tablo(["Uzaklık (km)","Değer"],[["Dünya-Ay","384 000"],["Dünya-Güneş","150 000 000"]],gen=(4.4,1.3)),
 "G29":sistem(ok_g=-1,ok_a=-1),
 "G30":cizgi([0,7,14,21,28],[[0,7*360,14*360,21*360,28*360],[0,92,185,277,369]],["Dünya'nın dönmesi (derece)","Ay'ın dolanması (derece)"],"Gün","Açı (derece)"),
 "G31":tablo(["Gök cismi","Işık üretir mi?","Neyin çevresinde dolanır?"],[["K","Evet","—"],["L","Hayır","K"],["M","Hayır","L"]],gen=(5.4,1.6)),
 "G32":toplar(["Dünya","Ay"],[1,1],["#4a90d9","#bbb"]),
 "O1":sistem(harf=("K","L","M")),"O2":toplar(["Güneş","Dünya","Ay"],[1,1,1],["#f5c518","#4a90d9","#bbb"]),
 "O3":cubuk(["Güneş","Dünya","Ay"],[109,1,.27],"Çap (Dünya = 1)",renk=["#f5c518","#4a90d9","#999"]),"O4":gok_disk(),
 "O5":tablo(["Hareket","Süre"],[["Dünya'nın dönmesi","?"],["Dünya'nın dolanması","?"],["Ay'ın dolanması","?"]],gen=(4.6,1.6)),
 "O6":sistem(ok_g=-1,ok_a=1),"O7":tablo(["Malzeme","Çap"],[["Futbol topu","22 cm"],["Bilye","1,5 cm"],["Boncuk","0,5 cm"]],gen=(4.2,1.6)),
}
ONC3=["Yalnız I","I ve II","II ve III","I, II ve III"]; ONC=["Yalnız I","I ve II","I ve III","II ve III"]
T=[]
def t(**k): T.append(k)
t(tip="model okuma",kalip="görselli",z="kolay",g="G01",k="Görselde Güneş, Dünya ve Ay'ın hareketlerini gösteren bir model verilmiştir.\n\n**Modele göre aşağıdakilerden hangisi doğrudur?**",
  s=["Ay, Dünya etrafında dolanırken Dünya ile birlikte Güneş etrafında da dolanır.","Güneş, Dünya etrafında dolanır.","Dünya, Ay etrafında dolanır.","Ay, Dünya'dan bağımsız olarak doğrudan Güneş etrafında dolanır."],cel=[None,"Güneş merkezdedir.","Ay, Dünya'nın çevresindedir.","Ay, Dünya'nın çevresinde dolanır."],coz="Ay Dünya'nın, Dünya da Güneş'in çevresinde dolanır; Ay, Dünya ile birlikte Güneş'in çevresinde hareket eder.")
t(tip="büyüklük karşılaştırma",kalip="görselli",z="kolay",g="G02",k="Görselde Güneş, Dünya ve Ay'ın büyüklükleri ölçekli çizilmiştir.\n\n**Bu gök cisimlerinin büyükten küçüğe sıralanışı aşağıdakilerden hangisidir?**",
  s=["Güneş, Dünya, Ay","Dünya, Güneş, Ay","Güneş, Ay, Dünya","Ay, Dünya, Güneş"],cel=[None,"Güneş en büyüktür.","Ay, Dünya'dan küçüktür.","Sıra ters verilmiş."],coz="Güneş en büyük, Ay en küçüktür.")
t(tip="eksik bilgi tamamlama",kalip="görselli",z="kolay",g="G03",k="Bir öğrenci hareketlerin sürelerini tabloya yazdı ancak bir süreyi boş bıraktı.\n\n**Tablodaki soru işaretli yere yazılması gereken süre aşağıdakilerden hangisidir?**",
  s=["Yaklaşık 365 gün","1 gün","Yaklaşık 27,3 gün","Yaklaşık 30 dakika"],cel=[None,"Bu dönme süresidir.","Bu Ay'ın dolanma süresidir.","Böyle bir süre yoktur."],coz="Dünya Güneş etrafındaki dolanmasını yaklaşık 365 günde (1 yıl) tamamlar.")
t(tip="grafik okuma",kalip="grafikli",z="orta",g="G04",k="Grafikte Güneş, Dünya ve Ay'ın çapları verilmiştir.\n\n**Grafiğe göre Güneş'in çapı Dünya'nın çapının yaklaşık kaç katıdır?**",
  s=["109","4","400","1"],cel=[None,"Dünya ile Ay oranı alınmış.","Güneş ile Ay oranı alınmış.","Çaplar eşit sanılmış."],coz="1 392 000 ÷ 12 742 ≈ 109.")
t(tip="model kodlama",kalip="görselli",z="orta",g="G05",k="Görseldeki modelde gök cisimleri X, Y ve Z harfleriyle gösterilmiştir.\n\n**X, Y ve Z sırasıyla hangi gök cisimleridir?**",
  s=["Güneş, Dünya, Ay","Dünya, Güneş, Ay","Ay, Dünya, Güneş","Güneş, Ay, Dünya"],cel=[None,"Merkezdeki büyük cisim Güneş'tir.","Merkezde Güneş vardır.","Güneş etrafında dolanan büyük cisim Dünya'dır."],coz="Merkezdeki X Güneş, onun çevresindeki Y Dünya, Y'nin çevresindeki Z Ay'dır.")
t(tip="neden-sonuç",kalip="görselli",z="zor",g="G06",k="Görselde gökyüzünde gözlenen Güneş ve Ay benzer büyüklükte görünmektedir. Oysa Güneş'in çapı Ay'ınkinin yaklaşık 400 katıdır.\n\n**Bu durumun nedeni aşağıdakilerden hangisidir?**",
  s=["Güneş'in Dünya'ya uzaklığının Ay'ınkinden çok fazla olması","Güneş'in Ay'dan daha küçük olması","Ay'ın kendi ışığını üretmesi","Güneş'in Dünya etrafında dolanması"],cel=[None,"Güneş çok daha büyüktür.","Ay ışık üretmez.","Güneş, Dünya etrafında dolanmaz."],coz="Güneş, Ay'dan çok daha uzakta olduğu için gökyüzünde Ay'a yakın büyüklükte görünür.")
t(tip="model değerlendirme",kalip="görselli",z="orta",g="G07",k="Bir öğrenci Güneş, Dünya ve Ay'ı temsil etmek için tablodaki malzemeleri seçti.\n\n**Bu modelle ilgili aşağıdakilerden hangisi doğrudur?**",
  s=["Karpuz Güneş'i, nohut Dünya'yı, mercimek Ay'ı temsil edebilir; ama Güneş modeli gerçek orana göre küçük kalır.","Karpuz Dünya'yı, nohut Güneş'i temsil etmelidir.","Mercimek Güneş'i temsil etmelidir.","Malzemeler büyüklük sırasına uymaz."],cel=[None,"Güneş en büyüktür.","Mercimek en küçüktür.","Sıra Güneş > Dünya > Ay ile uyumludur."],coz="Sıra doğrudur. Güneş Dünya'nın 109 katı olduğundan nohut 1 cm ise Güneş yaklaşık 1 m olmalıdır; karpuz küçük kalır.")
t(tip="hata bulma",kalip="görselli",z="orta",g="G08",k="Bir öğrenci kuzeyden bakılarak Güneş, Dünya ve Ay'ın hareketlerini görseldeki gibi çizdi.\n\n**Öğrencinin çiziminde düzeltilmesi gereken durum aşağıdakilerden hangisidir?**",
  s=["Dünya'nın Güneş etrafındaki dolanma yönü saat yönünde çizilmiştir.","Ay, Dünya'nın çevresinde çizilmiştir.","Güneş merkezde çizilmiştir.","Ay'ın dolanma yönü saat yönünün tersine çizilmiştir."],cel=[None,"Bu doğrudur.","Bu doğrudur.","Bu doğrudur."],coz="Kuzeyden bakınca Dünya, Güneş etrafında saat yönünün tersine dolanır; çizimde ok ters verilmiştir.")
t(tip="grafik okuma",kalip="grafikli",z="orta",g="G09",k="Grafikte Dünya'nın Ay'a ve Güneş'e olan uzaklıkları verilmiştir.\n\n**Grafiğe göre aşağıdakilerden hangisi söylenebilir?**",
  s=["Güneş, Dünya'ya Ay'dan yaklaşık 400 kat daha uzaktır.","Ay, Dünya'ya Güneş'ten daha uzaktır.","Güneş ile Ay, Dünya'ya eşit uzaklıktadır.","Güneş, Dünya'ya Ay'dan 2 kat daha uzaktır."],cel=[None,"Grafik ters okunmuş.","Çubuklar çok farklıdır.","Oran yanlış hesaplanmış."],coz="150 ÷ 0,384 ≈ 390, yani yaklaşık 400 kat.")
t(tip="kodlu sıralama",kalip="görselli",z="orta",g="G10",k="Görselde Güneş, Dünya ve Ay ölçeksiz olarak K, L ve M ile temsil edilmiş, yalnızca büyüklük sıraları doğru korunmuştur.\n\n**K, L ve M sırasıyla hangi gök cisimlerini temsil eder?**",
  s=["Ay, Dünya, Güneş","Güneş, Dünya, Ay","Dünya, Ay, Güneş","Ay, Güneş, Dünya"],cel=[None,"Sıra ters okunmuş.","En küçük Ay'dır.","En büyük Güneş'tir."],coz="En küçük K Ay, orta L Dünya, en büyük M Güneş'tir.")
t(tip="tablo değerlendirme",kalip="görselli",z="orta",g="G11",k="Üç öğrenci, Güneş-Dünya-Ay sistemini tablodaki gibi modelledi.\n\n**Hangi öğrencinin modeli doğrudur?**",
  s=["Bora","Aylin","Cansu","Hiçbiri"],cel=[None,"Merkezde Dünya yoktur.","Merkezde Ay yoktur.","Bora'nın modeli doğrudur."],coz="Merkezde Güneş, çevresinde Dünya, Dünya'nın çevresinde Ay dolanır.")
t(tip="grafik okuma",kalip="grafikli",z="zor",g="G12",k="Grafikte Dünya'nın Güneş etrafındaki dolanma hareketinde taradığı açının aylara göre değişimi verilmiştir.\n\n**Grafiğe göre Dünya 6 ayda Güneş etrafında ne kadar dolanmıştır?**",
  s=["Yarım tur","Çeyrek tur","Tam tur","İki tur"],cel=[None,"Çeyrek tur 3 aydır.","Tam tur 12 aydır.","Bir yılda bir tur atılır."],coz="6. ayda 180 derece, yani yarım tur.")
t(tip="hata bulma",kalip="görselli",z="zor",g="G13",k="Bir öğrenci kuzeyden bakılarak çizdiği modelde Ay'ın dolanma yönünü görseldeki gibi gösterdi.\n\n**Öğrencinin modelindeki hata aşağıdakilerden hangisidir?**",
  s=["Ay'ın Dünya etrafındaki dolanma yönü saat yönünde çizilmiştir.","Dünya'nın dolanma yönü saat yönünün tersine çizilmiştir.","Ay, Dünya'dan küçük çizilmiştir.","Güneş en büyük çizilmiştir."],cel=[None,"Bu doğrudur.","Bu doğrudur.","Bu doğrudur."],coz="Kuzeyden bakınca Ay da saat yönünün tersine dolanır; modelde ters çizilmiştir.")
t(tip="grafik okuma",kalip="grafikli",z="zor",g="G14",k="Grafikte Güneş'in hacmi Dünya'nın hacmiyle karşılaştırılmıştır.\n\n**Grafiğe göre aşağıdakilerden hangisi söylenebilir?**",
  s=["Güneş'in içine yaklaşık 1,3 milyon Dünya sığabilir.","Dünya'nın içine 1,3 milyon Güneş sığabilir.","Güneş ile Dünya'nın hacimleri eşittir.","Güneş'in içine yalnızca 109 Dünya sığar."],cel=[None,"Grafik ters okunmuş.","Değerler çok farklıdır.","109 çap oranıdır, hacim oranı değildir."],coz="Güneş'in hacmi Dünya'nınkinin yaklaşık 1,3 milyon katıdır.")
t(tip="görselden çıkarım",kalip="görselli",z="zor",g="G15",k="Görselde bir Güneş tutulması sırasında Ay'ın Güneş'i neredeyse tamamen örttüğü görülmektedir.\n\n**Çok daha küçük olan Ay'ın Güneş'i örtebilmesi aşağıdakilerden hangisiyle açıklanır?**",
  s=["Ay'ın Dünya'ya Güneş'ten çok daha yakın olması","Ay'ın Güneş'ten büyük olması","Güneş'in o sırada küçülmesi","Ay'ın kendi ışığını üretmesi"],cel=[None,"Ay daha küçüktür.","Güneş küçülmez.","Ay ışık üretmez."],coz="Yakın olan küçük cisim, uzaktaki büyük cismi örtebilir; Ay, Dünya'ya çok yakındır.")
t(tip="model değerlendirme",kalip="görselli",z="zor",g="G16",k="Üç öğrenci, Güneş, Dünya ve Ay'ı temsil eden malzemeleri tablodaki gibi seçti.\n\n**Hangi model gerçek büyüklük oranlarına en yakındır?**",
  s=["2","1","3","Üçü de eşit derecede yakındır."],cel=[None,"Basketbol topu, tenis topunun 109 katı değildir.","Güneş en küçük seçilmiştir.","Oranlar çok farklıdır."],coz="Güneş Dünya'nın 109 katı olmalıdır; oda boyutunda balon ve nohut bu orana en yakındır.")
t(tip="grafik okuma",kalip="grafikli",z="kolay",g="G17",k="Grafikte üç hareketin süreleri gün olarak verilmiştir.\n\n**En uzun süren hareket aşağıdakilerden hangisidir?**",
  s=["Dünya'nın Güneş etrafında dolanması","Dünya'nın kendi ekseni etrafında dönmesi","Ay'ın Dünya etrafında dolanması","Hepsi eşit sürer."],cel=[None,"1 gündür.","27,3 gündür.","Süreler farklıdır."],coz="Dünya'nın dolanması 365 gün ile en uzun süren harekettir.")
t(tip="oran çıkarımı",kalip="görselli",z="kolay",g="G18",k="Görselde Dünya ve Ay'ın çapları ölçekli çizilmiştir.\n\n**Dünya'yı 20 cm çaplı bir topla gösteren bir öğrenci, Ay'ı yaklaşık kaç cm çaplı bir topla göstermelidir?**",
  s=["5","20","80","10"],cel=[None,"Eşit alınmış.","Oran ters kurulmuş.","Yarı alınmış."],coz="Dünya'nın çapı Ay'ın yaklaşık 4 katıdır: 20 ÷ 4 = 5 cm.")
t(tip="öncüllü yargı",kalip="öncüllü",z="orta",sira=True,dogru="I ve II",k="Güneş, Dünya ve Ay ile ilgili şu bilgiler veriliyor:\n\nI. Güneş, üçü arasında en büyük olanıdır.\nII. Ay, Dünya'nın etrafında dolanır.\nIII. Dünya, Ay'dan küçüktür.\n\n**Bu bilgilerden hangileri doğrudur?**",
  s=ONC,cel=["II de doğrudur.",None,"III yanlıştır.","III yanlıştır."],coz="Güneş en büyüktür, Ay Dünya'nın çevresinde dolanır. Dünya, Ay'dan büyüktür.")
t(tip="model okuma",kalip="görselli",z="orta",g="G19",k="Görseldeki modelde gök cisimleri 1, 2 ve 3 ile numaralandırılmıştır.\n\n**Bu cisimlerle ilgili aşağıdakilerden hangisi doğrudur?**",
  s=["3, hem 2'nin hem de 1'in çevresinde hareket eder.","1, 2'nin çevresinde dolanır.","2, 3'ün çevresinde dolanır.","1 ve 2 hareketsizdir."],cel=[None,"Güneş merkezdedir.","Dünya, Ay'ın çevresinde dolanmaz.","Dünya hareket eder."],coz="3 (Ay), 2'nin (Dünya) çevresinde dolanırken onunla birlikte 1'in (Güneş) çevresinde de hareket eder.")
t(tip="eksik bilgi tamamlama",kalip="görselli",z="kolay",g="G20",k="Bir öğrenci hareketlerin kuzeyden bakıldığında görülen yönlerini tabloya yazdı.\n\n**Soru işaretli yere ne yazılmalıdır?**",
  s=["Saat yönünün tersi","Saat yönü","Bazen saat yönü, bazen tersi","Yön yoktur"],cel=[None,"Ay da ters yönde dolanır.","Yön değişmez.","Her hareketin bir yönü vardır."],coz="Kuzeyden bakınca Ay, Dünya etrafında saat yönünün tersine dolanır.")
t(tip="grafik okuma",kalip="grafikli",z="zor",g="G21",k="Grafikte yıllara göre Dünya'nın Güneş etrafındaki ve Ay'ın Dünya etrafındaki tur sayıları verilmiştir.\n\n**Grafiğe göre Dünya Güneş etrafında bir tur atarken Ay, Dünya etrafında yaklaşık kaç tur atar?**",
  s=["13","1","27","365"],cel=[None,"Dünya'nın tur sayısı alınmış.","Ay'ın dolanma süresi alınmış.","Gün sayısı alınmış."],coz="1. yılda Ay 13,4 tur atar; yaklaşık 13.")
t(tip="kodlu sıralama",kalip="görselli",z="orta",g="G22",k="Görselde üç top P, R ve S ile gösterilmiştir. Bir öğrenci bu toplardan ikisini Dünya ve Ay modeli için kullanacak.\n\n**Dünya ve Ay'ın çap oranına en uygun top ikilisi aşağıdakilerden hangisidir?**",
  s=["Dünya: R, Ay: P","Dünya: P, Ay: R","Dünya: S, Ay: R","Dünya: R, Ay: S"],cel=[None,"Ay daha küçüktür.","Ay, Dünya'dan küçük olmalıdır.","R ile S arasındaki oran yaklaşık 7'dir, 4 değildir."],coz="Dünya'nın çapı Ay'ınkinin yaklaşık 4 katıdır: R (4) ve P (1).")
t(tip="grafik okuma",kalip="grafikli",z="kolay",g="G23",k="Grafikte Dünya ve Ay'ın hacimleri karşılaştırılmıştır.\n\n**Grafiğe göre Dünya'nın içine yaklaşık kaç Ay sığabilir?**",
  s=["50","4","1","400"],cel=[None,"Çap oranı alınmış.","Eşit sanılmış.","Güneş-Ay oranıyla karıştırılmış."],coz="Dünya'nın hacmi Ay'ınkinin yaklaşık 50 katıdır.")
t(tip="eksik bilgi tamamlama",kalip="görselli",z="zor",g="G24",k="Bir öğrenci gözlemlerini tabloya yazdı.\n\n**Tablodaki son satıra yazılacak sonuç aşağıdakilerden hangisidir?**",
  s=["Ay'ın Dünya'ya uzaklığının yaklaşık 400 katı","Ay'ın Dünya'ya uzaklığına eşit","Ay'ın Dünya'ya uzaklığının yarısı","Ay'ın Dünya'ya uzaklığının yaklaşık 4 katı"],cel=[None,"Bu durumda Güneş Ay'dan çok büyük görünürdü.","Bu durumda Güneş daha da büyük görünürdü.","Bu oranla Güneş Ay'dan çok büyük görünürdü."],coz="Güneş 400 kat büyük ama benzer görünüyorsa yaklaşık 400 kat uzaktadır.")
t(tip="hata bulma",kalip="görselli",z="orta",g="G25",k="Bir öğrenci modelindeki cisimleri görseldeki gibi adlandırdı.\n\n**Öğrencinin adlandırmasındaki hata aşağıdakilerden hangisidir?**",
  s=["Dünya ile Ay'ın yerleri karıştırılmıştır.","Güneş ile Dünya'nın yerleri karıştırılmıştır.","Güneş ile Ay'ın yerleri karıştırılmıştır.","Adlandırmada hata yoktur."],cel=[None,"Güneş doğru yerdedir.","Güneş doğru yerdedir.","Küçük cisim Ay olmalıdır."],coz="Güneş'in çevresinde dolanan büyük cisim Dünya, onun çevresindeki küçük cisim Ay'dır; ikisi karıştırılmıştır.")
t(tip="grafik okuma",kalip="grafikli",z="orta",g="G26",k="Grafikte Güneş, Dünya ve Ay'ın kendi eksenleri etrafında bir kez dönme süreleri verilmiştir.\n\n**Grafiğe göre aşağıdakilerden hangisi doğrudur?**",
  s=["Üç gök cismi de kendi ekseni etrafında döner ve en kısa süre Dünya'nındır.","Güneş kendi ekseni etrafında dönmez.","Ay en hızlı dönen gök cismidir.","Dünya'nın dönme süresi Ay'ınkinden uzundur."],cel=[None,"Güneş yaklaşık 25 günde döner.","Ay'ın dönme süresi en uzundur.","Dünya 1 günde döner."],coz="Üçü de döner; Dünya 1, Güneş yaklaşık 25, Ay yaklaşık 27,3 gündür.")
t(tip="model değerlendirme",kalip="görselli",z="kolay",g="G27",k="Bir öğrenci Güneş ve Dünya'yı görseldeki gibi eşit büyüklükte iki topla modelledi.\n\n**Bu modeldeki eksiklik aşağıdakilerden hangisidir?**",
  s=["Güneş'in Dünya'dan çok daha büyük olduğunu göstermemesi","Topların renklerinin farklı olması","Güneş modelinin sarı olması","Dünya modelinin mavi olması"],cel=[None,"Renk farkı eksiklik değildir.","Sarı renk uygundur.","Mavi renk uygundur."],coz="Güneş'in çapı Dünya'nın 109 katıdır; eşit toplar bunu göstermez.")
t(tip="sayısal çıkarım",kalip="görselli",z="zor",g="G28",k="Tabloda Dünya'nın Ay'a ve Güneş'e uzaklıkları verilmiştir. Bir öğrenci okul bahçesinde Dünya-Ay uzaklığını 1 m ile gösterdi.\n\n**Aynı ölçekle Dünya-Güneş uzaklığını yaklaşık kaç metre ile göstermelidir?**",
  s=["390","39","4","3900"],cel=[None,"Bir basamak kaydırılmış.","Çap oranıyla karıştırılmış.","Bir basamak fazla alınmış."],coz="150 000 000 ÷ 384 000 ≈ 390; yaklaşık 390 m.")
t(tip="model okuma",kalip="görselli",z="zor",g="G29",k="Bir öğrenci kuzeyden bakılarak çizdiği modelde Dünya'nın ve Ay'ın dolanma yönlerini görseldeki gibi gösterdi.\n\n**Öğrencinin modeliyle ilgili aşağıdakilerden hangisi doğrudur?**",
  s=["İki dolanma yönü de ters çizilmiştir.","Yalnızca Dünya'nın dolanma yönü ters çizilmiştir.","Yalnızca Ay'ın dolanma yönü ters çizilmiştir.","Yönler doğru çizilmiştir."],cel=[None,"Ay'ın yönü de terstir.","Dünya'nın yönü de terstir.","İkisi de saat yönündedir; yanlıştır."],coz="Kuzeyden bakınca iki dolanma da saat yönünün tersinedir; modelde ikisi de saat yönündedir.")
t(tip="grafik okuma",kalip="grafikli",z="zor",g="G30",k="Grafikte 28 gün boyunca Dünya'nın kendi ekseni etrafında ve Ay'ın Dünya etrafında taradığı açılar verilmiştir.\n\n**Grafiğe göre aşağıdakilerden hangisi doğrudur?**",
  s=["Ay Dünya etrafında bir tur atarken Dünya kendi etrafında yaklaşık 27-28 tur döner.","Ay ile Dünya aynı sürede bir tur tamamlar.","Dünya'nın dönmesi Ay'ın dolanmasından yavaştır.","Ay 7 günde bir tur dolanır."],cel=[None,"Dünya'nın dönme açısı çok daha büyüktür.","Dünya daha hızlı döner.","7 günde yaklaşık 90 derecedir."],coz="Ay'ın bir turu (yaklaşık 360°) 27-28 günde tamamlanır; Dünya her gün bir kez döner.")
t(tip="öncüllü yargı",kalip="öncüllü",z="zor",sira=True,dogru="I, II ve III",k="Kuzeyden bakıldığında şu hareketler veriliyor:\n\nI. Dünya'nın kendi ekseni etrafında dönmesi\nII. Dünya'nın Güneş etrafında dolanması\nIII. Ay'ın Dünya etrafında dolanması\n\n**Bu hareketlerden hangileri saat yönünün tersine gerçekleşir?**",
  s=ONC3,cel=["II ve III de tersinedir.","III de tersinedir.","I de tersinedir.",None],coz="Kuzeyden bakınca üç hareket de saat yönünün tersinedir.")
t(tip="öncüllü yargı",kalip="öncüllü",z="orta",sira=True,dogru="I ve III",k="Güneş, Dünya ve Ay modeli hazırlayan bir öğrenciye şu öneriler veriliyor:\n\nI. En büyük topu Güneş için kullan.\nII. Ay'ı Güneş'in çevresinde tek başına dolaştır.\nIII. Ay modelini Dünya modelinin yaklaşık dörtte biri çapında seç.\n\n**Bu önerilerden hangileri doğrudur?**",
  s=ONC,cel=["III de doğrudur.","II yanlıştır.",None,"II yanlıştır."],coz="Güneş en büyüktür, Ay'ın çapı Dünya'nınkinin yaklaşık dörtte biridir. Ay, Dünya'nın çevresinde dolanır.")
t(tip="öncüllü yargı",kalip="öncüllü",z="kolay",sira=True,dogru="Yalnız I",k="Aşağıdakiler veriliyor:\n\nI. Güneş'in çevresinde dolanan gök cismi\nII. Kendi ışığını üreten gök cismi\nIII. Dünya'nın çevresinde dolanan gök cismi\n\n**Bunlardan hangileri Dünya için söylenebilir?**",
  s=ONC,cel=[None,"Dünya ışık üretmez.","Dünya kendi çevresinde dolanmaz.","II ve III Dünya için geçerli değildir."],coz="Dünya Güneş'in çevresinde dolanır; ışık üretmez, kendi çevresinde dolanmaz.")
t(tip="kavram ayırt etme",kalip="bağlam",z="kolay",k="Öğretmen, “Dünya'nın kendi ekseni etrafında dönmesi ile Güneş etrafında dolanması farklı hareketlerdir.” dedi.\n\n**Bu iki hareketin süreleri aşağıdakilerin hangisinde doğru verilmiştir?**",
  s=["Dönme: 1 gün, dolanma: yaklaşık 365 gün","Dönme: yaklaşık 365 gün, dolanma: 1 gün","Dönme: yaklaşık 27,3 gün, dolanma: 1 gün","İkisi de 1 gün"],cel=[None,"Süreler ters verilmiş.","27,3 gün Ay'ın süresidir.","Süreler farklıdır."],coz="Dünya 1 günde döner, yaklaşık 365 günde Güneş'in çevresinde dolanır.")
t(tip="etkinlik yorumlama",kalip="bağlam",z="orta",k="Sınıfta bir etkinlik yapıldı: Ortada Güneş'i temsil eden Ali durdu. Dünya'yı temsil eden Berna, Ali'nin etrafında yürürken kendi etrafında da dönüyordu. Ay'ı temsil eden Cem ise Berna'nın etrafında dolaşıyordu.\n\n**Bu etkinlikte Cem'in hareketiyle ilgili aşağıdakilerden hangisi doğrudur?**",
  s=["Cem, Berna'nın etrafında dolanırken onunla birlikte Ali'nin etrafında da hareket eder.","Cem, yalnızca yerinde durur.","Cem, Ali'nin etrafında Berna'dan bağımsız dolanır.","Cem, Berna'nın yerine geçer."],cel=[None,"Ay hareketsiz değildir.","Ay, Dünya'ya bağlı hareket eder.","Böyle bir hareket yoktur."],coz="Ay, Dünya'nın çevresinde dolanırken Dünya ile birlikte Güneş'in çevresinde hareket eder.")
t(tip="varsayım (olsaydı)",kalip="bağlam",z="zor",k="Bir öğrenci, “Ay şimdiki büyüklüğünde kalıp Dünya'ya iki kat daha uzak olsaydı ne olurdu?” diye sordu.\n\n**Bu sorunun en doğru cevabı aşağıdakilerden hangisidir?**",
  s=["Ay gökyüzünde daha küçük görünürdü.","Ay gökyüzünde daha büyük görünürdü.","Ay'ın görünen büyüklüğü değişmezdi.","Ay Güneş'ten büyük görünürdü."],cel=[None,"Uzaklaşan cisim küçük görünür.","Uzaklık görünen büyüklüğü etkiler.","Ay daha küçük görünürdü."],coz="Bir cisim uzaklaştıkça daha küçük görünür.")
t(tip="uzun şıklı yorum",kalip="uzun şıklı",z="zor",k="Bir öğrenci, Güneş-Dünya-Ay modelini sınıfta sunacaktır.\n\n**Öğrencinin modelinin hem hareketleri hem de büyüklükleri en doğru temsil etmesi için yapması gerekenler hangi seçenekte birlikte verilmiştir?**",
  s=["Güneş'i merkeze en büyük cisim olarak koymalı, Dünya'yı Güneş'in çevresinde saat yönünün tersine dolaştırmalı, Ay'ı Dünya'nın dörtte biri çapında seçip Dünya'nın çevresinde dolaştırmalıdır.","Dünya'yı merkeze koymalı, Güneş'i ve Ay'ı Dünya'nın çevresinde dolaştırmalı, üçünü de aynı büyüklükte seçmelidir.","Güneş'i merkeze koymalı, Dünya ve Ay'ı Güneş'in çevresinde ayrı ayrı dolaştırmalı, Ay'ı Dünya'dan büyük seçmelidir.","Ay'ı merkeze koymalı, Dünya'yı Ay'ın çevresinde, Güneş'i en dışta dolaştırmalı ve Güneş'i en küçük seçmelidir."],
  cel=[None,"Merkezde Güneş olmalı, büyüklükler farklıdır.","Ay Dünya'nın çevresinde dolanır ve daha küçüktür.","Merkezde Güneş vardır ve en büyüktür."],coz="Güneş merkezde ve en büyük; Dünya saat yönünün tersine dolanır; Ay daha küçük ve Dünya'nın çevresinde dolanır.")
t(tip="uzun şıklı yorum",kalip="uzun şıklı",z="orta",k="Defne, Güneş-Dünya-Ay modelini yaptıktan sonra öğretmeninden, “Gerçekte Güneş'in çapı Dünya'nın 109 katıdır.” bilgisini öğrendi.\n\n**Defne'nin bu yeni kanıta göre modelini yenilemesi için en uygun değişiklik hangisidir?**",
  s=["Dünya modelini küçük tutup Güneş modelini çok daha büyük bir cisimle değiştirmesi ya da Güneş'in yalnızca bir parçasını büyük ölçekte göstermesi","Güneş modelini Dünya modeliyle aynı büyüklükte yapması","Güneş modelini kaldırıp yalnızca Dünya ve Ay'ı göstermesi","Ay modelini Güneş'ten büyük yapması"],cel=[None,"Oran bozulur.","Model eksik kalır.","Ay, Güneş'ten çok küçüktür."],coz="Yeni kanıt, büyüklük oranlarının düzeltilmesini gerektirir.")
t(tip="sayısal çıkarım",kalip="bağlam",z="orta",k="Dünya, Güneş etrafındaki bir turunu yaklaşık 365 günde tamamlar.\n\n**Dünya 2 yılda Güneş etrafında kaç tur dolanır ve kendi ekseni etrafında yaklaşık kaç kez döner?**",
  s=["2 tur dolanır, yaklaşık 730 kez döner.","2 tur dolanır, 2 kez döner.","730 tur dolanır, 2 kez döner.","1 tur dolanır, 365 kez döner."],cel=[None,"Dönme günlüktür.","Değerler ters verilmiş.","2 yıl için hesaplanmalıdır."],coz="2 yılda 2 tur dolanır; her gün bir kez döndüğü için 2 × 365 = 730 kez döner.")
t(tip="kavram ilişkilendirme",kalip="bağlam",z="kolay",k="Ay, Dünya'nın çevresinde dolanan bir gök cismidir.\n\n**Ay'ın Dünya'ya göre durumunu en iyi anlatan kavram aşağıdakilerden hangisidir?**",
  s=["Uydu","Yıldız","Gezegen","Güneş sistemi"],cel=[None,"Ay ışık üretmez.","Ay, bir gezegenin çevresinde dolanır.","Bu bir sistemdir, gök cismi değildir."],coz="Bir gezegenin çevresinde dolanan gök cismine uydu denir.")
t(tip="karar verme",kalip="bağlam",z="orta",k="Bir müzede Güneş, Dünya ve Ay'ın büyüklüklerini gösteren bir sergi hazırlanacak. Dünya için 10 cm çaplı bir küre seçildi.\n\n**Ay ve Güneş için seçilecek kürelerin yaklaşık çapları aşağıdakilerden hangisidir?**",
  s=["Ay: 2,5 cm, Güneş: yaklaşık 11 m","Ay: 40 cm, Güneş: 1 m","Ay: 10 cm, Güneş: 10 cm","Ay: 2,5 cm, Güneş: 20 cm"],cel=[None,"Ay, Dünya'dan küçüktür.","Büyüklükler farklıdır.","Güneş Dünya'nın 109 katıdır."],coz="Ay: 10 ÷ 4 = 2,5 cm; Güneş: 10 × 109 ≈ 1090 cm ≈ 11 m.")
t(tip="tahmin",kalip="bağlam",z="orta",k="Bir uzay aracı Dünya'dan Ay'a giderken pencereden geriye, Dünya'ya bakan bir astronot fotoğraf çekiyor.\n\n**Araç Ay'a yaklaştıkça astronotun gördüğü Dünya nasıl değişir?**",
  s=["Dünya giderek daha küçük görünür.","Dünya giderek daha büyük görünür.","Dünya'nın görünen büyüklüğü değişmez.","Dünya, Güneş'ten büyük görünmeye başlar."],cel=[None,"Uzaklaştıkça küçük görünür.","Uzaklık görünen büyüklüğü etkiler.","Bu soru Dünya'nın küçülmesiyle ilgilidir; Güneş ile karşılaştırma gerekmez."],coz="Astronot Dünya'dan uzaklaştıkça Dünya daha küçük görünür.")
t(tip="kavram ayırt etme",kalip="bağlam",z="kolay",k="Selin şu cümleyi yazdı: “Güneş, Dünya etrafında her gün bir tur atar; bu yüzden gece ve gündüz oluşur.”\n\n**Selin'in cümlesindeki yanlışlık aşağıdakilerden hangisidir?**",
  s=["Gece ve gündüz, Dünya'nın kendi ekseni etrafında dönmesiyle oluşur; Güneş Dünya'nın etrafında dolanmaz.","Gece ve gündüz Ay'ın dolanmasıyla oluşur.","Güneş bir günde değil, bir yılda Dünya etrafında dolanır.","Cümlede yanlışlık yoktur."],cel=[None,"Ay gece-gündüzü oluşturmaz.","Güneş Dünya'nın çevresinde hiç dolanmaz.","Cümle yanlıştır."],coz="Güneş Dünya'nın çevresinde dolanmaz; gece-gündüz Dünya'nın dönmesiyle oluşur.")
t(tip="öncüllü yargı",kalip="öncüllü",z="zor",sira=True,dogru="II ve III",k="Güneş ve Ay ile ilgili şunlar söyleniyor:\n\nI. Güneş ile Ay'ın gerçek büyüklükleri birbirine eşittir.\nII. Güneş ile Ay gökyüzünde benzer büyüklükte görünür.\nIII. Güneş, Dünya'ya Ay'dan çok daha uzaktır.\n\n**Bunlardan hangileri doğrudur?**",
  s=ONC,cel=["I yanlıştır.","I yanlıştır.","I yanlıştır.",None],coz="Güneş çok daha büyüktür ama çok daha uzak olduğu için Ay ile benzer büyüklükte görünür.")
t(tip="neden-sonuç",kalip="bağlam",z="orta",k="Ay, Dünya'nın çevresinde dolanırken Dünya da Güneş'in çevresinde dolanır.\n\n**Bu nedenle bir yıl içinde Ay'ın hareketiyle ilgili aşağıdakilerden hangisi doğrudur?**",
  s=["Ay, Dünya ile birlikte Güneş'in çevresinde bir tur tamamlar.","Ay, Güneş'in çevresinde hiç hareket etmez.","Ay, bir yılda Dünya'nın çevresinde yalnızca bir tur atar.","Ay, Dünya'dan ayrılıp Güneş'e yaklaşır."],cel=[None,"Ay, Dünya ile birlikte hareket eder.","Yaklaşık 13 tur atar.","Ay, Dünya'nın çevresinde kalır."],coz="Ay, Dünya'ya eşlik ederek bir yılda Güneş'in çevresinde bir tur tamamlar.")
t(tip="karşılaştırma",kalip="bağlam",z="kolay",k="Bir öğrenci, Güneş ve Dünya'yı karşılaştırıyor.\n\n**Güneş'i Dünya'dan ayıran özellik aşağıdakilerden hangisidir?**",
  s=["Kendi ışığını ve ısısını üretmesi","Kendi ekseni etrafında dönmesi","Küre şeklinde olması","Uzayda bulunması"],cel=[None,"Dünya da döner.","Dünya da küre şeklindedir.","Dünya da uzaydadır."],coz="Güneş bir yıldızdır; ışık ve ısı üretir. Dünya üretmez.")
t(tip="model okuma",kalip="bağlam",z="orta",k="Bir öğrenci, Dünya'yı temsil eden topu lambanın etrafında bir tur dolaştırırken topu kendi etrafında 365 kez çevirmesi gerektiğini söyledi.\n\n**Öğrencinin bu açıklaması neyi doğru temsil eder?**",
  s=["Dünya'nın Güneş çevresindeki bir dolanması sırasında kendi ekseni etrafında yaklaşık 365 kez dönmesini","Ay'ın Dünya çevresinde 365 kez dolanmasını","Güneş'in Dünya çevresinde 365 kez dolanmasını","Dünya'nın bir günde 365 kez dönmesini"],cel=[None,"Top Dünya'yı temsil eder.","Güneş Dünya'nın çevresinde dolanmaz.","Dünya bir günde bir kez döner."],coz="Bir yıl yaklaşık 365 gündür; her gün bir dönüş yapılır.")
t(tip="tablo kodlama",kalip="görselli",z="kolay",g="G31",k="Tabloda K, L ve M gök cisimlerinin bazı özellikleri verilmiştir. Bu cisimler Güneş, Dünya ve Ay'dır.\n\n**K, L ve M aşağıdakilerin hangisinde doğru verilmiştir?**",
  s=["K: Güneş, L: Dünya, M: Ay","K: Dünya, L: Güneş, M: Ay","K: Ay, L: Dünya, M: Güneş","K: Güneş, L: Ay, M: Dünya"],cel=[None,"Işık üreten Güneş'tir.","Işık üreten Güneş'tir.","Güneş'in çevresinde dolanan Dünya'dır."],coz="Işık üreten K Güneş, K'nin çevresinde dolanan L Dünya, L'nin çevresinde dolanan M Ay'dır.")
t(tip="model değerlendirme",kalip="görselli",z="kolay",g="G32",k="Bir öğrenci Dünya ve Ay'ı görseldeki gibi eşit büyüklükte iki topla gösterdi.\n\n**Öğretmenin bu modelle ilgili uyarısı aşağıdakilerden hangisi olmalıdır?**",
  s=["Ay topu, Dünya topunun yaklaşık dörtte biri çapında olmalıdır.","Ay topu, Dünya topundan büyük olmalıdır.","İki top da Güneş'ten büyük olmalıdır.","Model doğrudur, değişiklik gerekmez."],cel=[None,"Ay, Dünya'dan küçüktür.","Güneş en büyüktür.","Büyüklük farkı gösterilmemiştir."],coz="Dünya'nın çapı Ay'ınkinin yaklaşık 4 katıdır.")
O=[]
def o(**k): O.append(k)
o(tip="model okuma",z="kolay",g="O1",k="Görselde Güneş, Dünya ve Ay'ın hareketlerini gösteren bir model K, L ve M harfleriyle verilmiştir.",
  p=[("K, L ve M'nin hangi gök cisimleri olduğunu yazınız.","K: Güneş, L: Dünya, M: Ay.",3,"İki doğru eşleştirme 2, bir doğru eşleştirme 1 puan."),("M'nin hareketlerini L ve K'ye göre açıklayınız.","M (Ay), L'nin (Dünya) çevresinde dolanır; L ile birlikte K'nin (Güneş) çevresinde de hareket eder.",3,"Yalnız Dünya çevresinde dolanma yazılırsa 2 puan.")])
o(tip="model değerlendirme",z="orta",g="O2",k="Bir öğrenci Güneş, Dünya ve Ay'ı görseldeki gibi aynı büyüklükte toplarla gösterdi.",
  p=[("Modeldeki eksikliği yazınız.","Gök cisimlerinin büyüklük farkı gösterilmemiştir.",2,"Kısmi puan yoktur."),("Dünya topunun çapı 4 cm ise Ay ve Güneş toplarının yaklaşık çaplarını hesaplayınız.","Ay: 1 cm; Güneş: 4 × 109 ≈ 436 cm.",4,"Biri doğruysa 2 puan.")])
o(tip="grafik yorumlama",z="orta",g="O3",k="Grafikte Güneş, Dünya ve Ay'ın çapları Dünya'nın çapı 1 kabul edilerek verilmiştir.",
  p=[("Güneş'in çapının Ay'ın çapının yaklaşık kaç katı olduğunu hesaplayınız.","109 ÷ 0,27 ≈ 400.",3,"İşlem kurulup sonuç hatalıysa 1 puan."),("Gökyüzünde Güneş ve Ay'ın benzer büyüklükte görünmesini açıklayınız.","Güneş, Ay'dan yaklaşık 400 kat büyük ama Dünya'ya yaklaşık 400 kat daha uzaktır.",4,"Yalnız “Güneş uzaktır” yazılırsa 2 puan.")])
o(tip="neden açıklama",z="zor",g="O4",k="Görselde gökyüzünde gözlenen Güneş ve Ay benzer büyüklükte görünmektedir.",
  p=[("Bir öğrenci “Güneş ve Ay aynı büyüklüktedir.” diyor. Bu ifadenin doğru olup olmadığını yazınız.","Yanlıştır.",1,"Kısmi puan yoktur."),("Gerekçenizi, uzaklık ve görünen büyüklük ilişkisini kullanarak açıklayınız.","Uzaktaki cisimler daha küçük görünür; Güneş çok büyük olmasına rağmen çok uzakta olduğu için Ay kadar görünür.",5,"İlişki yazılıp örnek ya da Güneş-Ay uygulaması yoksa 3 puan.")])
o(tip="tablo tamamlama",z="kolay",g="O5",k="Tabloda Güneş-Dünya-Ay sistemindeki üç hareket verilmiştir.",
  p=[("Tablodaki soru işaretli süreleri yazınız.","Dünya'nın dönmesi: 1 gün (24 saat); Dünya'nın dolanması: yaklaşık 365 gün; Ay'ın dolanması: yaklaşık 27,3 gün.",6,"Her doğru süre 2 puan."),("Bu hareketlerin kuzeyden bakıldığında yönünü yazınız.","Üçü de saat yönünün tersine.",2,"Kısmi puan yoktur.")])
o(tip="hata düzeltme",z="orta",g="O6",k="Bir öğrenci kuzeyden bakılarak çizdiği modelde dolanma yönlerini görseldeki gibi gösterdi.",
  p=[("Modeldeki hatayı yazınız.","Dünya'nın Güneş etrafındaki dolanma yönü saat yönünde çizilmiştir.",3,"Yalnız “yön yanlış” yazılıp hangi hareket belirtilmezse 1 puan."),("Doğru yönü yazınız.","Saat yönünün tersine.",2,"Kısmi puan yoktur.")])
o(tip="model tasarımı",z="zor",g="O7",k="Bir öğrencinin elinde tablodaki malzemeler var.",
  p=[("Bu malzemelerden hangisini hangi gök cismi için kullanmalıdır? Yazınız.","Futbol topu: Güneş, bilye: Dünya, boncuk: Ay.",3,"İki doğru eşleştirme 2 puan."),("Modelin gerçek büyüklük oranlarına uyup uymadığını hesaplayarak yazınız.","Uymaz; bilye 1,5 cm ise Güneş yaklaşık 160 cm olmalı. Ay yaklaşık 0,4 cm olmalı; boncuk buna yakındır.",4,"Yalnız Güneş için hesap yapılırsa 3 puan.")])
o(tip="süre hesaplama",z="orta",k="Dünya, Güneş etrafındaki bir turunu yaklaşık 365 günde, Ay ise Dünya etrafındaki bir turunu yaklaşık 27 günde tamamlar.",
  p=[("Dünya Güneş etrafında bir tur dolanırken Ay'ın Dünya etrafında yaklaşık kaç tur attığını hesaplayınız.","365 ÷ 27 ≈ 13,5; yaklaşık 13 tur.",3,"İşlem doğru kurulup sonuç hatalıysa 1 puan."),("Bu sürede Dünya'nın kendi ekseni etrafında kaç kez döndüğünü yazınız.","Yaklaşık 365 kez.",2,"Kısmi puan yoktur.")])
o(tip="kavram",z="kolay",k="Güneş, Dünya ve Ay'ın büyüklükleri karşılaştırılacaktır.",
  p=[("Bu gök cisimlerini büyükten küçüğe sıralayınız.","Güneş, Dünya, Ay.",2,"Kısmi puan yoktur."),("Dünya'nın çapının Ay'ın çapının yaklaşık kaç katı olduğunu yazınız.","Yaklaşık 4 katı.",2,"Kısmi puan yoktur."),("Dünya'nın hacminin Ay'ın hacminin yaklaşık kaç katı olduğunu yazınız.","Yaklaşık 50 katı.",2,"Kısmi puan yoktur.")])
o(tip="etkinlik tasarımı",z="zor",k="Sınıfta üç öğrenci Güneş, Dünya ve Ay'ı canlandıracaktır.",
  p=[("Her öğrencinin nasıl hareket etmesi gerektiğini yazınız.","Güneş ortada kendi etrafında yavaşça döner; Dünya, Güneş'in çevresinde saat yönünün tersine dolanırken kendi etrafında döner; Ay, Dünya'nın çevresinde yüzü hep Dünya'ya dönük dolanır.",6,"Her doğru hareket tarifi 2 puan."),("Bu canlandırmanın büyüklükleri göstermedeki sınırlılığını yazınız.","Öğrenciler benzer boydadır; gerçek büyüklük farkı gösterilemez.",2,"Kısmi puan yoktur.")])
o(tip="çıkarım",z="orta",k="Bir öğrenci, “Ay'ı Dünya'dan bir yıl boyunca gözlesem Ay'ın Güneş etrafında da dolandığını anlayabilir miyim?” diye soruyor.",
  p=[("Ay'ın Güneş etrafında hareket edip etmediğini yazınız.","Eder; Dünya ile birlikte Güneş etrafında dolanır.",3,"Yalnız “eder” yazılırsa 1 puan."),("Bu hareketin Dünya'dan doğrudan gözlemlenmesinin neden zor olduğunu açıklayınız.","Gözlemci de Dünya ile birlikte hareket ettiği için Ay'ın Güneş etrafındaki hareketi fark edilmez.",4,"Akla yatkın ama eksik açıklama 2 puan.")])
o(tip="yön",z="kolay",k="Güneş-Dünya-Ay sisteminde hareketler kuzeyden bakılarak inceleniyor.",
  p=[("Dünya'nın Güneş etrafındaki dolanma yönünü yazınız.","Saat yönünün tersine.",2,"Kısmi puan yoktur."),("Ay'ın Dünya etrafındaki dolanma yönünü yazınız.","Saat yönünün tersine.",2,"Kısmi puan yoktur."),("Dünya'nın kendi ekseni etrafında dönme yönünü yazınız.","Saat yönünün tersine (batıdan doğuya).",2,"Kısmi puan yoktur.")])
o(tip="oran",z="zor",k="Dünya ile Ay arasındaki uzaklık yaklaşık 384 000 km, Dünya ile Güneş arasındaki uzaklık yaklaşık 150 000 000 km'dir.",
  p=[("Güneş'in Dünya'ya, Ay'dan yaklaşık kaç kat daha uzak olduğunu hesaplayınız.","150 000 000 ÷ 384 000 ≈ 390; yaklaşık 400 kat.",3,"İşlem doğru, sonuç yuvarlanmamış ya da küçük hatalıysa 2 puan."),("Okul bahçesinde Dünya-Ay uzaklığı 50 cm ile gösterilirse Dünya-Güneş uzaklığının yaklaşık kaç metre olacağını hesaplayınız.","50 × 390 = 19 500 cm ≈ 195 m (yaklaşık 200 m).",4,"İşlem doğru, birim çevirisi yapılmazsa 2 puan.")])
o(tip="iddia",z="orta",k="Bir öğrenci, “Güneş, Dünya'nın etrafında döndüğü için gece ve gündüz oluşur.” diyor.",
  p=[("İddiadaki yanlışlığı yazınız.","Güneş, Dünya'nın etrafında dolanmaz.",2,"Kısmi puan yoktur."),("Gece ve gündüzün gerçek nedenini yazınız.","Dünya'nın kendi ekseni etrafında dönmesi.",3,"Yalnız “Dünya'nın hareketi” yazılırsa 1 puan.")])
o(tip="model yenileme",z="zor",k="Bir öğrenci önce Ay'ı Güneş'in çevresinde, Dünya'dan bağımsız dolaştıran bir model yaptı. Sonra Ay'ın Dünya'nın doğal uydusu olduğunu öğrendi.",
  p=[("Öğrencinin ilk modelindeki hatayı yazınız.","Ay, Güneş'in çevresinde Dünya'dan bağımsız dolanmaz.",2,"Kısmi puan yoktur."),("Modelini yeni bilgiye göre nasıl değiştirmesi gerektiğini açıklayınız.","Ay'ı Dünya'nın çevresinde dolaştırmalı ve Dünya ile birlikte Güneş'in çevresinde hareket ettirmelidir.",4,"Yalnız Ay'ı Dünya çevresinde dolaştırma yazılırsa 3 puan.")])
