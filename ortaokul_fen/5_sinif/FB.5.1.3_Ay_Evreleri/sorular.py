KOD="FB.5.1.3"; AD="Ay'ın evrelerini temsil eden bilimsel model"
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(__file__),"../../_arac")); from ciz import *
def model_oda(kisi_aci=None,top=[("1",180),("2",270),("3",0),("4",90)]):
    def f(ax):
        bos(ax,(-3.2,1.7),(-1.5,1.5)); ax.add_patch(Rectangle((-3.1,-.3),.5,.6,fc="#ffe680",ec="k")); ax.text(-2.85,-.55,"Lamba",ha="center",fontsize=8)
        ax.add_patch(Circle((0,0),.2,fc="#f2c9a0",ec="k")); ax.text(0,-.38,"Öğrenci",ha="center",fontsize=8)
        for ad,a in top:
            r=np.radians(a); x,y=1.1*np.cos(r),1.1*np.sin(r); ax.add_patch(Circle((x,y),.13,fc="#1b1b1b",ec="#555")); ax.add_patch(Wedge((x,y),.13,90,270,fc="#fff",ec="#555"))
            ax.text(1.42*np.cos(r),1.42*np.sin(r),ad,ha="center",va="center",fontsize=11,weight="bold")
    return (f,(5,3))
def takvim(gunler,isimler):
    def f(ax):
        n=len(gunler); bos(ax,(0,n*1.3),(-1.2,1))
        for i,(g,a) in enumerate(zip(gunler,isimler)):
            if a=="?": ax.add_patch(Circle((.65+i*1.3,0),.5,fc="w",ec="k",ls="--")); ax.text(.65+i*1.3,0,"?",ha="center",va="center",fontsize=16)
            else: fr,s=EV[a]; evre_ciz(ax,.65+i*1.3,0,.5,fr,s)
            ax.text(.65+i*1.3,-.85,g,ha="center",fontsize=9)
    return (f,(1.2*len(gunler)+.6,1.9))
def oran_grafik(gun,oran,yl="Görünen aydınlık kısım (%)"):
    def f(ax):
        ax.plot(gun,oran,"-o",c="#d49b00"); ax.set_xlabel("Gün"); ax.set_ylabel(yl); ax.set_ylim(-5,105); ax.grid(alpha=.3); ax.spines[["top","right"]].set_visible(False)
    return (f,(5.2,3))
A8=["yeni ay","hilal","ilk dördün","şişkin ay (büyüyen)","dolunay","şişkin ay (küçülen)","son dördün","hilal (küçülen)"]
CIZ={
 "G01":evre_dizi(["ilk dördün","dolunay","son dördün"],["K","L","M"]),
 "G02":evre_yorunge([("1",180),("2",270),("3",0),("4",90)]),
 "G03":takvim(["1 Ekim","8 Ekim","15 Ekim","22 Ekim"],["yeni ay","ilk dördün","?","son dördün"]),
 "G04":oran_grafik([0,4,7,11,15,18,22,26,29],[0,25,50,75,100,75,50,25,0]),
 "G05":model_oda(),
 "G06":evre_dizi(["hilal","şişkin ay (büyüyen)","hilal (küçülen)","şişkin ay (küçülen)"],["P","R","S","T"]),
 "G07":evre_yorunge([("K",225),("L",315),("M",45),("N",135)]),
 "G08":takvim(["3 Mart","?","17 Mart"],["dolunay","?","yeni ay"]),
 "G09":evre_dizi(["dolunay"],["?"]),
 "G10":tablo(["Gün","Gözlenen evre"],[["1","Yeni ay"],["8","İlk dördün"],["15","Dolunay"],["22","Son dördün"],["29","?"]],gen=(4.4,2.4)),
 "G11":evre_dizi(["son dördün","hilal (küçülen)","yeni ay"],["1","2","3"]),
 "G12":oran_grafik([1,8,15,22],[50,100,50,0]),
 "G13":model_oda(top=[("A",0)]),
 "G14":evre_yorunge([("X",180),("Y",0)]),
 "G15":evre_dizi(["ilk dördün","son dördün"],["Can'ın çizimi","Ada'nın çizimi"]),
 "G16":cubuk(["1. hafta","2. hafta","3. hafta","4. hafta"],[50,100,50,0],"Hafta sonundaki görünen aydınlık (%)",renk="#d49b00"),
 "G17":takvim(["1. gözlem","2. gözlem","3. gözlem","4. gözlem"],["hilal","?","?","dolunay"]),
 "G18":evre_dizi(["yeni ay","ilk dördün","dolunay","son dördün"],["I","II","III","IV"]),
 "G19":evre_yorunge([("1",270),("2",90)]),
 "G20":tablo(["Öğrenci","Modeldeki hata"],[["Ece","Topun yarısını karartmamış, hep tamamı aydınlık"],["Efe","Lambayı hareket ettirmiş, topu sabit tutmuş"]],gen=(5.8,1.4)),
 "G21":oran_grafik([0,7,15,22,29],[100,50,0,50,100]),
 "G22":evre_dizi(["hilal","hilal (küçülen)"],["Gözlem 1","Gözlem 2"]),
 "G23":model_oda(top=[("1",180),("2",0)]),
 "G24":takvim(["5. gün","12. gün","19. gün","26. gün"],["hilal","şişkin ay (büyüyen)","şişkin ay (küçülen)","hilal (küçülen)"]),
 "G25":evre_yorunge([("K",270)]),
 "G26":tablo(["Ana evre","Ay'ın konumu"],[["Yeni ay","Güneş ile Dünya arasında"],["Dolunay","?"]],gen=(5,1.4)),
 "G27":evre_dizi(["şişkin ay (büyüyen)"],["?"]),
 "G28":evre_dizi(A8,[str(i+1) for i in range(8)]),
 "G29":takvim(["2 Kasım","9 Kasım","16 Kasım"],["son dördün","yeni ay","?"]),
 "G30":evre_yorunge([("A",135),("B",315)]),
 "G31":oran_grafik([0,2,4,6,8,10,12,14],[100,96,85,69,50,33,17,5]),
 "O1":evre_yorunge([("1",180),("2",270),("3",0),("4",90)]),"O2":takvim(["1. gün","?","15. gün","?"],["yeni ay","?","dolunay","?"]),
 "O3":model_oda(),"O4":evre_dizi(["hilal","ilk dördün","şişkin ay (büyüyen)"],["K","L","M"]),"O5":oran_grafik([0,7,15,22,29],[0,50,100,50,0]),
 "O6":evre_dizi(["son dördün"],["Bu gece"]),"O7":evre_yorunge([("P",0),("R",90)]),"O8":tablo(["Gözlem","Evre"],[["1. gün","Dolunay"],["8. gün","?"],["15. gün","?"]],gen=(4,1.6)),
 "O9":evre_dizi(["ilk dördün","son dördün"],["X","Y"]),
}
ONC3=["Yalnız I","I ve II","II ve III","I, II ve III"]
T=[]
def t(**k): T.append(k)
t(tip="evre tanıma",kalip="görselli",z="kolay",g="G01",k="Görselde Ay'ın üç ana evresi K, L ve M harfleriyle gösterilmiştir.\n\n**K, L ve M evrelerinin adları aşağıdakilerin hangisinde doğru verilmiştir?**",
  s=["K: İlk dördün, L: Dolunay, M: Son dördün","K: Son dördün, L: Dolunay, M: İlk dördün","K: İlk dördün, L: Yeni ay, M: Son dördün","K: Hilal, L: Dolunay, M: Şişkin ay"],
  cel=[None,"İlk ve son dördün karıştırılmış.","Tamamı aydınlık olan dolunaydır.","Yarısı aydınlık olan dördündür."],coz="Sağ yarısı aydınlık ilk dördün, tamamı aydınlık dolunay, sol yarısı aydınlık son dördündür.")
