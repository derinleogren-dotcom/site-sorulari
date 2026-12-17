from arac import *
S = []
# 1 K2 konum · kolay
S.append(q("görselli", "kolay", "K2",
 "Haritada 1914 öncesinde Avrupa'da gerginliğe yol açan bazı bölgeler numaralarla gösterilmiştir.\n\n"
 "<b>Fransa'nın 1871'de Almanya'ya bırakmak zorunda kaldığı ve geri almak istediği bölge hangi numarayla gösterilmiştir?</b>",
 ["1", "2", "3", "4"],
 ["Konum: 2 Belçika'dır; Almanya'nın işgal ettiği tarafsız ülkedir.", "Konum: 3 Trieste'dir; İtalya'nın Avusturya'dan istediği bölgedir.",
  "Konum: 4 Saraybosna'dır; suikastın yaşandığı şehirdir."],
 "Alsas-Loren, 1871'de Almanya'ya geçmiş ve Fransa-Almanya düşmanlığının başlıca sebebi olmuştur.",
 "1 numara Fransa-Almanya sınırındaki Alsas-Loren'dir.", cevap="A", sabit=True,
 g=("ust", "V18", [], ["1", "2", "3", "4", "5"]), beceri="harita okuma", cizim="Alsas, Belçika, Trieste, Saraybosna, İstanbul halkaları."))

# 2 K1 öncüllü grafik · orta
S.append(q("grafikli + öncüllü", "zor", "K1",
 "Grafikte 1914 yılında savaş başlamadan önce bazı devletlerin barış zamanındaki kara ordusu mevcutları temsilî olarak verilmiştir.\n\n"
 "Grafiğe ve dönemin koşullarına göre,\nI. Kara ordusu en kalabalık devlet Rusya'dır.\nII. Üçlü İttifak'taki Almanya ve Avusturya-Macaristan'ın toplam ordusu, Rusya ve Fransa'nın toplam ordusundan fazladır.\n"
 "III. İngiltere'nin kara ordusunun küçük olması, gücünü daha çok donanmasına dayandırmasıyla açıklanabilir.\n\n<b>yargılarından hangilerine ulaşılabilir?</b>",
 ["Yalnız I", "Yalnız II", "I ve III", "II ve III"],
 ["Eksik adım: İngiltere'nin donanma gücü bilgisiyle III de çıkarılabilir.", "İşlem hatası: 0,8 + 0,4 = 1,2 < 1,3 + 0,8 = 2,1.",
  "İşlem hatası: II yanlıştır."],
 "İngiltere bir deniz gücüydü; kara ordusu küçük, donanması dünyanın en büyüğüydü.",
 "Rusya 1,3 en yüksek (I). İttifak 1,2 < Rusya+Fransa 2,1 (II yanlış). İngiltere 0,25 → donanma (III).", cevap="C", sabit=True,
 g=("bar", "Barış zamanı kara orduları, 1914 (temsilî)", ["Rusya", "Fransa", "Almanya", "Avusturya-Macaristan", "İngiltere"], [1.3, 0.8, 0.8, 0.4, 0.25], "milyon asker"),
 beceri="grafik yorumlama"))

