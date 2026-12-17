"""7 · T.O.7.16 · Metnin bölümlerini belirleme · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.O.7.16"; MET = "Metnin bölümlerini belirlemeye yönelik çözümleme yapabilme"
H = "1. Tema · 1-6. hafta · metnin bölümleri"
ETIKETLI = {}
TARIF = {
 "V01": "Olay dağı: yükselen çizgi, zirve, inen çizgi; beş boş durak.", "V02": "Üç kare: sürüde martı; sürü onu uzaklaştırır; martı gençlere uçmayı öğretir.",
 "V03": "Mektup maketi: tarih, hitap, giriş, iki gelişme, kapanış, imza.", "V04": "Haber sayfası: başlık, spot, fotoğraf, giriş, gövde, foto altı.",
 "V05": "Hamburger paragraf modeli: giriş, üç destek, sonuç.", "V06": "Karışık dört paragraf kartı; Elif sıralıyor.",
 "V07": "Yol metaforu: yeşil başlangıç, üç durak, kırmızı bitiş.", "V08": "Dört paragraflık metin; üçüncü paragraf soru işaretiyle çerçevelenmiş.",
 "V09": "Üç perde: tanışma, kırık saksıyla çatışma, el ele selam.", "V10": "Kitapta baş, orta, sona yakın üç ayraç.",
 "G01": "Sütun grafik: öyküde bölümlerin cümle sayısı.", "G02": "Sütun grafik: öyküde bölümlere göre gerilim puanı.",
}
kok, SET, V, W = kur(7, K, TARIF, ETIKETLI)
GK = "/mnt/project-files/gorseller/turkce/7/T.O.7.16/"
bar(GK + "T7_O16_G01.png", ["Giriş", "Gelişme", "Sonuç"], [4, 14, 3], "Öyküde bölümlerin cümle sayısı", 16, "Cümle")
bar(GK + "T7_O16_G02.png", ["Serim", "Gelişme", "Doruk", "Düşüş", "Çözüm"], [2, 5, 9, 4, 1], "Bölümlere göre gerilim puanı", 10, "Puan")
R = "Görseli inceleyiniz.\n\n"
D = {k: "Görselde " + v + "\n\n" for k, v in {
"V01": "bir olay dağı şeması vardır: çizgi soldan yükselir, tepede zirve yapar ve sağa doğru iner; çizginin üstünde soldan sağa beş durak vardır (1 başlangıç, 2 yükselen kısım, 3 zirve, 4 inen kısım, 5 bitiş).",
"V02": "üç kare vardır: 1. karede bir martı sürüyle birlikte kıyıdadır; 2. karede sürü kanat çırparak bu martıyı uzaklaştırır, martı başı önde ayrılır; 3. karede aynı martı genç martılara uçmayı göstermektedir.",
"V03": "bir mektup maketi vardır: sağ üstte tarih, ardından hitap satırı, giriş paragrafı, iki gelişme paragrafı, kapanış satırı ve sağ altta imza bulunmaktadır.",
"V04": "bir gazete sayfası vardır: en üstte büyük başlık, altında kalın yazılmış kısa spot, solda kupa kaldıran öğrencilerin fotoğrafı, sağda giriş paragrafı ve gövde sütunları, fotoğrafın altında küçük bir açıklama bandı bulunmaktadır.",
"V05": "bir hamburger modeli vardır: üst ekmek giriş cümlesini, arada üç kat (marul, domates, köfte) destekleyici cümleleri, alt ekmek sonuç cümlesini temsil etmektedir.",
"V06": "masada karışık dizilmiş dört paragraf kartı vardır: (K) eskici ayıyı geri getiriyor, (L) Can oyuncak ayısını eskiciye veriyor, (M) eskici arabası sokağa giriyor, (N) Can pencerede üzgün bekliyor; Elif kartları sıraya koymaya çalışmaktadır.",
"V07": "bir yol vardır: başlangıçta yeşil bayraklı bir kapı, kıvrılan yolda üç durak tabelası ve sonda kırmızı bayraklı bitiş çizgisi bulunmaktadır; Can yolda yürümektedir.",
"V08": "dört paragraflık bir metin sayfası vardır; üçüncü paragraf kırmızı kalemle çerçeveye alınmış, kenarına soru işareti konmuştur; Ali kalemiyle düşünmektedir.",
"V09": "üç perdelik bir tiyatro şeridi vardır: 1. perdede iki karakter tanışır; 2. perdede iki karakter karşı karşıyadır, birinin elinde kırık bir saksı vardır; 3. perdede oyuncular el ele selam vermektedir.",
"V10": "kalın bir kitabın sayfaları arasından üç renkli ayraç çıkmaktadır: biri baş kısımda, biri ortada, biri sona yakındır.",
}.items()}
ILKE = "Metin; giriş (serim), gelişme (düğüm) ve sonuç (çözüm) bölümlerinden oluşur; her bölümün kendine özgü işlevi vardır."
def q(z, kal, v, metin, kok_, o, veri, c, mantik, **k):
    return Q(z, ["görselli"] + kal, "resim", R + D[v] + metin + kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="metnin bölümleri", mantik=mantik, **k, **V(v))
def t(z, kal, kok_, o, veri, c, mantik, **k):
    return Q(z, ["metin"] + kal, "metin", kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="metnin bölümleri", mantik=mantik, **k)
S = []
S.append(q("K", ["olay dağı"], "V01", "", "<b>Olay dağının zirvesindeki 3. durakta öykünün hangi bölümü yer alır?</b>",
  ["Doruk noktası (en gerilimli an)", "Serim", "Çözüm", "Kişilerin tanıtılması"], "Zirve = doruk.",
  {"B": "Bölüm karıştırma: 1. durak.", "C": "Bölüm karıştırma: 5. durak.", "D": "Bölüm karıştırma: serim."}, "K1 doruk"))
S.append(q("O", ["öykü"], "V02", "", "<b>Kareler bir öykünün bölümleri olarak düşünüldüğünde düğüm (sorun) hangi karede ortaya çıkar?</b>",
  ["2. karede", "1. karede", "3. karede", "Hiçbir karede"], "Sürünün dışlaması = sorun.",
  {"B": "Serim.", "C": "Çözüm.", "D": "Ters yorum."}, "K2 düğüm"))
S.append(q("K", ["mektup"], "V03", "", "<b>Mektubun bölümleri hangisinde doğru sıralanmıştır?</b>",
  ["Tarih – hitap – giriş – gelişme – kapanış – imza", "Hitap – imza – giriş – tarih – gelişme – kapanış", "Giriş – gelişme – hitap – tarih – imza – kapanış", "İmza – tarih – kapanış – gelişme – giriş – hitap"], "Maket yukarıdan aşağı.",
  {"B": "Sıra hatası.", "C": "Sıra hatası.", "D": "Sıra hatası: ters."}, "K3 mektup bölümleri"))
S.append(q("O", ["haber", "öncüllü"], "V04", "I. Başlık, haberin konusunu en kısa biçimde verir.\nII. Spot, haberin özünü birkaç satırda özetler.\nIII. Foto altı, haberin sonuç bölümüdür.\n\n",
  "<b>Haber sayfasının bölümleriyle ilgili yargılardan hangileri doğrudur?</b>",
  ["I ve II", "Yalnız III", "II ve III", "I, II ve III"], "Foto altı fotoğrafı açıklar.",
  {"B": "Bölüm karıştırma.", "C": "Bölüm karıştırma: III.", "D": "Bölüm karıştırma: III."}, "K4 haber", sabit_sira=True))
S.append(q("K", ["paragraf"], "V05", "\"Kitap okumak hayal gücümüzü geliştirir. Okurken farklı yerleri gözümüzde canlandırırız. Kahramanların duygularını yaşarız. Hiç görmediğimiz olayları zihnimizde kurarız. Bu yüzden her gün biraz kitap okumalıyız.\"\n\n",
  "<b>Hamburger modeline göre bu paragrafın alt ekmeğine hangi cümle karşılık gelir?</b>",
  ["Bu yüzden her gün biraz kitap okumalıyız.", "Kitap okumak hayal gücümüzü geliştirir.", "Kahramanların duygularını yaşarız.", "Okurken farklı yerleri gözümüzde canlandırırız."], "Alt ekmek = sonuç.",
  {"B": "Giriş: üst ekmek.", "C": "Destek.", "D": "Destek."}, "K5 sonuç cümlesi"))
S.append(q("Z", ["sıralama"], "V06", "", "<b>Kartlar öykünün serim, düğüm ve çözüm sırasına göre dizildiğinde doğru sıra hangisidir?</b>",
  ["M – L – N – K", "L – M – N – K", "M – N – L – K", "K – N – L – M"], "Gelir → verir → üzülür → geri getirir.",
  {"B": "Sıra hatası: araba gelmeden.", "C": "Sıra hatası: üzülme önce.", "D": "Sıra hatası: ters."}, "K6 kart sıralama"))
S.append(q("K", ["benzetme"], "V07", "", "<b>Yol metin olarak düşünüldüğünde yeşil bayraklı kapı ve kırmızı bayraklı bitiş çizgisi sırasıyla hangi bölümleri temsil eder?</b>",
  ["Giriş – sonuç", "Gelişme – giriş", "Sonuç – gelişme", "Gelişme – sonuç"], "Başlangıç ve bitiş.",
  {"B": "Bölüm karıştırma.", "C": "Ters sıra.", "D": "Bölüm karıştırma: başlangıç giriş."}, "K7 metafor"))
S.append(q("O", ["bağlam"], "V08", "\"1. paragraf: Sınıfımızda geri dönüşüm kutusu yoktu. 2. paragraf: Bu yüzden kâğıtlar çöpe gidiyordu. 3. paragraf: Okulumuzun kantininde tostlar çok lezzetli. 4. paragraf: Sonunda sınıf başkanı müdürden kutu istedi ve sorun çözüldü.\"\n\n",
  "<b>Ali'nin üçüncü paragrafı çerçeveye almasının nedeni en doğru hangisidir?</b>",
  ["Paragrafın metnin konusuyla ve bölümler arasındaki akışla ilgisiz olması", "Paragrafın metnin sonuç bölümü olması", "Paragrafta yazım yanlışı bulunması", "Paragrafın metnin giriş bölümü olması"], "Kantin konusu akışı bozuyor.",
  {"B": "Bölüm karıştırma: sonuç 4.", "C": "Dayanaksız.", "D": "Bölüm karıştırma: giriş 1."}, "K8 akış bozan"))
S.append(q("O", ["tiyatro", "uzun şıklı"], "V09", "", "<b>Tiyatro şeridindeki üç perde, bir öykünün bölümleriyle eşleştirildiğinde hangisi doğru olur?</b>",
  ["1. perde serim (kişiler tanıtılır), 2. perde düğüm (çatışma başlar), 3. perde çözüm (sorun sonuçlanır)", "1. perde düğüm (çatışma başlar), 2. perde serim (kişiler tanıtılır), 3. perde çözüm (sorun sonuçlanır)", "1. perde çözüm (sorun sonuçlanır), 2. perde düğüm (çatışma başlar), 3. perde serim (kişiler tanıtılır)", "1. perde serim (kişiler tanıtılır), 2. perde çözüm (sorun sonuçlanır), 3. perde düğüm (çatışma başlar)"], "Tanışma → kırık saksı → el ele.",
  {"B": "Sıra hatası.", "C": "Ters sıra.", "D": "Sıra hatası."}, "K9 perde"))
S.append(q("Z", ["ayraç"], "V10", "Emre bu kitabı okurken ilk ayracı kahramanın köyden şehre geldiği yere, ikinciyi kahramanın işini kaybettiği yere, üçüncüyü de kahramanın kendi dükkânını açtığı yere koymuştur.\n\n",
  "<b>Ayraçların öykünün bölümleriyle eşleşmesi hangisinde doğru verilmiştir?</b>",
  ["1 serim, 2 düğüm, 3 çözüm", "1 düğüm, 2 çözüm, 3 serim", "1 çözüm, 2 serim, 3 düğüm", "1 serim, 2 çözüm, 3 düğüm"], "Başlangıç → sorun → çözülme.",
  {"B": "Sıra hatası.", "C": "Sıra hatası.", "D": "Sıra hatası: işini kaybetme sorun."}, "K10 ayraç"))
S.append(Q("O", ["grafikli", "öncüllü"], "grafik", "Grafikte bir öykünün bölümlerindeki cümle sayıları verilmiştir: giriş 4, gelişme 14, sonuç 3.\n\nI. Öykünün en uzun bölümü gelişmedir.\nII. Giriş ve sonuç bölümlerinin toplamı gelişme bölümünden azdır.\nIII. Sonuç bölümü giriş bölümünden uzundur.\n\n<b>Numaralanmış yargılardan hangileri doğrudur?</b>",
  ["I ve II", "Yalnız III", "II ve III", "I, II ve III"], "A", ILKE, "14 en büyük; 7 < 14; 3 < 4.", "Doğru cevap A'dır.",
  {"B": "Grafik yanlış okunmuş: 3 < 4.", "C": "Grafik yanlış okunmuş: III yanlış.", "D": "Grafik yanlış okunmuş: III yanlış."}, beceri="grafik-bölüm", mantik="K11 grafik-uzunluk", sabit_sira=True, **V("G01")))
S.append(Q("Z", ["grafikli", "bağlam"], "grafik", "Grafikte bir öykünün bölümlerine göre gerilim puanları verilmiştir: serim 2, gelişme 5, doruk 9, düşüş 4, çözüm 1.\n\n<b>Grafiğe göre aşağıdakilerden hangisi söylenebilir?</b>",
  ["Gerilim doruk noktasına kadar artmış, sonra çözüme doğru azalmıştır.", "Gerilim en yüksek düzeyine çözüm bölümünde ulaşmıştır.", "Serim bölümünde gerilim, düşüş bölümünden yüksektir.", "Gerilim öykü boyunca hiç değişmemiştir."], "A", ILKE, "2→5→9→4→1.", "Doğru cevap A'dır.",
  {"B": "Grafik yanlış okunmuş: çözüm 1.", "C": "Grafik yanlış okunmuş: 2 < 4.", "D": "Grafik yanlış okunmuş."}, beceri="grafik-bölüm", mantik="K12 grafik-gerilim", **V("G02")))
S.append(t("K", ["giriş"], "\"(I) Küçük bir sahil kasabasında yaşlı bir balıkçı yaşardı. (II) Bir sabah ağlarını topladığında içinde konuşan bir balık buldu. (III) Balık, onu serbest bırakırsa bir dileğini gerçekleştireceğini söyledi. (IV) Balıkçı dilek dilemeden balığı denize bıraktı.\"\n\n<b>Bu metinde serim bölümüne ait cümle hangisidir?</b>",
  ["I", "II", "III", "IV"], "Yer ve kişi tanıtımı.",
  {"B": "Düğüm başlangıcı.", "C": "Gelişme.", "D": "Çözüm."}, "K13 serim cümlesi"))
S.append(t("O", ["öncüllü"], "\"(I) Ali, okulun satranç turnuvasına katılmaya karar verdi. (II) İlk iki maçı kazandı ama üçüncü maçta çok güçlü bir rakiple karşılaştı. (III) Saatlerce süren maçın son hamlesinde rakibinin şahını mat etti. (IV) Turnuvayı kazanan Ali, kupayı satranç öğreten dedesine hediye etti.\"\n\nI. Doruk noktası III numaralı cümledir.\nII. Çözüm IV numaralı cümledir.\nIII. Düğüm I numaralı cümlede başlar.\n\n<b>Numaralanmış yargılardan hangileri doğrudur?</b>",
  ["I ve II", "Yalnız III", "II ve III", "I, II ve III"], "Düğüm II'de (güçlü rakip).",
  {"B": "Bölüm karıştırma.", "C": "Bölüm karıştırma: III yanlış.", "D": "Bölüm karıştırma: III yanlış."}, "K14 doruk-çözüm", sabit_sira=True))
S.append(t("Z", ["uzun şıklı"], "\"Okul bahçemizdeki ağaçlar her yaz kuruyordu. Nedenini araştırdığımızda sulama düzeninin olmadığını öğrendik. Sınıf olarak bir sulama takvimi hazırladık ve her gün iki öğrenci görev aldı. Bu yaz bahçemizdeki ağaçların hiçbiri kurumadı.\"\n\n<b>Bu metnin bölümleri ve işlevleri hangisinde doğru verilmiştir?</b>",
  ["Giriş sorunu tanıtır, gelişme nedeni ve yapılan çalışmayı anlatır, sonuç çalışmanın başarıyla sonuçlandığını gösterir.", "Giriş çözümü verir, gelişme sorunun ortaya çıkışını anlatır, sonuç da ağaçların neden kuruduğunu açıklar.", "Giriş öğrencileri tanıtır, gelişme bahçedeki ağaç türlerini sınıflandırır, sonuç da yeni bir sorunu ortaya koyar.", "Metnin giriş ve sonuç bölümü yoktur; bütün cümleler gelişme bölümünde yer alan ayrıntılardır."], "Sorun → neden ve çözüm → sonuç.",
  {"B": "Sıra hatası.", "C": "Metinde yok.", "D": "Bölüm yok sayma."}, "K15 bölüm-işlev"))
S.append(t("O", ["bağlam"], "\"Bu nedenlerle trafik kurallarına uymak yalnızca kendimizin değil, başkalarının da hayatını korumaktır.\"\n\n<b>Bu cümle bir metnin büyük olasılıkla hangi bölümünde yer alır? Neden?</b>",
  ["Sonuç bölümünde; çünkü önceki açıklamalardan bir yargıya varmaktadır.", "Giriş bölümünde; çünkü konuyu ilk kez tanıtmaktadır.", "Gelişme bölümünde; çünkü bir örnek vermektedir.", "Giriş bölümünde; çünkü kişileri tanıtmaktadır."], "\"Bu nedenlerle\" = sonuç bağlayıcısı.",
  {"B": "Ters yorum: önceye gönderme var.", "C": "Örnek yok.", "D": "Kişi yok."}, "K16 bağlayıcı-sonuç"))
S.append(t("K", ["giriş"], "\"Hiç düşündünüz mü, sabah içtiğiniz bir bardak süt sofranıza gelene kadar hangi yollardan geçer?\"\n\n<b>Bu cümle bir bilgilendirici metnin hangi bölümüne en uygundur?</b>",
  ["Giriş", "Gelişme", "Sonuç", "Ek bilgi kutusu"], "Merak uyandıran soru girişe uygun.",
  {"B": "Bölüm karıştırma.", "C": "Bölüm karıştırma.", "D": "Bölüm karıştırma."}, "K17 giriş soru"))
S.append(t("Z", ["öncüllü"], "\"(I) Kış geldiğinde bazı hayvanlar uzun bir uykuya dalar. (II) Örneğin ayılar, sonbaharda bol bol beslenip yağ depolar. (III) Kirpiler de yaprak yığınlarının altında kış boyunca uyur. (IV) Kısacası kış uykusu, hayvanların soğuk ve kıtlık dönemini atlatma yoludur.\"\n\n<b>Bu metnin gelişme bölümünü oluşturan cümleler hangileridir?</b>",
  ["II ve III", "I ve II", "III ve IV", "I ve IV"], "Örnekler gelişmede.",
  {"B": "I giriş.", "C": "IV sonuç.", "D": "Giriş ve sonuç."}, "K18 gelişme cümleleri", sabit_sira=True))
S.append(t("O", ["sonuç"], "\"Kumbaramda biriken paralarla en sevdiğim kitap setini almak istiyordum. Altı ay boyunca harçlığımın yarısını biriktirdim. Kumbaramı açtığımda param yetmişti ama kitapçıda sınıf arkadaşım Can'ın aynı seti alamadığı için üzgün durduğunu gördüm.\"\n\n<b>Bu öyküye eklenecek en uygun sonuç bölümü hangisidir?</b>",
  ["Seti aldım ve okuduktan sonra Can'a ödünç verdim; birlikte okumak yalnız okumaktan güzeldi.", "Kumbaram kırmızı renkli ve çok güzeldi.", "Kitapçı, okulumuzun karşısındaydı.", "Harçlığımı annem her pazartesi verirdi."], "Düğümü (Can'ın üzüntüsü) çözen bitiş.",
  {"B": "Ayrıntı: çözüm değil.", "C": "Ayrıntı.", "D": "Ayrıntı."}, "K19 sonuç ekleme"))
S.append(t("K", ["metin"], "\"Paragrafın ilk cümlesi konuyu tanıtır; son cümlesi ise düşünceyi bağlar ve okura bir yargı bırakır.\"\n\n<b>Bu bilgiye göre bir paragrafın son cümlesinin görevi hangisidir?</b>",
  ["Düşünceyi bağlayıp bir yargı bildirmek", "Konuyu ilk kez tanıtmak", "Kişileri tanıtmak", "Ayrıntılı örnekler vermek"], "Metinde açıkça verilmiş.",
  {"B": "İlk cümlenin görevi.", "C": "Metinde yok.", "D": "Gelişmenin görevi."}, "K20 cümle görevi"))
O = []
O.append(M("K", "resim", R + D["V09"].strip(),
  [("a", "Üç perdeyi öykünün bölümleriyle eşleştiriniz.", "1 serim, 2 düğüm, 3 çözüm", 6),
   ("b", "2. perdedeki çatışmanın 3. perdede nasıl çözülmüş olabileceğini bir cümleyle yazınız.", "Özür dileme, saksıyı birlikte yeniden dikme vb.", 6)],
  "a ve b doğru: 12 puan.", "a her eşleme 2; b 6.", "Eşleştirme yapılmamış.", **W("V09")))
O.append(M("O", "resim", R + D["V06"].strip(),
  [("a", "Kartları doğru sıraya koyunuz.", "M – L – N – K", 6),
   ("b", "Serim, düğüm ve çözüm bölümlerine ait kartları belirtiniz.", "Serim M; düğüm L–N; çözüm K", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Sıralama yapılmamış.", **W("V06")))
O.append(M("O", "metin", "\"Okul bahçemizdeki ağaçlar her yaz kuruyordu. Nedenini araştırdığımızda sulama düzeninin olmadığını öğrendik. Sınıf olarak bir sulama takvimi hazırladık ve her gün iki öğrenci görev aldı. Bu yaz bahçemizdeki ağaçların hiçbiri kurumadı.\"",
  [("a", "Metnin giriş, gelişme ve sonuç bölümlerini belirtiniz.", "Giriş: 1. cümle · Gelişme: 2-3. cümle · Sonuç: 4. cümle", 6),
   ("b", "Metnin sonuç bölümüne eklenebilecek bir yargı cümlesi yazınız.", "Birlikte sorumluluk alınca sorunlar çözülür vb.", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Bölümler belirlenmemiş."))
O.append(M("Z", "grafik", "Grafikte bir öykünün bölümlerine göre gerilim puanları verilmiştir: serim 2, gelişme 5, doruk 9, düşüş 4, çözüm 1.",
  [("a", "Gerilimin en yüksek ve en düşük olduğu bölümleri yazınız.", "Doruk 9; çözüm 1", 5),
   ("b", "Grafiğin olay dağı şemasına benzemesinin nedenini açıklayınız.", "Gerilim yükselir, doruğa ulaşır ve çözüme doğru iner", 6)],
  "a ve b doğru: 11 puan.", "a 5; b 6.", "Grafik okunamamış.", **W("G02")))
O.append(M("Z", "metin", "Okulunuzda yaşanabilecek bir olayı konu alan kısa bir öykü yazınız. Öykünüzde serim (yer, zaman, kişiler), düğüm (sorun ve gerilimin arttığı an) ve çözüm bölümleri belirgin olsun. Öykünüzün altına her bölümün hangi cümlelerle başlayıp bittiğini yazınız ve öykünüzün olay dağı şemasını çiziniz. Öykünüz en az 10 cümle olsun.",
  [], "Ölçütlerin tamamı: 53 puan.", "Serim 8; düğüm ve doruk 10; çözüm 8; bölümlerin gösterilmesi 6; olay dağı şeması 6; en az 10 cümle 4; yazım-noktalama 8; özgünlük 3.", "Öykü yazılmamış.",
  puan=53, beklenen="Serim, düğüm ve çözümü belirgin, en az 10 cümlelik öykü; bölüm sınırları ve olay dağı şeması.", cevap_mm=120))
bitir(7, K, MET, H, "T7_O16", "Metnin Bölümleri", S, O, kok)
