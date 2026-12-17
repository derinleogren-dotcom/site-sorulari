"""8 · T.8.3.19 · Başlık belirleme."""
import sys; sys.path.insert(0, "/home/user/repo/ortaokul_turkce/_uretim")
from ortak8s import *
K = "T.8.3.19"; MET = "Metnin içeriğine uygun başlık/başlıklar belirler."; H = "2. Tema · başlık belirleme"
TARIF = plan(K); kok, SET, V, W = kur(8, K, TARIF, {}); D = betim(K)
ILKE = "Uygun başlık metnin içeriğini (konu ya da ana fikri) bütünüyle kapsar; kısa, özlü ve dikkat çekicidir. Yalnızca bir paragrafı ya da ayrıntıyı kapsayan, metinde olmayan bir konuyu içeren veya gereksiz uzun başlıklar uygun değildir. Bir metne birden çok uygun başlık önerilebilir."
q, t = yapici(K, ILKE, "başlık belirleme", D, V)
om = lambda z, v, g, tam, kis, tur="resim": M(z, tur, R + D[v].strip(), g, tam, kis, "Yanıt yok.", **W(v))
S = []
S.append(q("K", ["çınar"], "V01", "\"Dedem, yaz akşamları köy meydanındaki yaşlı çınarın altında otururdu. Bu ağacın gölgesinde nice düğünler yapılmış, nice dertler paylaşılmıştı. Dedeme göre çınar, köyün hafızasıydı.\"", "<b>Bu metne en uygun başlık hangisidir?</b>",
  ["Köyün Hafızası: Yaşlı Çınar", "Yaz Akşamları", "Düğün Gelenekleri", "Ağaç Türleri"], "Kapsayıcı.",
  {"B": "Dar.", "C": "Ayrıntı.", "D": "Metinde yok."}, "K1 en uygun başlık"))
S.append(q("O", ["kar"], "V02", "\"Dağ köyündeki okula giden yol, kış boyunca karla kaplıdır. Emre ile Defne her sabah dizlerine kadar kara bata çıka yürür; ama bir gün bile derse geç kalmazlar.\"", "<b>Görsel ve metin dikkate alındığında hangisi bu metnin başlığı olmaya <u>uygun değildir</u>?</b>",
  ["Yaz Tatilinde Deniz Keyfi", "Karlı Yollardan Okula", "Okuma Azmi", "Kar Engel Değil"], "Metinde yok.",
  {"B": "Uygun.", "C": "Uygun.", "D": "Uygun."}, "K2 olumsuz başlık"))
S.append(q("Z", ["sütun"], "V03", "", "<b>Grafiğe göre aşağıdakilerden hangisi <u>söylenemez</u>?</b>",
  ["Oy kullanan öğrencilerin yarısından fazlası 2. başlığı seçmiştir.", "En az oy alan 4. başlıktır.", "Oylamaya toplam 32 öğrenci katılmıştır.", "3. başlık 1. başlıktan daha çok oy almıştır."], "15/32 < 16.",
  {"B": "3.", "C": "32.", "D": "8>6."}, "K3 grafik olumsuz", tur="grafikli"))
S.append(q("K", ["haber"], "V04", "\"Hafta sonu sahilde düzenlenen temizlik etkinliğinde gönüllüler, iki saatte yüzlerce plastik şişe ve torba topladı. Uzmanlar, denizlere atılan plastiklerin deniz canlılarını tehdit ettiğini hatırlattı.\"", "<b>Bu haberin manşeti olarak en uygun başlık hangisidir?</b>",
  ["Gönüllüler Sahili Plastikten Temizledi", "Hafta Sonu Hava Güneşliydi", "Deniz Canlılarının Türleri", "Şişelerin Üretim Süreci"], "Haber özü.",
  {"B": "Yok.", "C": "Dar/yok.", "D": "Yok."}, "K4 haber manşeti"))
S.append(q("O", ["kapak"], "V05", "", "<b>Kapak resmine göre kitabın konusunu en iyi yansıtan başlık hangisidir?</b>",
  ["Yıldızlara Uzanan Merak", "Denizin Altındaki Sırlar", "Çöldeki Kervan", "Bahçedeki Çiçekler"], "Teleskop.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K5 kapaktan başlık"))
