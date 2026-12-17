from arac import *
import arac
S = []
# 1 K5 sahne · orta
S.append(q("görselli", "orta", "K5",
 "Görselde, alttaki bantta adı ve tarihi yazan şehrin bir sokağı canlandırılmıştır. Bu şehirde yaşanan olay, Birinci Dünya Savaşı'nın başlamasına yol açmıştır.\n\n"
 "<b>Olayın yaşandığı sırada şehrin bağlı olduğu devlet ile olaydan sorumlu tutulan devlet aşağıdakilerin hangisinde doğru verilmiştir?</b>",
 ["Bağlı olduğu devlet: Avusturya-Macaristan · Sorumlu tutulan: Sırbistan", "Bağlı olduğu devlet: Sırbistan · Sorumlu tutulan: Avusturya-Macaristan",
  "Bağlı olduğu devlet: Osmanlı Devleti · Sorumlu tutulan: Sırbistan", "Bağlı olduğu devlet: Avusturya-Macaristan · Sorumlu tutulan: Rusya"],
 ["Ters ilişki: Devletler yer değiştirmiş.", "Kronoloji: Bosna-Hersek 1908'de Osmanlı'dan ayrılmıştır.", "Karıştırılan kavram: Rusya Sırbistan'ı desteklemiş, suçlanan Sırbistan olmuştur."],
 "Saraybosna, 1908'den beri Avusturya-Macaristan'a bağlı Bosna-Hersek'in merkeziydi; Avusturya suikasttan Sırbistan'ı sorumlu tuttu.",
 "Bantta Saraybosna, 28 Haziran 1914.", g=("ust", "V06", ["Saraybosna · 28 Haziran 1914"], [], 46), beceri="çıkarım"))

# 2 K8 yakınsak şema · kolay
S.append(q("görselli", "kolay", "K8",
 "Yukarıdaki şemada dört gelişme, ortak bir sonuca bağlanmış; sonuç kutusu boş bırakılmıştır.\n\n<b>Sonuç kutusuna aşağıdakilerden hangisi yazılmalıdır?</b>",
 ["Üçlü İtilaf'ın oluşması", "Üçlü İttifak'ın kurulması", "İtalya'nın siyasi birliğini kurması", "Berlin-Bağdat demiryolunun tamamlanması"],
 ["Ters ilişki: Sebepler Almanya'ya karşı birleşmeyi anlatır.", "İlgisiz: Şemadaki gelişmelerle ilgisi yoktur.", "İlgisiz: Şemadaki gelişmelerin sonucu değildir."],
 "Fransa'nın Alsas-Loren davası, İngiltere'nin deniz kaygısı ve Rusya'nın Balkan rekabeti, Almanya'ya karşı Üçlü İtilaf'ı doğurmuştur.", "Üç devletin Almanya'ya karşı kaygıları → Üçlü İtilaf.",
 g=("ust", "V08", ["Fransa: Alsas-Loren'i geri alma isteği", "İngiltere: Alman donanmasından kaygı", "Rusya: Balkanlarda Avusturya ile rekabet", "Almanya'nın Rusya ile antlaşmayı yenilememesi", "?"], [], 42),
 beceri="neden-sonuç"))

# 3 K7 karşılaştırma Venn · orta
S.append(q("görselli", "orta", "K7",
 "Yukarıdaki şemada iki politikanın kendine özgü birer özelliği yazılmış, ortak özelliğin yazılacağı bölüm boş bırakılmıştır.\n\n<b>Şemadaki “?” yerine aşağıdakilerden hangisi yazılabilir?</b>",
 ["Aynı soydan toplulukları tek bir devlette birleştirmeyi amaçlar.", "Balkanlardaki Slav halklarını destekler.", "Almanca konuşan toplulukları hedef alır.", "Sömürgelerdeki ham maddeleri paylaşmayı amaçlar."],
 ["Kapsam: Yalnız Pan-Slavizme aittir.", "Kapsam: Yalnız Pan-Germenizme aittir.", "İlgisiz: İki politika da soy birliğine dayanır."],
 "Pan-Slavizm ve Pan-Germenizm, milliyetçiliğin etkisiyle aynı soydan halkları birleştirmeyi amaçlayan politikalardır.", "Ortak özellik ikisinde de olmalı.",
 g=("gk", "venn", "Pan-Slavizm", "Pan-Germenizm", ["Rusya'nın önderliğinde"], ["?"], ["Almanya'nın önderliğinde"]), beceri="karşılaştırma"))