# 3 K13 görüş · orta (kartlar)
S.append(q("görselli + bağlam", "orta", "K13",
 "İtalya, 1882'de Almanya ve Avusturya-Macaristan ile Üçlü İttifak'ı kurmuştu. Savaş başlayınca tarafsız kaldı; 1915'te kendisine Avusturya-Macaristan ve Osmanlı topraklarından pay vaat eden İtilaf devletlerinin yanında savaşa girdi. "
 "Yukarıda üç öğrencinin bu gelişmeyle ilgili yorumları verilmiştir.\n\n<b>Hangi öğrencilerin yorumu doğrudur?</b>",
 ["Ali ve Emre", "Yalnız Ali", "Yalnız Zeynep", "Zeynep ve Emre"],
 ["Eksik adım: Emre'nin genellemesi de metinden çıkarılabilir.", "Metinle çelişir: İtalya İttifak'ın kurucusudur.", "Metinle çelişir: Zeynep'in yorumu yanlıştır."],
 "Devletler savaşta çıkarlarına göre taraf seçmiştir; İtalya'nın taraf değiştirmesi bunun örneğidir.",
 "Ali D (toprak vaadi), Zeynep Y (İtilaf değil İttifak kurucusu), Emre D (çıkar).",
 g=("gk", "kartlar", [("Ali", "İtalya, kendisine daha çok toprak vaat eden tarafı seçti.", 0),
                      ("Zeynep", "İtalya, Üçlü İtilaf'ın kurucu üyesi olduğu için bu tarafta savaştı.", 1),
                      ("Emre", "Bu durum, devletlerin bloklara çıkarları doğrultusunda bağlandığını gösterir.", 2)]), beceri="değerlendirme"))

# 4 K8 eksik halka · orta (zaman şeridi, kesikli kutu)
S.append(q("görselli", "orta", "K8",
 "Yukarıdaki zaman şeridinde Birinci Dünya Savaşı öncesindeki bazı gelişmeler kronolojik olarak verilmiş; kesik çizgili kutu boş bırakılmıştır.\n\n"
 "<b>Kesik çizgili kutuya aşağıdakilerden hangisi yazılmalıdır?</b>",
 ["1882 · Almanya, Avusturya-Macaristan ve İtalya Üçlü İttifak'ı kurdu.", "1917 · ABD, İtilaf devletlerinin yanında savaşa girdi.",
  "1915 · İtalya, İtilaf devletlerinin yanında savaşa katıldı.", "1912 · Balkan Savaşları başladı."],
 ["Kronoloji: 1917, şeridin sonundaki 1914'ten sonradır.", "Kronoloji: 1915 de 1914'ten sonradır.", "Kronoloji: 1912, 1908 ile 1914 arasına yazılmalıdır."],
 "Bloklaşma 1882'de Üçlü İttifak ile başlamış, 1907'de Üçlü İtilaf ile tamamlanmıştır.",
 "Kutu 1871 ile 1907 arasında → 1882.",
 g=("ust", "V17", ["1871\nAlmanya siyasi birliğini kurdu.", "", "1907\nÜçlü İtilaf oluştu.", "1908\nAvusturya-Macaristan Bosna-Hersek'i ilhak etti.", "1914\nSaraybosna suikastı"], [], 40),
 beceri="kronoloji"))

# 5 K3 olumsuz · orta (iki panel)
S.append(q("görselli", "orta", "K3",
 "Yukarıdaki görselde Sanayi İnkılabı'yla başlayan bir süreç iki aşamada gösterilmiştir.\n\n"
 "<b>Bu süreçle ilgili aşağıdakilerden hangisi <u>söylenemez</u>?</b>",
 ["Avrupa'da mutlak krallıkların güçlenmesine yol açmıştır.", "Devletleri yeni sömürgeler edinmeye yöneltmiştir.",
  "Sömürge paylaşımında devletler arasında rekabet doğurmuştur.", "Sanayileşen devletleri ürünleri için yeni pazarlar aramaya itmiştir."],
 ["Doğru yargı: Sömürgecilik sürecin sonucudur.", "Doğru yargı: Rekabet savaşın sebeplerindendir.", "Doğru yargı: Pazar arayışı görseldedir."],
 "Sanayi İnkılabı üretimi artırmış, ham madde ve pazar arayışı sömürgecilik rekabetini doğurmuştur.",
 "Fabrika → üretim; gemi → ham madde ve pazar. Mutlak krallıklarla ilgisi yok.",
 g=("ust", "V23", ["Üretim hızla arttı", "Ham madde ve pazar arayışı"], [], 44), beceri="görsel yorumlama"))

