import sys; sys.path.insert(0, "/home/claude/fw/standart/araclar")
from hv import *
import gkit as G
from grafik import Grafik, Y_
KL = "ITA811/T06"; g = KOK / KL / "gorseller"; g.mkdir(parents=True, exist_ok=True)
S = []

# 1 K6 · kolay
b, h = G.eslestir([("I", "İngiltere"), ("II", "Almanya"), ("III", "Avusturya-Macaristan")],
                  [("a", "Farklı milletlerden oluştuğu için milliyetçilik akımından en çok etkilenen devlet"),
                   ("b", "Dünyanın en geniş sömürge topraklarına sahip devlet"),
                   ("c", "Siyasi birliğini geç kurduğu için yeni sömürgeler arayan sanayi devleti")], "Devlet", "Durumu")
G.save(g / "1.svg", b, h)
S.append(Q(1, "görselli", "kolay", "şema",
 "20. yüzyılın başında Avrupa'nın büyük devletleri, Sanayi İnkılabı ve milliyetçilik akımının etkisiyle farklı durumlardaydı. Bir öğrenci üç devleti "
 "ve bu devletlerin durumunu karışık olarak yukarıdaki gibi sıralamıştır.\n\n"
 "<b>Devletler ile durumlarının doğru eşleştirilmesi aşağıdakilerin hangisinde verilmiştir?</b>",
 ["I-a, II-b, III-c", "I-b, II-c, III-a", "I-c, II-b, III-a", "I-b, II-a, III-c"],
 "B", "İngiltere en geniş sömürge imparatorluğu, Almanya sömürge arayan genç sanayi devleti, Avusturya-Macaristan çok uluslu imparatorluktur.",
 "I-b, II-c, III-a.", "Cevap B.",
 {"A": "Kavram yanılgısı: Sıra eşleştirilmiş.", "C": "Karıştırılan kavram: İngiltere ile Almanya karıştırılmış.",
  "D": "Karıştırılan kavram: Almanya ile Avusturya-Macaristan karıştırılmış."}, beceri="eşleştirme", mantik="K6",
 cizim=ciz("eşleştirme şeması", "Devlet ve durum kutuları."), gorsel="gorseller/1.svg"))

# 2 K2 çizgi grafiği · zor
gr = Grafik((0, 4), (0, 15), "Yıl", "Çelik üretimi (milyon ton, temsilî)", yt=[(y, str(y)) for y in range(0, 16, 3)], W=330, H=225, altb=40)
gr.egri([(0.5, 1.3), (1.5, 3.5), (2.5, 5), (3.5, 6.5)], "kirmizi", isaret="daire")
gr.egri([(0.5, 0.7), (1.5, 2.2), (2.5, 6.5), (3.5, 13.5)], "mavi", isaret="kare", kes="kesik")
for i, k in enumerate(["1880", "1890", "1900", "1910"]): gr.yazi += Y_(gr.X(i + .5), gr.b[3] + 14.5, k, 10.5)
gr.on += '<rect x="66" y="40" width="11" height="3" fill="#c8201a"/><rect x="66" y="56" width="11" height="3" fill="#0b6fb8"/>'
gr.yazi += Y_(81, 46, "İngiltere", 10, "start") + Y_(81, 62, "Almanya", 10, "start")
open(g / "2.svg", "w").write(gr.svg("çizgi grafiği").replace('<svg class="g"', '<svg xmlns="http://www.w3.org/2000/svg" class="g"', 1))
S.append(Q(2, "grafikli", "zor", "grafik",
 "Yukarıdaki temsilî grafikte İngiltere ve Almanya'nın 1880-1910 yılları arasındaki çelik üretimi gösterilmiştir. Çelik, bu dönemde "
 "demiryolu, gemi ve fabrika makineleri yapımında en çok kullanılan malzemeydi.\n\n"
 "<b>Grafikteki değişimin Avrupa'daki siyasi ortama etkisi aşağıdakilerden hangisi olabilir?</b>",
 ["Almanya'nın ham madde ve pazar arayışı artmış, sömürgeleri elinde tutan İngiltere ile rekabeti sertleşmiştir.",
  "İngiltere, sanayideki üstünlüğünü artırarak Avrupa'daki bütün sömürge yarışlarını sona erdirmiştir.",
  "Almanya, sanayisini geliştirdikten sonra ham madde ihtiyacı kalmadığı için sömürge arayışından vazgeçmiştir.",
  "İki devlet de çelik üretimini azaltarak tarıma yönelmiş ve aralarındaki ticari rekabet ortadan kalkmıştır."],
 "A", "Sanayileşen Almanya'nın sömürge arayışı, İngiltere ile rekabeti ve Avrupa'daki gerginliği artırmıştır.",
 "Almanya 0,7'den 13,5'e çıkıp İngiltere'yi 1900'den sonra geçiyor; İngiltere'nin artışı yavaş.", "Cevap A.",
 {"B": "Veri okuma: Almanya İngiltere'yi geçmiştir; yarış sona ermemiştir.",
  "C": "Kavram yanılgısı: Sanayi büyüdükçe ham madde ihtiyacı artar.", "D": "Veri okuma: İki üretim de artmaktadır."},
 beceri="grafik yorumlama", mantik="K2", cizim=ciz("çizgi grafiği", "İngiltere 1,3→6,5; Almanya 0,7→13,5 (temsilî).", "grafik.py"),
 gorsel="gorseller/2.svg"))

