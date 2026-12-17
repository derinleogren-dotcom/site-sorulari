"""T.K.5.3 · Konuşmasında amaç ve içeriğe yönelik seçimlerini yönetebilme · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.K.5.3"; MET = "Konuşmasında amaç ve içeriğe yönelik seçimlerini yönetebilme"
H = "2. Tema Atatürk'ü Tanımak · 7-8. hafta · konuşmada amaç ve içerik seçimi"
GK = "/mnt/project-files/gorseller/turkce/5/T.K.5.3/"
ETIKETLI = {"V01": None}
TARIF = {
 "V01": "Dört panel: 1 Emre küreyi gösterip anlatıyor; 2 Defne geri dönüşüm kutusunu gösteriyor; 3 Ali konuşuyor, iki küçük çocuk dinliyor; 4 Elif elinde fotoğraf, yanında kalp.",
 "V02": "Can şövaledeki dağ-göl manzarası resminin yanında durup arkadaşlarına resmi anlatıyor.",
 "V03": "Parkta bankta oturan dede, Defne ve Ali'ye anlatıyor; düşünce balonunda eski tren istasyonu binası.",
 "V04": "Zeynep elinde kitapla sınıfta; panoda kale resimli kitap kapağı ve beş yıldız.",
 "V05": "Emre tahtadaki afişi gösteriyor: kurbağa yumurtaları, iribaş, bacaklı iribaş, kurbağa.",
 "G01": "Sütun grafik: 5-A sınıfının sınıf konuşmalarında seçtiği amaç: bilgi verme 10, eğlendirme 6, ikna etme 5, duygu paylaşma 3.",
}
kok, SET, V, W = kur(5, K, TARIF, ETIKETLI)
bar(GK + "T5_K3_G01.png", ["Bilgi verme", "Eğlendirme", "İkna etme", "Duygu paylaşma"], [10, 6, 5, 3], "Sınıf konuşmalarında seçilen amaç", 12, "Öğrenci sayısı")
R = "Resmi inceleyiniz.\n\n"; RR = "Resimleri inceleyiniz.\n\n"
G1 = "5-A sınıfındaki 24 öğrenci, sınıfta yapacakları konuşmanın amacını seçti; her öğrenci bir amaç seçti. Sonuçlar grafikte verilmiştir."
S = []
S.append(Q("K", ["görselli", "metin", "amaç"], "resim", RR + "<b>Hangi resimdeki konuşmacının amacı dinleyicileri bir davranışa yöneltmek, yani ikna etmektir?</b>",
  ["2", "1", "3", "4"], "A", "İkna amaçlı konuşmada dinleyiciden bir davranış istenir.", "2'de Defne geri dönüşüm kutusunu göstererek arkadaşlarını atıkları ayırmaya çağırıyor.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: bilgi vermedir.", "C": "Karıştırılan kavram: eğlendirmedir.", "D": "Karıştırılan kavram: duygu paylaşmadır."}, beceri="amaç belirleme", mantik="K2 belirleme", **V("V01")))
S.append(Q("O", ["görselli", "metin", "amaç çıkarımı"], "resim", RR + "<b>4 numaralı resimdeki Elif'in konuşmasının amacı en çok hangisidir?</b>",
  ["Bir anısıyla ilgili duygularını paylaşmak", "Dinleyicileri bir kampanyaya katılmaya ikna etmek", "Dünyanın şekliyle ilgili bilgi vermek", "Bir fıkra anlatıp güldürmek"], "A", "Konuşmacının elindeki nesne ve simgeler amacı gösterir.", "Elinde fotoğraf, yanında kalp vardır; duygusunu paylaşıyor.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: 2'dir.", "C": "Karıştırılan kavram: 1'dir.", "D": "Karıştırılan kavram: 3'tür."}, beceri="amaç çıkarımı", mantik="K4 çıkarım", **V("V01")))
S.append(Q("K", ["görselli", "metin", "durum"], "resim", RR + "Kerem, sınıfa tatilde başına gelen komik bir olayı anlatıp arkadaşlarını güldürmek istiyor.\n\n<b>Kerem'in konuşması hangi resimdeki konuşmayla aynı amacı taşır?</b>",
  ["3", "1", "2", "4"], "A", "Amaç, dinleyicide yaratılmak istenen etkiye göre belirlenir.", "3'te Ali konuşuyor, dinleyenler gülüyor; amaç eğlendirmektir.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: bilgi vermedir.", "C": "Karıştırılan kavram: ikna etmedir.", "D": "Karıştırılan kavram: duygu paylaşmadır."}, beceri="duruma göre amaç", mantik="K8 durum", **V("V01")))
S.append(Q("O", ["görselli", "metin", "betimleme"], "resim", R + "Can, arkadaşlarına yaptığı resmi gözlerinde canlandıracakları biçimde anlatmak istiyor.\n\n<b>Can'ın kullanması gereken en uygun cümle hangisidir?</b>",
  ["\"Resmimde yeşil dağların eteğinde masmavi, küçük bir göl uzanıyor; gökyüzünde parlak sarı bir güneş var.\"", "\"Bu resmi dün akşam yaptım, sonra yattım.\"", "\"Resim yapmak için önce şövaleyi kurmalısınız.\"", "\"Herkes resim yapmalı, çünkü resim çok faydalıdır.\""], "A", "Betimlemede bir varlık, renk ve biçim gibi özellikleriyle anlatılır.", "A, resmi renk ve konum ayrıntılarıyla anlatır.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: öykülemedir.", "C": "Karıştırılan kavram: açıklamadır.", "D": "Karıştırılan kavram: ikna amaçlıdır."}, beceri="betimleme cümlesi", mantik="K5 anlatım biçimi", **V("V02")))
S.append(Q("K", ["görselli", "metin", "kavram"], "resim", R + "Can, resmini \"Göl, dağların arasında bir ayna gibi parlıyor; kıyısında yemyeşil çimenler var.\" diye anlatıyor.\n\n<b>Can'ın kullandığı anlatım biçimi hangisidir?</b>",
  ["Betimleme", "Öyküleme", "Açıklama", "Tartışma"], "A", "Betimleme, bir şeyi gözde canlandıracak biçimde anlatmaktır.", "Can gölü ve çevresini özellikleriyle anlatmıştır.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: olay anlatılmaz.", "C": "Karıştırılan kavram: bilgi öğretilmez.", "D": "Karıştırılan kavram: karşıt görüş yoktur."}, beceri="anlatım biçimi", mantik="K11 kavram", **V("V02")))
S.append(Q("O", ["görselli", "metin", "öyküleme"], "resim", R + "Dede şöyle anlatıyor: \"Ben küçükken her sabah bu istasyona gelirdim. Bir gün trenin gecikeceğini duyduk; biz de beklerken istasyon şefiyle sohbet ettik. Sonunda tren geldi ve hepimiz alkışladık.\"\n\n<b>Dedenin konuşmasındaki anlatım biçiminin temel özelliği hangisidir?</b>",
  ["Olayları zaman sırasıyla anlatması", "Bir varlığı renk ve biçimiyle tanıtması", "Bir konuyu tanımlarla öğretmesi", "Dinleyicileri bir işi yapmaya çağırması"], "A", "Öykülemede olaylar oluş sırasıyla anlatılır.", "\"Her sabah gelirdim, bir gün duyduk, sonunda geldi\" diye olaylar sıralanmıştır.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: betimlemedir.", "C": "Karıştırılan kavram: açıklamadır.", "D": "Karıştırılan kavram: ikna amaçlıdır."}, beceri="öyküleme özelliği", mantik="K6 özellik", **V("V03")))
S.append(Q("K", ["görselli", "metin", "konu"], "resim", R + "<b>Resimdeki ipucuna göre dedenin konuşmasının konusu en çok hangisidir?</b>",
  ["Eski tren istasyonuyla ilgili bir çocukluk anısı", "Parktaki ağaçların türleri", "Defne ile Ali'nin okul ödevi", "Bir futbol maçı"], "A", "Konuşmanın konusu, konuşmacının düşünce balonu gibi ipuçlarından anlaşılır.", "Düşünce balonunda eski tren istasyonu vardır.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: ipucu yoktur.", "C": "Doğru ama ilgisiz: ipucu yoktur.", "D": "Doğru ama ilgisiz: ipucu yoktur."}, beceri="konu belirleme", mantik="K4b ipucu", **V("V03")))
S.append(Q("O", ["görselli", "metin", "tanıtım"], "resim", R + "Zeynep, okuduğu kitabı sınıfa tanıtıyor.\n\n<b>Zeynep'in tanıtım konuşmasında yer vermesi gereken bilgiler hangileridir?</b>",
  ["Kitabın adı, yazarı, kısaca konusu ve kitabı neden beğendiği", "Kitabı hangi mağazadan, kaç liraya aldığı", "Kitabın sayfa numaralarının yazı tipi", "Kitabı okurken ne yediği"], "A", "Tanıtım konuşmasında tanıtılan şeyin temel özellikleri ve öneri yer alır.", "Panodaki kapak ve beş yıldız; kitabı tanıttığını ve beğendiğini gösterir.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: temel bilgi değildir.", "C": "Doğru ama ilgisiz: temel bilgi değildir.", "D": "Doğru ama ilgisiz: temel bilgi değildir."}, beceri="tanıtım içeriği", mantik="K7b uygulama", **V("V04")))
S.append(Q("K", ["görselli", "metin", "olumsuz"], "resim", R + "Zeynep, okuduğu kitabı sınıfa tanıtıp arkadaşlarının da okumasını istiyor.\n\n<b>Aşağıdakilerden hangisi Zeynep'in konuşmasına <u>uygun değildir</u>?</b>",
  ["Kitabın sonunu ayrıntılarıyla anlatıp merakı ortadan kaldırmak", "Kitabın kapağını göstermek", "Kitabın en sevdiği bölümünden kısaca söz etmek", "Kitaba neden beş yıldız verdiğini açıklamak"], "A", "Tanıtım konuşması merak uyandırmalı, okumaya istek oluşturmalıdır.", "Sonu anlatmak, arkadaşlarının okuma isteğini azaltır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: uygundur.", "C": "Ters ilişki: uygundur.", "D": "Ters ilişki: uygundur."}, beceri="uygun olmayan içerik", mantik="K3 olumsuz", **V("V04")))
S.append(Q("O", ["görselli", "metin", "açıklama"], "resim", R + "Emre, afişteki canlının yaşam döngüsünü anlatıyor.\n\n<b>Aşağıdaki cümlelerden hangisi açıklama biçiminde bir anlatımdır?</b>",
  ["\"Kurbağa yumurtadan iribaş olarak çıkar; iribaş zamanla bacaklanır ve kurbağaya dönüşür.\"", "\"Dün dere kenarında bir kurbağa gördüm ve çok korktum.\"", "\"Kurbağanın parlak yeşil derisi, güneşte zümrüt gibi parlıyordu.\"", "\"Herkes kurbağaları korumak için bir şeyler yapmalı!\""], "A", "Açıklamada bir konu bilgi verilerek öğretilir.", "A, yaşam döngüsünü bilgi vererek anlatır.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: öykülemedir.", "C": "Karıştırılan kavram: betimlemedir.", "D": "Karıştırılan kavram: ikna amaçlıdır."}, beceri="açıklama cümlesi", mantik="K9 ayırt etme", **V("V05")))
S.append(Q("K", ["görselli", "metin", "sıralama"], "resim", R + "<b>Emre'nin açıklamasında aşamaları doğru sırayla anlatabilmesi için afişteki resimlerin sırası hangisi olmalıdır?</b>",
  ["Yumurta - iribaş - bacaklı iribaş - kurbağa", "İribaş - yumurta - kurbağa - bacaklı iribaş", "Kurbağa - bacaklı iribaş - iribaş - yumurta", "Yumurta - bacaklı iribaş - iribaş - kurbağa"], "A", "Açıklayıcı konuşmada süreçler oluş sırasıyla anlatılır.", "Afiş soldan sağa yumurta, iribaş, bacaklı iribaş ve kurbağayı gösterir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: sıra karışmıştır.", "C": "Ters ilişki: sıra terstir.", "D": "Eksik adım: iribaş bacaklanmadan önce gelir."}, beceri="içerik sırası", mantik="K14 sıralama", **V("V05")))
S.append(Q("K", ["grafikli", "metin", "veri"], "grafik", G1 + "\n\n<b>Grafiğe göre en çok seçilen konuşma amacı hangisidir?</b>",
  ["Bilgi verme", "Eğlendirme", "İkna etme", "Duygu paylaşma"], "A", "En yüksek sütun en çok tercihi gösterir.", "Bilgi verme 10 ile en yüksektir.", "Doğru cevap A'dır.",
  {"B": "Grafik okuma hatası: 6'dır.", "C": "Grafik okuma hatası: 5'tir.", "D": "Grafik okuma hatası: en azdır."}, beceri="grafik okuma", mantik="K12 grafik", **V("G01")))
S.append(Q("O", ["grafikli", "metin", "hesap"], "grafik", G1 + "\n\n<b>Bilgi vermeyi seçenler, ikna etmeyi seçenlerden kaç fazladır?</b>",
  ["5", "4", "7", "10"], "A", "Fark, büyük değerden küçük değer çıkarılarak bulunur.", "10 − 5 = 5", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: bilgi-eğlendirme farkıdır.", "C": "Karıştırılan kavram: bilgi-duygu farkıdır.", "D": "Karıştırılan kavram: bilgi vermenin değeridir."}, beceri="grafik hesap", mantik="K15 hesap", **V("G01")))
S.append(Q("Z", ["grafikli", "metin", "öncüllü"], "grafik", G1 + "\n\nI. İkna etmeyi seçenler, bilgi vermeyi seçenlerin yarısıdır.\nII. Eğlendirmeyi seçenler, duygu paylaşmayı seçenlerin iki katıdır.\nIII. Öğrencilerin yarısından fazlası bilgi vermeyi seçmiştir.\n\n<b>Hangileri grafikle desteklenir?</b>",
  ["I ve II", "Yalnız I", "II ve III", "I, II ve III"], "A", "Yargılar grafik değerleriyle sınanır.", "5 = 10 ÷ 2 (I doğru). 6 = 2 × 3 (II doğru). 10 < 12 (III yanlış).", "Doğru olanlar I ve II'dir.",
  {"B": "Eksik adım: II de doğrudur.", "C": "Aşırı genelleme: III yanlıştır.", "D": "Aşırı genelleme: III yanlıştır."}, beceri="grafik yorumu", mantik="K1 öncüllü", sabit_sira=True, **V("G01")))
S.append(Q("Z", ["metin", "bağlam", "uzun şıklı"], "metin", "Ece, sınıfta bir kitap kulübü kurmak istiyor ve arkadaşlarının kulübe katılması için bir konuşma yapacak.\n\n<b>Ece'nin amacına en uygun konuşma içeriği hangisidir?</b>",
  ["Kitap okumanın yararlarını örneklerle anlatmak, kulüpte neler yapılacağını açıklamak ve konuşmasını \"Haydi, siz de aramıza katılın!\" çağrısıyla bitirmek", "Kitapların nasıl basıldığını teknik ayrıntılarıyla anlatmak", "Geçen yaz gittiği tatili baştan sona anlatmak", "Kendi odasındaki kitaplığın rengini ve biçimini uzun uzun betimlemek"], "A", "İkna amaçlı konuşmada gerekçeler ve bir çağrı bulunur.", "A; gerekçe (yararlar), bilgi (etkinlikler) ve çağrı içerir.", "Doğru cevap A'dır.",
  {"B": "Eksik adım: ikna gerekçesi ve çağrı yoktur.", "C": "Doğru ama ilgisiz: konu dışıdır.", "D": "Eksik adım: ikna gerekçesi yoktur."}, beceri="amaca uygun içerik", mantik="K5b gerekçe"))
S.append(Q("O", ["metin", "olumsuz", "yanlış seçim"], "metin", "Dört öğrencinin konuşma amaçları ve seçtikleri içerik şöyledir:\n\nEge: Bilgi vermek için güneş sistemindeki gezegenleri sıraladı.\nNil: Eğlendirmek için komik bir fıkra anlattı.\nBerk: Arkadaşlarını ağaç dikmeye ikna etmek için yalnızca en sevdiği çizgi filmin konusunu anlattı.\nAda: Duygularını paylaşmak için dedesini ilk gördüğü günü anlattı.\n\n<b>Hangi öğrencinin seçtiği içerik amacına <u>uygun değildir</u>?</b>",
  ["Berk", "Ege", "Nil", "Ada"], "A", "İçerik, konuşmanın amacına hizmet etmelidir.", "Çizgi film konusu, ağaç dikmeye ikna etmez.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: amaca uygundur.", "C": "Ters ilişki: amaca uygundur.", "D": "Ters ilişki: amaca uygundur."}, beceri="amaç-içerik uyumu", mantik="K3b yanlış seçim", baglam=False))
S.append(Q("Z", ["metin", "eşleştirme", "anlatım biçimi"], "metin", "I. \"Kapıyı açıp içeri girdim, sonra masanın üstündeki mektubu gördüm.\"\nII. \"Gölün suyu cam gibi berraktı; kıyısında rengârenk çiçekler vardı.\"\nIII. \"Yağmur, buharlaşan suyun bulutlarda yoğunlaşıp yere düşmesiyle oluşur.\"\n\n<b>Cümleler ile anlatım biçimlerinin doğru eşleştirilmesi hangisidir?</b>",
  ["I: öyküleme · II: betimleme · III: açıklama", "I: betimleme · II: öyküleme · III: açıklama", "I: öyküleme · II: açıklama · III: betimleme", "I: açıklama · II: betimleme · III: öyküleme"], "A", "Her cümle anlatım biçiminin özelliğine göre eşleştirilir.", "Olay sırası öyküleme; görünüş betimleme; bilgi verme açıklamadır.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: I ile II karışmıştır.", "C": "Karıştırılan kavram: II ile III karışmıştır.", "D": "Karıştırılan kavram: I ile III karışmıştır."}, beceri="anlatım biçimi eşleştirme", mantik="Tip3k eşleştirme", sabit_sira=True, baglam=False))
S.append(Q("K", ["metin", "düzeltme", "yanlış düşünce"], "metin", "Kaan şöyle diyor: \"Konuşmamın amacını belirlemem gerekmez; ne anlatacağıma konuşurken karar veririm.\"\n\n<b>Kaan'ın düşüncesi hangi biçimde düzeltilirse doğru olur?</b>",
  ["\"Konuşmadan önce amacımı belirler, içeriği ve anlatım biçimini bu amaca göre seçerim.\"", "\"Konuşmadan önce yalnızca kaç dakika konuşacağımı belirlerim.\"", "\"Konuşmamın amacını dinleyicilerim seçer.\"", "\"Konuşmamda her konudan biraz söz ederim.\""], "A", "İçerik ve anlatım biçimi amaca göre seçilir.", "A, amaçtan yola çıkarak seçim yapmayı önerir.", "Doğru cevap A'dır.",
  {"B": "Eksik adım: içerik ve amaç belirlenmez.", "C": "Ters ilişki: amaç konuşmacının seçimidir.", "D": "Ters ilişki: konuşma dağınık olur."}, beceri="amaç belirleme tutumu", mantik="Tip3d düzeltme", baglam=False))
S.append(Q("O", ["metin", "öncüllü", "kural"], "metin", "I. İkna amaçlı bir konuşmada gerekçelere ve dinleyiciye yönelik bir çağrıya yer verilir.\nII. Betimlemede bir varlık, gözde canlanacak biçimde özellikleriyle anlatılır.\nIII. Öykülemede olayların sırası önemli değildir.\n\n<b>Hangileri doğrudur?</b>",
  ["I ve II", "Yalnız I", "I ve III", "II ve III"], "A", "Her amaç ve anlatım biçiminin kendine özgü özellikleri vardır.", "I ve II doğrudur; öykülemede olaylar oluş sırasıyla anlatılır (III yanlış).", "Doğru olanlar I ve II'dir.",
  {"B": "Eksik adım: II de doğrudur.", "C": "Karıştırılan kavram: III yanlıştır.", "D": "Karıştırılan kavram: III yanlıştır."}, beceri="amaç ve anlatım bilgisi", mantik="K1b öncüllü", sabit_sira=True, baglam=False))
S.append(Q("K", ["metin", "sonuç", "tahmin"], "metin", "Irmak, ilkokul öğrencilerine yapacağı konuşmanın konusunu seçerken dinleyicilerinin ilgisini hiç düşünmedi ve \"Vergi sistemi\" konusunu seçti.\n\n<b>Bu seçimin en olası sonucu hangisidir?</b>",
  ["Dinleyicilerin konuyu anlamakta zorlanıp ilgisini kaybetmesi", "Dinleyicilerin konuşmayı çok eğlenceli bulması", "Konuşmanın daha kısa sürmesi", "Dinleyicilerin hemen soru sormaya başlaması"], "A", "Konu seçiminde dinleyicinin yaşı ve ilgisi dikkate alınır.", "Konu, küçük dinleyicilerin düzeyine ve ilgisine uygun değildir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: ilgi çekmez.", "C": "Doğru ama ilgisiz: süreyle ilgisi yoktur.", "D": "Ters ilişki: ilgi düşüktür."}, beceri="konu seçimi sonucu", mantik="K13 sonuç", baglam=False))

O = []
O.append(M("K", "resim", RR + "Resimlerde dört konuşma görülmektedir: 1 Emre küreyi gösteriyor, 2 Defne geri dönüşüm kutusunu gösteriyor, 3 Ali konuşuyor ve dinleyenler gülüyor, 4 Elif elinde fotoğraf, yanında kalp.",
  [("a", "Her resimdeki konuşmanın amacını yazınız.", "1 bilgi verme · 2 ikna etme · 3 eğlendirme · 4 duygu paylaşma", 6),
   ("b", "2 numaralı resimdeki konuşma için dinleyicilere yönelik bir çağrı cümlesi yazınız.", "Örnek: Haydi, atıklarımızı ayrıştırarak doğayı birlikte koruyalım!", 6)],
  "a ve b doğru: 12 puan.", "a'da her amaç 1,5; b 6 puan.", "Amaçlar belirlenememiş.", **W("V01")))
O.append(M("O", "resim", R + "Can, şövaledeki dağ-göl manzarası resmini arkadaşlarına anlatıyor.",
  [("a", "Resmi betimleyen iki cümle yazınız.", "Örnek: Yemyeşil dağların arasında masmavi bir göl uzanıyor. Gökyüzünde parlak sarı bir güneş var.", 6),
   ("b", "Betimlemenin dinleyiciye katkısını yazınız.", "Anlatılanı gözünde canlandırmasını sağlar.", 6)],
  "a ve b doğru: 12 puan.", "a'da her cümle 3; b 6 puan.", "Betimleme yapılamamış.", **W("V02")))
O.append(M("O", "grafik", G1,
  [("a", "En çok ve en az seçilen amacı sayılarıyla yazınız.", "En çok: bilgi verme (10) · En az: duygu paylaşma (3)", 6),
   ("b", "Duygu paylaşma amaçlı bir konuşma için bir konu öneriniz ve hangi anlatım biçimini kullanacağınızı yazınız.", "Örnek: Kardeşimin doğduğu gün; öyküleme.", 6)],
  "a ve b doğru: 12 puan.", "a'da her bilgi 3; b'de konu 3, anlatım biçimi 3 puan.", "Grafik okunamamış.", **W("G01")))
O.append(M("Z", "resim", R + "Emre, tahtadaki afişte kurbağanın yaşam döngüsünü gösteriyor: yumurta, iribaş, bacaklı iribaş, kurbağa.",
  [("a", "Emre'nin konuşmasının amacını ve kullanması gereken anlatım biçimini yazınız.", "Amaç: bilgi vermek · Anlatım biçimi: açıklama", 5),
   ("b", "Yaşam döngüsünü sırasıyla açıklayan iki cümle yazınız.", "Örnek: Kurbağa yumurtadan iribaş olarak çıkar. İribaş zamanla bacaklanır ve kurbağaya dönüşür.", 6)],
  "a ve b doğru: 11 puan.", "a 5; b'de her cümle 3 puan.", "Amaç belirlenememiş.", **W("V05")))
O.append(M("Z", "metin", "Sınıfınızda \"Mahallemiz\" konulu bir konuşma yapacağınızı düşününüz. Konuşmanızın amacını ve içeriğini planlayan en az 8 cümlelik bir yazı yazınız. Yazınızda konuşmanızın amacını (bilgi verme, ikna etme, eğlendirme ya da duygu paylaşma) seçip gerekçesini açıklayınız. Mahallenizi betimleyen iki cümleye ve mahallenizde yaşadığınız bir olayı öyküleyen iki cümleye yer veriniz. Konuşmanızı amacınıza uygun bir cümleyle bitiriniz. Yazınıza bir başlık koyunuz.",
  [], "Ölçütlerin tamamı: 53 puan.", "Başlık 3; amaç ve gerekçe 8; betimleme cümleleri 10; öyküleme cümleleri 10; amaca uygun bitiş 8; içeriğin amaçla uyumu 6; en az 8 cümle 4; yazım-noktalama 4.", "Yazı yazılmamış.",
  puan=53, beklenen="Mahalle konulu konuşma için bir amaç seçip gerekçelendiren; mahalleyi betimleyen ve yaşanan bir olayı öyküleyen cümlelere yer veren; amaca uygun bir bitiş cümlesi kullanan, başlıklı, en az 8 cümlelik yazı.", cevap_mm=130))

bitir(5, K, MET, H, "T5_K3", "Konuşmada Amaç ve İçerik Seçimi", S, O, kok)
