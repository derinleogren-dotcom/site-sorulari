"""T.D.5.18 · Çoklu ortam ögelerine yönelik çözümleme yapabilme · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.D.5.18"; MET = "Çoklu ortam ögelerine yönelik çözümleme yapabilme"
H = "3. Tema Duygularımı Tanıyorum · 13-15. hafta · izlenen metinde çoklu ortam ögeleri"
GK = "/mnt/project-files/gorseller/turkce/5/T.D.5.18/"
ETIKETLI = {}
TARIF = {
 "V01": "Televizyonda belgesel: kuşbakışı harita, nehir, kesikli kırmızı rota çizgisi, leylek simgesi; köşede mikrofon; altta altyazı şeridi.",
 "V02": "Haber bülteni: solda konuşan sunucu; sağ üstte pencerede su basmış sokak ve araba fotoğrafı; altta kırmızı haber bandı.",
 "V03": "Tablette müzikli animasyon: dağ ve nehir manzarası, havada nota simgeleri; köşede hoparlör ve ses dalgası.",
 "V04": "Projeksiyonda eğitim videosu: sütun grafik, en yüksek sütunu gösteren ok; köşede küçük pencerede konuşan öğretmen; ses dalgası.",
 "V05": "Tablette serçe fotoğrafı, cıvıltıyı gösteren ses dalgaları, altta altyazı şeridi.",
 "V06": "Yazısız bilgi videosu: damlayan musluk → damla → dolu kova → kapalı musluk ve onay işareti; oklarla bağlı.",
 "G01": "Sütun grafik: 5-E sınıfına göre belgeselde en çok dikkat çeken öge: görüntü 10, müzik 6, anlatıcı sesi 5, ekrandaki yazı 3.",
}
kok, SET, V, W = kur(5, K, TARIF, ETIKETLI)
bar(GK + "T5_D18_G01.png", ["Görüntü", "Müzik", "Anlatıcı sesi", "Ekrandaki yazı"], [10, 6, 5, 3], "Belgeselde en çok dikkat çeken öge", 12, "Öğrenci sayısı")
R = "Resmi inceleyiniz.\n\n"
G1 = "5-E sınıfındaki 24 öğrenciye, izledikleri bir belgeselde en çok dikkatlerini çeken çoklu ortam ögesi soruldu; her öğrenci bir öge seçti. Sonuçlar grafikte verilmiştir."
S = []
S.append(Q("K", ["görselli", "metin", "ögeler"], "resim", R + "Resim, leyleklerin göçünü anlatan bir belgeselin karesidir.\n\n<b>Bu karede kullanılan çoklu ortam ögeleri aşağıdakilerin hangisinde birlikte verilmiştir?</b>",
  ["Harita, anlatıcı sesi, altyazı", "Müzik, fotoğraf, haber bandı", "Grafik, tablo, şarkı", "Canlı yayın, sunucu, reklam"], "A", "Çoklu ortam ögeleri; görüntü, ses, yazı, harita gibi farklı anlatım araçlarıdır.", "Karede harita, köşede mikrofon (anlatıcı sesi) ve altta altyazı şeridi vardır.", "Doğru cevap A'dır.",
  {"B": "Grafik okuma hatası: bu ögeler karede yoktur.", "C": "Grafik okuma hatası: bu ögeler karede yoktur.", "D": "Grafik okuma hatası: bu ögeler karede yoktur."}, beceri="öge belirleme", mantik="K2 belirleme", **V("V01")))
S.append(Q("O", ["görselli", "metin", "harita"], "resim", R + "Resim, leyleklerin göçünü anlatan bir belgeselin karesidir.\n\n<b>Haritadaki kesikli kırmızı çizgi en çok neyi göstermektedir?</b>",
  ["Leyleklerin göç ederken izlediği yolu", "Nehrin aktığı yönü", "Ülkeler arasındaki sınırı", "Kıyı çizgisini"], "A", "Haritadaki çizgi ve simgeler, anlatılan bilgiyi görselleştirir.", "Çizgi leylek simgesinden başlar ve kesiklidir; nehir ayrıca mavi çizgiyle gösterilmiştir.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: nehir mavi çizgidir.", "C": "Doğru ama ilgisiz: belgeselin konusu göçtür.", "D": "Karıştırılan kavram: kıyı mavi alanla gösterilmiştir."}, beceri="harita okuma", mantik="K12b şema okuma", **V("V01")))
S.append(Q("K", ["görselli", "metin", "amaç"], "resim", R + "Sunucu, \"Dün akşam bastıran sağanak, şehrin bazı sokaklarını su altında bıraktı.\" diyor.\n\n<b>Sağ üstteki fotoğrafın habere katkısı en çok hangisidir?</b>",
  ["Sunucunun anlattığı olayı görüntüyle destekleyip somutlaştırmak", "Haberin süresini uzatmak", "Sunucunun kim olduğunu tanıtmak", "Bir sonraki haberi duyurmak"], "A", "Fotoğraf, sözlü anlatımı görsel kanıtla destekler.", "Fotoğrafta su basmış sokak ve araba vardır; sunucunun sözleriyle örtüşür.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: amaç süre değildir.", "C": "Doğru ama ilgisiz: fotoğraf olayı gösterir.", "D": "Doğru ama ilgisiz: fotoğraf bu haberle ilgilidir."}, beceri="ögenin katkısı", mantik="K4c amaç", **V("V02")))
S.append(Q("O", ["görselli", "metin", "işlev"], "resim", R + "<b>Ekranın altındaki kırmızı haber bandının en çok hangi işlevi vardır?</b>",
  ["Haberin özetini ya da başlığını yazıyla vermek", "Haberin müziğini çalmak", "Sunucunun sesini yükseltmek", "Haberdeki fotoğrafı büyütmek"], "A", "Yazılı ögeler, temel bilgiyi kısaca ve görünür biçimde verir.", "Haber bandı, sesi duyamayan izleyiciye de haberin özünü iletir.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: bant yazılı ögedir.", "C": "Karıştırılan kavram: ses ögesi değildir.", "D": "Karıştırılan kavram: görüntü ögesi değildir."}, beceri="yazılı öge", mantik="K5 özellik", **V("V02")))
S.append(Q("K", ["görselli", "metin", "müzik"], "resim", R + "Animasyonda sözlü anlatım yoktur; dağ manzarası boyunca yumuşak bir müzik çalmaktadır.\n\n<b>Bu animasyonda müziğin en önemli işlevi hangisidir?</b>",
  ["İzleyicide huzur ve dinginlik duygusu uyandırmak", "Dağların yüksekliğini sayılarla vermek", "Nehrin adını öğretmek", "Animasyonun ne zaman biteceğini söylemek"], "A", "Müzik, görüntüye duygu katar ve atmosfer oluşturur.", "Yumuşak müzik ve doğa manzarası birlikte huzur verir.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: müzik sayı bilgisi vermez.", "C": "Doğru ama ilgisiz: müzik ad bildirmez.", "D": "Doğru ama ilgisiz: müzik bunu söylemez."}, beceri="müziğin işlevi", mantik="K4 çıkarım", **V("V03")))
S.append(Q("O", ["görselli", "metin", "olumsuz"], "resim", R + "<b>Bu animasyon karesinde aşağıdaki çoklu ortam ögelerinden hangisi <u>yoktur</u>?</b>",
  ["Altyazı", "Müzik", "Görüntü", "Ses"], "A", "Karede bulunan ögeler tek tek belirlenir.", "Notalar ve hoparlör müziği/sesi, manzara görüntüyü gösterir; yazı yoktur.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: notalar müziği gösterir.", "C": "Ters ilişki: manzara görüntüdür.", "D": "Ters ilişki: hoparlör sesi gösterir."}, beceri="eksik öge", mantik="K3 olumsuz", **V("V03")))
S.append(Q("K", ["görselli", "metin", "ok"], "resim", R + "<b>Grafikteki okun izleyiciye en önemli katkısı hangisidir?</b>",
  ["Dikkati öğretmenin sözünü ettiği en yüksek sütuna çekmek", "Grafiği daha renkli göstermek", "Öğretmenin yüzünü göstermek", "Videonun sesini açmak"], "A", "Ok gibi işaretler, anlatılan bilginin nereye ait olduğunu gösterir.", "Ok en yüksek sütunu işaret eder; izleyicinin dikkati oraya yönelir.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: renk katkısı değildir.", "C": "Karıştırılan kavram: öğretmen penceresidir.", "D": "Karıştırılan kavram: ses ögesi değildir."}, beceri="işaretin işlevi", mantik="K4b işaret", **V("V04")))
S.append(Q("O", ["görselli", "metin", "birlikte kullanım"], "resim", R + "<b>Videoda grafik, ok ve öğretmenin sesli anlatımının birlikte kullanılmasının yararı nedir?</b>",
  ["Bilginin hem görerek hem duyarak daha kolay anlaşılması", "Videonun daha kısa sürmesi", "Öğretmenin konuşmasına gerek kalmaması", "Grafiğin gereksiz hâle gelmesi"], "A", "Farklı ögeler birlikte kullanıldığında anlam güçlenir.", "Göz grafiği ve oku, kulak öğretmenin açıklamasını izler.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: amaç süre değildir.", "C": "Ters ilişki: ses de kullanılmaktadır.", "D": "Ters ilişki: grafik temel ögedir."}, beceri="ögelerin birlikte kullanımı", mantik="K7c birlikte kullanım", **V("V04")))
S.append(Q("K", ["görselli", "metin", "pekiştirme"], "resim", R + "Videoda serçenin fotoğrafı görünürken cıvıltısı duyuluyor; altyazıda \"Serçe cıvıldıyor.\" yazıyor.\n\n<b>Fotoğraf, ses ve altyazının aynı bilgiyi vermesinin en önemli yararı hangisidir?</b>",
  ["Bilgiyi pekiştirip farklı izleyicilerin de anlamasını sağlamak", "İzleyicinin kafasını karıştırmak", "Videoyu sessiz hâle getirmek", "Serçeyi başka bir kuşa benzetmek"], "A", "Aynı bilgiyi farklı ögelerle vermek anlamı pekiştirir ve erişimi artırır.", "Sesi duyamayan altyazıdan, okuyamayan fotoğraftan anlar.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: anlamı netleştirir.", "C": "Ters ilişki: ses vardır.", "D": "Doğru ama ilgisiz: benzetme yoktur."}, beceri="ögelerin pekiştirmesi", mantik="K11 kavram", **V("V05")))
S.append(Q("O", ["görselli", "metin", "sonuç"], "resim", R + "Ece, serçe videosunu kütüphanede sesi kapalı izliyor.\n\n<b>Ece serçenin cıvıldadığını hangi ögelerden anlayabilir?</b>",
  ["Fotoğraftaki ses dalgası simgesinden ve altyazıdan", "Yalnızca serçenin cıvıltısından", "Videonun müziğinden", "Hiçbir ögeden anlayamaz."], "A", "Ses kapalıyken görsel ve yazılı ögeler bilgiyi taşır.", "Ses dalgası simgesi ve \"Serçe cıvıldıyor.\" altyazısı bilgiyi verir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: ses kapalıdır.", "C": "Ters ilişki: ses kapalıdır.", "D": "Ters ilişki: görsel ve yazılı ögeler vardır."}, beceri="ses olmadan anlama", mantik="K13 sonuç", **V("V05")))
S.append(Q("K", ["görselli", "metin", "mesaj"], "resim", R + "Resim, hiç yazı ve konuşma içermeyen bir bilgi videosunun karelerini sırayla göstermektedir.\n\n<b>Bu videonun vermek istediği mesaj hangisidir?</b>",
  ["Damlayan musluk suyu boşa harcar; musluğu kapatarak suyu korumalıyız.", "Kovaları her zaman suyla doldurmalıyız.", "Musluklar sık sık değiştirilmelidir.", "Su damlası mavidir."], "A", "Görseller, oklarla sıralandığında yazısız da bir mesaj iletir.", "Damlayan su kovayı doldurur; kapatılan musluğun yanında onay işareti vardır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: dolan kova israfı gösterir.", "C": "Doğru ama ilgisiz: değiştirme gösterilmez.", "D": "Doğru ama ilgisiz: ayrıntıdır."}, beceri="görsel mesaj", mantik="K8 mesaj", **V("V06")))
S.append(Q("O", ["görselli", "metin", "neden"], "resim", R + "<b>Bu videonun hiç yazı kullanmadan da anlaşılabilmesinin nedeni nedir?</b>",
  ["Simgeler ve oklar, mesajı tek başına anlatacak kadar açıktır.", "Video çok uzun sürmektedir.", "Videoda yüksek sesli müzik vardır.", "Video yalnızca okuma bilenler içindir."], "A", "Bazı görseller dilden bağımsız olarak anlam taşır.", "Musluk, damla, kova ve onay işareti herkesin tanıdığı simgelerdir.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: süre ölçüt değildir.", "C": "Doğru ama ilgisiz: müzik yoktur.", "D": "Ters ilişki: yazı yoktur."}, beceri="görselin tek başına anlamı", mantik="K6 neden", **V("V06")))
S.append(Q("K", ["grafikli", "metin", "veri"], "grafik", G1 + "\n\n<b>Grafiğe göre en az dikkat çeken öge hangisidir?</b>",
  ["Ekrandaki yazı", "Görüntü", "Müzik", "Anlatıcı sesi"], "A", "En kısa sütun en az tercihi gösterir.", "Ekrandaki yazı 3 ile en kısadır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: en çok dikkat çekendir.", "C": "Grafik okuma hatası: 6'dır.", "D": "Grafik okuma hatası: 5'tir."}, beceri="grafik okuma", mantik="K12 grafik", **V("G01")))
S.append(Q("O", ["grafikli", "metin", "hesap"], "grafik", G1 + "\n\n<b>Ses ile ilgili ögeleri (müzik ve anlatıcı sesi) seçen öğrenci sayısı toplam kaçtır?</b>",
  ["11", "8", "9", "16"], "A", "İlgili sütunların değerleri toplanır.", "6 + 5 = 11", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: anlatıcı sesi ve yazı toplamıdır.", "C": "Karıştırılan kavram: müzik ve yazı toplamıdır.", "D": "Karıştırılan kavram: görüntü ve müzik toplamıdır."}, beceri="grafik hesap", mantik="K15 hesap", **V("G01")))
S.append(Q("Z", ["grafikli", "metin", "öncüllü"], "grafik", G1 + "\n\nI. Görüntüyü seçenler, ekrandaki yazıyı seçenlerin üç katından fazladır.\nII. Öğrencilerin yarısından fazlası görüntüyü seçmiştir.\nIII. Müziği seçenler, anlatıcı sesini seçenlerden 1 fazladır.\n\n<b>Hangileri grafikle desteklenir?</b>",
  ["I ve III", "Yalnız I", "I ve II", "II ve III"], "A", "Yargılar grafik değerleriyle sınanır.", "10 > 9 (I doğru). 10 < 12 (II yanlış). 6 − 5 = 1 (III doğru).", "Doğru olanlar I ve III'tür.",
  {"B": "Eksik adım: III de doğrudur.", "C": "Aşırı genelleme: II yanlıştır.", "D": "Aşırı genelleme: II yanlıştır."}, beceri="grafik yorumu", mantik="K1 öncüllü", sabit_sira=True, **V("G01")))
S.append(Q("Z", ["metin", "bağlam", "uzun şıklı"], "metin", "Defne'nin sınıfı, okul panosunda gösterilecek \"Geri dönüşüm\" konulu kısa bir video hazırlayacak. Video, okul koridorunda sessiz biçimde oynatılacak; izleyenlerin bir kısmı birinci sınıf öğrencisidir.\n\n<b>Bu video için en uygun çoklu ortam ögesi seçimi hangisidir?</b>",
  ["Geri dönüşüm kutularını ve atıkları gösteren açık görüntüler, oklarla sıralanmış simgeler ve kısa, büyük harfli yazılar", "Yalnızca uzun bir sesli anlatım ve arka planda yüksek müzik", "Küçük harflerle yazılmış uzun paragraflar ve sesli anlatım", "Yalnızca karmaşık sayısal tablolar"], "A", "Ögeler, izleme ortamına ve izleyiciye göre seçilir.", "Video sessiz oynatılacak; küçük öğrenciler de izleyecek. Görüntü, simge ve kısa yazı herkes için anlaşılırdır.", "Doğru cevap A'dır.",
  {"B": "Eksik adım: video sessiz oynatılacaktır.", "C": "Eksik adım: küçükler uzun paragraf okuyamaz; ses de olmayacaktır.", "D": "Eksik adım: izleyici düzeyine uygun değildir."}, beceri="ortama uygun öge seçimi", mantik="K5b gerekçe"))
S.append(Q("O", ["metin", "olumsuz", "yanlış belirleme"], "metin", "Dört öğrenci, bir haber bülteninde kullanılan ögelerin işlevlerini şöyle açıkladı:\n\nEge: Fotoğraf, olayı görüntüyle destekler.\nNil: Haber bandı, haberin özetini yazıyla verir.\nBerk: Arka plan müziği, haberdeki olayın tarihini bildirir.\nAda: Sunucunun sesi, haberi ayrıntılı anlatır.\n\n<b>Hangi öğrencinin açıklaması <u>yanlıştır</u>?</b>",
  ["Berk", "Ege", "Nil", "Ada"], "A", "Her öge farklı bir işlev üstlenir.", "Müzik duygu ve atmosfer oluşturur; tarih gibi bilgileri bildirmez.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: doğrudur.", "C": "Ters ilişki: doğrudur.", "D": "Ters ilişki: doğrudur."}, beceri="yanlış işlev", mantik="K3b yanlış seçim", baglam=False))
S.append(Q("Z", ["metin", "eşleştirme", "öge-işlev"], "metin", "I. Altyazı\nII. Müzik\nIII. Harita\n\nİşlevler: yer ve yön bilgisini göstermek, konuşmaları yazıya dökmek, duygu ve atmosfer oluşturmak\n\n<b>Ögeler ile işlevlerin doğru eşleştirilmesi hangisidir?</b>",
  ["I: konuşmaları yazıya dökmek · II: duygu ve atmosfer oluşturmak · III: yer ve yön bilgisini göstermek", "I: duygu ve atmosfer oluşturmak · II: konuşmaları yazıya dökmek · III: yer ve yön bilgisini göstermek", "I: konuşmaları yazıya dökmek · II: yer ve yön bilgisini göstermek · III: duygu ve atmosfer oluşturmak", "I: yer ve yön bilgisini göstermek · II: duygu ve atmosfer oluşturmak · III: konuşmaları yazıya dökmek"], "A", "Her öge kendi işleviyle eşleştirilir.", "Altyazı konuşmaları yazıya döker; müzik duygu katar; harita yer gösterir.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: I ile II karışmıştır.", "C": "Karıştırılan kavram: II ile III karışmıştır.", "D": "Karıştırılan kavram: I ile III karışmıştır."}, beceri="öge-işlev eşleştirme", mantik="Tip3k eşleştirme", sabit_sira=True, baglam=False))
S.append(Q("K", ["metin", "düzeltme", "yanlış düşünce"], "metin", "Ozan şöyle diyor: \"Bir video izlerken yalnızca konuşmaları dinlerim; görüntülere, yazılara ve müziğe dikkat etmem.\"\n\n<b>Ozan'ın düşüncesi hangi biçimde düzeltilirse doğru olur?</b>",
  ["\"Video izlerken konuşmaların yanında görüntü, yazı ve müzik gibi ögelere de dikkat ederim; çünkü hepsi anlamı tamamlar.\"", "\"Video izlerken yalnızca müziğe dikkat ederim.\"", "\"Video izlerken yalnızca altyazıları okurum.\"", "\"Video izlerken hiçbir ögeye dikkat etmem.\""], "A", "Çoklu ortam ögeleri anlamı birlikte oluşturur.", "A, bütün ögelerin birlikte değerlendirilmesini önerir.", "Doğru cevap A'dır.",
  {"B": "Eksik adım: yine tek ögedir.", "C": "Eksik adım: yine tek ögedir.", "D": "Ters ilişki: anlama gerçekleşmez."}, beceri="ögelere dikkat", mantik="Tip3d düzeltme", baglam=False))
S.append(Q("O", ["metin", "öncüllü", "kural"], "metin", "I. Çoklu ortam ögeleri, anlatılan bilgiyi destekler ve zenginleştirir.\nII. Altyazı, sesi duyamayan izleyicilerin de içeriği anlamasına yardım eder.\nIII. Müzik, her zaman sayı ve tarih gibi bilgiler verir.\n\n<b>Hangileri doğrudur?</b>",
  ["I ve II", "Yalnız I", "I ve III", "II ve III"], "A", "Her ögenin işlevi farklıdır.", "I ve II doğrudur; müzik daha çok duygu ve atmosfer oluşturur (III yanlış).", "Doğru olanlar I ve II'dir.",
  {"B": "Eksik adım: II de doğrudur.", "C": "Karıştırılan kavram: III yanlıştır.", "D": "Karıştırılan kavram: III yanlıştır."}, beceri="öge bilgisi", mantik="K1b öncüllü", sabit_sira=True, baglam=False))

O = []
O.append(M("K", "resim", R + "Resim, leyleklerin göçünü anlatan bir belgeselin karesidir: harita, kesikli rota çizgisi, leylek simgesi, köşede mikrofon, altta altyazı.",
  [("a", "Karede kullanılan üç çoklu ortam ögesini yazınız.", "harita, anlatıcı sesi, altyazı", 6),
   ("b", "Haritanın belgesele katkısını açıklayınız.", "Leyleklerin göç yolunu görsel olarak gösterir; anlatılan yeri ve yönü somutlaştırır.", 6)],
  "a ve b doğru: 12 puan.", "a'da her öge 2; b 6 puan.", "Ögeler belirlenememiş.", **W("V01")))
O.append(M("O", "resim", R + "Haber bülteninde sunucu, sağ üstte sel fotoğrafı ve altta kırmızı haber bandı görülmektedir.",
  [("a", "Fotoğrafın ve haber bandının işlevlerini yazınız.", "Fotoğraf: olayı görüntüyle destekler · Haber bandı: haberin özetini yazıyla verir", 6),
   ("b", "Bu habere eklenebilecek bir çoklu ortam ögesi önerip katkısını yazınız.", "Örnek: Sel bölgesini gösteren harita; olayın nerede yaşandığını gösterir.", 6)],
  "a ve b doğru: 12 puan.", "a'da her işlev 3; b'de öge 3, katkı 3 puan.", "İşlevler açıklanamamış.", **W("V02")))
O.append(M("O", "grafik", G1,
  [("a", "En çok ve en az dikkat çeken ögeyi sayılarıyla yazınız.", "En çok: görüntü (10) · En az: ekrandaki yazı (3)", 6),
   ("b", "Görüntünün en çok dikkat çekmesinin olası nedenini yazınız.", "Görüntü hızlı algılanır, renkli ve hareketlidir; okumaya ya da dinlemeye gerek kalmadan bilgi verir.", 6)],
  "a ve b doğru: 12 puan.", "a'da her bilgi 3; b 6 puan.", "Grafik okunamamış.", **W("G01")))
O.append(M("Z", "resim", R + "Resim, hiç yazı ve konuşma içermeyen bir bilgi videosunun karelerini sırayla göstermektedir: damlayan musluk → damla → dolu kova → kapalı musluk ve onay işareti.",
  [("a", "Videonun mesajını bir cümleyle yazınız.", "Damlayan musluğu kapatarak suyu boşa harcamamalıyız.", 5),
   ("b", "Bu videoya bir öge daha eklemek isteseydiniz hangisini eklerdiniz? Nedenini yazınız.", "Örnek: Kısa bir altyazı (\"Suyu boşa harcama!\"); mesajı pekiştirir. / Su sesi; damlamayı hissettirir.", 6)],
  "a ve b doğru: 11 puan.", "a 5; b'de öge 3, neden 3 puan.", "Mesaj belirlenememiş.", **W("V06")))
O.append(M("Z", "metin", "Okulunuzda \"Duygularımızı tanıyalım\" konulu bir dakikalık bir video hazırlayacağınızı düşününüz. Bu videoyu planlayan en az 8 cümlelik bir yazı yazınız. Yazınızda videoda kullanacağınız en az dört çoklu ortam ögesini (görüntü, ses, müzik, altyazı, simge, grafik vb.) ve her birinin videoya katkısını açıklayınız. Videonun sesi kapalı izlenirse de anlaşılması için ne yapacağınızı belirtiniz. Yazınıza bir başlık koyunuz.",
  [], "Ölçütlerin tamamı: 53 puan.", "Başlık 3; dört öge 12; her ögenin katkısı 16; ses kapalıyken anlaşılma önlemi 10; konuyla tutarlılık 4; en az 8 cümle 4; yazım-noktalama 4.", "Yazı yazılmamış.",
  puan=53, beklenen="Duygular konulu bir video için en az dört çoklu ortam ögesi seçip her birinin katkısını açıklayan; ses kapalıyken altyazı, simge ya da açık görüntülerle anlaşılmayı sağlayacağını belirten, başlıklı, en az 8 cümlelik yazı.", cevap_mm=130))

bitir(5, K, MET, H, "T5_D18", "Çoklu Ortam Ögeleri", S, O, kok)
