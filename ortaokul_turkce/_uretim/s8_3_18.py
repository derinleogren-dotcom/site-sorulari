"""8 · T.8.3.18 · Yardımcı fikirler."""
import sys; sys.path.insert(0, "/home/user/repo/ortaokul_turkce/_uretim")
from ortak8s import *
K = "T.8.3.18"; MET = "Metindeki yardımcı fikirleri belirler."; H = "2. Tema · yardımcı fikirler"
TARIF = plan(K); kok, SET, V, W = kur(8, K, TARIF, {}); D = betim(K)
ILKE = "Yardımcı fikirler, ana fikri açıklayan, destekleyen ve ayrıntılandıran düşüncelerdir; bir metinde birden çok bulunabilir. Ana fikir metnin bütününü kapsarken yardımcı fikir onun bir yönünü işler. Örnekler ve ayrıntılar yardımcı fikri somutlaştırır; metinde olmayan bir düşünce yardımcı fikir sayılmaz."
q, t = yapici(K, ILKE, "yardımcı fikirler", D, V)
om = lambda z, v, g, tam, kis, tur="resim": M(z, tur, R + D[v].strip(), g, tam, kis, "Yanıt yok.", **W(v))
S = []
S.append(q("K", ["harita"], "V01", "", "<b>Kavram haritasında ana fikri destekleyen yardımcı fikirlerden biri hangisidir?</b>",
  ["Ağaçların kökleri toprağın kaymasını önler.", "Ağaçların önemi büyüktür.", "Ağaçlar yalnızca süs bitkisidir.", "Bulutlar yağmur getirir."], "4 numara.",
  {"B": "Ana fikir.", "C": "Ters.", "D": "Konu dışı."}, "K1 haritadan yardımcı fikir"))
S.append(q("O", ["ağaç"], "V02", "", "<b>Öğretmenin gösterdiği ağaç benzetmesine göre aşağıdakilerden hangisi doğrudur?</b>",
  ["Gövde ana fikri, dallardaki yapraklar ise ana fikri destekleyen yardımcı fikirleri temsil eder.", "Gövde yardımcı fikri, yapraklar ana fikri temsil eder.", "Ağacın her parçası ayrı bir ana fikirdir.", "Yapraklar metnin başlığını temsil eder."], "Gövde/dal.",
  {"B": "Ters.", "C": "Değil.", "D": "Değil."}, "K2 benzetme yorumu"))
S.append(q("Z", ["şema"], "V03", "\"Su, yaşamın temel kaynağıdır. Vücudumuzun büyük bölümü sudan oluşur. Bitkiler su olmadan büyüyemez. Fabrikalar üretim için suya ihtiyaç duyar.\"", "<b>Görseldeki renk düzenine göre bu paragrafta yeşil, mavi ve pembe ile işaretlenen cümleler hangi görevi üstlenir?</b>",
  ["Ana fikri destekleyen yardımcı fikirlerdir.", "Her biri ayrı bir ana fikirdir.", "Paragrafın başlığıdır.", "Paragrafın konusuyla ilgisizdir."], "Alt üç satır.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K3 renk kodlu paragraf"))
S.append(q("K", ["sütun"], "V04", "", "<b>Grafiğe göre aşağıdakilerden hangisi <u>söylenemez</u>?</b>",
  ["Her paragrafta en az iki yardımcı fikir vardır.", "En çok yardımcı fikir 2. paragraftadır.", "Metinde toplam 10 yardımcı fikir vardır.", "3. paragraftaki yardımcı fikir sayısı 1. paragraftakinden fazladır."], "4. paragraf 1.",
  {"B": "4.", "C": "10.", "D": "3>2."}, "K4 grafik olumsuz", tur="grafikli"))
S.append(q("O", ["kartlar"], "V05", "\"Spor yapmak hayatımıza pek çok katkı sağlar.\"", "<b>Görseldeki kartlara göre aşağıdakilerden hangisi bu ana fikri destekleyen yardımcı fikirlerden biri <u>değildir</u>?</b>",
  ["Spor yapanlar daha çok para kazanır.", "Spor bedenimizi sağlıklı tutar.", "Takım sporları arkadaşlığı güçlendirir.", "Spor uykumuzu düzene sokar."], "Kartta yok.",
  {"B": "Kart 1.", "C": "Kart 2.", "D": "Kart 3."}, "K5 olumsuz kart"))
