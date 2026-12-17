import sys; sys.path.insert(0,"/mnt/project-files/ilkokul_etkinlik/_betik")
from ortak_mat import *
Y=Yazici(3); g=Y.g; E=Y.E

k="MAT.3.1.7"
E(k,"07","Sayı ve sayı temsiline dönüşen şekil örüntülerine dayalı çıkarım yapabilme","Örüntü Dedektifi",[
  g(k,1,"Şekil her adımda büyüyor. 4. adımı çiz ve kare sayısını yaz.",ikon="ciz",gyuk=34,alt=[kut(K("1","5","9","?13",ok=True))],cevap="Her adımda 4 kare eklenir: 13"),
  g(k,3,"Çubuklarla üçgenler yapılmış. Tabloyu doldur.",gyuk=26,alt=[tablo(["Üçgen sayısı","1","2","3","4","5"],[["Çubuk sayısı","3","5","7","?9","?11"]])]),
  g(k,4,"Kuralı bul, boş kartları doldur.",genislik="yarim",gyuk=20,alt=[kut(K("?150","?125"))],cevap="Yirmi beşer azalıyor: 150, 125"),
  g(k,10,"Her sayı bir öncekinin iki katı. Sonraki sayı ne?",genislik="yarim",gyuk=20,alt=[kut(K("?32"))])
],[
  g(k,8,"Bahçe çiti büyüyor. 4 bölmeli çitte kaç direk ve kaç tahta olur?",ikon="dusun",gyuk=34,alt=[tablo(["Bölme","1","2","3","4"],[["Direk","2","3","4","?5"],["Tahta","3","6","9","?12"]])]),
  g(k,9,"Onar artan dizide bir hata var. Hatalı kartı bul, doğrusunu yaz.",ikon="isaretle",gyuk=20,alt=[kut(K("?135",on="Doğrusu:"))],cevap="130 yanlış, 135 olmalı."),
  g(k,6,"Örüntünün 13. öğesi ne olur? Nasıl buldun?",ikon="dusun",gyuk=20,satir=1,cevap="Yıldız; 4 öğe tekrar ediyor, 12. öğe ay, 13. öğe yıldız."),
  {"tip":"cizim","ikon":"ciz","yonerge":"Kendi büyüyen örüntünü kur. İlk üç adımı çiz, kuralını yaz.","yuk":36,"etiket":"Kural: ............................"}
],["Örüntünün kuralını söylerim.","Örüntüyü tablo ile gösteririm.","İleriki adımları tahmin ederim."],
"Öğrenci sayı ve şekil örüntülerinde kuralı belirler, örüntüyü tabloya dönüştürür ve ileriki adımlar hakkında çıkarım yapar.",["Kibrit çubuğu ya da pipet, küpler"],
["2. görevi gerçek çubuklarla kurdurun.","5. görevde direk ve tahta arasındaki ilişkiyi tartışın.","7. görevde tekrar eden birimi daire içine aldırın."],
"Örüntüyü somut malzemeyle adım adım kurdurun.","Öğrenci 10. adımda kaç çubuk gerektiğini tabloyu uzatmadan bulmaya çalışsın.",
"Öğrenci artış miktarını mı izliyor, kuralı genelleyebiliyor mu?")

