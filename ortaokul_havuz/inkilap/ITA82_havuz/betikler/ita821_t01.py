from arac import *
S = []
# 1 · K6 harita eşleştirme · kolay
S.append(q("görselli", "kolay", "K6",
 "Yukarıdaki haritada 1914 öncesinde Avrupa'daki bazı başkentler numaralarla gösterilmiştir. Bu başkentlerin her biri, Birinci Dünya Savaşı öncesinde kurulan iki bloktan birine aitti.\n\n"
 "<b>Numaralı başkentlerin bağlı olduğu bloklar aşağıdakilerin hangisinde doğru gruplandırılmıştır?</b>",
 ["Üçlü İttifak: 4, 5, 6 · Üçlü İtilaf: 1, 2, 3", "Üçlü İttifak: 1, 2, 3 · Üçlü İtilaf: 4, 5, 6",
  "Üçlü İttifak: 3, 4, 5 · Üçlü İtilaf: 1, 2, 6", "Üçlü İttifak: 2, 4, 5 · Üçlü İtilaf: 1, 3, 6"],
 ["Ters ilişki: Bloklar yer değiştirmiş.", "Karıştırılan kavram: Rusya (3) İtilaf, İtalya (6) İttifak bloğundadır.",
  "Karıştırılan kavram: Fransa (2) İtilaf, İtalya (6) İttifak bloğundadır."],
 "Üçlü İttifak: Almanya, Avusturya-Macaristan, İtalya (1882). Üçlü İtilaf: İngiltere, Fransa, Rusya (1907).",
 "1 Londra, 2 Paris, 3 Petersburg → İtilaf; 4 Berlin, 5 Viyana, 6 Roma → İttifak.",
 g=("ust", "V02", [], ["1", "2", "3", "4", "5", "6"]), beceri="harita okuma", cizim="Avrupa haritası, altı başkentte 1–6 numaralı halka."))

# 2 · K2 çizgi grafiği · orta
S.append(q("grafikli", "orta", "K2",
 "Grafikte 1880-1913 yılları arasında üç devletin askerî harcamaları temsilî değerlerle gösterilmiştir.\n\n"
 "<b>Grafiğe bakılarak bu dönem için aşağıdakilerden hangisi söylenebilir?</b>",
 ["Devletlerin birbirine güvenmemesi silahlanma yarışını hızlandırmıştır.",
  "Devletler, aralarındaki sorunları çözdükleri için orduya daha az pay ayırmıştır.",
  "Almanya'nın askerî harcaması dönem boyunca İngiltere'nin gerisinde kalmıştır.",
  "Fransa, 1900'den sonra askerî harcamalarını azaltarak barış politikası izlemiştir."],
 ["Ters ilişki: Harcamalar artmaktadır.", "Veri okuma: 1913'te Almanya en yüksek değerdedir.",
  "Veri okuma: Fransa'nın harcaması 1900'den sonra da artmaktadır."],
 "1871'den sonra Avrupa'da 'silahlı barış' dönemi yaşanmış; devletler olası savaşa karşı ordularını büyütmüştür.",
 "Üç çizgi de sürekli yükseliyor; en hızlı artış Almanya'da.",
 g=("cizgi", "Askerî harcamalar (milyon sterlin, temsilî)", ["1880", "1890", "1900", "1913"],
    [("Almanya", [20, 29, 41, 93], 1), ("İngiltere", [25, 31, 45, 77], 0), ("Fransa", [31, 37, 42, 64], 2)], "milyon sterlin"),
 beceri="grafik yorumlama", cizim="Üç seri, dört yıl."))