S.append(q("Z", ["paragraflar"], "V06", "\"(1) Arılar çiçeklerden nektar toplar. (2) Topladıkları nektarı peteklerde bala dönüştürür. (3) Bu sırada bitkilerin tozlaşmasını sağlarlar. (4) Tozlaşma sayesinde ağaçlar meyve verir.\"", "<b>Dört paragrafın tamamını kapsayan tek başlık hangisidir?</b>",
  ["Arıların Doğaya Katkısı", "Bal Nasıl Yapılır?", "Meyve Ağaçları", "Çiçeklerin Renkleri"], "Kapsayıcı.",
  {"B": "Yalnız 2.", "C": "Yalnız 4.", "D": "Yok."}, "K6 bütünü kapsayan"))
S.append(q("K", ["pasta"], "V07", "", "<b>Grafiğe göre öğrencilerin en sık yaptığı hatadan kaçınmak için hangi öneri verilmelidir?</b>",
  ["Başlığı belirlemeden önce metnin bütününü okuyup tüm paragrafları kapsayan bir ifade bulun.", "Başlığı mümkün olduğunca uzun tutun.", "Metinde olmayan ilginç bir konu seçin.", "Ana fikri olduğu gibi başlık yapın."], "%40.",
  {"B": "Hata.", "C": "Hata.", "D": "Hata."}, "K7 pasta öneri", tur="grafikli"))
S.append(q("O", ["pano"], "V08", "", "<b>Panodaki yazıların küçük resimlerine göre hangi başlık eşleştirmesi doğrudur?</b>",
  ["Futbol topu: Sahada Bir Gün – Roket: Uzaya Yolculuk", "Kedi: Uzaya Yolculuk – Uçurtma: Sahada Bir Gün", "Roket: Tüylü Dostum – Futbol topu: Rüzgârla Dans", "Uçurtma: Tüylü Dostum – Kedi: Rüzgârla Dans"], "Eşleşme.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K8 resim-başlık eşleme"))
S.append(q("Z", ["blog"], "V09", "\"Ninemle her pazar mutfağa girer, onun annesinden öğrendiği tariflerle kek yaparız. Kek fırındayken ninem bana çocukluğunu anlatır.\"\n\nI. Ninemle Pazar Keyfi\nII. Kuşaktan Kuşağa Tarifler\nIII. Pastanelerin Tarihi", "<b>Numaralı başlıklardan hangileri bu blog yazısına uygundur?</b>",
  ["I ve II", "Yalnız I", "I ve III", "II ve III"], "III yok.",
  {"B": "II de.", "C": "III yok.", "D": "III yok."}, "K9 öncüllü başlık"))
S.append(q("K", ["masal"], "V11", "\"Sürüsünden ayrılan kuzu, ormanda kurtla karşılaştı. Çobanın köpeği tam zamanında yetişti ve kuzu sürüsüne geri döndü. O günden sonra kuzu bir daha sürüden ayrılmadı.\"", "<b>Bu masala ana fikrini sezdiren en uygun başlık hangisidir?</b>",
  ["Sürüden Ayrılanı Kurt Kapar", "Kurdun Yemeği", "Çobanın Kavalı", "Ormandaki Ağaçlar"], "Atasözü-ileti.",
  {"B": "Ters.", "C": "Yok.", "D": "Yok."}, "K10 ileti sezdiren başlık"))
S.append(q("O", ["çizgi"], "V12", "", "<b>Grafiğe göre öğrencilerin başlık bulma başarısında en büyük artış hangi haftalar arasında olmuştur?</b>",
  ["3. ve 4. haftalar", "1. ve 2. haftalar", "2. ve 3. haftalar", "4. ve 5. haftalar"], "+12.",
  {"B": "+10.", "C": "+5.", "D": "+8."}, "K11 çizgi en büyük artış", tur="grafikli"))