k="MAT.3.1.8"
E(k,"08","Bir çokluktaki ilişkilerden yararlanarak 100’e kadar olan nesnelerin sayısını tahmin edebilme","Göz Kararı",[
  g(k,1,"Küçük kavanozda 20 bilye var. Büyük kavanozda yaklaşık kaç bilye var?",ikon="dusun",gyuk=34,alt=[kut(K("?80"))]),
  g(k,2,"Alan 4 eş bölgeye ayrılmış. Bir bölgede 18 yıldız var. Hepsi yaklaşık kaç?",ikon="dusun",gyuk=40,alt=[kut(K("?",on="Tahminim:"),K("?72",on="Saydım:"),yan=True)]),
  g(k,3,"Tribünün ilk sırasını say. Tribünde yaklaşık kaç seyirci var?",ikon="dusun",gyuk=34,alt=[kut(K("?18",on="Bir sıra:"),K("?90",on="Tahminim:"),yan=True)])
],[
  g(k,8,"Hangi tarafta daha çok nesne var? Görünüşe aldanma.",ikon="isaretle",gyuk=30,cevap="Sağdaki (70 küçük bilye)."),
  g(k,9,"Tabaktaki kirazlar hangi sayıya en yakın? Daire içine al.",ikon="isaretle",genislik="yarim",gyuk=30,cevap="40"),
  g(k,6,"Ok yaklaşık hangi sayıyı gösteriyor?",ikon="dusun",genislik="yarim",gyuk=22,alt=[kut(K("?70"))]),
  tablo(["Ne?","Kullandığım öbek","Tahminim","Saydım"],[["Bir sayfadaki satırlar","?","?","?"],["Kavanozdaki düğmeler","?","?","?"]],yuk=11,ikon="grup",rozet="İkili",yonerge="Bir öbek seç, tahmin et, sonra say.",cevap="Sınıfa göre değişir.")
],["Bir öbekten yararlanarak tahmin ederim.","Tahminimi sayarak denetlerim.","Tahminimin neden yakın ya da uzak olduğunu açıklarım."],
"Öğrenci bir referans öbeği (bir sıra, bir bölge, bir kaşık) kullanarak 100’e kadar çoklukları tahmin eder.",["Kavanoz, düğme ya da fasulye"],
["Tahminden önce öbeğin kaç kez tekrar ettiğini sordurun.","5. görevde nesne büyüklüğünün yanıltıcı olduğunu tartışın.","Son görevde ikililer tahmin ile sayı arasındaki farkı yazsın."],
"Öbek büyüklüğünü 10 seçin ve somut nesneyle çalışın.","Öğrenci kitapta bir sayfadaki kelime sayısını tahmin etsin.",
"Öğrenci tahmininde öbeği kullanıyor mu? Tahmin ile sayı arasındaki fark azalıyor mu?")

k="MAT.3.1.9"
E(k,"09","Bütün, yarım ve çeyreğin kesirle gösterimi için modellerden yararlanabilme","Bütün, Yarım, Çeyrek",[
  g(k,1,"Boyalı kısımları kesirle yaz.",gyuk=30,alt=[kut(K("?1/2","?1/4","?2/4"))]),
  g(k,3,"Hangi karede boyalı kısım yarım değildir? Neden?",ikon="dusun",gyuk=30,satir=1,cevap="3. kare; parçalar eş değil."),
  g(k,5,"Portakallar bütün, yarım ve çeyrek olarak kesilmiş. Boşlukları doldur.",gyuk=34,alt=[kut(K("1 bütün =","?2","yarım"),K("1 bütün =","?4","çeyrek"),yan=True)])
],[
  g(k,8,"Bardaklardaki su miktarını yaz: bütün, yarım ya da çeyrek.",gyuk=30,alt=[kut(K("?bütün","?yarım","?çeyrek"))]),
  g(k,11,"Kâğıdı nasıl katlarsan dört eş parça olur? Katla, çiz.",ikon="ciz",genislik="yarim",gyuk=34,alt=[{"tip":"cizim","yuk":22}],cevap="Önce ortadan, sonra yine ortadan katlanır; 4 eş parça."),
  g(k,12,"Yusuf’un boyadığı kısım çeyrek mi? Açıkla.",ikon="dusun",genislik="yarim",gyuk=34,satir=2,cevap="Hayır; daire 3 eş parçaya bölünmüş, çeyrek için 4 eş parça gerekir."),
  {"tip":"cizim","ikon":"boya","yonerge":"Bir pizza çiz. Dört eş dilime ayır. Çeyreğini kırmızıya, yarımını yeşile boya.","yuk":40}
],["Bütün, yarım ve çeyreği modelle gösteririm.","Yarım ve çeyreği kesirle yazarım.","Parçaların eş olması gerektiğini bilirim."],
"Öğrenci bütün, yarım ve çeyreği eş parçalara ayrılmış modellerle gösterir, 1/2 ve 1/4 kesirleriyle yazar.",["Kâğıt, makas, boya"],
["2. görevde eş olmayan parçaları kesip üst üste koyarak gösterin.","6. görevde kâğıt katlatın.","7. görevde yarımın iki çeyrek olduğunu fark ettirin."],
"Kâğıt katlama ve meyve kesme ile somut başlayın.","Öğrenci bir kareyi dört eş parçaya üç farklı biçimde ayırsın.",
"Öğrenci parçaların eş olmasını gözetiyor mu? 2/4 ile 1/2’nin aynı olduğunu fark ediyor mu?")

