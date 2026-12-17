"""7 · T.O.7.20 · İkna etme teknikleri · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.O.7.20"; MET = "Metinde kullanılan ikna etme tekniklerini belirlemeye yönelik çözümleme yapabilme"
H = "1. Tema · 1-6. hafta · ikna etme teknikleri"
ETIKETLI = {}
TARIF = {
 "V01": "Ünlü sporcu spor ayakkabıyı gösteriyor.", "V02": "Doktor diş macunu tutuyor.",
 "V03": "Kalabalık aynı şişeyi kaldırmış; Ali dışarıda.", "V04": "Karda üşüyen kedi yavrusu, bağış kumbarası.",
 "V05": "Süt bardağı ve yükselen grafik.", "V06": "Kum saati, boşalan raf, indirim.",
 "V07": "Önce lekeli, sonra beyaz tişört.", "V08": "Dans eden süt şişesi; gülen çocuklar.",
 "V09": "Aynı ürün üç kez tekrar ediyor.", "V10": "Çocuk elleri dünyayı kucaklıyor: yeşil ve kirli yarılar.",
 "G01": "Sütun grafik: reklamlarda ikna tekniklerinin kullanım sayısı.", "G02": "Sütun grafik: öğrencileri en çok etkileyen reklam tekniği.",
}
kok, SET, V, W = kur(7, K, TARIF, ETIKETLI)
GK = "/mnt/project-files/gorseller/turkce/7/T.O.7.20/"
bar(GK + "T7_O20_G01.png", ["Ünlü kişi", "Uzman görüşü", "Çoğunluk", "Sınırlı süre", "Mizah"], [14, 9, 11, 6, 10], "50 televizyon reklamında ikna teknikleri", 16, "Reklam sayısı")
bar(GK + "T7_O20_G02.png", ["Mizah", "Ünlü kişi", "Duygu", "Sayısal veri"], [12, 8, 6, 4], "Öğrencileri en çok etkileyen teknik", 14, "Öğrenci")
R = "Görseli inceleyiniz.\n\n"
D = {k: "Görselde " + v + "\n\n" for k, v in {
"V01": "kupası ve madalyasıyla sahnede duran ünlü bir sporcu, elindeki spor ayakkabıyı göstermektedir; arkada stadyum ışıkları vardır.",
"V02": "beyaz önlüklü, yakasında steteskop olan bir doktor elinde diş macunu tüpünü tutmaktadır; yanında parlayan büyük bir diş modeli vardır.",
"V03": "kalabalık bir grup gülümseyerek aynı yeşil şişeyi havaya kaldırmıştır; kenarda şişesi olmayan Ali tek başına onlara bakmaktadır.",
"V04": "karların içinde üşüyen, iri gözlü küçük bir kedi yavrusu; yanında yarısı dolu bir bağış kumbarası ve yumuşak bir battaniye vardır.",
"V05": "büyük bir bardak sütün yanında yükselen dört sütunlu bir grafik ve yukarı ok vardır; altta kemik ve kas simgeleri bulunmaktadır.",
"V06": "kumu bitmek üzere olan büyük bir kum saati, yalnız iki ürünün kaldığı boşalmış bir raf ve büyük bir yüzde işaretiyle aşağı ok vardır.",
"V07": "solda lekeli, gri bir tişört, ortada deterjan kutusu ve ok, sağda bembeyaz parlayan bir tişört vardır.",
"V08": "kollu, bacaklı, gözlü bir süt şişesi kaykay üstünde dans etmektedir; Defne ve Emre ona bakarak kahkaha atmaktadır.",
"V09": "mavi, üstünde yıldız olan aynı ürün kutusu afişin üç yerinde farklı boyutlarda tekrar edilmiştir; her birinin altında aynı slogan bandı vardır.",
"V10": "çocuk elleri dünyayı kucaklamaktadır; dünyanın bir yarısı yeşil ve gülümseyen, öbür yarısı çöplerle kaplı ve üzgündür; ellerin arasından filizler çıkmaktadır.",
}.items()}
ILKE = "İkna teknikleri: ünlü kişi, uzman görüşü, çoğunluk (herkes yapıyor), duygulara seslenme, sayısal veri, sınırlı süre/kıtlık, önce-sonra karşılaştırması, mizah ve tekrar."
def q(z, kal, v, metin, kok_, o, veri, c, mantik, **k):
    return Q(z, ["görselli"] + kal, "resim", R + D[v] + metin + kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="ikna tekniği", mantik=mantik, **k, **V(v))
def g(z, kal, v, kok_, o, veri, c, mantik, **k):
    return Q(z, ["grafikli"] + kal, "grafik", kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="ikna-grafik", mantik=mantik, **k, **V(v))
def t(z, kal, kok_, o, veri, c, mantik, **k):
    return Q(z, ["metin"] + kal, "metin", kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="ikna tekniği", mantik=mantik, **k)
S = []
S.append(q("K", ["teknik"], "V01", "\"Şampiyonların tercihi: Hız Ayakkabıları!\"\n\n", "<b>Reklamda kullanılan ikna tekniği hangisidir?</b>",
  ["Ünlü bir kişiyi kullanma", "Sayısal veri sunma", "Sınırlı süre vurgusu", "Mizah"], "Ünlü sporcu.",
  {"B": "Teknik karıştırma.", "C": "Teknik karıştırma.", "D": "Teknik karıştırma."}, "K1 ünlü"))
S.append(q("K", ["teknik"], "V02", "\"Diş hekimleri bu macunu öneriyor.\"\n\n", "<b>Reklam izleyiciyi ikna etmek için en çok neye dayanmaktadır?</b>",
  ["Uzman görüşüne", "Çoğunluğun davranışına", "Mizaha", "Önce-sonra karşılaştırmasına"], "Doktor + öneri.",
  {"B": "Teknik karıştırma.", "C": "Teknik karıştırma.", "D": "Teknik karıştırma."}, "K2 uzman"))
S.append(q("O", ["bağlam"], "V03", "\"Herkes Yeşil Gazoz içiyor. Sen hâlâ neyi bekliyorsun?\"\n\n", "<b>Reklamda Ali'nin kenarda yalnız çizilmesiyle izleyicide hangi duygu uyandırılmak istenmektedir?</b>",
  ["Ürünü almazsa gruptan dışlanacağı kaygısı", "Ürünün sağlığa yararlı olduğu inancı", "Ürünün ucuz olduğu düşüncesi", "Ürünün uzmanlarca önerildiği güveni"], "Çoğunluk tekniği: dışarıda kalma korkusu.",
  {"B": "Metinde yok.", "C": "Metinde yok.", "D": "Teknik karıştırma."}, "K3 çoğunluk"))
S.append(q("O", ["duygu"], "V04", "\"Bu kış onu sen ısıt.\"\n\n", "<b>Afişte ağırlıklı olarak kullanılan ikna tekniği hangisidir?</b>",
  ["Duygulara seslenme", "Ünlü kişi", "Sayısal veri", "Mizah"], "Üşüyen yavru, merhamet.",
  {"B": "Teknik karıştırma.", "C": "Teknik karıştırma.", "D": "Teknik karıştırma."}, "K4 duygu"))
S.append(q("O", ["sayısal"], "V05", "\"Her gün iki bardak süt içen çocukların kemik gücü bir yılda yüzde 20 artıyor!\"\n\n", "<b>Reklamın ikna tekniği ve okurun sorgulaması gereken nokta hangisinde birlikte doğru verilmiştir?</b>",
  ["Sayısal veri – bu verinin hangi araştırmaya dayandığı", "Ünlü kişi – sporcunun kim olduğu", "Mizah – şakanın komik olup olmadığı", "Sınırlı süre – kampanyanın ne zaman bittiği"], "Yüzde 20 + grafik; kaynak sorgulanmalı.",
  {"B": "Teknik karıştırma.", "C": "Teknik karıştırma.", "D": "Teknik karıştırma."}, "K5 veri sorgulama"))
S.append(q("Z", ["öncüllü"], "V06", "\"Son 2 ürün! İndirim gece yarısı bitiyor!\"\n\nI. Afiş, alıcıyı acele ettirmeye çalışmaktadır.\nII. Boşalan raf, ürünün çok tercih edildiği izlenimini verir.\nIII. Afiş, ürünün kalitesini uzman görüşüyle kanıtlamaktadır.\n\n", "<b>Numaralanmış yargılardan hangileri doğrudur?</b>",
  ["I ve II", "Yalnız III", "II ve III", "I, II ve III"], "Kıtlık + süre; uzman yok.",
  {"B": "Uzman yok.", "C": "III yanlış.", "D": "III yanlış."}, "K6 kıtlık", sabit_sira=True))
S.append(q("K", ["önce-sonra"], "V07", "", "<b>Reklamdaki görsel düzenleme hangi ikna tekniğine dayanır?</b>",
  ["Önce-sonra karşılaştırması", "Ünlü kişi", "Duygulara seslenme", "Tekrar"], "Lekeli → beyaz.",
  {"B": "Teknik karıştırma.", "C": "Teknik karıştırma.", "D": "Teknik karıştırma."}, "K7 önce-sonra"))
S.append(q("O", ["mizah"], "V08", "", "<b>Reklamın çocukları etkilemek için kullandığı temel teknik ve amacı hangisidir?</b>",
  ["Mizah; ürünü eğlenceli göstererek akılda kalmasını sağlamak", "Uzman görüşü; ürünün sağlığa yararını kanıtlamak", "Sayısal veri; ürünün ne kadar satıldığını göstermek", "Sınırlı süre; çocukları hemen satın almaya zorlamak"], "Dans eden şişe, kahkaha.",
  {"B": "Teknik karıştırma.", "C": "Teknik karıştırma.", "D": "Teknik karıştırma."}, "K8 mizah"))
S.append(q("Z", ["tekrar"], "V09", "", "<b>Ürün kutusunun ve sloganın afişte üç kez yinelenmesinin amacı hangisidir?</b>",
  ["Ürünün ve sloganın akılda kalmasını sağlamak", "Ürünün üç farklı fiyatını göstermek", "Uzman görüşünü vurgulamak", "Ürünün tükendiğini göstermek"], "Tekrar tekniği.",
  {"B": "Dayanaksız.", "C": "Teknik karıştırma.", "D": "Teknik karıştırma."}, "K9 tekrar"))
S.append(q("Z", ["uzun şıklı"], "V10", "\"Dünya senin ellerinde. Bugün attığın her çöp, yarının yeşilini karartır.\"\n\n", "<b>Kampanya afişinin ikna stratejisiyle ilgili en doğru yorum hangisidir?</b>",
  ["Afiş, karşıt iki dünya görüntüsü ve sorumluluk vurgusuyla izleyicinin vicdanına ve duygularına seslenmektedir.", "Afiş, ünlü bir çevrecinin sözüne yer vererek izleyicinin uzmanlara olan güveninden yararlanmaktadır.", "Afiş, çöplerin miktarını yüzdelerle göstererek izleyiciyi sayısal verilerle ikna etmeye çalışmaktadır.", "Afiş, kampanyanın yakında biteceğini vurgulayarak izleyiciyi hemen harekete geçmeye zorlamaktadır."], "Gülen-üzgün dünya, \"senin ellerinde\".",
  {"B": "Ünlü yok.", "C": "Sayı yok.", "D": "Süre yok."}, "K10 vicdan"))
S.append(g("O", ["öncüllü"], "G01", "Grafikte incelenen 50 televizyon reklamında ikna tekniklerinin kullanım sayıları verilmiştir: ünlü kişi 14, uzman görüşü 9, çoğunluk 11, sınırlı süre 6, mizah 10.\n\nI. En çok kullanılan teknik ünlü kişidir.\nII. Mizah, uzman görüşünden daha çok kullanılmıştır.\nIII. Sınırlı süre tekniği ünlü kişi tekniğinin yarısından fazla kullanılmıştır.\n\n<b>Numaralanmış yargılardan hangileri doğrudur?</b>",
  ["I ve II", "Yalnız III", "II ve III", "I, II ve III"], "14 en çok; 10 > 9; 6 < 7.",
  {"B": "Grafik yanlış okunmuş.", "C": "Hesap hatası: III.", "D": "Hesap hatası: III."}, "K11 grafik-teknik", sabit_sira=True))
S.append(g("Z", ["bağlam"], "G02", "Bir sınıftaki 30 öğrenciye kendilerini en çok etkileyen reklam tekniği sorulmuştur: mizah 12, ünlü kişi 8, duygu 6, sayısal veri 4.\n\n<b>Bu sınıfı hedefleyen bir okuma kampanyası için hangi afiş en etkili olur?</b>",
  ["Kitapların arasında esprili hâlleriyle kahkaha atan çizgi karakterler", "Bir okuma araştırmasının yüzdeleriyle dolu tablo", "Ünlü bir şarkıcının kitap okurken çekilmiş fotoğrafı", "Kitabı olmayan üzgün bir çocuğun fotoğrafı"], "Mizah en etkili (12).",
  {"B": "En az etkili (4).", "C": "İkinci (8).", "D": "Üçüncü (6)."}, "K12 grafik-tasarım"))
S.append(t("K", ["çoğunluk"], "\"Türkiye'de her üç evden ikisi Parlak Deterjan kullanıyor. Sen de katıl!\"\n\n<b>Bu reklamda kullanılan ikna teknikleri hangileridir?</b>",
  ["Sayısal veri ve çoğunluk", "Ünlü kişi ve mizah", "Uzman görüşü ve tekrar", "Önce-sonra ve duygu"], "Üçte iki + katıl.",
  {"B": "Teknik karıştırma.", "C": "Teknik karıştırma.", "D": "Teknik karıştırma."}, "K13 iki teknik"))
S.append(t("O", ["eleştirel"], "\"Bu enerji içeceğini içen herkes sınavda birinci oluyor!\"\n\n<b>Bu reklam cümlesine yöneltilebilecek en yerinde eleştiri hangisidir?</b>",
  ["Kanıtsız bir genelleme yapılmış; sınav başarısı bir içeceğe bağlanamaz.", "Cümle çok kısadır.", "Reklamda ünlü kişi kullanılmamıştır.", "İçeceğin rengi belirtilmemiştir."], "Aşırı genelleme, kanıt yok.",
  {"B": "Yüzeysel eleştiri.", "C": "İlgisiz.", "D": "İlgisiz."}, "K14 eleştiri"))
S.append(t("Z", ["öncüllü"], "\"(I) Ünlü yüzücü Deniz Su: 'Ben her sabah Mavi Kahvaltı yiyorum.' (II) Beslenme uzmanları da bu kahvaltılığı öneriyor. (III) Üstelik yalnızca bu hafta yüzde 30 indirimli!\"\n\n<b>Numaralanmış cümlelerde sırasıyla hangi teknikler kullanılmıştır?</b>",
  ["Ünlü kişi – uzman görüşü – sınırlı süre", "Uzman görüşü – çoğunluk – mizah", "Ünlü kişi – çoğunluk – tekrar", "Mizah – uzman görüşü – önce-sonra"], "Ünlü, uzman, bu hafta.",
  {"B": "Sıra hatası.", "C": "Teknik karıştırma.", "D": "Teknik karıştırma."}, "K15 üç cümle"))
S.append(t("O", ["duygu"], "\"Annenizin gülüşünü bir fotoğrafta değil, her sabah sofranızda görün. Sağlıklı Ekmek ile...\"\n\n<b>Bu reklamda hangi ikna tekniği öne çıkmaktadır?</b>",
  ["Duygulara seslenme", "Sayısal veri", "Uzman görüşü", "Sınırlı süre"], "Aile, anne sevgisi.",
  {"B": "Teknik karıştırma.", "C": "Teknik karıştırma.", "D": "Teknik karıştırma."}, "K16 duygu-metin"))
S.append(t("K", ["tanım"], "\"Reklamlarda ürünü olduğundan daha üstün göstermek için kullanılan yollar, alıcının karar verirken aklından çok duygularıyla hareket etmesine neden olabilir.\"\n\n<b>Bu metne göre bilinçli bir tüketici ne yapmalıdır?</b>",
  ["Reklamdaki iddiaları sorgulayıp ürünü ihtiyacına göre değerlendirmeli", "Her reklama güvenmeli", "Yalnızca ünlülerin önerdiği ürünleri almalı", "İndirim gördüğü her ürünü hemen almalı"], "Sorgulayıcı tüketici.",
  {"B": "Ters yorum.", "C": "Teknik tuzağı.", "D": "Teknik tuzağı."}, "K17 bilinçli okur"))
S.append(t("Z", ["uzun şıklı"], "\"Okul kantininde meyve satışını artırmak isteyen öğrenci meclisi bir afiş hazırlayacaktır.\"\n\n<b>Aşağıdaki sloganlardan hangisinde hem sayısal veri hem de çoğunluk tekniği birlikte kullanılmıştır?</b>",
  ["Okulumuzdaki her on öğrenciden yedisi teneffüste meyve yiyor; sen de aramıza katıl!", "Bir elma, doktoru senden uzak tutar; çünkü elma vitaminlerin en lezzetli hâlidir.", "Ünlü futbolcumuz her maçtan önce muz yiyor; sen de şampiyonlar gibi beslen!", "Meyve kampanyası yalnızca bu cuma! Kaçırma, sonra pişman olursun ha!"], "On öğrenciden yedisi + aramıza katıl.",
  {"B": "Atasözü/benzetme.", "C": "Ünlü kişi.", "D": "Sınırlı süre."}, "K18 iki teknik seçme"))
S.append(t("O", ["bağlam"], "\"Dişlerinizi her gün fırçalayın, fırçalayın, fırçalayın! Çünkü gülüşünüz fırçanızda.\"\n\n<b>Bu cümlede sözcüklerin yinelenmesiyle hangi teknik kullanılmıştır?</b>",
  ["Tekrar", "Uzman görüşü", "Sayısal veri", "Ünlü kişi"], "fırçalayın ×3.",
  {"B": "Teknik karıştırma.", "C": "Teknik karıştırma.", "D": "Teknik karıştırma."}, "K19 tekrar-metin"))
S.append(t("K", ["amaç"], "<b>İkna edici metinlerin temel amacı hangisidir?</b>",
  ["Okuru ya da dinleyiciyi bir düşünceyi kabul etmeye veya bir davranışa yöneltmek", "Bir olayı tarafsızca aktarmak", "Bir kavramı tanımlamak", "Bir anıyı paylaşmak"], "İkna = kabul ettirme/davranış.",
  {"B": "Haber metni amacı.", "C": "Bilgilendirici amaç.", "D": "Anı amacı."}, "K20 amaç"))
O = []
O.append(M("K", "resim", R + D["V03"].strip() + "\n\n\"Herkes Yeşil Gazoz içiyor. Sen hâlâ neyi bekliyorsun?\"",
  [("a", "Reklamda kullanılan ikna tekniğini ve onu gösteren iki ipucunu yazınız.", "Çoğunluk; kalabalık aynı şişeyi kaldırıyor, \"Herkes\" sözcüğü / yalnız Ali", 6),
   ("b", "Bu reklama bilinçli bir okur olarak nasıl bir soru yöneltirdiniz?", "Herkes gerçekten içiyor mu? Ürün sağlıklı mı? vb.", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Teknik belirlenmemiş.", **W("V03")))
O.append(M("O", "metin", "\"(I) Ünlü yüzücü Deniz Su: 'Ben her sabah Mavi Kahvaltı yiyorum.' (II) Beslenme uzmanları da bu kahvaltılığı öneriyor. (III) Üstelik yalnızca bu hafta yüzde 30 indirimli!\"",
  [("a", "Her cümlede kullanılan ikna tekniğini yazınız.", "I ünlü kişi, II uzman görüşü, III sınırlı süre (ve sayısal veri)", 6),
   ("b", "Bu tekniklerden birinin neden okuru yanıltabileceğini açıklayınız.", "Ünlünün kullanması ürünün iyi olduğunu kanıtlamaz vb.", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Teknikler belirlenmemiş."))
O.append(M("O", "resim", R + D["V07"].strip(),
  [("a", "Reklamın ikna tekniğini yazınız.", "Önce-sonra karşılaştırması", 6),
   ("b", "Bu reklama inanmadan önce neyi araştırmanız gerektiğini yazınız.", "Gerçek kullanıcı yorumları, karşılaştırmalı testler vb.", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Teknik belirlenmemiş.", **W("V07")))
O.append(M("Z", "grafik", "Bir sınıftaki 30 öğrenciye kendilerini en çok etkileyen reklam tekniği sorulmuştur: mizah 12, ünlü kişi 8, duygu 6, sayısal veri 4.",
  [("a", "En etkili ve en az etkili tekniği yazınız.", "Mizah; sayısal veri", 5),
   ("b", "Grafiğe göre bu sınıf için bir kampanya sloganı yazınız.", "Mizahi slogan", 6)],
  "a ve b doğru: 11 puan.", "a 5; b 6.", "Grafik okunamamış.", **W("G02")))
O.append(M("Z", "metin", "Okulunuzda \"Teneffüste Kitap Okuyalım\" kampanyası düzenlenecektir. Kampanya için bir afiş metni yazınız. Metninizde en az üç farklı ikna tekniği (ör. çoğunluk, duygu, sayısal veri, mizah, uzman görüşü, tekrar) kullanınız; ancak kanıtsız ve abartılı iddialardan kaçınınız. Metnin altına hangi cümlede hangi tekniği kullandığınızı ve afişinizde kullanacağınız görseli kısaca yazınız.",
  [], "Ölçütlerin tamamı: 53 puan.", "Üç tekniğin doğru kullanımı (her biri 8) 24; tekniklerin gösterilmesi 6; kanıtsız iddiadan kaçınma 6; görsel önerisi 5; özgünlük 4; yazım-noktalama 8.", "Metin yazılmamış.",
  puan=53, beklenen="En az üç ikna tekniğinin dürüstçe kullanıldığı afiş metni, teknik gösterimi ve görsel önerisi.", cevap_mm=120))
bitir(7, K, MET, H, "T7_O20", "İkna Etme Teknikleri", S, O, kok)
