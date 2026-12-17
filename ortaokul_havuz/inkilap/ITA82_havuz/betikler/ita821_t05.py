from arac import *
S = []
# 1 K2 harita çıkarım · zor (iki cephe)
S.append(q("görselli + bağlam", "zor", "K2",
 "Haritada 1914'te Avrupa'daki bazı başkentler numaralarla gösterilmiştir. 1 Berlin, 2 Viyana, 3 Roma, 4 Londra, 5 Paris, 6 Petersburg'dur.\n\n"
 "<b>Haritadaki konumlar ve blokların üyeleri birlikte değerlendirildiğinde Almanya için aşağıdakilerden hangisi söylenebilir?</b>",
 ["Batıda Fransa, doğuda Rusya ile komşu olduğu için savaşta iki cephede birden savaşma tehlikesiyle karşı karşıyadır.",
  "Bütün komşuları müttefiki olduğu için savaşta kara cephesi açılmayacaktır.",
  "İngiltere ile kara sınırı olduğu için ilk saldırıyı İngiltere'ye yapacaktır.",
  "Rusya ile aynı blokta olduğu için doğu sınırı güvendedir."],
 ["Veri okuma: Fransa ve Rusya karşı bloktadır.", "Konum: İngiltere bir adadır, kara sınırı yoktur.", "Karıştırılan kavram: Rusya İtilaf bloğundadır."],
 "Almanya, İtilaf devletleri Fransa ve Rusya'nın arasında kaldığı için iki cepheli bir savaş riski taşıyordu.",
 "1 Berlin'in batısında 5 Paris, doğusunda 6 Petersburg (İtilaf).",
 g=("ust", "V02", [], ["4", "5", "6", "1", "2", "3"]), beceri="harita okuma"))
S[-1]["_g"] = ("ust", "V02", [], ["4", "5", "6", "1", "2", "3"])

# 2 K9 D/Y · kolay (kavram anlamları)
S.append(q("bağlam", "kolay", "K9",
 "Defne, sözlükten bazı kavramların anlamlarını bularak şu cümleleri yazmıştır:\n\n"
 "• “İttifak” sözcüğü birlik, anlaşma anlamına gelir.\n"
 "• Üçlü İttifak'ta yer alan Almanya ve Avusturya-Macaristan, Avrupa'nın ortasında yer aldığı için bu bloğa “Merkezî Devletler” de denmiştir.\n"
 "• Üçlü İtilaf; İngiltere, Fransa ve İtalya'dan oluşmuştur.\n\n"
 "<b>Defne'nin cümleleri sırasıyla doğru (D) ya da yanlış (Y) olarak değerlendirildiğinde hangisi elde edilir?</b>",
 ["D - D - Y", "D - Y - Y", "Y - D - D", "D - D - D"],
 ["Kavram yanılgısı: Merkezî Devletler adı doğrudur.", "Kavram yanılgısı: İttifak sözcüğünün anlamı doğrudur.", "Karıştırılan kavram: İtilaf'ın üçüncü üyesi Rusya'dır."],
 "Üçlü İtilaf: İngiltere, Fransa, Rusya. İttifak devletlerine konumları nedeniyle Merkezî Devletler de denir.", "D, D, Y.", cevap="A", sabit=True))

# 3 K7 zaman şeridi · orta (Balkan bağımsızlıkları)
S.append(q("görselli", "orta", "K7",
 "Yukarıdaki zaman şeridinin kutularına, milliyetçilik akımının etkisiyle Osmanlı Devleti'nden ayrılan Balkan devletleri bağımsızlık tarihlerine göre eskiden yeniye doğru yazılacaktır.\n\n"
 "I. Arnavutluk (1912)\nII. Yunanistan (1830)\nIII. Bulgaristan (1908)\nIV. Sırbistan (1878)\n\n<b>Kutulara yazılacak doğru sıralama aşağıdakilerden hangisidir?</b>",
 ["II - IV - III - I", "IV - II - III - I", "II - III - IV - I", "II - IV - I - III"],
 ["Kronoloji: 1878, 1830'dan sonradır.", "Kronoloji: 1908, 1878'den sonradır.", "Kronoloji: 1912, 1908'den sonradır."],
 "Fransız İhtilali'nin yaydığı milliyetçilik, 19. yüzyıldan itibaren Balkan halklarının Osmanlı'dan ayrılmasına yol açmıştır.",
 "1830 → 1878 → 1908 → 1912.", cevap="A", sabit=True, g=("ust", "V29", []), kok_tipi="sıralama", beceri="kronoloji"))