t(tip="model okuma",kalip="görselli",z="orta",g="G02",k="Görselde Güneş ışınları, Dünya ve Ay'ın yörüngesindeki dört konumu kuzeyden bakılarak çizilmiştir.\n\n**Ay hangi konumdayken Dünya'dan dolunay olarak görülür?**",
  s=["3","1","2","4"],cel=[None,"1 konumu yeni aydır.","2 konumu ilk dördündür.","4 konumu son dördündür."],coz="Ay, Dünya'nın Güneş'e göre arka tarafındayken (3) aydınlık yüzünün tamamı Dünya'ya bakar; dolunay görülür.")
t(tip="takvim çıkarımı",kalip="görselli",z="kolay",g="G03",k="Görselde bir ayın bazı günlerinde gözlenen Ay evreleri verilmiştir. 15 Ekim'deki evre soru işaretiyle gösterilmiştir.\n\n**15 Ekim'de gözlenen evre aşağıdakilerden hangisidir?**",
  s=["Dolunay","Yeni ay","Hilal","Son dördün"],cel=[None,"Yeni ay 1 Ekim'dedir.","Hilal ilk dördünden önce gelir.","Son dördün 22 Ekim'dedir."],coz="İlk dördünden yaklaşık bir hafta sonra dolunay gelir.")
t(tip="grafik okuma",kalip="grafikli",z="orta",g="G04",k="Grafikte Ay'ın Dünya'dan görünen aydınlık kısmının günlere göre değişimi verilmiştir.\n\n**Grafiğe göre aşağıdakilerden hangisi doğrudur?**",
  s=["15. günde dolunay görülür.","7. günde yeni ay görülür.","Ay'ın görünen aydınlık kısmı hiç değişmez.","29. günde dolunay görülür."],cel=[None,"7. günde %50'dir; dördün evresidir.","Grafik değişimi göstermektedir.","29. günde %0'dır; yeni aydır."],coz="Görünen aydınlık kısım 15. günde %100'dür; bu dolunaydır.")
t(tip="model okuma",kalip="görselli",z="orta",g="G05",k="Bir öğrenci karanlık bir odada lamba, top ve kendi başını kullanarak Ay'ın evrelerini modellemektedir. Görselde topun dört konumu gösterilmiştir.\n\n**Bu modelde lamba, top ve öğrencinin başı sırasıyla neyi temsil eder?**",
  s=["Güneş, Ay, Dünya","Ay, Güneş, Dünya","Dünya, Ay, Güneş","Güneş, Dünya, Ay"],cel=[None,"Işık kaynağı Güneş'tir.","Lamba ışık kaynağıdır; Dünya ışık üretmez.","Gözlem Dünya'dan yapılır; baş Dünya'dır."],coz="Lamba ışık kaynağı Güneş'i, top Ay'ı, gözlem yapan baş Dünya'yı temsil eder.")
t(tip="sınıflandırma",kalip="görselli",z="orta",g="G06",k="Görselde Ay'ın dört ara evresi P, R, S ve T harfleriyle gösterilmiştir.\n\n**Bu evrelerden hangileri yeni aydan dolunaya giderken görülür?**",
  s=["P ve R","S ve T","P ve S","R ve T"],cel=[None,"Sol tarafı aydınlık olanlar dolunaydan sonra görülür.","S küçülen hilaldir.","T küçülen şişkin aydır."],coz="Kuzey Yarım Küre'den bakınca büyüyen evrelerde sağ taraf aydınlıktır: P (hilal) ve R (şişkin ay).")
t(tip="model okuma",kalip="görselli",z="zor",g="G07",k="Görselde Ay'ın yörüngesindeki K, L, M ve N konumları kuzeyden bakılarak çizilmiştir. Ay ok yönünde dolanmaktadır.\n\n**Ay hangi konumdayken Dünya'dan şişkin ay (büyüyen) evresinde görülür?**",
  s=["L","K","M","N"],cel=[None,"K'de hilal görülür.","M'de küçülen şişkin ay görülür.","N'de küçülen hilal görülür."],coz="Yeni ay (Güneş yönü) sonrası ok yönünde: K hilal, ilk dördün, L şişkin ay (büyüyen), dolunay, M şişkin ay (küçülen), son dördün, N hilal (küçülen).")
t(tip="takvim çıkarımı",kalip="görselli",z="orta",g="G08",k="Görselde 3 Mart'ta dolunay, 17 Mart'ta yeni ay gözlenmiştir.\n\n**10 Mart'ta gözlenen evre aşağıdakilerden hangisidir?**",
  s=["Son dördün","İlk dördün","Hilal","Dolunay"],cel=[None,"İlk dördün yeni aydan sonra gelir.","Hilal, dördün ile yeni ay arasındadır.","Dolunay 3 Mart'tadır."],coz="Dolunaydan yaklaşık bir hafta sonra son dördün gelir.")
t(tip="neden-sonuç",kalip="bağlam",z="orta",k="Selin, Ay'ın neden farklı şekillerde göründüğünü merak etti.\n\n**Ay'ın evrelerinin oluşmasının nedeni aşağıdakilerden hangisidir?**",
  s=["Ay, Dünya etrafında dolanırken Güneş'ten aydınlanan yarısının Dünya'dan farklı oranlarda görülmesi","Dünya'nın gölgesinin Ay'ın farklı kısımlarını her gece örtmesi","Ay'ın her gün kendi ışığını farklı miktarda üretmesi","Bulutların Ay'ın bir kısmını kapatması"],
  cel=[None,"Evreler gölgeyle oluşmaz.","Ay ışık üretmez.","Bulutlar evre oluşturmaz."],coz="Ay'ın her zaman yarısı aydınlıktır; dolanırken bu yarının Dünya'dan görülen kısmı değişir.")
