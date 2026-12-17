"""8 · T.8.4.1 · Şiir yazma."""
import sys; sys.path.insert(0, "/home/user/repo/ortaokul_turkce/_uretim")
from ortak8s import *
K = "T.8.4.1"; MET = "Şiir yazar."; H = "Yazma · şiir yazma"
TARIF = plan(K); kok, SET, V, W = kur(8, K, TARIF, {}); D = betim(K)
ILKE = "Şiir; duygu, düşünce ve imgelerin dize ve kıtalar hâlinde, ahenkli bir dille anlatıldığı türdür. Şiir yazarken tema seçilir, imgeler (somut duyusal görüntüler) ve söz sanatları (benzetme, kişileştirme, abartma) kullanılır; uyak (dize sonu ses benzerliği; aaba, abab, aabb) ve hece ölçüsü ahenk sağlar. Taslak yazılır, okunur ve düzeltilir."
q, t = yapici(K, ILKE, "şiir yazma", D, V)
om = lambda z, v, g, tam, kis, tur="resim": M(z, tur, R + D[v].strip(), g, tam, kis, "Yanıt yok.", **W(v))
S = []
S.append(q("K", ["uyak"], "V01", "\"Bahçemizde açtı güller (a) / Bahar geldi, gitti kış (b) / Dallarda öter bülbüller (a) / Toprağa düştü bir yağış (b)\"", "<b>Görseldeki işaretlerle de gösterilen bu dörtlüğün uyak düzeni hangisidir?</b>",
  ["abab", "aaaa", "aabb", "abba"], "Çapraz.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K1 uyak düzeni"))
S.append(q("O", ["ilham"], "V02", "", "<b>Görseldeki Elif'in yazacağı şiirde en uygun tema ve imge hangisi olur?</b>",
  ["Sonbahar hüznü; dalından kopup savrulan sarı yapraklar", "Yaz tatili; deniz ve kumsal", "Kış eğlencesi; kardan adam", "Bahar sevinci; açan çiçekler"], "Sonbahar.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K2 tema-imge"))
S.append(q("Z", ["imge"], "V03", "\"Gökyüzünün kara örtüsünde / Gümüş bir kayık yüzüyor sessizce\"", "<b>Bu dizelerdeki imge, görseldeki panellerden hangisine aittir?</b>",
  ["Gece gökyüzünde hilal ve yıldızlar", "Deniz ve kumsal", "Karlı dağ", "Yağmur bulutu"], "Gümüş kayık = hilal.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K3 imge eşleme"))
S.append(q("K", ["sütun"], "V04", "", "<b>Grafiğe göre aşağıdakilerden hangisi <u>söylenemez</u>?</b>",
  ["Yarışmaya gönderilen şiirlerin yarısından fazlası vatan temalıdır.", "En az işlenen tema öğretmendir.", "Doğa temalı şiirler anne temalılardan fazladır.", "Yarışmaya toplam 60 şiir gönderilmiştir."], "18/60.",
  {"B": "6.", "C": "15>12.", "D": "60."}, "K4 grafik olumsuz", tur="grafikli"))
S.append(q("O", ["uyak kartları"], "V05", "\"Okul yolu uzun, ince (a) / Koşar adım sevince (a) / Bir gülüş yeter her gün (b) / Öğretmenim, düşünce (a)\"", "<b>Bu dörtlüğün uyak düzeni görseldeki kartlardan hangisine uyar?</b>",
  ["1. kart (aaba)", "2. kart (abab)", "3. kart (aabb)", "Hiçbirine"], "aaba.",
  {"B": "Değil.", "C": "Değil.", "D": "Uyar."}, "K5 uyak kartı"))
S.append(q("Z", ["hece"], "V06", "", "<b>Görseldeki hece kutularına göre şiirde kullanılan ölçü ve durak hangisidir?</b>",
  ["11'li hece ölçüsü, 6+5 duraklı", "7'li hece ölçüsü, 4+3 duraklı", "8'li hece ölçüsü, 4+4 duraklı", "14'lü hece ölçüsü, 7+7 duraklı"], "11; 6+5.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K6 hece ölçüsü"))
S.append(q("K", ["dinleti"], "V07", "", "<b>Ali'nin şiirini arkadaşlarına okumadan önce yapması gereken en uygun hazırlık hangisidir?</b>",
  ["Şiirini birkaç kez sesli okuyup vurgu, tonlama ve duraklara dikkat ederek çalışmak", "Şiirini hiç okumadan sahneye çıkmak", "Şiirin yarısını atlamak", "Şiiri hızlıca ve tek nefeste okumak"], "Hazırlık.",
  {"B": "Hata.", "C": "Hata.", "D": "Hata."}, "K7 şiir okuma hazırlığı"))