# 4 K10 ikonlu tablo · orta
S.append(q("görselli", "orta", "K10",
 "Yukarıdaki tabloda simgelerle gösterilen dört gelişme, örnekleri ve ilgili devletleriyle verilmiştir. Tablonun bir satırındaki “ilgili devlet” bilgisi yanlıştır.\n\n"
 "<b>Yanlış bilgi tablonun kaçıncı satırındadır?</b>",
 ["1", "2", "3", "4"],
 ["Kavram yanılgısı: Sanayi rekabeti Almanya ve İngiltere arasındadır.", "Kavram yanılgısı: Donanma yarışı İngiltere ile Almanya arasındadır.", "Kavram yanılgısı: Silahlı barış bütün büyük devletleri kapsar."],
 "Süveyş ve Hindistan yolu İngiltere'nin sömürge yoludur.", "3. satırda “Rusya” yanlış; doğrusu İngiltere.", cevap="C", sabit=True,
 g=("ust", "V14", ["Gelişme", "Örnek", "İlgili devlet", "Sanayileşme", "Ham madde ve pazar arayışı", "Almanya, İngiltere", "Silahlanma", "Büyük savaş gemisi yarışı", "İngiltere, Almanya",
                    "Sömürge yolları", "Süveyş ve Hindistan yolu", "Rusya", "Silahlı barış", "Savaşsız silahlanma (1871-1914)", "Bütün büyük devletler"], [], 40),
 beceri="hata bulma"))

# 5 K2 grafik · zor
S.append(q("grafikli + bağlam", "zor", "K2",
 "Grafikte Osmanlı Devleti'nin Avrupa kıtasındaki topraklarının 1800-1913 yılları arasındaki değişimi temsilî olarak verilmiştir.\n\n"
 "<b>Grafikteki değişim, Birinci Dünya Savaşı'nın sebepleriyle birlikte değerlendirildiğinde aşağıdakilerden hangisine ulaşılabilir?</b>",
 ["Milliyetçilik akımı Balkanlarda yeni devletlerin doğmasına yol açmış, bölgedeki boşluk büyük devletlerin rekabetini artırmıştır.",
  "Osmanlı Devleti 1878'den sonra Balkanlarda yeniden toprak kazanmaya başlamıştır.",
  "Osmanlı Devleti'nin toprak kaybı, Avrupa devletleri arasındaki gerginliği tamamen sona erdirmiştir.",
  "Balkanlardaki değişim yalnız sanayileşmeyle açıklanabilir; milliyetçiliğin etkisi olmamıştır."],
 ["Veri okuma: Grafik sürekli azalmaktadır.", "Ters ilişki: Boşluk rekabeti artırmıştır.", "Aşırı genelleme: Balkan devletleri milliyetçilikle kurulmuştur."],
 "Osmanlı'nın Balkanlardan çekilmesi, Balkan milliyetçiliğini ve Rusya ile Avusturya-Macaristan'ın bölgedeki rekabetini artırmıştır.",
 "480 → 30: sürekli kayıp; en büyük düşüş 1878-1913 (Balkan Savaşları).",
 g=("bar", "Osmanlı'nın Avrupa'daki toprakları (temsilî)", ["1800", "1830", "1878", "1913"], [480, 400, 280, 30], "bin km²", dict(renkler=["#9b1d3a"] * 4)),
 beceri="grafik yorumlama"))

