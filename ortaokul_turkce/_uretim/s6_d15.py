"""6 · T.D.6.15 · Bilgilendirici metinde anahtar kelimeleri belirlemeye yönelik çözümleme yapabilme · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.D.6.15"; MET = "Bilgilendirici metinde anahtar kelimeleri belirlemeye yönelik çözümleme yapabilme"
H = "1. Tema Dilimizin Zenginliği · 1-6. hafta · dinlediği bilgilendirici metinde anahtar kelimeler"
GK = "/mnt/project-files/gorseller/turkce/6/T.D.6.15/"
ETIKETLI = {}
TARIF = {
 "V01": "Televizyonda çay belgeseli: yamaçta sıra sıra yeşil çay çalıları, sırtında sepetle çay toplayan kadın, tepede sis bulutu, aşağıda fabrika.",
 "V02": "Projeksiyonda zeytin belgeseli: geniş gövdeli zeytin ağacı, altına serili örtüye düşen zeytinler, sırıkla ağaca vuran çiftçi, yanda zeytinyağı şişesi.",
 "V03": "Tablette güneş enerjisi belgeseli: güneşten ışık okları, çatıda güneş paneli, panelden kabloyla pile ve evin içindeki yanan ampule bağlantı.",
 "V04": "Televizyonda bölünmüş ekran: solda geniş buz kütlesi üstünde iki fok; sağda küçük, kırık buz parçaları, yükselmiş deniz, yüksek gösteren termometre.",
 "V05": "Projeksiyonda tabak modeli: dörde bölünmüş tabakta salata, elma, ekmek, balık; yanında süt ve su bardağı; sunum yapan doktor.",
 "V06": "Elif tablette arı belgeseli izliyor; önündeki not kâğıdında beş kutu: 1, 3 ve 5. kutularda kısa çizgi; 2 ve 4. kutularda uzun cümle çizgisi ve üstü kırmızıyla çizili.",
 "G01": "Sütun grafik: arı belgeselinde sözcüklerin tekrar sayısı: bal 9, polen 7, kovan 6, çiçek 4, renk 1.",
}
kok, SET, V, W = kur(6, K, TARIF, ETIKETLI)
bar(GK + "T6_D15_G01.png", ["bal", "polen", "kovan", "çiçek", "renk"], [9, 7, 6, 4, 1], "Belgeselde sözcüklerin tekrar sayısı", 10, "Tekrar sayısı")
R = "Görseli inceleyiniz.\n\n"
CY = "Çay belgeselinde yamaçta sıra sıra yeşil çay çalıları, sırtında sepetle çay toplayan bir kadın, tepede sis ve aşağıda bir fabrika görülmektedir. Anlatıcı şöyle der: \"Çay, nemli ve yağışlı iklimi sever. Rize'nin yamaçlarındaki çay bahçelerinde yapraklar elle toplanır, sepetlerle fabrikaya taşınır ve orada kurutularak işlenir.\"\n\n"
ZY = "Zeytin belgeselinde geniş gövdeli bir zeytin ağacı, ağacın altına serili örtüye düşen zeytinler, sırıkla dallara vuran bir çiftçi ve bir zeytinyağı şişesi görülmektedir. Anlatıcı şöyle der: \"Ege'de zeytin hasadı sonbaharda başlar. Çiftçiler dallara sırıkla vurarak zeytinleri örtülere düşürür. Toplanan zeytinler sıkılarak zeytinyağı elde edilir.\"\n\n"
GN = "Güneş enerjisi belgeselinde güneşten çatıdaki panellere ışık okları gitmekte, panelden çıkan kablo bir pile ve evin içindeki yanan ampule bağlanmaktadır. Anlatıcı şöyle der: \"Güneş panelleri güneş ışığını elektrik enerjisine dönüştürür. Bu enerji pillerde depolanır ve gece de kullanılabilir.\"\n\n"
BZ = "Belgeselin bölünmüş ekranında solda üzerinde iki fok bulunan geniş bir buz kütlesi; sağda küçülmüş, kırılmış buz parçaları, yükselmiş deniz ve yüksek gösteren bir termometre vardır. Anlatıcı şöyle der: \"Küresel ısınma nedeniyle buzullar eriyor, deniz seviyesi yükseliyor ve kutup hayvanlarının yaşam alanları daralıyor.\"\n\n"
TB = "Sunumda doktor, dörde bölünmüş bir tabak modelini göstermektedir: bölümlerde salata, elma, ekmek ve balık; yanında bir bardak süt ve su vardır. Doktor şöyle der: \"Dengeli beslenmek için tabağımızın yarısını sebze ve meyveye, kalanını tahıl ve proteine ayırmalıyız. Süt ve suyu da unutmamalıyız.\"\n\n"
NT = "Elif tabletinde arı belgeseli izlerken not almaktadır. Not kâğıdında beş kutu vardır: 1, 3 ve 5. kutulara kısa birer sözcük; 2 ve 4. kutulara ise uzun birer cümle yazmış, sonra bu iki kutunun üstünü çizmiştir.\n\n"
G1 = "Grafikte, izlenen arı belgeselinde anlatıcının bazı sözcükleri kaç kez tekrarladığı verilmiştir."
S = []
S.append(Q("K", ["görselli", "anahtar kelime", "seçim"], "resim", R + CY + "<b>Bu bölümün anahtar kelimeleri en doğru biçimde hangisinde verilmiştir?</b>",
  ["Çay, nemli iklim, toplama, fabrika", "Yamaç, sis, kadın, yeşil", "Sever, elle, orada, sepetlerle", "Rize, bulut, gökyüzü, fabrika bacası"], "A", "Anahtar kelimeler metnin ana bilgisini taşır.", "Çayın yetiştiği iklim, toplanması ve işlenmesi ana bilgilerdir.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: görsel ayrıntılardır.", "C": "Karıştırılan kavram: ana kavram değildir.", "D": "Doğru ama ilgisiz: ayrıntıdır."}, beceri="anahtar kelime seçimi", mantik="K2 belirleme", **V("V01")))
S.append(Q("O", ["görselli", "anahtar kelime", "görsel"], "resim", R + CY + "<b>Görseldeki hangi öge \"işlenir\" anahtar kelimesiyle doğrudan ilişkilidir?</b>",
  ["Aşağıdaki fabrika", "Tepedeki sis", "Kadının sırtındaki sepet", "Yeşil çay çalıları"], "A", "Anahtar kelime görseldeki karşılığıyla eşleştirilir.", "Çay fabrikada kurutularak işlenir.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: nemli iklimle ilgilidir.", "C": "Karıştırılan kavram: taşımayla ilgilidir.", "D": "Karıştırılan kavram: yetiştirmeyle ilgilidir."}, beceri="kelime-görsel eşleştirme", mantik="K6 eşleştirme", **V("V01")))
S.append(Q("O", ["görselli", "anahtar kelime", "süreç"], "resim", R + ZY + "<b>Anlatıcının sözlerinde zeytinyağı elde etme sürecini sırasıyla veren anahtar kelimeler hangisidir?</b>",
  ["Hasat - sırıkla vurma - örtüye düşürme - sıkma", "Sıkma - hasat - örtü - sırık", "Ege - sonbahar - çiftçi - şişe", "Örtü - şişe - ağaç - gövde"], "A", "Süreç anlatan metinde anahtar kelimeler sırayı da taşır.", "Hasat başlar, dallara vurulur, zeytin örtüye düşer, sıkılır.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: sıra karışmıştır.", "C": "Doğru ama ilgisiz: süreç adımı değildir.", "D": "Doğru ama ilgisiz: nesnelerdir."}, beceri="süreç kelimeleri", mantik="K9 sıralama", sabit_sira=True, **V("V02")))
S.append(Q("Z", ["görselli", "anahtar kelime", "olumsuz"], "resim", R + ZY + "<b>Aşağıdakilerden hangisi bu bölüm için bir anahtar kelime <u>değildir</u>?</b>",
  ["Gövde", "Zeytin", "Hasat", "Zeytinyağı"], "A", "Anahtar kelime, ana bilgiyi taşıyan sözcüktür.", "Anlatıcı gövdeden söz etmez; yalnızca görselde vardır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: ana konudur.", "C": "Ters ilişki: ana bilgidir.", "D": "Ters ilişki: sürecin sonucudur."}, beceri="anahtar olmayanı bulma", mantik="K3 olumsuz", **V("V02")))
S.append(Q("K", ["görselli", "enerji", "eşleştirme"], "resim", R + GN + "<b>\"Depolanır\" anahtar kelimesi görseldeki hangi ögeyle ilgilidir?</b>",
  ["Pil", "Güneş", "Panel", "Ampul"], "A", "Anahtar kelime işlevi gösteren ögeyle eşleştirilir.", "Enerji pilde depolanır.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: enerji kaynağıdır.", "C": "Karıştırılan kavram: dönüştürücüdür.", "D": "Karıştırılan kavram: tüketen ögedir."}, beceri="kelime-öge eşleştirme", mantik="K4c görsel ipucu", sabit_sira=True, **V("V03")))
S.append(Q("O", ["görselli", "enerji", "özet"], "resim", R + GN + "<b>Bu bölümün anahtar kelimeleriyle kurulan en doğru özet cümlesi hangisidir?</b>",
  ["Güneş panelleri ışığı elektriğe dönüştürür; enerji pilde depolanıp gece de kullanılır.", "Evin çatısı kırmızıdır ve bahçesi yeşildir.", "Güneş sabah doğar, akşam batar.", "Ampuller ev içinde ışık verir."], "A", "Anahtar kelimeler, metnin özünü kuran cümlede birleşir.", "Panel, dönüştürme, elektrik, depolama ana kavramlardır.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: görsel ayrıntıdır.", "C": "Doğru ama ilgisiz: genel bilgidir.", "D": "Eksik adım: tek ögeye dayanır."}, beceri="anahtar kelimeyle özet", mantik="K13 içerik üretme", **V("V03")))
S.append(Q("Z", ["görselli", "buzul", "karşılaştırma"], "resim", R + BZ + "<b>Ekranın iki yarısı karşılaştırıldığında anlatıcının hangi anahtar kelimeleri görselleştirildiği anlaşılır?</b>",
  ["Buzul erimesi, deniz seviyesi, küresel ısınma", "Fok, renk, mavi", "Buz, kutup, kar tanesi", "Termometre, ekran, televizyon"], "A", "Karşılaştırmalı görüntü anahtar değişimi gösterir.", "Küçülen buz, yükselen deniz ve yüksek termometre bu kavramları gösterir.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: ayrıntıdır.", "C": "Eksik adım: değişim yoktur.", "D": "Doğru ama ilgisiz: araçtır."}, beceri="görseldeki anahtar kavram", mantik="Tip2 karşılaştırma", **V("V04")))
S.append(Q("K", ["görselli", "buzul", "neden-sonuç"], "resim", R + BZ + "<b>Anahtar kelimeler arasındaki neden-sonuç ilişkisi hangisinde doğru kurulmuştur?</b>",
  ["Küresel ısınma → buzulların erimesi → deniz seviyesinin yükselmesi", "Deniz seviyesinin yükselmesi → küresel ısınma → buzulların erimesi", "Buzulların erimesi → küresel ısınma → foklar", "Foklar → buzullar → termometre"], "A", "Anahtar kelimeler arasındaki ilişki metnin mantığını gösterir.", "Isınma erimeye, erime deniz yükselmesine yol açar.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: neden-sonuç terstir.", "C": "Ters ilişki: neden-sonuç terstir.", "D": "Doğru ama ilgisiz: ilişki kurulmamıştır."}, beceri="kelimeler arası ilişki", mantik="K2b ilişki", sabit_sira=True, **V("V04")))
S.append(Q("O", ["görselli", "beslenme", "anahtar kelime"], "resim", R + TB + "<b>Doktorun konuşmasının ana anahtar kelimesi hangisidir?</b>",
  ["Dengeli beslenme", "Balık", "Bardak", "Tabak"], "A", "Ana anahtar kelime, konuşmanın tamamını kapsar.", "Bütün öneriler dengeli beslenmeye yöneliktir.", "Doğru cevap A'dır.",
  {"B": "Eksik adım: tek bir besindir.", "C": "Doğru ama ilgisiz: araçtır.", "D": "Karıştırılan kavram: model nesnesidir."}, beceri="ana anahtar kelime", mantik="K11 kavram", **V("V05")))
S.append(Q("Z", ["görselli", "beslenme", "öncüllü"], "resim", R + TB + "I. \"Sebze ve meyve\" anahtar kelimesi tabağın yarısıyla ilgilidir.\nII. \"Tahıl ve protein\" anahtar kelimesi ekmek ve balıkla eşleşir.\nIII. \"Doktor\" sözcüğü konuşmanın anahtar kelimelerinden biridir.\n\n<b>Numaralanmış yargılardan hangileri doğrudur?</b>",
  ["I ve II", "Yalnız I", "II ve III", "I, II ve III"], "A", "Anahtar kelime, konuşmanın içeriğini taşır; konuşanı değil.", "I ve II içeriğe dayanır; doktor konuşmacıdır, anahtar kelime değildir.", "Doğru olanlar I ve II'dir.",
  {"B": "Eksik adım: II de doğrudur.", "C": "Karıştırılan kavram: III yanlıştır.", "D": "Karıştırılan kavram: III yanlıştır."}, beceri="anahtar kelime değerlendirme", mantik="K1 öncüllü", sabit_sira=True, **V("V05")))
S.append(Q("O", ["görselli", "not alma", "hata"], "resim", R + NT + "<b>Elif'in 2 ve 4. kutuların üstünü çizmesinin en olası nedeni nedir?</b>",
  ["Anahtar kelime yerine uzun cümle yazdığını fark etmesi", "Kutulara yanlış renkli kalemle yazması", "Belgeselin bitmiş olması", "Kutuları boş bırakmak istemesi"], "A", "Not almada anahtar kelime kısa olmalıdır.", "Çizilen kutular uzun cümle içeren kutulardır.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: renk bilgisi yoktur.", "C": "Doğru ama ilgisiz: ipucu yoktur.", "D": "Ters ilişki: kutuları doldurmuştur."}, beceri="not alma hatası", mantik="K10 hata bulma", **V("V06")))
S.append(Q("K", ["görselli", "not alma", "uygulama"], "resim", R + NT + "Elif'in 2. kutuya yazdığı cümle şudur: \"Arılar çiçeklerden topladıkları özsuyu kovanlarına taşıyarak bala dönüştürür.\"\n\n<b>Elif bu cümle yerine 2. kutuya hangi anahtar kelimeleri yazmalıdır?</b>",
  ["özsu - kovan - bal", "arılar - çiçeklerden - taşıyarak", "topladıkları - dönüştürür", "çiçek - renk - güzel"], "A", "Anahtar kelime, cümlenin ana bilgisini kısaca taşır.", "Özsuyun kovanda bala dönüşmesi ana bilgidir.", "Doğru cevap A'dır.",
  {"B": "Eksik adım: ek almış ve ana bilgiyi tam taşımaz.", "C": "Karıştırılan kavram: fiillerdir.", "D": "Doğru ama ilgisiz: cümlede yoktur."}, beceri="cümleden anahtar kelime", mantik="K7 uygulama", **V("V06")))
S.append(Q("O", ["grafikli", "tekrar", "veri"], "grafik", G1 + "\n\n<b>Grafiğe göre belgeselin anahtar kelimesi olma olasılığı en düşük sözcük hangisidir?</b>",
  ["renk", "çiçek", "kovan", "bal"], "A", "Sık tekrarlanan sözcükler çoğunlukla anahtar kelimedir.", "Renk yalnızca 1 kez tekrarlanmıştır.", "Doğru cevap A'dır.",
  {"B": "Grafik okuma hatası: 4 kez geçer.", "C": "Grafik okuma hatası: 6 kez geçer.", "D": "Ters ilişki: en çok tekrarlanandır."}, beceri="grafik okuma", mantik="K12 grafik", **V("G01")))
S.append(Q("Z", ["grafikli", "tekrar", "hesap"], "grafik", G1 + "\n\n<b>En çok tekrarlanan üç sözcüğün toplam tekrar sayısı kaçtır?</b>",
  ["22", "16", "26", "27"], "A", "İlk üç değer toplanır.", "9 + 7 + 6 = 22", "Doğru cevap A'dır.",
  {"B": "Eksik adım: iki değer toplanmıştır.", "C": "İşlem hatası: dört değer toplanmıştır.", "D": "İşlem hatası: hepsi toplanmıştır."}, beceri="grafik hesap", mantik="K15 hesap", **V("G01")))
S.append(Q("Z", ["metin", "bağlam", "uzun şıklı"], "metin", "Dinlenen bir radyo programında şöyle denir: \"Kâğıt, ağaçlardan elde edilir. Bir ton kâğıt üretmek için yaklaşık on yedi ağaç kesilir. Oysa kullanılmış kâğıtlar geri dönüştürülürse hem ağaçlar korunur hem de su ve enerji tasarrufu sağlanır.\"\n\n<b>Bu programı dinlerken not alan bir öğrencinin anahtar kelimeleri en doğru biçimde belirlediği not hangisidir?</b>",
  ["Kâğıt – ağaç – geri dönüşüm – ağaçların korunması – su ve enerji tasarrufu", "Bir ton kâğıt üretmek için yaklaşık on yedi ağaç kesilir oysa kâğıtlar geri dönüştürülebilir", "Oysa – hem – yaklaşık – kullanılmış – sağlanır", "Radyo – program – dinleyici – sunucu – ses"], "A", "Anahtar kelimeler kısa, ana bilgiyi taşıyan sözcüklerdir.", "A, programın ana kavramlarını kısa sözcüklerle verir.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: cümle aynen yazılmıştır.", "C": "Karıştırılan kavram: bağlaç ve yardımcı sözcüklerdir.", "D": "Doğru ama ilgisiz: programın içeriği değildir."}, beceri="not alırken anahtar kelime", mantik="K14 uzun şıklı", baglam=True))
S.append(Q("O", ["metin", "bağlam", "boşluk"], "metin", "\"Belgeselde 'fotosentez' sözcüğü sık sık tekrarlandı. Anlatıcı bu sözcüğü her söylediğinde sesini yükseltti ve ekranda sözcük büyük harflerle yazıldı. Bu ipuçlarından 'fotosentez'in belgeselin ---- olduğunu anladım.\"\n\n<b>Bu cümlede boş bırakılan yere hangisi getirilmelidir?</b>",
  ["anahtar kelimesi", "en kısa sözcüğü", "ilk sözcüğü", "yabancı sözcüğü"], "A", "Tekrar, vurgu ve görsel öne çıkarma anahtar kelimeye işarettir.", "Üç ipucu da sözcüğün önemini gösterir.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: uzunlukla ilgili ipucu yoktur.", "C": "Doğru ama ilgisiz: sıra bilgisi yoktur.", "D": "Karıştırılan kavram: ipuçları kökeni göstermez."}, beceri="anahtar kelime ipuçları", mantik="K8 boşluk", baglam=True))
S.append(Q("K", ["metin", "ipucu", "ayırt etme"], "metin", "I. Konuşmacının sözcüğü sık sık tekrarlaması\nII. Konuşmacının sözcüğü vurgulayarak söylemesi\nIII. Sözcüğün ekranda büyük yazılması\nIV. Sözcüğün çok sayıda harften oluşması\n\n<b>Numaralanmış maddelerden hangisi dinlenen bir metinde bir sözcüğün anahtar kelime olduğunu gösteren bir ipucu <u>değildir</u>?</b>",
  ["IV", "I", "II", "III"], "A", "Anahtar kelime ipuçları tekrar, vurgu ve görsel öne çıkarmadır.", "Harf sayısı önemi göstermez.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: ipucudur.", "C": "Ters ilişki: ipucudur.", "D": "Ters ilişki: ipucudur."}, beceri="ipucunu ayırt etme", mantik="Tip3d ayırt etme", sabit_sira=True))
S.append(Q("O", ["metin", "konu", "eşleştirme"], "metin", "I. Göç, sıcak ülkeler, leylek   a) Arıcılık\nII. Kovan, bal, petek   b) Kuşların göçü\nIII. Deprem, fay hattı, sarsıntı   c) Yer kabuğunun hareketleri\n\n<b>Belgesellerde not alınan anahtar kelime grupları, belgesellerin konularıyla eşleştirildiğinde hangisi elde edilir?</b>",
  ["I-b, II-a, III-c", "I-a, II-b, III-c", "I-c, II-a, III-b", "I-b, II-c, III-a"], "A", "Anahtar kelimeler metnin konusunu gösterir.", "Göç kuşları, kovan arıcılığı, fay yer kabuğunu anlatır.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: I ve II yer değiştirmiştir.", "C": "Karıştırılan kavram: konular karışmıştır.", "D": "Karıştırılan kavram: II ve III karışmıştır."}, beceri="kelimeden konu", mantik="Tip3k eşleştirme", sabit_sira=True))
S.append(Q("Z", ["metin", "işlev", "kavram"], "metin", "<b>Dinlenen bilgilendirici bir metindeki anahtar kelimeleri belirlemenin dinleyiciye en önemli katkısı hangisidir?</b>",
  ["Metnin ana bilgisini kısa sürede kavramasını ve hatırlamasını kolaylaştırır.", "Metnin bütün cümlelerini ezberlemesini sağlar.", "Konuşmacının yaşını tahmin etmesini sağlar.", "Metni dinlemeyi gereksiz kılar."], "A", "Anahtar kelimeler bilginin özünü taşır.", "Kısa notlar hatırlamayı kolaylaştırır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: amaç ezber değildir.", "C": "Doğru ama ilgisiz: içerikle ilgisizdir.", "D": "Ters ilişki: dinleme gereklidir."}, beceri="anahtar kelimenin işlevi", mantik="K6b işlev"))
S.append(Q("K", ["metin", "anahtar kelime", "tahmin"], "metin", "Bir öğrenci, dinlediği bir belgeselden şu anahtar kelimeleri not almıştır: \"Kapadokya – peri bacaları – volkan külü – rüzgâr ve yağmur – aşınma\"\n\n<b>Bu anahtar kelimelere göre belgeselin ana konusu en çok hangisidir?</b>",
  ["Kapadokya'daki peri bacalarının oluşumu", "Kapadokya'daki otellerin fiyatları", "Türkiye'deki volkanların listesi", "Yağmurlu günlerde giyilecek kıyafetler"], "A", "Anahtar kelimeler birlikte ana konuyu verir.", "Volkan külü, rüzgâr, yağmur ve aşınma peri bacalarının oluşumunu anlatır.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: notta yoktur.", "C": "Eksik adım: tek kelimeye dayanır.", "D": "Doğru ama ilgisiz: bağlamdan kopuktur."}, beceri="kelimelerden konu", mantik="K4 çıkarım", baglam=True))
O = []
O.append(M("K", "resim", R + CY.strip(),
  [("a", "Bu bölümün dört anahtar kelimesini yazınız.", "Çay, nemli iklim, toplama, fabrikada işleme", 6),
   ("b", "Anahtar kelimeleri kullanarak bölümü tek cümleyle özetleyiniz.", "Nemli iklimde yetişen çay, elle toplanıp fabrikada işlenir.", 6)],
  "a ve b doğru: 12 puan.", "a'da her kelime 1,5; b 6 puan.", "Anahtar kelimeler belirlenememiş.", **W("V01")))
O.append(M("O", "resim", R + BZ.strip(),
  [("a", "Bu bölümün anahtar kelimelerini yazınız.", "Küresel ısınma, buzul erimesi, deniz seviyesi, yaşam alanı", 6),
   ("b", "Anahtar kelimeler arasındaki neden-sonuç ilişkisini bir cümleyle yazınız.", "Küresel ısınma buzulları eritir, deniz seviyesi yükselir ve hayvanların yaşam alanı daralır.", 6)],
  "a ve b doğru: 12 puan.", "a'da her kelime 1,5; b 6 puan.", "Anahtar kelimeler belirlenememiş.", **W("V04")))
O.append(M("O", "grafik", G1,
  [("a", "Grafiğe göre belgeselin üç anahtar kelimesini yazınız.", "bal, polen, kovan", 6),
   ("b", "Bir sözcüğün çok tekrarlanmasının neden anahtar kelime olduğunu gösterdiğini açıklayınız.", "Konuşmacı önemli kavramları sık tekrarlar; tekrar, sözcüğün metnin ana bilgisini taşıdığını gösterir.", 6)],
  "a ve b doğru: 12 puan.", "a'da her kelime 2; b 6 puan.", "Grafik okunamamış.", **W("G01")))
O.append(M("Z", "resim", R + NT.strip(),
  [("a", "Elif'in not almada yaptığı hatayı yazınız.", "2 ve 4. kutulara anahtar kelime yerine uzun cümle yazmıştır.", 5),
   ("b", "\"Arılar bir kilogram bal için yaklaşık dört milyon çiçeği ziyaret eder.\" cümlesini anahtar kelimelerle not ediniz.", "1 kg bal – 4 milyon çiçek – ziyaret", 6)],
  "a ve b doğru: 11 puan.", "a 5; b 6 puan.", "Hata belirlenememiş.", **W("V06")))
O.append(M("Z", "metin", "İzlediğiniz ya da dinlediğiniz bilgilendirici bir belgesel veya programı düşününüz. Bu içeriğin anahtar kelimelerini belirleyip bunları kullanarak bir bilgi notu yazınız. Yazınızda en az beş anahtar kelimeyi belirtiniz, her birini neden anahtar kelime olarak seçtiğinizi açıklayınız ve anahtar kelimeleri kullanarak içeriği özetleyiniz. Yazınız en az 8 cümle olsun.",
  [], "Ölçütlerin tamamı: 53 puan.", "İçeriğin tanıtılması 5; en az beş anahtar kelime (her biri 3) 15; seçim gerekçeleri 12; anahtar kelimelerle özet 12; en az 8 cümle 3; yazım-noktalama 6.", "Yazı yazılmamış.",
  puan=53, beklenen="Bir bilgilendirici içeriğin en az beş anahtar kelimesini gerekçeleriyle belirleyen ve bu kelimelerle içeriği özetleyen en az 8 cümlelik yazı.", cevap_mm=120))
bitir(6, K, MET, H, "T6_D15", "Dinlediği Metinde Anahtar Kelimeler", S, O, kok)