S.append(q("O", ["pasta"], "V08", "", "<b>Grafiğe göre öğrenci şiirleriyle ilgili hangisi doğrudur?</b>",
  ["En çok benzetme kullanılmış; benzetme ve kişileştirme toplamı söz sanatlarının %70'ini oluşturmuştur.", "Abartma en çok kullanılan sanattır.", "Kişileştirme, benzetmeden fazladır.", "Söz sanatları eşit dağılmıştır."], "40+30.",
  {"B": "%20.", "C": "Ters.", "D": "Değil."}, "K8 pasta", tur="grafikli"))
S.append(q("Z", ["kişileştirme"], "V09", "", "<b>Görseli anlatan aşağıdaki dizelerden hangisinde kişileştirme vardır?</b>",
  ["Güneş gülümsedi ağaca / Ağaç kollarını açtı serçeye", "Güneş sarıdır, ağaç yeşil", "Serçe bir daldadır", "Ağacın boyu beş metre"], "İnsan davranışı.",
  {"B": "Yok.", "C": "Yok.", "D": "Yok."}, "K9 kişileştirme dizesi"))
S.append(q("K", ["benzetme"], "V10", "", "<b>İki paneli birleştiren bir dize yazılırsa hangisi uygun bir benzetme olur?</b>",
  ["Kar, pamuk gibi örttü bahçemizi", "Kar soğuktur, pamuk yumuşak", "Bahçede pamuk yetişir", "Kar yağınca okullar tatil olur"], "Gibi.",
  {"B": "Yok.", "C": "Yok.", "D": "Yok."}, "K10 benzetme dizesi"))
S.append(q("O", ["taslak"], "V11", "", "<b>Görseldeki taslak, şiir yazma sürecinin hangi aşamasını gösterir?</b>",
  ["Dizelerin gözden geçirilip düzeltildiği aşamayı", "Konunun ilk kez seçildiği aşamayı", "Şiirin yayımlandığı aşamayı", "Şiirin sesli okunduğu aşamayı"], "Düzeltme.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K11 taslak düzeltme"))
S.append(q("Z", ["çizgi"], "V12", "\"Şiir kulübünde Ekim'den Aralık'a kadar her ay yazılan şiir sayısı 6 artmış, Ocak'ta ise bu artış daha da büyümüştür.\"\n\nI. Eylül'den Ocak'a şiir sayısı sürekli artmıştır.\nII. En büyük artış Aralık'tan Ocak'a olmuştur.\nIII. Kasım'da yazılan şiir sayısı Ocak'takinden fazladır.", "<b>Grafiğe göre yargılardan hangileri doğrudur?</b>",
  ["I ve II", "Yalnız I", "I ve III", "II ve III"], "III yanlış.",
  {"B": "II de.", "C": "III yanlış.", "D": "III yanlış."}, "K12 öncüllü grafik", tur="grafikli"))
S.append(q("K", ["pano"], "V13", "", "<b>Panodaki şiirlerin köşelerindeki küçük resimler şiirlerin hangi özelliği hakkında ipucu verir?</b>",
  ["Temaları", "Uyak düzenleri", "Hece sayıları", "Yazılış tarihleri"], "Konu simgesi.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K13 tema ipucu"))
S.append(t("O", ["dize-kıta"], "<b>Şiirin yapı birimleriyle ilgili hangisi doğrudur?</b>",
  ["Şiirin her satırına dize, dizelerin oluşturduğu bölümlere kıta denir.", "Şiirin her satırına kıta denir.", "Dize ve kıta aynı anlama gelir.", "Şiirlerde paragraf kullanılır."], "Tanım.",
  {"B": "Ters.", "C": "Yanlış.", "D": "Yanlış."}, "K14 dize-kıta"))
S.append(t("Z", ["imge"], "<b>Aşağıdaki dizelerden hangisi okurun gözünde en canlı imgeyi oluşturur?</b>",
  ["Altın sarısı buğdaylar dalgalanıyor rüzgârda", "Tarla güzeldir", "Buğday önemlidir", "Rüzgâr vardır"], "Duyusal.",
  {"B": "Soyut.", "C": "Soyut.", "D": "Soyut."}, "K15 imge gücü"))
S.append(t("K", ["olumsuz"], "<b>Şiir yazarken aşağıdakilerden hangisine dikkat etmek <u>gerekmez</u>?</b>",
  ["Her dizeyi bir sayısal veriyle desteklemeye", "Temaya uygun imgeler seçmeye", "Ahenk için uyak ve ritimden yararlanmaya", "Duyguyu etkili biçimde yansıtmaya"], "Şiir dışı.",
  {"B": "Gerekir.", "C": "Gerekir.", "D": "Gerekir."}, "K16 olumsuz"))
