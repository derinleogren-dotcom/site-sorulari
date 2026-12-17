from arac import *
S = []
ISA = (["Kasım 1918", "Aralık 1918", "Mart 1919", "Mayıs 1919"], [("İşgal edilen yer (toplam)", [3, 5, 8, 11], 0)])
# 1 K2 Vilayet-i Sitte · orta
S.append(q("görselli", "orta", "K2",
 "Haritada Mondros Ateşkes Antlaşması'nın 24. maddesinde adı geçen altı vilayetin merkezleri ile Kars gösterilmiştir (1 Erzurum, 2 Van, 3 Bitlis, 4 Diyarbakır, 5 Harput, 6 Sivas, 7 Kars). "
 "Bu maddeye göre altı vilayette karışıklık çıkarsa İtilaf devletleri buraları işgal edebilecekti.\n\n<b>İtilaf devletlerinin bu maddeyle amaçladığı aşağıdakilerden hangisidir?</b>",
 ["Bölgede bir Ermeni devleti kurulmasına zemin hazırlamak", "Bölgeyi Yunanistan'a bırakmak", "Bölgedeki demiryollarını Osmanlı ordusuna açmak", "Bölgeyi Rusya'nın işgaline bırakmak"],
 ["Karıştırılan devlet: Yunanistan'ın hedefi Batı Anadolu'dur.", "Ters bilgi: Ulaşım İtilaf denetimine verilmiştir.", "Dayanaksız: Rusya savaştan çekilmişti."],
 "Vilayet-i Sitte maddesi, Doğu Anadolu'da bir Ermeni devleti kurulmasına zemin hazırlamak amacıyla konmuştur.", "Altı vilayet → Ermeni devleti planı.",
 g=("ust", "V19", [], [str(i) for i in range(1, 8)], 44), beceri="harita okuma"))

# 2 K1 öncüllü · orta
S.append(q("öncüllü", "orta", "K1",
 "Mondros'tan sonra Mustafa Kemal ile ilgili şu bilgiler verilmiştir:\n\n"
 "I. Ateşkesin bazı maddelerinin haksız ve antlaşmaya aykırı biçimde uygulandığını hükûmete bildirmiştir.\nII. Ordunun dağıtılmaması ve silahların düşmana teslim edilmemesi için çaba göstermiştir.\n"
 "III. İtilaf devletleriyle iş birliği yaparak işgallerin kolayca gerçekleşmesini sağlamıştır.\n\n<b>Bunlardan hangileri Mustafa Kemal'in Mondros karşısındaki tutumunu yansıtır?</b>",
 ["Yalnız I", "I ve II", "II ve III", "I, II ve III"],
 ["Eksik değerlendirme: II de Mustafa Kemal'in tutumudur.", "Ters bilgi: III yanlıştır.", "Ters bilgi: Mustafa Kemal işgallere karşı çıkmıştır."],
 "Mustafa Kemal Mondros'un haksız uygulamalarına karşı çıkmış, ordunun ve silahların korunması için çalışmıştır.", "I ve II.", cevap="B", beceri="çıkarım"))

# 3 K3 işgal haritası · orta
S.append(q("görselli", "orta", "K3",
 "Haritada Mondros'tan sonra işgal edilen bazı yerler numaralarla gösterilmiştir (1 İstanbul, 2 İzmir, 3 Antalya, 4 Konya, 5 Adana, 6 Antep, 7 Urfa, 8 Musul).\n\n<b>Bu yerlerle ilgili aşağıdakilerden hangisi söylenemez?</b>",
 ["2 numaralı yer İtalyanlar tarafından işgal edilmiştir.", "1 numaralı yerde İtilaf donanması demirlemiştir.",
  "5 numaralı yer Fransızlar tarafından işgal edilmiştir.", "8 numaralı yer Mondros'tan sonra İngilizlerce işgal edilmiştir."],
 ["Doğru bilgi: İtilaf donanması İstanbul'a gelmiştir.", "Doğru bilgi: Adana'yı Fransızlar işgal etmiştir.", "Doğru bilgi: Musul İngilizlerce işgal edilmiştir."],
 "İzmir 15 Mayıs 1919'da Yunanlar tarafından işgal edilmiştir.", "2 İzmir → Yunan.",
 g=("ust", "V18", [], [str(i) for i in range(1, 9)], 44), kok_tipi="olumsuz", beceri="harita okuma"))