S.append(q("Z", ["şiir"], "V13", "\"Sarı yapraklar döküldü yola / Çantam sırtımda, adımlarım ağır / Yaz bitti, okul yeniden başladı / Rüzgâr fısıldıyor: Hoş geldin sonbahar\"", "<b>Bu şiire en uygun başlık hangisidir?</b>",
  ["Okul Yolunda Sonbahar", "Yaz Tatili", "Kış Masalı", "Bahar Bayramı"], "Sonbahar+okul.",
  {"B": "Bitti.", "C": "Değil.", "D": "Değil."}, "K12 şiire başlık"))
S.append(q("K", ["gruplu"], "V14", "", "<b>Grafiğe göre aşağıdakilerden hangisi doğrudur?</b>",
  ["A başlığı her iki sınıfta da okuru okumaya B başlığından daha çok isteklendirmiştir.", "B başlığı 8-A'da A başlığından daha başarılıdır.", "İki başlık her iki sınıfta da eşit başarıdadır.", "A başlığının en düşük oranı B başlığının en yüksek oranından düşüktür."], "70,65 > 40,45.",
  {"B": "40<70.", "C": "Değil.", "D": "65>45."}, "K13 gruplu karşılaştırma", tur="grafikli"))
S.append(t("O", ["uzun başlık"], "\"Kediler bağımsız hayvanlardır; ancak sahiplerine bağlılık da gösterirler.\"\n\n<b>Bu metin için önerilen başlıklardan hangisi \"kısa ve özlü olma\" ölçütüne uymaz?</b>",
  ["Kedilerin Hem Bağımsız Olup Hem de Sahiplerine Çok Bağlı Olmaları Üzerine Düşünceler", "Bağımsız Dostlar", "Kedilerin Karakteri", "Hem Özgür Hem Sadık"], "Uzun.",
  {"B": "Uygun.", "C": "Uygun.", "D": "Uygun."}, "K14 uzun başlık"))
S.append(t("Z", ["dar başlık"], "\"Kapadokya, peri bacaları, yer altı şehirleri ve sıcak hava balonlarıyla ünlüdür. Bölgede kaya oyma kiliseler ve eşsiz vadiler de bulunur.\"\n\n<b>Bu metne önerilen \"Sıcak Hava Balonları\" başlığının sorunu nedir?</b>",
  ["Metnin yalnızca bir ayrıntısını kapsaması", "Çok uzun olması", "Metinde hiç geçmeyen bir konuyu içermesi", "Ana fikri olduğu gibi vermesi"], "Dar.",
  {"B": "Kısa.", "C": "Geçiyor.", "D": "Değil."}, "K15 dar başlık"))
S.append(t("K", ["dikkat çekici"], "\"Bir kâğıt şişeyi doğa 2,5 ayda, bir plastik şişeyi ise 450 yılda yok eder.\"\n\n<b>Bu bilgiyle başlayan bir yazı için en dikkat çekici başlık hangisidir?</b>",
  ["450 Yıllık Misafir", "Şişeler", "Atıklar Hakkında Bilgiler", "Bir Yazı"], "Merak.",
  {"B": "Sıradan.", "C": "Sıradan.", "D": "Anlamsız."}, "K16 dikkat çekicilik"))
S.append(t("O", ["olumsuz"], "<b>Bir başlıkta aşağıdaki özelliklerden hangisinin bulunması <u>beklenmez</u>?</b>",
  ["Metinde hiç değinilmeyen bir konuya yer vermesi", "Metnin içeriğini yansıtması", "Kısa ve özlü olması", "Okurun ilgisini çekmesi"], "Uygunsuz.",
  {"B": "Beklenir.", "C": "Beklenir.", "D": "Beklenir."}, "K17 olumsuz özellik"))