# 4 H1 söz · orta (Güneşin altında bir yer)
S.append(q("bağlam", "orta", "H1",
 "Alman Dışişleri Bakanı 1897'de mecliste yaptığı konuşmada “Kimseyi gölgede bırakmak istemiyoruz; ama biz de güneşin altında bir yer istiyoruz.” demiştir.\n\n"
 "<b>Bu sözle aşağıdakilerden hangisi kastedilmektedir?</b>",
 ["Almanya da diğer büyük devletler gibi sömürge sahibi olmak istemektedir.", "Almanya, sanayi üretimini durdurarak tarıma yönelmek istemektedir.",
  "Almanya, Avrupa'daki bütün ittifaklardan çekilmek istemektedir.", "Almanya, Alsas-Loren'i Fransa'ya geri vermeye hazırdır."],
 ["Ters ilişki: Almanya sanayileşmesini sürdürmüştür.", "Metinde yok: Almanya ittifak kurmuştur.", "Metinde yok: Almanya Alsas-Loren'i bırakmamıştır."],
 "Siyasi birliğini geç kuran Almanya, İngiltere ve Fransa gibi sömürge imparatorluğu kurmak istemiştir.", "“Güneşin altında bir yer” = sömürgelerden pay."))

# 5 K3 olumsuz harita · kolay (sorun bölgeleri)
S.append(q("görselli", "kolay", "K3",
 "Haritada 1914 öncesinde Avrupa'da anlaşmazlık konusu olan bazı yerler numaralarla gösterilmiştir.\n\n"
 "<b>Numaralı yerlerle ilgili aşağıdaki eşleştirmelerden hangisi <u>yanlıştır</u>?</b>",
 ["2 - Rusya'nın sıcak denizlere inmek için ele geçirmek istediği yer", "1 - Fransa ile Almanya arasındaki toprak anlaşmazlığı",
  "4 - Savaşın başlamasına bahane olan suikastın yaşandığı şehir", "5 - Rusya'nın ele geçirmek istediği Boğazlar"],
 ["Doğru eşleştirme: Alsas-Loren.", "Doğru eşleştirme: Saraybosna.", "Doğru eşleştirme: İstanbul ve Boğazlar."],
 "2 numara Belçika'dır; Almanya'nın Fransa'ya ulaşmak için işgal ettiği tarafsız ülkedir.", "2 Belçika ≠ sıcak denizler.",
 g=("ust", "V18", [], ["1", "2", "3", "4", "5"]), beceri="harita okuma"))

# 6 K4 çizgi grafiği hesap · zor (nüfus)
S.append(q("grafikli", "zor", "K4",
 "Grafikte Almanya ile Fransa'nın 1871-1911 yılları arasındaki nüfusu temsilî olarak verilmiştir. O dönemde nüfus, bir devletin kurabileceği ordunun büyüklüğünü belirleyen en önemli etkenlerden biriydi.\n\n"
 "<b>Grafiğe göre 1871-1911 arasında Almanya'nın nüfus artışı, Fransa'nın nüfus artışının yaklaşık kaç katıdır?</b>",
 ["2", "4", "6", "8"],
 ["İşlem hatası: 1911 nüfusları oranlanmış (65 ÷ 39 ≈ 2).", "İşlem hatası: Artış miktarları yanlış hesaplanmış.", "Veri okuma: Fransa'nın artışı 3 milyondur; 24 ÷ 3 = 8 değil, artış 4 milyon alınmalı."],
 "Almanya'nın hızlı nüfus ve sanayi artışı, Fransa'nın güvenlik kaygısını ve bloklaşmayı artırmıştır.",
 "Almanya 41 → 65: +24; Fransa 36 → 40: +4; 24 ÷ 4 = 6.", cevap="C", sabit=True,
 g=("cizgi", "Nüfus (milyon, temsilî)", ["1871", "1881", "1891", "1901", "1911"], [("Almanya", [41, 45, 50, 57, 65], 1), ("Fransa", [36, 37, 38, 39, 40], 0)], "milyon kişi"),
 beceri="grafik yorumlama"))