S.append(q("Z", ["pasta"], "V06", "", "<b>Grafiğe göre öğrencilerin en sık yaptığı hata, hangi ayrımı yapamadıklarını gösterir?</b>",
  ["Ana fikir ile yardımcı fikir ayrımını", "Örnek ile fikir ayrımını", "Metindeki ile metinde olmayan fikir ayrımını", "Başlık ile konu ayrımını"], "%45 ana fikir seçme.",
  {"B": "%25.", "C": "%30.", "D": "Yok."}, "K6 pasta hata yorum", tur="grafikli"))
S.append(q("K", ["iki panel"], "V07", "", "<b>Zeynep'in iki paneldeki çalışması yardımcı fikirleri belirlemede nasıl bir yol izlediğini gösterir?</b>",
  ["Önce metindeki önemli cümleleri işaretleyip sonra bunları ana fikre bağlı dallar biçiminde düzenlemiştir.", "Metni okumadan şema çizmiştir.", "Yalnızca başlığı işaretlemiştir.", "Metni ezberlemiştir."], "Altını çiz, şema.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K7 strateji"))
S.append(q("O", ["geri dönüşüm"], "V09", "\"Geri dönüşüm doğayı korur. (I) Atık kâğıtlar yeniden işlenince daha az ağaç kesilir. (II) Cam şişeler sonsuz kez geri dönüştürülebilir. (III) Piller toprağa atılırsa suları zehirler. (IV) Geri dönüşüm kutuları genellikle üç renktir.\"", "<b>Numaralı cümlelerden hangisi ana fikri destekleyen bir yardımcı fikir <u>değildir</u>?</b>",
  ["IV", "I", "II", "III"], "Renk ayrıntısı.",
  {"B": "Destek.", "C": "Destek.", "D": "Destek."}, "K8 ilgisiz cümle"))
S.append(q("Z", ["çizgi"], "V10", "", "<b>Grafiğe göre sınıfın doğru cevap oranıyla ilgili hangisi doğrudur?</b>",
  ["Yalnızca 3. metinde bir önceki metne göre düşüş olmuştur.", "Oran her metinde artmıştır.", "En yüksek oran 4. metindedir.", "1. ve 5. metin arasındaki fark 20 puandır."], "58→55.",
  {"B": "Düşüş var.", "C": "78.", "D": "28."}, "K9 çizgi eğilim", tur="grafikli"))
S.append(q("K", ["bina"], "V11", "\"Ana fikir: Kitap okumak insanı geliştirir.\"\n\nI. Kitaplar kelime dağarcığımızı zenginleştirir.\nII. Okumak hayal gücümüzü besler.\nIII. Kitapçılar hafta sonu kapalıdır.", "<b>Bina benzetmesine göre çatıyı taşıyan sütunlara yazılabilecek yardımcı fikirler hangileridir?</b>",
  ["I ve II", "Yalnız I", "I ve III", "II ve III"], "III ilgisiz.",
  {"B": "II de.", "C": "III değil.", "D": "III değil."}, "K10 öncüllü sütunlar"))
S.append(q("O", ["gruplu"], "V12", "", "<b>Grafiğe göre iki metinle ilgili hangisi doğrudur?</b>",
  ["Metin A ana fikri daha çok yardımcı fikirle, Metin B ise daha çok örnekle desteklemiştir.", "İki metinde de yardımcı fikir sayısı eşittir.", "Metin B'de ana fikir cümlesi yoktur.", "Metin A'da örnek sayısı Metin B'dekinden fazladır."], "4/3; 2/6.",
  {"B": "4-2.", "C": "1 var.", "D": "3<6."}, "K11 gruplu karşılaştırma", tur="grafikli"))