# 3 · K1 öncüllü · orta (metin)
S.append(q("öncüllü + bağlam", "orta", "K1",
 "1871'de siyasi birliğini kuran Almanya, kısa sürede hızla sanayileşti. Fabrikaları için ham madde, ürettiği mallar için pazar arıyordu. "
 "Ancak Asya ve Afrika'daki verimli toprakların çoğu, İngiltere ve Fransa'nın sömürgesi hâline gelmişti.\n\n"
 "Bu bilgilere göre,\nI. Almanya sömürge yarışına geç katılmıştır.\nII. Ham madde ve pazar ihtiyacı devletler arasında rekabete yol açmıştır.\n"
 "III. İngiltere ve Fransa, Almanya'ya sömürgelerini paylaşmayı önermiştir.\n\n<b>yargılarından hangilerine ulaşılabilir?</b>",
 ["Yalnız I", "Yalnız III", "I ve II", "II ve III"],
 ["Eksik adım: Rekabet (II) görülmemiş.", "Metinde yok: Paylaşma önerisi bilgisi yoktur.", "Metinde yok: III'e ulaşılamaz."],
 "Siyasi birliğini geç kuran Almanya ve İtalya sömürge yarışına geç katılmış, bu durum sömürge rekabetini artırmıştır.",
 "Birlik 1871, topraklar paylaşılmış → I. Ham madde-pazar arayışı ↔ İngiltere-Fransa'nın sömürgeleri → II. III metinde yok.",
 cevap="C", sabit=True))

# 4 · K7 sıralama · orta (zaman şeridi)
S.append(q("görselli", "orta", "K7",
 "Yukarıdaki zaman şeridinin kutularına, Birinci Dünya Savaşı'nın başlamasına giden süreçteki dört gelişme eskiden yeniye doğru yazılacaktır.\n\n"
 "I. Avusturya-Macaristan'ın Sırbistan'a savaş ilan etmesi\nII. Üçlü İttifak'ın kurulması\nIII. Saraybosna'da Avusturya-Macaristan veliahdının öldürülmesi\nIV. Üçlü İtilaf'ın oluşması\n\n"
 "<b>Kutulara yazılacak gelişmelerin doğru sıralanışı aşağıdakilerden hangisidir?</b>",
 ["II - IV - III - I", "IV - II - III - I", "II - IV - I - III", "III - II - IV - I"],
 ["Kronoloji: İttifak (1882) İtilaf'tan (1907) öncedir.", "Neden-sonuç: Savaş ilanı suikastın sonucudur.", "Kronoloji: Bloklar suikasttan önce kurulmuştur."],
 "Bloklaşma savaştan önce tamamlanmış, suikast (28 Haziran 1914) savaş ilanının (28 Temmuz 1914) bahanesi olmuştur.",
 "1882 İttifak → 1907 İtilaf → Haziran 1914 suikast → Temmuz 1914 savaş ilanı.",
 cevap="A", sabit=True, g=("ust", "V29", []), kok_tipi="sıralama", beceri="kronoloji", cizim="Boş dört kutulu zaman şeridi."))

# 5 · K3 olumsuz · kolay (görüş balonları)
S.append(q("görselli + bağlam", "kolay", "K3",
 "Öğretmen, “Birinci Dünya Savaşı'nın sebeplerinden birini söyleyin.” demiş; soldan sağa Ali, Defne ve Emre'nin cevabı yukarıdaki balonlarda verilmiştir.\n\n"
 "<b>Buna göre aşağıdakilerden hangisi öğrencilerin cevaplarında <u>yer almaz</u>?</b>",
 ["Avrupa devletlerinin Amerika kıtasındaki toprakları paylaşamaması", "Devletlerin ham madde ve pazar arayışı",
  "Milliyetçilik akımının çok uluslu devletleri sarsması", "Devletlerin gruplara ayrılarak birbirine karşı ittifaklar kurması"],
 ["Görselde var: Ali'nin cevabı.", "Görselde var: Defne'nin cevabı.", "Görselde var: Emre'nin cevabı."],
 "Savaşın sebepleri: sömürgecilik (ham madde-pazar), milliyetçilik, bloklaşma, silahlanma.",
 "Ali sömürge, Defne milliyetçilik, Emre bloklaşma demiş; Amerika'da toprak paylaşımı yok.",
 g=("ust", "V11", ["Sanayisi gelişen devletler fabrikalarına ham madde, mallarına pazar aradı.",
                    "Farklı milletleri yöneten imparatorluklarda bağımsızlık istekleri arttı.",
                    "Avrupa devletleri iki karşıt gruba ayrılarak ittifaklar kurdu."], [], 50),
 beceri="görsel yorumlama", cizim="Ali, Defne, Emre balonlarında üç sebep."))

