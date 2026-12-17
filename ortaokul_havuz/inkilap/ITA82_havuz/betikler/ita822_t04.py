from arac import *
S = []
KOY = ["1914", "1915", "1916", "1917", "1918"]
KS = [("Erkek", [120, 80, 50, 35, 30], 1), ("Kadın", [40, 60, 85, 95, 100], 0)]
# 1 K2 iki gemi · kolay
S.append(q("görselli", "kolay", "K2",
 "Görselde Ağustos 1914'te İngiliz donanmasından kaçarak İstanbul'a sığınan Goben ve Breslav adlı iki Alman savaş gemisi canlandırılmıştır.\n\n"
 "<b>Bu gelişmenin Osmanlı Devleti'ne etkisi aşağıdakilerden hangisidir?</b>",
 ["Osmanlı Devleti'nin tarafsız kalması zorlaşmış, Almanya ile ilişkileri daha da yakınlaşmıştır.", "Osmanlı Devleti İtilaf devletlerinin yanında savaşa girmiştir.",
  "Osmanlı Devleti Boğazları İtilaf gemilerine açmıştır.", "Osmanlı Devleti Almanya ile ilişkilerini kesmiştir."],
 ["Ters bilgi: Osmanlı İttifak tarafında savaşmıştır.", "Ters bilgi: Osmanlı Boğazları kapatmıştır.", "Ters bilgi: Gemiler satın alınarak ilişkiler güçlenmiştir."],
 "Gemilerin Osmanlı donanmasına katılması ve Ekim 1914'te Rus limanlarını bombalaması Osmanlı'yı savaşa sokmuştur.", "Alman gemileri → Almanya'ya yakınlaşma.",
 g=("ust", "V27", ["Ağustos 1914 · İstanbul Boğazı"], [], 56), beceri="görsel yorumlama"))

# 2 K1 öncüllü · orta
S.append(q("öncüllü", "orta", "K1",
 "Almanya, Birinci Dünya Savaşı başlarken Osmanlı Devleti'ni yanında görmek istiyordu.\n\n"
 "Almanya'nın bu isteğinin nedenleri arasında,\nI. Halifenin etkisinden yararlanarak İtilaf devletlerinin sömürgelerindeki Müslümanları ayaklandırmak\n"
 "II. Boğazları kapatarak Rusya'yı müttefiklerinden ayırmak\nIII. Osmanlı Devleti'nin gelişmiş sanayi ürünlerinden yararlanmak\nIV. Yeni cepheler açtırarak İtilaf kuvvetlerini bölmek\n\n<b>verilenlerden hangileri gösterilebilir?</b>",
 ["I, II ve IV", "I ve III", "II ve III", "III ve IV"],
 ["Ters bilgi: Osmanlı'nın gelişmiş sanayisi yoktu.", "Ters bilgi: III yanlıştır; I ve IV de nedendir.", "Ters bilgi: III yanlıştır."],
 "Almanya; halifelik, Boğazlar ve yeni cepheler açısından Osmanlı'nın savaşa girmesini istemiştir.", "I, II, IV doğru; III yanlış.", beceri="neden-sonuç"))

# 3 K6 eşleştirme gizli antlaşmalar · orta
S.append(q("görselli", "orta", "K6",
 "Şemada Birinci Dünya Savaşı sırasında İtilaf devletleri arasında yapılan bazı gizli antlaşmalar ile bu antlaşmalarda öngörülen paylaşımlar karışık olarak verilmiştir.\n\n<b>Doğru eşleştirme aşağıdakilerden hangisidir?</b>",
 ["I-b, II-c, III-a, IV-d", "I-c, II-b, III-a, IV-d", "I-b, II-d, III-a, IV-c", "I-a, II-c, III-b, IV-d"],
 ["Karıştırılan antlaşma: İstanbul Antlaşması Rusya'ya, Londra İtalya'ya ilişkindir.", "Karıştırılan antlaşma: Londra ve St. Jean de Maurienne yer değiştirmiş.", "Karıştırılan antlaşma: Sykes-Picot Orta Doğu paylaşımıdır."],
 "İstanbul (1915): Boğazlar Rusya'ya; Londra (1915): Antalya ve On İki Ada İtalya'ya; Sykes-Picot (1916): Orta Doğu İngiltere-Fransa; St. Jean de Maurienne (1917): İzmir İtalya'ya.",
 "I-b, II-c, III-a, IV-d.",
 g=("gk", "eslestir", [("I", "İstanbul Antlaşması (1915)"), ("II", "Londra Antlaşması (1915)"), ("III", "Sykes-Picot Antlaşması (1916)"), ("IV", "St. Jean de Maurienne Antlaşması (1917)")],
    [("a", "Orta Doğu'nun İngiltere ve Fransa arasında paylaşılması"), ("b", "İstanbul ve Boğazların Rusya'ya bırakılması"),
     ("c", "Antalya ve On İki Ada'nın İtalya'ya bırakılması"), ("d", "İzmir ve çevresinin İtalya'ya bırakılması")], "Antlaşma", "Öngörülen paylaşım"),
 kok_tipi="eşleştirme", beceri="sınıflama"))