# 3 K1 · orta
S.append(Q(3, "öncüllü", "orta", "metin",
 "1853 yılında Rus Çarı I. Nikola, İngiltere'nin elçisine Osmanlı Devleti için “Kollarımızda hasta bir adam var. Bu adam ansızın ölebilir; "
 "mirasını şimdiden paylaşalım.” demiştir. İngiltere bu öneriyi kabul etmemiş, ancak sonraki yıllarda Avrupa devletleri Osmanlı topraklarıyla "
 "ilgili hesaplarını sürdürmüştür.\n\n"
 "Buna göre,\nI. Osmanlı Devleti bu dönemde güç kaybetmektedir.\n"
 "II. Avrupa devletleri Osmanlı topraklarında kendi çıkarlarını gözetmektedir.\n"
 "III. Rusya, Osmanlı Devleti'nin güçlenmesini istemektedir.\n\n<b>yargılarından hangilerine ulaşılabilir?</b>",
 ["Yalnız I", "Yalnız III", "I ve II", "II ve III"],
 "C", "19. yüzyılda Osmanlı 'hasta adam' olarak görülmüş, Avrupa devletleri onun toprakları üzerinde çıkar hesabı yapmıştır.",
 "'Hasta adam' → güç kaybı (I). 'Mirası paylaşalım', 'hesaplarını sürdürdü' → çıkar (II). Rusya paylaşmak istiyor (III Y).", "Cevap C.",
 {"A": "Eksik adım: Avrupa'nın çıkar hesabı görülmemiş.", "B": "Ters ilişki: Rusya Osmanlı'yı paylaşmak istemektedir.",
  "D": "Ters ilişki: III yanlıştır."}, kok_tipi="öncüllü", mantik="K1"))

# 4 K7 · zor
b, h = G.olay_kartlari(["Osmanlı Devleti ilk dış borcunu aldı.", "Düyun-ı Umumiye İdaresi kuruldu.",
                        "Devlet, borçların faizini ödeyemeyeceğini açıkladı.", "Kapitülasyonlar sürekli hâle getirildi."])
G.save(g / "4.svg", b, h)
S.append(Q(4, "görselli", "zor", "şema",
 "Yukarıdaki kartlarda Osmanlı Devleti'nin ekonomik bağımsızlığını kaybetmesine giden süreçteki bazı gelişmeler karışık olarak verilmiştir.\n\n"
 "<b>Kartlardaki gelişmelerin eskiden yeniye doğru sıralanışı aşağıdakilerin hangisinde doğru verilmiştir?</b>",
 ["I - IV - III - II", "IV - I - II - III", "IV - I - III - II", "I - III - IV - II"],
 "C", "Kapitülasyonlar 1740'ta sürekli oldu; ilk borç 1854; ödemeler 1875'te durdu; Düyun-ı Umumiye 1881.",
 "IV (1740) → I (1854) → III (1875) → II (1881).", "Cevap C.",
 {"A": "Kronoloji: Kapitülasyonların sürekli hâle gelmesi ilk borçtan öncedir.",
  "B": "Neden-sonuç: Düyun-ı Umumiye, borçlar ödenemeyince kurulmuştur.",
  "D": "Kronoloji: Kapitülasyonlar borçlardan çok önce sürekli hâle gelmiştir."}, beceri="kronoloji", mantik="K7",
 cizim=ciz("olay kartları", "Tarihsiz 4 kart."), gorsel="gorseller/4.svg"))