# 6 K12 ağaç · zor
S.append(q("görselli", "zor", "K12",
 "Yukarıdaki etkinlikte Y1'den başlanarak her yargı doğru (D) ya da yanlış (Y) olarak değerlendirilip ilerlenecektir.\n\n<b>Bütün değerlendirmeleri doğru yapan öğrenci hangi çıkışa ulaşır?</b>",
 ["2", "5", "6", "8"],
 ["Kavram yanılgısı: Y1 doğru, Y3 yanlış sanılmış (D-D-Y).", "Kavram yanılgısı: Y3 doğru sanılmış (Y-D-D).", "Kavram yanılgısı: Y2 yanlış sanılmış (Y-Y-Y)."],
 "Sırbistan notanın bir maddesini reddetti (Y1 yanlış). Almanya Avusturya'ya koşulsuz destek verdi (Y2 doğru). Belçika tarafsızdı (Y3 yanlış).", "Y → D → Y = 6.",
 cevap="C", sabit=True, g=("gk", "agac", ["Sırbistan, Avusturya-Macaristan'ın notasındaki bütün şartları kabul etti.", "Almanya, Temmuz 1914'te Avusturya-Macaristan'a destek sözü verdi.",
                                          "Belçika, savaş başladığında Almanya'nın müttefikiydi."]), beceri="değerlendirme"))

# 7 K3 olumsuz · kolay
S.append(q("bağlam", "kolay", "K3",
 "Avusturya-Macaristan, 1867'den itibaren Avusturya ve Macaristan'ın tek hükümdar altında birleşmesiyle oluşan bir imparatorluktu.\n\n"
 "<b>Avusturya-Macaristan'ın Birinci Dünya Savaşı öncesindeki durumuyla ilgili aşağıdakilerden hangisi <u>söylenemez</u>?</b>",
 ["Dünyanın dört bir yanına yayılmış geniş denizaşırı sömürgelere sahipti.", "Birçok farklı milletten oluşuyordu.",
  "Balkanlarda etkisini artırmak istiyordu.", "Sırbistan ile arasında ciddi bir düşmanlık vardı."],
 ["Doğru yargı: Çok uluslu bir imparatorluktu.", "Doğru yargı: Bosna-Hersek'i ilhak etmişti.", "Doğru yargı: Sırp milliyetçiliği yüzünden düşmanlık vardı."],
 "Avusturya-Macaristan bir kara imparatorluğuydu; denizaşırı sömürge yarışında İngiltere ve Fransa gibi değildi.", "Geniş sömürge → İngiltere, Fransa."))

# 8 K2 uzun şıklı · zor
S.append(q("bağlam + uzun şıklı", "zor", "K2",
 "ABD, 1823'ten itibaren Avrupa'nın işlerine karışmama, Avrupa devletlerinin de Amerika kıtasına karışmasını istememe politikası izledi. "
 "Birinci Dünya Savaşı'nın ilk üç yılında tarafsız kalan ABD, 1917'de bu politikadan ayrılarak savaşa katıldı.\n\n<b>Bu bilgilerden hareketle aşağıdakilerden hangisi söylenebilir?</b>",
 ["Savaş, geleneksel olarak Avrupa'dan uzak duran devletleri bile içine çekecek kadar genişlemiş ve gerçek anlamda bir dünya savaşına dönüşmüştür.",
  "ABD, savaşın başından itibaren İttifak devletlerinin yanında savaşmıştır.",
  "ABD'nin savaşa katılması, Avrupa'daki bloklaşmanın başlamasına yol açmıştır.",
  "ABD, Avrupa'nın işlerine karışmama politikasını savaştan önce terk etmiş ve Üçlü İtilaf'ı kurmuştur."],
 ["Metinle çelişir: ABD önce tarafsız kalmış, sonra İtilaf'a katılmıştır.", "Kronoloji: Bloklaşma 1882-1907 arasındadır.", "Metinle çelişir: ABD politikasını 1917'de değiştirmiştir."],
 "Savaşın genişlemesi, Avrupa dışındaki büyük güçleri de savaşa sokmuştur.", "Karışmama politikası + 1917'de katılma → savaşın kapsamı genişlemiş."))