k="MAT.3.1.10"
E(k,"10","Bir bütünü eş parçalar oluşturacak şekilde birim kesir olarak çözümleyebilme","Birim Kesirler",[
  g(k,2,"Boyalı parçayı birim kesirle yaz.",gyuk=30,alt=[kut(K("?1/6","?1/9","?1/5"))]),
  g(k,6,"Şeritler eş uzunlukta. Boyalı parçaları en büyükten en küçüğe sırala.",gyuk=34,alt=[kut(K("?1/2",">","?1/3",">","?1/4",">","?1/6"))]),
  g(k,5,"Hangi şeritte boyalı kısım 1/4’tür? Neden?",ikon="dusun",genislik="yarim",gyuk=26,satir=2,cevap="Birinci şerit; parçaları eş."),
  g(k,8,"Turuncu kare çikolatanın kaçta kaçı?",genislik="yarim",gyuk=26,alt=[kut(K("?1/10"))])
],[
  g(k,3,"Pizza 8 eş dilim. Ailede 4 kişi var. Herkes bir dilim alırsa her biri pizzanın kaçta kaçını yer?",ikon="dusun",gyuk=32,alt=[kut(K("?1/8"))]),
  g(k,12,"Mavi parça bir şeridin 1/4’ü. Bütün şerit hangisi? Daire içine al.",ikon="isaretle",gyuk=28,cevap="Mavi parçanın 4 katı uzunluğundaki şerit."),
  g(k,10,"Sayı doğrusundaki boş kutuya kesri yaz.",genislik="yarim",gyuk=22,alt=[kut(K("?1/5"))]),
  {"tip":"cizim","ikon":"ciz","genislik":"yarim","yonerge":"Bir şeridi 3 eş parçaya böl. 1/3’ünü boya.","yuk":30}
],["Bir bütünü eş parçalara ayırırım.","Birim kesirleri yazarım.","Parça sayısı arttıkça birim kesrin küçüldüğünü bilirim."],
"Öğrenci bir bütünü eş parçalara ayırarak birim kesirleri yazar, birim kesirleri modellerle karşılaştırır.",["Kâğıt şeritler, makas"],
["2. görevde eş uzunlukta kâğıt şeritleri katlatarak karşılaştırın.","5. görevde “kaç kişiye paylaşılıyor?” sorusunu sorun.","6. görevde parçadan bütünü bulmayı kâğıt şeritle gösterin."],
"Kâğıt şeritleri 2, 4 ve 8’e katlatarak başlayın.","Öğrenci 1/3 ile 1/6’yı karşılaştırıp kaç tane 1/6’nın bir 1/3 ettiğini bulsun.",
"Öğrenci paydası büyük olan kesri büyük mü sanıyor? Eş parça koşulunu gözetiyor mu?")

k="MAT.3.1.11"
E(k,"11","Bir kesrin payı ile paydası arasındaki ilişkiyi çözümleyebilme","Pay ve Payda",[
  g(k,1,"Boyalı kısmı kesirle yaz. Payı ve paydayı göster.",gyuk=24,alt=[kut(K("?3",on="Pay:"),K("?5",on="Payda:"),K("?3/5",on="Kesir:"),yan=True)]),
  g(k,2,"Boyalı dilimler pizzanın kaçta kaçı?",genislik="yarim",gyuk=30,alt=[kut(K("?5/8"))]),
  g(k,4,"Kırmızı balonlar bütün balonların kaçta kaçı?",genislik="yarim",gyuk=30,alt=[kut(K("?2/6"))]),
  g(k,5,"Şeritlerdeki boyalı kısımları kesirle yaz ve küçükten büyüğe sırala.",gyuk=34,alt=[kut(K("?1/4","<","?2/4","<","?3/4","<","?4/4"))])
],[
  g(k,3,"Bu iki modelde bütünün tamamı boyalı. Kesirlerini yaz. Ne fark ettin?",ikon="dusun",gyuk=26,alt=[kut(K("?4/4",on="Kare:"),K("?6/6",on="Şerit:"),yan=True)],satir=1,cevap="Pay paydaya eşitse kesir 1 bütündür."),
  g(k,7,"Kerem ve Ayşe pizzanın 4 dilimini yedi. Kalan pizza bütünün kaçta kaçı?",genislik="yarim",gyuk=30,alt=[kut(K("?2/6"))]),
  g(k,11,"Kerem “3/5’ini boyadım” diyor. Haklı mı?",ikon="dusun",genislik="yarim",gyuk=30,satir=2,cevap="Hayır; parçalar eş değil, kesirle gösterilemez."),
  g(k,12,"Kesir kartlarını modellerle eşleştir.",ikon="eslestir",gyuk=34,cevap="1/4 ↔ 1 boyalı, 2/4 ↔ 2 boyalı, 3/4 ↔ 3 boyalı, 4/4 ↔ 4 boyalı")
],["Payın boyalı, paydanın toplam parça sayısı olduğunu bilirim.","Kesirleri modelle gösteririm.","Paydası aynı kesirleri karşılaştırırım."],
"Öğrenci payın seçilen parça sayısını, paydanın bütünün eş parça sayısını gösterdiğini açıklar; paydaları eşit kesirleri karşılaştırır.",["Kesir şeritleri"],
["1. görevde pay ve payda sözcüklerini modelle eşleştirin.","4. görevde payı büyük olanın büyük olduğunu fark ettirin.","6. görevde kalan dilimleri sayarak kesir oluşturun."],
"Şeritleri boyayarak pay ve paydayı sayın.","Öğrenci 6 balondan 4’ü mavi olursa kesrin ne olacağını ve 1 bütüne ne kadar kaldığını açıklasın.",
"Öğrenci pay ve paydayı karıştırıyor mu? Eş olmayan parçalarla kesir yazıyor mu?")