# 6 Tip3k karar · kolay
S.append(q("bağlam", "kolay", "Tip3k",
 "Bir müzede “Birinci Dünya Savaşı'nın Sebepleri” sergisi için “Sömürgecilik”, “Milliyetçilik” ve “Silahlanma” adlı üç vitrin hazırlanmaktadır.\n\n"
 "<b>Aşağıdaki eserlerden hangisi “Milliyetçilik” vitrinine konulmalıdır?</b>",
 ["Balkan halklarından birinin bağımsızlık isteğini anlatan bir bildiri", "Bir fabrikanın buhar makinesi maketi",
  "Zırhlı bir savaş gemisinin maketi", "Afrika'daki ticaret yollarını gösteren bir harita"],
 ["Karıştırılan kavram: Sanayi ve sömürgecilikle ilgilidir.", "Karıştırılan kavram: Silahlanma vitrinine uygundur.", "Karıştırılan kavram: Sömürgecilik vitrinine uygundur."],
 "Milliyetçilik, milletlerin bağımsız devlet kurma isteğidir; çok uluslu imparatorlukları sarsmıştır.", "Bağımsızlık bildirisi → milliyetçilik.",
 beceri="karar"))

# 7 K2 uzun şıklı · zor
S.append(q("bağlam + uzun şıklı", "zor", "K2",
 "İngiltere 1889'da, donanmasının dünyadaki en güçlü iki donanmanın toplamından daha güçlü olmasını kural hâline getirdi. Almanya ise 1898'den itibaren çıkardığı yasalarla donanmasını hızla büyüttü. "
 "Bu gelişmelerden sonra İngiltere, uzun süre anlaşmazlık yaşadığı Fransa (1904) ve Rusya (1907) ile anlaşmalar imzaladı.\n\n"
 "<b>Metindeki gelişmeler değerlendirildiğinde aşağıdakilerden hangisine ulaşılabilir?</b>",
 ["Almanya'nın donanmasını büyütmesi, İngiltere'yi Almanya'ya karşı eski rakipleriyle yakınlaşmaya yöneltmiş ve Üçlü İtilaf'ın oluşmasına katkı sağlamıştır.",
  "İngiltere, Almanya ile donanma yarışına girmemek için deniz kuvvetlerini küçültmüş ve dış politikada yalnız kalmayı tercih etmiştir.",
  "Fransa ve Rusya, İngiltere'nin donanma politikasından rahatsız olarak Almanya ile ittifak kurmuştur.",
  "Almanya, İngiltere'nin üstünlüğünü kabul ederek donanmasını yalnız ticaret gemilerinden oluşturmuştur."],
 ["Metinle çelişir: İngiltere üstünlüğünü korumak istemiş ve anlaşmalar yapmıştır.", "Metinle çelişir: Fransa ve Rusya İngiltere ile anlaşmıştır.",
  "Metinle çelişir: Almanya donanmasını büyütmüştür."],
 "Alman deniz gücünün artması İngiltere'yi tarafsızlıktan çıkararak Fransa ve Rusya ile Üçlü İtilaf'a götürmüştür.",
 "1898 Alman donanma yasaları → 1904 ve 1907 anlaşmaları → Üçlü İtilaf.", beceri="neden-sonuç"))