# 6 · K5 çok sütunlu · zor
S.append(q("bağlam + uzun şıklı", "zor", "K5",
 "1870-1871 savaşında Fransa'yı yenen Almanya, kömür ve demir madenleri bakımından zengin Alsas-Loren bölgesini topraklarına kattı. "
 "Fransa'da bu bölgeyi geri alma isteği yıllarca canlı kaldı. Aynı yıllarda Almanya'nın deniz kuvvetlerini hızla büyütmesi, dünyanın en güçlü donanmasına sahip İngiltere'yi tedirgin etti.\n\n"
 "<b>Metne göre Fransa ve İngiltere'nin Almanya'ya karşı tutumunu etkileyen başlıca sebepler aşağıdakilerin hangisinde doğru verilmiştir?</b>",
 ["Fransa: Kaybettiği toprağı geri alma isteği · İngiltere: Denizlerdeki üstünlüğünün tehlikeye girmesi",
  "Fransa: Denizlerdeki üstünlüğünün tehlikeye girmesi · İngiltere: Kaybettiği toprağı geri alma isteği",
  "Fransa: Balkanlarda Slav halklarını birleştirme isteği · İngiltere: Kaybettiği toprağı geri alma isteği",
  "Fransa: Kaybettiği toprağı geri alma isteği · İngiltere: Balkanlarda Slav halklarını birleştirme isteği"],
 ["Ters ilişki: Sebepler yer değiştirmiş.", "Karıştırılan kavram: Slavları birleştirme Rusya'nın amacıdır.",
  "Karıştırılan kavram: Pan-Slavizm İngiltere'nin politikası değildir."],
 "Fransa-Almanya: Alsas-Loren; İngiltere-Almanya: deniz ve ticaret rekabeti.",
 "Alsas-Loren Almanya'ya geçti → Fransa'nın intikam isteği. Alman donanması büyüdü → İngiltere tedirgin.",
 beceri="neden-sonuç", kok_tipi="olumlu"))

# 7 · K9 D/Y · orta (ağaç değil, kartlar)
S.append(q("görselli", "kolay", "K9",
 "Yukarıdaki kartlarda Birinci Dünya Savaşı öncesiyle ilgili üç bilgi verilmiştir. Elif, kartlardaki bilgileri sırasıyla doğru (D) ya da yanlış (Y) olarak değerlendirecektir.\n\n"
 "<b>Elif'in bütün değerlendirmeleri doğru olduğuna göre aşağıdakilerden hangisini elde etmiştir?</b>",
 ["Y - D - D", "D - D - Y", "D - Y - D", "Y - Y - D"],
 ["Karıştırılan kavram: İtalya İttifak'ta başlamış, sonra taraf değiştirmiştir.", "Kavram yanılgısı: Rusya Pan-Slavizm'i desteklemiştir.",
  "Kavram yanılgısı: Rusya'nın Balkan politikası doğrudur."],
 "İtalya Üçlü İttifak'taydı, 1915'te İtilaf'a geçti. Rusya Pan-Slavizm ile Balkan Slavlarını destekledi. Almanya Berlin-Bağdat demiryolunu Osmanlı ile planladı.",
 "1. kart Y (İtalya önce İttifak'taydı), 2. kart D, 3. kart D.",
 cevap="A", sabit=True, kok_tipi="olumlu",
 g=("ust", "V30", ["İtalya, savaştan önce kurulan Üçlü İtilaf'ın kurucu üyesidir.",
                    "Rusya, Balkanlardaki Slav halklarını kendi önderliğinde birleştirmek istemiştir.",
                    "Almanya, Osmanlı topraklarından geçerek Bağdat'a uzanan bir demiryolu yapmak istemiştir."], [], 46, __import__("arac").kart_ek(3, "123")),
 beceri="değerlendirme", cizim="Üç kart, I-II-III sırası."))