S.append(t("O", ["tamamlama"], "\"Annemin elleri sıcacık bir yuva / Saçlarında bahar, gözlerinde ...\"\n\n<b>Boşluğa hangisi getirilirse uyak sağlanmış olur?</b>",
  ["dua", "sevgi", "güneş", "umut"], "Yuva-dua.",
  {"B": "Uyaksız.", "C": "Uyaksız.", "D": "Uyaksız."}, "K17 uyak tamamlama"))
S.append(t("Z", ["hece say"], "\"Ma-vi de-niz uy-ku-da\"\n\n<b>Bu dize kaç hecelidir ve yazılacak diğer dizeler de aynı ölçüde olmalıysa kaç heceli olmalıdır?</b>",
  ["7 – 7", "6 – 6", "8 – 8", "7 – 8"], "Ma-vi-de-niz-uy-ku-da.",
  {"B": "Eksik.", "C": "Fazla.", "D": "Uyumsuz."}, "K18 hece sayma"))
S.append(t("K", ["düzeltme"], "\"Gökyüzü maviydi, güneş parlıyordu, kuşlar uçuyordu ve hava çok güzeldi.\"\n\n<b>Bu düzyazı cümlesi şiirsel bir dizeye en iyi hangisiyle dönüştürülür?</b>",
  ["Mavi göğün altında kanat açtı kuşlar, / Güneş saçlarını taradı bulutlara", "Gökyüzü mavi, güneş var.", "Hava güzel, kuşlar uçar.", "Bugün hava 25 derece."], "İmge, sanat.",
  {"B": "Düz.", "C": "Düz.", "D": "Bilgi."}, "K19 düzyazıdan dizeye"))
S.append(t("O", ["uzun şıklı"], "<b>Şiir yazacak bir öğrencinin izlemesi gereken en uygun yol hangisidir?</b>",
  ["Önce bir tema ve o temayla ilgili duygusunu belirler; çevresindeki somut görüntülerden imgeler toplar; söz sanatlarından yararlanarak dizeler kurar; uyak ve ritimle ahenk sağlar; taslağını sesli okuyarak düzeltir ve son hâlini verir.", "Rastgele sözcükleri alt alta yazar.", "Bir başkasının şiirini kopyalar.", "Hiç düzeltme yapmadan ilk yazdığını teslim eder."], "Süreç.",
  {"B": "Plansız.", "C": "İntihal.", "D": "Eksik."}, "K20 şiir yazma süreci"))
O = []
O.append(om("K", "V15", [("a", "Kelime fişlerine yazacağınız dört uyaklı kelime çifti oluşturunuz.", "Uygun", 6), ("b", "Bu kelimelerle abab düzeninde bir dörtlük yazınız.", "Uygun", 6)], "a ve b doğru: 12 puan.", "a 6; b 6."))
O.append(om("O", "V14", [("a", "Görseldeki manzaradan üç imge belirleyiniz.", "Gün batımı, yelkenli, kumsal", 6), ("b", "Bu imgelerle iki dize yazınız.", "Uygun", 6)], "a ve b doğru: 12 puan.", "a 6; b 6."))
O.append(om("O", "V09", [("a", "Görseli kişileştirme sanatıyla anlatan iki dize yazınız.", "Uygun", 8), ("b", "Dizelerinizde insana özgü hangi özellikleri kullandığınızı belirtiniz.", "Uygun", 4)], "a ve b doğru: 12 puan.", "a 8; b 4."))
O.append(om("Z", "V04", [("a", "En çok ve en az işlenen temaları sayılarıyla yazınız.", "Vatan 18, öğretmen 6", 5), ("b", "Yarışmaya katılacak olsaydınız hangi temayı seçeceğinizi gerekçelendiriniz.", "Uygun", 6)], "a ve b doğru: 11 puan.", "a 5; b 6.", tur="grafik"))
O.append(M("Z", "metin", "\"Okulum\" ya da \"Doğa\" temasından birini seçerek en az iki dörtlükten oluşan bir şiir yazınız. Şiirinizde en az bir benzetme ve bir kişileştirme kullanınız; dörtlüklerin uyak düzenini dize sonlarına harflerle (a, b) işaretleyiniz.",
  [], "Ölçütlerin tamamı: 53 puan.", "Temaya uygunluk ve imge (15); iki söz sanatı (14); uyak ve işaretleme (14); ahenk ve yazım (10).", "Metin yok.",
  puan=53, beklenen="İki dörtlüklü, söz sanatlı, uyak düzeni işaretli şiir.", cevap_mm=140))
bitir(8, K, MET, H, "T8_4_1", "Şiir yazma", S, O, kok)