# 5 K9 · kolay
S.append(Q(5, "bağlam", "kolay", "metin",
 "1856'da ilan edilen Islahat Fermanı ile ilgili bir öğrenci şu yargıları yazmıştır:\n\n"
 "• Ferman, gayrimüslimlere devlet memuru olabilme hakkı tanımıştır.\n"
 "• Ferman, Kırım Savaşı'ndan sonra toplanacak barış konferansından önce ilan edilmiştir.\n"
 "• Ferman ile Osmanlı Devleti'nde ilk kez meclis açılmıştır.\n\n"
 "<b>Yargılar sırasıyla doğru (D) ya da yanlış (Y) olarak değerlendirildiğinde aşağıdakilerden hangisi elde edilir?</b>",
 ["D - D - Y", "D - Y - Y", "Y - D - D", "D - D - D"],
 "A", "Islahat Fermanı gayrimüslimlere geniş haklar vermiş, Paris Konferansı öncesinde ilan edilmiştir; meclis 1876'da açılmıştır.",
 "1 D, 2 D, 3 Y.", "Cevap A.",
 {"B": "Kavram yanılgısı: Fermanın Paris Konferansı öncesinde ilan edildiği bilinmiyor.",
  "C": "Karıştırılan kavram: Meclis Kanun-i Esasi ile açılmıştır.", "D": "Karıştırılan kavram: Meclis Islahat Fermanı ile açılmamıştır."},
 baglam=True, beceri="değerlendirme", mantik="K9"))

# 6 K10 · kolay
b, h = G.numarali("20. yüzyıl başında Osmanlı Devleti (Zeynep'in notları)", ["Hicaz Demiryolu gibi büyük ulaşım projeleri başlatıldı.",
    "İstanbul'da bugünkü İstanbul Üniversitesinin temeli olan Darülfünun açıldı.",
    "Osmanlı sanayisi Avrupa'yı geçti; devlet fabrikada üretilen malları Avrupa'ya satmaya başladı.",
    "Gayrimüslim toplulukların ve yabancıların açtığı okullar eğitim vermeyi sürdürdü."])
G.save(g / "6.svg", b, h)
S.append(Q(6, "görselli", "kolay", "şema",
 "Zeynep, Osmanlı Devleti'nin 20. yüzyılın başındaki durumunu araştırarak yukarıdaki notları hazırlamıştır. Öğretmeni notlardan birinin "
 "hatalı olduğunu söylemiştir.\n\n<b>Zeynep'in notlarındaki numaralı bilgilerden hangisi hatalıdır?</b>",
 ["1", "2", "3", "4"],
 "C", "Osmanlı sanayileşememiş, ham madde satıp mamul mal alan bir ülke olmuştur.",
 "1 (Hicaz Demiryolu 1900-1908), 2 (Darülfünun 1900), 4 doğru; 3 yanlış.", "Cevap C.",
 {"A": "Kavram yanılgısı: Hicaz Demiryolu'nun bu döneme ait olduğu bilinmiyor.",
  "B": "Kavram yanılgısı: Darülfünun'un 1900'de açıldığı bilinmiyor.", "D": "Kavram yanılgısı: Azınlık ve yabancı okulların varlığı bilinmiyor."},
 beceri="hata bulma", mantik="K10", cizim=ciz("numaralı not kartı", "Başlık + 4 bilgi."), gorsel="gorseller/6.svg"))