S.append(q("Z", ["afiş"], "V13", "", "<b>Afişteki dört resmin temsil ettiği yardımcı fikirlerden biri hangisidir?</b>",
  ["Okumak, başkalarının duygularını anlamamızı sağlar.", "Kitaplar pahalıdır.", "Kütüphaneler sessizdir.", "Kitap okumanın önemi büyüktür."], "Kalp=empati.",
  {"B": "Yok.", "C": "Yok.", "D": "Ana fikir."}, "K12 afişten yardımcı fikir"))
S.append(q("K", ["hamburger"], "V15", "", "<b>Hamburger paragraf modeline göre iç katmanlarda (marul, domates, köfte) hangi cümleler yer alır?</b>",
  ["Ana fikri açıklayan ve destekleyen yardımcı fikir cümleleri", "Yalnızca giriş cümlesi", "Yalnızca sonuç cümlesi", "Paragrafın başlığı"], "İç katman.",
  {"B": "Üst ekmek.", "C": "Alt ekmek.", "D": "Değil."}, "K13 hamburger modeli"))
S.append(t("O", ["paragraf"], "\"Düzenli uyku sağlığımız için vazgeçilmezdir. Uyurken vücudumuz yorgunluğunu atar ve kendini yeniler. Yeterince uyuyan öğrencilerin dikkat süresi daha uzundur. Ayrıca uyku, öğrendiklerimizin belleğe yerleşmesine yardım eder.\"\n\n<b>Bu paragrafta aşağıdakilerden hangisi yardımcı fikirler arasında <u>yer almaz</u>?</b>",
  ["Uyku sırasında rüya görmek gerekir.", "Uyku vücudu yeniler.", "Yeterli uyku dikkat süresini uzatır.", "Uyku öğrenilenlerin kalıcılığını artırır."], "Yok.",
  {"B": "Var.", "C": "Var.", "D": "Var."}, "K14 olumsuz paragraf"))
S.append(t("Z", ["örnek-fikir"], "\"Hayvanlar da duygularını ifade eder. Örneğin köpekler sevindiğinde kuyruklarını sallar.\"\n\n<b>Bu metinde ikinci cümlenin görevi hangisidir?</b>",
  ["Yardımcı fikri somutlaştıran bir örnek vermek", "Ana fikri ilk kez ortaya koymak", "Karşıt bir görüş bildirmek", "Konuyu değiştirmek"], "Örneğin.",
  {"B": "İlk cümle.", "C": "Değil.", "D": "Değil."}, "K15 örneğin görevi"))
S.append(t("K", ["ana-yardımcı"], "\"(1) Türk mutfağı dünyanın en zengin mutfaklarından biridir. (2) Her bölgenin kendine özgü yemekleri vardır. (3) Zeytinyağlılar Ege'nin, kebaplar Güneydoğu'nun simgesidir. (4) Tatlılar da bu mutfağın vazgeçilmezidir.\"\n\n<b>Bu metinde ana fikir hangi cümlededir?</b>",
  ["1", "2", "3", "4"], "Kapsayıcı.",
  {"B": "Yardımcı.", "C": "Örnek.", "D": "Yardımcı."}, "K16 ana fikri ayırma"))
S.append(t("O", ["ekleme"], "\"Bisiklet kullanmak hem bireye hem topluma yarar sağlar. Bisiklet süren kişi düzenli egzersiz yapmış olur. ...\"\n\n<b>Bu metne eklenebilecek en uygun yardımcı fikir hangisidir?</b>",
  ["Bisikletler egzoz gazı çıkarmadığı için hava kirliliğini azaltır.", "Bisikletin icadı 19. yüzyıla dayanır.", "Bisikletlerin renkleri farklıdır.", "Otomobiller daha hızlıdır."], "Topluma yarar.",
  {"B": "İlgisiz.", "C": "Ayrıntı.", "D": "Ters."}, "K17 yardımcı fikir ekleme"))
S.append(t("Z", ["sayma"], "\"Müzik insan hayatında önemli bir yer tutar. Müzik dinlemek stresi azaltır. Bir enstrüman çalmak dikkati geliştirir. Ortak şarkılar insanları birbirine yakınlaştırır.\"\n\n<b>Bu metinde kaç yardımcı fikir vardır?</b>",
  ["3", "1", "2", "4"], "Üç destek.",
  {"B": "Az.", "C": "Az.", "D": "Ana fikir dahil."}, "K18 sayma"))