# 4 K3 olumsuz yakınsak · kolay
S.append(q("görselli", "kolay", "K3",
 "Şemada Osmanlı Devleti'nin Birinci Dünya Savaşı'na girmesinin bazı nedenleri verilmiştir.\n\n<b>Aşağıdakilerden hangisi şemadaki nedenlere eklenemez?</b>",
 ["Sanayi ürünlerine yeni pazarlar bulmak", "Kaybedilen toprakları geri almak", "Almanya'nın savaşı kazanacağına güvenmek", "Balkanlardaki itibarını yeniden kazanmak"],
 ["Uygun neden: Balkan ve Ege toprakları geri alınmak istendi.", "Uygun neden: Almanya'nın gücüne güvenildi.", "Uygun neden: Balkan yenilgisinin izleri silinmek istendi."],
 "Sanayisi gelişmemiş Osmanlı Devleti'nin pazar arayışı yoktu; bu, sanayileşmiş Avrupa devletlerinin savaş nedenidir.", "Pazar arayışı Osmanlı'ya uymaz.",
 g=("ust", "V09", ["Siyasi yalnızlıktan kurtulmak", "Kapitülasyonlardan kurtulmak", "İttihat ve Terakki'nin Almanya'ya yakınlığı", "Osmanlı savaşa girdi"], [], 40),
 kok_tipi="olumsuz", beceri="neden-sonuç"))

# 5 K7 karşılaştırma grafik · orta
S.append(q("grafikli", "orta", "K7",
 "Grafikte bir Anadolu köyünde savaş yıllarında tarlada çalışan erkek ve kadın sayıları temsilî olarak verilmiştir.\n\n<b>Grafiğe göre aşağıdakilerden hangisi söylenebilir?</b>",
 ["Savaş ilerledikçe tarımsal üretimde kadınların payı artmıştır.", "1914'te tarlada çalışan kadın sayısı erkeklerden fazladır.",
  "Savaş yıllarında tarlada çalışan toplam kişi sayısı her yıl artmıştır.", "1918'de tarlada çalışan erkek sayısı 1914'e göre artmıştır."],
 ["Veri okuma: 1914'te erkek 120, kadın 40'tır.", "Hesap: 1914'te 160, 1918'de 130 kişidir.", "Veri okuma: Erkek sayısı 120'den 30'a düşmüştür."],
 "Erkeklerin cepheye gitmesiyle kadınlar üretimde ve çalışma hayatında daha fazla yer almıştır.", "Erkek ↓, kadın ↑.",
 g=("cizgi", "Tarlada çalışanlar (temsilî)", KOY, KS, "kişi"), kok_tipi="karşılaştırma", beceri="grafik yorumlama"))

