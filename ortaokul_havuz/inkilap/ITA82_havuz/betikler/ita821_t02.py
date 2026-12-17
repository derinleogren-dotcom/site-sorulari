from arac import *
S = []
# 1 K6 eşleştirme · kolay
S.append(q("görselli", "kolay", "K6",
 "Yukarıdaki şemada Birinci Dünya Savaşı'na katılan bazı devletler ile bu devletlerin savaştaki amaçları karışık olarak verilmiştir.\n\n"
 "<b>Devletler ile amaçlarının doğru eşleştirilmesi aşağıdakilerden hangisidir?</b>",
 ["I-c, II-a, III-d, IV-b", "I-a, II-c, III-d, IV-b", "I-c, II-a, III-b, IV-d", "I-b, II-a, III-d, IV-c"],
 ["Karıştırılan kavram: İngiltere ile Almanya'nın amaçları karıştırılmış.", "Karıştırılan kavram: Avusturya-Macaristan ile Japonya karıştırılmış.",
  "Karıştırılan kavram: İngiltere ile Japonya karıştırılmış."],
 "İngiltere sömürgelerini ve deniz üstünlüğünü korumak, Almanya yeni sömürgeler ve Basra'ya ulaşmak, Avusturya-Macaristan Balkanlarda Slav milliyetçiliğini bastırıp yayılmak, Japonya Uzak Doğu'daki Alman topraklarını almak istemiştir.",
 "I İngiltere-c, II Almanya-a, III Avusturya-Macaristan-d, IV Japonya-b.",
 g=("gk", "eslestir", [("I", "İngiltere"), ("II", "Almanya"), ("III", "Avusturya-Macaristan"), ("IV", "Japonya")],
    [("a", "Yeni sömürgeler edinmek, Berlin-Bağdat demiryoluyla Basra Körfezi'ne ulaşmak"), ("b", "Uzak Doğu'daki Alman topraklarını ele geçirmek"),
     ("c", "Sömürgelerini ve denizlerdeki üstünlüğünü korumak"), ("d", "Balkanlarda Slav milliyetçiliğini bastırıp bölgede yayılmak")], "Devlet", "Savaştaki amacı"),
 kok_tipi="eşleştirme", beceri="eşleştirme"))

# 2 K4 hesap · orta (sütun grafiği)
S.append(q("grafikli", "orta", "K4",
 "Grafikte 1914 yılında bazı Avrupa devletlerinin sahip olduğu sömürge topraklarının yaklaşık yüz ölçümleri temsilî olarak verilmiştir.\n\n"
 "<b>Grafiğe göre İngiltere ve Fransa'nın sömürgelerinin toplamı, Almanya ve İtalya'nın sömürgelerinin toplamının yaklaşık kaç katıdır?</b>",
 ["4", "7", "9", "11"],
 ["Veri okuma: Yalnız Fransa ile Almanya-İtalya oranlanmış ya da değer yanlış okunmuş.", "İşlem hatası: Bölme yanlış yapılmış.",
  "Veri okuma: Yalnız İngiltere ile Almanya karşılaştırılmış (33 ÷ 3)."],
 "Siyasi birliğini geç kuran Almanya ve İtalya'nın sömürgeleri az olduğu için sömürge paylaşımı rekabeti artmıştır.",
 "(33 + 11) ÷ (3 + 2) = 44 ÷ 5 ≈ 9.", cevap="C", sabit=True,
 g=("bar", "Sömürge toprakları, 1914 (temsilî)", ["İngiltere", "Fransa", "Almanya", "İtalya"], [33, 11, 3, 2], "milyon km²"),
 beceri="grafik yorumlama"))