# 7 K13 · orta
b, h = G.kartlar([("Ali", "Tanzimat ve Islahat fermanları, azınlıkların bağımsızlık isteğini tamamen sona erdirdi.", 0),
                  ("Ece", "Fermanlar, Avrupa devletlerinin azınlıkları bahane ederek iç işlerimize karışmasını önlemek için ilan edildi.", 1),
                  ("Kaan", "Gayrimüslimlere verilen yeni haklar, Müslüman halkın bir kısmının tepkisine yol açtı.", 2)])
G.save(g / "7.svg", b, h)
S.append(Q(7, "bağlam", "orta", "şema",
 "Öğretmen, “Tanzimat ve Islahat fermanlarının sonuçlarını nasıl değerlendirirsiniz?” sorusunu sormuş; üç öğrencinin cevabı yukarıda verilmiştir.\n\n"
 "<b>Buna göre hangi öğrencinin değerlendirmesi hatalıdır?</b>",
 ["Yalnız Ali", "Yalnız Ece", "Yalnız Kaan", "Ece ve Kaan"],
 "A", "Fermanlar azınlıkların ayrılıkçı hareketlerini durduramamış; Balkan devletleri bu dönemden sonra da bağımsızlık kazanmıştır.",
 "Ali hatalı: 1878, 1908, 1912 bağımsızlıkları sürmüştür. Ece ve Kaan doğru.", "Cevap A.",
 {"B": "Kavram yanılgısı: Fermanların amacı bilinmiyor.", "C": "Kavram yanılgısı: Islahat Fermanı'na Müslüman tepkisi bilinmiyor.",
  "D": "Kavram yanılgısı: Doğru iki değerlendirme hatalı sanılmış."}, baglam=True, beceri="değerlendirme", mantik="K13",
 cizim=ciz("görüş kartları", "Üç öğrenci."), gorsel="gorseller/7.svg"))

# 8 K8 venn · kolay
b, h = G.venn("Fransız İhtilali", "Sanayi İnkılabı", ["Milliyetçilik fikrini yaydı."], ["?"], ["Seri üretimi başlattı."])
G.save(g / "8.svg", b, h)
S.append(Q(8, "görselli", "kolay", "şema",
 "Yukarıdaki şemada Avrupa'da yaşanan iki büyük gelişmenin kendine özgü birer sonucu yazılmış, ortak özelliğin yazılacağı kesişim bölümü boş bırakılmıştır.\n\n"
 "<b>Şemadaki “?” yerine aşağıdakilerden hangisi yazılabilir?</b>",
 ["Buhar gücünü üretimde kullandı.", "Mutlak krallıkları güçlendirdi.", "Etkileri Osmanlı Devleti'ne kadar ulaştı.", "İnsan haklarını ilk kez ilan etti."],
 "C", "İki gelişme de Avrupa'da başlamış, etkileri Osmanlı'ya ulaşmıştır.",
 "Ortak özellik iki gelişmede de olmalı.", "Cevap C.",
 {"A": "Kapsam: Yalnız Sanayi İnkılabı'na aittir.", "B": "Ters ilişki: Fransız İhtilali mutlak krallıkları sarsmıştır.",
  "D": "Kapsam: Yalnız Fransız İhtilali'ne aittir."}, beceri="karşılaştırma", mantik="K8",
 cizim=ciz("küme şeması", "İki küme, kesişim boş."), gorsel="gorseller/8.svg"))

# 9 K3 resim · orta
S.append(Q(9, "görselli", "orta", "resim",
 "Yukarıdaki görselde 20. yüzyılın başında İstanbul'daki bir idadide (lise) ders işleyen öğrenciler canlandırılmıştır. Osmanlı Devleti, "
 "19. yüzyıldan itibaren Batı tarzında eğitim veren okullar açmaya başlamıştı.\n\n"
 "<b>Görsele göre aşağıdakilerden hangisi <u>söylenemez</u>?</b>",
 ["Derslerde harita ve küre gibi araçlar kullanılmaktadır.", "Öğrenciler sıralarda oturarak ders dinlemektedir.",
  "Derslerde yalnızca din bilgisi okutulmaktadır.", "Sınıfta yazı tahtası bulunmaktadır."],
 "C", "Batı tarzı okullarda coğrafya, fen, matematik gibi dersler okutulmuştur.",
 "Görselde küre, harita, kara tahta, sıralar.", "Cevap C.",
 {"A": "Doğru yargı: görselde.", "B": "Doğru yargı: görselde.", "D": "Doğru yargı: görselde."}, kok_tipi="olumsuz",
 beceri="görsel yorumlama", mantik="K3",
 cizim=ciz("resim", "1900'ler İstanbul idadisi: sıralar, kara tahta, duvarda dünya haritası, masada küre, fesli öğrenciler, öğretmen. Kaynak istem: gemini_kuyruk/inkilap/ITA811_T06_09.txt",
 "Gemini (yazısız)", durum="bekliyor"), gorsel="gorseller/9.svg"))

