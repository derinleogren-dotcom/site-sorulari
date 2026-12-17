"""6 · T.D.6.1 · Dinlemede/izlemede materyal seçimini yönetebilme · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.D.6.1"; MET = "Dinlemede/izlemede materyal seçimini yönetebilme"
H = "1. Tema Dilimizin Zenginliği · 1-6. hafta · dinlemede/izlemede materyal seçimi"
ETIKETLI = {"V01": None, "V05": None}
TARIF = {
 "V01": "Dört numaralı panel: 1 radyo, 2 telefonda podcast, 3 televizyonda ceylan belgeseli, 4 kulaklık ve kitapla sesli kitap.",
 "V02": "Elif kahvaltı masasında; düşünce balonunda yağmur bulutu ve şemsiye; masada soldan sağa radyo, kulaklık, tablette çizgi film.",
 "V03": "Tablet ekranında soldan sağa üç video kartı: 1 önlüklü bilim insanı ve köşede kurum arması; 2 şaşkın yüz ve büyük ünlem; 3 bulanık resim ve bağlantı yok simgesi.",
 "V04": "Defne'nin düşünce balonunda kum saati; ekranda soldan sağa dağ, deniz, uzay videoları; süre çubukları kısa, orta, çok uzun.",
 "V05": "İki numaralı panel: 1'de Ali kulaklıkla telefondan dinliyor, yanında manzara penceresi; 2'de sınıfta projeksiyonla ceylan belgeseli izleniyor, öğretmen perdenin yanında.",
 "V06": "Can tablete bakıyor; ekranda iki video: solda karanlık ormanlı korkutucu gece sahnesi, köşede kırmızı yuvarlak; sağda çocuklara yönelik köpüklü bilim deneyi, köşede yeşil yuvarlak.",
 "V07": "Sütun grafik: 6/C sınıfının hafta sonu en çok tercih ettiği materyal: belgesel 9, çizgi film 7, sesli kitap 6, podcast 4, radyo 2.",
}
kok, SET, V, W = kur(6, K, TARIF, ETIKETLI)
R = "Görseli inceleyiniz.\n\n"
P1 = "Panellerde 1'de radyo, 2'de telefonda podcast, 3'te televizyonda belgesel, 4'te sesli kitap (kulaklık ve kitap) gösterilmiştir.\n\n"
EL = "Elif kahvaltı yaparken bugün havanın yağmurlu olup olmayacağını merak etmektedir. Masada soldan sağa radyo, sesli kitap için kulaklık ve çizgi film açık bir tablet vardır.\n\n"
VD = "Tablette soldan sağa üç video vardır: 1. videonun küçük resminde önlüklü bir bilim insanı ve köşede bir kurumun arması; 2. videonun küçük resminde şaşkın bir yüz ve kocaman ünlem işareti; 3. videonun küçük resmi bulanık ve üzerinde bağlantı yok simgesi bulunmaktadır.\n\n"
DF = "Defne'nin video izlemek için yalnızca 10 dakikası vardır. Ekranda soldan sağa dağ, deniz ve uzay videoları vardır; süre çubukları sırasıyla kısa (çeyrek), orta (yarım) ve çok uzun (tam dolu) görünmektedir.\n\n"
CN = "Can'ın tabletinde iki video vardır: solda karanlık ormanda kırmızı gözlerin olduğu korkutucu bir gece sahnesi ve köşede kırmızı yaş sınırı işareti; sağda çocuklara yönelik köpüklü bir bilim deneyi ve köşede yeşil \"her yaşa uygun\" işareti. Can sağdaki videoyu seçmektedir.\n\n"
G1 = "Grafikte, 6/C sınıfındaki öğrencilerin hafta sonu en çok tercih ettiği dinleme/izleme materyali ve öğrenci sayıları verilmiştir."
S = []
S.append(Q("K", ["görselli", "materyal", "sınıflama"], "resim", R + P1 + "<b>Numaralanmış materyallerden hangisi hem göze hem kulağa hitap eder?</b>",
  ["Yalnız 3", "1 ve 2", "2 ve 4", "1, 3 ve 4"], "A", "Görsel-işitsel materyaller hem görüntü hem ses içerir.", "Yalnız televizyondaki belgesel görüntü ve ses sunar.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: yalnız işitseldir.", "C": "Karıştırılan kavram: yalnız işitseldir.", "D": "Karıştırılan kavram: 1 ve 4 işitseldir."}, beceri="materyal türünü ayırma", mantik="K5 sınıflama", sabit_sira=True, **V("V01")))
S.append(Q("O", ["görselli", "materyal", "amaç"], "resim", R + P1 + "Ayşe, okumaya vakit bulamadığı bir romanı yürüyüş yaparken dinlemek istemektedir.\n\n<b>Ayşe'nin amacına en uygun materyal hangi panelde gösterilmiştir?</b>",
  ["4", "1", "2", "3"], "A", "Materyal amaca göre seçilir.", "Romanı dinlemek için sesli kitap uygundur.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: radyo romanı sunmaz.", "C": "Karıştırılan kavram: podcast söyleşi içindir.", "D": "Ters ilişki: yürürken izlenemez."}, beceri="amaca göre seçim", mantik="K2 belirleme", sabit_sira=True, **V("V01")))
S.append(Q("K", ["görselli", "amaç", "seçim"], "resim", R + EL + "<b>Elif'in merakını gidermek için seçmesi gereken materyal hangisidir?</b>",
  ["Radyodaki hava durumu haberi", "Sesli kitaptaki masal", "Tabletteki çizgi film", "Hiçbiri; pencereden bakmak yeterlidir"], "A", "Güncel bilgi için haber yayını seçilir.", "Balondaki bulut ve şemsiye hava durumunu sorar.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: bilgi vermez.", "C": "Doğru ama ilgisiz: eğlence içindir.", "D": "Aşırı genelleme: gün içindeki değişim pencereden görülmez."}, beceri="amaç-materyal", mantik="K6 amaç", **V("V02")))
S.append(Q("O", ["görselli", "amaç", "olumsuz"], "resim", R + EL + "<b>Masadaki materyallerden hangisi Elif'in bu andaki amacına <u>uygun değildir</u>?</b>",
  ["Çizgi film açık tablet", "Radyo", "Hiçbiri; hepsi uygundur", "Radyo ve tablet birlikte"], "A", "Amaca hizmet etmeyen materyal elenir.", "Çizgi film hava durumu bilgisi vermez.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: amaca uygundur.", "C": "Aşırı genelleme: tablet uygun değildir.", "D": "Karıştırılan kavram: radyo uygundur."}, beceri="uygunsuz materyali eleme", mantik="K3 olumsuz", **V("V02")))
S.append(Q("O", ["görselli", "güvenilirlik", "ipucu"], "resim", R + VD + "<b>Fen ödevi için bilgi edinmek isteyen bir öğrencinin seçmesi gereken video hangisidir ve bunu gösteren ipucu nedir?</b>",
  ["1. video; uzman bir kişi ve bir kurumun arması bulunması", "2. video; küçük resmin çok dikkat çekici olması", "3. video; resmin bulanık olması", "2. video; ünlem işaretinin önemli bilgiye işaret etmesi"], "A", "Güvenilir kaynak, uzman ve kurum bilgisi taşır.", "1. videoda bilim insanı ve kurum arması vardır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: abartılı küçük resim güvenilirlik göstermez.", "C": "Ters ilişki: video açılmamaktadır.", "D": "Karıştırılan kavram: ünlem abartının işaretidir."}, beceri="güvenilir materyali seçme", mantik="K4c görsel ipucu", **V("V03")))
S.append(Q("Z", ["görselli", "güvenilirlik", "çıkarım"], "resim", R + VD + "<b>2. videonun bilgi edinmek için güvenilir bir seçim olmayabileceğini düşündüren durum hangisidir?</b>",
  ["Küçük resminin bilgi vermekten çok izleyiciyi şaşırtıp tıklatmaya yönelik olması", "Süresinin kısa olması", "Bir bilim insanının konuşması", "Videonun açılmaması"], "A", "Abartılı küçük resimler tıklanma amacı taşıyabilir.", "Şaşkın yüz ve kocaman ünlem abartıyı gösterir.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: süre güvenilirliği belirlemez.", "C": "Karıştırılan kavram: 1. videodur.", "D": "Karıştırılan kavram: 3. videodur."}, beceri="güvenilirlik çıkarımı", mantik="K4 çıkarım", **V("V03")))
S.append(Q("K", ["görselli", "süre", "uygulama"], "resim", R + DF + "<b>Defne'nin bir videoyu yarıda bırakmadan izleyebilmesi için hangi videoyu seçmesi uygundur?</b>",
  ["Dağ videosu", "Deniz videosu", "Uzay videosu", "Deniz ve uzay videoları"], "A", "Materyal, ayrılan süreye göre seçilir.", "En kısa süre çubuğu dağ videosundadır.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: orta uzunluktadır.", "C": "Ters ilişki: en uzundur.", "D": "Ters ilişki: süre yetmez."}, beceri="süreye göre seçim", mantik="K7 uygulama", **V("V04")))
S.append(Q("Z", ["görselli", "süre", "sıralama"], "resim", R + DF + "<b>Videolar süresi en kısadan en uzuna doğru sıralandığında hangisi elde edilir?</b>",
  ["Dağ - deniz - uzay", "Uzay - deniz - dağ", "Deniz - dağ - uzay", "Dağ - uzay - deniz"], "A", "Süre çubukları karşılaştırılır.", "Çeyrek, yarım, tam dolu.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: uzundan kısayadır.", "C": "Grafik okuma hatası: deniz dağdan uzundur.", "D": "Grafik okuma hatası: uzay en uzundur."}, beceri="süre karşılaştırma", mantik="K9 sıralama", sabit_sira=True, **V("V04")))
S.append(Q("O", ["görselli", "ortam", "neden"], "resim", R + "1. panelde Ali otobüste kulaklıkla telefondan podcast dinlemektedir; 2. panelde sınıfta projeksiyonla belgesel izlenmektedir.\n\n<b>Ali'nin otobüste kulaklık kullanmasının en önemli nedeni nedir?</b>",
  ["Ortak alanda başkalarını rahatsız etmemek", "Telefonunun şarjını korumak", "Podcast'in görüntüsünü daha iyi görmek", "Otobüsün sesini artırmak"], "A", "Materyal ortama uygun biçimde kullanılır.", "Otobüs ortak bir alandır.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: kulaklık şarjı korumaz.", "C": "Karıştırılan kavram: podcast işitseldir.", "D": "Ters ilişki: anlamsızdır."}, beceri="ortama uygun kullanım", mantik="K6b neden", **V("V05")))
S.append(Q("Z", ["görselli", "ortam", "karşılaştırma"], "resim", R + "1. panelde Ali otobüste kulaklıkla telefondan podcast dinlemektedir; 2. panelde sınıfta projeksiyonla belgesel izlenmektedir.\n\n<b>İki panel karşılaştırıldığında hangi sonuca ulaşılır?</b>",
  ["Bireysel dinlemede kişisel araçlar, toplu izlemede herkesin görebileceği araçlar seçilir.", "Belgesel yalnızca okulda izlenebilir.", "Podcast yalnızca otobüste dinlenebilir.", "İki ortamda da aynı araç kullanılmalıdır."], "A", "Ortam ve kişi sayısı materyal seçimini etkiler.", "Ali tek başına kulaklık; sınıf birlikte projeksiyon kullanmaktadır.", "Doğru cevap A'dır.",
  {"B": "Aşırı genelleme: her yerde izlenebilir.", "C": "Aşırı genelleme: her yerde dinlenebilir.", "D": "Ters ilişki: araçlar farklıdır."}, beceri="ortamları karşılaştırma", mantik="Tip2 karşılaştırma", **V("V05")))
S.append(Q("O", ["görselli", "yaş", "değerlendirme"], "resim", R + CN + "<b>Can'ın seçimiyle ilgili en doğru değerlendirme hangisidir?</b>",
  ["Yerindedir; yaşına uygun ve öğretici bir videoyu seçmiştir.", "Yanlıştır; korkutucu video daha heyecanlıdır.", "Yerindedir; çünkü video kısadır.", "Yanlıştır; bilim videoları yalnızca okulda izlenir."], "A", "Materyal yaşa ve ilgiye uygun olmalıdır.", "Sağdaki videoda yeşil işaret ve çocuklara yönelik deney vardır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: yaş sınırı vardır.", "C": "Doğru ama ilgisiz: gerekçe süre değildir.", "D": "Aşırı genelleme: her yerde izlenebilir."}, beceri="seçimi değerlendirme", mantik="K13b değerlendirme", **V("V06")))
S.append(Q("Z", ["görselli", "yaş", "öncüllü"], "resim", R + CN + "I. Kırmızı işaret, videonun Can'ın yaşı için uygun olmayabileceğini gösterir.\nII. Can, materyal seçerken yaş sınırı işaretlerini dikkate almıştır.\nIII. Can, videoları yalnızca küçük resimlerin renklerine göre seçmiştir.\n\n<b>Numaralanmış yargılardan hangileri doğrudur?</b>",
  ["I ve II", "Yalnız I", "II ve III", "I, II ve III"], "A", "Yaş sınırı işaretleri seçimde ölçüttür.", "Kırmızı yaş sınırı (I), Can yeşil işaretliyi seçti (II); renge göre seçtiğine dair bilgi yoktur (III).", "Doğru olanlar I ve II'dir.",
  {"B": "Eksik adım: II de doğrudur.", "C": "Aşırı genelleme: III yanlıştır.", "D": "Aşırı genelleme: III yanlıştır."}, beceri="yaş ölçütü", mantik="K1 öncüllü", sabit_sira=True, **V("V06")))
S.append(Q("K", ["grafikli", "tercih", "veri"], "grafik", G1 + "\n\n<b>Grafiğe göre en az tercih edilen materyal hangisidir?</b>",
  ["Radyo", "Podcast", "Sesli kitap", "Belgesel"], "A", "En kısa sütun okunur.", "Radyo 2'dir.", "Doğru cevap A'dır.",
  {"B": "Grafik okuma hatası: 4'tür.", "C": "Grafik okuma hatası: 6'dır.", "D": "Ters ilişki: en çok tercih edilendir."}, beceri="grafik okuma", mantik="K12 grafik", **V("V07")))
S.append(Q("O", ["grafikli", "tercih", "hesap"], "grafik", G1 + "\n\n<b>Ankete katılan öğrenci sayısı kaçtır?</b>",
  ["28", "26", "24", "30"], "A", "Değerler toplanır.", "9 + 7 + 6 + 4 + 2 = 28", "Doğru cevap A'dır.",
  {"B": "İşlem hatası: radyo eklenmemiştir.", "C": "İşlem hatası: podcast eklenmemiştir.", "D": "İşlem hatası: fazla toplanmıştır."}, beceri="grafik hesap", mantik="K15 hesap", **V("V07")))
S.append(Q("Z", ["grafikli", "tercih", "yorum"], "grafik", G1 + "\n\n<b>Belgesel ve çizgi film görsel-işitsel; sesli kitap, podcast ve radyo yalnızca işitsel materyal olduğuna göre grafikten hangi sonuç çıkarılır?</b>",
  ["Görsel-işitsel materyali seçenler, yalnızca işitsel materyali seçenlerden 4 kişi fazladır.", "İşitsel materyali seçenler daha fazladır.", "İki gruptaki öğrenci sayısı eşittir.", "Görsel-işitsel materyali seçenler 9 kişidir."], "A", "Gruplar toplanıp karşılaştırılır.", "9 + 7 = 16; 6 + 4 + 2 = 12; fark 4.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: 12 < 16.", "C": "İşlem hatası: eşit değildir.", "D": "Eksik adım: yalnız belgesel alınmıştır."}, beceri="grafikte gruplama", mantik="K12b gruplama", **V("V07")))
S.append(Q("Z", ["metin", "bağlam", "uzun şıklı"], "metin", "Zeynep, \"Dilimizin Zenginliği\" teması için Türkçedeki deyimlerin nasıl ortaya çıktığını anlatan bir sunum hazırlayacaktır. Bunun için bir hafta süresi vardır.\n\n<b>Zeynep'in dinleme/izleme materyali seçerken izleyeceği en doğru yol hangisidir?</b>",
  ["Konuyla ilgili, güvenilir bir kurum ya da uzman tarafından hazırlanmış, yaşına uygun ve süresi planına uyan bir belgesel ya da söyleşi seçmek", "İzlenme sayısı en yüksek olan videoyu konusuna bakmadan seçip izlemek ve sunumu bu videoya göre hazırlamak", "Bir hafta boyunca karşısına çıkan bütün videoları sırayla izlemek, hangisinin konuyla ilgili olduğuna sonra karar vermek", "En kısa videoyu seçmek, kaynağını ve içeriğini kontrol etmeden sunumda kullanmak"], "A", "Materyal seçiminde amaç, güvenilirlik, yaş ve süre ölçütleri birlikte düşünülür.", "A seçeneği bütün ölçütleri kapsar.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: popülerlik güvenilirlik değildir.", "C": "Ters ilişki: plansız seçimdir.", "D": "Eksik adım: kaynak kontrolü yoktur."}, beceri="ölçütlü seçim planı", mantik="K14 uzun şıklı", baglam=True))
S.append(Q("O", ["metin", "bağlam", "boşluk"], "metin", "\"Bir materyali seçmeden önce onu kimin hazırladığına bakarım; çünkü ---- .\"\n\n<b>Bu cümlede boş bırakılan yere aşağıdakilerden hangisi getirilmelidir?</b>",
  ["kaynağın güvenilir olması, öğrendiğim bilginin doğru olmasını sağlar", "ünlü kişilerin videoları her zaman eğlencelidir", "hazırlayanın adı videonun süresini gösterir", "her video aynı kişi tarafından hazırlanır"], "A", "Kaynağı kontrol etmek güvenilirlik içindir.", "Hazırlayan, bilginin doğruluğunu etkiler.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: eğlence güvenilirlik değildir.", "C": "Doğru ama ilgisiz: süre ayrı bilgidir.", "D": "Ters ilişki: yanlıştır."}, beceri="güvenilirlik gerekçesi", mantik="K8 boşluk", baglam=True))
S.append(Q("K", ["metin", "ölçüt", "ayırt etme"], "metin", "I. Materyalin amaca uygun olması\nII. Materyalin güvenilir bir kaynaktan gelmesi\nIII. Materyalin küçük resminin renkli olması\nIV. Materyalin süresinin ayrılan zamana uyması\n\n<b>Numaralanmış maddelerden hangisi dinleme/izleme materyali seçerken dikkate alınacak bir ölçüt <u>değildir</u>?</b>",
  ["III", "I", "II", "IV"], "A", "Seçim ölçütleri amaç, güvenilirlik, yaş ve süredir.", "Küçük resmin rengi bir ölçüt değildir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: ölçüttür.", "C": "Ters ilişki: ölçüttür.", "D": "Ters ilişki: ölçüttür."}, beceri="ölçütleri ayırt etme", mantik="Tip3d ayırt etme", sabit_sira=True))
S.append(Q("O", ["metin", "ölçüt", "kavram"], "metin", "Emre yarın sınava girecektir ve konu tekrarı için yarım saati vardır. Önerilen konu anlatım videosu iki buçuk saat sürmektedir. Emre bu videoyu şimdilik izlememeye karar verir.\n\n<b>Emre'nin kararında en çok hangi ölçütü dikkate aldığı söylenebilir?</b>",
  ["Süre", "Güvenilirlik", "Yaşa uygunluk", "Ortam"], "A", "Seçim kararı ölçütlerle açıklanır.", "Yarım saat, iki buçuk saatlik video için yetmez.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: kaynaktan söz edilmez.", "C": "Doğru ama ilgisiz: yaştan söz edilmez.", "D": "Doğru ama ilgisiz: ortamdan söz edilmez."}, beceri="ölçütü belirleme", mantik="K11 kavram"))
S.append(Q("Z", ["metin", "amaç", "eşleştirme"], "metin", "I. Oynanan maçın sonucunu anında öğrenmek   a) Belgesel\nII. Kutup ayılarının yaşamını görüntülü öğrenmek   b) Sesli kitap\nIII. Yolculukta bir romanı dinlemek   c) Radyodaki canlı yayın\n\n<b>Amaçlar en uygun materyallerle eşleştirildiğinde hangisi elde edilir?</b>",
  ["I-c, II-a, III-b", "I-a, II-b, III-c", "I-b, II-c, III-a", "I-c, II-b, III-a"], "A", "Materyal amaca göre eşleştirilir.", "Canlı yayın anlık, belgesel görüntülü, sesli kitap roman içindir.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: sıra eşleştirilmiştir.", "C": "Karıştırılan kavram: amaç-materyal karışmıştır.", "D": "Karıştırılan kavram: II ve III karışmıştır."}, beceri="amaç-materyal eşleştirme", mantik="Tip3k eşleştirme", sabit_sira=True))
O = []
O.append(M("K", "resim", R + P1.strip(),
  [("a", "Panellerdeki materyalleri yalnızca işitsel ve görsel-işitsel olarak gruplayınız.", "İşitsel: 1, 2, 4 · Görsel-işitsel: 3", 6),
   ("b", "Panellerden birini seçerek hangi amaçla kullanılabileceğini bir cümleyle yazınız.", "Örnek: Belgeseli hayvanların yaşamını görüntülü öğrenmek için izlerim.", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6 puan.", "Gruplama yapılamamış.", **W("V01")))
O.append(M("O", "resim", R + VD.strip(),
  [("a", "Fen ödevi için seçeceğiniz videoyu ve gerekçesini yazınız.", "1. video; uzman ve kurum bilgisi güvenilirliği gösterir.", 6),
   ("b", "Diğer iki videoyu neden seçmeyeceğinizi yazınız.", "2. video abartılı, tık tuzağı olabilir; 3. video açılmıyor.", 6)],
  "a ve b doğru: 12 puan.", "a'da seçim 3, gerekçe 3; b'de her video 3 puan.", "Seçim yapılamamış.", **W("V03")))
O.append(M("O", "grafik", G1,
  [("a", "En çok ve en az tercih edilen materyalleri öğrenci sayılarıyla yazınız.", "En çok: Belgesel (9) · En az: Radyo (2)", 6),
   ("b", "Belgeseli tercih edenlerin, podcast'i tercih edenlerden kaç fazla olduğunu işlemle gösteriniz.", "9 - 4 = 5", 6)],
  "a ve b doğru: 12 puan.", "a'da her bilgi 3; b 6 puan.", "Grafik okunamamış.", **W("V07")))
O.append(M("Z", "resim", R + CN.strip(),
  [("a", "Can'ın seçimini yaş ve ilgi ölçütlerine göre değerlendiriniz.", "Doğru seçim; yaşına uygun ve öğretici bir video seçmiştir.", 5),
   ("b", "Kardeşi için video seçecek birine iki öneri yazınız.", "Örnek: Yaş sınırı işaretine bakmalı; içeriğin öğretici olup olmadığını kontrol etmeli.", 6)],
  "a ve b doğru: 11 puan.", "a 5; b'de her öneri 3 puan.", "Değerlendirme yapılamamış.", **W("V06")))
O.append(M("Z", "metin", "Okulunuzda \"Dilimizin Zenginliği\" haftası düzenlenecektir. Sınıfınız için bir dinleme/izleme listesi hazırlayan bir yazı yazınız. Yazınızda en az üç materyal öneriniz; her biri için türünü (radyo, podcast, belgesel, sesli kitap vb.), neden seçtiğinizi ve amaç, güvenilirlik, yaşa uygunluk, süre ölçütlerinden en az ikisine nasıl uyduğunu açıklayınız. Yazınız en az 8 cümle olsun.",
  [], "Ölçütlerin tamamı: 53 puan.", "Üç materyal önerisi (her biri 5) 15; tür ve seçim gerekçesi 12; ölçütlerle ilişkilendirme 14; düzenli anlatım 4; en az 8 cümle 3; yazım-noktalama 5.", "Yazı yazılmamış.",
  puan=53, beklenen="Temaya uygun en az üç materyali türü, seçim gerekçesi ve ölçütlerle ilişkisiyle açıklayan en az 8 cümlelik yazı.", cevap_mm=120))
bitir(6, K, MET, H, "T6_D1", "Dinlemede/İzlemede Materyal Seçimi", S, O, kok)
