"""7 · T.K.7.21 · Düşünceyi geliştirme yolları · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.K.7.21"; MET = "Konuşmasında düşünceyi geliştirme yollarını kullanabilme"
H = "1. Tema · düşünceyi geliştirme yolları"
ETIKETLI = {}
TARIF = {
 "V01": "Tanımlama: pusula.", "V02": "Örnekleme: çevreci ulaşım.", "V03": "Karşılaştırma: telgraf ve akıllı telefon.",
 "V04": "Tanık gösterme: alıntı.", "V05": "Sayısal veri: pasta grafik.", "V06": "Benzetme: kitap bir penceredir.",
}
kok, SET, V, W = kur(7, K, TARIF, ETIKETLI)
R = "Görseli inceleyiniz.\n\n"
D = {k: "Görselde " + v + "\n\n" for k, v in {
"V01": "konuşmacı Ali, panodaki büyük bir pusula resmini göstermektedir; resmin altında bir eşittir işareti ve tanım için satırlar vardır.",
"V02": "konuşmacı Ece'nin arkasındaki panoda üstte boş bir kutu, altta bu kutuya oklarla bağlı üç resim (bisiklet, tren, otobüs) vardır.",
"V03": "konuşmacı Kerem'in arkasındaki pano dikey bir çizgiyle ikiye bölünmüştür: solda telgraf makinesi, sağda akıllı telefon resmi ve altlarında boş etiketler vardır.",
"V04": "konuşmacı Elif elinde açık bir kitap tutmaktadır; panoda bir bilim insanının resmi, yanında büyük tırnak işaretleri ve altında alıntı satırları vardır.",
"V05": "konuşmacı Yusuf'un panosunda dörtte üçü mavi, dörtte biri turuncu bir pasta grafik ile yanında su damlası ve Dünya resmi vardır; Yusuf, Dünya yüzeyinin yaklaşık dörtte üçünün sularla kaplı olduğunu anlatmaktadır.",
"V06": "konuşmacı Defne'nin panosunda solda açık bir kitap, sağda dışarıda manzara görünen açık bir pencere, aralarında yaklaşık eşittir işareti vardır.",
}.items()}
ILKE = "Düşünceyi geliştirme yolları (tanımlama, örnekleme, karşılaştırma, tanık gösterme, sayısal verilerden yararlanma, benzetme) konuşmacının düşüncesini açıklamasını, desteklemesini ve dinleyiciyi ikna etmesini sağlar."
def q(z, kal, v, metin, kok_, o, veri, c, mantik, **k):
    return Q(z, ["görselli"] + kal, "resim", R + D[v] + metin + kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="düşünceyi geliştirme", mantik=mantik, **k, **V(v))
def gr(z, kal, kok_, o, veri, c, mantik, **k):
    return Q(z, ["grafikli"] + kal, "grafik", R + D["V05"] + kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="düşünceyi geliştirme", mantik=mantik, **k, **V("V05"))
def t(z, kal, kok_, o, veri, c, mantik, **k):
    return Q(z, ["metin"] + kal, "metin", kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="düşünceyi geliştirme", mantik=mantik, **k)
Y = ["Tanımlama", "Örnekleme", "Karşılaştırma", "Tanık gösterme", "Sayısal verilerden yararlanma", "Benzetme"]
S = []
S.append(q("K", ["yol"], "V01", "", "<b>Ali'nin konuşmasında kullandığı düşünceyi geliştirme yolu hangisidir?</b>",
  ["Tanımlama", "Benzetme", "Tanık gösterme", "Sayısal verilerden yararlanma"], "Eşittir + tanım satırı.",
  {"B": "Değil.", "C": "Alıntı yok.", "D": "Sayı yok."}, "K1 tanımlama"))
S.append(q("O", ["cümle"], "V01", "", "<b>Ali'nin panodaki satırlara yazabileceği en uygun cümle hangisidir?</b>",
  ["\"Pusula, iğnesi hep kuzeyi gösteren ve yön bulmaya yarayan bir araçtır.\"", "\"Pusula, cebimdeki küçük bir arkadaş gibidir.\"", "\"Denizcilerin yüzde doksanı pusula kullanır.\"", "\"Pusula, haritaya göre daha küçüktür.\""], "Tanım.",
  {"B": "Benzetme.", "C": "Sayısal.", "D": "Karşılaştırma."}, "K2 tanım cümlesi"))
S.append(q("K", ["yol"], "V02", "", "<b>Ece'nin panosundaki düzen hangi düşünceyi geliştirme yolunu gösterir?</b>",
  ["Örnekleme", "Karşılaştırma", "Tanımlama", "Tanık gösterme"], "Genel düşünce + örnekler.",
  {"B": "İki taraf yok.", "C": "Değil.", "D": "Değil."}, "K3 örnekleme"))
S.append(q("Z", ["genel yargı"], "V02", "", "<b>Panodaki boş kutuya yazılması gereken genel düşünce hangisidir?</b>",
  ["\"Çevreyi daha az kirleten ulaşım yollarını tercih etmeliyiz.\"", "\"Bisiklet sürmek eğlencelidir.\"", "\"Trenler otobüslerden hızlıdır.\"", "\"Otobüs biletleri pahalanmıştır.\""], "Kapsayıcı yargı.",
  {"B": "Tek örnek.", "C": "Karşılaştırma.", "D": "İlgisiz."}, "K4 genel düşünce"))
S.append(q("O", ["yol"], "V03", "", "<b>Kerem'in konuşmasında kullandığı düşünceyi geliştirme yolu hangisidir?</b>",
  ["Karşılaştırma", "Örnekleme", "Benzetme", "Tanımlama"], "İki öge yan yana.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K5 karşılaştırma"))
S.append(q("Z", ["öncüllü"], "V03", "I. \"Telgrafla mesaj göndermek saatler sürerken telefonla saniyeler sürer.\"\nII. \"Telgraf, elektrik sinyalleriyle uzağa mesaj ileten bir araçtır.\"\nIII. \"Telgraf yalnızca yazı iletirken akıllı telefon ses ve görüntü de iletir.\"\n\n", "<b>Numaralanmış cümlelerden hangileri Kerem'in kullandığı yola uygundur?</b>",
  ["I ve III", "Yalnız II", "I ve II", "II ve III"], "II tanım.",
  {"B": "Tanım.", "C": "II tanım.", "D": "II tanım."}, "K6 öncüllü karşılaştırma"))
S.append(q("O", ["yol"], "V04", "", "<b>Elif'in konuşmasında kullandığı düşünceyi geliştirme yolu hangisidir?</b>",
  ["Tanık gösterme", "Sayısal verilerden yararlanma", "Karşılaştırma", "Benzetme"], "Alıntı.",
  {"B": "Sayı yok.", "C": "Değil.", "D": "Değil."}, "K7 tanık gösterme"))
S.append(q("K", ["katkı"], "V04", "", "<b>Elif'in konuşmasında bir bilim insanının sözüne yer vermesinin temel amacı hangisidir?</b>",
  ["Düşüncesini güvenilir bir kaynağa dayandırarak inandırıcılığını artırmak", "Konuşmasını uzatmak", "Kendi düşüncesini gizlemek", "Dinleyicileri güldürmek"], "Güvenilirlik.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K8 tanık amacı"))
S.append(q("O", ["yol"], "V06", "", "<b>Defne'nin panosu hangi düşünceyi geliştirme yolunu göstermektedir?</b>",
  ["Benzetme", "Tanımlama", "Tanık gösterme", "Karşılaştırma"], "Kitap ≈ pencere.",
  {"B": "Değil.", "C": "Değil.", "D": "Ayrım değil benzerlik."}, "K9 benzetme"))
S.append(q("Z", ["anlam"], "V06", "", "<b>Defne'nin \"Kitap bir penceredir.\" benzetmesiyle anlatmak istediği en uygun düşünce hangisidir?</b>",
  ["Kitapların okura yeni dünyaları ve bakış açılarını göstermesi", "Kitapların camdan yapılması", "Kitapların pencere kenarında okunması gerektiği", "Pencerelerin kitaplardan daha yararlı olduğu"], "Mecaz.",
  {"B": "Gerçek anlam.", "C": "Yüzeysel.", "D": "Ters."}, "K10 benzetme anlamı"))
S.append(gr("K", ["pasta"], "<b>Yusuf'un konuşmasında kullandığı düşünceyi geliştirme yolu hangisidir?</b>",
  ["Sayısal verilerden yararlanma", "Tanık gösterme", "Benzetme", "Tanımlama"], "Grafik.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K11 sayısal veri"))
S.append(gr("O", ["hesap"], "<b>Pasta grafiğe göre Dünya yüzeyinin yaklaşık yüzde kaçı karalardan oluşur?</b>",
  ["25", "75", "50", "33"], "Dörtte bir.", {"B": "Su.", "C": "Yanlış.", "D": "Yanlış."}, "K12 pasta okuma"))
S.append(gr("Z", ["cümle"], "<b>Yusuf'un grafiğe dayanarak kurabileceği en uygun cümle hangisidir?</b>",
  ["\"Dünya yüzeyinin yaklaşık dörtte üçü sularla kaplıdır; bu yüzden sularımızı korumak hepimizin görevidir.\"", "\"Su, hayatın kaynağı gibidir.\"", "\"Bir bilim insanı suyun önemli olduğunu söylemiştir.\"", "\"Karalar sulardan daha geniştir.\""], "Sayısal veri + düşünce.",
  {"B": "Benzetme.", "C": "Tanık.", "D": "Yanlış."}, "K13 veriyle cümle"))
S.append(t("K", ["tespit"], "\"Kitap okumak zihni besler. Örneğin günde yirmi dakika okuyan bir öğrenci, yılda yaklaşık on beş kitap bitirebilir.\"\n\n<b>Bu konuşmada kullanılan düşünceyi geliştirme yolları hangileridir?</b>",
  ["Örnekleme ve sayısal verilerden yararlanma", "Tanımlama ve benzetme", "Tanık gösterme ve karşılaştırma", "Benzetme ve tanık gösterme"], "Örneğin + sayı.",
  {"B": "Yok.", "C": "Yok.", "D": "Yok."}, "K14 çoklu yol tespiti"))
S.append(t("O", ["hatalı"], "\"Rüzgâr enerjisini anlatan Burak, 'Rüzgâr enerjisi çok iyidir, çünkü iyidir.' dedi ve konuşmasını bitirdi.\"\n\n<b>Burak'ın konuşmasındaki temel eksiklik hangisidir?</b>",
  ["Düşüncesini hiçbir geliştirme yoluyla desteklememesi", "Konuyu çok uzun anlatması", "Çok sayıda örnek vermesi", "Konuyla ilgisiz bir alıntı yapması"], "Desteksiz.",
  {"B": "Kısa.", "C": "Örnek yok.", "D": "Alıntı yok."}, "K15 desteksiz düşünce"))
S.append(t("Z", ["öncüllü"], "\"Selin bir konuşmasında şu cümleleri kullanmıştır: (I) 'Atatürk, Hayatta en hakiki mürşit ilimdir.' demiştir. (II) 'Bilim, karanlıkta yanan bir fener gibidir.' (III) 'Ülkemizde her yıl yaklaşık 50 bin yeni bilimsel makale yayımlanmaktadır.'\"\n\n<b>Numaralanmış cümlelerde kullanılan düşünceyi geliştirme yolları sırasıyla hangisidir?</b>",
  ["Tanık gösterme – benzetme – sayısal verilerden yararlanma", "Tanımlama – benzetme – örnekleme", "Tanık gösterme – karşılaştırma – tanımlama", "Benzetme – tanık gösterme – örnekleme"], "Sıralama.",
  {"B": "I tanık.", "C": "II benzetme.", "D": "Ters."}, "K16 öncüllü yol eşleme"))
S.append(t("O", ["seçim"], "\"Ahmet, sınıf arkadaşlarını 'Düzenli uyku başarıyı artırır.' düşüncesine en güçlü biçimde ikna etmek istiyor.\"\n\n<b>Ahmet'in bu amaçla kuracağı en etkili cümle hangisidir?</b>",
  ["\"Bir araştırmaya göre düzenli uyuyan öğrencilerin sınav başarısı ötekilere göre belirgin biçimde yüksektir.\"", "\"Bence uyku önemlidir.\"", "\"Uyku tatlı bir rüyadır.\"", "\"Ben de dün erken yattım.\""], "Kanıt.",
  {"B": "Görüş.", "C": "Zayıf.", "D": "Kişisel."}, "K17 en ikna edici yol"))
S.append(t("K", ["tanım"], "<b>Aşağıdaki cümlelerin hangisinde karşılaştırma yoluna başvurulmuştur?</b>",
  ["\"Köy hayatı sakin ve yavaşken şehir hayatı kalabalık ve hızlıdır.\"", "\"Köy, kırsal alandaki küçük yerleşim yeridir.\"", "\"Köyde örneğin herkes birbirini tanır.\"", "\"Köy, doğanın kucağıdır.\""], "İki öge.",
  {"B": "Tanım.", "C": "Örnek.", "D": "Benzetme."}, "K18 karşılaştırma cümlesi"))
S.append(t("Z", ["uzun şıklı"], "<b>Aşağıdaki konuşmacılardan hangisi düşüncesini en çok yönlü biçimde geliştirmiştir?</b>",
  ["Ezgi önce \"geri dönüşüm\"ü tanımladı, ardından bir yılda toplanan atık miktarını verdi ve bir çevre bilimcinin sözünü aktararak düşüncesini destekledi.", "Tolga, \"Geri dönüşüm önemlidir.\" cümlesini konuşması boyunca üç kez tekrar etti.", "Ceren, geri dönüşümle ilgili yalnızca kendi duygularını anlattı.", "Kaan, geri dönüşüm konusuna başlayıp sonra futbol maçını anlattı."], "Üç yol.",
  {"B": "Tekrar.", "C": "Duygu.", "D": "Konu dışı."}, "K19 çok yönlü geliştirme"))
S.append(t("O", ["dönüşüm"], "\"Okulda geçirdiğimiz zaman çok değerlidir.\"\n\n<b>Bu cümle örnekleme yoluyla geliştirilmek istenirse hangi cümle eklenmelidir?</b>",
  ["\"Örneğin teneffüslerde arkadaşlık kurar, derslerde yeni beceriler kazanırız.\"", "\"Okul, bilgi bahçesi gibidir.\"", "\"Öğrenciler yılda yaklaşık 180 gün okula gider.\"", "\"Okul, eğitim öğretimin yapıldığı kurumdur.\""], "Örnek.",
  {"B": "Benzetme.", "C": "Sayısal.", "D": "Tanım."}, "K20 örnekleme ekleme"))
O = []
O.append(M("K", "resim", R + D["V01"].strip(),
  [("a", "Ali'nin kullandığı yolu yazınız.", "Tanımlama", 4),
   ("b", "Pusula için bir tanım cümlesi kurunuz.", "Yön bulmaya yarayan, iğnesi kuzeyi gösteren araç", 8)],
  "a ve b doğru: 12 puan.", "a 4; b 8.", "Yanıt yok.", **W("V01")))
O.append(M("O", "resim", R + D["V03"].strip(),
  [("a", "Kerem'in kullandığı yolu yazınız.", "Karşılaştırma", 4),
   ("b", "Telgraf ve akıllı telefonu karşılaştıran bir cümle kurunuz.", "Uygun karşılaştırma", 8)],
  "a ve b doğru: 12 puan.", "a 4; b 8.", "Yanıt yok.", **W("V03")))
O.append(M("O", "resim", R + D["V06"].strip(),
  [("a", "Defne'nin kullandığı yolu yazınız.", "Benzetme", 4),
   ("b", "Benzetmenin anlamını açıklayınız.", "Kitap yeni dünyalar gösterir", 8)],
  "a ve b doğru: 12 puan.", "a 4; b 8.", "Yanıt yok.", **W("V06")))
O.append(M("Z", "grafik", R + D["V05"].strip(),
  [("a", "Grafikteki mavi ve turuncu dilimlerin yaklaşık yüzdelerini yazınız.", "%75 su; %25 kara", 5),
   ("b", "Bu veriyi kullanarak suyu korumaya çağıran bir cümle kurunuz.", "Veri + çağrı", 6)],
  "a ve b doğru: 11 puan.", "a 5; b 6.", "Grafik okunamamış.", **W("V05")))
O.append(M("Z", "metin", "Sınıfta \"Spor yapmanın önemi\" konulu kısa bir konuşma yapacaksınız. Konuşmanızın metnini yazınız. Metninizde ana düşüncenizi belirtiniz ve bu düşünceyi en az dört farklı düşünceyi geliştirme yolu (tanımlama, örnekleme, karşılaştırma, tanık gösterme, sayısal veri, benzetme) kullanarak destekleyiniz; kullandığınız yolların adlarını cümlelerin sonunda ayraç içinde belirtiniz.",
  [], "Ölçütlerin tamamı: 53 puan.", "Ana düşünce (8); dört yol doğru kullanılmış (28); yolların doğru adlandırılması (10); yazım (7).", "Metin yok.",
  puan=53, beklenen="Ana düşünceyi en az dört geliştirme yoluyla destekleyen konuşma metni.", cevap_mm=140))
bitir(7, K, MET, H, "T7_K21", "Düşünceyi geliştirme yolları", S, O, kok)