# 6 K12 ağaç · zor
S.append(q("görselli", "zor", "K12",
 "Yukarıdaki etkinlikte Y1'den başlanarak her yargı doğru (D) ya da yanlış (Y) olarak değerlendirilip ilerlenecektir.\n\n<b>Bütün değerlendirmeleri doğru yapan öğrenci hangi çıkışa ulaşır?</b>",
 ["1", "2", "4", "6"],
 ["Kavram yanılgısı: Y3 doğru sanılmış.", "Kavram yanılgısı: Y2 yanlış sanılmış.", "Kavram yanılgısı: Y1 yanlış sanılmış."],
 "Kapitülasyonlar Eylül 1914'te tek taraflı kaldırılmıştır (D). Osmanlı savaş başlarken seferberlik ilan edip tarafsız kalacağını bildirmiştir (D). Yavuz ve Midilli Alman gemileridir (Y).",
 "D → D → Y = 2. çıkış.", cevap="B",
 g=("gk", "agac", ["Osmanlı Devleti, 1914'te kapitülasyonları tek taraflı olarak kaldırdığını ilan etti.", "Osmanlı Devleti, savaş başladığında önce seferberlik ilan etti ve tarafsız kalacağını bildirdi.",
                   "Yavuz ve Midilli adı verilen gemiler, Osmanlı'ya katılmadan önce İngiliz gemileriydi."]), beceri="değerlendirme"))

# 7 K10 hata notlar · orta
S.append(q("görselli", "orta", "K10",
 "Yukarıda Deniz'in Osmanlı Devleti'nin savaşa girişi ile ilgili notları verilmiştir.\n\n<b>Deniz'in numaralı notlarından hangisi yanlıştır?</b>",
 ["1", "2", "3", "4"],
 ["Doğru not: Gizli ittifak 2 Ağustos 1914'te imzalanmıştır.", "Doğru not: Boğazlar Eylül 1914'te kapatılmıştır.", "Doğru not: Halife-padişah cihat ilan etmiştir."],
 "Kapitülasyonların kaldırılmasına İtilaf devletleri ve Almanya da itiraz etmiştir.", "2 yanlış.", cevap="B",
 g=("gk", "numarali", "Deniz'in notları: Savaşa giriş", ["Osmanlı Devleti, 2 Ağustos 1914'te Almanya ile gizli bir ittifak antlaşması imzaladı.",
    "Kapitülasyonların kaldırılması İtilaf devletlerince memnuniyetle karşılandı.", "Osmanlı Devleti, Eylül 1914'te Boğazları kapattı.", "Halife-padişah, İtilaf devletlerine karşı cihat ilan etti."]),
 beceri="hata bulma"))

# 8 K9 D/Y tablo · orta
S.append(q("görselli", "orta", "K9",
 "Tabloda Selin'in bazı ifadeleri doğru (D) ya da yanlış (Y) olarak işaretlemesi verilmiştir.\n\n<b>Selin'in işaretlemelerinden kaç tanesi doğrudur?</b>",
 ["1", "2", "3", "4"],
 ["Sayma hatası: Doğru işaret sayısı 3'tür.", "Sayma hatası: 2. satır yanlış işaretlenmiştir, diğerleri doğrudur.", "Kavram yanılgısı: İtilaf donanması boğazı geçememiştir."],
 "Osmanlı İttifak bloğunda savaşmış, Çanakkale geçilememiş, Galiçya yardım cephesi olmuş, Kanal'da başarı sağlanamamıştır.", "1 ✓, 2 ✗, 3 ✓, 4 ✓ → 3.", cevap="C",
 g=("gk", "tablo_svg", ["İfade", "D", "Y"], [["Osmanlı Devleti İttifak bloğunda savaştı.", "X", ""], ["Çanakkale'de İtilaf donanması boğazı geçti.", "X", ""],
    ["Galiçya bir yardım cephesidir.", "X", ""], ["Kanal Cephesi'nde kanal ele geçirildi.", "", "X"]], [268, 60, 60]),
 beceri="bilgi değerlendirme"))

# 9 Tip3d düzeltme · kolay
S.append(q("bağlam", "kolay", "Tip3d",
 "Arda'nın ödevindeki cümle şudur: “Mustafa Kemal, Irak Cephesi'nde Kutülamare zaferini kazanmış ve bu başarıyla tanınmıştır.”\n\n"
 "<b>Cümledeki yanlışı düzeltmek için aşağıdakilerden hangisi yapılmalıdır?</b>",
 ["“Irak Cephesi'nde Kutülamare” yerine “Çanakkale Cephesi'nde Anafartalar” yazılmalıdır.", "“Mustafa Kemal” yerine “Enver Paşa” yazılmalıdır.",
  "“zaferini” yerine “yenilgisini” yazılmalıdır.", "“tanınmıştır” yerine “görevden alınmıştır” yazılmalıdır."],
 ["Yanlış düzeltme: Kut zaferi Halil Paşa komutasında kazanılmıştır.", "Yanlış düzeltme: Kut bir zaferdir.", "Yanlış düzeltme: Mustafa Kemal başarılarıyla tanınmıştır."],
 "Mustafa Kemal'i tanıtan başarılar Çanakkale'de (Arıburnu, Anafartalar, Conkbayırı) kazanılmıştır.", "Cephe ve zafer adı değişmeli.", kok_tipi="düzeltme", beceri="hata düzeltme"))