S.append(t("Z", ["çoklu"], "\"Çay, Türk kültüründe misafirperverliğin simgesidir. Evlere gelen konuklara ilk ikram edilen içecektir. Çay bahçeleri ise sohbetin ve dostluğun buluşma noktasıdır.\"\n\n<b>Bu metne önerilebilecek iki uygun başlık hangisidir?</b>",
  ["Çay ve Misafirperverlik – Dostluğun İçeceği", "Kahvenin Tarihi – Çay Bahçeleri", "Çayın Kimyası – Sohbet", "Su İçmenin Önemi – Misafirler"], "İkisi de uygun.",
  {"B": "Kahve yok.", "C": "Kimya yok.", "D": "Su yok."}, "K18 birden çok başlık"))
S.append(t("K", ["ana fikir"], "\"Başarı bir günde gelmez. Ünlü sporcular yıllarca her gün saatlerce antrenman yapar. Bilim insanları da binlerce deneyden sonra buluşlarına ulaşır.\"\n\n<b>Bu metnin ana fikrini sezdiren başlık hangisidir?</b>",
  ["Başarının Sırrı: Sabır ve Emek", "Ünlü Sporcular", "Bilim İnsanlarının Laboratuvarları", "Bir Günlük Tatil"], "İleti.",
  {"B": "Dar.", "C": "Dar.", "D": "Yok."}, "K19 ana fikir başlığı"))
S.append(t("O", ["uzun şıklı"], "<b>Yazdığı bir metne başlık koyacak öğrencinin izlemesi gereken en uygun yol hangisidir?</b>",
  ["Metnin konusunu ve ana fikrini belirleyip bütün paragrafları kapsayan, kısa, özlü ve okurun ilgisini çekecek birkaç başlık önerir; bunları karşılaştırarak metne en uygun olanı seçer.", "Metnin ilk kelimesini başlık yapar.", "Metinde geçmeyen ama ilgi çekici bir konuyu başlık yapar.", "Ana fikri anlatan uzun bir cümleyi olduğu gibi başlık olarak yazar."], "Süreç.",
  {"B": "Rastgele.", "C": "Yanlış.", "D": "Uzun."}, "K20 başlık koyma yolu"))
O = []
O.append(om("K", "V10", [("a", "\"Spor ve sağlık\" konulu bir metin için tabloya dört başlık yazınız.", "Uygun", 6), ("b", "Başlıkları üç ölçüte göre değerlendirip en uygununu seçiniz.", "Gerekçeli seçim", 6)], "a ve b doğru: 12 puan.", "a 6; b 6."))
O.append(om("O", "V15", [("a", "Afişin başlık bandına dikkat çekici bir başlık yazınız.", "Uygun", 6), ("b", "Başlığınızın neden uygun olduğunu açıklayınız.", "Kapsam, kısalık, ilgi", 6)], "a ve b doğru: 12 puan.", "a 6; b 6."))
O.append(om("O", "V02", [("a", "Dört başlık kartına resme uygun dört başlık yazınız.", "Uygun", 8), ("b", "En beğendiğiniz başlığı gerekçesiyle belirtiniz.", "Uygun", 4)], "a ve b doğru: 12 puan.", "a 8; b 4."))
O.append(om("Z", "V07", [("a", "En sık ve en az yapılan iki hatayı oranlarıyla yazınız.", "Bir paragraf %40; ana fikir cümlesi %15", 5), ("b", "Metinde olmayan konuyu içeren bir başlığın okuru nasıl yanıltacağını açıklayınız.", "Yanlış beklenti", 6)], "a ve b doğru: 11 puan.", "a 5; b 6.", tur="grafik"))
O.append(M("Z", "metin", "\"Okul bahçemizdeki ağaçlar\" konusunda iki paragraflık bir yazı yazınız. Yazınız için üç farklı başlık öneriniz: biri konuyu, biri ana fikri yansıtsın, biri de merak uyandırsın. Bu başlıklardan hangisini seçtiğinizi gerekçesiyle açıklayınız.",
  [], "Ölçütlerin tamamı: 53 puan.", "Yazı (15); üç başlık türü (21); gerekçe (10); yazım (7).", "Metin yok.",
  puan=53, beklenen="Konu, ana fikir ve merak odaklı üç başlık ve gerekçeli seçim.", cevap_mm=140))
bitir(8, K, MET, H, "T8_3_19", "Başlık belirleme", S, O, kok)