# 10 K5 · orta
S.append(Q(10, "bağlam", "orta", "metin",
 "18. yüzyılda kapitülasyonların sürekli hâle getirilmesiyle yabancı tüccarlar, Osmanlı topraklarında yerli tüccarlardan daha az gümrük vergisi "
 "ödemeye başladı. Bazı yabancı tüccarlar ise iç gümrüklerden tamamen muaf tutuldu.\n\n"
 "<b>Bu uygulamanın, yabancı tüccarların kazancı ile Osmanlı Devleti'nin gümrük gelirleri üzerindeki etkisi aşağıdakilerin hangisinde doğru verilmiştir?</b>",
 ["Yabancı tüccarın kazancı: Arttı · Devletin gümrük geliri: Azaldı", "Yabancı tüccarın kazancı: Azaldı · Devletin gümrük geliri: Arttı",
  "Yabancı tüccarın kazancı: Arttı · Devletin gümrük geliri: Arttı", "Yabancı tüccarın kazancı: Azaldı · Devletin gümrük geliri: Azaldı"],
 "A", "Kapitülasyonlar yabancıya kazanç, devlete gelir kaybı getirmiştir.",
 "Az vergi → yabancı kazanır; devlet az vergi alır.", "Cevap A.",
 {"B": "Ters ilişki: İki etki de ters verilmiş.", "C": "Eksik adım: Vergi muafiyetinin devlet gelirini azalttığı görülmemiş.",
  "D": "Eksik adım: Muafiyetin yabancı tüccarı kazançlı kıldığı görülmemiş."}, baglam=True, mantik="K5"))

# 11 K2 uzun şıklı · zor
S.append(Q(11, "bağlam + uzun şıklı", "zor", "metin",
 "19. yüzyılda Osmanlı topraklarında yabancı okulların sayısı hızla arttı. 1863'te Amerikalılar İstanbul'da Robert Kolej'i açtı; Fransızlar, "
 "İtalyanlar ve Ruslar da özellikle gayrimüslim toplulukların yoğun yaşadığı bölgelerde yüzlerce okul kurdu. Bu okulların ders kitapları ve "
 "öğretmenleri genellikle okulu açan devletten geliyordu.\n\n<b>Bu durumun Osmanlı Devleti açısından doğurduğu sonuç aşağıdakilerden hangisidir?</b>",
 ["Yabancı okullar, azınlıklar arasında milliyetçi düşüncelerin yayılmasına ve Avrupa devletlerinin bu topluluklar üzerindeki etkisinin artmasına zemin hazırlamıştır.",
  "Yabancı okulların açılması, Osmanlı Devleti'nde eğitimde birliği sağlamış ve bütün toplulukların ortak bir kültürde buluşmasını kolaylaştırmıştır.",
  "Yabancı okullar, Osmanlı Devleti'nin dış borçlarını ödemesine katkı sağlamış ve Düyun-ı Umumiye İdaresi'nin kaldırılmasına yol açmıştır.",
  "Yabancı okullarda yetişen gençler, Osmanlı Devleti'nin Sanayi İnkılabı'nı Avrupa'dan önce tamamlamasını sağlayan fabrikalar kurmuştur."],
 "A", "Yabancı okullar azınlık milliyetçiliğini beslemiş ve Avrupa'nın nüfuzunu artırmıştır.",
 "Kitap ve öğretmen yabancı devletten; gayrimüslim bölgelerde yoğun.", "Cevap A.",
 {"B": "Ters ilişki: Farklı okullar eğitimde birliği bozmuştur.", "C": "Doğru ama ilgisiz: Okulların borçlarla ilgisi yoktur; idare 1928'de kaldırılmıştır.",
  "D": "Kavram yanılgısı: Osmanlı sanayileşememiştir."}, baglam=True, mantik="K2"))

