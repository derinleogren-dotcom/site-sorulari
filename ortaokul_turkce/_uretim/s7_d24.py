"""7 · T.D.7.24 · Medya içeriğini değerlendirme · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.D.7.24"; MET = "Medya içeriğini değerlendirebilme"
H = "1. Tema · 5-6. hafta · medya okuryazarlığı"
ETIKETLI = {}
TARIF = {
 "V01": "Kaynaksız, çok paylaşılan uçan ev gönderisi.", "V02": "Üç adımlı doğrulama akışı.", "V03": "Tık tuzağı ve sade bilim videosu.",
 "V04": "Can gece yarısı telefona bakıyor.", "V05": "Haber ve haber kılığında reklam.", "V06": "Özgün ve düzenlenmiş balık fotoğrafı.",
 "G01": "Sütun grafik: öğrencilerin paylaşmadan önce yaptığı kontroller.",
}
kok, SET, V, W = kur(7, K, TARIF, ETIKETLI)
GK = "/mnt/project-files/gorseller/turkce/7/T.D.7.24/"
bar(GK + "T7_D24_G01.png", ["Kaynağa bakar", "Tarihe bakar", "Başka kaynakla karşılaştırır", "Hiçbir şey yapmaz"], [10, 4, 6, 12], "Paylaşmadan önce yapılan kontrol", 14, "Öğrenci sayısı")
R = "Görseli inceleyiniz.\n\n"
D = {k: "Görselde " + v + "\n\n" for k, v in {
"V01": "telefonda bir sosyal medya gönderisi vardır: balonlara bağlı uçan bir ev fotoğrafı; altında kocaman bir kalp ve çok sayıda paylaşma oku; kaynak/hesap alanı boş ve gridir.",
"V02": "üç adımlı bir şema vardır: 1. büyüteçle incelenen bir gönderi; 2. iki farklı kaynak (gazete ve ansiklopedi); 3. yeşil tik ya da kırmızı çarpı ile doğru-yanlış ayrımı; adımlar arasında oklar vardır.",
"V03": "iki video küçük resmi vardır: 1. videoda şaşkın kocaman bir yüz, kırmızı oklar, daireler ve ünlemler; 2. videoda sade bir görüntüde laboratuvarda mikroskopla çalışan bir bilim insanı. İki videonun süresi eşittir.",
"V04": "gece yarısı karanlık bir odada Can sandalyede oturmuş telefona bakmaktadır; telefondan yüzüne mavi ışık vurmaktadır. Duvardaki saat on ikiyi geçmiştir; komodinde bir kum saati ve kapalı bir kitap vardır.",
"V05": "tablette yan yana iki içerik vardır: solda başlığı, sütunlu satırları ve küçük fotoğrafıyla bir gazete haberi; sağda aynı düzene benzeyen ama ortasında parlayan bir ürün kutusu, fiyat etiketi ve köşede yıldız rozeti bulunan bir içerik.",
"V06": "iki kare vardır: 1. karede özgün bir fotoğraf: iskelede çocuğun elinde küçük bir balık; 2. karede aynı fotoğrafın düzenlenmiş hâli: balık çocuktan büyüktür; ikinci karenin köşesinde sihirli değnek simgesi vardır.",
}.items()}
ILKE = "Medya okuryazarı; içeriğin kaynağını, amacını, doğruluğunu ve olası etkilerini sorgular, yanıltıcı, düzenlenmiş ya da reklam amaçlı içerikleri ayırt eder ve medyayı dengeli kullanır."
def q(z, kal, v, metin, kok_, o, veri, c, mantik, **k):
    return Q(z, ["görselli"] + kal, "resim", R + D[v] + metin + kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="medya okuryazarlığı", mantik=mantik, **k, **V(v))
def gr(z, kal, kok_, o, veri, c, mantik, **k):
    return Q(z, ["grafikli"] + kal, "grafik", GT + kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="medya okuryazarlığı", mantik=mantik, **k, **V("G01"))
def t(z, kal, kok_, o, veri, c, mantik, **k):
    return Q(z, ["metin"] + kal, "metin", kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="medya okuryazarlığı", mantik=mantik, **k)
GT = "Grafikte 32 öğrenciye sosyal medyada gördükleri bir içeriği paylaşmadan önce en çok ne yaptıkları sorulmuş, cevaplar gösterilmiştir.\n\n"
S = []
S.append(q("K", ["kaynak"], "V01", "", "<b>Bu gönderiyle ilgili en dikkat çekici sorun hangisidir?</b>",
  ["Kaynağı belli olmadığı hâlde çok sayıda kişi tarafından paylaşılmış olması", "Fotoğrafın renkli olması", "Gönderinin kısa olması", "Evin küçük olması"], "Kaynak boş.",
  {"B": "Önemsiz.", "C": "Önemsiz.", "D": "İlgisiz."}, "K1 kaynaksız yayılma"))
S.append(q("O", ["yanılgı"], "V01", "", "<b>Gönderinin çok beğenilip paylaşılması ile ilgili en doğru yargı hangisidir?</b>",
  ["Bir içeriğin çok paylaşılması, onun doğru olduğunu göstermez.", "Çok paylaşılan içerik her zaman doğrudur.", "Beğeni sayısı bilginin kaynağını gösterir.", "Paylaşma okları içeriğin bilimsel olduğunu kanıtlar."], "Yaygınlık ≠ doğruluk.",
  {"B": "Yanılgı.", "C": "Yanılgı.", "D": "Yanılgı."}, "K2 popülerlik yanılgısı"))
S.append(q("K", ["adım"], "V02", "", "<b>Şemanın 2. adımında yapılan işlem hangisidir?</b>",
  ["Bilgiyi farklı ve güvenilir kaynaklarla karşılaştırma", "Gönderiyi hemen paylaşma", "Gönderiyi beğenme", "Gönderiye yorum yazma"], "İki kaynak.",
  {"B": "Yok.", "C": "Yok.", "D": "Yok."}, "K3 doğrulama adımı"))
S.append(q("Z", ["uygulama"], "V02", "Ece, \"Yarın okullar tatil!\" diyen kaynaksız bir mesaj almıştır.\n\n", "<b>Şemaya göre Ece'nin yapması gereken davranış sırası hangisidir?</b>",
  ["Mesajı incelemek, valiliğin ve okulun resmî duyurularına bakmak, sonra doğru ya da yanlış olduğuna karar vermek", "Mesajı hemen bütün arkadaşlarına göndermek", "Mesaja inanıp ertesi gün okula gitmemek", "Mesajı silip kimseye sormamak"], "Şema adımları.",
  {"B": "Doğrulamasız.", "C": "Doğrulamasız.", "D": "Doğrulama yok."}, "K4 şemayı uygulama"))
S.append(q("O", ["tık tuzağı"], "V03", "", "<b>1. videonun kapağında kullanılan ögelerin amacı hangisidir?</b>",
  ["Merak ve heyecan uyandırarak tıklanma sayısını artırmak", "Bilimsel bilgiyi açıkça sunmak", "Videonun süresini göstermek", "Videonun kaynağını belirtmek"], "Abartılı ögeler.",
  {"B": "2. video.", "C": "Yok.", "D": "Yok."}, "K5 tık tuzağı"))
S.append(q("Z", ["öncüllü"], "V03", "I. 1. videonun içeriği, kapağı kadar heyecanlı olmayabilir.\nII. 2. videonun kapağı içerik hakkında daha gerçekçi bir izlenim vermektedir.\nIII. İki videonun süresi eşit olduğu için içerikleri de aynıdır.\n\n", "<b>Numaralanmış yargılardan hangileri doğrudur?</b>",
  ["I ve II", "Yalnız I", "II ve III", "I, II ve III"], "III yanlış.", {"B": "II de.", "C": "III yanlış.", "D": "III yanlış."}, "K6 öncüllü kapak"))
S.append(q("K", ["ekran süresi"], "V04", "", "<b>Görselde anlatılan sorun hangisidir?</b>",
  ["Medyanın aşırı ve zamansız kullanımının uyku ve okuma alışkanlığını olumsuz etkilemesi", "Telefonun şarjının bitmesi", "Odanın karanlık olması", "Saatin bozuk olması"], "Gece + kitap kapalı.",
  {"B": "Yok.", "C": "Yüzey.", "D": "Yok."}, "K7 aşırı kullanım"))
S.append(q("O", ["sembol"], "V04", "", "<b>Komodindeki kum saati ve kapalı kitap neyi simgelemektedir?</b>",
  ["Ekrana harcanan zamanın başka etkinliklerden çalındığını", "Kitabın çok eski olduğunu", "Kum saatinin kırık olduğunu", "Can'ın kitap okumayı bitirdiğini"], "Sembol.",
  {"B": "Yüzey.", "C": "Yüzey.", "D": "Kapalı."}, "K8 sembol"))
S.append(q("Z", ["gizli reklam"], "V05", "", "<b>Sağdaki içerikle ilgili en doğru değerlendirme hangisidir?</b>",
  ["Haber görünümüne bürünmüş bir reklamdır; amacı satış yapmaktır.", "Tarafsız bir gazete haberidir.", "Bilimsel bir makaledir.", "Soldaki haberle aynı amaçla hazırlanmıştır."], "Ürün + fiyat.",
  {"B": "Ürün var.", "C": "Değil.", "D": "Amaç farklı."}, "K9 gizli reklam"))
S.append(q("O", ["düzenleme"], "V06", "", "<b>İki kare karşılaştırıldığında medya içeriğiyle ilgili hangi sonuca ulaşılabilir?</b>",
  ["Fotoğraflar düzenlenerek gerçekte olmayan bir durum varmış gibi gösterilebilir.", "Fotoğraflar her zaman gerçeği yansıtır.", "Büyük balıklar yalnızca iskelede tutulur.", "Sihirli değnek simgesi fotoğrafın özgün olduğunu gösterir."], "Manipülasyon.",
  {"B": "Ters.", "C": "Saçma.", "D": "Ters."}, "K10 düzenlenmiş fotoğraf"))
S.append(q("K", ["ipucu"], "V06", "", "<b>2. karedeki fotoğrafın gerçek olmadığını gösteren en güçlü ipucu hangisidir?</b>",
  ["Balığın gerçekçi olmayan büyüklükte olması", "Fotoğrafın iskelede çekilmesi", "Çocuğun gülümsemesi", "Fotoğrafın renkli olması"], "Orantı.",
  {"B": "Aynı.", "C": "İpucu değil.", "D": "İpucu değil."}, "K11 düzenleme ipucu"))
S.append(gr("K", ["sütun"], "<b>Grafiğe göre öğrencilerin en çok verdiği cevap hangisidir?</b>",
  ["Hiçbir şey yapmaz", "Kaynağa bakar", "Tarihe bakar", "Başka kaynakla karşılaştırır"], "12.", {"B": "10.", "C": "4.", "D": "6."}, "K12 grafik en çok"))
S.append(gr("O", ["hesaplama"], "<b>Paylaşmadan önce herhangi bir kontrol yapan öğrenci sayısı kaçtır?</b>",
  ["20", "12", "16", "10"], "10+4+6.", {"B": "Yapmayan.", "C": "Yanlış.", "D": "Tek."}, "K13 grafik toplam"))
S.append(gr("Z", ["öneri"], "<b>Grafik sonuçlarına göre okulda yapılacak bir medya okuryazarlığı etkinliğinin en öncelikli hedefi hangisi olmalıdır?</b>",
  ["İçeriği hiç kontrol etmeden paylaşan öğrencilere doğrulama alışkanlığı kazandırmak", "Kaynağa bakan öğrencileri azaltmak", "Öğrencilerin sosyal medyayı tamamen bırakmasını sağlamak", "Tarihe bakmanın gereksiz olduğunu anlatmak"], "En büyük grup.",
  {"B": "Ters.", "C": "Aşırı.", "D": "Ters."}, "K14 grafikten öncelik"))
S.append(t("K", ["amaç"], "\"Bir video kanalında 'Bu kremi kullan, bir haftada sivilcelerinden kurtul! Linke tıkla, hemen sipariş ver!' denmektedir.\"\n\n<b>Bu içeriğin asıl amacı hangisidir?</b>",
  ["Ürün satmak", "Sağlık bilgisi vermek", "Eğlendirmek", "Haber vermek"], "Sipariş.",
  {"B": "Görünüş.", "C": "Yok.", "D": "Yok."}, "K15 içerik amacı"))
S.append(t("O", ["tarih"], "\"Defne, sosyal medyada 'Şehirde büyük kar fırtınası, yollar kapandı!' başlıklı bir haber görmüştür; ancak haber üç yıl önce yayımlanmıştır.\"\n\n<b>Defne'nin bu haberi paylaşmadan önce dikkat etmesi gereken nokta hangisidir?</b>",
  ["Haberin yayımlanma tarihinin güncel olup olmadığı", "Haberin başlığının uzunluğu", "Haberdeki fotoğrafın renkleri", "Haberi kaç kişinin beğendiği"], "Güncellik.",
  {"B": "Önemsiz.", "C": "Önemsiz.", "D": "Yanılgı."}, "K16 güncellik"))
S.append(t("Z", ["öncüllü"], "\"Bir sosyal medya hesabı: 'Uzmanlar açıkladı: Günde on bardak kola içmek zekâyı artırıyor! Bu bilgiyi herkesle paylaşın!'\"\n\nI. İddiayı açıklayan uzmanların kim olduğu belirtilmemiştir.\nII. İçerik, okuyucuyu paylaşmaya yönlendirmektedir.\nIII. İçerik bilimsel bir araştırmaya bağlantı vermektedir.\n\n<b>Numaralanmış yargılardan hangileri doğrudur?</b>",
  ["I ve II", "Yalnız I", "II ve III", "I, II ve III"], "III yok.", {"B": "II de.", "C": "III yok.", "D": "III yok."}, "K17 öncüllü sahte bilgi"))
S.append(t("O", ["uzun şıklı"], "<b>Aşağıdaki öğrencilerden hangisi medya içeriğini değerlendirmede en bilinçli davranmıştır?</b>",
  ["Mehmet, ünlü bir hesabın paylaştığı sağlık bilgisini Sağlık Bakanlığının resmî sitesinden kontrol ettikten sonra paylaşıp paylaşmamaya karar verdi.", "Zeynep, çok beğeni alan bir videodaki bilgileri doğru kabul edip ödevine ekledi.", "Burak, ilginç bir haberi tarihine ve kaynağına bakmadan sınıf grubuna gönderdi.", "Elif, beğendiği bir ürünün reklamındaki her iddiaya inandı ve hemen satın aldı."], "Resmî doğrulama.",
  {"B": "Popülerlik.", "C": "Kontrolsüz.", "D": "Reklama inanma."}, "K18 bilinçli kullanıcı"))
S.append(t("K", ["hedef kitle"], "\"Bir oyuncak reklamı, çizgi film aralarında, parlak renkler ve neşeli şarkılarla yayımlanmaktadır.\"\n\n<b>Bu reklamın hedef kitlesi en çok kimlerdir?</b>",
  ["Çocuklar", "Yaşlılar", "İş insanları", "Öğretmenler"], "Yayın zamanı ve dil.",
  {"B": "Yok.", "C": "Yok.", "D": "Yok."}, "K19 hedef kitle"))
S.append(t("Z", ["etki"], "\"Bir haber kanalı, aynı olayı 'Mahalle sakinleri yeni parkı coşkuyla karşıladı' başlığıyla; başka bir kanal 'Yeni park için ağaçlar kesildi, sakinler tepkili' başlığıyla vermiştir.\"\n\n<b>Bu durumdan çıkarılabilecek en doğru sonuç hangisidir?</b>",
  ["Aynı olay farklı bakış açılarıyla sunulabilir; bu yüzden birden fazla kaynağa bakmak gerekir.", "Kanallardan biri kesinlikle yalan söylemektedir.", "Haber başlıkları olayın tamamını anlatır.", "Park haberi önemsizdir."], "Çerçeveleme.",
  {"B": "Kesinlik.", "C": "Yanlış.", "D": "İlgisiz."}, "K20 çerçeveleme"))
O = []
O.append(M("K", "resim", R + D["V01"].strip(),
  [("a", "Gönderinin güvenilir olmadığını gösteren iki ipucu yazınız.", "Kaynak boş; gerçek dışı görüntü", 6),
   ("b", "Bu gönderiyi gören birine iki öneri yazınız.", "Kaynağını araştır; doğrulamadan paylaşma", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Yanıt yok.", **W("V01")))
O.append(M("O", "resim", R + D["V03"].strip(),
  [("a", "1. videonun kapağında kullanılan iki dikkat çekme tekniğini yazınız.", "Abartılı yüz, kırmızı ok/ünlem", 6),
   ("b", "Bilgi edinmek için hangi videoyu seçeceğinizi gerekçesiyle yazınız.", "2. video; sade, bilimsel, gerçekçi", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Yanıt yok.", **W("V03")))
O.append(M("O", "resim", R + D["V06"].strip(),
  [("a", "İki kare arasındaki farkı ve nedenini açıklayınız.", "2. kare düzenlenmiş; balık büyütülmüş", 6),
   ("b", "Düzenlenmiş fotoğrafları fark etmek için iki yol yazınız.", "Orantıya bakmak, görseli tersine arama yapmak", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Yanıt yok.", **W("V06")))
O.append(M("Z", "grafik", GT + "Değerler: kaynağa bakar 10, tarihe bakar 4, başka kaynakla karşılaştırır 6, hiçbir şey yapmaz 12.",
  [("a", "Kontrol yapan ve yapmayan öğrenci sayılarını karşılaştırınız.", "20 yapıyor, 12 yapmıyor", 5),
   ("b", "\"Hiçbir şey yapmaz\" diyen öğrenciler için bir kontrol listesi öneriniz (en az üç madde).", "Kaynak, tarih, başka kaynak", 6)],
  "a ve b doğru: 11 puan.", "a 5; b 6.", "Grafik okunamamış.", **W("G01")))
O.append(M("Z", "metin", "Okul panosu için \"Paylaşmadan Önce Düşün!\" başlıklı bir rehber metin yazınız. Metninizde sosyal medyada karşılaşılabilecek en az üç yanıltıcı içerik türünü (sahte haber, tık tuzağı, düzenlenmiş fotoğraf, gizli reklam vb.) birer örnekle açıklayınız; bu içerikleri fark etmek için en az dört kontrol adımı öneriniz ve medyayı dengeli kullanma ile ilgili bir tavsiye ekleyiniz.",
  [], "Ölçütlerin tamamı: 53 puan.", "Üç içerik türü ve örnek (18); dört kontrol adımı (16); dengeli kullanım tavsiyesi (8); düzen ve yazım (11).", "Metin yok.",
  puan=53, beklenen="Yanıltıcı içerik türlerini örnekleyen, kontrol adımları ve dengeli kullanım önerisi sunan rehber.", cevap_mm=140))
bitir(7, K, MET, H, "T7_D24", "Medya İçeriğini Değerlendirme", S, O, kok)
