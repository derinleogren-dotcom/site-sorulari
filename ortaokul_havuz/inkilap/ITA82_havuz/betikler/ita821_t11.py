from arac import *
import arac
S = []
IH = [("Sömürgeler", 37), ("Avrupa", 35), ("Amerika", 18), ("Diğer", 10)]
# 1 K11 hipotez · orta (harita)
S.append(q("görselli + bağlam", "orta", "K11",
 "Haritada Almanya'nın Osmanlı Devleti'nden aldığı imtiyazla yapımına başlanan demiryolunun güzergâhı gösterilmiştir (1 Berlin, 2 İstanbul, 3 Bağdat). "
 "Ayrıca Alman İmparatoru 1898'de İstanbul'u ziyaret ederek Osmanlı padişahıyla görüşmüştü.\n\n<b>Harita ve verilen bilgi birlikte aşağıdaki hipotezlerden hangisini destekler?</b>",
 ["Savaş öncesinde Osmanlı Devleti ile Almanya arasında ekonomik ve siyasi bir yakınlaşma yaşanmıştır.", "Osmanlı Devleti, savaştan önce Üçlü İtilaf'a katılmıştır.",
  "Almanya, Osmanlı topraklarını Rusya ile paylaşmayı planlamıştır.", "İngiltere, demiryolu projesinin en büyük destekçisi olmuştur."],
 ["Dayanaksız: Kanıtlar Almanya ile yakınlaşmayı gösterir.", "Dayanaksız: Rusya ile ilgili kanıt yoktur.", "Ters ilişki: İngiltere projeden rahatsız olmuştur."],
 "Berlin-Bağdat demiryolu ve Alman İmparatoru'nun ziyaretleri, savaş öncesi Osmanlı-Alman yakınlaşmasının göstergeleridir.", "İmtiyaz + resmî ziyaret → yakınlaşma.",
 g=("ust", "V03", [], ["1", "2", "3"]), beceri="kanıt değerlendirme"))

# 2 K4 hesap zaman şeridi · zor
S.append(q("görselli", "zor", "K4",
 "Yukarıdaki zaman şeridinde Birinci Dünya Savaşı öncesindeki bazı gelişmeler verilmiştir.\n\n"
 "<b>Şeride göre bloklaşmanın başlaması (Üçlü İttifak'ın kurulması) ile tamamlanması (Üçlü İtilaf'ın oluşması) arasında kaç yıl geçmiştir?</b>",
 ["13", "25", "32", "37"],
 ["İşlem hatası: 1907 − 1894 alınmış.", "İşlem hatası: Savaşın başladığı 1914 alınmış.", "İşlem hatası: İtalya'nın birliği (1870) başlangıç alınmış."],
 "Bloklaşma 1882'de Üçlü İttifak'la başlamış, 1907'de Üçlü İtilaf'la tamamlanmıştır.", "1907 − 1882 = 25.", cevap="B", sabit=True,
 g=("ust", "V17", ["1870\nİtalya siyasi birliğini kurdu.", "1882\nÜçlü İttifak kuruldu.", "1894\nFransa-Rusya ittifakı", "1907\nÜçlü İtilaf oluştu.", "1914\nSavaş başladı."], [], 40),
 beceri="kronoloji"))

# 3 K3 olumsuz kahve sahnesi · kolay
S.append(q("görselli", "kolay", "K3",
 "Görselde 28 Temmuz 1914'te bir kahvede gazete okuyan iki kişi canlandırılmış, duvara gazetenin manşeti asılmıştır.\n\n"
 "<b>Manşetteki gelişmenin ardından yaşanan olaylar arasında aşağıdakilerden hangisi <u>yoktur</u>?</b>",
 ["Avusturya-Macaristan ile Rusya'nın ittifak kurması", "Rusya'nın Sırbistan'ı korumak için seferberlik ilan etmesi",
  "Almanya'nın Rusya'ya savaş ilan etmesi", "Fransa'nın, müttefiki Rusya'nın yanında savaşa girmesi"],
 ["Doğru olay: Rusya Sırbistan'ı destekledi.", "Doğru olay: Almanya 1 Ağustos'ta Rusya'ya savaş açtı.", "Doğru olay: Fransa İtilaf üyesi olarak savaşa girdi."],
 "Avusturya-Macaristan ile Rusya karşıt bloklardaydı ve birbirine karşı savaştı.", "Avusturya ↔ Rusya düşman; ittifak yok.",
 g=("ust", "V22", ["AVUSTURYA-MACARİSTAN SIRBİSTAN'A SAVAŞ İLAN ETTİ"], [], 52), beceri="neden-sonuç"))