# 4 K4 grafik · orta
S.append(q("grafikli", "orta", "K4",
 "Grafikte Mondros'tan sonra işgal edilen yerlerin toplam sayısının zaman içindeki değişimi temsilî olarak verilmiştir.\n\n"
 "<b>Grafiğe göre Mart-Mayıs 1919 arasındaki artış, Kasım-Aralık 1918 arasındaki artışın kaç katıdır?</b>",
 ["1,5 katı", "2 katı", "3 katı", "Yarısı"],
 ["Hesap hatası: 3 ÷ 2 = 1,5.", "Hesap hatası: Mayıs 11, Mart 8'dir; artış 3'tür.", "Hesap hatası: Mart-Mayıs artışı daha büyüktür."],
 "Mondros'tan sonra işgaller zamanla yayılmış ve Anadolu'nun içlerine kadar ulaşmıştır.", "(11 − 8) ÷ (5 − 3) = 1,5.", cevap="A",
 g=("cizgi", "İşgal edilen yer sayısı (temsilî)", ISA[0], ISA[1], "yer"), beceri="hesaplama"))

# 5 K6 eşleştirme 3+4 · kolay
S.append(q("görselli", "kolay", "K6",
 "Şemanın sol sütununda Mondros'un bazı maddeleri, sağ sütununda İtilaf devletlerinin bu maddelerle ulaşmak istediği amaçlar verilmiştir. Sağ sütundaki seçeneklerden biri fazladır.\n\n"
 "<b>Doğru eşleştirme aşağıdakilerden hangisidir?</b>",
 ["1-c, 2-a, 3-b", "1-a, 2-c, 3-b", "1-c, 2-b, 3-a", "1-d, 2-a, 3-b"],
 ["Karıştırılan amaç: Boğazlar ile ordunun terhisi yer değiştirmiş.", "Karıştırılan amaç: Terhis ile haberleşme yer değiştirmiş.", "Karıştırılan amaç: d, 24. maddeyle ilgilidir."],
 "Boğazlar ile İstanbul denetlenmiş, terhis ile direnme gücü yok edilmiş, haberleşme denetimiyle halkın ve ordunun bağlantısı kesilmek istenmiştir.", "1-c, 2-a, 3-b.",
 g=("ust", "V15", ["Boğazların İtilaf'a açılması", "Ordunun terhis edilmesi", "Telgraf ve telsizin denetimi", "Osmanlı'nın direnme gücünü ortadan kaldırmak",
                   "Halkın ve ordunun haberleşmesini engellemek", "İstanbul'u ve Boğazları denetim altına almak", "Ermeni devletine zemin hazırlamak"], [], 38, eslestir_ek(3, 4)),
 kok_tipi="eşleştirme", beceri="neden-sonuç"))

# 6 K8 zaman şeridi · kolay
S.append(q("görselli", "kolay", "K8",
 "Zaman şeridinde Mustafa Kemal'in Mondros'tan sonraki bazı faaliyetleri tarih sırasıyla verilmiş, kesikli kutu boş bırakılmıştır.\n\n<b>Kesikli kutuya aşağıdakilerden hangisi yazılmalıdır?</b>",
 ["İstanbul'a gelmesi", "Sivas Kongresi'ni toplaması", "Anafartalar'da düşmanı durdurması", "TBMM'yi açması"],
 ["Kronoloji: Sivas Kongresi Eylül 1919'dadır.", "Kronoloji: Anafartalar 1915'tedir.", "Kronoloji: TBMM Nisan 1920'de açılmıştır."],
 "Yıldırım Orduları Grubu kaldırılınca Mustafa Kemal 13 Kasım 1918'de İstanbul'a gelmiştir.", "Kasım 1918 lağıv ile Nisan 1919 arası → İstanbul'a geliş.",
 g=("ust", "V31", ["Ekim 1918 · Yıldırım Orduları Grubu Komutanı oldu", "Kasım 1918 · İskenderun için telgraf çekti", "Kasım 1918 · Yıldırım Orduları Grubu kaldırıldı", "?",
                   "Nisan 1919 · Dokuzuncu Ordu Müfettişi oldu", "Mayıs 1919 · Samsun'a çıktı"], [], 30), beceri="kronoloji"))