# 8 K6 eşleştirme kavram · kolay
S.append(q("görselli", "kolay", "K6",
 "Yukarıdaki şemada Birinci Dünya Savaşı öncesiyle ilgili kavramlar ve açıklamaları karışık olarak verilmiştir.\n\n<b>Kavramlar ile açıklamaların doğru eşleştirilmesi aşağıdakilerden hangisidir?</b>",
 ["I-b, II-d, III-a, IV-c", "I-d, II-b, III-a, IV-c", "I-b, II-d, III-c, IV-a", "I-a, II-d, III-b, IV-c"],
 ["Karıştırılan kavram: Pan-Slavizm ile Pan-Germenizm karıştırılmış.", "Karıştırılan kavram: Silahlı barış ile sömürgecilik karıştırılmış.",
  "Karıştırılan kavram: Pan-Slavizm ile silahlı barış karıştırılmış."],
 "Pan-Slavizm: Slavların Rusya önderliğinde birliği. Pan-Germenizm: Almanların birliği. Silahlı barış: savaş olmadan sürekli silahlanma. Sömürgecilik: güçlü devletlerin başka toprakları ekonomik olarak sömürmesi.",
 "I-b, II-d, III-a, IV-c.",
 g=("gk", "eslestir", [("I", "Pan-Slavizm"), ("II", "Pan-Germenizm"), ("III", "Silahlı barış"), ("IV", "Sömürgecilik")],
    [("a", "Devletlerin savaşmadan sürekli silahlanması"), ("b", "Slav halklarının Rusya önderliğinde birleşmesi"),
     ("c", "Güçlü devletlerin başka toprakların kaynaklarını kullanması"), ("d", "Almanca konuşan toplulukların tek devlette birleşmesi")], "Kavram", "Açıklama"),
 kok_tipi="eşleştirme", beceri="eşleştirme"))

# 9 H1 belge (gazete) · zor
S.append(q("görselli + bağlam", "zor", "H1",
 "Yukarıda Temmuz 1914'te yayımlanan bir gazete haberi canlandırılmıştır.\n\n<b>Habere göre aşağıdakilerden hangisi söylenebilir?</b>",
 ["Avusturya-Macaristan, suikastı Sırbistan'a ağır şartlar dayatmak için kullanmıştır.",
  "Sırbistan, Avusturya-Macaristan'ın bütün isteklerini kabul ederek krizi sona erdirmiştir.",
  "Suikast, Avusturya-Macaristan ile Rusya'nın aynı bloğa girmesini sağlamıştır.",
  "Avusturya-Macaristan, suikasttan sonra Sırbistan ile ittifak kurmuştur."],
 ["Belgeyle çelişir: Sırbistan bir maddeyi reddetmiştir.", "Belgede yok: Rusya Sırbistan'ı desteklemiş, karşı blokta kalmıştır.",
  "Belgeyle çelişir: İki devlet arasında kriz derinleşmiştir."],
 "Avusturya-Macaristan'ın Sırbistan'a verdiği nota (ültimatom) reddedilince 28 Temmuz 1914'te savaş ilan edilmiştir.",
 "Habere göre Avusturya, kendi memurlarının Sırbistan'da soruşturmaya katılmasını istemiş; bu, Sırbistan'ın egemenliğini zedeleyen ağır bir şarttır.",
 g=("ust", "V16", ["SARAYBOSNA'DAKİ SUİKASTIN ARDINDAN", "Avusturya-Macaristan Sırbistan'a nota verdi",
                    "Viyana, Sırbistan'dan suçluların cezalandırılmasını ve soruşturmaya kendi memurlarının katılmasını istedi. Sırbistan, egemenliğine aykırı bulduğu son maddeyi reddetti."], [], 40),
 beceri="kaynak yorumlama"))

# 10 K5 çok sütunlu · orta
S.append(q("bağlam", "orta", "K5",
 "Osmanlı Devleti, Birinci Dünya Savaşı'ndan önceki yıllarda büyük toprak kayıpları yaşadı. 1908'de bir Avrupa devleti Bosna-Hersek'i topraklarına kattı; 1911-1912'de başka bir Avrupa devleti Trablusgarp'ı ve Ege'deki On İki Ada'yı işgal etti.\n\n"
 "<b>Metinde sözü edilen toprakları alan devletler aşağıdakilerin hangisinde doğru verilmiştir?</b>",
 ["Bosna-Hersek: Avusturya-Macaristan · Trablusgarp ve On İki Ada: İtalya", "Bosna-Hersek: Rusya · Trablusgarp ve On İki Ada: İtalya",
  "Bosna-Hersek: Avusturya-Macaristan · Trablusgarp ve On İki Ada: Fransa", "Bosna-Hersek: İtalya · Trablusgarp ve On İki Ada: Avusturya-Macaristan"],
 ["Karıştırılan kavram: Rusya Bosna-Hersek'i almamıştır.", "Karıştırılan kavram: Trablusgarp'ı İtalya işgal etmiştir.", "Ters ilişki: Devletler yer değiştirmiş."],
 "1908 Bosna-Hersek'in ilhakı (Avusturya-Macaristan), 1911-1912 Trablusgarp Savaşı (İtalya).", "Bosna-Hersek → Avusturya-Macaristan; Trablusgarp ve On İki Ada → İtalya."))