# 4 K1 öncüllü sahne · orta
S.append(q("öncüllü + görselli", "orta", "K1",
 "Görselde 19. yüzyılın sonunda Avrupa'daki bir sanayi limanı canlandırılmıştır. Uzak ülkelerden gelen gemiden pamuk ve kauçuk çuvalları indirilmekte, bu çuvallar limandaki fabrikaya taşınmaktadır.\n\n"
 "Görsele göre,\nI. Fabrikada üretilen mallar gemilerle başka ülkelere taşınmaktadır.\nII. Limana getirilen çuvallardaki ürünler fabrikanın ihtiyaç duyduğu ham maddeleri temsil etmektedir.\n"
 "III. Görseldeki fabrika bir sömürge ülkesinde kurulmuştur.\n\n<b>yargılarından hangilerine ulaşılabilir?</b>",
 ["Yalnız I", "Yalnız III", "I ve II", "I, II ve III"],
 ["Eksik adım: Çuvallar ham madde akışını gösterir.", "Dayanaksız: Görselden fabrikanın yeri çıkarılamaz.", "Dayanaksız: III'e ulaşılamaz."],
 "Sanayileşmiş Avrupa devletleri sömürgelerden ham madde alıp mamul mal satmıştır.", "Fabrika + gemi → I; çuvallar → II; III kanıtsız.",
 cevap="C", sabit=True, g=("ust", "V04", []), beceri="görsel yorumlama"))

# 5 K2 pasta · orta
S.append(q("grafikli + bağlam", "orta", "K2",
 "Grafikte İngiltere'nin 1913 yılındaki ihracatının bölgelere göre yaklaşık dağılımı verilmiştir.\n\n<b>Grafiğe göre aşağıdakilerden hangisi söylenebilir?</b>",
 ["Sömürgeler İngiltere için önemli bir pazar olduğundan, sömürge arayan devletlerin rekabeti İngiltere'yi kaygılandırmıştır.",
  "İngiltere'nin ihracatının yarısından fazlası Amerika kıtasına yapılmıştır.", "İngiltere'nin sömürgelere ihracatı Avrupa'ya ihracatının yarısı kadardır.",
  "İngiltere, sömürgelerine hiç mal satmamıştır."],
 ["Veri okuma: Amerika'nın payı %18'dir.", "Veri okuma: Sömürgeler %37, Avrupa %35'tir.", "Veri okuma: En büyük pay sömürgelerindir."],
 "Sömürgeler, sanayi devletleri için hem ham madde kaynağı hem de pazar olmuştur.", "Sömürgeler %37 en büyük pay.",
 g=("pasta", "İngiltere'nin ihracatı, 1913 (yaklaşık)", IH), beceri="grafik yorumlama"))

# 6 K6 eşleştirme üç panel · orta
S.append(q("görselli", "orta", "K6",
 "Yukarıdaki üç panelin altına Birinci Dünya Savaşı sebeplerinin türleri yazılmıştır.\n\n"
 "<b>Aşağıdaki gelişmelerden hangileri sırasıyla I, II ve III numaralı panellere yerleştirilmelidir?</b>",
 ["Berlin-Bağdat demiryolu · Silahlanma yarışı · Bloklaşma", "Berlin-Bağdat demiryolu · Bloklaşma · Silahlanma yarışı",
  "Bloklaşma · Silahlanma yarışı · Berlin-Bağdat demiryolu", "Silahlanma yarışı · Berlin-Bağdat demiryolu · Bloklaşma"],
 ["Karıştırılan kavram: II askerî, III siyasi paneldir; bloklaşma ile silahlanma yer değiştirmiş.", "Karıştırılan kavram: Bloklaşma siyasi, demiryolu ekonomik bir gelişmedir.", "Karıştırılan kavram: Silahlanma askerî, demiryolu ekonomiktir."],
 "Berlin-Bağdat demiryolu ekonomik, bloklaşma siyasi, silahlanma askerî bir sebeptir.", "I ekonomik (fabrika), II askerî (top), III siyasi (bayrak).",
 g=("ust", "V24", ["I · Ekonomik", "II · Askerî", "III · Siyasi"], [], 52), kok_tipi="eşleştirme", beceri="sınıflama"))