# 7 K9 D/Y demiryolu · orta
S.append(q("görselli", "orta", "K9",
 "Haritada İstanbul'dan Halep'e uzanan demiryolu gösterilmiştir (1 İstanbul, 2 Konya, 3 Pozantı, 4 Halep). Pozantı yakınında Toros tünelleri bulunmaktadır.\n\n"
 "I. Haritadaki demiryolu İstanbul'u Halep'e bağlar.\nII. Toros tünelleri 3 numaralı yer yakınındadır.\nIII. Mondros ile demiryolları Osmanlı ordusunun denetiminde bırakılmıştır.\nIV. Toros tünellerinin işgali, Anadolu ile güney arasındaki bağlantıyı İtilaf denetimine sokmuştur.\n\n"
 "<b>Yargıların doğru (D) ya da yanlış (Y) olarak işaretlenmesi aşağıdakilerden hangisidir?</b>",
 ["D - D - Y - D", "D - D - D - D", "D - Y - Y - D", "Y - D - Y - D"],
 ["Kavram yanılgısı: Demiryolları İtilaf denetimine verilmiştir.", "Harita okuma: Pozantı 3 numaradır.", "Harita okuma: Demiryolu İstanbul'dan Halep'e uzanır."],
 "Mondros ile demiryolları İtilaf denetimine verilmiş, Toros tünelleri işgal edilmiştir.", "D, D, Y, D.", cevap="A",
 g=("ust", "V22", [], ["1", "2", "3", "4"], 44), beceri="harita okuma"))

# 8 K10 hata kartlar · kolay
S.append(q("görselli", "kolay", "K10",
 "Numaralı kartlara Mondros'tan sonra farklı kesimlerin tutumuyla ilgili bilgiler yazılmıştır.\n\n<b>Hangi numaralı karttaki bilgi yanlıştır?</b>",
 ["2", "4", "5", "6"],
 ["Doğru kart: Meclis-i Mebusan Aralık 1918'de kapatılmıştır.", "Doğru kart: Mustafa Kemal İskenderun çıkarmasına karşı çıkmıştır.", "Doğru kart: İzmir'in işgali mitinglerle protesto edilmiştir."],
 "Osmanlı yönetimi Kuvâ-yı Millîye'yi desteklememiş, aksine millî direnişi engellemeye çalışmıştır.", "5. kart yanlış.", cevap="C",
 g=("ust", "V32", ["Padişah, İtilaf ile iyi geçinmeyi seçti.", "Meclis-i Mebusan kapatıldı.", "Halk, Müdafaa-i Hukuk cemiyetleri kurdu.",
                   "Mustafa Kemal, İskenderun'a çıkarmaya karşı çıktı.", "Osmanlı yönetimi Kuvâ-yı Millîye'yi destekledi.", "Halk, İzmir'in işgalini mitinglerle protesto etti."], [], 32, kart_ek(6)),
 beceri="hata bulma"))

# 9 K12 ağaç · zor
S.append(q("görselli", "zor", "K12",
 "Yukarıdaki etkinlikte Y1'den başlanarak her yargı doğru (D) ya da yanlış (Y) olarak değerlendirilip ilerlenecektir.\n\n<b>Bütün değerlendirmeleri doğru yapan öğrenci hangi çıkışa ulaşır?</b>",
 ["2", "3", "4", "8"],
 ["Kavram yanılgısı: İzmir'i İngilizlerin işgal ettiği sanılmış.", "Kavram yanılgısı: Wilson İlkeleri'nin uygulandığı sanılmış.", "Kavram yanılgısı: 24. maddenin konusu bilinmemiş."],
 "24. madde altı vilayetle ilgilidir (D). İzmir'i Yunanlar işgal etmiştir (Y). Wilson İlkeleri Paris'te uygulanmamıştır (Y).", "D → Y → Y = 4.", cevap="C",
 g=("gk", "agac", ["Mondros'un 24. maddesi Doğu Anadolu'daki altı vilayetle ilgilidir.", "Mondros'tan sonra İzmir İngilizlerce işgal edildi.",
                   "Wilson İlkeleri, Paris Barış Konferansı'nda bütünüyle uygulandı."]), beceri="değerlendirme"))