# 11 K10 hata · kolay (yakınsak şema)
S.append(q("görselli", "kolay", "K10",
 "Yukarıdaki şemada Birinci Dünya Savaşı'nın sebepleri sonuç kutusuna bağlanmıştır. Öğretmen, sebep kutularından birinin aslında savaşın sebebi değil, savaşın başlaması için bahane olduğunu söylemiştir.\n\n"
 "<b>Öğretmenin sözünü ettiği kutu aşağıdakilerden hangisidir?</b>",
 ["Saraybosna suikastı", "Sömürgecilik", "Milliyetçilik", "Bloklaşma"],
 ["Kavram yanılgısı: Sömürgecilik asıl sebeptir.", "Kavram yanılgısı: Milliyetçilik asıl sebeptir.", "Kavram yanılgısı: Bloklaşma asıl sebeptir."],
 "Savaşın asıl sebepleri uzun süreçte birikmiştir; Saraybosna suikastı savaşı başlatan bahanedir.", "Suikast = bahane.",
 g=("ust", "V35", ["Sömürgecilik", "Milliyetçilik", "Bloklaşma", "Silahlanma", "Saraybosna suikastı", "Birinci Dünya Savaşı"], [], 50), beceri="hata bulma"))

# 12 K9 D/Y · orta
S.append(q("bağlam", "orta", "K9",
 "Bir öğrenci, savaşın başladığı 1914 yazındaki gelişmelerle ilgili şu cümleleri yazmıştır:\n\n"
 "1. Avusturya-Macaristan, suikasttan bir ay sonra Sırbistan'a savaş ilan etti.\n"
 "2. Almanya, müttefiki Avusturya-Macaristan'ı desteklemek için Rusya'ya savaş açtı.\n"
 "3. İngiltere, savaşın ilk gününden itibaren Almanya'nın yanında yer aldı.\n\n"
 "<b>Cümleler sırasıyla doğru (D) ya da yanlış (Y) olarak değerlendirildiğinde aşağıdakilerden hangisi elde edilir?</b>",
 ["D - D - Y", "D - Y - Y", "Y - D - Y", "D - D - D"],
 ["Kavram yanılgısı: Almanya'nın Rusya'ya savaş açtığı bilinmiyor.", "Kronoloji: Savaş ilanı suikasttan bir ay sonradır.",
  "Karıştırılan kavram: İngiltere Almanya'ya karşı savaşmıştır."],
 "28 Haziran suikast, 28 Temmuz Avusturya'nın savaş ilanı, 1 Ağustos Almanya'nın Rusya'ya savaş ilanı, 4 Ağustos İngiltere'nin Almanya'ya savaş ilanı.",
 "1 D, 2 D, 3 Y.", cevap="A", sabit=True))