# 10 H1 belge · zor
S.append(q("uzun şıklı + görselli", "zor", "H1",
 "Görselde Kasım 1914'te Osmanlı Devleti'nin yayımladığı cihat çağrısından bir bölüm sadeleştirilerek verilmiştir.\n\n<b>Bu çağrı ile aşağıdakilerden hangisinin amaçlandığı söylenebilir?</b>",
 ["İngiltere, Fransa ve Rusya'nın yönetimindeki Müslümanları bu devletlere karşı harekete geçirerek İtilaf devletlerini kendi topraklarında zayıflatmak",
  "Osmanlı Devleti'nin savaşta tarafsız kalacağını bütün dünyaya duyurmak",
  "Almanya ve Avusturya-Macaristan'a karşı bütün Müslümanları birleştirmek",
  "Osmanlı topraklarındaki Müslüman olmayan toplulukları orduya katılmaya çağırmak"],
 ["Ters bilgi: Çağrı savaşa girildikten sonra yapılmıştır.", "Ters bilgi: Çağrı İtilaf devletlerine karşıdır.", "Dayanaksız: Çağrı Müslümanlara yöneliktir."],
 "Halifenin cihat çağrısı, İtilaf devletlerinin sömürgelerindeki Müslümanları etkilemeyi amaçlamış ancak beklenen etkiyi gösterememiştir.", "Çağrının hedefi İtilaf sömürgelerindeki Müslümanlar.",
 g=("ust", "V35", ["“Rusya, İngiltere ve Fransa, İslam âlemine düşmanlık etmektedir. Bu devletlerin idaresi altında yaşayan bütün Müslümanların bu devletlere karşı mücadele etmesi bir görevdir.”"], [], 46),
 beceri="kaynak yorumlama"))

# 11 K13 görüş kartlar · kolay
S.append(q("görselli", "kolay", "K13",
 "Yukarıda üç öğrencinin Osmanlı Devleti'nin Almanya'nın yanında savaşa girmesi hakkındaki görüşleri verilmiştir.\n\n<b>Hangi öğrencilerin görüşü doğrudur?</b>",
 ["Elif ve Kerem", "Yalnız Elif", "Elif ve Ece", "Kerem ve Ece"],
 ["Eksik değerlendirme: Kerem'in görüşü de doğrudur.", "Ters bilgi: Osmanlı'nın sömürge isteği yoktu.", "Ters bilgi: Ece'nin görüşü yanlıştır."],
 "Osmanlı yönetimi, İtilaf devletlerinin topraklarına göz diktiğini düşünmüş ve Almanya'nın savaşı kısa sürede kazanacağına güvenmiştir.", "Elif D, Kerem D, Ece Y.",
 g=("gk", "kartlar", [("Elif", "Osmanlı yönetimi, Rusya ve İngiltere'nin Osmanlı topraklarına göz diktiğini düşündü.", 0),
                      ("Kerem", "Almanya'nın güçlü ordusuyla savaşı kısa sürede kazanacağına inanıldı.", 1),
                      ("Ece", "Osmanlı Devleti, Almanya'dan Afrika'da sömürge almak için savaşa girdi.", 2)]),
 kok_tipi="görüş", beceri="değerlendirme"))