t(tip="öncüllü yargı",kalip="öncüllü",z="orta",sira=True,dogru="I ve II",k="Ay'ın evreleri ile ilgili şu bilgiler veriliyor:\n\nI. Ay'ın her zaman yarısı Güneş tarafından aydınlatılır.\nII. Yeni ay evresinde Ay, Dünya'dan görülmez.\nIII. Dolunay evresinde Ay, Güneş ile Dünya'nın arasındadır.\n\n**Bu bilgilerden hangileri doğrudur?**",
  s=ONC3,cel=["II de doğrudur.",None,"I doğrudur, III yanlıştır.","III yanlıştır; dolunayda Dünya ortadadır."],coz="Ay'ın yarısı hep aydınlıktır; yeni ayda görülmez. Dolunayda Ay, Dünya'nın Güneş'e göre arka tarafındadır.")
t(tip="süre hesaplama",kalip="bağlam",z="kolay",k="Ay'ın evreleri yaklaşık 29,5 günde bir tekrarlanır ve bir ana evreden sonrakine yaklaşık 7 gün geçer.\n\n**Bugün ilk dördün gözlenen Ay'da yaklaşık 7 gün sonra hangi evre gözlenir?**",
  s=["Dolunay","Yeni ay","Son dördün","Hilal"],cel=[None,"Yeni ay ilk dördünden önce gelir.","Son dördün yaklaşık 14 gün sonradır.","Hilal ilk dördünden öncedir."],coz="Ana evreler sırası: yeni ay, ilk dördün, dolunay, son dördün. İlk dördünden 7 gün sonra dolunaydır.")
t(tip="eksik bilgi tamamlama",kalip="görselli",z="kolay",g="G10",k="Bir öğrenci, gözlemlediği ana evreleri tabloya kaydetti.\n\n**Tablodaki 29. gün için yazılması gereken evre aşağıdakilerden hangisidir?**",
  s=["Yeni ay","Dolunay","İlk dördün","Son dördün"],cel=[None,"Dolunay 15. gündedir.","İlk dördün 8. gündedir.","Son dördün 22. gündedir."],coz="Son dördünden yaklaşık 7 gün sonra yeniden yeni ay görülür.")
t(tip="sıralama",kalip="görselli",z="orta",g="G11",k="Görselde Ay'ın art arda gözlenen üç evresi 1, 2 ve 3 ile numaralandırılmıştır.\n\n**Gözlemlerin yapıldığı dönemle ilgili aşağıdakilerden hangisi doğrudur?**",
  s=["Dolunaydan sonraki, yeni aya doğru giden dönemdir.","Yeni aydan sonraki, dolunaya doğru giden dönemdir.","Görselde dolunay da gözlenmiştir.","Evreler ters sırayla çizilmiştir."],cel=[None,"Sol taraf aydınlıksa evre küçülmektedir.","Dolunay görselde yoktur.","Sıra son dördün, hilal, yeni ay şeklinde doğrudur."],coz="Son dördün, küçülen hilal ve yeni ay sırası dolunaydan yeni aya giden dönemdir.")
t(tip="grafik okuma",kalip="grafikli",z="orta",g="G12",k="Grafikte bir öğrencinin dört gözlem gününde kaydettiği görünen aydınlık oranları verilmiştir.\n\n**Öğrencinin 22. gün gözlemiyle ilgili aşağıdakilerden hangisi doğrudur?**",
  s=["Ay'ı göremez; yeni ay evresidir.","Ay'ın tamamını aydınlık görür.","Ay'ın yarısını aydınlık görür.","Ay'ı kırmızı görür."],cel=[None,"%100 değil %0'dır.","%50 değil %0'dır.","Grafikte renkle ilgili bilgi yoktur."],coz="22. günde görünen aydınlık %0'dır; yeni ay evresidir.")
t(tip="model yorumlama",kalip="görselli",z="orta",g="G13",k="Bir öğrenci, lamba ile top arasındaki konumu görseldeki gibi ayarladı. Top, öğrencinin arkasında ve lambanın tam tersindedir; öğrencinin başı ışığı engellemiyor.\n\n**Öğrenci topa baktığında topu nasıl görür ve bu durum hangi evreyi temsil eder?**",
  s=["Topun aydınlık yüzünün tamamını görür; dolunay","Topun karanlık yüzünü görür; yeni ay","Topun yarısını aydınlık görür; ilk dördün","Topun yarısını aydınlık görür; son dördün"],cel=[None,"Yeni ayda top lamba ile öğrenci arasındadır.","Dördünde top yandadır.","Dördünde top yandadır."],coz="Top öğrencinin arkasında, lambanın tersindeyken aydınlık yüz tamamen öğrenciye bakar: dolunay.")
t(tip="konum karşılaştırma",kalip="görselli",z="orta",g="G14",k="Görselde Ay'ın yörüngesindeki X ve Y konumları gösterilmiştir.\n\n**Ay X ve Y konumlarındayken Dünya'dan görülen evreler aşağıdakilerin hangisinde doğru verilmiştir?**",
  s=["X: Yeni ay, Y: Dolunay","X: Dolunay, Y: Yeni ay","X: İlk dördün, Y: Son dördün","X: Yeni ay, Y: İlk dördün"],cel=[None,"Güneş'e yakın olan X'tir; aydınlık yüz Dünya'ya bakmaz.","X ve Y yanda değildir.","Y, Dünya'nın arka tarafındadır."],coz="X, Güneş ile Dünya arasında: yeni ay. Y, Dünya'nın arkasında: dolunay.")
t(tip="hata bulma",kalip="görselli",z="orta",g="G15",k="Öğretmen, Can ve Ada'dan ilk dördün evresini çizmelerini istedi. Kuzey Yarım Küre'de yaşayan öğrencilerin çizimleri görselde verilmiştir.\n\n**Çizimlerle ilgili aşağıdakilerden hangisi doğrudur?**",
  s=["Can'ın çizimi doğrudur; Ada son dördünü çizmiştir.","Ada'nın çizimi doğrudur; Can son dördünü çizmiştir.","İki çizim de doğrudur.","İki çizim de yeni aydır."],cel=[None,"İlk dördünde sağ yarı aydınlıktır.","Çizimler farklı evrelerdir.","İki çizimde de yarı aydınlıktır."],coz="Kuzey Yarım Küre'den ilk dördünde sağ yarı aydınlık görülür; Can doğrudur.")
t(tip="grafik okuma",kalip="grafikli",z="kolay",g="G16",k="Grafikte dört haftalık gözlem süresince her hafta sonunda Ay'ın görünen aydınlık oranı verilmiştir.\n\n**Hangi hafta sonunda dolunay gözlenmiştir?**",
  s=["2. hafta","1. hafta","3. hafta","4. hafta"],cel=[None,"%50 dördündür.","%50 dördündür.","%0 yeni aydır."],coz="Görünen aydınlık %100 olduğunda dolunaydır: 2. hafta.")