# 8 · K2 harita · zor (Berlin-Bağdat & İngiliz yolu)
S.append(q("görselli + bağlam", "zor", "K2",
 "Haritada kırmızı çizgi, Almanya'nın Osmanlı Devleti ile birlikte yapmayı planladığı Berlin-Bağdat demiryolunu; mavi kesikli çizgi ise İngiltere'nin "
 "Hindistan'a uzanan deniz ticaret yolunu göstermektedir.\n\n<b>Haritaya göre İngiltere'nin bu demiryolu projesine karşı çıkmasının sebebi aşağıdakilerden hangisidir?</b>",
 ["Demiryolunun Basra Körfezi'ne ulaşarak İngiltere'nin sömürge yolunu tehdit etmesi",
  "Demiryolunun Rusya'nın Boğazlara inmesini kolaylaştırması",
  "Demiryolunun Fransa'nın Alsas-Loren'i geri almasını sağlaması",
  "Demiryolunun İngiltere'yi Avrupa'dan ayırarak kara ticaretini durdurması"],
 ["Karıştırılan kavram: Hat Rusya ile ilgili değildir.", "Doğru ama ilgisiz: Alsas-Loren Almanya-Fransa sorunudur.",
  "Veri okuma: İngiltere'nin ticaret yolu denizdedir; hat onu Avrupa'dan ayırmaz."],
 "Berlin-Bağdat demiryolu Almanya'yı Basra Körfezi'ne ulaştırarak İngiltere'nin Hindistan yoluna yakınlaştırıyordu.",
 "Kırmızı çizginin ucu Basra Körfezi, mavi yolun geçtiği Süveyş ve Hindistan'a yakın.",
 g=("ust", "V19", [], ["", "", "", "", ""]), beceri="harita okuma", cizim="Mavi kesik deniz yolu, kırmızı demiryolu."))

# 9 · K10 hata bulma · orta (numaralı not)
S.append(q("görselli", "orta", "K10",
 "Kerem, Birinci Dünya Savaşı'nın sebepleri ile ilgili aşağıdaki notları hazırlamıştır. Öğretmeni, notlardan birinde hata olduğunu söylemiştir.\n\n"
 "<b>Kerem'in hatalı notu hangisidir?</b>",
 ["1", "2", "3", "4"],
 ["Kavram yanılgısı: Sanayi İnkılabı ham madde ihtiyacını artırmıştır; not doğru.",
  "Kavram yanılgısı: Fransız İhtilali milliyetçiliği yaymıştır; not doğru.", "Kavram yanılgısı: Suikast savaşın bahanesidir; not doğru."],
 "Savaşın asıl sebepleri sömürgecilik, milliyetçilik, bloklaşma ve silahlanmadır; Saraybosna suikastı yalnız bahanedir.",
 "3. not: Osmanlı, savaş başladıktan sonra (Kasım 1914) savaşa girmiştir; savaşın çıkış sebebi değildir.",
 cevap="C", sabit=True, kok_tipi="olumlu",
 g=("gk", "numarali", "Kerem'in notları: Savaşın sebepleri", ["Sanayi İnkılabı, devletlerin ham madde ihtiyacını artırdı.",
     "Fransız İhtilali'nin yaydığı milliyetçilik, çok uluslu imparatorlukları zayıflattı.",
     "Osmanlı Devleti'nin Rus limanlarını bombalaması, Avrupa'da savaşı başlatan ilk olaydır.",
     "Saraybosna suikastı, savaşın başlaması için bir bahane oldu."]), beceri="hata bulma"))

# 10 · K13 görüş · zor (metin, uzun şık değil)
S.append(q("bağlam", "zor", "K13",
 "28 Haziran 1914'te Avusturya-Macaristan veliahdı, Saraybosna'da bir Sırp milliyetçisi tarafından öldürüldü. Bir ay sonra Avusturya-Macaristan Sırbistan'a savaş açtı. "
 "Birkaç gün içinde Rusya Sırbistan'ın, Almanya Avusturya-Macaristan'ın yanında savaşa girdi; ardından Fransa ve İngiltere de savaşa katıldı.\n\n"
 "Bu gelişmeleri yorumlayan üç öğrenciden\n• Can: “Bloklaşma, iki devlet arasındaki sorunun kısa sürede genel bir savaşa dönüşmesine yol açmıştır.”\n"
 "• Ece: “Savaşın tek sebebi suikasttır; suikast olmasaydı devletler arasında hiçbir sorun kalmayacaktı.”\n"
 "• Yusuf: “Rusya'nın Sırbistan'ı desteklemesi, Pan-Slavizm politikasıyla ilgilidir.”\n\n<b>hangilerinin yorumu doğrudur?</b>",
 ["Can ve Yusuf", "Yalnız Can", "Yalnız Ece", "Ece ve Yusuf"],
 ["Eksik adım: Yusuf'un yorumu da doğrudur.", "Kavram yanılgısı: Suikast bahanedir, asıl sebepler önceden vardı.",
  "Kavram yanılgısı: Ece'nin yorumu yanlıştır."],
 "Suikast savaşın bahanesidir; bloklaşma yerel bir krizi dünya savaşına çevirmiştir. Rusya, Pan-Slavizm nedeniyle Sırbistan'ı desteklemiştir.",
 "Can D, Ece Y, Yusuf D.", kok_tipi="olumlu", beceri="değerlendirme"))