# 13 H1 kaynak · orta
S.append(q("bağlam", "orta", "H1",
 "Zeynep, Birinci Dünya Savaşı'nın nasıl başladığını araştıran bir ödev hazırlamaktadır. Öğretmeni, ödevde olayın yaşandığı döneme ait birinci el bir kaynak kullanmasını istemiştir.\n\n"
 "<b>Zeynep'in kullanacağı kaynak aşağıdakilerden hangisi olmalıdır?</b>",
 ["Temmuz 1914'te Avusturya-Macaristan'ın Sırbistan'a verdiği notanın metni", "2014'te yayımlanan bir Birinci Dünya Savaşı ansiklopedisi",
  "Savaşın yüzüncü yılı için çekilmiş bir belgesel", "Bir tarih öğretmeninin savaşın sebeplerini anlatan ders notu"],
 ["Kaynak türü: Sonradan hazırlanmış ikinci el kaynaktır.", "Kaynak türü: Sonradan hazırlanmıştır.", "Kaynak türü: İkinci el anlatımdır."],
 "Birinci el kaynak, olayın yaşandığı dönemde ortaya çıkmış belgedir.", "1914 tarihli nota metni → birinci el.", beceri="kaynak değerlendirme"))

O = [
 oy("1871-1914 yılları arasında Avrupa'da büyük devletler birbiriyle savaşmadığı hâlde ordularını büyütüp yeni silahlar üretmeye devam etti. Tarihçiler bu döneme “silahlı barış dönemi” adını verir.",
    [("“Silahlı barış” kavramını kendi cümlelerinizle açıklayınız.", 10, "Devletlerin savaş yokken birbirinden çekindiği için sürekli silahlanması, ordu ve donanmalarını büyütmesi."),
     ("Silahlanma yarışının savaşın çıkmasını nasıl kolaylaştırdığını yazınız.", 10,
      "Hazırlıklı ve güçlü ordular devletleri savaşa daha istekli kıldı, güvensizlik ve korku arttı; küçük bir kriz hızla savaşa dönüştü.")]),
 oy("Grafikte 1914 yılında bazı devletlerin barış zamanındaki kara ordusu mevcutları temsilî olarak verilmiştir.",
    [("Grafiğe göre kara ordusu en kalabalık devleti yazınız.", 5, "Rusya."),
     ("İngiltere'nin kara ordusunun diğerlerinden küçük olmasına rağmen büyük bir güç sayılmasının nedenini açıklayınız.", 10,
      "Dünyanın en güçlü donanmasına ve geniş sömürgelerine sahipti; gücü denizlere dayanıyordu.")],
    g=("bar", "Barış zamanı kara orduları, 1914 (temsilî)", ["Rusya", "Fransa", "Almanya", "Avusturya-Macaristan", "İngiltere"], [1.3, 0.8, 0.8, 0.4, 0.25], "milyon asker")),
 oy("İtalya, 1915'te İtilaf devletleriyle gizli bir antlaşma yaparak savaşa onların yanında girdi.",
    [("İtalya'nın savaş başladığında hangi blokta olduğunu yazınız.", 5, "Üçlü İttifak (Almanya ve Avusturya-Macaristan ile)."),
     ("İtalya'nın taraf değiştirmesinin nedenini açıklayınız.", 10, "İtilaf devletleri İtalya'ya Avusturya-Macaristan'dan (Trento, Trieste) ve Osmanlı'dan toprak vaat etti; İtalya çıkarına uygun tarafı seçti.")]),
 oy("Haritada 1914 öncesinde gerginliğe yol açan beş bölge numaralanmıştır (1 Alsas-Loren, 2 Belçika, 3 Trieste, 4 Saraybosna, 5 İstanbul ve Boğazlar).",
    [("1 numaralı bölgenin hangi iki devlet arasında anlaşmazlığa yol açtığını yazınız.", 5, "Fransa ve Almanya."),
     ("5 numaralı bölgenin Rusya için neden önemli olduğunu açıklayınız.", 10, "Boğazlar Rusya'nın Karadeniz'den Akdeniz'e (sıcak denizlere) çıkış yoluydu; ticaret ve donanması için hayatiydi.")],
    g=("ust", "V18", [], ["1", "2", "3", "4", "5"])),
]
if __name__ == "__main__": set_kaydet("1", 3, S, O, tohum=3)
