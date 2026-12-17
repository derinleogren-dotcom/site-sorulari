"""7 · T.O.7.14 · Bilgilendirici metinlerde metin yapıları · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.O.7.14"; MET = "Bilgilendirici metinlerde metin yapılarından hareketle önemli bilgileri belirlemeye yönelik çözümleme yapabilme"
H = "1. Tema · 1-6. hafta · bilgilendirici metin yapıları"
ETIKETLI = {}
TARIF = {
 "V01": "Sebep-sonuç şeması: üç sebep → yorgun öğrenci.", "V02": "Problem-çözüm: kirli sahil / temizleyen gönüllüler.",
 "V03": "Venn şeması: kağnı – kamyon.", "V04": "Mektubun yolculuğu: beş adımlı sıralama.",
 "V05": "Sınıflandırma ağacı: eski ve yeni haberleşme araçları.", "V06": "Bilgilendirici metin sayfa maketi; öğrenci ara başlıkları işaretliyor.",
 "V07": "Tanımlama-örnekleme infografiği: ekran saati ve örnekler, öneri kutusu.", "V08": "Kuşları karşılaştıran tablo maketi.",
 "V09": "Alışkanlık döngüsü: bildirim → telefonu alma → beğeni → bekleme.", "V10": "Türkiye haritasında Karadeniz kıyısından İç Anadolu'ya güzergâh.",
 "G01": "Sütun grafik: deniz çöplerinin türlere göre oranı.", "G02": "Sütun grafik: uyku süresine göre derse odaklanma puanı.",
}
kok, SET, V, W = kur(7, K, TARIF, ETIKETLI)
GK = "/mnt/project-files/gorseller/turkce/7/T.O.7.14/"
bar(GK + "T7_O14_G01.png", ["Plastik", "Cam", "Metal", "Kâğıt", "Diğer"], [60, 12, 10, 8, 10], "Sahilde toplanan çöplerin türlere göre oranı", 70, "Yüzde")
bar(GK + "T7_O14_G02.png", ["6 saat", "7 saat", "8 saat", "9 saat"], [45, 60, 80, 85], "Uyku süresine göre derse odaklanma puanı", 100, "Puan")
R = "Görseli ve metni inceleyiniz.\n\n"
D = {k: "Görselde " + v + "\n\n" for k, v in {
"V01": "bir şema vardır: solda üç kutu (gece ekrana bakılan telefon, saat 1.00, abur cubur paketi) oklarla sağdaki tek kutuya (sınıfta esneyen yorgun öğrenci) bağlanmıştır.",
"V02": "iki kare vardır: 1. karede çöplerle kaplı bir sahil ve poşete dolanmış bir martı; 2. karede aynı sahil temizdir, eldivenli gönüllü öğrenciler çöp torbaları taşımakta, martı serbestçe uçmaktadır.",
"V03": "iki daireli bir karşılaştırma (Venn) şeması vardır: sol dairede kağnı, sağ dairede kamyon; ortadaki kesişim alanı boştur.",
"V04": "soldan sağa oklarla bağlı beş kutu vardır: 1 mektup yazan Zeynep, 2 zarflanmış mektup, 3 posta kutusu, 4 posta kamyonu, 5 mektubu okuyan nine.",
"V05": "bir sınıflandırma ağacı vardır: en üstte haberleşme simgesi; sol dalda telgraf, mektup ve kağnıyla haber; sağ dalda akıllı telefon, bilgisayar ve uydu bulunmaktadır.",
"V06": "bilgilendirici bir metin sayfası vardır: üstte başlık, içinde kırmızıyla belirtilmiş iki ara başlık, sarıyla vurgulanmış kelimeler, sağ üstte bir görsel ve altta yeşil bir bilgi kutusu bulunmaktadır; yanında bir öğrenci kalemle ara başlıkları işaretlemektedir.",
"V07": "bir infografik vardır: ortada kum saati içinde telefon (ekran süresi); çevresinde dört örnek kutusu (oyun oynayan çocuk, sosyal medya kalpleri, video oynatma tuşu, mesaj balonu) ve bir öneri kutusu (yatağın uzağında şarjda bekleyen telefon) bulunmaktadır.",
"V08": "bir tablo vardır: satırlarda martı, serçe ve leylek; sütunlarda kanat açıklığı, yuva yeri ve göç durumu yer almaktadır.",
"V09": "dört kutunun daire biçiminde oklarla bağlandığı bir döngü şeması vardır: bildirim sesi → telefonu eline alma → beğeni → yeniden bekleme → (yeniden) bildirim sesi.",
"V10": "bir Türkiye haritası vardır: Karadeniz kıyısındaki bir noktadan başlayan kesik oklu güzergâh, iç bölgelerdeki dört noktaya uğrayarak orta Anadolu'daki son noktada bitmektedir.",
}.items()}
ILKE = "Bilgilendirici metnin yapısı (sebep-sonuç, problem-çözüm, karşılaştırma, sıralama, sınıflandırma, tanımlama-örnekleme) önemli bilgileri belirlemeye yol gösterir."
def q(z, kal, v, metin, kok_, o, veri, c, mantik, **k):
    return Q(z, ["görselli"] + kal, "resim", R + D[v] + metin + "\n\n" + kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="metin yapısı çözümleme", mantik=mantik, **k, **V(v))
def t(z, kal, kok_, o, veri, c, mantik, **k):
    return Q(z, ["metin"] + kal, "metin", kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="metin yapısı çözümleme", mantik=mantik, **k)
Y = ["Sebep-sonuç", "Problem-çözüm", "Karşılaştırma", "Sıralama", "Sınıflandırma", "Tanımlama-örnekleme"]
S = []
S.append(q("K", ["yapı"], "V01", "\"Gece geç saatlere kadar ekrana bakmak ve yatmadan önce abur cubur yemek uyku düzenini bozar. Bu nedenle öğrenciler sabah derslerde yorgun ve dikkatsiz olur.\"",
  "<b>Şema ve metin hangi metin yapısına örnektir?</b>",
  ["Sebep-sonuç", "Karşılaştırma", "Sıralama", "Sınıflandırma"], "Üç neden → tek sonuç; \"bu nedenle\".",
  {"B": "Yapı karıştırma: iki öge kıyaslanmıyor.", "C": "Yapı karıştırma: adım yok.", "D": "Yapı karıştırma: gruplama yok."}, "K1 sebep-sonuç"))
S.append(q("O", ["yapı"], "V02", "\"Sahillerimizdeki plastik atıklar deniz canlılarına zarar veriyor. Okulumuzun gönüllüleri her ayın ilk cumartesi sahili temizleyerek bu soruna çözüm üretiyor.\"",
  "<b>Metnin yapısı ve bu yapıdaki en önemli iki bilgi hangisinde doğru verilmiştir?</b>",
  ["Problem-çözüm: plastik atıklar / gönüllü temizlik", "Sebep-sonuç: martılar / sahil", "Karşılaştırma: kirli sahil / deniz", "Sıralama: cumartesi / pazar"], "Problem + çözüm ikilisi.",
  {"B": "Yapı karıştırma.", "C": "Yapı karıştırma.", "D": "Metinde yok."}, "K2 problem-çözüm"))
S.append(q("O", ["bağlam"], "V03", "\"Kağnı da kamyon da yük taşımak için kullanılır. Kağnı öküzlerle çekilir ve yavaş ilerler; kamyon ise motorla çalışır ve çok daha hızlıdır.\"",
  "<b>Şemanın ortadaki kesişim alanına metne göre hangisi yazılmalıdır?</b>",
  ["Yük taşımak için kullanılır.", "Motorla çalışır.", "Öküzlerle çekilir.", "Yavaş ilerler."], "Ortak özellik kesişime yazılır.",
  {"B": "Yalnız kamyonun özelliği.", "C": "Yalnız kağnının özelliği.", "D": "Yalnız kağnının özelliği."}, "K3 Venn"))
S.append(q("K", ["sıralama"], "V04", "\"Mektup önce yazılır ve zarflanır. Ardından posta kutusuna atılır. Posta kamyonu mektubu alıcının şehrine götürür; en sonunda mektup alıcıya ulaşır.\"",
  "<b>Metindeki hangi sözcükler sıralama yapısını gösteren ipuçlarıdır?</b>",
  ["önce, ardından, en sonunda", "mektup, zarf, posta", "yazılır, atılır, götürür", "şehrine, alıcıya, kutusuna"], "Zaman sırası bildiren geçiş sözcükleri.",
  {"B": "İpucu karıştırma: konu sözcükleri.", "C": "İpucu karıştırma: eylemler.", "D": "İpucu karıştırma: yer bildirir."}, "K4 sinyal sözcük"))
S.append(q("O", ["öncüllü"], "V05", "\"Haberleşme araçları eski ve yeni olmak üzere ikiye ayrılır. Telgraf, mektup ve ulakla haber eski araçlara; akıllı telefon, bilgisayar ve uydu yeni araçlara örnektir.\"\n\nI. Metin sınıflandırma yapısındadır.\nII. Telgraf yeni haberleşme araçları arasında yer alır.\nIII. Ağacın iki dalı metindeki iki grubu gösterir.",
  "<b>Numaralanmış yargılardan hangileri doğrudur?</b>",
  ["I ve III", "Yalnız II", "II ve III", "I, II ve III"], "Telgraf eski grupta.",
  {"B": "Grup karıştırma.", "C": "Grup karıştırma: II yanlış.", "D": "Grup karıştırma: II yanlış."}, "K5 sınıflandırma", sabit_sira=True))
S.append(q("K", ["okuma stratejisi"], "V06", "",
  "<b>Öğrencinin ara başlıkları işaretlemesi metni okurken ona en çok hangi konuda yardımcı olur?</b>",
  ["Metnin bölümlerini ve her bölümün ana konusunu kolayca belirlemede", "Metindeki yazım yanlışlarını bulmada", "Metnin yazarını öğrenmede", "Metni daha hızlı ezberlemede"], "Ara başlık = bölüm konusu.",
  {"B": "İlgisiz işlev.", "C": "İlgisiz işlev.", "D": "Yanlış amaç."}, "K6 ara başlık"))
S.append(q("O", ["tanımlama"], "V07", "\"Ekran süresi, bir kişinin telefon, tablet ya da bilgisayar ekranına bakarak geçirdiği zamandır. Oyun oynamak, sosyal medyada gezinmek, video izlemek ve mesajlaşmak ekran süresini oluşturur.\"",
  "<b>Metin ve infografik hangi yapıyla oluşturulmuştur?</b>",
  ["Tanımlama-örnekleme", "Problem-çözüm", "Sıralama", "Karşılaştırma"], "Önce tanım, ardından dört örnek.",
  {"B": "Yapı karıştırma: öneri kutusu tek başına yapıyı belirlemez.", "C": "Yapı karıştırma.", "D": "Yapı karıştırma."}, "K7 tanım-örnek"))
S.append(q("Z", ["tablo"], "V08", "\"Martının kanat açıklığı yaklaşık 140 cm'dir; kıyı kayalıklarına yuva yapar ve göç etmez. Serçenin kanat açıklığı 24 cm'dir; çatı aralarına yuva yapar, o da göç etmez. Leyleğin kanat açıklığı 200 cm'yi bulur; bacalara yuva yapar ve göç eder.\"",
  "<b>Metne göre tablodan çıkarılabilecek en önemli bilgi hangisidir?</b>",
  ["Üç kuştan yalnızca leylek göç eder ve en geniş kanat açıklığına sahiptir.", "Martı ve serçe aynı yere yuva yapar.", "Serçe en büyük kuştur.", "Üç kuş da göç eder."], "Leylek: 200 cm, göç eder.",
  {"B": "Metin yanlış okunmuş: kayalık/çatı.", "C": "Metin yanlış okunmuş: 24 cm en küçük.", "D": "Metin yanlış okunmuş."}, "K8 tablo karşılaştırma"))
S.append(q("Z", ["uzun şıklı"], "V09", "\"Bildirim sesi gelir, telefonu elimize alırız. Gördüğümüz beğeni bizi mutlu eder ve yeni bir bildirimi beklemeye başlarız. Böylece döngü kendini tekrar eder.\"",
  "<b>Şemanın döngü biçiminde çizilmesiyle vurgulanan önemli bilgi hangisidir?</b>",
  ["Bu davranışın bir kez başlayınca kendini sürekli tekrarlayarak alışkanlığa dönüştüğü", "Bildirim sesinin telefonun ayarlarından kapatılabileceği ve bunun herkes için zorunlu olduğu", "Beğeni almanın insanları her zaman mutsuz ettiği ve sosyal medyanın tamamen bırakılması gerektiği", "Telefonu elimize almanın yalnızca bildirim geldiğinde gerçekleştiği ve başka hiçbir nedeni olmadığı"], "Döngü oku + \"kendini tekrar eder\".",
  {"B": "Metinde yok.", "C": "Ters yorum: beğeni mutlu ediyor.", "D": "Aşırı genelleme."}, "K9 döngü"))
S.append(q("O", ["harita"], "V10", "\"Millî Mücadele'de cephane, İnebolu limanından karaya çıkarılıp Kastamonu, Çankırı ve Kalecik üzerinden Ankara'ya taşındı.\"",
  "<b>Metin ve haritadaki güzergâh birlikte düşünüldüğünde ilk ve son noktaya hangileri yazılmalıdır?</b>",
  ["İnebolu – Ankara", "Kastamonu – Kalecik", "Ankara – İnebolu", "Çankırı – Ankara"], "Sıralama: İnebolu başlangıç, Ankara son.",
  {"B": "Ara duraklar.", "C": "Sıra ters.", "D": "Başlangıç yanlış."}, "K10 güzergâh"))
S.append(Q("O", ["grafikli", "öncüllü"], "grafik", "Okul gazetesindeki \"Sahillerimizi Kurtaralım\" haberinde şu cümle vardır: \"Sorunun en büyük kaynağı plastiktir; çözüm de plastik tüketimini azaltmaktan geçer.\" Grafikte sahilde toplanan çöplerin türlere göre oranı verilmiştir: plastik %60, cam %12, metal %10, kâğıt %8, diğer %10.\n\nI. Haberdeki problem-çözüm cümlesi grafikteki veriyle desteklenmektedir.\nII. Cam, metal ve kâğıdın toplamı plastikten fazladır.\nIII. Plastik dışındaki atıklar toplamın %40'ıdır.\n\n<b>Numaralanmış yargılardan hangileri doğrudur?</b>",
  ["I ve III", "Yalnız II", "II ve III", "I, II ve III"], "A", ILKE, "60 en büyük; 12+10+8=30 < 60; 100-60=40.", "Doğru cevap A'dır.",
  {"B": "Grafik yanlış okunmuş: 30 < 60.", "C": "Grafik yanlış okunmuş: II yanlış.", "D": "Grafik yanlış okunmuş: II yanlış."}, beceri="grafik-metin", mantik="K11 grafik-problem", sabit_sira=True, **V("G01")))
S.append(Q("Z", ["grafikli", "bağlam"], "grafik", "Bir sağlık dergisindeki metin şöyle başlar: \"Uyku süresi arttıkça derse odaklanma da artar.\" Grafikte uyku süresine göre öğrencilerin derse odaklanma puanları verilmiştir: 6 saat 45, 7 saat 60, 8 saat 80, 9 saat 85.\n\n<b>Grafiğe göre metnin bu sebep-sonuç cümlesine eklenebilecek en doğru bilgi hangisidir?</b>",
  ["8 saatten sonra uykunun odaklanmaya katkısı azalarak sürmektedir.", "9 saat uyuyanlar 6 saat uyuyanların iki katı puan almıştır.", "7 saat uyuyanlar en yüksek puanı almıştır.", "Uyku süresi odaklanmayı etkilememektedir."], "A", ILKE, "Artışlar 15, 20, 5; 85 < 90.", "Doğru cevap A'dır.",
  {"B": "Hesap hatası: 85 < 90.", "C": "Grafik yanlış okunmuş.", "D": "Ters yorum."}, beceri="grafik-metin", mantik="K12 grafik-sebep", **V("G02")))
S.append(t("K", ["yapı"], "\"Volkanlar, yer kabuğundaki çatlaklardan magmanın yeryüzüne çıkmasıyla oluşur. Etna, Vezüv ve ülkemizdeki Erciyes bunlara örnektir.\"\n\n<b>Bu metnin yapısı hangisidir?</b>",
  ["Tanımlama-örnekleme", "Problem-çözüm", "Karşılaştırma", "Sıralama"], "Tanım + üç örnek.",
  {"B": "Yapı karıştırma.", "C": "Yapı karıştırma.", "D": "Yapı karıştırma."}, "K13 yapı-metin"))
S.append(t("O", ["bağlam"], "\"Arılar, çiçekten çiçeğe konarak bitkilerin tozlaşmasını sağlar. ________ arı sayısındaki azalma, meyve ve sebze üretimini de doğrudan azaltır.\"\n\n<b>Boş bırakılan yere metnin sebep-sonuç yapısına uygun olarak hangisi getirilmelidir?</b>",
  ["Bu nedenle", "Öte yandan", "Örneğin", "İlk olarak"], "Sonuç bildiren bağlayıcı.",
  {"B": "Karşıtlık bildirir.", "C": "Örnekleme bildirir.", "D": "Sıralama bildirir."}, "K14 bağlayıcı"))
S.append(t("Z", ["öncüllü"], "\"Kutup ayısı ile boz ayı aynı aileden gelir. Kutup ayısının kürkü beyazdır ve buzullarda yaşar; boz ayının kürkü kahverengidir ve ormanlarda yaşar. İkisi de çok iyi koku alır.\"\n\nI. Metin karşılaştırma yapısındadır.\nII. Ortak özellik olarak koku alma yeteneği verilmiştir.\nIII. Metinde iki ayının beslenme biçimleri karşılaştırılmıştır.\n\n<b>Numaralanmış yargılardan hangileri doğrudur?</b>",
  ["I ve II", "Yalnız III", "II ve III", "I, II ve III"], "Beslenme yok.",
  {"B": "Metinde yok.", "C": "Metinde yok: III.", "D": "Metinde yok: III."}, "K15 karşılaştırma öncül", sabit_sira=True))
S.append(t("O", ["uzun şıklı"], "\"Okul bahçemizde yağmur suyu boşa akıp gidiyordu. Bu sorunu çözmek için çatı oluklarının altına büyük depolar yerleştirdik. Toplanan suyla artık okul bahçesindeki çiçekleri suluyoruz.\"\n\n<b>Bu metnin yapısı ve bölümleri hangisinde doğru eşleştirilmiştir?</b>",
  ["Problem-çözüm: sorun yağmur suyunun boşa akması, çözüm oluk altına depo yerleştirilmesi, sonuç suyun bahçede kullanılması", "Karşılaştırma: yağmur suyu ile musluk suyu fiyat, temizlik ve kullanım alanı bakımından kıyaslanmış", "Sınıflandırma: okul bahçesindeki bitkiler suya ihtiyaçlarına göre üç gruba ayrılmış ve örneklendirilmiş", "Tanımlama-örnekleme: yağmur suyunun nasıl oluştuğu tanımlanmış ve farklı ülkelerden örnekler verilmiş"], "Sorun → çözüm → sonuç.",
  {"B": "Metinde yok.", "C": "Metinde yok.", "D": "Metinde yok."}, "K16 yapı bölümleri"))
S.append(t("K", ["sıralama"], "\"Fidan dikerken önce uygun bir yer seçilir. Ardından fidanın kökünden biraz büyük bir çukur kazılır. Fidan çukura yerleştirilip toprakla örtülür. En son can suyu verilir.\"\n\n<b>Metne göre üçüncü adım hangisidir?</b>",
  ["Fidanın çukura yerleştirilip toprakla örtülmesi", "Can suyu verilmesi", "Çukur kazılması", "Yer seçilmesi"], "Yer → çukur → yerleştirme → su.",
  {"B": "Sıra hatası: dördüncü.", "C": "Sıra hatası: ikinci.", "D": "Sıra hatası: birinci."}, "K17 adım"))
S.append(t("O", ["önemli bilgi"], "\"Türk kahvesi, 16. yüzyılda İstanbul'a gelmiştir. Kendine özgü pişirme yöntemi ve kültürel önemi nedeniyle 2013'te UNESCO Somut Olmayan Kültürel Miras Listesi'ne alınmıştır. Kahvenin yanında genellikle su ve lokum ikram edilir.\"\n\n<b>Bu metne konulabilecek ara başlıklar için en önemli bilgi hangisidir?</b>",
  ["Türk kahvesinin UNESCO listesine alınması", "Kahvenin yanında lokum ikram edilmesi", "Kahvenin su ile sunulması", "İstanbul'un büyük bir şehir olması"], "Metnin ana bilgisi: tarih + UNESCO.",
  {"B": "Ayrıntı.", "C": "Ayrıntı.", "D": "Metinde yok."}, "K18 ayrıntı-önemli"))
S.append(t("Z", ["yapı"], "\"Depremler oluş nedenlerine göre üçe ayrılır: Yer kabuğundaki kırılmalarla oluşan tektonik depremler, yanardağ patlamalarıyla oluşan volkanik depremler ve yer altındaki boşlukların çökmesiyle oluşan çöküntü depremleri.\"\n\n<b>Bu metin bir şemaya dönüştürülmek istenirse en uygun şema hangisi olur?</b>",
  ["Bir ana kutudan üç dala ayrılan sınıflandırma ağacı", "İki daireli Venn şeması", "Daire biçimli döngü şeması", "Soldan sağa beş adımlı akış şeması"], "Üç türe ayırma = sınıflandırma.",
  {"B": "Karşılaştırma şeması.", "C": "Döngü şeması.", "D": "Sıralama şeması."}, "K19 şema seçimi"))
S.append(t("O", ["bağlam"], "\"Eskiden haberleşme günler, hatta haftalar sürerdi; mektuplar atlı ulaklarla taşınırdı. Bugün ise bir mesaj, saniyeler içinde dünyanın öbür ucuna ulaşabiliyor.\"\n\n<b>Bu metinde karşılaştırmayı gösteren ipucu sözcükler hangileridir?</b>",
  ["Eskiden – Bugün ise", "Haberleşme – mesaj", "Günler – haftalar", "Mektuplar – ulaklar"], "Zıt zaman göstergeleri.",
  {"B": "Konu sözcükleri.", "C": "Aynı tarafın ögeleri.", "D": "Aynı tarafın ögeleri."}, "K20 karşılaştırma ipucu"))
O = []
O.append(M("K", "resim", R + D["V03"].strip() + "\n\n\"Kağnı da kamyon da yük taşımak için kullanılır. Kağnı öküzlerle çekilir ve yavaş ilerler; kamyon ise motorla çalışır ve çok daha hızlıdır.\"",
  [("a", "Venn şemasının üç bölümüne metindeki bilgileri yazınız.", "Kağnı: öküz, yavaş · Kamyon: motor, hızlı · Ortak: yük taşır", 6),
   ("b", "Metnin yapısını ve bunu gösteren bir ipucu sözcüğü yazınız.", "Karşılaştırma; \"ise\" / \"da ... da\"", 6)],
  "a ve b doğru: 12 puan.", "a 6; b yapı 3, ipucu 3.", "Şema doldurulmamış.", **W("V03")))
O.append(M("O", "resim", R + D["V04"].strip(),
  [("a", "Şemadaki adımları sıralama sözcükleri kullanarak tek paragrafta yazınız.", "Önce..., ardından..., sonra..., en sonunda...", 6),
   ("b", "Kullandığınız sıralama sözcüklerini yazınız.", "En az üç sıralama sözcüğü", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Sıralama yapılmamış.", **W("V04")))
O.append(M("O", "resim", R + D["V02"].strip(),
  [("a", "Görseldeki problemi ve çözümü birer cümleyle yazınız.", "Problem: sahil çöplerle kirleniyor, canlılar zarar görüyor · Çözüm: gönüllü temizlik", 6),
   ("b", "Çözüme ek olarak bir öneri daha yazınız.", "Plastik tüketimini azaltmak, çöp kutusu koymak vb.", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Problem belirlenmemiş.", **W("V02")))
O.append(M("Z", "metin", "\"Depremler oluş nedenlerine göre üçe ayrılır: Yer kabuğundaki kırılmalarla oluşan tektonik depremler, yanardağ patlamalarıyla oluşan volkanik depremler ve yer altındaki boşlukların çökmesiyle oluşan çöküntü depremleri.\"",
  [("a", "Metindeki bilgileri bir sınıflandırma ağacı biçiminde gösteriniz.", "Deprem → tektonik / volkanik / çöküntü (nedenleriyle)", 5),
   ("b", "Metne uygun bir ara başlık yazınız.", "Oluş Nedenlerine Göre Deprem Türleri", 6)],
  "a ve b doğru: 11 puan.", "a 5; b 6.", "Şema çizilmemiş."))
O.append(M("Z", "metin", "Seçtiğiniz bir konuda (ör. sağlıklı uyku, geri dönüşüm, haberleşmenin tarihi) bilgilendirici bir metin yazınız. Metninizde en az iki farklı metin yapısı (sebep-sonuç, problem-çözüm, karşılaştırma, sıralama, sınıflandırma, tanımlama-örnekleme) kullanınız ve her yapıyı uygun ipucu sözcüklerle belirginleştiriniz. Metninize bir başlık ve en az iki ara başlık koyunuz. Metnin altına hangi yapıları nerede kullandığınızı yazınız. Metniniz en az 8 cümle olsun.",
  [], "Ölçütlerin tamamı: 53 puan.", "İki metin yapısının doğru kullanımı (her biri 10) 20; ipucu sözcükler 6; başlık ve ara başlıklar 6; yapıların gösterilmesi 6; bilgi doğruluğu 4; en az 8 cümle 3; yazım-noktalama 8.", "Metin yazılmamış.",
  puan=53, beklenen="İki metin yapısını ipucu sözcüklerle kullanan, başlıklı ve ara başlıklı en az 8 cümlelik bilgilendirici metin.", cevap_mm=120))
bitir(7, K, MET, H, "T7_O14", "Bilgilendirici Metin Yapıları", S, O, kok)