t(tip="öncüllü yargı",kalip="öncüllü",z="zor",sira=True,dogru="I, II ve III",k="Ay'ın evreleri modeli ile ilgili şunlar söyleniyor:\n\nI. Modelde top döndükçe topun aydınlık yarısı hep lambaya bakar.\nII. Gözlemcinin gördüğü aydınlık kısım, topun konumuna göre değişir.\nIII. Top, lamba ile gözlemcinin arasındayken gözlemci topun aydınlık kısmını göremez.\n\n**Bunlardan hangileri doğrudur?**",
  s=ONC3,cel=["II ve III de doğrudur.","III de doğrudur.","I de doğrudur.",None],coz="Aydınlık yarı hep ışık kaynağına bakar; gözlemcinin gördüğü oran konuma göre değişir; arada iken yeni ay gibi görünmez.")
t(tip="model yenileme",kalip="bağlam",z="zor",k="Defne, evre modelinde lambayı topun yanına, topu da kendi başı ile lamba arasına koydu. Bu durumda topun karanlık yüzünü gördü. Sonra öğretmeni, gerçekte Ay'ın Dünya etrafında dolandığını ve evrelerin değişmesi için Ay'ın konumunun değişmesi gerektiğini hatırlattı.\n\n**Defne, modelini bu yeni bilgiye göre nasıl yenilemelidir?**",
  s=["Lambayı sabit tutup topu başının etrafında dolaştırmalıdır.","Topu sabit tutup lambayı odada dolaştırmalıdır.","Topu ve lambayı aynı yerde tutup yalnız kendisi dönmelidir.","Lambayı söndürüp topu el feneriyle aydınlatmalıdır."],cel=[None,"Güneş, Ay'ın etrafında dolanmaz.","Ay'ın konumu değişmezse evreler oluşmaz.","Işık kaynağı sabit tek kaynak olmalıdır."],coz="Güneş sabit, Ay Dünya etrafında dolanır. Model buna göre kurulmalıdır.")
t(tip="karar verme",kalip="bağlam",z="kolay",k="Okulun astronomi kulübü, Ay'ın yüzeyini teleskopla en parlak hâliyle gözlemlemek için bir gece seçecek.\n\n**Kulüp hangi evrenin olduğu geceyi seçmelidir?**",
  s=["Dolunay","Yeni ay","Hilal","İlk dördün"],cel=[None,"Yeni ayda Ay görülmez.","Hilalde yalnız ince bir kısım görülür.","İlk dördünde yarısı görülür."],coz="Dolunayda Dünya'ya bakan yüzün tamamı aydınlıktır.")
t(tip="takvim çıkarımı",kalip="görselli",z="zor",g="G17",k="Görselde art arda dört gecede yapılan gözlemler verilmiş, ikisi soru işaretiyle gösterilmiştir. Gözlemler arasında yaklaşık eşit süre geçmiştir.\n\n**Soru işaretli iki gözlemde görülen evreler sırasıyla aşağıdakilerden hangisidir?**",
  s=["İlk dördün, şişkin ay","Şişkin ay, ilk dördün","Hilal, ilk dördün","Son dördün, şişkin ay"],cel=[None,"Sıra ters verilmiş.","Hilal başlangıçta zaten gözlenmiş.","Son dördün dolunaydan sonra gelir."],coz="Hilal ile dolunay arasında sırasıyla ilk dördün ve büyüyen şişkin ay gözlenir.")
t(tip="eşleştirme",kalip="görselli",z="orta",g="G18",k="Görselde dört ana evre I, II, III ve IV ile gösterilmiştir. Ay'ın konumları ise şöyledir:\n\na) Güneş ile Dünya arasında\nb) Dünya'nın Güneş'e göre arka tarafında\nc) Dünya'nın yanında, yeni aydan bir hafta sonra\nd) Dünya'nın yanında, dolunaydan bir hafta sonra\n\n**Evreler ile konumların doğru eşleştirilmesi aşağıdakilerden hangisidir?**",
  s=["I-a, II-c, III-b, IV-d","I-b, II-c, III-a, IV-d","I-a, II-d, III-b, IV-c","I-c, II-a, III-d, IV-b"],cel=[None,"Yeni ay ile dolunay karıştırılmış.","İlk ve son dördün karıştırılmış.","Ana evreler karıştırılmış."],coz="Yeni ay (I) a, ilk dördün (II) c, dolunay (III) b, son dördün (IV) d.")
t(tip="model okuma",kalip="görselli",z="orta",g="G19",k="Görselde Ay'ın yörüngesindeki 1 ve 2 konumları gösterilmiştir. Ay ok yönünde dolanmaktadır.\n\n**Ay 1 ve 2 konumlarındayken görülen evreler aşağıdakilerin hangisinde doğru verilmiştir?**",
  s=["1: İlk dördün, 2: Son dördün","1: Son dördün, 2: İlk dördün","1: Dolunay, 2: Yeni ay","1: Hilal, 2: Şişkin ay"],cel=[None,"Dolanma yönü ters düşünülmüş.","1 ve 2 yandadır; dördün evreleridir.","Yan konumlarda yarı aydınlık görünür."],coz="Yeni aydan (Güneş tarafı) ok yönünde çeyrek tur sonra 1: ilk dördün; dolunaydan çeyrek tur sonra 2: son dördün.")
t(tip="hata bulma",kalip="görselli",z="orta",g="G20",k="Öğretmen, iki öğrencinin evre modelindeki hataları tabloya yazdı.\n\n**Bu hataların düzeltilmesi için yapılması gerekenler aşağıdakilerin hangisinde doğru verilmiştir?**",
  s=["Ece topun yalnız ışık alan yarısını aydınlık göstermeli; Efe lambayı sabit tutup topu dolaştırmalıdır.","Ece topun tamamını boyamalı; Efe topu da lambayla birlikte dolaştırmalıdır.","Ece lambayı söndürmeli; Efe topu sabit tutmaya devam etmelidir.","Ece topu küçültmeli; Efe lambayı büyütmelidir."],cel=[None,"Ay'ın yalnız yarısı aydınlıktır; Güneş dolanmaz.","Işık olmadan evre gözlenmez; Ay dolanmalıdır.","Büyüklük hatayı düzeltmez."],coz="Ay'ın her an yarısı aydınlıktır ve Ay, sabit Güneş'e göre Dünya etrafında dolanır.")
t(tip="grafik okuma",kalip="grafikli",z="zor",g="G21",k="Grafikte bir gözlemcinin 29 gün boyunca kaydettiği görünen aydınlık oranları verilmiştir.\n\n**Gözlem hangi evreyle başlamıştır ve 7. gün hangi evre görülmüştür?**",
  s=["Dolunay ile başlamış; 7. gün son dördün","Yeni ay ile başlamış; 7. gün ilk dördün","Dolunay ile başlamış; 7. gün ilk dördün","Yeni ay ile başlamış; 7. gün son dördün"],cel=[None,"Başlangıçta %100'dür.","Dolunaydan sonraki dördün son dördündür.","Başlangıç %100'dür."],coz="0. gün %100: dolunay. Aydınlık azalırken %50: son dördün.")