# 9 K6 eşleştirme · kolay
S.append(q("görselli", "kolay", "K6",
 "Yukarıdaki şemada Birinci Dünya Savaşı öncesindeki bazı politikalar ve istekler ile bunları savunan devletler karışık olarak verilmiştir.\n\n<b>Doğru eşleştirme aşağıdakilerden hangisidir?</b>",
 ["I-b, II-d, III-a, IV-c", "I-d, II-b, III-a, IV-c", "I-b, II-d, III-c, IV-a", "I-b, II-a, III-d, IV-c"],
 ["Ters ilişki: Rusya ile Almanya karıştırılmış.", "Karıştırılan kavram: Fransa ile İtalya karıştırılmış.", "Karıştırılan kavram: Almanya ile Fransa karıştırılmış."],
 "Pan-Slavizm Rusya, Pan-Germenizm Almanya, Alsas-Loren davası Fransa, Trento-Trieste isteği İtalya.", "I-b, II-d, III-a, IV-c.",
 g=("gk", "eslestir", [("I", "Pan-Slavizm"), ("II", "Pan-Germenizm"), ("III", "Alsas-Loren'i geri alma"), ("IV", "Trento ve Trieste'yi alma")],
    [("a", "Fransa"), ("b", "Rusya"), ("c", "İtalya"), ("d", "Almanya")], "Politika / istek", "Devlet"), kok_tipi="eşleştirme", beceri="eşleştirme"))

# 10 K1 öncüllü gazete · orta
S.append(q("öncüllü + görselli", "orta", "K1",
 "Yukarıda Temmuz 1914'ün son haftasında yayımlanan bir gazete haberi canlandırılmıştır.\n\n"
 "Habere göre,\nI. Savaşı önlemek için diplomatik girişimlerde bulunulmuştur.\nII. Almanya, konferans önerisine sıcak bakmamıştır.\n"
 "III. Konferans toplanmış ve savaş bir yıl ertelenmiştir.\n\n<b>yargılarından hangilerine ulaşılabilir?</b>",
 ["Yalnız I", "Yalnız III", "I ve II", "I, II ve III"],
 ["Eksik adım: Berlin'in öneriyi kabul etmemesi II'yi gösterir.", "Belgeyle çelişir: Konferans toplanmamıştır.", "Belgeyle çelişir: III yanlıştır."],
 "Temmuz Krizi'nde İngiltere'nin konferans önerisi sonuçsuz kalmış, kriz birkaç gün içinde savaşa dönüşmüştür.", "Öneri → I; Berlin kabul etmedi → II; III yok.",
 cevap="C", sabit=True, g=("ust", "V16", ["İNGİLTERE'DEN BARIŞ KONFERANSI ÖNERİSİ", "Berlin öneriyi kabul etmedi",
                                          "Londra, Avusturya-Macaristan ile Sırbistan arasındaki sorunun dört büyük devletin katılacağı bir konferansta çözülmesini önerdi. Berlin, sorunun yalnız iki devleti ilgilendirdiğini bildirdi."], [], 40),
 beceri="kaynak yorumlama"))

# 11 K13 görüş · orta
S.append(q("bağlam", "orta", "K13",
 "“Sanayi İnkılabı Birinci Dünya Savaşı'nı nasıl etkiledi?” sorusuna iki öğrenci şu cevapları vermiştir:\n\n"
 "• Emre: “Sanayi İnkılabı, ham madde ve pazar ihtiyacını artırarak sömürge rekabetine yol açtı.”\n"
 "• Defne: “Sanayi İnkılabı, seri silah üretimini kolaylaştırarak silahlanma yarışını hızlandırdı.”\n\n<b>Öğrencilerin cevapları için aşağıdakilerden hangisi söylenebilir?</b>",
 ["İki öğrenci de Sanayi İnkılabı'nın savaşa giden süreçteki farklı bir etkisini doğru açıklamıştır.", "Yalnız Emre'nin cevabı doğrudur; sanayinin silahlanmayla ilgisi yoktur.",
  "Yalnız Defne'nin cevabı doğrudur; sanayi sömürgecilikle ilgili değildir.", "İki cevap da yanlıştır; Sanayi İnkılabı yalnız tarımı etkilemiştir."],
 ["Kavram yanılgısı: Sanayi seri silah üretimini sağlamıştır.", "Kavram yanılgısı: Sanayi ham madde ihtiyacını doğurmuştur.", "Kavram yanılgısı: Sanayi İnkılabı üretimi ve ticareti değiştirmiştir."],
 "Sanayi İnkılabı hem sömürgeciliği hem de silahlanmayı besleyerek savaşa giden süreci hızlandırmıştır.", "Emre D, Defne D.", beceri="değerlendirme"))