# 7 K9 D/Y kartlar · kolay
S.append(q("görselli", "kolay", "K9",
 "Yukarıdaki kartlardaki bilgiler sırasıyla doğru (D) ya da yanlış (Y) olarak değerlendirilecektir.\n\n<b>Doğru değerlendirme aşağıdakilerden hangisidir?</b>",
 ["D - D - Y - D", "D - D - D - D", "D - Y - Y - D", "Y - D - Y - D"],
 ["Kavram yanılgısı: İtalya taraf değiştirdiği için 3. kart yanlıştır.", "Kavram yanılgısı: Bismarck bilgisi doğrudur.", "Kavram yanılgısı: Fransa-Rusya ittifakı doğrudur."],
 "Fransa-Rusya ittifakı 1894; Bismarck Fransa'yı yalnız bırakmak istedi; İtalya 1915'te İttifak'tan ayrıldı; Japonya-İngiltere ittifakı 1902.", "D, D, Y, D.",
 cevap="A", sabit=True, g=("ust", "V12", ["Fransa ile Rusya 1894'te ittifak kurdu.", "Bismarck, Fransa'yı yalnız bırakmak istedi.", "Üçlü İttifak'ın üyeleri savaş boyunca hiç değişmedi.", "Japonya, 1902'de İngiltere ile ittifak yaptı."], [], 46, arac.kart_ek(4)),
 beceri="değerlendirme"))

# 8 K10 yakınsak · orta
S.append(q("görselli", "orta", "K10",
 "Yukarıdaki şemada Rusya'nın 1914'te Sırbistan'ı desteklemesine yol açan sebepler verilmiştir. Sebep kutularından biri yanlıştır.\n\n<b>Yanlış sebep aşağıdakilerden hangisidir?</b>",
 ["Alsas-Loren'i geri alma isteği", "Pan-Slavizm politikası", "Balkanlarda Avusturya-Macaristan ile rekabet", "Boğazlara ve sıcak denizlere ulaşma isteği"],
 ["Doğru sebep: Slavları korumak.", "Doğru sebep: Balkan rekabeti.", "Doğru sebep: Rusya'nın temel hedefi."],
 "Alsas-Loren Fransa'nın davasıdır; Rusya'nın Balkan politikasıyla ilgisi yoktur.", "Alsas-Loren → Fransa.",
 g=("ust", "V08", ["Pan-Slavizm politikası", "Balkanlarda Avusturya-Macaristan ile rekabet", "Boğazlara ve sıcak denizlere ulaşma isteği", "Alsas-Loren'i geri alma isteği", "Rusya'nın Sırbistan'ı desteklemesi"], [], 42),
 beceri="hata bulma"))

# 9 Tip3d düzeltme · kolay
S.append(q("bağlam", "kolay", "Tip3d",
 "Bir öğrencinin ödevinde şu cümle yer almaktadır:\n\n“18. yüzyılda <u>Almanya'da</u> başlayan Sanayi İnkılabı, üretimi artırarak Avrupa devletlerini ham madde ve pazar arayışına yöneltti.”\n\n"
 "<b>Cümlenin doğru olması için altı çizili bölümün yerine aşağıdakilerden hangisi yazılmalıdır?</b>",
 ["İngiltere'de", "Fransa'da", "Rusya'da", "İtalya'da"],
 ["Kavram yanılgısı: Fransa'da Fransız İhtilali yaşanmıştır.", "Kavram yanılgısı: Rusya geç sanayileşmiştir.", "Kavram yanılgısı: İtalya geç sanayileşmiştir."],
 "Sanayi İnkılabı 18. yüzyılın ikinci yarısında İngiltere'de başlamıştır.", "İngiltere.", beceri="düzeltme"))