# 10 K13 görüş halk balon · orta
S.append(q("görselli", "orta", "K13",
 "Görselde soldan sağa yaşlı bir adam, bir kadın ve bir esnaf, Mondros Ateşkes Antlaşması hakkında konuşmaktadır.\n\n<b>Hangi kişilerin söyledikleri antlaşmanın içeriğiyle uyumludur?</b>",
 ["Yaşlı adam ve esnaf", "Yalnız yaşlı adam", "Yaşlı adam ve kadın", "Kadın ve esnaf"],
 ["Eksik değerlendirme: Esnafın sözü de doğrudur.", "Ters bilgi: Ordu terhis edilmiştir.", "Ters bilgi: Kadının sözü yanlıştır."],
 "Mondros ile savaş sona ermiş, ordu terhis edilmiş, haberleşme ve ulaşım İtilaf denetimine girmiştir.", "Yaşlı adam D, kadın Y, esnaf D.",
 g=("ust", "V07", ["Savaş bitti ama devletin elinde neredeyse hiç güç kalmadı.", "Antlaşmaya göre ordumuz güçlendirilecekmiş.", "Telgraf ve demiryolları yabancıların denetimine girdi."], [], 38),
 kok_tipi="görüş", beceri="değerlendirme"))

# 11 Tip3c varsayım · zor
S.append(q("bağlam", "zor", "Tip3c",
 "Mondros Ateşkes Antlaşması'na göre Osmanlı ordusu terhis edilecek, silah ve cephanenin önemli bir bölümü İtilaf devletlerine teslim edilecekti. Mustafa Kemal bu uygulamaları geciktirmeye çalıştı.\n\n"
 "<b>Ordu terhis edilmeseydi ve silahlar teslim edilmeseydi aşağıdakilerden hangisinin gerçekleşme ihtimali en yüksek olurdu?</b>",
 ["İşgallere karşı direniş daha kolay örgütlenebilirdi.", "Osmanlı Devleti Birinci Dünya Savaşı'nı kazanırdı.",
  "Boğazlar İtilaf devletlerine açılmazdı.", "Wilson İlkeleri bütünüyle uygulanırdı."],
 ["Dayanaksız: Savaş zaten sona ermişti.", "İlgisiz çıkarım: Boğazlar ayrı bir maddeyle açılmıştır.", "İlgisiz çıkarım: Wilson İlkeleri ordunun durumuna bağlı değildir."],
 "Ordunun terhisi ve silahların teslimi, millî direnişin en büyük güçlüklerinden biri olmuştur.", "Ordu + silah → direniş kolaylaşırdı.", kok_tipi="varsayım", beceri="varsayım"))

# 12 H1 telgraf masası · zor
S.append(q("uzun şıklı + görselli", "zor", "H1",
 "Görselde Kasım 1918'de bir karargâhtan İstanbul'a gönderilen telgrafın metni temsilî olarak verilmiştir.\n\n<b>Bu metne göre aşağıdakilerden hangisine ulaşılabilir?</b>",
 ["Telgrafı yazan komutan, ateşkesin bazı maddelerinin işgallere zemin hazırlayabileceğini öngörmüştür.",
  "Telgrafı yazan komutan, ordunun bir an önce dağıtılmasını istemektedir.",
  "Telgraf, İtilaf devletlerinin bütün maddelere uyduğunu bildirmektedir.",
  "Telgraf, Osmanlı Devleti'nin savaşa yeniden girmesini önermektedir."],
 ["Ters bilgi: Terhisin yavaşlatılması istenmiştir.", "Ters bilgi: Maddelerin kötüye kullanılabileceği vurgulanmıştır.", "Dayanaksız: Metinde savaşa girme önerisi yoktur."],
 "Mustafa Kemal, 7. maddenin belirsizliğine dikkat çekmiş ve ordunun dağıtılmasına karşı uyarılarda bulunmuştur.", "Belirsiz ifade + istediği yeri işgal → öngörü.",
 g=("ust", "V24", ["Ateşkes metnindeki “güvenliği tehdit eden durum” ifadesi açık değildir. Düşman bu maddeye dayanarak istediği yeri işgal edebilir. Ordunun terhisi ve silahların teslimi yavaşlatılmalıdır. (temsilî)"], [], 40),
 beceri="kaynak yorumlama"))