# 11 · K8 boşluk (tablo) · orta
S.append(q("görselli", "kolay", "K8",
 "Yukarıdaki tabloda Birinci Dünya Savaşı öncesinde bazı devletlerin amaçları verilmiş, iki hücre boş bırakılmıştır.\n\n"
 "<b>Tablodaki (1) ve (2) numaralı yerlere aşağıdakilerden hangileri yazılmalıdır?</b>",
 ["(1) Boğazları ele geçirip sıcak denizlere inmek · (2) Avusturya'daki Trento ve Trieste'yi almak",
  "(1) Alsas-Loren'i geri almak · (2) Boğazları ele geçirip sıcak denizlere inmek",
  "(1) Avusturya'daki Trento ve Trieste'yi almak · (2) Alsas-Loren'i geri almak",
  "(1) Denizlerdeki üstünlüğünü korumak · (2) Berlin-Bağdat demiryolunu bitirmek"],
 ["Karıştırılan kavram: Alsas-Loren Fransa'nın amacıdır.", "Ters ilişki: İki amaç yer değiştirmiş ve İtalya ile Fransa karıştırılmış.",
  "Karıştırılan kavram: Bu amaçlar İngiltere ve Almanya'ya aittir."],
 "Rusya: Boğazlar ve sıcak denizler; İtalya: Trento-Trieste (Avusturya'dan toprak).",
 "Satırlar: Fransa → Alsas-Loren, Rusya → (1), İtalya → (2).",
 g=("gk", "tablo_svg", ["Devlet", "Savaş öncesi amacı"], [["Fransa", "Alsas-Loren'i geri almak"], ["Rusya", "(1) ……………"], ["İtalya", "(2) ……………"]]),
 beceri="tablo okuma"))

# 12 · Tip3c varsayım · zor
S.append(q("bağlam + uzun şıklı", "orta", "Tip3c",
 "Bir tarih dergisinde şu soru tartışılmıştır: “Avrupa devletleri 1914'ten önce ittifak bloklarına ayrılmamış olsaydı, Saraybosna suikastından sonra ne olurdu?”\n\n"
 "<b>Bu soruya verilebilecek en tutarlı cevap aşağıdakilerden hangisidir?</b>",
 ["Avusturya-Macaristan ile Sırbistan arasındaki kriz büyük olasılıkla iki devlet arasında kalır, kısa sürede bütün Avrupa'ya yayılan bir savaşa dönüşmezdi.",
  "Suikast hiç yaşanmaz, Avusturya-Macaristan ile Sırbistan arasındaki bütün sorunlar kendiliğinden çözülürdü.",
  "Sömürge yarışı ve silahlanma tamamen sona erer, Avrupa'da sanayi üretimi durma noktasına gelirdi.",
  "Osmanlı Devleti, Balkanlarda kaybettiği bütün toprakları savaşmadan geri alırdı."],
 ["Kavram yanılgısı: Bloklar suikastı önleyemezdi; suikast milliyetçilikle ilgilidir.",
  "Aşırı genelleme: Bloklaşmanın olmaması diğer sebepleri ortadan kaldırmaz.", "Metinde yok: Dayanaksız bir çıkarımdır."],
 "Bloklaşma, iki devlet arasındaki krizin müttefikler zinciriyle dünya savaşına dönüşmesine neden olmuştur.",
 "Varsayım bloklaşmayı kaldırır; o zaman zincirleme savaşa giriş olmaz.", beceri="varsayım"))