# 12 K4 · zor
b, h = G.zaman([("1876", "Kanun-i Esasi ilan edildi, Meclis-i Mebusan açıldı."), ("…", "II. Abdülhamit, Osmanlı-Rus Savaşı'nı gerekçe göstererek meclisi kapattı."),
                ("…", "II. Meşrutiyet ilan edildi, meclis yeniden açıldı.")])
G.save(g / "12.svg", b, h)
S.append(Q(12, "görselli", "zor", "şema",
 "Yukarıdaki zaman şeridinde Osmanlı Devleti'nde meclisin açılıp kapanmasıyla ilgili gelişmeler verilmiş, ancak son iki gelişmenin yılları yazılmamıştır.\n\n"
 "<b>Buna göre Meclis-i Mebusan yaklaşık kaç yıl kapalı kalmıştır?</b>",
 ["2", "14", "30", "32"],
 "C", "Meclis 1878'de 93 Harbi gerekçesiyle kapatılmış, 1908'de II. Meşrutiyet'le açılmıştır.",
 "1908 − 1878 = 30.", "Cevap C.",
 {"A": "Kavram yanılgısı: Meclisin açık kaldığı süre (1876-1878) hesaplanmış.",
  "B": "Kronoloji: Kapanış ya da açılış yılı yanlış alınmış.", "D": "Kronoloji: Açılış yılı 1876 başlangıç alınmış."},
 beceri="kronoloji", mantik="K4", cizim=ciz("zaman şeridi", "1876 ve yılsız iki gelişme."), gorsel="gorseller/12.svg"))

# 13 K1 tablo · orta
S.append(Q(13, "öncüllü", "orta", "tablo",
 "Tabloda Osmanlı Devleti'nde açılan bazı Batı tarzı okullar ve açılış yılları verilmiştir.\n\n"
 "Buna göre,\nI. Batı tarzı eğitim önce askerlik ve sağlık alanlarında başlamıştır.\n"
 "II. Batı tarzı okullar Tanzimat Fermanı'ndan sonra açılmaya başlamıştır.\n"
 "III. Devlet, ihtiyaç duyduğu yeni tip memur ve uzmanları yetiştirmeye çalışmıştır.\n\n<b>yargılarından hangilerine ulaşılabilir?</b>",
 ["Yalnız I", "Yalnız II", "I ve III", "II ve III"],
 "C", "Osmanlı'da Batı tarzı eğitim askerî ve tıp okullarıyla başlamış, memur yetiştirme okullarıyla sürmüştür.",
 "1827 tıp, 1834 harbiye → I. 1827 ve 1834 Tanzimat'tan (1839) önce → II Y. Mülkiye memur yetiştirir → III.", "Cevap C.",
 {"A": "Eksik adım: Mülkiye'nin memur yetiştirdiği görülmemiş.", "B": "Veri okuma: 1827 ve 1834 Tanzimat'tan öncedir.",
  "D": "Veri okuma: II yanlıştır."}, kok_tipi="öncüllü", mantik="K1",
 tablo={"baslik": ["Okul", "Alanı", "Açılış yılı"],
        "satirlar": [["Mekteb-i Tıbbiye", "Tıp (askerî doktor)", "1827"], ["Mekteb-i Harbiye", "Subay yetiştirme", "1834"],
                     ["Mekteb-i Mülkiye", "Devlet memuru yetiştirme", "1859"], ["Darülfünun", "Üniversite", "1900"]]}))

for n, h in [(2, "D"), (10, "D"), (11, "B"), (4, "A"), (8, "B"), (9, "D")]: tasi(S[n-1], h)
set_yaz(KL, "İTA.8.1.1", "Avrupa'daki Gelişmeler ve Osmanlı", 6, S, eski=True)