t(tip="karşılaştırma",kalip="görselli",z="orta",g="G22",k="Görselde iki farklı gözlemde görülen hilaller verilmiştir.\n\n**Bu gözlemlerle ilgili aşağıdakilerden hangisi doğrudur?**",
  s=["1. gözlemden sonra Ay'ın görünen aydınlık kısmı artar, 2. gözlemden sonra azalır.","İki gözlemden sonra da aydınlık kısım artar.","İki gözlem aynı evredir, fark yoktur.","2. gözlemden sonra dolunay görülür."],cel=[None,"Sol tarafı aydınlık hilal küçülür.","Aydınlık taraflar farklıdır.","2. gözlemden sonra yeni ay gelir."],coz="Sağ tarafı aydınlık hilal büyüyen, sol tarafı aydınlık hilal küçülen evredir.")
t(tip="model okuma",kalip="görselli",z="kolay",g="G23",k="Bir öğrenci, evre modelinde topu iki farklı konuma (1 ve 2) yerleştirdi.\n\n**Top hangi konumdayken öğrenci topun aydınlık kısmını hiç göremez?**",
  s=["1","2","İkisinde de görür","İkisinde de göremez"],cel=[None,"2'de aydınlık yüz öğrenciye bakar.","1'de aydınlık yüz lambaya bakar, öğrenciye bakmaz.","2'de görür."],coz="1 konumunda top lamba ile öğrenci arasındadır; aydınlık yüz lambaya bakar, yeni ay gibi görünür.")
t(tip="takvim çıkarımı",kalip="görselli",z="zor",g="G24",k="Görselde bir ay içinde dört gözlem gününde görülen ara evreler verilmiştir.\n\n**Bu gözlem dönemi ile ilgili aşağıdakilerden hangisi kesinlikle doğrudur?**",
  s=["12. gün ile 19. gün arasında dolunay gözlenmiştir.","5. günden önce son dördün gözlenmiştir.","26. günden birkaç gün sonra dolunay gözlenecektir.","19. gün ile 26. gün arasında ilk dördün gözlenmiştir."],cel=[None,"5. günden önceki ana evre yeni aydır.","26. günden sonra önce yeni ay gelir.","Bu aralıkta son dördün gözlenir."],coz="Büyüyen şişkin aydan küçülen şişkin aya geçerken dolunay gözlenir.")
t(tip="kavram tanımlama",kalip="bağlam",z="kolay",k="Ay'ın Dünya'dan bakıldığında farklı şekillerde görünmesine özel bir ad verilir.\n\n**Bu farklı görünüşlerin adı aşağıdakilerden hangisidir?**",
  s=["Ay'ın evreleri","Ay tutulması","Güneş tutulması","Mevsimler"],cel=[None,"Tutulma gölgeyle olur.","Güneş tutulması farklı bir olaydır.","Mevsimler Dünya'nın hareketiyle ilgilidir."],coz="Ay'ın farklı görünüşlerine evre denir.")
t(tip="konum tahmini",kalip="görselli",z="zor",g="G25",k="Görselde Ay'ın yörüngede K konumunda olduğu gösterilmiştir. Ay ok yönünde dolanmaktadır.\n\n**Ay'ın K konumundan sonraki yaklaşık bir hafta içinde Dünya'dan görülen aydınlık kısmı nasıl değişir?**",
  s=["Artar ve dolunaya ulaşır.","Azalır ve yeni aya ulaşır.","Değişmez.","Önce azalır sonra artar."],cel=[None,"K ilk dördündür; sonrası büyür.","Ay hep dolanır; görünen değişir.","Bir hafta içinde yalnız artar."],coz="K, ilk dördün konumudur. Bir hafta sonra Ay Dünya'nın arka tarafına gelir: dolunay.")
t(tip="eksik bilgi tamamlama",kalip="görselli",z="orta",g="G26",k="Bir öğrenci, ana evrelerde Ay'ın konumunu tabloya yazıyor.\n\n**Tablodaki soru işaretli yere yazılması gereken ifade aşağıdakilerden hangisidir?**",
  s=["Dünya'nın Güneş'e göre arka tarafında","Güneş ile Dünya arasında","Güneş'in arka tarafında","Dünya'nın tam üstünde, yörüngenin dışında"],cel=[None,"Bu yeni ayın konumudur.","Ay, Güneş'in arkasına geçmez.","Ay yörüngesinden çıkmaz."],coz="Dolunayda Ay, Dünya'nın Güneş'e göre arka tarafındadır.")
t(tip="sayısal çıkarım",kalip="bağlam",z="zor",k="Bir öğrenci 2 Ocak'ta yeni ay gözledi. Ay'ın evreleri yaklaşık 29,5 günde bir tekrarlanır.\n\n**Öğrenci bir sonraki yeni ayı yaklaşık hangi tarihte gözler?**",
  s=["31 Ocak","9 Ocak","16 Ocak","2 Mart"],cel=[None,"Bir hafta sonra ilk dördündür.","Yaklaşık iki hafta sonra dolunaydır.","İki tam devir sayılmış."],coz="2 + 29,5 ≈ 31; bir sonraki yeni ay yaklaşık 31 Ocak'tadır.")
t(tip="evre tanıma",kalip="görselli",z="kolay",g="G27",k="Kuzey Yarım Küre'de yaşayan Mina, bir akşam Ay'ı görseldeki gibi gözledi.\n\n**Mina'nın gözlediği evre aşağıdakilerden hangisidir?**",
  s=["Şişkin ay (büyüyen)","Hilal (büyüyen)","Son dördün","Yeni ay"],cel=[None,"Hilalde ince bir kısım aydınlıktır.","Son dördünde sol yarı aydınlıktır.","Yeni ayda Ay görülmez."],coz="Yarıdan fazlası aydınlık ve sağ taraf aydınlıktır: büyüyen şişkin ay.")
t(tip="sıralama",kalip="görselli",z="orta",g="G28",k="Görselde Ay'ın sekiz evresi 1'den 8'e numaralandırılmıştır.\n\n**Yeni aydan başlayarak bir sonraki yeni aya kadar evrelerin doğru sırası aşağıdakilerden hangisidir?**",
  s=["1, 2, 3, 4, 5, 6, 7, 8","1, 8, 7, 6, 5, 4, 3, 2","5, 4, 3, 2, 1, 8, 7, 6","1, 3, 5, 7, 2, 4, 6, 8"],cel=[None,"Sıra ters izlenmiş.","Dolunaydan başlanmış ve ters gidilmiş.","Ana ve ara evreler ayrı sıralanmış."],coz="Yeni ay, hilal, ilk dördün, şişkin ay, dolunay, şişkin ay, son dördün, hilal sırası 1'den 8'e verilmiştir.")
t(tip="takvim çıkarımı",kalip="görselli",z="kolay",g="G29",k="Görselde 2 Kasım'da son dördün, 9 Kasım'da yeni ay gözlenmiştir.\n\n**16 Kasım'da gözlenecek evre aşağıdakilerden hangisidir?**",
  s=["İlk dördün","Dolunay","Son dördün","Hilal (küçülen)"],cel=[None,"Dolunay yeni aydan yaklaşık iki hafta sonradır.","Son dördün yaklaşık üç hafta sonradır.","Küçülen hilal yeni aydan öncedir."],coz="Yeni aydan yaklaşık bir hafta sonra ilk dördün görülür.")