# 3 K3 olumsuz · orta (harita)
S.append(q("görselli", "kolay", "K3",
 "Haritadaki mavi oklar Rusya'nın Balkanlara ve Boğazlara yönelik politikasını, kırmızı ok ise Avusturya-Macaristan'ın Bosna-Hersek'e yönelik politikasını göstermektedir. "
 "Rusya, Pan-Slavizm adı verilen politikayla Balkanlardaki Slav halklarını kendi önderliğinde birleştirmek istiyordu.\n\n"
 "<b>Haritadaki politikalarla ilgili aşağıdakilerden hangisi <u>söylenemez</u>?</b>",
 ["Rusya ile Almanya, Balkanlarda aynı amaç için iş birliği yapmıştır.", "Rusya ile Avusturya-Macaristan'ın Balkanlardaki çıkarları çatışmıştır.",
  "Rusya, Sırbistan gibi Slav devletlerini desteklemiştir.", "Rusya, Boğazlar yoluyla sıcak denizlere ulaşmak istemiştir."],
 ["Görselde var: Oklar Balkanlarda karşılaşıyor.", "Doğru yargı: Pan-Slavizm Sırbistan'ı destekler.", "Doğru yargı: Kesik ok Boğazlara uzanıyor."],
 "Rusya'nın Pan-Slavizm ve sıcak denizlere inme politikası, Avusturya-Macaristan ve Almanya ile çatışıyordu.",
 "Rusya ↔ Avusturya-Macaristan (Almanya'nın müttefiki) karşıt; iş birliği yok.",
 g=("ust", "V20", [], ["", "", "", ""]), beceri="harita okuma", cizim="Rusya'dan Belgrad ve İstanbul'a, Viyana'dan Saraybosna'ya oklar."))

# 4 K1 öncüllü · orta
S.append(q("öncüllü + bağlam", "orta", "K1",
 "Avusturya-Macaristan 1908'de, Osmanlı Devleti'ne bağlı Bosna-Hersek'i topraklarına kattığını ilan etti. Bölgede çok sayıda Sırp yaşıyordu ve Sırbistan, bu toprakları kendi devletine katmayı amaçlıyordu. "
 "1914'te Bosna-Hersek'in merkezi Saraybosna'da Avusturya-Macaristan veliahdı bir Sırp milliyetçisi tarafından öldürüldü.\n\n"
 "Buna göre,\nI. Balkanlarda Avusturya-Macaristan ile Sırbistan'ın çıkarları çatışmıştır.\nII. Saraybosna suikastının arka planında milliyetçilik akımı vardır.\n"
 "III. Bosna-Hersek, suikasttan önce Sırbistan'a bağlanmıştır.\n\n<b>yargılarından hangilerine ulaşılabilir?</b>",
 ["Yalnız I", "Yalnız III", "I ve II", "I, II ve III"],
 ["Eksik adım: Suikastçının Sırp milliyetçisi olması II'yi gösterir.", "Metinle çelişir: Bölge Avusturya-Macaristan'a katılmıştır.",
  "Metinle çelişir: III yanlıştır."],
 "Balkanlarda milliyetçilik ve büyük devletlerin çıkar çatışması, bölgeyi savaşın kıvılcımının çıktığı yer hâline getirmiştir.",
 "1908 ilhak + Sırbistan'ın hedefi → I. Sırp milliyetçisi → II. III metinle çelişir.", cevap="C", sabit=True))

# 5 K10 hata · kolay (kavram haritası)
S.append(q("görselli", "kolay", "K10",
 "Ece, Birinci Dünya Savaşı öncesinde kurulan bloklardan biri için yukarıdaki kavram haritasını hazırlamıştır. Haritadaki dallardan biri yanlıştır.\n\n"
 "<b>Ece'nin yanlış yazdığı dal aşağıdakilerden hangisidir?</b>",
 ["Almanya", "İngiltere", "Fransa", "Rusya"],
 ["Kavram yanılgısı: İngiltere İtilaf'tadır.", "Kavram yanılgısı: Fransa İtilaf'tadır.", "Kavram yanılgısı: Rusya İtilaf'tadır."],
 "Üçlü İtilaf: İngiltere, Fransa, Rusya. Almanya Üçlü İttifak'tadır.", "Almanya dalı yanlıştır.",
 g=("gk", "kavram", "Üçlü İtilaf", ["İngiltere", "Fransa", "Rusya", "Almanya"]), beceri="hata bulma"))