# 13 K11 hipotez-kanıt · kolay
S.append(q("bağlam", "kolay", "K11",
 "Bir öğrenci şu hipotezi savunmaktadır: “Mondros Ateşkes Antlaşması, İtilaf devletlerinin Osmanlı topraklarını paylaşmasına zemin hazırlamıştır.”\n\n<b>Aşağıdakilerden hangisi bu hipotezi destekleyen bir kanıttır?</b>",
 ["7. ve 24. maddelere dayanılarak Anadolu'nun farklı bölgelerinin işgal edilmesi", "Antlaşmanın bir gemide imzalanması",
  "İtilaf devletlerine ait esirlerin serbest bırakılması", "Antlaşmanın Bahriye Nazırı Rauf Bey tarafından imzalanması"],
 ["İlgisiz kanıt: İmza yeri paylaşımı göstermez.", "İlgisiz kanıt: Esir değişimi paylaşımla ilgili değildir.", "İlgisiz kanıt: İmzalayan kişi paylaşımı göstermez."],
 "Mondros'un 7. ve 24. maddeleri işgallere hukuki dayanak oluşturmuştur.", "Maddelere dayanan işgaller → paylaşım.", kok_tipi="hipotez", beceri="kanıt değerlendirme"))

O = [
 oy("Mondros'un 24. maddesine göre Doğu Anadolu'daki altı vilayette karışıklık çıkarsa İtilaf devletleri buraları işgal edebilecekti.",
    [("Bu altı vilayetten üçünü yazınız.", 5, "Erzurum, Van, Bitlis, Diyarbakır, Harput (Elazığ), Sivas (herhangi üçü)."),
     ("Bu maddenin konulma amacını ve bölge halkının buna tepkisini açıklayınız.", 10, "Bölgede bir Ermeni devleti kurulmasına zemin hazırlamak amaçlandı; halk Şark Vilayetleri Müdafaa-i Hukuk Cemiyeti'ni kurarak ve kongreler düzenleyerek karşı çıktı.")],
    g=("ust", "V19", [], [str(i) for i in range(1, 8)], 44)),
 oy("Grafikte Mondros'tan sonra işgal edilen yerlerin toplam sayısının zaman içindeki değişimi temsilî olarak verilmiştir.",
    [("Grafiğe göre Mayıs 1919'da işgal edilen toplam yer sayısını yazınız.", 5, "11."),
     ("İşgallerin zamanla artmasının Millî Mücadele'nin başlamasına etkisini açıklayınız.", 10, "İşgaller yayıldıkça halkın tepkisi büyüdü; cemiyetler ve silahlı direniş güçlendi; Mustafa Kemal'in Anadolu'ya geçerek direnişi örgütlemesine zemin hazırlandı.")],
    g=("cizgi", "İşgal edilen yer sayısı (temsilî)", ISA[0], ISA[1], "yer")),
 oy("Mondros ile telgraf, telsiz ve demiryolları İtilaf devletlerinin denetimine bırakıldı.",
    [("Bu maddenin İtilaf devletlerine sağladığı bir yararı yazınız.", 5, "Türk halkının ve ordusunun haberleşmesini ve ulaşımını denetleyebilmek."),
     ("Mustafa Kemal'in Millî Mücadele'de haberleşmeye önem vermesinin nedenini açıklayınız.", 10, "Halkı ve orduyu birbirine bağlamak, kararları hızla duyurmak ve İstanbul'un denetiminden bağımsız bir iletişim kurmak gerekiyordu.")]),
 oy("Mustafa Kemal, Mondros'tan sonra ordunun terhis edilmesine ve silahların İtilaf devletlerine teslim edilmesine karşı çıktı.",
    [("Mustafa Kemal'in Mondros sırasında bulunduğu görevi yazınız.", 5, "Yıldırım Orduları Grubu Komutanı."),
     ("Ordunun ve silahların korunmasının Millî Mücadele için önemini açıklayınız.", 10, "Düzenli ordunun çekirdeği korunmuş olur; işgallere karşı direniş için gerekli silah ve cephane elde kalır.")]),
]
if __name__ == "__main__": set_kaydet("3", 3, S, O, tohum=0)