t(tip="model okuma",kalip="görselli",z="zor",g="G30",k="Görselde Ay'ın yörüngesindeki A ve B konumları gösterilmiştir. Ay ok yönünde dolanmaktadır.\n\n**Ay A ve B konumlarındayken Dünya'dan görülen evreler aşağıdakilerden hangisidir?**",
  s=["A: Hilal (küçülen), B: Şişkin ay (büyüyen)","A: Hilal (büyüyen), B: Şişkin ay (küçülen)","A: Şişkin ay (küçülen), B: Hilal (büyüyen)","A: Son dördün, B: İlk dördün"],cel=[None,"Dolanma yönü ters düşünülmüş.","Güneş'e yakın konum hilal, uzak konum şişkin aydır.","A ve B yanda değil, çaprazdadır."],coz="A, son dördün ile yeni ay arasında: küçülen hilal. B, ilk dördün ile dolunay arasında: büyüyen şişkin ay.")
t(tip="grafik okuma",kalip="grafikli",z="zor",g="G31",k="Grafikte iki hafta boyunca Ay'ın görünen aydınlık oranı verilmiştir.\n\n**Grafiğe göre aşağıdakilerden hangisi kesinlikle söylenebilir?**",
  s=["Gözlem dolunayla başlamış ve yeni aya yaklaşılmıştır.","Gözlem yeni ayla başlamıştır.","8. günde dolunay görülmüştür.","Aydınlık oranı iki hafta boyunca artmıştır."],cel=[None,"0. günde %100'dür.","8. günde %50'dir.","Oran azalmıştır."],coz="Başlangıçta %100 (dolunay), sonra azalarak %5'e inmiştir; yeni aya yaklaşılmıştır.")
t(tip="uzun şıklı yorum",kalip="uzun şıklı",z="zor",k="Kerem, “Ay'ın evreleri Dünya'nın gölgesi Ay'ın üzerine düştüğü için oluşur.” diyor.\n\n**Kerem'in görüşünü en iyi çürüten kanıt aşağıdakilerden hangisidir?**",
  s=["Hilal evresinde Ay, Güneş ile aynı tarafta görülür; bu konumda Dünya'nın gölgesi Ay'ın üzerine düşemez.","Ay'ın kendi ışığı olmadığı için gölge oluşamaz ve bu yüzden evreler görülmez.","Dolunayda Ay'ın tamamı aydınlık olduğundan Dünya'nın gölgesi hiçbir zaman Ay'a ulaşamaz.","Ay, Dünya'dan çok uzak olduğu için Dünya'nın gölgesi Ay'a kadar uzanamaz."],
  cel=[None,"Bu ifade evreleri açıklamaz ve yanlıştır.","Ay tutulmasında gölge dolunayda Ay'a ulaşır.","Ay tutulmasında gölge Ay'a ulaşır."],coz="Dünya'nın gölgesi Güneş'in tersine düşer. Hilalde Ay Güneş tarafındadır; gölge orada olamaz.")
t(tip="öncüllü yargı",kalip="öncüllü",z="orta",sira=True,dogru="Yalnız I",k="Ay ile ilgili şu gözlemler yapılmıştır:\n\nI. İlk dördünde Ay'ın Dünya'ya bakan yüzünün yarısı aydınlık görülür.\nII. Son dördünden bir hafta sonra dolunay görülür.\nIII. Dolunaydan bir hafta sonra yeni ay görülür.\n\n**Bu gözlemlerden hangileri doğrudur?**",
  s=ONC3,cel=[None,"II yanlıştır; son dördünden sonra yeni ay gelir.","II ve III yanlıştır.","II ve III yanlıştır."],coz="Yalnız I doğrudur. Son dördünden sonra yeni ay, dolunaydan sonra son dördün gelir.")
t(tip="uzun şıklı yorum",kalip="uzun şıklı",z="orta",k="Nehir, evre modelinde topu lambaya göre farklı yerlere koydu ve her seferinde ne gördüğünü yazdı.\n\n**Nehir'in notlarından hangisi bilimsel olarak doğrudur?**",
  s=["Top benim arkamda ve lambanın tersindeyken topun bana bakan yüzünün tamamı aydınlıktı.","Top lamba ile benim aramdayken topun bana bakan yüzünün tamamı aydınlıktı.","Top hangi konumda olursa olsun topun bana bakan yüzünün yarısı aydınlıktı.","Top yanımdayken topu hiç göremedim, çünkü ışık ona ulaşmıyordu."],cel=[None,"Bu konumda karanlık yüz görülür.","Görünen oran konuma göre değişir.","Yandayken yarısı aydınlık görülür."],coz="Top gözlemcinin arkasında, lambanın tersindeyken dolunay gibi tamamen aydınlık görülür.")
t(tip="karşılaştırma",kalip="bağlam",z="kolay",k="İlk dördün ve son dördün evrelerinde Ay'ın Dünya'dan yarısı aydınlık görülür.\n\n**Bu iki evrenin Kuzey Yarım Küre'den görünüşündeki fark aşağıdakilerden hangisidir?**",
  s=["İlk dördünde sağ yarı, son dördünde sol yarı aydınlık görülür.","İlk dördünde sol yarı, son dördünde sağ yarı aydınlık görülür.","İkisinde de sağ yarı aydınlık görülür.","İlk dördünde üst yarı, son dördünde alt yarı aydınlık görülür."],cel=[None,"Taraflar karıştırılmış.","Taraflar farklıdır.","Aydınlık kısım sağ veya soldadır."],coz="Kuzey Yarım Küre'den büyüyen evrelerde sağ, küçülen evrelerde sol taraf aydınlıktır.")
t(tip="neden-sonuç",kalip="görselli",z="zor",g="G09",k="Görselde Ay'ın bir evresi verilmiştir. Bu evrede Ay'ın Dünya'ya bakan yüzünün tamamı aydınlık görülür.\n\n**Bu evrede Güneş, Dünya ve Ay'ın konumu ile ilgili aşağıdakilerden hangisi doğrudur?**",
  s=["Dünya, Güneş ile Ay'ın arasındadır.","Ay, Güneş ile Dünya'nın arasındadır.","Güneş, Dünya ile Ay'ın arasındadır.","Ay, Dünya'nın yanında ve Güneş'e dik konumdadır."],cel=[None,"Bu yeni ay konumudur.","Güneş ortada olamaz.","Bu dördün konumudur."],coz="Dolunayda Dünya, Güneş ile Ay'ın arasındadır.")
t(tip="kavram ilişkilendirme",kalip="bağlam",z="kolay",k="Elif, “Ay'ın aydınlık yarısı” ifadesini kullanıyor.\n\n**Ay'ın aydınlık yarısı her zaman hangi yöne bakar?**",
  s=["Güneş'e","Dünya'ya","Kuzeye","Mars'a"],cel=[None,"Yalnız dolunayda Dünya'ya da bakar.","Yön Güneş'e göre belirlenir.","Mars ilgisizdir."],coz="Ay'ı aydınlatan Güneş'tir; aydınlık yarı her zaman Güneş'e bakar.")