# 6 Tip3d düzeltme · zor (telgrafhane ilanı)
S.append(q("görselli + bağlam", "zor", "Tip3d",
 "Görselde 1914 yılında bir telgrafhanenin duvarına asılan ilan canlandırılmıştır. İlandaki bilgilerden yalnız altı çizili olan yanlıştır.\n\n"
 "<b>İlandaki bilginin doğru olması için altı çizili bölümün yerine aşağıdakilerden hangisi yazılmalıdır?</b>",
 ["İngiltere", "İtalya", "Avusturya-Macaristan", "Osmanlı Devleti"],
 ["Kavram yanılgısı: İtalya o sırada tarafsızlığını ilan etmişti.", "Ters ilişki: Avusturya-Macaristan Almanya'nın müttefikidir.",
  "Kronoloji: Osmanlı Devleti Kasım 1914'te Almanya'nın yanında savaşa girmiştir."],
 "Almanya'nın Fransa'ya ulaşmak için tarafsız Belçika'yı işgal etmesi, Belçika'nın tarafsızlığını güvence altına alan İngiltere'yi savaşa sokmuştur.",
 "Belçika işgali (4 Ağustos 1914) → İngiltere savaş ilanı.",
 g=("ust", "V26", ["4 AĞUSTOS 1914\nAlmanya'nın tarafsız Belçika'yı işgal etmesi üzerine RUSYA, Almanya'ya savaş ilan etti."], [], 44),
 beceri="düzeltme", cizim="Telgrafhane; ilan kâğıdında tarih ve yanlış ad (büyük harf = altı çizili bölüm)."))
S[-1]["kok"] = S[-1]["kok"].replace("yalnız altı çizili olan yanlıştır", "yalnız büyük harfle yazılan devlet adı yanlıştır").replace("altı çizili bölümün", "büyük harfle yazılan devlet adının")

# 7 K2 pasta · orta
S.append(q("grafikli", "orta", "K2",
 "Grafikte 1913 yılında dünya sanayi üretiminin devletlere göre yaklaşık dağılımı verilmiştir.\n\n"
 "<b>Grafikteki verilere ve dönemin koşullarına göre aşağıdakilerden hangisi söylenebilir?</b>",
 ["Almanya'nın sanayi üretimi İngiltere'yi geçmiş, bu durum iki devlet arasındaki ekonomik rekabeti artırmıştır.",
  "Fransa, dünyanın en büyük sanayi üreticisi olduğu için ham madde aramaya gerek duymamıştır.",
  "İngiltere'nin sanayi üretimi, diğer bütün devletlerin toplamından fazladır.",
  "Sanayi üretimi devletler arasında eşit dağıldığı için ekonomik rekabet yaşanmamıştır."],
 ["Veri okuma: Fransa'nın payı en küçüklerdendir.", "Veri okuma: İngiltere'nin payı %14'tür.", "Veri okuma: Dağılım eşit değildir."],
 "Sanayileşen devletler ham madde ve pazar için yarışmış; Almanya'nın yükselişi İngiltere ile rekabeti sertleştirmiştir.",
 "Almanya %16 > İngiltere %14.",
 g=("pasta", "Dünya sanayi üretimi, 1913 (yaklaşık)", [("ABD", 36), ("Almanya", 16), ("İngiltere", 14), ("Fransa", 6), ("Diğer", 28)]),
 beceri="grafik yorumlama"))

# 8 K8 eksik halka · orta (basamak)
S.append(q("görselli", "orta", "K8",
 "Yukarıdaki basamaklarda, Saraybosna suikastından sonra savaşın Avrupa'ya yayılma süreci soldan sağa doğru verilmiş; bir basamak boş bırakılmıştır.\n\n"
 "<b>Boş bırakılan basamağa aşağıdakilerden hangisi yazılmalıdır?</b>",
 ["Rusya, Sırbistan'ı korumak için ordusunu savaşa hazırladı.", "İtalya, İtilaf devletlerinin yanında savaşa katıldı.",
  "ABD, Almanya'ya savaş ilan etti.", "Osmanlı Devleti, İttifak devletlerinin yanında savaşa girdi."],
 ["Kronoloji: İtalya 1915'te savaşa katılmıştır.", "Kronoloji: ABD 1917'de savaşa girmiştir.",
  "Kronoloji: Osmanlı Kasım 1914'te savaşa girmiştir."],
 "Avusturya-Macaristan Sırbistan'a savaş açınca Rusya seferberlik ilan etti; Almanya da Rusya'ya ve Fransa'ya savaş açtı.",
 "Basamaklar: suikast → Avusturya'nın savaş ilanı → ? → Almanya'nın Rusya'ya savaş ilanı → Almanya'nın Belçika üzerinden Fransa'ya ilerlemesi.",
 g=("ust", "V28", ["Saraybosna suikastı", "Avusturya-Macaristan Sırbistan'a savaş açtı.", "?", "Almanya Rusya'ya savaş açtı.", "Almanya Belçika üzerinden Fransa'ya ilerledi."], [], 40),
 beceri="kronoloji"))

