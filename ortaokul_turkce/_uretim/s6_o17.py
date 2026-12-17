"""6 · T.O.6.17 · Metnin bölümlerini belirlemeye yönelik çözümleme yapabilme · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.O.6.17"; MET = "Metnin bölümlerini belirlemeye yönelik çözümleme yapabilme"
H = "3. Tema Farklı Dünyalar · 13-18. hafta · metnin bölümleri"
GK = "/mnt/project-files/gorseller/turkce/6/T.O.6.17/"
ETIKETLI = {"V05": None}
TARIF = {
 "V01": "Olay örgüsü dağı: soldan sağa yükselip inen çizgi üzerinde beş durak ve simgeleri: 1. iglo, 2. yağmur bulutu (fırtına), 3. zirvede kızak (buz çatlağı), 4. köpek, 5. iglonun önünde aile.",
 "V02": "Gezi yazısı sayfası: dört paragraf; her paragrafın solunda simge: 1. uçak, 2. piramit, 3. yel değirmeni, 4. kalpli ev.",
 "V03": "Kitabın dört sayfası soldan sağa: kapak (iglo resmi ve başlık bandı), içindekiler (noktalı satırlar ve sayfa numarası yerleri), bölüm açılış sayfası (büyük resim ve kızak), sözlükçe (kalın kısa sözcük ve açıklama satırları).",
 "V04": "Mektup sayfası: sağ üstte tarih, sol üstte hitap satırı, üç paragraf, altta kapanış satırı ve imza; sol kenarda bölümleri gösteren renkli köşeli ayraçlar.",
 "V05": "Dört numaralı kart: 1. kartta gece kuzey ışıkları altında kızakla giden Can; 2. kartta karanlıkta uyanmış Can, yanında fener; 3. kartta sınıfta arkadaşlarıyla iglo maketi; 4. kartta buzdaki delikte balık tutan dedesinin yanında Can.",
 "V06": "Sütun grafik: bir bilgilendirici metnin bölümlerindeki cümle sayısı: giriş 3, gelişme 1. paragraf 6, gelişme 2. paragraf 7, sonuç 2.",
}
kok, SET, V, W = kur(6, K, TARIF, ETIKETLI)
R = "Görseli inceleyiniz.\n\n"
G1 = "Grafikte bir bilgilendirici metnin bölümlerindeki cümle sayıları verilmiştir."
OD = "Görsel, kutuplarda geçen bir hikâyenin olay örgüsünü göstermektedir. Duraklar soldan sağa: 1. iglo (ailenin yaşamı), 2. fırtına bulutu (fırtınanın başlaması), 3. zirvede kızak (çocuğun buz çatlağına yaklaşması), 4. köpek (köpeğin yolu bulması), 5. iglo önünde aile (kavuşma).\n\n"
S = []
S.append(Q("K", ["görselli", "olay örgüsü", "doruk"], "resim", R + OD + "<b>Hikâyenin doruk noktası hangi duraktır?</b>",
  ["3. durak", "1. durak", "2. durak", "5. durak"], "A", "Doruk noktası, gerilimin en yüksek olduğu bölümdür.", "Çizginin en yüksek noktası 3. duraktır; çocuk tehlikededir.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: serim bölümüdür.", "C": "Karıştırılan kavram: düğümün başlangıcıdır.", "D": "Karıştırılan kavram: sonuç bölümüdür."}, beceri="doruk noktası", mantik="K12b şema", **V("V01")))
S.append(Q("O", ["görselli", "olay örgüsü", "bölüm adı"], "resim", R + OD + "<b>Durakların olay örgüsü bölümleriyle doğru eşleştirilmesi hangisidir?</b>",
  ["1: serim · 2-3: düğüm · 4: çözüm · 5: sonuç", "1: düğüm · 2-3: serim · 4: sonuç · 5: çözüm", "1: serim · 2-3: çözüm · 4: düğüm · 5: sonuç", "1: sonuç · 2-3: düğüm · 4: çözüm · 5: serim"], "A", "Olay örgüsü serim, düğüm, çözüm ve sonuçtan oluşur.", "Aile tanıtılır (serim), fırtına ve tehlike (düğüm), köpek yolu bulur (çözüm), kavuşma (sonuç).", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: serim ile düğüm yer değiştirmiştir.", "C": "Ters ilişki: düğüm ile çözüm yer değiştirmiştir.", "D": "Ters ilişki: serim ile sonuç yer değiştirmiştir."}, beceri="bölüm eşleştirme", mantik="Tip3k eşleştirme", sabit_sira=True, **V("V01")))
S.append(Q("K", ["görselli", "gezi yazısı", "giriş-sonuç"], "resim", R + "Gezi yazısındaki paragrafların solundaki simgeler sırasıyla uçak, piramit, yel değirmeni ve kalpli evdir.\n\n<b>Bu gezi yazısının giriş ve sonuç bölümleri hakkında hangisi söylenebilir?</b>",
  ["Giriş yola çıkışı, sonuç eve dönüşü ve gezinin bıraktığı duyguları anlatır.", "Giriş Mısır'ı, sonuç İspanya'yı anlatır.", "Giriş ve sonuç aynı ülkeyi anlatır.", "Yazının giriş bölümü yoktur."], "A", "Gezi yazılarında giriş genellikle yolculuğun başlangıcını, sonuç dönüşü ve izlenimleri içerir.", "1. paragrafta uçak, 4. paragrafta kalpli ev vardır.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: gelişme paragraflarıdır.", "C": "Ters ilişki: bölümler farklıdır.", "D": "Ters ilişki: uçaklı paragraf giriştir."}, beceri="giriş ve sonucu belirleme", mantik="K4c görsel ipucu", **V("V02")))
S.append(Q("O", ["görselli", "gezi yazısı", "gelişme"], "resim", R + "Gezi yazısındaki paragrafların solundaki simgeler sırasıyla uçak, piramit, yel değirmeni ve kalpli evdir.\n\n<b>Gelişme bölümünün 2. ve 3. paragraflardan oluştuğu nasıl anlaşılır?</b>",
  ["Bu paragraflarda gezilen yerler (Mısır ve İspanya) ayrıntılı anlatılmaktadır.", "Bu paragraflar en kısa paragraflardır.", "Bu paragraflarda yazar eve dönmektedir.", "Bu paragraflarda yazar yola çıkmaktadır."], "A", "Gelişme bölümü konunun ayrıntılarla işlendiği bölümdür.", "Piramit ve yel değirmeni gezilen ülkeleri gösterir.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: uzunluk ölçüt değildir.", "C": "Karıştırılan kavram: sonuç bölümüdür.", "D": "Karıştırılan kavram: giriş bölümüdür."}, beceri="gelişmeyi belirleme", mantik="K6 neden", **V("V02")))
S.append(Q("Z", ["görselli", "kitap", "bölüm"], "resim", R + "Görselde bir kitabın dört sayfası soldan sağa kapak, içindekiler, bölüm açılış sayfası ve sözlükçedir.\n\n<b>Kitapta \"kızak\" sözcüğünün anlamını bulmak isteyen bir okur hangi sayfaya bakmalıdır?</b>",
  ["Sözlükçe", "Kapak", "İçindekiler", "Bölüm açılış sayfası"], "A", "Kitabın her bölümü farklı bir işlev görür.", "Sözlükçe, metindeki sözcüklerin anlamlarını verir.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: kitabın adını ve görselini verir.", "C": "Karıştırılan kavram: bölümlerin sayfalarını gösterir.", "D": "Karıştırılan kavram: bölümü başlatır."}, beceri="kitap bölümünün işlevi", mantik="K7 uygulama", **V("V03")))
S.append(Q("O", ["görselli", "kitap", "işlev"], "resim", R + "Görselde bir kitabın dört sayfası soldan sağa kapak, içindekiler, bölüm açılış sayfası ve sözlükçedir.\n\n<b>İçindekiler sayfasındaki noktalı satırların sağındaki kutuların işlevi nedir?</b>",
  ["Bölümlerin başladığı sayfa numaralarını göstermek", "Kitabın fiyatını göstermek", "Yazarın adını yazmak", "Sözcüklerin anlamını vermek"], "A", "İçindekiler, bölüm adlarını ve sayfa numaralarını gösterir.", "Satırların sonundaki kutular sayfa numarası yerleridir.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: ilgisizdir.", "C": "Karıştırılan kavram: kapakta yer alır.", "D": "Karıştırılan kavram: sözlükçenin işlevidir."}, beceri="içindekiler", mantik="K11 kavram", **V("V03")))
S.append(Q("K", ["görselli", "mektup", "bölüm"], "resim", R + "Görselde Norveç'teki bir arkadaşa yazılmış mektup bulunmaktadır.\n\n<b>Mektubun bölümlerinin yukarıdan aşağı doğru sıralaması hangisidir?</b>",
  ["Tarih ve hitap - paragraflar - kapanış ve imza", "İmza - paragraflar - tarih ve hitap", "Paragraflar - tarih ve hitap - imza", "Hitap - imza - paragraflar - tarih"], "A", "Mektup belirli bir bölüm düzenine sahiptir.", "Üstte tarih ve hitap, ortada üç paragraf, altta kapanış ve imza vardır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: sıra tersine çevrilmiştir.", "C": "Ters ilişki: tarih ve hitap en üsttedir.", "D": "Ters ilişki: imza en alttadır."}, beceri="mektup bölümleri", mantik="K14 sıralama", **V("V04")))
S.append(Q("Z", ["görselli", "mektup", "olumsuz"], "resim", R + "Görselde Norveç'teki bir arkadaşa yazılmış mektup bulunmaktadır.\n\n<b>Bu mektubun bölümlerine yerleştirilecek cümlelerden hangisi bulunduğu bölüme <u>uygun değildir</u>?</b>",
  ["Hitap bölümü: \"Sevgilerimle, Defne\"", "Hitap bölümü: \"Sevgili Nora,\"", "Son paragraf: \"Yazın seni ziyarete gelmeyi çok istiyorum.\"", "Kapanış: \"Görüşmek dileğiyle,\""], "A", "Her bölüme işlevine uygun ifadeler yazılır.", "\"Sevgilerimle, Defne\" kapanış ve imza bölümüne aittir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: uygundur.", "C": "Ters ilişki: uygundur.", "D": "Ters ilişki: uygundur."}, beceri="yanlış yerleşen ifade", mantik="K3 olumsuz", **V("V04")))
S.append(Q("O", ["görselli", "kartlar", "sıralama"], "resim", R + "Kartlar Can'ın kutuplarda geçen bir gününü anlatan hikâyenin karışık verilmiş paragraflarını göstermektedir.\n\n<b>Kartların hikâyedeki doğru sırası hangisidir?</b>",
  ["2 - 3 - 4 - 1", "1 - 2 - 3 - 4", "2 - 4 - 3 - 1", "3 - 2 - 4 - 1"], "A", "Paragraflar zaman sırasına göre dizilir.", "Uyanma (2), okul (3), öğle arası balık tutma (4), akşam kızakla dönüş (1).", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: dönüş başa alınmıştır.", "C": "Ters ilişki: okul ile balık tutma yer değiştirmiştir.", "D": "Ters ilişki: uyanma ikinci sıradadır."}, beceri="paragraf sıralama", mantik="K4 çıkarım", sabit_sira=True, **V("V05")))
S.append(Q("K", ["görselli", "kartlar", "sonuç"], "resim", R + "Kartlar Can'ın kutuplarda geçen bir gününü anlatan hikâyenin karışık verilmiş paragraflarını göstermektedir.\n\n<b>Hikâyenin sonuç paragrafı hangi karttır ve neden?</b>",
  ["1. kart; gece kuzey ışıkları altında eve dönüş günün sonunu gösterir.", "2. kart; karanlık olduğu için gece gösterir.", "3. kart; okul günün en önemli olayıdır.", "4. kart; dede hikâyenin en yaşlı kişisidir."], "A", "Sonuç, olayların bittiği bölümdür.", "Kızakla eve dönüş günün sonudur.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: sabah karanlığıdır, giriştir.", "C": "Doğru ama ilgisiz: önem ölçüt değildir.", "D": "Doğru ama ilgisiz: ölçüt değildir."}, beceri="sonuç bölümü", mantik="K5b gerekçe", **V("V05")))
S.append(Q("K", ["grafikli", "metin", "veri"], "grafik", G1 + "\n\n<b>Grafiğe göre metnin en uzun bölümü hangisidir?</b>",
  ["Gelişme", "Giriş", "Sonuç", "Giriş ve sonuç eşittir."], "A", "Bölümlerin cümle sayıları karşılaştırılır.", "Gelişme 6 + 7 = 13 cümledir.", "Doğru cevap A'dır.",
  {"B": "Grafik okuma hatası: 3 cümledir.", "C": "Grafik okuma hatası: 2 cümledir.", "D": "Grafik okuma hatası: 3 ve 2 eşit değildir."}, beceri="grafik okuma", mantik="K12 grafik", **V("V06")))
S.append(Q("O", ["grafikli", "metin", "hesap"], "grafik", G1 + "\n\n<b>Metindeki toplam cümle sayısı kaçtır?</b>",
  ["18", "13", "16", "20"], "A", "Bütün sütunlar toplanır.", "3 + 6 + 7 + 2 = 18", "Doğru cevap A'dır.",
  {"B": "Eksik adım: yalnız gelişme toplanmıştır.", "C": "Karıştırılan kavram: işlem hatasıdır.", "D": "Karıştırılan kavram: işlem hatasıdır."}, beceri="grafik hesap", mantik="K15 hesap", **V("V06")))
S.append(Q("Z", ["grafikli", "metin", "öncüllü"], "grafik", G1 + "\n\nI. Gelişme bölümü iki paragraftan oluşmaktadır.\nII. Giriş ve sonuç bölümlerinin toplam cümle sayısı, gelişmenin 1. paragrafından azdır.\nIII. Sonuç bölümü, metnin en uzun bölümüdür.\n\n<b>Hangileri grafikle desteklenir?</b>",
  ["I ve II", "Yalnız I", "II ve III", "I, II ve III"], "A", "Yargılar grafik değerleriyle sınanır.", "Gelişme 1. ve 2. paragraf (I doğru). 3 + 2 = 5 < 6 (II doğru). Sonuç 2 cümleyle en kısadır (III yanlış).", "Doğru olanlar I ve II'dir.",
  {"B": "Eksik adım: II de doğrudur.", "C": "Aşırı genelleme: III yanlıştır.", "D": "Aşırı genelleme: III yanlıştır."}, beceri="grafik yorumu", mantik="K1 öncüllü", sabit_sira=True, **V("V06")))
S.append(Q("Z", ["metin", "bağlam", "uzun şıklı"], "metin", "(I) Kutup bölgelerinde yaşayan İnuitler, binlerce yıldır zorlu iklim koşullarına uyum sağlamıştır. (II) Kardan yaptıkları iglolar, içerideki sıcaklığı dışarıya göre çok daha yüksek tutar. (III) Avcılık ve balıkçılık, beslenmelerinin temelini oluşturur. (IV) Kızak köpekleri ise hem ulaşımda hem avda en büyük yardımcılarıdır. (V) Kısacası İnuitler, doğayla uyum içinde yaşamanın güzel bir örneğidir.\n\n<b>Bu metnin bölümleri en doğru biçimde hangisinde gösterilmiştir?</b>",
  ["Giriş: I · Gelişme: II, III, IV · Sonuç: V", "Giriş: I, II · Gelişme: III · Sonuç: IV, V", "Giriş: II · Gelişme: I, III, IV · Sonuç: V", "Giriş: I · Gelişme: II, III · Sonuç: IV, V"], "A", "Giriş konuyu tanıtır, gelişme ayrıntılandırır, sonuç toparlar.", "I konuyu açar; II-IV ayrıntıları verir; \"Kısacası\" ile başlayan V sonuçtur.", "Doğru cevap A'dır.",
  {"B": "Eksik adım: II bir ayrıntıdır.", "C": "Ters ilişki: I giriştir.", "D": "Eksik adım: IV bir ayrıntıdır, sonuç değildir."}, beceri="bilgilendirici metnin bölümleri", mantik="K5 seçme"))
S.append(Q("O", ["metin", "olumsuz", "yanlış seçim"], "metin", "Dört öğrenci bir hikâyenin bölümleri hakkında şunları söyledi:\n\nEge: \"Serimde kişiler, yer ve zaman tanıtılır.\"\nNil: \"Düğümde olaylar karmaşıklaşır ve merak artar.\"\nBerk: \"Çözüm bölümü her zaman hikâyenin ilk paragrafındadır.\"\nAda: \"Sonuçta olaylar bir sona bağlanır.\"\n\n<b>Hangi öğrencinin söylediği <u>yanlıştır</u>?</b>",
  ["Berk", "Ege", "Nil", "Ada"], "A", "Çözüm, düğümden sonra gelir.", "Çözüm ilk paragrafta olamaz; düğümün ardından gelir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: doğrudur.", "C": "Ters ilişki: doğrudur.", "D": "Ters ilişki: doğrudur."}, beceri="yanlış bilgi", mantik="K3b yanlış seçim", baglam=False))
S.append(Q("K", ["metin", "düzeltme", "yanlış düşünce"], "metin", "Efe şöyle diyor: \"Bir metnin bölümlerini belirlemek için yalnızca paragraf sayısına bakmak yeterlidir; ilk paragraf her zaman giriş, son paragraf her zaman sonuçtur.\"\n\n<b>Efe'nin düşüncesi hangi biçimde düzeltilirse doğru olur?</b>",
  ["\"Bölümleri belirlerken paragrafların içeriğine ve işlevine bakmalıyım.\"", "\"Bölümleri belirlerken yalnızca başlığa bakmalıyım.\"", "\"Metinlerin bölümleri yoktur.\"", "\"Bütün metinler tam üç paragraftan oluşur.\""], "A", "Bölümler, içerik ve işlevle belirlenir.", "A, işlevsel çözümlemeyi anlatır.", "Doğru cevap A'dır.",
  {"B": "Eksik adım: başlık yetmez.", "C": "Ters ilişki: bölümler vardır.", "D": "Aşırı genelleme: paragraf sayısı değişir."}, beceri="yanlış düşünceyi düzeltme", mantik="Tip3d düzeltme", baglam=False))
S.append(Q("O", ["metin", "öncüllü", "kural"], "metin", "I. Giriş bölümü, okuru konuya hazırlar.\nII. Gelişme bölümü, konunun ayrıntılarla işlendiği bölümdür.\nIII. Sonuç bölümünde konuyla ilgisi olmayan yeni bir konuya geçilir.\n\n<b>Hangileri doğrudur?</b>",
  ["I ve II", "Yalnız I", "I ve III", "II ve III"], "A", "Sonuç, konuyu toparlar.", "I ve II doğrudur; III yanlıştır.", "Doğru olanlar I ve II'dir.",
  {"B": "Eksik adım: II de doğrudur.", "C": "Karıştırılan kavram: III yanlıştır.", "D": "Karıştırılan kavram: III yanlıştır."}, beceri="bölüm bilgisi", mantik="K1b öncüllü", sabit_sira=True, baglam=False))
S.append(Q("K", ["metin", "boşluk", "geçiş"], "metin", "Bir bilgilendirici metnin son paragrafı şöyle başlıyor: \"---- kutup bölgeleri, iklim değişikliğinden en çok etkilenen yerlerdir.\"\n\n<b>Boşluğa, paragrafın sonuç bölümü olduğunu en iyi gösteren ifade hangisidir?</b>",
  ["Sonuç olarak", "İlk olarak", "Örneğin", "Bir gün"], "A", "Bazı bağlayıcı ifadeler bölümün işlevini gösterir.", "\"Sonuç olarak\" toparlama bildirir.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: giriş ifadesidir.", "C": "Karıştırılan kavram: gelişmede örnek bildirir.", "D": "Karıştırılan kavram: öykü başlangıcıdır."}, beceri="sonuç ifadesi", mantik="K9 boşluk doldurma", baglam=False))
S.append(Q("O", ["metin", "ayırt etme", "bölüm"], "metin", "\"Kar, iglonun çevresini bembeyaz bir örtü gibi sarmıştı. Nanuk, babasıyla ilk kez ava çıkacağı sabahı heyecanla bekliyordu.\"\n\n<b>Bu cümleler bir hikâyenin hangi bölümünden alınmış olabilir ve neden?</b>",
  ["Serim; yer, kişi ve başlayacak olay tanıtılmaktadır.", "Düğüm; olaylar en karmaşık hâlini almıştır.", "Çözüm; sorun çözülmüştür.", "Sonuç; hikâye sona bağlanmıştır."], "A", "Bölüm, cümlelerin işlevinden belirlenir.", "Mekân (iglo, kar), kişi (Nanuk) ve beklenen olay tanıtılmaktadır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: henüz olay başlamamıştır.", "C": "Ters ilişki: sorun yoktur.", "D": "Ters ilişki: olay başlamamıştır."}, beceri="bölümü ayırt etme", mantik="K10 ayırt etme", baglam=False))
S.append(Q("Z", ["metin", "belirleme", "paragraf işlevi"], "metin", "(I) Norveç'te kışın bazı bölgelerde güneş haftalarca doğmaz. (II) Bu döneme \"kutup gecesi\" denir. (III) İnsanlar bu karanlıkta sokakları ve evleri renkli ışıklarla aydınlatır. (IV) Okullarda çocuklara D vitamini takviyesi verilir.\n\n<b>Bu paragrafın hangi cümlesinden sonra gelişme bölümüne geçildiği söylenebilir?</b>",
  ["II. cümleden sonra", "I. cümleden sonra", "III. cümleden sonra", "IV. cümleden sonra"], "A", "Giriş konuyu ve kavramı tanıtır; gelişme ayrıntıları verir.", "I ve II konuyu ve kavramı tanıtır; III ve IV kutup gecesinde yapılanları anlatır.", "Doğru cevap A'dır.",
  {"B": "Eksik adım: II kavramı tanıtmaya devam eder.", "C": "Eksik adım: III ayrıntıdır.", "D": "Ters ilişki: son cümledir."}, beceri="bölüm geçişi", mantik="K2 belirleme", baglam=False))
O = []
O.append(M("K", "resim", R + OD.strip(),
  [("a", "Hikâyenin serim, düğüm, çözüm ve sonuç bölümlerini duraklarla eşleştiriniz.", "Serim: 1 · Düğüm: 2-3 · Çözüm: 4 · Sonuç: 5", 6),
   ("b", "Doruk noktasının hangi durak olduğunu gerekçesiyle yazınız.", "3. durak; gerilimin en yüksek olduğu, çocuğun tehlikede olduğu an", 6)],
  "a ve b doğru: 12 puan.", "a'da her bölüm 1,5; b 6 puan.", "Eşleştirme yapılamamış.", **W("V01")))
O.append(M("O", "resim", R + "Görselde Can'ın kutuplardaki bir gününü anlatan hikâyenin dört kartı karışık verilmiştir: 1. kartta gece kızakla eve dönüş; 2. kartta karanlıkta uyanma; 3. kartta okulda iglo maketi; 4. kartta dedesiyle balık tutma.",
  [("a", "Kartları doğru sıraya koyunuz.", "2 - 3 - 4 - 1", 6),
   ("b", "Giriş ve sonuç kartları için birer cümle yazınız.", "Giriş: O sabah Can, karanlıkta fenerini yakarak uyandı. · Sonuç: Kuzey ışıkları altında kızağıyla eve dönerken yorgun ama mutluydu.", 6)],
  "a ve b doğru: 12 puan.", "a 6; b'de her cümle 3 puan.", "Sıralama yapılamamış.", **W("V05")))
O.append(M("O", "grafik", G1,
  [("a", "Giriş, gelişme ve sonuç bölümlerinin cümle sayılarını yazınız.", "Giriş 3 · Gelişme 13 · Sonuç 2", 6),
   ("b", "Gelişme bölümünün neden en uzun bölüm olduğunu açıklayınız.", "Gelişmede konu ayrıntılarla, örnek ve açıklamalarla işlenir.", 6)],
  "a ve b doğru: 12 puan.", "a'da her bölüm 2; b 6 puan.", "Grafik okunamamış.", **W("V06")))
O.append(M("Z", "resim", R + "Görselde Norveç'teki arkadaşa yazılmış bir mektup vardır: sağ üstte tarih, sol üstte hitap, üç paragraf, altta kapanış ve imza.",
  [("a", "Mektubun beş bölümünü sırasıyla adlandırınız.", "Tarih, hitap, paragraflar (iç kısım), kapanış, imza", 5),
   ("b", "Bu mektup için bir hitap ve bir kapanış cümlesi yazınız.", "Hitap: Sevgili Nora, · Kapanış: Cevabını sabırsızlıkla bekliyorum, sevgilerimle.", 6)],
  "a ve b doğru: 11 puan.", "a 5; b'de her cümle 3 puan.", "Bölümler adlandırılamamış.", **W("V04")))
O.append(M("Z", "metin", "Kutuplarda ya da çölde yaşayan bir çocuğun bir gününü anlatan bir hikâye yazınız. Hikâyeniz en az 10 cümleden oluşsun ve serim, düğüm, çözüm ve sonuç bölümlerini içersin. Serimde kişileri, yeri ve zamanı tanıtınız; düğümde merak uyandıran bir sorun oluşturunuz; çözümde sorunun nasıl çözüldüğünü, sonuçta olayların nasıl bittiğini anlatınız. Hikâyenizin altına her bölümün hangi cümlelerden oluştuğunu belirtiniz.",
  [], "Ölçütlerin tamamı: 53 puan.", "Serim (kişi, yer, zaman) 9; düğüm (sorun ve merak) 10; çözüm 9; sonuç 7; bölümlerin belirtilmesi 10; en az 10 cümle 4; yazım-noktalama 4.", "Yazı yazılmamış.",
  puan=53, beklenen="Serim, düğüm, çözüm ve sonuç bölümleri belirgin, en az 10 cümlelik hikâye ve altında bölümlerin hangi cümlelerden oluştuğunu gösteren açıklama.", cevap_mm=130))
bitir(6, K, MET, H, "T6_O17", "Metnin Bölümleri", S, O, kok)