# 10 K2 uzun şıklı · zor
S.append(q("bağlam + uzun şıklı", "zor", "K2",
 "1914'te büyük devletlerin ordularını savaşa hazırlama (seferberlik) planları demiryolu takvimlerine göre ayrıntılı olarak hazırlanmıştı. "
 "Bir devlet seferberlik ilan ettiğinde, rakipleri de geride kalmamak için hemen aynı adımı atıyordu. Seferberliği yarıda durdurmak ise neredeyse imkânsız görülüyordu.\n\n"
 "<b>Bu durumun Temmuz 1914 krizine etkisi aşağıdakilerden hangisidir?</b>",
 ["Seferberlik adımları birbirini tetiklediği için diplomasiye zaman kalmamış ve kriz hızla genel bir savaşa dönüşmüştür.",
  "Seferberlik planları, devletlerin savaşa girmesini yıllarca geciktirmiştir.",
  "Demiryolu takvimleri yüzünden yalnız Avusturya-Macaristan ve Sırbistan savaşmış, diğer devletler tarafsız kalmıştır.",
  "Devletler seferberliği durdurarak barış konferansında anlaşmaya varmıştır."],
 ["Ters ilişki: Planlar savaşı hızlandırmıştır.", "Metinle çelişir: Rakipler de seferberlik ilan etmiştir.", "Metinle çelişir: Seferberliği durdurmak imkânsız görülmüştür."],
 "Askerî planların katılığı ve karşılıklı seferberlikler, Temmuz Krizi'nin kısa sürede dünya savaşına dönüşmesinde etkili olmuştur.", "Bir seferberlik → rakibin seferberliği → zincir.",
 beceri="neden-sonuç"))

# 11 H1 kaynak eleştirisi · zor
S.append(q("bağlam", "zor", "H1",
 "Ağustos 1914'te cepheye giden bir askerin günlüğünde şu satırlar yer almaktadır: “Bütün şehir bizi uğurlamaya çıktı. Herkes mutlu, herkes kısa sürede zaferle döneceğimize inanıyor.”\n\n"
 "<b>Bu kaynakla ilgili aşağıdakilerden hangisi söylenebilir?</b>",
 ["Olayın yaşandığı döneme ait birinci el bir kaynaktır; ancak yazarın kişisel duygu ve gözlemlerini yansıttığı için başka kaynaklarla karşılaştırılmalıdır.",
  "Savaştan yıllar sonra yazıldığı için ikinci el bir kaynaktır.", "Savaşın kaç yıl süreceğini kesin olarak gösteren resmî bir belgedir.",
  "Bütün Avrupa halklarının savaşa bakışını eksiksiz yansıtır."],
 ["Kaynakla çelişir: Günlük 1914'te yazılmıştır.", "Kaynak türü: Günlük resmî belge değildir; beklentiyi anlatır.", "Aşırı genelleme: Tek kişinin gözlemidir."],
 "Günlük ve anılar birinci el kaynaktır, ancak öznel oldukları için eleştirel okunmalıdır.", "1914 tarihli kişisel günlük → birinci el ama öznel.",
 beceri="kaynak değerlendirme"))

# 12 K5 · kolay
S.append(q("bağlam", "kolay", "K5",
 "Savaş başladığında, Ağustos 1914'te devletlerin tutumları farklıydı. Bazı devletler hemen savaşa girerken bazıları beklemeyi tercih etti.\n\n"
 "<b>İtalya ve Japonya'nın Ağustos 1914'teki tutumu aşağıdakilerin hangisinde doğru verilmiştir?</b>",
 ["İtalya: Tarafsızlığını ilan etti · Japonya: İtilaf devletlerinin yanında savaşa girdi", "İtalya: İttifak devletlerinin yanında savaşa girdi · Japonya: Tarafsız kaldı",
  "İtalya: İtilaf devletlerinin yanında savaşa girdi · Japonya: İttifak devletlerinin yanında savaşa girdi", "İtalya: Tarafsızlığını ilan etti · Japonya: İttifak devletlerinin yanında savaşa girdi"],
 ["Ters ilişki: İki devletin tutumu yer değiştirmiş.", "Kronoloji: İtalya 1915'te İtilaf'a geçmiş; Japonya İttifak'ta değildir.", "Karıştırılan kavram: Japonya İngiltere'nin müttefikiydi."],
 "İtalya 1914'te tarafsız kalmış, 1915'te İtilaf'a katılmıştır; Japonya Ağustos 1914'te Almanya'ya savaş ilan etmiştir.", "İtalya tarafsız; Japonya İtilaf."))