# 9 K2 bağlam uzun şıklı · zor
S.append(q("bağlam + uzun şıklı", "zor", "K2",
 "ABD, savaşın ilk yıllarında tarafsız kalarak iki bloğa da mal sattı; ancak en büyük müşterisi İngiltere ve Fransa idi. Bu devletlere yüklü miktarda borç da verdi. "
 "Almanya, İngiltere'nin ikmal yolunu kesmek için denizaltılarla ticaret gemilerini batırmaya başlayınca ABD'nin bazı gemileri de batırıldı. ABD, 1917'de Almanya'ya savaş ilan etti.\n\n"
 "<b>Metne göre ABD'nin savaşa girmesinde etkili olan durum aşağıdakilerden hangisidir?</b>",
 ["Ticari çıkarlarının ve İtilaf devletlerinden alacaklarının tehlikeye girmesi",
  "Balkanlardaki Slav halklarını kendi önderliğinde birleştirme isteği",
  "Almanya'dan kaybettiği toprakları geri alma düşüncesi",
  "Boğazları ele geçirerek sıcak denizlere ulaşma amacı"],
 ["Karıştırılan kavram: Pan-Slavizm Rusya'nın politikasıdır.", "Karıştırılan kavram: Toprak geri alma Fransa'nın (Alsas-Loren) amacıdır.",
  "Karıştırılan kavram: Boğazlar Rusya'nın hedefidir."],
 "ABD, ekonomik çıkarları ve İtilaf'a verdiği krediler nedeniyle 1917'de savaşa girmiştir.",
 "Satış + borç + gemilerinin batırılması → ekonomik çıkar."))

# 10 K9 D/Y · kolay
S.append(q("bağlam", "kolay", "K9",
 "Bir bilgi yarışmasında yarışmacıdan aşağıdaki cümleleri doğru (D) ya da yanlış (Y) olarak değerlendirmesi istenmiştir:\n\n"
 "• Fransa, 1871'de Almanya'ya bıraktığı Alsas-Loren'i geri almak istiyordu.\n"
 "• İtalya, savaş başladığında hemen müttefiklerinin yanında savaşa girdi.\n"
 "• Japonya, savaşta İtilaf devletlerinin yanında yer aldı.\n\n"
 "<b>Yarışmacı bütün cümleleri doğru değerlendirdiyse sırasıyla hangi işaretlemeyi yapmıştır?</b>",
 ["D - Y - D", "D - D - D", "Y - Y - D", "D - Y - Y"],
 ["Kavram yanılgısı: İtalya önce tarafsız kalmış, 1915'te İtilaf'a katılmıştır.", "Kavram yanılgısı: Alsas-Loren bilgisi doğrudur.",
  "Kavram yanılgısı: Japonya İtilaf yanında savaşmıştır."],
 "İtalya 1914'te tarafsızlığını ilan etti, 1915'te İtilaf'a geçti. Japonya 1914'te İtilaf yanında savaşa girdi.", "D, Y, D.",
 cevap="A", sabit=True))

# 11 Tip3k karar · orta (üç panel)
S.append(q("görselli", "orta", "Tip3k",
 "Ayşe, “Birinci Dünya Savaşı'nın Sebepleri” sunumunu hazırlarken her slayta bir görsel koyacaktır. Yukarıda Ayşe'nin seçtiği üç görsel numaralandırılmıştır.\n\n"
 "<b>Ayşe, “Devletlerin ham madde ve pazar arayışı” başlıklı slayt için hangi görseli seçmelidir?</b>",
 ["I", "II", "III", "I ve II"],
 ["Karıştırılan kavram: Top silahlanmayı anlatır.", "Karıştırılan kavram: Bayraklar milliyetçiliği anlatır.", "Kapsam: II (top) silahlanmayı gösterir; yalnız I uygundur."],
 "Fabrika, Sanayi İnkılabı'nın doğurduğu ham madde ve pazar ihtiyacını simgeler.", "I fabrika → ekonomik sebep.", cevap="A", sabit=True,
 g=("ust", "V24", ["I", "II", "III"], [], 60), beceri="görsel yorumlama", cizim="Üç panel: fabrika, top, bayraklar; altlarında I, II, III."))

