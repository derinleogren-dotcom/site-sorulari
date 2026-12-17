"""7 · T.D.7.3 · Dinleyeceğinin içeriğine yönelik tahmin · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.D.7.3"; MET = "Dinleyeceğinin/izleyeceğinin içeriğine yönelik tahminde bulunabilme"
H = "1. Tema · 1-2. hafta · dinlemede tahmin"
ETIKETLI = {}
TARIF = {
 "V01": "Roket ve astronotlu video küçük resmi.", "V02": "Doğa sesleri podcast kapağı.", "V03": "Karlı yolda kağnı ve kadın afişi.",
 "V04": "Sel haberi açılışı.", "V05": "Filiz, fidan, boş kare.", "V06": "Yusuf radyoda fırtına sesleri duyuyor.",
 "G01": "Sütun grafik: tahminleri doğru çıkan öğrenci sayısı.",
}
kok, SET, V, W = kur(7, K, TARIF, ETIKETLI)
GK = "/mnt/project-files/gorseller/turkce/7/T.D.7.3/"
bar(GK + "T7_D3_G01.png", ["Yalnız başlık", "Başlık + görsel", "Başlık + görsel + ön bilgi"], [8, 14, 22], "Tahmini doğru çıkan öğrenci sayısı", 25, "Öğrenci sayısı")
R = "Görseli inceleyiniz.\n\n"
D = {k: "Görselde " + v + "\n\n" for k, v in {
"V01": "henüz başlamamış bir videonun küçük resmi vardır: büyük oynat simgesinin arkasında rampada duran bir roket, yanında bir astronot ve fırlatma saatini gösteren bir saat görülmektedir.",
"V02": "telefonda bir podcast oynatıcısı açıktır. Kapak resminde bir mikrofonun çevresinde ağaç, kelebek, arı ve çiçek vardır; altta ses dalgası ve oynat düğmesi bulunur.",
"V03": "bir film afişi vardır: kar yağan bir dağ yolunda yüklü bir kağnı, yanında yürüyen başörtülü bir kadın ve bir çocuk silueti; gökyüzünde ay yıldız görülmektedir. Afişin adı yazılmamıştır.",
"V04": "televizyonda bir haber bülteni açılışı vardır: stüdyoda masanın arkasında bir spiker; arkasındaki dev ekranda yağmur bulutu, sel suları ve şemsiye görülmektedir.",
"V05": "üç sahnelik bir video akışı vardır: 1. karede topraktan küçük bir filiz çıkmış, 2. karede filiz fidana dönüşmüştür, 3. kare boştur ve soru işareti taşır.",
"V06": "Yusuf salonda radyo dinlemektedir; radyodan çıkan ses dalgalarının ucunda gök gürültüsü (şimşek), rüzgâr çizgileri ve yağmur damlası simgeleri vardır.",
}.items()}
ILKE = "Dinleyici; başlık, görsel, ses ve ön bilgilerinden yararlanarak dinleyeceği/izleyeceği metnin içeriğine yönelik tahminde bulunur ve tahminini dinlerken sınar."
def q(z, kal, v, metin, kok_, o, veri, c, mantik, **k):
    return Q(z, ["görselli"] + kal, "resim", R + D[v] + metin + kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="tahmin", mantik=mantik, **k, **V(v))
def gr(z, kal, metin, kok_, o, veri, c, mantik, **k):
    return Q(z, ["grafikli"] + kal, "grafik", metin + kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="tahmin", mantik=mantik, **k, **V("G01"))
def t(z, kal, kok_, o, veri, c, mantik, **k):
    return Q(z, ["metin"] + kal, "metin", kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="tahmin", mantik=mantik, **k)
GT = "Grafikte 30 öğrenciden oluşan üç gruba farklı ipuçları verilerek bir belgeselin konusunu tahmin etmeleri istenmiş; tahmini doğru çıkan öğrenci sayıları gösterilmiştir.\n\n"
S = []
S.append(q("K", ["küçük resim"], "V01", "", "<b>Bu videonun konusu ile ilgili en uygun tahmin hangisidir?</b>",
  ["Bir uzay aracının fırlatılışı", "Bir futbol maçının özeti", "Bir yemek tarifi", "Bir ormanın tanıtımı"], "Roket+astronot.", {"B": "İpucu yok.", "C": "İpucu yok.", "D": "İpucu yok."}, "K1 küçük resimden tahmin"))
S.append(q("O", ["ipucu"], "V01", "", "<b>Görseldeki fırlatma saatini gösteren saat, video hakkında hangi tahmini en çok destekler?</b>",
  ["Videoda belli bir saatte başlayacak bir olayın heyecanla beklendiği", "Videonun çok kısa olduğu", "Videonun eski bir kayıt olduğu", "Videonun bir çizgi film olduğu"], "Saat = başlangıç anı.", {"B": "Süreyle ilgisiz.", "C": "İpucu yok.", "D": "İpucu yok."}, "K2 tek ipucu yorumu"))
S.append(q("K", ["kapak"], "V02", "", "<b>Bu podcastte en çok hangi konunun işlenmesi beklenir?</b>",
  ["Doğadaki canlılar ve sesleri", "Şehirdeki trafik sorunu", "Teknolojik aletler", "Spor müsabakaları"], "Ağaç, kelebek, arı.", {"B": "Yok.", "C": "Yok.", "D": "Yok."}, "K3 kapaktan tahmin"))
S.append(q("O", ["başlık önerisi"], "V02", "", "<b>Kapağa göre bu podcast için en uygun ad hangisidir?</b>",
  ["Doğanın Fısıltısı", "Şehrin Gürültüsü", "Teknoloji Saati", "Maç Sonu"], "Doğa teması.", {"B": "Ters.", "C": "İlgisiz.", "D": "İlgisiz."}, "K4 tahminden başlık"))
S.append(q("O", ["tarih bağlamı"], "V03", "", "<b>Afişteki ipuçlarına göre bu filmin konusu ile ilgili en güçlü tahmin hangisidir?</b>",
  ["Kurtuluş Savaşı'nda cepheye kağnılarla taşıma yapan kadınların fedakârlığı", "Bir kayak yarışmasının hikâyesi", "Bir şehirde geçen komedi", "Uzay yolculuğu"], "Kağnı, kar, ay yıldız.", {"B": "Kağnı uyuşmaz.", "C": "Kırsal, ciddi.", "D": "İpucu yok."}, "K5 afişten tahmin"))
S.append(q("Z", ["öncüllü"], "V03", "I. Film zor koşullarda yapılan bir yolculuğu anlatıyor olabilir.\nII. Filmde millî bir konu işleniyor olabilir.\nIII. Film kesinlikle bir belgeseldir.\n\n", "<b>Numaralanmış tahminlerden hangileri afişteki ipuçlarıyla desteklenir?</b>",
  ["I ve II", "Yalnız I", "Yalnız III", "I, II ve III"], "III kesinlik iddia eder.", {"B": "II de.", "C": "Desteklenmez.", "D": "III yok."}, "K6 öncüllü tahmin"))
S.append(q("K", ["haber"], "V04", "", "<b>Bültenin ilk haberi ile ilgili en uygun tahmin hangisidir?</b>",
  ["Şiddetli yağışların yol açtığı sel", "Bir sanat sergisinin açılışı", "Kuraklık nedeniyle kuruyan barajlar", "Bir spor turnuvası"], "Yağmur, sel.", {"B": "Yok.", "C": "Ters.", "D": "Yok."}, "K7 haber tahmini"))
S.append(q("Z", ["haber bandı"], "V04", "", "<b>Ekranın altındaki boş haber bandına aşağıdakilerden hangisi yazılırsa yapılan tahmin en çok desteklenmiş olur?</b>",
  ["Kuvvetli yağış sonrası dereler taştı", "Yeni müze ziyarete açıldı", "Kar yağışı tatil sevinci yaşattı", "Hava bugün güneşli olacak"], "Sel.", {"B": "İlgisiz.", "C": "Kar değil.", "D": "Ters."}, "K8 bant tamamlama"))
S.append(q("K", ["devam"], "V05", "", "<b>3. karede en olası görüntü hangisidir?</b>",
  ["Büyümüş bir ağaç", "Tohum ekilen boş toprak", "Kesilmiş bir kütük", "Bir saksı çiçeği"], "Büyüme sırası.", {"B": "Geri gider.", "C": "Akış dışı.", "D": "Fidan→ağaç."}, "K9 sahne devamı"))
S.append(q("O", ["akış"], "V05", "", "<b>Bu video akışına göre videonun ana konusu ile ilgili en uygun tahmin hangisidir?</b>",
  ["Bir ağacın büyüme süreci", "Ormanların yok oluşu", "Çiçeklerin renkleri", "Toprak türleri"], "Süreç.", {"B": "Ters.", "C": "Yok.", "D": "Yan."}, "K10 akıştan ana konu"))
S.append(q("K", ["ses"], "V06", "", "<b>Yusuf'un dinlediği program ile ilgili en uygun tahmin hangisidir?</b>",
  ["Fırtınalı bir gecede geçen bir radyo tiyatrosu ya da hava durumu uyarısı", "Bir müzik yarışması", "Bir yemek programı", "Bir futbol maçı anlatımı"], "Gök gürültüsü, rüzgâr, yağmur.", {"B": "İpucu yok.", "C": "Yok.", "D": "Yok."}, "K11 ses ipucundan tahmin"))
S.append(q("O", ["karşılaştırma"], "V06", "Yusuf'un kardeşi aynı programın yalnızca adını, \"Gece Yolculuğu\" sözünü duymuştur.\n\n", "<b>Yusuf'un tahmininin kardeşinin tahmininden daha güçlü olmasının nedeni hangisidir?</b>",
  ["Yusuf'un ses efektleri gibi daha çok ipucuna dayanması", "Yusuf'un daha büyük olması", "Kardeşinin programı hiç dinlemek istememesi", "Programın adının yanlış olması"], "Çoklu ipucu.", {"B": "İlgisiz.", "C": "İlgisiz.", "D": "Dayanaksız."}, "K12 ipucu sayısı"))
S.append(gr("K", ["sütun"], GT, "<b>Grafiğe göre tahminleri en çok doğru çıkan grup hangisidir?</b>",
  ["Başlık, görsel ve ön bilgi kullanan grup", "Yalnız başlık kullanan grup", "Başlık ve görsel kullanan grup", "Üç grupta da sayı eşittir"], "22.", {"B": "8.", "C": "14.", "D": "Farklı."}, "K13 grafik en çok"))
S.append(gr("O", ["hesaplama"], GT, "<b>Yalnız başlık kullanan gruba görsel ipucu eklenmesi, doğru tahmin sayısını kaç artırmıştır?</b>",
  ["6", "8", "14", "22"], "14-8.", {"B": "22-14.", "C": "Değer.", "D": "Değer."}, "K14 grafik fark"))
S.append(gr("Z", ["çıkarım"], GT, "<b>Grafikten çıkarılabilecek en doğru sonuç hangisidir?</b>",
  ["Tahmin yaparken kullanılan ipucu çeşidi arttıkça doğru tahmin sayısı artmaktadır.", "Başlık, tahmin için hiçbir ipucu vermez.", "Ön bilgi, tahmini olumsuz etkiler.", "Görsel ipucu, ön bilgiden daha etkilidir."], "8→14→22.", {"B": "8 doğru.", "C": "Ters.", "D": "Ayrı ölçülmedi."}, "K15 grafik genelleme"))
S.append(t("K", ["başlık"], "\"Sınıfta 'Köprüyü Geçen Kaplumbağa' adlı bir hikâye dinlenecektir.\"\n\n<b>Yalnızca bu başlıktan yararlanarak yapılabilecek en uygun tahmin hangisidir?</b>",
  ["Hikâyede bir kaplumbağanın bir köprüden karşıya geçme serüveni anlatılıyordur.", "Hikâye bir köprünün yapılışını anlatıyordur.", "Hikâyede kaplumbağa yoktur.", "Hikâye bir uzay yolculuğudur."], "Başlık.", {"B": "Kahraman eksik.", "C": "Ters.", "D": "İlgisiz."}, "K16 başlıktan tahmin"))
S.append(t("O", ["sınama"], "\"Ece, 'Yaşlı Çınar' adlı programın bir ağacın hikâyesini anlattığını tahmin etmiş; ancak dinlemeye başlayınca programın, mahallede 'Çınar Dede' diye anılan yaşlı bir marangozu anlattığını fark etmiştir.\"\n\n<b>Ece'nin bu durumda yapması gereken en uygun davranış hangisidir?</b>",
  ["Tahminini yeni bilgilere göre düzeltip dinlemeyi sürdürmek", "Tahmini tutmadığı için dinlemeyi bırakmak", "Programın yanlış adlandırıldığını düşünmek", "İlk tahmininde ısrar etmek"], "Tahmini sınama.", {"B": "Kaçınma.", "C": "Dayanaksız.", "D": "Esneklik yok."}, "K17 tahmini sınama"))
S.append(t("Z", ["öncüllü"], "\"Bir belgesel duyurusu: 'Bu akşam, buzulların eridiği kutuplarda yaşam mücadelesi veren beyaz ayıların hikâyesi ekranlarınızda.'\"\n\nI. Belgeselde iklim değişikliğinin etkilerinden söz edilecektir.\nII. Belgeselde kutup ayılarının yaşadığı zorluklar anlatılacaktır.\nIII. Belgeselde çöl hayvanları tanıtılacaktır.\n\n<b>Numaralanmış tahminlerden hangileri duyuruyla desteklenir?</b>",
  ["I ve II", "Yalnız II", "II ve III", "I, II ve III"], "Buzul erimesi, ayılar.", {"B": "I de.", "C": "III yok.", "D": "III yok."}, "K18 duyurudan tahmin"))
S.append(t("O", ["uzun şıklı"], "<b>Aşağıdakilerden hangisinde dinleyici, tahminini en güçlü ipuçlarına dayandırmıştır?</b>",
  ["Afişte gemi, fırtına ve deniz feneri gören Can, filmin denizde zor durumda kalan bir geminin kurtarılışını anlatacağını düşündü.", "Programın kırmızı renkli logosunu gören Ayşe, programın kesinlikle heyecanlı olacağını düşündü.", "Sunucunun gülümsediğini gören Ali, haberlerin hepsinin sevindirici olacağını düşündü.", "Videonun uzun olduğunu gören Defne, videonun sıkıcı olacağını düşündü."], "Çoklu, ilgili ipucu.",
  {"B": "Zayıf ipucu, kesinlik.", "C": "Aşırı genelleme.", "D": "Süre içerik değil."}, "K19 güçlü ipucu"))
S.append(t("K", ["amaç"], "<b>Dinlemeden önce içerik hakkında tahmin yapmanın dinleyiciye en önemli katkısı hangisidir?</b>",
  ["Dikkatini konuya yöneltip dinlediklerini tahminiyle karşılaştırarak daha etkin dinlemesi", "Metni dinlemeye gerek kalmaması", "Dinleme süresinin kısalması", "Konuşmacının tahmine göre konuşması"], "Etkin dinleme.", {"B": "Yanlış.", "C": "Yanlış.", "D": "Yanlış."}, "K20 tahminin işlevi"))
O = []
O.append(M("K", "resim", R + D["V01"].strip(),
  [("a", "Videonun konusu hakkında bir tahmin yazınız.", "Roket fırlatılışı / uzay yolculuğu", 6),
   ("b", "Tahmininizi destekleyen iki ipucu yazınız.", "Roket, astronot, geri sayım", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Yanıt yok.", **W("V01")))
O.append(M("O", "resim", R + D["V03"].strip(),
  [("a", "Film için bir ad öneriniz ve konusunu tahmin ediniz.", "Örn. Cephe Yolunda; Kurtuluş Savaşı'nda kağnılarla taşıma", 6),
   ("b", "Tahmininizi afişten iki ipucuyla destekleyiniz.", "Kağnı, kar, kadın-çocuk, ay yıldız", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Yanıt yok.", **W("V03")))
O.append(M("O", "resim", R + D["V05"].strip(),
  [("a", "3. kareye gelecek görüntüyü tahmin ediniz.", "Büyümüş ağaç", 6),
   ("b", "Tahmininizi nasıl yaptığınızı açıklayınız.", "Karelerdeki büyüme sırasından", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Yanıt yok.", **W("V05")))
O.append(M("Z", "grafik", GT + "Değerler: yalnız başlık 8, başlık + görsel 14, başlık + görsel + ön bilgi 22.",
  [("a", "Gruplar arasındaki değişimi sayılarla açıklayınız.", "8'den 14'e (6), 14'ten 22'ye (8) artış", 5),
   ("b", "Grafiğe göre tahmin yaparken neler yapılmasını önerirsiniz?", "Başlık, görsel ve ön bilgiyi birlikte kullanmak", 6)],
  "a ve b doğru: 11 puan.", "a 5; b 6.", "Grafik okunamamış.", **W("G01")))
O.append(M("Z", "metin", "Sınıfınızda \"Kayıp Pusula\" adlı bir radyo tiyatrosu dinlenecektir. Programın tanıtımında dalga sesleri, martı çığlıkları ve bir geminin düdük sesi duyulmaktadır. Dinlemeden önce programın içeriğine yönelik bir tahmin yazısı yazınız. Yazınızda başlık ve sesler gibi en az üç ipucuna dayanan tahmininizi, tahmin edeceğiniz olası kahramanları ve olayı açıklayınız; dinleme sırasında tahmininizi nasıl sınayacağınızı belirtiniz.",
  [], "Ölçütlerin tamamı: 53 puan.", "Üç ipucunun kullanımı (15); kahraman ve olay tahmini (15); tahminin sınanma planı (13); düzen ve yazım (10).", "Yazı yok.",
  puan=53, beklenen="İpuçlarına dayanan, kahraman ve olayı öngören, sınama planı içeren tahmin yazısı.", cevap_mm=140))
bitir(7, K, MET, H, "T7_D3", "Dinlemede Tahmin", S, O, kok)