# 13 · K12 ağaç · zor
S.append(q("görselli", "zor", "K12",
 "Yukarıdaki etkinlikte öğrenci, Y1'den başlayarak her yargıyı doğru (D) ya da yanlış (Y) olarak değerlendirip ilerleyecek ve bir çıkışa ulaşacaktır.\n\n"
 "<b>Bütün değerlendirmeleri doğru yapan öğrenci hangi çıkışa ulaşır?</b>",
 ["1", "2", "3", "5"],
 ["Kavram yanılgısı: Y2 doğru sanılmış (D-D-D).", "Kavram yanılgısı: Y2 doğru, Y3 yanlış sanılmış (D-D-Y).", "Kavram yanılgısı: Y1 yanlış, Y2 doğru sanılmış (Y-D-D)."],
 "Sanayi İnkılabı ham madde-pazar ihtiyacını doğurdu (D). Osmanlı savaş başladığında tarafsızlığını ilan etmiş, sonra İttifak yanında girmiştir; İtilaf'ın kurucusu değildir (Y). ABD 1917'de savaşa katılmıştır (D).",
 "Y1 D → Y2 Y → Y3 D → 3. çıkış.",
 cevap="C", sabit=True, kok_tipi="olumlu",
 g=("gk", "agac", ["Sanayi İnkılabı, devletleri ham madde ve pazar arayışına yöneltti.", "Osmanlı Devleti, Üçlü İtilaf bloğunun kurucu üyelerindendir.",
                   "ABD, savaşın ilerleyen yıllarında savaşa katıldı."]), beceri="değerlendirme"))

# ---- açık uçlu (OYSS) ----
O = [
 oy("Aşağıdaki şemada Birinci Dünya Savaşı'nın sebeplerinden biri verilmiştir:\nSanayi İnkılabı → üretim arttı → ham madde ve pazar ihtiyacı → ?",
    [("Şemada “?” ile gösterilen yere gelecek gelişmeyi yazınız.", 10, "Sömürge yarışı / sömürgecilik rekabeti (devletler arasında sömürge paylaşımı rekabeti)."),
     ("Bu gelişmenin Almanya ile İngiltere arasındaki ilişkiyi nasıl etkilediğini açıklayınız.", 15,
      "Geç sanayileşen Almanya yeni sömürge ve pazar ararken en geniş sömürgelere sahip İngiltere ile rekabete girdi; iki devlet arasında ekonomik ve askerî gerginlik arttı (rekabet 8, gerginlik/düşmanlık 7).")]),
 oy("1914 öncesinde Avrupa'da iki blok oluştu: Üçlü İttifak (Almanya, Avusturya-Macaristan, İtalya) ve Üçlü İtilaf (İngiltere, Fransa, Rusya).",
    [("Bloklaşmanın savaşın yayılmasına etkisini bir cümleyle açıklayınız.", 10,
      "İki devlet arasındaki bir sorunda müttefikler birbirini desteklemek zorunda kaldığından yerel kriz kısa sürede genel savaşa dönüştü."),
     ("İtalya'nın savaş sırasında taraf değiştirmesinin nedenini yazınız.", 10,
      "İtilaf devletlerinin İtalya'ya Avusturya-Macaristan'dan ve Osmanlı'dan toprak (Trento, Trieste, Anadolu'da pay) vaat etmesi; çıkarlarına uygun teklif.")],
    g=("ust", "V21", [], ["1", "2", "3", "4", "5", "6", "", ""]))
]
O[1]["uyaran_metin"] += " Haritada 1-6 numaralı halkalar Berlin, Viyana, Roma, Londra, Paris ve Petersburg'u göstermektedir."
O[1]["maddeler"].append(("Haritada numaralanan başkentlerden hangilerinin Üçlü İtilaf'a ait olduğunu numaralarıyla yazınız.", 5, "4 (Londra), 5 (Paris), 6 (Petersburg)."))
O.append(oy("Saraybosna suikastı (28 Haziran 1914) için bir tarihçi “Kıvılcım” benzetmesini kullanmıştır.",
    [("Bu benzetmeyle tarihçinin suikastı savaşın sebebi mi yoksa bahanesi mi olarak gördüğünü yazınız.", 10, "Bahanesi (başlatan olay); asıl sebepler önceden birikmişti."),
     ("Suikast öncesinde biriken sebeplerden ikisini yazınız.", 10, "Sömürgecilik, milliyetçilik, bloklaşma, silahlanma, Alsas-Loren, Balkan sorunu, Boğazlar… herhangi ikisi (5+5).")]))
if __name__ == "__main__": set_kaydet("1", 1, S, O, tohum=1)