S.append(t("K", ["fark"], "<b>Ana fikir ile yardımcı fikir arasındaki ilişkiyle ilgili hangisi doğrudur?</b>",
  ["Bir metinde genellikle bir ana fikir, ona bağlı birden çok yardımcı fikir bulunur.", "Bir metinde yalnızca bir yardımcı fikir olabilir.", "Yardımcı fikirler ana fikirle çelişmelidir.", "Ana fikir, yardımcı fikirlerden daha dar kapsamlıdır."], "İlişki.",
  {"B": "Yanlış.", "C": "Ters.", "D": "Ters."}, "K19 kavram ilişkisi"))
S.append(t("O", ["uzun şıklı"], "<b>Bir metindeki yardımcı fikirleri belirlemek isteyen öğrencinin izlemesi gereken en uygun yol hangisidir?</b>",
  ["Önce metnin ana fikrini belirler; ardından her paragrafta bu ana fikri açıklayan, destekleyen düşünceleri bulup işaretler, örnekleri ve ayrıntıları fikirlerden ayırır ve metinde bulunmayan düşünceleri listeye almaz.", "Metnin ilk cümlesini yardımcı fikir olarak yazar.", "Metindeki tüm örnekleri yardımcı fikir sayar.", "Kendi düşüncelerini yardımcı fikir olarak ekler."], "Süreç.",
  {"B": "Yanlış.", "C": "Hata.", "D": "Hata."}, "K20 belirleme yolu"))
O = []
O.append(om("K", "V08", [("a", "\"Teknoloji hayatımızı kolaylaştırır.\" metni için tabloya dört fikir yazınız; biri ana fikir olsun.", "Uygun", 8), ("b", "Hangisinin ana fikir, hangilerinin yardımcı fikir olduğunu yıldızlarla belirtiniz.", "Doğru", 4)], "a ve b doğru: 12 puan.", "a 8; b 4."))
O.append(om("O", "V14", [("a", "Grubun şemasının merkezine \"Su tasarrufu gereklidir.\" yazıldığını düşünerek dallara üç yardımcı fikir yazınız.", "Uygun", 9), ("b", "Yardımcı fikirlerden birine örnek veriniz.", "Uygun", 3)], "a ve b doğru: 12 puan.", "a 9; b 3."))
O.append(om("O", "V13", [("a", "Afişin başlık bandına bir ana fikir cümlesi yazınız.", "Kitap okumak insanı geliştirir", 4), ("b", "Dört resme karşılık gelen dört yardımcı fikri yazınız.", "Bilgi, empati, hayal gücü, söz varlığı", 8)], "a ve b doğru: 12 puan.", "a 4; b 8."))
O.append(om("Z", "V04", [("a", "En az ve en çok yardımcı fikir bulunan paragrafları yazınız.", "4. ve 2.", 5), ("b", "Bir paragrafta yardımcı fikir sayısının az olmasının metne etkisini açıklayınız.", "Ana fikir zayıf desteklenir", 6)], "a ve b doğru: 11 puan.", "a 5; b 6.", tur="grafik"))
O.append(M("Z", "metin", "\"Ağaç dikmek geleceğe yapılan bir yatırımdır.\" ana fikrini destekleyen üç yardımcı fikir belirleyiniz. Bu fikirlerin her birini birer paragrafta örnekle açıklayan bir yazı yazınız. Yazınızın sonunda yardımcı fikirlerinizi madde hâlinde sıralayınız.",
  [], "Ölçütlerin tamamı: 53 puan.", "Üç uygun yardımcı fikir (18); örneklerle açıklama (15); madde listesi (8); bütünlük ve yazım (12).", "Metin yok.",
  puan=53, beklenen="Ana fikri üç yardımcı fikirle destekleyen yazı.", cevap_mm=140))
bitir(8, K, MET, H, "T8_3_18", "Yardımcı fikirler", S, O, kok)