k="MAT.3.1.12"
E(k,"12","Analog ve dijital saatlerde zamanı okuyabilme ve yazabilme","Saat Kaç?",[
  g(k,2,"Saatleri oku. Altlarına dijital olarak yaz.",gyuk=30,alt=[kut(K("?07:30","?09:15","?02:45","?11:50"))]),
  g(k,1,"Analog saat 3’ü gösteriyor. Öğleden sonra ise dijital saatte nasıl görünür?",genislik="yarim",gyuk=30,alt=[kut(K("?15:00"))]),
  g(k,5,"Rakamsız saat kaçı gösteriyor?",genislik="yarim",gyuk=30,alt=[kut(K("?4:20"))]),
  g(k,3,"Dijital saatteki zamanı gösteren analog saati daire içine al.",ikon="isaretle",gyuk=30,cevap="8:25 gösteren saat")
],[
  g(k,9,"Analog saat 9:50’yi gösteriyor. Dijital saatte 10:50 yazılmış. Hangisi yanlış? Neden?",ikon="dusun",gyuk=30,satir=1,cevap="Dijital yanlış; akrep 10’a yakın ama henüz 10’a gelmemiş, saat 9:50."),
  g(k,8,"Dijital saatler on beşer dakika ilerliyor. Son saate ne yazılmalı?",genislik="yarim",gyuk=24,alt=[kut(K("?08:30"))]),
  g(k,12,"İki pencerede de saat 8:00. Altlarına dijital saati yaz.",genislik="yarim",gyuk=26,alt=[kut(K("?08:00"),K("?20:00"))]),
  tablo(["Etkinliğim","Saat (analog çiz)","Dijital"],[["Okula gidiş","?","?"],["Akşam yemeği","?","?"]],yuk=14,ikon="ciz",rozet="Evde",yonerge="Bir gününden iki etkinliğin saatini yaz.",cevap="Öğrenciye göre değişir.")
],["Analog saati okurum.","Dijital saati yazarım.","Sabah ve akşam saatlerini ayırırım."],
"Öğrenci analog ve dijital saatte saat, yarım, çeyrek ve beşer dakikalık zamanları okur, yazar ve iki gösterimi eşleştirir.",["Oyuncak saat (akrep-yelkovan oynatılabilir)"],
["2. görevde akrebin iki rakam arasında olmasına dikkat çekin.","3. görevde yelkovanın 5’er dakika ilerlediğini sayın.","7. görevde sabah ve akşam için 24 saatlik gösterimi açıklayın."],
"Oyuncak saatte önce tam ve yarım saatlerle çalışın.","Öğrenci gününün bir saatlik dilimini dijital ve analog olarak çizelgeye geçirsin.",
"Öğrenci akrep ile yelkovanı karıştırıyor mu? 9:50’yi 10:50 olarak okuyor mu?")
print("ok")