S[-1]["_celd"][2] = "Veri okuma: Fransa'nın artışı 3 milyon sanılmış (24 ÷ 3 = 8); doğrusu 40 − 36 = 4."

# 7 K13 görüş · orta (kartlar)
S.append(q("görselli + bağlam", "orta", "K13",
 "Balkan Savaşları (1912-1913) sonunda Sırbistan topraklarını ve nüfusunu büyük ölçüde artırdı; Bulgaristan ise kazandığı toprakların bir kısmını kaybetti. "
 "Yukarıda üç öğrencinin bu gelişmenin Birinci Dünya Savaşı'na etkisiyle ilgili yorumu verilmiştir.\n\n<b>Hangi öğrencilerin yorumu doğrudur?</b>",
 ["Can ve Elif", "Yalnız Can", "Yalnız Kerem", "Kerem ve Elif"],
 ["Eksik adım: Elif'in yorumu da doğrudur.", "Kavram yanılgısı: Kerem'in yorumu yanlıştır.", "Kavram yanılgısı: Bulgaristan İttifak'a katılmıştır."],
 "Güçlenen Sırbistan, Avusturya-Macaristan'ı kaygılandırdı; toprak kaybeden Bulgaristan bunları geri almak için İttifak devletlerinin yanında savaşa girdi.",
 "Can D, Kerem Y (Bulgaristan İtilaf'a değil İttifak'a katıldı), Elif D.",
 g=("gk", "kartlar", [("Can", "Güçlenen Sırbistan, Avusturya-Macaristan'ı daha çok kaygılandırdı.", 0),
                      ("Kerem", "Toprak kaybeden Bulgaristan, Sırbistan'ın yanında İtilaf devletlerine katıldı.", 3),
                      ("Elif", "Balkanlardaki gerginlik, büyük savaştan önce daha da arttı.", 1)]), beceri="değerlendirme"))

# 8 K1 öncüllü · orta (Doğu Sorunu)
S.append(q("öncüllü + bağlam", "orta", "K1",
 "19. yüzyılda Avrupa devletleri, zayıflayan Osmanlı Devleti'nin topraklarının nasıl paylaşılacağını uzun süre tartıştı. Tarihçiler bu tartışmaya “Doğu Sorunu” adını verir. "
 "Rusya Boğazları, İngiltere Süveyş ve Basra çevresini, Avusturya-Macaristan Balkanları, Almanya ise Anadolu ve Mezopotamya'daki ekonomik fırsatları önemsiyordu.\n\n"
 "Buna göre,\nI. Osmanlı toprakları büyük devletler arasında çıkar çatışmasına konu olmuştur.\nII. Avrupa devletleri Osmanlı'nın güçlenmesini ortak bir amaç olarak benimsemiştir.\n"
 "III. Osmanlı Devleti'nin geleceği, Birinci Dünya Savaşı öncesindeki gerginlikleri etkilemiştir.\n\n<b>yargılarından hangilerine ulaşılabilir?</b>",
 ["I ve III", "Yalnız I", "Yalnız II", "II ve III"],
 ["Eksik adım: Çatışan çıkarların savaş öncesi gerginliği artırdığı görülmemiş.", "Metinle çelişir: Devletler paylaşımı tartışmıştır.", "Metinle çelişir: II yanlıştır."],
 "Doğu Sorunu, Osmanlı topraklarının paylaşımı konusunda büyük devletleri karşı karşıya getirmiştir.", "Farklı devletlerin farklı bölgeleri istemesi → I, III. Paylaşım → II yanlış."))

