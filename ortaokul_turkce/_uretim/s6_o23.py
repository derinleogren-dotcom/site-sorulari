"""6 · T.O.6.23 · Okuduğunu özetleyebilme · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.O.6.23"; MET = "Okuduğunu özetleyebilme"
H = "1-2. Tema Dilimizin Zenginliği / Bağımsızlık Yolu · 6-9. hafta · özetleme"
GK = "/mnt/project-files/gorseller/turkce/6/T.O.6.23/"
ETIKETLI = {"V01": None}
TARIF = {
 "V01": "Dört numaralı kare: 1'de at ve asker cephede; 2'de köyde bir kadın, askere giden oğluyla vedalaşıyor; 3'te at karlı yolda ilerliyor; 4'te at karanlık ahırda huzursuz.",
 "V02": "Özet haritası: ortada açık kitap; çevresinde altı boş balon: üstte kişi simgesi, sağ üstte yıldız, sağ altta konum işareti, altta takvim, sol altta dişli, sol üstte soru işareti.",
 "V03": "Zaman şeridi: soldan sağa at ve ok-yay, kale, yelkenli gemi, kağnı, bayraklı top; altlarında boş tarih kutuları; şeridin ucunda ok.",
 "V04": "Zeynep masada; önünde bazı satırları sarı fosforla işaretlenmiş uzun bir metin sayfası; sayfadan bir okla küçük, üç satırlık bir karta aktarım.",
 "V05": "Solda uzun metin sayfası; ortada huni; huniye at, kar tanesi ve bayrak giriyor; huninin dışında kalan küçük ayrıntı simgeleri çarpı işaretiyle yere düşüyor; huniden çıkan okla sağda kısa metin kartı.",
 "V06": "Sınıfta Elif tahtanın önünde; tahtada oklarla bağlı üç kutu: at simgesi, kar tanesi ve yol, bayrak; arkadaşları dinliyor.",
 "G01": "Sütun grafik: 6-A sınıfındaki 30 öğrencinin özetlerinde yer verdiği bilgiler (öğrenci sayısı): Kim 28, Ne 26, Nerede 20, Ne zaman 12, Neden 16.",
}
kok, SET, V, W = kur(6, K, TARIF, ETIKETLI)
bar(GK + "T6_O23_G01.png", ["Kim?", "Ne?", "Nerede?", "Ne zaman?", "Neden?"], [28, 26, 20, 12, 16], "Özetlerde yer verilen bilgiler", 30, "Öğrenci sayısı")
R = "Görseli inceleyiniz.\n\n"
T = "\"(1) Kurtuluş Savaşı yıllarıydı. Anadolu'nun küçük bir köyünde yaşayan Hasan, cepheye gitmek için yola çıktı. (2) Hasan'ın beslediği Kır At, sahibinin gidişinden sonra ahırda huzursuzlandı, yemini yemedi. (3) Bir gece ipini koparıp karlı dağ yollarına düştü. (4) Günlerce kar ve soğukta yol aldı; yol kenarındaki çam ağaçları beyaza bürünmüştü. (5) Sonunda cepheye ulaştı ve cephane taşıyan kafileye katıldı. (6) Askerler, kimse getirmeden gelen bu sadık atı görünce çok sevindi.\"\n\n"
KR = "Karelerde 1'de at ve asker cephededir; 2'de köyde bir kadın askere giden oğluyla vedalaşmaktadır; 3'te at karlı yolda ilerlemektedir; 4'te at karanlık ahırda huzursuzdur.\n\n"
BL = "Haritada ortadaki kitabın çevresinde altı balon vardır: üstte kişi, sağ üstte yıldız, sağ altta konum işareti, altta takvim, sol altta dişli, sol üstte soru işareti simgesi.\n\n"
G1 = "Grafikte, 6-A sınıfındaki 30 öğrencinin aynı hikâyeyi özetlerken özetlerinde yer verdiği bilgiler ve bu bilgilere yer veren öğrenci sayısı gösterilmiştir."
S = []
S.append(Q("K", ["görselli", "sıralama", "kareler"], "resim", R + KR + "<b>Kareler hikâyedeki olayların oluş sırasına göre dizildiğinde sıralama hangisi olur?</b>",
  ["2 - 4 - 3 - 1", "1 - 2 - 3 - 4", "4 - 2 - 3 - 1", "2 - 3 - 4 - 1"], "A", "Özette olaylar oluş sırasına göre verilir.", "Önce oğul askere gider (2), at ahırda huzursuzlanır (4), karlı yola düşer (3), cepheye varır (1).", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: numara sırasıdır.", "C": "Ters ilişki: at, sahibi gittikten sonra huzursuzlanır.", "D": "Eksik adım: yola çıkmadan önce ahır sahnesi gelir."}, beceri="olay sıralama", mantik="K9 sıralama", sabit_sira=True, **V("V01")))
S.append(Q("K", ["görselli", "giriş", "kareler"], "resim", R + KR + "<b>Bu hikâyenin özetinde giriş bölümünde anlatılması gereken olay hangi karede gösterilmiştir?</b>",
  ["2", "1", "3", "4"], "A", "Giriş, olayı başlatan durumu verir.", "Her şey oğulun askere gitmesiyle başlar.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: sonuçtur.", "C": "Karıştırılan kavram: gelişmedir.", "D": "Karıştırılan kavram: gelişmenin başıdır."}, beceri="giriş bölümünü belirleme", mantik="K2 belirleme", sabit_sira=True, **V("V01")))
S.append(Q("O", ["görselli", "5N1K", "harita"], "resim", R + BL + T + "<b>Bu metnin özet haritasında takvim simgeli balona hangi bilgi yazılmalıdır?</b>",
  ["Kurtuluş Savaşı yılları", "Anadolu'nun küçük bir köyü", "Hasan ve Kır At", "Sahibine ulaşmak istemesi"], "A", "Takvim \"Ne zaman?\" sorusunu simgeler.", "Metin \"Kurtuluş Savaşı yıllarıydı\" diye başlar.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: \"Nerede?\" balonudur.", "C": "Karıştırılan kavram: \"Kim?\" balonudur.", "D": "Karıştırılan kavram: \"Neden?\" balonudur."}, beceri="5N1K", mantik="Tip2 5N1K", **V("V02")))
S.append(Q("Z", ["görselli", "5N1K", "uygulama"], "resim", R + BL + T + "<b>Soru işareti simgeli balona yazılacak bilgi en doğru biçimde hangisidir?</b>",
  ["Kır At, sahibinden ayrı kalmaya dayanamadığı için yola düşmüştür.", "Kır At, karlı dağ yollarında günlerce yürümüştür.", "Kır At, cephane taşıyan kafileye katılmıştır.", "Askerler atı görünce sevinmiştir."], "A", "Soru işareti \"Neden?\" sorusunu simgeler.", "At, sahibi gittikten sonra huzursuzlanıp ipini koparmıştır.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: \"Nasıl?\" sorusunun cevabıdır.", "C": "Karıştırılan kavram: \"Ne?\" sorusunun cevabıdır.", "D": "Karıştırılan kavram: sonuçtur."}, beceri="neden bilgisini bulma", mantik="K7 uygulama", **V("V02")))
S.append(Q("O", ["görselli", "zaman şeridi", "tarih"], "resim", R + "Zaman şeridinde soldan sağa at ve ok-yay, kale, yelkenli gemi, kağnı, bayraklı top simgeleri vardır. Altlarındaki kutulara sırasıyla 1071, 1453, 1919, 1921 ve 1922 yazılacaktır.\n\n<b>Bir okuma metnini özetlerken bu şeritten yararlanan öğrenci, \"1919\" yazılan kutunun üstündeki simgeyi hangi olayla eşleştirmelidir?</b>",
  ["Mustafa Kemal'in Samsun'a çıkışı", "Malazgirt Zaferi", "İstanbul'un fethi", "Büyük Taarruz"], "A", "Zaman şeridinde tarih ve simge birlikte okunur.", "1919 kutusunun üstünde gemi vardır; gemiyle kıyıya çıkış Samsun'a çıkıştır.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: 1071'dir.", "C": "Karıştırılan kavram: 1453'tür.", "D": "Karıştırılan kavram: 1922'dir."}, beceri="zaman şeridi okuma", mantik="K10 zaman şeridi", **V("V03")))
S.append(Q("Z", ["görselli", "zaman şeridi", "işlev"], "resim", R + "Zaman şeridinde soldan sağa at ve ok-yay, kale, yelkenli gemi, kağnı, bayraklı top simgeleri ve altlarında tarih kutuları vardır.\n\n<b>Tarihî olayları anlatan bir metni özetlerken böyle bir zaman şeridi kullanmanın en önemli yararı nedir?</b>",
  ["Olayları oluş sırasına göre düzenlemeyi kolaylaştırır.", "Metindeki bütün ayrıntıları korur.", "Metni daha uzun hâle getirir.", "Kişilerin duygularını ayrıntılı anlatır."], "A", "Özette olaylar zaman sırasıyla verilir.", "Şerit, olayları tarihleriyle soldan sağa dizmektedir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: özet ayrıntıyı ayıklar.", "C": "Ters ilişki: özet kısaltır.", "D": "Doğru ama ilgisiz: şerit duygu göstermez."}, beceri="zaman şeridinin işlevi", mantik="K6 neden", **V("V03")))
S.append(Q("O", ["görselli", "not alma", "ipucu"], "resim", R + "<b>Görselde Zeynep'in özet yazmadan önce yaptığı çalışma en doğru biçimde hangisidir?</b>",
  ["Uzun metinde önemli yerleri işaretleyip bunları kısa notlara dönüştürmektedir.", "Metni baştan sona aynen kartına kopyalamaktadır.", "Metindeki bütün satırları silmektedir.", "Metne yeni olaylar eklemektedir."], "A", "Özetlemede önce ana olaylar seçilir.", "Sayfada yalnızca bazı satırlar sarıyla işaretlenmiş, ok küçük karta gitmektedir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: kart çok kısadır.", "C": "Doğru ama ilgisiz: silme yoktur.", "D": "Karıştırılan kavram: özete ekleme yapılmaz."}, beceri="özet hazırlığı", mantik="K4c görsel ipucu", **V("V04")))
S.append(Q("K", ["görselli", "kavram", "özet"], "resim", R + "Zeynep, işaretlediği yerlerden kısa bir kart hazırlamıştır.\n\n<b>Zeynep'in kartında yer alacak metin türü olan \"özet\" en doğru biçimde nasıl tanımlanır?</b>",
  ["Bir metindeki ana olay ve düşüncelerin kısa ve öz biçimde, kendi cümlelerimizle anlatılmasıdır.", "Bir metnin kelimesi kelimesine yeniden yazılmasıdır.", "Bir metin hakkında yalnızca kişisel beğeninin belirtilmesidir.", "Bir metne yeni bölümler eklenmesidir."], "A", "Özet, metni kısaltarak özünü verir.", "Uzun metinden kısa karta aktarım, özün alınmasıdır.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: kopyalamadır.", "C": "Karıştırılan kavram: değerlendirmedir.", "D": "Ters ilişki: özet ekleme yapmaz."}, beceri="özet kavramı", mantik="K11 kavram", **V("V04")))
S.append(Q("Z", ["görselli", "huni", "olumsuz"], "resim", R + "Huniye at, kar tanesi ve bayrak simgeleri girmekte, küçük ayrıntılar ise dışarıda kalmaktadır; huniden kısa bir metin kartı çıkmaktadır.\n\n<b>Görsele göre özet yazarken aşağıdakilerden hangisi <u>yapılmaz</u>?</b>",
  ["Metindeki bütün ayrıntıları özete aynen aktarmak", "Ana olayları seçmek", "Metni kısaltmak", "Önemsiz ayrıntıları ayıklamak"], "A", "Özette yalnızca ana olaylar yer alır.", "Huni, ayrıntıları dışarıda bırakmaktadır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: huniye giren simgelerdir.", "C": "Ters ilişki: uzun metin kısa karta dönüşür.", "D": "Ters ilişki: ayrıntılar dışarıda kalır."}, beceri="özetleme ilkeleri", mantik="K3 olumsuz", **V("V05")))
S.append(Q("O", ["görselli", "huni", "ayrıntı"], "resim", R + "Huniye at, kar tanesi ve bayrak simgeleri girmekte, küçük ayrıntılar ise dışarıda kalmaktadır.\n\n" + T + "<b>Bu metin huniden geçirildiğinde aşağıdaki bilgilerden hangisi dışarıda kalır?</b>",
  ["Yol kenarındaki çam ağaçlarının beyaza bürünmesi", "Kır At'ın karlı dağ yollarına düşmesi", "Kır At'ın cepheye ulaşması", "Hasan'ın cepheye gitmesi"], "A", "Olay akışını etkilemeyen ayrıntı özete alınmaz.", "Çam ağaçları betimlemesi olayı ilerletmez.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: kar simgesiyle ana olaydır.", "C": "Karıştırılan kavram: bayrak simgesiyle sonuçtur.", "D": "Karıştırılan kavram: olayı başlatır."}, beceri="ayrıntı ayıklama", mantik="K3b ayrıntı ayıklama", **V("V05")))
S.append(Q("O", ["görselli", "giriş-gelişme-sonuç", "çıkarım"], "resim", R + "Elif'in tahtadaki akışında oklarla bağlı üç kutu vardır: 1. kutuda at, 2. kutuda kar tanesi ve yol, 3. kutuda bayrak simgesi.\n\n" + T + "<b>Akıştaki 2. kutu, metnin hangi cümlelerini özetlemektedir?</b>",
  ["3 ve 4", "1 ve 2", "5 ve 6", "2 ve 5"], "A", "Gelişme bölümü olayın ilerleyişini verir.", "Kar ve yol, atın karlı dağ yollarındaki yolculuğudur.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: giriştir.", "C": "Karıştırılan kavram: sonuçtur.", "D": "Karıştırılan kavram: farklı bölümlerdir."}, beceri="bölüm-cümle eşleştirme", mantik="K4 çıkarım", sabit_sira=True, **V("V06")))
S.append(Q("Z", ["görselli", "giriş-gelişme-sonuç", "üretme"], "resim", R + "Elif'in tahtadaki akışında oklarla bağlı üç kutu vardır: 1. kutuda at, 2. kutuda kar tanesi ve yol, 3. kutuda bayrak simgesi.\n\n" + T + "<b>Elif'in 3. kutu için kuracağı özet cümlesi en uygun hangisidir?</b>",
  ["Kır At cepheye ulaşıp cephane kafilesine katılır ve askerleri sevindirir.", "Kır At ahırda huzursuzlanıp yemini yemez.", "Hasan cepheye gitmek için köyden ayrılır.", "Kır At günlerce karlı yollarda ilerler."], "A", "Sonuç kutusu olayın nasıl bittiğini verir.", "Bayrak, cepheye ulaşma ve sevinci simgeler.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: giriş-gelişmedir.", "C": "Karıştırılan kavram: giriştir.", "D": "Karıştırılan kavram: gelişmedir."}, beceri="sonuç cümlesi kurma", mantik="K13 içerik üretme", **V("V06")))
S.append(Q("K", ["grafikli", "5N1K", "veri"], "grafik", G1 + "\n\n<b>Grafiğe göre öğrencilerin özetlerinde en az yer verdikleri bilgi hangisidir?</b>",
  ["Ne zaman?", "Neden?", "Nerede?", "Kim?"], "A", "En kısa sütun okunur.", "\"Ne zaman?\" 12'dir.", "Doğru cevap A'dır.",
  {"B": "Grafik okuma hatası: 16'dır.", "C": "Grafik okuma hatası: 20'dir.", "D": "Ters ilişki: en çok yer verilendir."}, beceri="grafik okuma", mantik="K12 grafik", **V("G01")))
S.append(Q("O", ["grafikli", "5N1K", "hesap"], "grafik", G1 + "\n\n<b>Özetinde \"Neden?\" sorusunun cevabına yer vermeyen öğrenci sayısı kaçtır?</b>",
  ["14", "16", "12", "18"], "A", "Toplamdan yer verenler çıkarılır.", "30 - 16 = 14", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: yer verenlerdir.", "C": "Grafik okuma hatası: \"Ne zaman?\" değeridir.", "D": "İşlem hatası: \"Ne zaman?\" için yer vermeyenlerdir."}, beceri="grafik hesap", mantik="K15 hesap", **V("G01")))
S.append(Q("Z", ["grafikli", "öncüllü", "yorum"], "grafik", G1 + "\n\nI. Öğrencilerin çoğu, olayın kahramanlarını özetlerine yazmıştır.\nII. Özetlerin yarısından fazlasında olayın zamanı eksiktir.\nIII. Bütün öğrenciler olayın nerede geçtiğini yazmıştır.\n\n<b>Numaralanmış yargılardan hangileri grafikle desteklenir?</b>",
  ["I ve II", "Yalnız I", "II ve III", "I, II ve III"], "A", "Yargılar grafik değerleriyle sınanır.", "Kim 28 (I doğru); Ne zaman 12, eksik 18 (II doğru); Nerede 20, 30 değil (III yanlış).", "Doğru olanlar I ve II'dir.",
  {"B": "Eksik adım: II de doğrudur.", "C": "Aşırı genelleme: III yanlıştır.", "D": "Aşırı genelleme: III yanlıştır."}, beceri="grafik yorumu", mantik="K1 öncüllü", sabit_sira=True, **V("G01")))
S.append(Q("Z", ["metin", "bağlam", "uzun şıklı"], "metin", T + "<b>Bu metnin özeti en doğru biçimde hangisidir?</b>",
  ["Kurtuluş Savaşı yıllarında sahibi cepheye giden Kır At, ayrılığa dayanamayıp ipini koparır; karlı yollarda günlerce yürüyerek cepheye ulaşır ve askerleri sevindirir.", "Anadolu'nun küçük bir köyünde yaşayan Hasan'ın Kır At'ı, yol kenarındaki çam ağaçları beyaza bürünmüşken karlı dağ yollarında yürür.", "Kır At, ahırda huzursuzlanıp yemini yemez ve bir gece ipini koparır; bu olay köyde herkesi şaşırtır ve atı uzun süre ararlar.", "Hasan cepheye gider, orada cephane taşıyan kafilede görev alır ve savaşın sonunda köyüne dönerek atına kavuşur."], "A", "Özet, giriş-gelişme-sonucu kısaca ve doğru verir.", "A seçeneği başlangıcı, yolculuğu ve sonucu kapsar.", "Doğru cevap A'dır.",
  {"B": "Eksik adım: sonuç yoktur, ayrıntı vardır.", "C": "Karıştırılan kavram: metinde olmayan bilgi eklenmiştir.", "D": "Ters ilişki: metindeki olay değiştirilmiştir."}, beceri="özeti seçme", mantik="K14 uzun şıklı", baglam=True))
S.append(Q("O", ["metin", "bağlam", "boşluk"], "metin", T + "Bir öğrenci bu metnin özetini şöyle yazmıştır: \"Sahibi cepheye giden Kır At, ---- ve sonunda cepheye ulaşır.\"\n\n<b>Bu özette boş bırakılan yere aşağıdakilerden hangisi getirilmelidir?</b>",
  ["ipini koparıp karlı yollarda günlerce yol alır", "yol kenarındaki beyaz çamlara bakar", "köydeki komşularıyla vedalaşır", "ahırda rahatça yemini yer"], "A", "Boşluğa gelişmeyi özetleyen ana olay getirilir.", "3 ve 4. cümleler gelişmedir.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: ayrıntıdır.", "C": "Doğru ama ilgisiz: metinde yoktur.", "D": "Ters ilişki: yemini yememiştir."}, beceri="özeti tamamlama", mantik="K8 boşluk", baglam=True))
S.append(Q("K", ["metin", "kural", "ayırt etme"], "metin", "I. Olayları oluş sırasına göre vermek\nII. Kendi cümlelerimizi kullanmak\nIII. Metne kendi yorumlarımızı eklemek\nIV. Ana olayları seçmek\n\n<b>Numaralanmış maddelerden hangisi özet yazarken uyulması gereken bir kural <u>değildir</u>?</b>",
  ["III", "I", "II", "IV"], "A", "Özet metne sadık kalır; yorum eklenmez.", "III yorum eklemektir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: kuraldır.", "C": "Ters ilişki: kuraldır.", "D": "Ters ilişki: kuraldır."}, beceri="özet kuralları", mantik="Tip3d ayırt etme", sabit_sira=True))
S.append(Q("O", ["metin", "kendi cümleleri", "uygulama"], "metin", "\"Hasan'ın beslediği Kır At, sahibinin gidişinden sonra ahırda huzursuzlandı, yemini yemedi.\"\n\n<b>Bu cümleyi anlamını koruyarak kendi cümlesiyle ve kısaltarak özetleyen ifade hangisidir?</b>",
  ["Kır At, sahibinin yokluğunda rahat edemedi.", "Hasan'ın beslediği Kır At, sahibinin gidişinden sonra ahırda huzursuzlandı, yemini yemedi.", "Kır At, ahırda yemini iştahla yedi.", "Hasan, atını ahıra bağlayıp gitti ve çok üzüldü."], "A", "Özette anlam korunur ve kendi cümlelerimiz kullanılır.", "A, cümlenin özünü kısa ve farklı sözcüklerle verir.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: cümle aynen kopyalanmış, kısaltılmamıştır.", "C": "Ters ilişki: anlam bozulmuştur.", "D": "Karıştırılan kavram: odak ata değil Hasan'a kaymıştır."}, beceri="kendi cümleleriyle özetleme", mantik="K7b yeniden ifade"))
S.append(Q("Z", ["metin", "5N1K", "eşleştirme"], "metin", T + "I. Kim?   a) Kurtuluş Savaşı yılları\nII. Nerede?   b) Kır At\nIII. Ne zaman?   c) Anadolu'da bir köyden cepheye uzanan karlı yollar\n\n<b>Sorular metne göre cevaplarıyla doğru eşleştirildiğinde hangisi elde edilir?</b>",
  ["I-b, II-c, III-a", "I-a, II-b, III-c", "I-c, II-a, III-b", "I-b, II-a, III-c"], "A", "5N1K soruları metindeki bilgilerle eşleştirilir.", "Kahraman Kır At, yer köy ve yollar, zaman Kurtuluş Savaşı yıllarıdır.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: sıra eşleştirilmiştir.", "C": "Karıştırılan kavram: soru-cevap karışmıştır.", "D": "Karıştırılan kavram: yer ve zaman karışmıştır."}, beceri="5N1K eşleştirme", mantik="Tip3k eşleştirme", sabit_sira=True))
O = []
O.append(M("K", "resim", R + KR.strip(),
  [("a", "Kareleri olayların oluş sırasına göre numaralarıyla yazınız.", "2 - 4 - 3 - 1", 6),
   ("b", "Karelerden yararlanarak hikâyeyi iki cümleyle özetleyiniz.", "Örnek: Sahibi askere giden at, ayrılığa dayanamayıp karlı yollara düşer. Günlerce yürüyerek cepheye ulaşır.", 6)],
  "a ve b doğru: 12 puan.", "a 6; b'de her cümle 3 puan.", "Sıralama yapılamamış.", **W("V01")))
O.append(M("O", "resim", R + BL + T.strip(),
  [("a", "Kişi, konum işareti ve takvim simgeli balonlara yazılacak bilgileri yazınız.", "Kim: Kır At (ve Hasan) · Nerede: Anadolu'da bir köy, karlı dağ yolları, cephe · Ne zaman: Kurtuluş Savaşı yılları", 6),
   ("b", "Dişli (nasıl) ve soru işareti (neden) simgeli balonlara yazılacak bilgileri yazınız.", "Nasıl: İpini koparıp karlı yollarda günlerce yürüyerek · Neden: Sahibinden ayrı kalmaya dayanamadığı için", 6)],
  "a ve b doğru: 12 puan.", "a'da her bilgi 2; b'de her bilgi 3 puan.", "Bilgiler bulunamamış.", **W("V02")))
O.append(M("O", "grafik", G1,
  [("a", "Özetlerde en çok ve en az yer verilen bilgileri öğrenci sayılarıyla yazınız.", "En çok: Kim? (28) · En az: Ne zaman? (12)", 6),
   ("b", "Grafiğe dayanarak sınıfa özet yazmayla ilgili bir öneri yazınız.", "Örnek: Özet yazarken olayın ne zaman geçtiğini mutlaka belirtin.", 6)],
  "a ve b doğru: 12 puan.", "a'da her bilgi 3; b 6 puan.", "Grafik okunamamış.", **W("G01")))
O.append(M("Z", "resim", R + "Huniye at, kar tanesi ve bayrak simgeleri girmekte, küçük ayrıntılar ise dışarıda kalmaktadır.\n\n" + T.strip(),
  [("a", "Metinden özete alınmaması gereken bir ayrıntıyı yazınız ve nedenini açıklayınız.", "Çam ağaçlarının beyaza bürünmesi; olayın akışını etkilemeyen bir betimlemedir.", 5),
   ("b", "Huninin simgelediği özetleme adımını bir cümleyle açıklayınız.", "Metindeki ana olaylar seçilir, ayrıntılar ayıklanır ve metin kısaltılır.", 6)],
  "a ve b doğru: 11 puan.", "a'da ayrıntı 2, neden 3; b 6 puan.", "Ayrıntı belirlenememiş.", **W("V05")))
O.append(M("Z", "metin", "Son okuduğunuz bir hikâyeyi ya da yukarıdaki metni özetleyiniz. Özetiniz 5-7 cümle olsun; giriş, gelişme ve sonuç bölümlerini içersin. Kim, ne, nerede, ne zaman, nasıl ve neden sorularının cevaplarına yer veriniz. Kendi cümlelerinizi kullanınız, ayrıntılara ve kendi yorumlarınıza yer vermeyiniz.",
  [], "Ölçütlerin tamamı: 53 puan.", "Ana olayların seçimi 12; olayların doğru sırası 8; giriş-gelişme-sonuç 8; 5N1K bilgileri (her biri 2) 12; kendi cümleleriyle yazma 6; ayrıntı ve yorum olmaması 3; yazım-noktalama 4.", "Özet yazılmamış.",
  puan=53, beklenen="Ana olayları oluş sırasıyla veren, 5N1K bilgilerini içeren, kendi cümleleriyle yazılmış, ayrıntı ve yorumdan arınmış 5-7 cümlelik özet.", cevap_mm=110))
bitir(6, K, MET, H, "T6_O23", "Özetleme", S, O, kok)