t(tip="model değerlendirme",kalip="bağlam",z="zor",k="İki öğrenci evre modeli kurdu:\n\nBuse: Lambayı ortaya koydu, topu ve kendini lambanın etrafında birlikte dolaştırdı.\nOnur: Lambayı sabit bıraktı, topu kendi başının etrafında dolaştırırken topa baktı.\n\n**Hangi öğrencinin modeli Ay'ın evrelerini doğru temsil eder?**",
  s=["Onur'un; çünkü evreler Ay'ın Dünya etrafında dolanmasıyla oluşur.","Buse'nin; çünkü Dünya Güneş etrafında dolanır.","İkisinin de; çünkü ikisinde de lamba vardır.","Hiçbirinin; çünkü evreler modellenemez."],cel=[None,"Bu model evreleri değil Dünya'nın dolanmasını gösterir.","Lamba tek başına yeterli değildir.","Evreler modellenebilir."],coz="Evreleri göstermek için Ay'ı temsil eden top, Dünya'yı temsil eden baş etrafında dolaştırılmalıdır.")
t(tip="öncüllü yargı",kalip="öncüllü",z="kolay",sira=True,dogru="I, II ve III",k="Ay'ın ana evreleri ile ilgili şunlar veriliyor:\n\nI. Yeni ay\nII. İlk dördün\nIII. Dolunay\n\n**Bunlardan hangileri Ay'ın ana evrelerindendir?**",
  s=ONC3,cel=["II ve III de ana evredir.","III de ana evredir.","I de ana evredir.",None],coz="Ana evreler yeni ay, ilk dördün, dolunay ve son dördündür.")
t(tip="süre hesaplama",kalip="bağlam",z="orta",k="Ay'ın bir ana evresinden sonrakine yaklaşık 7 gün geçer.\n\n**Bugün son dördün gözlenen Ay'da yaklaşık kaç gün sonra ilk dördün gözlenir?**",
  s=["14","7","21","28"],cel=[None,"7 gün sonra yeni ay gelir.","21 gün sonra dolunay gelir.","28 gün sonra yeniden son dördün gelir."],coz="Son dördün → yeni ay (7) → ilk dördün (14).")
t(tip="tahmin",kalip="bağlam",z="kolay",k="Arda, yeni ay evresinin olduğu bir gece Ay'ı gözlemlemek için dışarı çıktı.\n\n**Arda'nın gözleminin sonucu aşağıdakilerden hangisi olur?**",
  s=["Ay'ı göremez.","Ay'ın tamamını aydınlık görür.","Ay'ın yarısını aydınlık görür.","Ay'ı çok büyük görür."],cel=[None,"Bu dolunaydır.","Bu dördündür.","Büyüklük evreye göre değişmez."],coz="Yeni ayda Ay'ın aydınlık yüzü Dünya'ya bakmaz; Ay görülmez.")
t(tip="veri kaydetme",kalip="bağlam",z="kolay",k="Bir öğrenci, Ay'ın evrelerini bir ay boyunca gözlemleyip kaydetmek istiyor.\n\n**Öğrencinin gözlem kayıtlarında bulunması gereken en uygun bilgiler aşağıdakilerden hangisidir?**",
  s=["Gözlem tarihi ve Ay'ın görünüşünün çizimi","Yalnızca hava sıcaklığı","Yalnızca gözlem yaptığı arkadaşlarının adları","Yalnızca Ay'ın renginin adı"],cel=[None,"Sıcaklık evreyle ilgili değildir.","Kişi adları evreyi göstermez.","Renk evreyi göstermez."],coz="Evrelerin değişimini izlemek için tarih ve görünüş çizimi gerekir.")
t(tip="öncüllü yargı",kalip="öncüllü",z="zor",sira=True,dogru="II ve III",k="Ay'ın evrelerinin modellenmesi ile ilgili şu öneriler yapılmıştır:\n\nI. Topun her yeri aynı renkte boyanmalı ve ışık kullanılmamalıdır.\nII. Işık kaynağı sabit tutulmalıdır.\nIII. Gözlemci, topun etrafında dolandığı merkezde durmalıdır.\n\n**Hangi öneriler doğru bir model için uygundur?**",
  s=ONC3,cel=["I uygun değildir; ışık gereklidir.","I uygun değildir.",None,"I uygun değildir."],coz="Işık kaynağı (Güneş) sabit olmalı, gözlemci (Dünya) merkezde durmalıdır. Işıksız modelde evre görülmez.")
O=[]
def o(**k): O.append(k)
o(tip="model okuma",z="kolay",g="O1",k="Görselde Ay'ın yörüngesindeki dört konum kuzeyden bakılarak çizilmiştir. Ay ok yönünde dolanmaktadır.",
  p=[("1 ve 3 konumlarında Dünya'dan görülen evrelerin adlarını yazınız.","1: Yeni ay, 3: Dolunay.",3,"Yalnız biri doğruysa 1,5 puan."),("2 ve 4 konumlarında görülen evrelerin adlarını yazınız.","2: İlk dördün, 4: Son dördün.",3,"Yalnız biri doğruysa 1,5 puan.")])
o(tip="takvim tamamlama",z="kolay",g="O2",k="Görselde yeni ay ve dolunay günleri verilmiş, diğer ana evreler soru işaretiyle gösterilmiştir.",
  p=[("Soru işaretli evrelerin adlarını sırasıyla yazınız.","İlk dördün, son dördün.",3,"Yalnız biri doğruysa 1,5 puan."),("İlk soru işaretli evrenin yaklaşık hangi gün gözleneceğini yazınız.","Yaklaşık 8. gün (7–8. gün).",2,"Kısmi puan yoktur.")])
o(tip="model kurma",z="orta",g="O3",k="Görseldeki evre modelinde lamba, top ve öğrenci kullanılmıştır.",
  p=[("Modeldeki her ögenin neyi temsil ettiğini yazınız.","Lamba: Güneş, top: Ay, öğrencinin başı: Dünya.",3,"İki eşleştirme doğruysa 2, biri doğruysa 1 puan."),("Top hangi konumdayken öğrencinin topu hiç aydınlık göremeyeceğini nedeniyle yazınız.","1 konumu; top lamba ile öğrenci arasında olduğu için aydınlık yüzü lambaya bakar.",4,"Konum doğru, neden eksikse 2 puan.")])
o(tip="sıralama",z="orta",g="O4",k="Görselde art arda gözlenen üç evre K, L ve M ile gösterilmiştir.",
  p=[("K, L ve M evrelerinin adlarını yazınız.","K: Hilal, L: İlk dördün, M: Şişkin ay.",3,"İki evre doğruysa 2, bir evre doğruysa 1 puan."),("M'den sonra gözlenecek ana evreyi yazınız.","Dolunay.",2,"Kısmi puan yoktur.")])