# 9 K6 eşleştirme · kolay (üç panel başlıkları)
S.append(q("görselli", "kolay", "K6",
 "Yukarıdaki üç görsel, Birinci Dünya Savaşı'nın üç farklı sebebini simgelemektedir.\n\n"
 "<b>Görseller ile simgeledikleri sebepler aşağıdakilerin hangisinde doğru eşleştirilmiştir?</b>",
 ["I - Sömürgecilik · II - Silahlanma · III - Milliyetçilik", "I - Silahlanma · II - Sömürgecilik · III - Milliyetçilik",
  "I - Milliyetçilik · II - Silahlanma · III - Sömürgecilik", "I - Sömürgecilik · II - Milliyetçilik · III - Silahlanma"],
 ["Karıştırılan kavram: Fabrika ile top karıştırılmış.", "Karıştırılan kavram: Fabrika ile bayraklar karıştırılmış.", "Karıştırılan kavram: Top ile bayraklar karıştırılmış."],
 "Fabrika ham madde-pazar ve sömürgeciliği, top silahlanmayı, bayraklar milliyetçiliği simgeler.", "I fabrika, II top, III bayraklar.",
 g=("ust", "V24", ["I", "II", "III"], [], 60), kok_tipi="eşleştirme", beceri="görsel yorumlama"))

# 10 K10 hata · orta (numaralı not, Afrika)
S.append(q("görselli", "orta", "K10",
 "Yusuf, sömürgecilik konusunda yukarıdaki bilgi kartını hazırlamıştır. Öğretmeni, kartta bir bilginin yanlış olduğunu söylemiştir.\n\n<b>Yusuf'un yanlış yazdığı bilgi hangisidir?</b>",
 ["1", "2", "3", "4"],
 ["Kavram yanılgısı: Avrupa devletleri Afrika'yı paylaşmak için toplanmıştır; doğru.", "Kavram yanılgısı: Bilgi doğrudur.", "Kavram yanılgısı: İngiltere en geniş sömürgelere sahipti; doğru."],
 "19. yüzyılın sonunda Afrika büyük ölçüde paylaşılmış; Almanya ve İtalya geç kaldığı için sınırlı topraklar elde edebilmiştir.",
 "3. bilgi yanlış: Almanya sömürge yarışına geç katılmış, en geniş sömürgeler İngiltere'deydi.", cevap="C", sabit=True,
 g=("gk", "numarali", "Yusuf'un bilgi kartı: Sömürgecilik", ["Avrupa devletleri 1884-1885'te Berlin'de toplanarak Afrika'nın paylaşımında kurallar belirledi.",
     "1914'e gelindiğinde Afrika'da bağımsızlığını koruyabilen çok az ülke kalmıştı.", "Almanya, sömürge yarışına erken başladığı için en geniş sömürgelere sahip devlet oldu.",
     "İngiltere'nin sömürgeleri dünyanın dört bir yanına yayılmıştı."]), beceri="hata bulma"))

# 11 Tip3d düzeltme uzun şıklı · zor
S.append(q("bağlam + uzun şıklı", "zor", "Tip3d",
 "Bir öğrencinin ödevinde şu paragraf yer almaktadır:\n\n“Birinci Dünya Savaşı'nın asıl sebebi Saraybosna suikastıdır. Suikast olmasaydı Avrupa devletleri arasında hiçbir anlaşmazlık bulunmayacağı için savaş çıkmayacaktı.”\n\n"
 "<b>Öğretmen bu paragrafı düzeltmek isteseydi aşağıdakilerden hangisini yazması en uygun olurdu?</b>",
 ["Suikast savaşın bahanesidir; sömürgecilik, milliyetçilik, bloklaşma ve silahlanma gibi sebepler uzun süredir birikmişti.",
  "Suikast savaşın tek sebebidir; ancak savaşı başlatan devlet Sırbistan değil Rusya'dır.",
  "Suikast savaşı başlatmamış, savaş suikasttan yıllar önce başlamıştı.",
  "Suikast önemsiz bir olaydır; savaşın tek sebebi Osmanlı Devleti'nin savaşa girmesidir."],
 ["Kavram yanılgısı: Yanlış genelleme sürdürülmüş.", "Kronoloji: Savaş suikasttan sonra başlamıştır.", "Kronoloji: Osmanlı savaş başladıktan sonra katılmıştır."],
 "Saraybosna suikastı savaşın sebebi değil, başlamasına yol açan bahanedir.", "Asıl sebepler uzun vadeli; suikast kıvılcım.", beceri="düzeltme"))