# 12 K5 tablo · zor
S.append(q("görselli", "zor", "K5",
 "Tabloda Birinci Dünya Savaşı sırasında yapılan gizli antlaşmalara göre bazı İtilaf devletlerine Osmanlı topraklarından bırakılması öngörülen yerler verilmiştir.\n\n"
 "<b>Tablodaki bilgiler aşağıdaki yargılardan hangisini destekler?</b>",
 ["İtilaf devletleri, savaş sürerken Osmanlı topraklarını aralarında paylaşmayı planlamıştır.", "Osmanlı Devleti bu antlaşmalara taraf olarak bazı topraklarını kendi isteğiyle bırakmıştır.",
  "Paylaşım planları yalnızca Osmanlı'nın Avrupa'daki topraklarını kapsamaktadır.", "İtilaf devletleri, Osmanlı'nın toprak bütünlüğünü korumayı amaçlamıştır."],
 ["Dayanaksız: Osmanlı bu antlaşmalara taraf değildir.", "Tablo okuma: Anadolu ve Orta Doğu da paylaşılmıştır.", "Ters çıkarım: Tablo paylaşımı gösterir."],
 "Gizli antlaşmalar, İtilaf devletlerinin Osmanlı'yı paylaşma amacını açıkça ortaya koymuştur.", "Dört devlet, dört bölge → paylaşım planı.",
 g=("gk", "tablo_svg", ["Devlet", "Bırakılması öngörülen yerler"],
    [["Rusya", "İstanbul ve Boğazlar, Doğu Anadolu'nun bir bölümü"], ["İngiltere", "Irak ve Filistin"], ["Fransa", "Suriye ve Adana çevresi"], ["İtalya", "Antalya, İzmir çevresi ve On İki Ada"]], [100, 288]),
 beceri="tablo okuma"))

O = [
 oy("Goben ve Breslav gemileri Osmanlı donanmasına Yavuz ve Midilli adıyla katıldı. Ekim 1914'te bu gemiler Karadeniz'de Rus limanlarını bombaladı.",
    [("Bu olayın Osmanlı Devleti açısından sonucunu yazınız.", 5, "Osmanlı Devleti fiilen savaşa girdi (İttifak devletlerinin yanında)."),
     ("Osmanlı Devleti'nin savaşa bu biçimde girmesinde Almanya'nın rolünü açıklayınız.", 10, "Gemiler Alman komutanların yönetimindeydi; Almanya, Osmanlı'yı savaşa sokarak yeni cepheler açtırmak ve Boğazları kapatmak istiyordu.")],
    g=("ust", "V27", ["Ağustos 1914 · İstanbul Boğazı"], [], 56)),
 oy("Savaş sırasında İtilaf devletleri kendi aralarında gizli antlaşmalar yaparak Osmanlı topraklarını paylaştılar.",
    [("Gizli antlaşmalarla İstanbul ve Boğazların bırakıldığı devleti yazınız.", 5, "Rusya."),
     ("Bu antlaşmaların, savaşın Osmanlı Devleti için bir varlık-yokluk savaşına dönüşmesindeki etkisini açıklayınız.", 10, "Antlaşmalar Osmanlı'nın tamamen paylaşılmasını öngörüyordu; yenilgi devletin ve milletin varlığını tehdit ediyordu.")]),
 oy("Grafikte bir Anadolu köyünde savaş yıllarında tarlada çalışan erkek ve kadın sayıları temsilî olarak verilmiştir.",
    [("1914 ile 1918 arasında tarlada çalışan erkek sayısındaki değişimi yazınız.", 5, "120'den 30'a düştü (90 azaldı)."),
     ("Bu değişimin nedenini ve kadınların toplumsal hayattaki yerine etkisini açıklayınız.", 10, "Erkekler cepheye gitti; kadınlar tarım, sanayi ve hizmet alanlarında daha çok çalışmaya başladı, toplumsal hayatta görünürlükleri arttı.")],
    g=("cizgi", "Tarlada çalışanlar (temsilî)", KOY, KS, "kişi")),
 oy("Osmanlı Devleti, Eylül 1914'te yabancılara tanınan kapitülasyonları tek taraflı olarak kaldırdığını ilan etti.",
    [("Kapitülasyonların ne olduğunu kısaca yazınız.", 5, "Yabancılara tanınan ticari, hukuki ve mali ayrıcalıklar."),
     ("Osmanlı Devleti'nin bu kararı savaş ortamında almasının nedenini açıklayınız.", 10, "Büyük devletler savaşla meşgul olduğundan karşı çıkamayacaklardı; Osmanlı ekonomik bağımsızlığını güçlendirmek istiyordu.")]),
]
if __name__ == "__main__": set_kaydet("2", 4, S, O, tohum=0)