# 12 K5 çok sütunlu · zor
S.append(q("bağlam", "zor", "K5",
 "Birinci Dünya Savaşı ilerledikçe savaşa katılan devletlerin sayısı arttı. Bulgaristan, Balkan Savaşları'nda kaybettiği toprakları geri almak umuduyla savaşa katıldı. "
 "Romanya ise Avusturya-Macaristan'daki Rumen nüfusun yaşadığı toprakları almak istiyordu.\n\n"
 "<b>Bulgaristan ve Romanya'nın savaşta yer aldığı bloklar aşağıdakilerin hangisinde doğru verilmiştir?</b>",
 ["Bulgaristan: İttifak devletleri · Romanya: İtilaf devletleri", "Bulgaristan: İtilaf devletleri · Romanya: İttifak devletleri",
  "Bulgaristan: İttifak devletleri · Romanya: İttifak devletleri", "Bulgaristan: İtilaf devletleri · Romanya: İtilaf devletleri"],
 ["Ters ilişki: Bloklar yer değiştirmiş.", "Neden-sonuç: Avusturya'dan toprak isteyen Romanya, Avusturya'nın bloğunda olamaz.",
  "Neden-sonuç: Bulgaristan, Sırbistan'a (İtilaf) karşı toprak istiyordu."],
 "Devletler savaşta, toprak beklentilerini karşılayacak bloğa katılmıştır.",
 "Bulgaristan 1915 İttifak (Sırbistan'dan toprak); Romanya 1916 İtilaf (Avusturya-Macaristan'dan toprak).", beceri="neden-sonuç"))

O = [
 oy("Rusya, Balkanlardaki Slav halklarını kendi önderliğinde birleştirmeyi amaçlayan bir politika izledi. Almanya ise Almanca konuşan toplulukları tek çatı altında toplamak istiyordu.",
    [("Rusya'nın izlediği bu politikanın adını yazınız.", 5, "Pan-Slavizm."),
     ("Bu politikanın Rusya ile Avusturya-Macaristan arasındaki ilişkiyi nasıl etkilediğini açıklayınız.", 10,
      "Avusturya-Macaristan'ın yönetimindeki Slavlar (Sırplar vb.) Rusya'dan destek aldığı için iki devletin Balkan çıkarları çatıştı, gerginlik arttı.")]),
 oy("Almanya, Fransa'ya kısa yoldan ulaşmak için tarafsız Belçika'yı işgal etti. Belçika'nın tarafsızlığını güvence altına alan devletlerden biri İngiltere idi.",
    [("İngiltere'nin bu işgal üzerine aldığı kararı yazınız.", 5, "Almanya'ya savaş ilan etti (4 Ağustos 1914)."),
     ("Belçika kıyılarının Almanya'nın eline geçmesinin İngiltere için neden tehlikeli olduğunu açıklayınız.", 10,
      "Almanya Manş Denizi kıyısına yerleşip İngiltere'ye çok yaklaşacak, İngiltere'nin deniz üstünlüğü ve güvenliği tehdit edilecekti.")]),
 oy("Grafikte 1913 yılında dünya sanayi üretiminin dağılımı verilmiştir.",
    [("Grafiğe göre sanayi üretiminde Almanya ile İngiltere'yi karşılaştırınız.", 5, "Almanya'nın payı (%16) İngiltere'nin payından (%14) fazladır."),
     ("Sanayi üretimindeki bu değişimin iki devlet arasında savaşa giden süreci nasıl etkilediğini açıklayınız.", 10,
      "Almanya'nın ham madde ve pazar ihtiyacı arttı; sömürgeleri elinde tutan İngiltere ile rekabeti sertleşti, bloklaşma ve silahlanma hızlandı.")],
    g=("pasta", "Dünya sanayi üretimi, 1913 (yaklaşık)", [("ABD", 36), ("Almanya", 16), ("İngiltere", 14), ("Fransa", 6), ("Diğer", 28)])),
 oy("Bir tarihçi, 20. yüzyılın başında Balkanları “Avrupa'nın barut fıçısı” olarak nitelendirmiştir.",
    [("Bu benzetmeyle anlatılmak istenen durumu açıklayınız.", 10,
      "Balkanlarda milliyetçilik ve büyük devletlerin çıkar çatışması öyle birikmişti ki küçük bir olay büyük bir savaşı başlatabilirdi."),
     ("Benzetmeyi doğrulayan bir olay yazınız.", 5, "Saraybosna suikastı (1914) ya da Balkan Savaşları (1912-1913) / Bosna-Hersek'in ilhakı (1908).")]),
]
if __name__ == "__main__": set_kaydet("1", 2, S, O, tohum=2)