# 12 K8 boşluk (kavram haritası) · orta
S.append(q("görselli", "kolay", "K8",
 "Yukarıdaki kavram haritasında Birinci Dünya Savaşı öncesinde Rusya'nın amaçları verilmiş, bir dal boş bırakılmıştır.\n\n<b>Boş bırakılan dala aşağıdakilerden hangisi yazılabilir?</b>",
 ["Boğazları ele geçirerek sıcak denizlere inmek", "Alsas-Loren'i geri almak", "Trento ve Trieste'yi almak", "Berlin-Bağdat demiryolunu tamamlamak"],
 ["Karıştırılan kavram: Fransa'nın amacıdır.", "Karıştırılan kavram: İtalya'nın amacıdır.", "Karıştırılan kavram: Almanya'nın projesidir."],
 "Rusya'nın savaş amaçları: Pan-Slavizm, Balkanlarda etkinlik, Boğazlar ve sıcak denizler.", "Boş dal Rusya'ya ait olmalı.",
 g=("gk", "kavram", "Rusya'nın amaçları", ["Balkan Slavlarını kendi önderliğinde birleştirmek", "Sırbistan'ı desteklemek", "Balkanlarda Avusturya-Macaristan'ın yayılmasını önlemek", "?"]),
 beceri="kavram"))

O = [
 oy("Haritada 1914'te Almanya'nın batısında Fransa, doğusunda Rusya bulunmaktadır. Bu iki devlet Üçlü İtilaf'ın üyesidir.",
    [("Almanya'nın savaşta karşılaşacağı askerî sorunu yazınız.", 5, "İki cephede (batıda Fransa, doğuda Rusya) aynı anda savaşmak."),
     ("Almanya'nın bu sorunu çözmek için Belçika'yı işgal etmesinin amacını açıklayınız.", 10, "Fransa'yı kuzeyden hızla yenip ordusunu Rusya'ya çevirmek; Fransız sınırındaki tahkimatları dolaşmak.")],
    g=("ust", "V02", [], ["4", "5", "6", "1", "2", "3"])),
 oy("Zaman şeridinde Balkan devletlerinin bağımsızlık tarihleri verilmiştir: Yunanistan 1830, Sırbistan 1878, Bulgaristan 1908, Arnavutluk 1912.",
    [("Bu devletlerin Osmanlı Devleti'nden ayrılmasında etkili olan akımı yazınız.", 5, "Milliyetçilik."),
     ("Bu akımın Birinci Dünya Savaşı'nın çıkmasına etkisini Balkanlar örneğiyle açıklayınız.", 15, "Balkan milliyetçiliği (Sırp milliyetçiliği) Avusturya-Macaristan ile çatıştı; Rusya'nın Slavları desteklemesiyle gerginlik büyüdü ve Saraybosna suikastı savaşı başlattı.")]),
 oy("Alman Dışişleri Bakanı 1897'de “Biz de güneşin altında bir yer istiyoruz.” demiştir.",
    [("Bu sözün Almanya'nın hangi isteğini anlattığını yazınız.", 5, "Sömürge sahibi olma (sömürgelerden pay alma) isteği."),
     ("Almanya'nın bu isteğinin İngiltere ile ilişkilerini nasıl etkilediğini açıklayınız.", 10, "Sömürge ve deniz üstünlüğü rekabeti başladı; İngiltere Almanya'ya karşı Fransa ve Rusya'ya yakınlaştı.")]),
 oy("Grafikte Almanya ile Fransa'nın 1871-1911 yılları arasındaki nüfusu verilmiştir (Almanya 41 → 65 milyon, Fransa 36 → 40 milyon).",
    [("Grafiğe göre iki devletin nüfus artışlarını karşılaştırınız.", 5, "Almanya'nın nüfusu 24 milyon, Fransa'nınki 4 milyon arttı; Almanya çok daha hızlı büyüdü."),
     ("Bu farkın Fransa'nın dış politikasını nasıl etkilemiş olabileceğini açıklayınız.", 10, "Fransa tek başına Almanya'ya karşı koyamayacağını düşünerek Rusya ve İngiltere ile ittifak arayışına girdi.")],
    g=("cizgi", "Nüfus (milyon, temsilî)", ["1871", "1881", "1891", "1901", "1911"], [("Almanya", [41, 45, 50, 57, 65], 1), ("Fransa", [36, 37, 38, 39, 40], 0)], "milyon kişi")),
]
if __name__ == "__main__": set_kaydet("1", 5, S, O, tohum=1)
