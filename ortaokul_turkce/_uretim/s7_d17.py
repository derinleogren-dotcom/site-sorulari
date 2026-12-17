"""7 · T.D.7.17 · Düşünceyi geliştirme yolları · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.D.7.17"; MET = "Bilgilendirici metinde düşünceyi geliştirme yollarını belirlemeye yönelik çözümleme yapabilme"
H = "1. Tema · 3-4. hafta · düşünceyi geliştirme yolları"
ETIKETLI = {}
TARIF = {
 "V01": "Sayısal veri: sütun ve pasta grafik.", "V02": "Tanık gösterme: bilim insanı ve alıntı.", "V03": "Benzetme: kalp ve tulumba.",
 "V04": "Örnekleme: meyve sepeti, elma, armut, muz; ekmek değil.", "V05": "Karşılaştırma: güneş paneli ve fabrika terazisi.",
 "V06": "Çizgi grafik: beş yılda ödünç alınan kitap sayısı.",
}
kok, SET, V, W = kur(7, K, TARIF, ETIKETLI)
R = "Görseli inceleyiniz.\n\n"
D = {k: "Görselde " + v + "\n\n" for k, v in {
"V01": "bir öğretmen sunum yapmaktadır; perdede üç sütunlu bir grafik (en yüksek sütunun üstünde yıldız) ve bir pasta grafik vardır.",
"V02": "bir video ekranında solda laboratuvarda mikroskobun yanında bir bilim insanı, sağda büyük tırnak işaretleriyle bir alıntı kutusu vardır.",
"V03": "sunum perdesinde solda insan kalbinin kesiti, sağda borulara bağlı kollu bir el pompası (tulumba) vardır; ikisinin arasında yaklaşık eşittir işareti bulunur.",
"V04": "sunum perdesinin üstünde bir meyve sepeti vardır; sepetten aşağı inen üç okun ucunda elma, armut ve muz bulunur; sağda tek başına duran bir ekmeğin üstünde çarpı vardır.",
"V05": "sunum perdesinde dengede duran bir terazi vardır: sol kefede güneş paneli, sağ kefede dumanı tüten bir fabrika; iki yanda tik ve çarpı listeleri bulunur.",
"V06": "bir okulda beş yılda kütüphaneden ödünç alınan kitap sayısını gösteren çizgi grafik vardır. Mavi çizgi 5. sınıfları (120, 150, 190, 240, 300), turuncu çizgi 7. sınıfları (200, 170, 210, 180, 230) göstermektedir; yatay eksen 1-5. yıllardır.",
}.items()}
ILKE = "Bilgilendirici metinlerde düşünce; tanımlama, örnekleme, karşılaştırma, benzetme, tanık gösterme ve sayısal verilerden yararlanma yollarıyla geliştirilir."
def q(z, kal, v, metin, kok_, o, veri, c, mantik, **k):
    return Q(z, ["görselli"] + kal, "resim", R + D[v] + metin + kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="düşünceyi geliştirme", mantik=mantik, **k, **V(v))
def gr(z, kal, metin, kok_, o, veri, c, mantik, **k):
    return Q(z, ["grafikli"] + kal, "grafik", R + D["V06"] + metin + kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="düşünceyi geliştirme", mantik=mantik, **k, **V("V06"))
def t(z, kal, kok_, o, veri, c, mantik, **k):
    return Q(z, ["metin"] + kal, "metin", kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="düşünceyi geliştirme", mantik=mantik, **k)
YOL = ["Sayısal verilerden yararlanma", "Tanık gösterme", "Benzetme", "Örnekleme", "Karşılaştırma", "Tanımlama"]
S = []
S.append(q("K", ["yol adı"], "V01", "", "<b>Öğretmenin perdeyi kullanarak düşüncesini geliştirmede başvurduğu yol hangisidir?</b>",
  ["Sayısal verilerden yararlanma", "Benzetme", "Tanık gösterme", "Tanımlama"], "Grafikler.", {"B": "Yok.", "C": "Alıntı yok.", "D": "Tanım yok."}, "K1 sayısal veri"))
S.append(q("O", ["işlev"], "V01", "", "<b>Bu yolun dinleyici üzerindeki en önemli etkisi hangisidir?</b>",
  ["Düşünceyi somut ve ölçülebilir kanıtlarla daha inandırıcı kılması", "Konuşmayı daha eğlenceli yapması", "Konuşmacının duygularını yansıtması", "Dinleyicinin hayal gücünü harekete geçirmesi"], "Kanıt.",
  {"B": "Asıl işlev değil.", "C": "Nesnel.", "D": "Benzetme işlevi."}, "K2 sayısal veri işlevi"))
S.append(q("K", ["tanık"], "V02", "", "<b>Videoda düşünceyi geliştirmek için kullanılan yol hangisidir?</b>",
  ["Tanık gösterme (alıntı yapma)", "Karşılaştırma", "Örnekleme", "Sayısal verilerden yararlanma"], "Bilim insanı + tırnak.", {"B": "Yok.", "C": "Yok.", "D": "Sayı yok."}, "K3 tanık gösterme"))
S.append(q("Z", ["öncüllü"], "V02", "I. Alıntı, konuyla ilgili bir uzmandan yapılmaktadır.\nII. Alıntı, düşüncenin güvenilirliğini artırır.\nIII. Alıntı yapılan kişinin kim olduğu önemsizdir.\n\n", "<b>Numaralanmış yargılardan hangileri doğrudur?</b>",
  ["I ve II", "Yalnız I", "II ve III", "I, II ve III"], "III yanlış.", {"B": "II de.", "C": "III yanlış.", "D": "III yanlış."}, "K4 öncüllü tanık"))
S.append(q("K", ["benzetme"], "V03", "", "<b>Konuşmacının kalbi tulumbaya benzetmesinin amacı hangisidir?</b>",
  ["Kalbin kanı pompalama işlevini bilinen bir araçla somutlaştırarak anlaşılır kılmak", "Kalbin şeklini anlatmak", "Tulumbanın nasıl yapıldığını açıklamak", "Kalbin ağırlığını vermek"], "İşlev benzerliği.",
  {"B": "Şekil benzemez.", "C": "Konu kalp.", "D": "Yok."}, "K5 benzetme amacı"))
S.append(q("O", ["benzetme ifade"], "V03", "", "<b>Bu görselle yapılan sunumda aşağıdaki cümlelerden hangisinin kullanılması beklenir?</b>",
  ["\"Kalp, tıpkı bir tulumba gibi kanı damarlara pompalar.\"", "\"Kalp, dakikada ortalama 70 kez atar.\"", "\"Bir doktorun dediği gibi kalp sağlığı önemlidir.\"", "\"Kalp, göğüs boşluğunda bulunan kaslı bir organdır.\""], "\"gibi\".",
  {"B": "Sayısal.", "C": "Tanık.", "D": "Tanım."}, "K6 benzetme cümlesi"))
S.append(q("K", ["örnekleme"], "V04", "", "<b>Sunumdaki elma, armut ve muz düşünceyi geliştirmede hangi yolu gösterir?</b>",
  ["Örnekleme", "Benzetme", "Tanık gösterme", "Karşılaştırma"], "Meyve örnekleri.", {"B": "Benzerlik yok.", "C": "Alıntı yok.", "D": "Kıyas yok."}, "K7 örnekleme"))
S.append(q("Z", ["sınır"], "V04", "", "<b>Ekmeğin üstüne çarpı konmasıyla konuşmacının vurguladığı nokta hangisidir?</b>",
  ["Örneğin anlatılan kavrama uygun olması gerektiği", "Ekmeğin sağlıksız olduğu", "Ekmeğin meyveden pahalı olduğu", "Ekmeğin sepete sığmadığı"], "Meyve değil.",
  {"B": "Yorum.", "C": "Yok.", "D": "Yüzey."}, "K8 uygun örnek"))
S.append(q("O", ["karşılaştırma"], "V05", "", "<b>Terazi görseliyle desteklenen sunumda düşünce hangi yolla geliştirilmektedir?</b>",
  ["İki enerji kaynağının olumlu ve olumsuz yönlerini karşılaştırma", "Güneş panelini tanımlama", "Fabrika sayılarını verme", "Bir uzmandan alıntı yapma"], "Terazi + liste.",
  {"B": "Tek kaynak.", "C": "Sayı yok.", "D": "Yok."}, "K9 karşılaştırma"))
S.append(gr("K", ["çizgi"], "", "<b>Grafiğe göre ödünç alınan kitap sayısı düzenli olarak artan grup hangisidir?</b>",
  ["5. sınıflar", "7. sınıflar", "İki grup da", "Hiçbiri"], "Mavi.", {"B": "Dalgalı.", "C": "7 dalgalı.", "D": "5 artıyor."}, "K10 çizgi eğilim"))
S.append(gr("O", ["hesaplama"], "", "<b>5. sınıfların ödünç aldığı kitap sayısı birinci yıldan beşinci yıla kaç artmıştır?</b>",
  ["180", "300", "120", "30"], "300-120.", {"B": "Son değer.", "C": "İlk değer.", "D": "7. sınıf farkı."}, "K11 çizgi artış"))
S.append(gr("Z", ["kesişme"], "", "<b>5. sınıfların 7. sınıfları ödünç alınan kitap sayısında ilk kez geçtiği yıl hangisidir?</b>",
  ["4. yıl", "2. yıl", "3. yıl", "5. yıl"], "240>180; 3. yılda 190<210.", {"B": "150<170.", "C": "190<210.", "D": "İlk değil."}, "K12 çizgi kesişme"))
S.append(gr("O", ["yol"], "Bir öğrenci sunumunda \"Okulumuzda okuma alışkanlığı küçük sınıflarda hızla yayılıyor.\" düşüncesini bu grafikle desteklemiştir.\n\n", "<b>Öğrencinin kullandığı düşünceyi geliştirme yolu ve bu yolun katkısı hangisidir?</b>",
  ["Sayısal verilerden yararlanma; düşüncesini somut verilerle kanıtlama", "Benzetme; konuyu somutlaştırma", "Tanık gösterme; bir uzmanın görüşünü aktarma", "Tanımlama; okuma alışkanlığını tanımlama"], "Grafik.",
  {"B": "Yok.", "C": "Yok.", "D": "Yok."}, "K13 grafiği yol olarak kullanma"))
S.append(t("K", ["tanımlama"], "\"Dinlenen metin: 'Fotosentez, yeşil bitkilerin güneş ışığını kullanarak karbondioksit ve sudan besin ürettiği süreçtir.'\"\n\n<b>Bu cümlede düşünceyi geliştirmede kullanılan yol hangisidir?</b>",
  ["Tanımlama", "Örnekleme", "Benzetme", "Tanık gösterme"], "\"…süreçtir\".", {"B": "Örnek yok.", "C": "Benzetme yok.", "D": "Alıntı yok."}, "K14 tanımlama"))
S.append(t("O", ["eşleştirme"], "I. \"Atatürk'ün dediği gibi 'Hayatta en hakiki mürşit ilimdir.'\"\nII. \"Beyin, binlerce kitabın sığdığı bir kütüphane gibidir.\"\nIII. \"Türkiye'de her yıl yaklaşık 20 bin ton kitap kâğıdı geri dönüştürülüyor.\"\n\n<b>Numaralanmış cümlelerde kullanılan düşünceyi geliştirme yolları sırasıyla hangisidir?</b>",
  ["Tanık gösterme – Benzetme – Sayısal veri", "Benzetme – Tanık gösterme – Örnekleme", "Tanık gösterme – Tanımlama – Sayısal veri", "Örnekleme – Benzetme – Karşılaştırma"], "Sinyaller.",
  {"B": "I-II ters.", "C": "II benzetme.", "D": "I tanık."}, "K15 yol eşleme"))
S.append(t("Z", ["öncüllü"], "\"Dinlenen metin: (I) Kurşun kalem ile tükenmez kalem farklı amaçlara hizmet eder. (II) Kurşun kalemin yazısı silinebilir; tükenmez kaleminki ise kalıcıdır. (III) Örneğin matematik problemlerinde kurşun kalem tercih edilir.\"\n\n<b>Numaralanmış cümlelerle ilgili hangisi doğrudur?</b>",
  ["II. cümlede karşılaştırmaya, III. cümlede örneklemeye başvurulmuştur.", "I. cümlede tanık göstermeye başvurulmuştur.", "II. cümlede benzetmeye başvurulmuştur.", "III. cümlede sayısal veriye başvurulmuştur."], "Sinyaller.",
  {"B": "Alıntı yok.", "C": "Kıyas.", "D": "Sayı yok."}, "K16 cümle bazında yol"))
S.append(t("O", ["uzun şıklı"], "\"Bir konuşmacı 'Düzenli spor yapmak sağlığı korur.' düşüncesini desteklemek istemektedir.\"\n\n<b>Konuşmacının düşüncesini tanık göstererek desteklediği cümle hangisidir?</b>",
  ["\"Dünya Sağlık Örgütü, çocukların günde en az bir saat hareket etmesini öneriyor.\"", "\"Spor yapan biri, düzenli bakılan bir makine gibi uzun süre sorunsuz çalışır.\"", "\"Örneğin yüzme, bisiklet ve koşu kalp sağlığına iyi gelen sporlardır.\"", "\"Spor yapanların yüzde yetmişi daha az hastalandığını belirtiyor.\""], "Kurum görüşü.",
  {"B": "Benzetme.", "C": "Örnekleme.", "D": "Sayısal veri."}, "K17 tanık seçme"))
S.append(t("K", ["amaç"], "\"Dinlenen metin: 'Dünya'nın yüzde yetmiş biri sularla kaplıdır; ancak bu suyun yalnızca yüzde üçü tatlı sudur.'\"\n\n<b>Konuşmacının bu cümlede sayısal veri kullanma amacı hangisidir?</b>",
  ["Tatlı suyun ne kadar sınırlı olduğunu kanıtlarla göstermek", "Okyanusların adlarını saymak", "Suyun nasıl oluştuğunu açıklamak", "Su ile toprağı benzetmek"], "Kanıt.",
  {"B": "Yok.", "C": "Yok.", "D": "Yok."}, "K18 sayısal veri amacı"))
S.append(t("Z", ["yol seçimi"], "\"Bir öğrenci, sınıfa 'Atom çekirdeği ve elektronlar' konusunu anlatacaktır; arkadaşlarının bu soyut konuyu zihinlerinde canlandırmakta zorlanacağını düşünmektedir.\"\n\n<b>Öğrencinin başvurması gereken en uygun düşünceyi geliştirme yolu hangisidir?</b>",
  ["Benzetme; atomu güneş ve çevresinde dönen gezegenlere benzetmek", "Sayısal veri; atomun ağırlığını vermek", "Tanık gösterme; bir fizikçinin sözünü aktarmak", "Tanımlama; atomun sözlük anlamını okumak"], "Soyutu somutlaştırma.",
  {"B": "Somutlaştırmaz.", "C": "Somutlaştırmaz.", "D": "Somutlaştırmaz."}, "K19 amaca uygun yol"))
S.append(t("O", ["değerlendirme"], "\"Bir konuşmacı 'Okul kantinlerinde sağlıksız yiyecek satılmamalıdır.' demiş ve bunu desteklemek için yalnızca 'Bence bu çok önemli bir konu.' cümlesini kullanmıştır.\"\n\n<b>Konuşmacının konuşmasıyla ilgili en doğru değerlendirme hangisidir?</b>",
  ["Düşüncesini herhangi bir geliştirme yoluyla desteklemediği için inandırıcılığı zayıftır.", "Tanık göstererek düşüncesini güçlendirmiştir.", "Sayısal veriyle konuşmasını desteklemiştir.", "Konuşmasında örnekleme yapmıştır."], "Kanıt yok.",
  {"B": "Yok.", "C": "Yok.", "D": "Yok."}, "K20 desteksiz düşünce"))
O = []
O.append(M("K", "resim", R + D["V03"].strip(),
  [("a", "Görselde kullanılan düşünceyi geliştirme yolunu yazınız.", "Benzetme", 6),
   ("b", "Kalp ile tulumba arasındaki benzerliği bir cümleyle açıklayınız.", "İkisi de sıvıyı borulara pompalar", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Yanıt yok.", **W("V03")))
O.append(M("O", "resim", R + D["V04"].strip(),
  [("a", "Görselde kullanılan yolu ve ekmeğin neden çarpılandığını yazınız.", "Örnekleme; ekmek meyve değil", 6),
   ("b", "\"Sebzeler\" kavramı için üç uygun ve bir uygun olmayan örnek yazınız.", "Havuç, ıspanak, biber; elma değil", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Yanıt yok.", **W("V04")))
O.append(M("O", "resim", R + D["V05"].strip(),
  [("a", "Görselde kullanılan yolu adlandırınız.", "Karşılaştırma", 6),
   ("b", "Güneş paneli ve fabrika için birer olumlu, birer olumsuz yön yazınız.", "Panel: temiz / pahalı; fabrika: çok üretim / kirlilik", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Yanıt yok.", **W("V05")))
O.append(M("Z", "grafik", R + D["V06"].strip(),
  [("a", "İki grubun beş yıldaki değişimini karşılaştırınız.", "5. sınıflar düzenli artmış (180); 7. sınıflar dalgalı (+30)", 5),
   ("b", "Bu grafiği kullanarak bir düşünceyi destekleyen iki cümle yazınız.", "Örn. Küçük sınıflarda okuma alışkanlığı artıyor; çünkü…", 6)],
  "a ve b doğru: 11 puan.", "a 5; b 6.", "Grafik okunamamış.", **W("V06")))
O.append(M("Z", "metin", "\"Ekran süresi sınırlandırılmalıdır\" düşüncesini savunan kısa bir bilgilendirici konuşma metni yazınız. Metninizde düşüncenizi en az dört farklı düşünceyi geliştirme yoluyla (tanımlama, örnekleme, karşılaştırma, benzetme, tanık gösterme, sayısal veri) destekleyiniz ve kullandığınız her yolun adını ilgili cümlenin sonuna ayraç içinde yazınız.",
  [], "Ölçütlerin tamamı: 53 puan.", "Dört yolun doğru kullanımı (her biri 9) 36; yolların doğru adlandırılması (8); bütünlük ve yazım (9).", "Metin yok.",
  puan=53, beklenen="Dört farklı geliştirme yolunu doğru kullanan ve adlandıran konuşma metni.", cevap_mm=140))
bitir(7, K, MET, H, "T7_D17", "Düşünceyi Geliştirme Yolları", S, O, kok)