# 12 K9 D/Y · kolay
S.append(q("bağlam", "kolay", "K9",
 "Balkan Savaşları (1912-1913) ile ilgili aşağıdaki bilgiler verilmiştir:\n\n• Osmanlı Devleti, Rumeli'deki topraklarının büyük bölümünü kaybetti.\n"
 "• Sırbistan, savaşlardan toprak ve nüfusunu artırarak çıktı.\n• Bulgaristan, savaşların sonunda en çok toprak kazanan ve hiç toprak kaybetmeyen devlet oldu.\n\n"
 "<b>Bilgiler sırasıyla doğru (D) ya da yanlış (Y) olarak değerlendirildiğinde hangisi elde edilir?</b>",
 ["D - D - Y", "D - Y - Y", "Y - D - D", "D - D - D"],
 ["Kavram yanılgısı: Sırbistan güçlenmiştir.", "Kavram yanılgısı: Osmanlı büyük toprak kaybetmiştir.", "Kavram yanılgısı: Bulgaristan II. Balkan Savaşı'nda toprak kaybetmiştir."],
 "Bulgaristan II. Balkan Savaşı'nda kazandığı toprakların bir kısmını kaybetti; bu yüzden Birinci Dünya Savaşı'nda İttifak'a katıldı.", "D, D, Y.",
 cevap="A", sabit=True))

O = [
 oy("Saraybosna, 1908'den beri Avusturya-Macaristan'a bağlı Bosna-Hersek'in merkeziydi. 28 Haziran 1914'te burada Avusturya-Macaristan veliahdı bir Sırp milliyetçisi tarafından öldürüldü.",
    [("Avusturya-Macaristan'ın bu olaydan hangi devleti sorumlu tuttuğunu yazınız.", 5, "Sırbistan."),
     ("Bu olayın savaşın “sebebi” değil “bahanesi” sayılmasının nedenini açıklayınız.", 10, "Savaşa yol açan sömürgecilik, milliyetçilik, bloklaşma ve silahlanma gibi sebepler önceden birikmişti; suikast yalnız savaşı başlatan olaydı.")]),
 oy("Grafikte Osmanlı Devleti'nin Avrupa'daki topraklarının 1800'de yaklaşık 480, 1913'te yaklaşık 30 bin km² olduğu görülmektedir.",
    [("Osmanlı'nın Balkanlarda toprak kaybetmesinde etkili olan akımı yazınız.", 5, "Milliyetçilik."),
     ("Osmanlı'nın Balkanlardan çekilmesinin Rusya ile Avusturya-Macaristan arasındaki ilişkiyi nasıl etkilediğini açıklayınız.", 10, "Bölgede doğan boşluğu doldurmak için iki devletin rekabeti arttı; Rusya Slavları, Avusturya kendi yayılmasını destekledi; gerginlik büyüdü.")],
    g=("bar", "Osmanlı'nın Avrupa'daki toprakları (temsilî)", ["1800", "1830", "1878", "1913"], [480, 400, 280, 30], "bin km²", dict(renkler=["#9b1d3a"] * 4))),
 oy("Temmuz 1914'te İngiltere, Avusturya-Macaristan ile Sırbistan arasındaki sorunun dört büyük devletin katılacağı bir konferansta çözülmesini önerdi; Almanya bunu kabul etmedi.",
    [("İngiltere'nin konferans önerisindeki amacını yazınız.", 5, "Krizi barışçı yolla çözüp büyük bir savaşı önlemek."),
     ("Önerinin kabul edilmemesinin krize etkisini açıklayınız.", 10, "Diplomatik çözüm yolu kapandı; Avusturya savaş ilan etti, bloklar zincirleme olarak savaşa girdi.")]),
 oy("ABD 1823'ten beri Avrupa'nın işlerine karışmama politikası izliyordu; ancak 1917'de Birinci Dünya Savaşı'na katıldı.",
    [("ABD'nin savaşa hangi blokta katıldığını yazınız.", 5, "İtilaf devletlerinin yanında."),
     ("ABD'nin geleneksel politikasından ayrılmasının iki nedenini yazınız.", 10, "Alman denizaltılarının ticaret ve yolcu gemilerini batırması; İtilaf'a verdiği borçlar ve ticari çıkarları… herhangi ikisi (5+5).")]),
]
if __name__ == "__main__": set_kaydet("1", 9, S, O, tohum=1)