# 13 Tip3k karar · orta
S.append(q("bağlam", "orta", "Tip3k",
 "Bir öğretmen, Birinci Dünya Savaşı'nın sebeplerini işlerken öğrencilerinin savaşın “uzun vadeli sebepleri” ile savaşı başlatan “anlık olayı” birbirinden ayırt etmesini istemektedir.\n\n"
 "<b>Öğretmenin bu amaç için seçmesi en uygun etkinlik aşağıdakilerden hangisidir?</b>",
 ["Sömürgecilik, milliyetçilik, bloklaşma, silahlanma ve Saraybosna suikastı kartlarını “Uzun vadeli sebep” ve “Anlık olay” başlıklı iki sütuna yerleştirme",
  "Savaşa katılan devletlerin başkentlerini dilsiz haritada işaretleme", "Savaşın bitiş tarihini ezberlemek için bir şarkı yazma", "Savaşta kullanılan silahların resimlerini boyama"],
 ["Amaç dışı: Konum bilgisi sebep-bahane ayrımını ölçmez.", "Amaç dışı: Tarih ezberi ayrımı ölçmez.", "Amaç dışı: Sebep-bahane ilişkisiyle ilgisi yoktur."],
 "Etkinlik, öğrenme amacını doğrudan ölçmelidir; sebepleri ve bahaneyi sınıflandırma bu amaca uygundur.", "Sınıflama etkinliği = ayırt etme.", beceri="karar"))

O = [
 oy("Grafikte İngiltere'nin 1913 ihracatının dağılımı verilmiştir: sömürgeler %37, Avrupa %35, Amerika %18, diğer %10.",
    [("İngiltere'nin en çok mal sattığı bölgeyi yazınız.", 5, "Sömürgeler."),
     ("Bu verinin İngiltere'yi Almanya'nın sömürge arayışına karşı neden kaygılandırdığını açıklayınız.", 10, "Sömürgeler İngiltere'nin en büyük pazarı ve ham madde kaynağıydı; Almanya'nın bu alanlara girmesi İngiltere'nin ekonomik çıkarlarını tehdit ediyordu.")],
    g=("pasta", "İngiltere'nin ihracatı, 1913 (yaklaşık)", IH)),
 oy("1914'te büyük devletlerin seferberlik planları demiryolu takvimlerine bağlıydı; bir devletin seferberliği rakiplerinin de seferberlik ilan etmesine yol açıyordu.",
    [("“Seferberlik” kavramını açıklayınız.", 5, "Devletin ordusunu, insan gücünü ve kaynaklarını savaşa hazırlaması."),
     ("Seferberliklerin Temmuz 1914 krizini nasıl hızlandırdığını açıklayınız.", 10, "Rusya'nın seferberliği Almanya'yı, Almanya'nınki Fransa'yı harekete geçirdi; zincirleme adımlar diplomasiye zaman bırakmadı ve kriz genel savaşa dönüştü.")]),
 oy("Bir askerin Ağustos 1914 tarihli günlüğünde “Herkes kısa sürede zaferle döneceğimize inanıyor.” yazmaktadır.",
    [("Bu kaynağın birinci el mi ikinci el mi olduğunu gerekçesiyle yazınız.", 10, "Birinci el; olayın yaşandığı dönemde, olayı yaşayan kişi tarafından yazılmıştır."),
     ("Bu kaynağı kullanırken dikkat edilmesi gereken bir noktayı yazınız.", 5, "Kişisel duygu ve görüşleri yansıttığı için öznel olabilir; başka kaynaklarla karşılaştırılmalıdır.")]),
]
if __name__ == "__main__": set_kaydet("1", 11, S, O, tohum=3)