o(tip="grafik yorumlama",z="orta",g="O5",k="Grafikte Ay'ın görünen aydınlık oranının 29 gün içindeki değişimi verilmiştir.",
  p=[("Dolunayın hangi gün gözlendiğini yazınız.","15. gün.",2,"Kısmi puan yoktur."),("Grafiğin bir ay sonra nasıl devam edeceğini nedeniyle açıklayınız.","Aynı şekilde tekrar eder; evreler yaklaşık 29,5 günde bir yinelenir.",4,"Yalnız “tekrar eder” yazılırsa 2 puan.")])
o(tip="tahmin",z="orta",g="O6",k="Kuzey Yarım Küre'de yaşayan bir öğrenci bu gece Ay'ı görseldeki gibi gözlemledi.",
  p=[("Gözlenen evrenin adını yazınız.","Son dördün.",2,"Kısmi puan yoktur."),("Yaklaşık bir hafta sonra hangi evrenin gözleneceğini ve o evrede Ay'ın konumunu yazınız.","Yeni ay; Ay, Güneş ile Dünya arasındadır.",4,"Evre doğru, konum eksikse 2 puan.")])
o(tip="model okuma",z="zor",g="O7",k="Görselde Ay'ın P ve R konumları gösterilmiştir. Ay ok yönünde dolanmaktadır.",
  p=[("P ve R konumlarında görülen evreleri yazınız.","P: Dolunay, R: Son dördün.",4,"Biri doğruysa 2 puan."),("Ay'ın P'den R'ye gelmesi için yaklaşık kaç gün geçeceğini yazınız.","Yaklaşık 7 gün.",2,"Kısmi puan yoktur.")])
o(tip="tablo tamamlama",z="kolay",g="O8",k="Bir öğrenci 1. gün dolunay gözledi ve tabloyu tamamlamak istiyor.",
  p=[("8. ve 15. günlerde gözlenecek evreleri yazınız.","8. gün: Son dördün, 15. gün: Yeni ay.",4,"Biri doğruysa 2 puan."),("15. günde Ay'ın neden görülmediğini açıklayınız.","Ay'ın aydınlık yüzü Güneş'e bakar, Dünya'ya bakan yüzü karanlıktır.",3,"Yalnız “karanlık” yazılırsa 1 puan.")])
o(tip="karşılaştırma",z="orta",g="O9",k="Görselde Kuzey Yarım Küre'den gözlenen iki evre X ve Y ile gösterilmiştir.",
  p=[("X ve Y evrelerinin adlarını yazınız.","X: İlk dördün, Y: Son dördün.",3,"Biri doğruysa 1,5 puan."),("İki evrenin benzer ve farklı birer yönünü yazınız.","Benzer: İkisinde de Dünya'ya bakan yüzün yarısı aydınlık görülür. Farklı: X'te sağ, Y'de sol yarı aydınlıktır (X'ten sonra aydınlık artar, Y'den sonra azalır).",4,"Yalnız benzerlik ya da yalnız farklılık doğruysa 2 puan.")])
o(tip="iddia çürütme",z="zor",k="Bir öğrenci, “Ay'ın evreleri, Dünya'nın gölgesi Ay'ın üzerine düştüğü için oluşur.” diyor.",
  p=[("Bu iddianın doğru olup olmadığını yazınız.","Yanlıştır.",1,"Kısmi puan yoktur."),("İddiayı bir kanıtla çürütünüz.","Hilal ve dördün evrelerinde Ay, Güneş-Dünya çizgisinin yanında veya Güneş tarafındadır; Dünya'nın gölgesi oraya düşmez.",4,"Kanıt eksik açıklanırsa 2 puan."),("Evrelerin gerçek nedenini yazınız.","Ay dolanırken Güneş'ten aydınlanan yarısının Dünya'dan farklı oranlarda görülmesi.",3,"Yalnız “Ay dolanır” yazılırsa 1 puan.")])
o(tip="model yenileme",z="zor",k="Kaan, evre modelinde lambayı topun etrafında dolaştırıyor, topu sabit tutuyor.",
  p=[("Kaan'ın modelinin hangi bilimsel bilgiye uymadığını yazınız.","Güneş, Ay'ın etrafında dolanmaz; Ay Dünya etrafında dolanır.",3,"Yalnız “yanlış” yazılırsa sıfır."),("Modelin nasıl yenilenmesi gerektiğini açıklayınız.","Lamba sabit tutulmalı, top gözlemcinin (Dünya'nın) etrafında dolaştırılmalıdır.",4,"Yalnız lambanın sabit tutulması yazılırsa 2 puan.")])
o(tip="süre hesaplama",z="orta",k="Bir öğrenci 5 Nisan'da ilk dördün gözledi.",
  p=[("Dolunayın yaklaşık hangi tarihte gözleneceğini yazınız.","Yaklaşık 12 Nisan.",2,"11–13 Nisan arası kabul edilir; kısmi puan yoktur."),("Bir sonraki ilk dördünün yaklaşık hangi tarihte gözleneceğini nedeniyle yazınız.","Yaklaşık 4–5 Mayıs; evreler yaklaşık 29,5 günde bir tekrar eder.",4,"Tarih doğru, neden yoksa 2 puan.")])
o(tip="kavram",z="kolay",k="Ay'ın evreleri sekiz aşamada incelenir.",
  p=[("Ay'ın dört ana evresini yazınız.","Yeni ay, ilk dördün, dolunay, son dördün.",4,"Her doğru evre 1 puan."),("Ay'ın her zaman ne kadarının Güneş tarafından aydınlatıldığını yazınız.","Yarısı.",2,"Kısmi puan yoktur.")])
o(tip="gözlem planı",z="orta",k="Bir öğrenci, Ay'ın evrelerini 30 gün boyunca gözlemlemek için bir plan yapacak.",
  p=[("Gözlem kaydında bulunması gereken iki bilgiyi yazınız.","Örnek: tarih, saat, Ay'ın görünüşünün çizimi, görüldüğü yön.",4,"Bir bilgi doğruysa 2 puan."),("Bazı gecelerde Ay'ı hiç göremezse bunun bir nedenini yazınız.","Yeni ay evresi olabilir (ya da hava bulutludur).",2,"Kısmi puan yoktur.")])
o(tip="çıkarım",z="zor",k="Bir akşam Kuzey Yarım Küre'de batı ufkunda, sağ tarafı aydınlık ince bir hilal görüldü.",
  p=[("Bu hilalin büyüyen mi küçülen mi olduğunu nedeniyle yazınız.","Büyüyen hilal; sağ tarafı aydınlıktır.",3,"Doğru seçim, neden yoksa 1 puan."),("Bir sonraki ana evreyi ve yaklaşık kaç gün sonra görüleceğini yazınız.","İlk dördün; yaklaşık 3–4 gün sonra.",3,"Evre doğru, süre yanlışsa 2 puan.")])
