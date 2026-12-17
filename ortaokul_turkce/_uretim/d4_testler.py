"""T.D.5.4 · Dinlediğinde/izlediğinde geçen anlamını bilmediği söz varlığı unsurlarının anlamını tahmin edebilme · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.D.5.4"; MET = "Dinlediğinde/izlediğinde geçen anlamını bilmediği söz varlığı unsurlarının anlamını tahmin edebilme"
H = "1. Tema Oyun Dünyası · 1-6. hafta · dinlediğindeki bilinmeyen sözcüğün anlamını tahmin"
GK = "/mnt/project-files/gorseller/turkce/5/T.D.5.4/"
ETIKETLI = {}
TARIF = {
 "V01": "Televizyonda belgesel karesi: tepesinden duman yükselen dağ, yamacından akan turuncu lav.",
 "V02": "Gece kayalıktaki deniz fenerinden uzanan geniş ışık şeridi; denizde yük gemisi.",
 "V03": "Tablette şehirde yoğun yağmur; şemsiyeli kız ve adam; yerde su birikintileri.",
 "V04": "Televizyonda karlı dağın yamacından kayan büyük kar kütlesi ve kar bulutu; altta kayak çubukları.",
 "V05": "Projeksiyonda taş yapının büyük kapısına gelen yüklü öküz arabaları kafilesi.",
 "V06": "Gece dağ tepesinde kubbesi açık gözlem binası, kubbeden uzanan teleskop; gökte yıldızlar ve ay.",
 "G01": "Sütun grafik: 5-E sınıfının bilinmeyen sözcüğün anlamını tahmin ederken yararlandığı ipucu: cümledeki sözcükler 10, görüntü 8, sözcüğün kökü 4, konuşmacının ses tonu 2.",
}
kok, SET, V, W = kur(5, K, TARIF, ETIKETLI)
bar(GK + "T5_D4_G01.png", ["Cümledeki sözcükler", "Görüntü", "Sözcüğün kökü", "Ses tonu"], [10, 8, 4, 2], "Bilinmeyen sözcüğün anlamını tahmin ederken yararlanılan ipucu", 12, "Öğrenci sayısı")
R = "Resmi inceleyiniz.\n\n"
G1 = "5-E sınıfındaki 24 öğrenciye, izledikleri bir belgeselde anlamını bilmedikleri sözcüklerin anlamını tahmin ederken en çok hangi ipucundan yararlandıkları soruldu; her öğrenci tek bir ipucu seçti. Sonuçlar grafikte verilmiştir."
def B(c): return R + "Belgeselde anlatıcı şöyle diyor: \"" + c + "\"\n\n"
S = []
S.append(Q("K", ["görselli", "metin", "sözcük anlamı"], "resim", B("Dağın tepesinden yükselen dumanların ardından kızgın lav, yamaçlardan aşağı akmaya başladı.") + "<b>Anlatıcının konuşmasındaki \"lav\" sözcüğünün anlamı aşağıdakilerden hangisidir?</b>",
  ["Yanardağdan dışarı akan, erimiş kızgın kaya", "Dağın tepesindeki kar", "Yağmurdan sonra oluşan çamur", "Dağın eteğindeki orman"], "A", "Bilinmeyen sözcüğün anlamı, cümledeki ve görüntüdeki ipuçlarından tahmin edilir.", "\"Kızgın\", \"akmaya başladı\" ve karedeki turuncu akıntı ipuçlarıdır.", "Doğru cevap A'dır.",
  {"B": "Grafik okuma hatası: karede kar yoktur.", "C": "Karıştırılan kavram: çamur kızgın değildir.", "D": "Grafik okuma hatası: orman yoktur."}, beceri="görüntüden anlam", mantik="K2 belirleme", **V("V01")))
S.append(Q("O", ["görselli", "metin", "bağlamdan anlam"], "resim", B("Yanardağ, dumanla birlikte havaya kızgın taş parçaları püskürttü.") + "<b>\"Püskürtmek\" sözcüğünün bu cümledeki anlamı hangisidir?</b>",
  ["Bir şeyi güçlü bir şekilde dışarı fırlatmak", "Bir şeyi yavaşça içine çekmek", "Bir şeyi soğutup dondurmak", "Bir şeyi parçalara ayırıp saklamak"], "A", "Eylemin anlamı, eylemi yapanın ve sonucunun görüntüsünden tahmin edilir.", "Yanardağ taşları \"havaya\" gönderiyor; bu, güçle dışarı atmaktır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: dışarı değil içeri yöndür.", "C": "Ters ilişki: kızgın taşlar söz konusudur.", "D": "Doğru ama ilgisiz: cümlede saklama yoktur."}, beceri="bağlamdan anlam", mantik="K9 bağlam", **V("V01")))
S.append(Q("K", ["görselli", "metin", "sözcük anlamı"], "resim", B("Kayalıktaki fenerden çıkan ışık huzmesi, karanlıkta ilerleyen gemiye yol gösterdi.") + "<b>\"Huzme\" sözcüğünün anlamı aşağıdakilerden hangisidir?</b>",
  ["Bir kaynaktan çıkıp uzanan ışık demeti", "Geminin dümeni", "Kayalıkta yaşayan bir kuş", "Denizdeki dalga"], "A", "Görüntüdeki ipucu, sözcüğün neyi karşıladığını gösterir.", "Fenerden gemiye uzanan geniş ışık şeridi huzmedir.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: cümlede ışıktan söz edilir.", "C": "Grafik okuma hatası: kuş yoktur.", "D": "Karıştırılan kavram: dalga ışık değildir."}, beceri="görüntüden anlam", mantik="K4 çıkarım", **V("V02")))
S.append(Q("O", ["görselli", "metin", "ipucu"], "resim", B("Kayalıktaki fenerden çıkan ışık huzmesi, karanlıkta ilerleyen gemiye yol gösterdi.") + "<b>\"Huzme\" sözcüğünün anlamını tahmin etmede en çok yardımcı olan ipucu hangisidir?</b>",
  ["Fenerden gemiye doğru uzanan ışık şeridi", "Gemideki yüklerin renkleri", "Kayalığın biçimi", "Gökyüzündeki yıldızlar"], "A", "Tahminde sözcükle doğrudan ilişkili ipucu seçilir.", "Cümlede huzme \"ışık\" ile birlikte geçer; karede ışık şeridi vardır.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: ışıkla ilgisi yoktur.", "C": "Doğru ama ilgisiz: ışıkla ilgisi yoktur.", "D": "Doğru ama ilgisiz: ışığın kaynağı değildir."}, beceri="ipucu seçme", mantik="K4b ipucu", **V("V02")))
S.append(Q("K", ["görselli", "metin", "sözcük anlamı"], "resim", B("Öğleden sonra bastıran sağanak, kısa sürede sokaklarda su birikintileri oluşturdu.") + "<b>\"Sağanak\" sözcüğünün anlamı aşağıdakilerden hangisidir?</b>",
  ["Kısa sürede çok yoğun yağan yağmur", "Hafif hafif esen rüzgâr", "Yerdeki kuru yapraklar", "Güneşli ve sıcak hava"], "A", "Sözcüğün sonucuna ilişkin bilgiler anlam tahmini sağlar.", "\"Kısa sürede su birikintileri\" ve karedeki yoğun yağmur ipucudur.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: rüzgâr birikinti oluşturmaz.", "C": "Grafik okuma hatası: yaprak yoktur.", "D": "Ters ilişki: yağmurlu havadır."}, beceri="bağlamdan anlam", mantik="K9b sonuç ipucu", **V("V03")))
S.append(Q("O", ["görselli", "metin", "olumsuz"], "resim", B("Öğleden sonra bastıran sağanak, kısa sürede sokaklarda su birikintileri oluşturdu.") + "<b>\"Sağanak\" sözcüğünün anlamını tahmin etmede aşağıdakilerden hangisi <u>ipucu olamaz</u>?</b>",
  ["Binaların çatı renkleri", "Açılmış şemsiyeler", "Yerdeki su birikintileri", "Yoğun yağmur çizgileri"], "A", "Tahminde anlamla ilişkili ipuçları kullanılır.", "Çatı renkleri yağmurla ilgili bilgi vermez.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: yağmuru gösterir.", "C": "Ters ilişki: yoğun yağmuru gösterir.", "D": "Ters ilişki: doğrudan yağmuru gösterir."}, beceri="ipucu ayırt etme", mantik="K3 olumsuz", **V("V03")))
S.append(Q("K", ["görselli", "metin", "tanım"], "resim", B("Dağın yamacından kopan çığ, kayak pistini tamamen kapattı.") + "<b>\"Çığ\" sözcüğünün anlamı aşağıdakilerden hangisidir?</b>",
  ["Dağın yamacından kopup hızla kayan büyük kar kütlesi", "Dağın tepesinde esen sert rüzgâr", "Kayak yapan kişilerin kullandığı araç", "Dağda yaşayan büyük bir hayvan"], "A", "Görüntü ve cümledeki \"kopan\", \"kapattı\" sözcükleri anlamı gösterir.", "Karede yamaçtan kayan büyük kar kütlesi vardır.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: rüzgâr pisti kapatmaz.", "C": "Karıştırılan kavram: kayak çubuğudur.", "D": "Grafik okuma hatası: hayvan yoktur."}, beceri="görüntüden anlam", mantik="K10 tanım", **V("V04")))
S.append(Q("O", ["görselli", "metin", "aktarım"], "resim", B("Dağın yamacından kopan çığ, kayak pistini tamamen kapattı.") + "<b>\"Çığ\" sözcüğü aşağıdaki cümlelerin hangisinde belgeseldeki anlamıyla kullanılmıştır?</b>",
  ["Yoğun kar yağışından sonra dağcılar çığ tehlikesine karşı uyarıldı.", "Okul kermesine gelenlerin sayısı çığ gibi büyüdü.", "Hediye paketleri çığ gibi birikti.", "Kitaba olan ilgi çığ gibi arttı."], "A", "Sözcüğün anlamı yeni cümlelerde sınanır.", "A'da kar kütlesi anlamındadır; diğerlerinde \"hızla artmak\" anlamında benzetmedir.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: hızla artma anlamıdır.", "C": "Karıştırılan kavram: hızla artma anlamıdır.", "D": "Karıştırılan kavram: hızla artma anlamıdır."}, beceri="anlamı yeni cümlede sınama", mantik="K7b uygulama", **V("V04")))
S.append(Q("K", ["görselli", "metin", "kavram"], "resim", B("Yüklü kervan, akşam olmadan kervansaraya ulaştı.") + "<b>\"Kervan\" sözcüğünün anlamı aşağıdakilerden hangisidir?</b>",
  ["Yük taşıyan, birlikte yolculuk eden hayvan ve araç kafilesi", "Yolun kenarındaki büyük ağaç", "Taşlardan yapılmış duvar", "Gece yolculara ışık veren fener"], "A", "Görüntüdeki topluluk, sözcüğün karşıladığı kavramı gösterir.", "Karede yüklü öküz arabaları sıra hâlinde ilerliyor.", "Doğru cevap A'dır.",
  {"B": "Grafik okuma hatası: ağaç yoktur.", "C": "Karıştırılan kavram: yapının parçasıdır.", "D": "Grafik okuma hatası: fener yoktur."}, beceri="görüntüden anlam", mantik="K11 kavram", **V("V05")))
S.append(Q("O", ["görselli", "metin", "sözcük yapısı"], "resim", B("Yüklü kervan, akşam olmadan kervansaraya ulaştı.") + "<b>Görüntü ve cümle birlikte düşünüldüğünde \"kervansaray\" sözcüğünün anlamı hangisidir?</b>",
  ["Yolculuk eden kervanların konakladığı büyük yapı", "Kervanın taşıdığı yükler", "Kervanı süren kişi", "Kervanın geçtiği dağ yolu"], "A", "Sözcüğün içindeki bilinen parça da anlam tahmini sağlar.", "\"Kervan\" + \"saray\": kervanın ulaştığı büyük taş yapı.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: yapı değildir.", "C": "Karıştırılan kavram: kişi değildir.", "D": "Karıştırılan kavram: yol değildir."}, beceri="sözcük parçasından anlam", mantik="K5 özellik", **V("V05")))
S.append(Q("K", ["görselli", "metin", "eş anlam"], "resim", B("Gece boyunca rasathanedeki bilim insanları gök cisimlerini gözlemledi.") + "<b>\"Rasathane\" sözcüğü yerine aşağıdakilerden hangisi kullanılabilir?</b>",
  ["Gözlemevi", "Hastane", "Kütüphane", "Müze"], "A", "Tahmin edilen anlam, eş anlamlı sözcükle sınanabilir.", "Gök cisimlerini gözlemlemek için teleskoplu bina gözlemevidir.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: gözlem yapılmaz.", "C": "Doğru ama ilgisiz: gözlem yapılmaz.", "D": "Doğru ama ilgisiz: gözlem yapılmaz."}, beceri="eş anlamla sınama", mantik="K8 eş anlam", **V("V06")))
S.append(Q("O", ["görselli", "metin", "görsel ipucu"], "resim", B("Gece boyunca rasathanedeki bilim insanları gök cisimlerini gözlemledi.") + "<b>Görüntüdeki hangi ayrıntı \"rasathane\" sözcüğünün anlamını tahmin etmeyi en çok kolaylaştırır?</b>",
  ["Açık kubbeden gökyüzüne uzanan teleskop", "Binanın dağ tepesinde olması", "Gökyüzündeki ay", "Binanın beyaz rengi"], "A", "Yapının işlevini gösteren ayrıntı, anlamı ele verir.", "Teleskop, gök cisimlerinin gözlendiğini gösterir.", "Doğru cevap A'dır.",
  {"B": "Eksik adım: işlevi göstermez.", "C": "Eksik adım: yalnızca gözlenen bir cisimdir.", "D": "Doğru ama ilgisiz: renk işlevi göstermez."}, beceri="görsel ipucu", mantik="K12b şema okuma", **V("V06")))
S.append(Q("K", ["grafikli", "metin", "veri"], "grafik", G1 + "\n\n<b>Grafiğe göre en az yararlanılan ipucu hangisidir?</b>",
  ["Ses tonu", "Cümledeki sözcükler", "Görüntü", "Sözcüğün kökü"], "A", "En kısa sütun en az tercihi gösterir.", "Ses tonu 2 ile en kısadır.", "Doğru cevap A'dır.",
  {"B": "Grafik okuma hatası: en çoktur.", "C": "Grafik okuma hatası: 8'dir.", "D": "Grafik okuma hatası: 4'tür."}, beceri="grafik okuma", mantik="K12 grafik", **V("G01")))
S.append(Q("O", ["grafikli", "metin", "hesap"], "grafik", G1 + "\n\n<b>Cümledeki sözcüklerden ve görüntüden yararlanan öğrenci sayısı toplam kaçtır?</b>",
  ["18", "12", "14", "10"], "A", "İki sütunun değeri toplanır.", "10 + 8 = 18", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: başka sütunların toplamıdır.", "C": "Karıştırılan kavram: cümle ve kök toplamıdır.", "D": "Eksik adım: tek sütundur."}, beceri="grafik hesap", mantik="K15 hesap", **V("G01")))
S.append(Q("Z", ["grafikli", "metin", "öncüllü"], "grafik", G1 + "\n\nI. Görüntüden yararlananlar, sözcüğün kökünden yararlananların iki katıdır.\nII. Öğrencilerin yarısından fazlası cümledeki sözcüklerden yararlanmıştır.\nIII. Ses tonundan yararlananlar, en az yararlanılan gruptur.\n\n<b>Hangileri grafikle desteklenir?</b>",
  ["I ve III", "Yalnız I", "I ve II", "II ve III"], "A", "Yargılar grafik değerleriyle sınanır.", "8 = 2 × 4 (I doğru). 10 < 12 (II yanlış). Ses tonu 2 ile en azdır (III doğru).", "Doğru olanlar I ve III'tür.",
  {"B": "Eksik adım: III de doğrudur.", "C": "Aşırı genelleme: II yanlıştır.", "D": "Aşırı genelleme: II yanlıştır."}, beceri="grafik yorumu", mantik="K1 öncüllü", sabit_sira=True, **V("G01")))
S.append(Q("Z", ["metin", "bağlam", "uzun şıklı"], "metin", "Radyodaki bir programda sunucu şöyle diyor: \"Fırtına dinince limana sığınan balıkçılar, teknelerini yeniden denize açtı.\" Ali \"sığınmak\" sözcüğünün anlamını bilmiyor.\n\n<b>Ali'nin hangi düşüncesi, sözcüğün anlamını dinlediğinden hareketle doğru tahmin ettiğini gösterir?</b>",
  ["\"Fırtına varken balıkçılar limana gitmiş, fırtına dinince denize açılmışlar; demek ki sığınmak, tehlikeden korunmak için bir yere girmek demek.\"", "\"Sığınmak sözcüğü kulağa yumuşak geliyor; o hâlde uyumak anlamına gelmeli.\"", "\"Balıkçılar balık tutar; sığınmak da balık tutmak demek olmalı.\"", "\"Sunucu bu sözcüğü hızlı söyledi; önemli bir sözcük olamaz, anlamını düşünmeme gerek yok.\""], "A", "Anlam, cümledeki olayların sırasından ve ilişkisinden tahmin edilir.", "Fırtına (tehlike) ve liman (korunaklı yer) ipuçları birlikte kullanılmıştır.", "Doğru cevap A'dır.",
  {"B": "Eksik adım: cümledeki ipuçları kullanılmamıştır.", "C": "Aşırı genelleme: balıkçının işi sözcüğün anlamı değildir.", "D": "Ters ilişki: tahmin yapılmamıştır."}, beceri="bağlamdan tahmin", mantik="K5b gerekçe"))
S.append(Q("O", ["metin", "olumsuz", "dayanaksız tahmin"], "metin", "Bir belgeselde şu cümle geçiyor: \"Ani bastıran sağanak yüzünden piknikçiler ağaçların altına koştu.\" Dört öğrenci \"sağanak\" sözcüğünün anlamını tahmin etti:\n\nEge: Birden başlayan güçlü yağmur.\nNil: İnsanları ıslatan yoğun yağış.\nBerk: Piknikte yenen bir yiyecek.\nAda: Kısa sürede çok yağan yağmur.\n\n<b>Hangi öğrencinin tahmini cümledeki ipuçlarıyla <u>desteklenmez</u>?</b>",
  ["Berk", "Ege", "Nil", "Ada"], "A", "Tahmin, cümledeki ipuçlarıyla tutarlı olmalıdır.", "\"Ani bastıran\" ve \"ağaçların altına koştu\", yağmuru düşündürür; yiyecek anlamı ipuçlarına uymaz.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: ipuçlarına uygundur.", "C": "Ters ilişki: ipuçlarına uygundur.", "D": "Ters ilişki: ipuçlarına uygundur."}, beceri="dayanaksız tahmin", mantik="K3b yanlış seçim", baglam=False))
S.append(Q("O", ["metin", "sıralama", "süreç"], "metin", "Ece, izlediği bir videoda anlamını bilmediği bir sözcükle karşılaştı. İzlediği adımlar karışık verilmiştir:\n1. Tahmin ettiği anlamı cümlede sözcüğün yerine koyarak dener.\n2. Anlamını bilmediği sözcüğü fark eder.\n3. Sözcüğün geçtiği cümleye ve görüntüye bakarak ipuçlarını bulur.\n4. İpuçlarından hareketle sözcüğün anlamını tahmin eder.\n\n<b>Doğru sıralama hangisidir?</b>",
  ["2 - 3 - 4 - 1", "3 - 2 - 4 - 1", "2 - 4 - 3 - 1", "2 - 3 - 1 - 4"], "A", "Fark etme, ipucu bulma, tahmin ve sınama sırası izlenir.", "Fark etme (2), ipucu (3), tahmin (4), sınama (1).", "Doğru cevap A'dır.",
  {"B": "Eksik adım: önce sözcük fark edilir.", "C": "Eksik adım: tahmin ipuçlarından sonra gelir.", "D": "Ters ilişki: sınama tahminden sonra yapılır."}, beceri="tahmin süreci", mantik="K14 sıralama", baglam=False))
S.append(Q("K", ["metin", "düzeltme", "yanlış düşünce"], "metin", "Kaan şöyle diyor: \"Dinlediğim bir konuşmada anlamını bilmediğim bir sözcük geçince dinlemeyi bırakırım.\"\n\n<b>Kaan'ın düşüncesi hangi biçimde düzeltilirse doğru olur?</b>",
  ["\"Anlamını bilmediğim bir sözcük geçince dinlemeyi sürdürür, sözcüğün anlamını ipuçlarından tahmin ederim.\"", "\"Anlamını bilmediğim sözcükleri hiç önemsemem.\"", "\"Konuşmayı yalnızca bildiğim sözcükler varsa dinlerim.\"", "\"Anlamını bilmediğim sözcük geçince konuşmacıyı susturup sorarım.\""], "A", "Bilinmeyen sözcük, dinlemeyi bırakmadan ipuçlarıyla tahmin edilir.", "A hem dinlemeyi sürdürmeyi hem tahmin etmeyi içerir.", "Doğru cevap A'dır.",
  {"B": "Eksik adım: anlam tahmin edilmez.", "C": "Ters ilişki: dinlemeyi sınırlar.", "D": "Ters ilişki: konuşmayı böler."}, beceri="tahmin tutumu", mantik="Tip3d düzeltme", baglam=False))
S.append(Q("O", ["metin", "öncüllü", "kural"], "metin", "I. Bilinmeyen bir sözcüğün anlamı, sözcüğün geçtiği cümledeki ipuçlarından tahmin edilebilir.\nII. Tahmin edilen anlam her zaman kesin olarak doğrudur.\nIII. Tahmin edilen anlam sonradan sözlükten kontrol edilebilir.\n\n<b>Hangileri doğrudur?</b>",
  ["I ve III", "Yalnız I", "I ve II", "II ve III"], "A", "Tahmin ipuçlarına dayanır ve doğrulanabilir.", "I ve III doğrudur; tahmin yanlış da çıkabileceği için II yanlıştır.", "Doğru olanlar I ve III'tür.",
  {"B": "Eksik adım: III de doğrudur.", "C": "Aşırı genelleme: II yanlıştır.", "D": "Aşırı genelleme: II yanlıştır."}, beceri="tahmin bilgisi", mantik="K1b öncüllü", sabit_sira=True, baglam=False))

O = []
O.append(M("K", "resim", B("Dağın tepesinden yükselen dumanların ardından kızgın lav, yamaçlardan aşağı akmaya başladı."),
  [("a", "\"Lav\" sözcüğünün anlamını tahmin ederek yazınız.", "Yanardağdan akan erimiş, kızgın kaya", 6),
   ("b", "Tahmininizde yararlandığınız biri cümleden, biri görüntüden iki ipucu yazınız.", "Cümle: kızgın, akmaya başladı · Görüntü: turuncu akıntı, duman", 6)],
  "a ve b doğru: 12 puan.", "a 6; b'de her ipucu 3 puan.", "Anlam tahmin edilememiş.", **W("V01")))
O.append(M("O", "resim", B("Dağın yamacından kopan çığ, kayak pistini tamamen kapattı."),
  [("a", "\"Çığ\" sözcüğünün anlamını tahmin ederek yazınız.", "Dağın yamacından kopup kayan büyük kar kütlesi", 6),
   ("b", "\"Çığ\" sözcüğünü bu anlamıyla kullanarak bir cümle yazınız.", "Örnek: Kar yağışından sonra çığ tehlikesi nedeniyle yol kapatıldı.", 6)],
  "a ve b doğru: 12 puan.", "a 6; b'de anlama uygun kullanım 6 puan.", "Anlam tahmin edilememiş.", **W("V04")))
O.append(M("O", "grafik", G1,
  [("a", "En çok ve en az yararlanılan ipucunu sayılarıyla yazınız.", "En çok: cümledeki sözcükler (10) · En az: ses tonu (2)", 6),
   ("b", "Bir belgeselde görüntünün sözcük anlamını tahmin etmede nasıl yardımcı olduğunu bir örnekle açıklayınız.", "Örnek: \"Huzme\" denirken ekranda fenerden çıkan ışık şeridi görülür; sözcüğün ışık demeti olduğu anlaşılır.", 6)],
  "a ve b doğru: 12 puan.", "a'da her bilgi 3; b'de açıklama 3, örnek 3 puan.", "Grafik okunamamış.", **W("G01")))
O.append(M("Z", "resim", B("Yüklü kervan, akşam olmadan kervansaraya ulaştı."),
  [("a", "\"Kervan\" ve \"kervansaray\" sözcüklerinin anlamlarını tahmin ederek yazınız.", "Kervan: yük taşıyan hayvan/araç kafilesi · Kervansaray: kervanların konakladığı büyük yapı", 5),
   ("b", "\"Kervansaray\" sözcüğünün anlamını tahmin etmede sözcüğün yapısının nasıl yardımcı olduğunu yazınız.", "İçindeki \"kervan\" ve \"saray\" parçaları, kervanların kaldığı büyük yapı olduğunu düşündürür.", 6)],
  "a ve b doğru: 11 puan.", "a'da her anlam 2,5; b 6 puan.", "Anlam tahmin edilememiş.", **W("V05")))
O.append(M("Z", "metin", "İzlediğiniz bir belgeselde ya da dinlediğiniz bir radyo programında anlamını bilmediğiniz bir sözcükle karşılaştığınızı düşününüz. Bu sözcüğün anlamını nasıl tahmin ettiğinizi anlatan, en az 8 cümlelik bir yazı yazınız. Yazınızda sözcüğü ve geçtiği cümleyi, yararlandığınız ipuçlarını (cümledeki sözcükler, görüntü, sözcüğün yapısı vb.), tahmin ettiğiniz anlamı ve tahmininizi nasıl doğruladığınızı belirtiniz. Sözcüğü kendi kurduğunuz bir cümlede de kullanınız. Yazınıza bir başlık koyunuz.",
  [], "Ölçütlerin tamamı: 53 puan.", "Başlık 3; sözcük ve geçtiği cümle 6; en az iki ipucu 12; tahmin edilen anlam 8; doğrulama yolu 8; sözcüğü yeni cümlede kullanma 8; en az 8 cümle 4; yazım-noktalama 4.", "Yazı yazılmamış.",
  puan=53, beklenen="Dinlediği/izlediği bir içerikteki bilinmeyen sözcüğü ve cümlesini veren; cümle, görüntü ya da sözcük yapısı gibi ipuçlarından anlam tahmin eden; tahminini sözlükle ya da cümlede yerine koyarak doğrulayan; sözcüğü yeni bir cümlede kullanan, başlıklı, en az 8 cümlelik yazı.", cevap_mm=130))

bitir(5, K, MET, H, "T5_D4", "Dinlediğindeki Bilinmeyen Sözcüğün Anlamı", S, O, kok)
