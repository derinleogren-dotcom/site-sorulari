from arac import *
from ita828_ortak import *
S = []
# 1 K2 Doğu haritası · kolay
S.append(q("görselli", "kolay", "K2",
 "Haritada Doğu Anadolu ve çevresindeki bazı yerler numaralarla gösterilmiştir (1 Erzurum, 2 Sarıkamış, 3 Kars, 4 Gümrü). Kâzım Karabekir komutasındaki birlikler 1920 sonbaharında 2 ve 3 numaralı yerleri geri almıştır.\n\n"
 "<b>Bu askerî başarı, Sevr Antlaşması'nın aşağıdaki hükümlerinden hangisinin uygulanmasını engellemeye yöneliktir?</b>",
 ["İzmir ve çevresinin Yunan yönetimine bırakılması", "Doğu Anadolu'da bir Ermeni devleti kurulması",
  "Boğazların uluslararası bir komisyona bırakılması", "Kapitülasyonların genişletilmesi"],
 ["Karıştırılan cephe: İzmir hükmü Batı Cephesi'yle ilgilidir.", "Karıştırılan konu: Boğazlar hükmü Marmara bölgesiyle ilgilidir.", "Karıştırılan konu: Kapitülasyonlar ekonomik bir hükümdür, bölgeye bağlı değildir."],
 "Sevr'e göre Doğu Anadolu'da bir Ermeni devleti kurulacaktı. Doğu Cephesi'nde Sarıkamış ve Kars'ın geri alınması bu hükmü fiilen geçersiz kılmaya yönelikti; ardından imzalanan Gümrü Antlaşması'yla Ermeniler Sevr'den doğan haklarından vazgeçmiştir.", "Doğu → Ermeni devleti hükmü.", cevap="B",
 g=("ust", "V21", [], ["1", "2", "3", "4"], 44), beceri="ilişkilendirme"))

# 2 K1 öncüllü İstanbul · orta
S.append(q("öncüllü", "orta", "K1",
 "Sevr Antlaşması'nın İstanbul ve Boğazlarla ilgili hükümleri hakkında şunlar söylenmiştir:\n\nI. İstanbul şartlı olarak Türklere bırakılmıştı.\nII. Boğazların yönetimi Türk hükûmetine bırakılmıştı.\nIII. İstanbul'un geleceği, azınlıklara tanınan hakların uygulanmasına bağlanmıştı.\n\n"
 "<b>Bunlardan hangileri doğrudur?</b>",
 ["Yalnız I", "I ve II", "I ve III", "II ve III"],
 ["Eksik değerlendirme: III de doğrudur.", "Ters bilgi: Boğazlar uluslararası bir komisyona bırakılmıştı.", "Ters bilgi: II yanlıştır."],
 "Sevr'e göre İstanbul Türklerde kalacak, ancak azınlık haklarına uyulmazsa Türklerden alınabilecekti (I ve III). Boğazlar ise Türk hükûmetine değil, uluslararası bir komisyona bırakılmıştı (II yanlış).", "I ve III.", cevap="C",
 beceri="ayırt etme"))

# 3 K3 yakınsak · kolay
S.append(q("görselli", "kolay", "K3",
 "Şemada Sevr Antlaşması'nın bazı hükümleri ve bu hükümlerin ortak sonucu verilmiş, bir kutu soru işaretiyle boş bırakılmıştır.\n\n"
 "<b>Soru işaretli kutuya aşağıdakilerden hangisi yazılamaz?</b>",
 ["Saltanatın kaldırılması", "İzmir ve çevresinin Yunan yönetimine bırakılması",
  "Doğu Anadolu'da bir Ermeni devleti kurulması", "Devlet maliyesinin yabancı denetimine bırakılması"],
 ["Sevr hükmü: İzmir ve çevresi Yunan yönetimine bırakılmıştı.", "Sevr hükmü: Doğu'da Ermeni devleti öngörülmüştü.", "Sevr hükmü: Maliye İtilaf devletlerinin denetimine bırakılmıştı."],
 "Saltanatın kaldırılması Sevr'in bir hükmü değildir; saltanat 1 Kasım 1922'de TBMM kararıyla kaldırılmıştır. Diğerleri Türk egemenliğini sınırlayan Sevr hükümleridir.", "Saltanat → TBMM 1922.", cevap="A",
 g=("ust", "V35", ["Boğazların komisyona bırakılması", "Ordunun sınırlandırılması", "Kapitülasyonların genişletilmesi", "?", "Türk egemenliğinin sınırlandırılması"], [], 28),
 kok_tipi="olumsuz", beceri="sınıflama"))

# 4 K4 bar şehir mitingleri · orta
S.append(q("grafikli", "orta", "K4",
 "Grafikte 1920 sonbaharında bazı şehirlerde Sevr Antlaşması'nı protesto etmek için düzenlenen mitinglere katılan kişi sayıları temsilî olarak verilmiştir.\n\n"
 "<b>Grafiğe göre Ankara ve Konya'daki mitinglere katılanların toplamı, Kayseri'deki mitinge katılanların kaç katıdır?</b>",
 ["2", "3", "4", "5"],
 ["Hesap hatası: Toplam Konya'ya bölünmüş.", "Hesap hatası: Toplam Sivas'a bölünmüş.", "Hesap hatası: Toplama yanlış yapılmış."],
 "Sevr'e karşı Anadolu'nun birçok şehrinde mitingler düzenlenmiş, halk antlaşmayı tanımadığını göstermiştir.", "(24 + 21) ÷ 9 = 5.", cevap="D",
 g=("bar", "Sevr'i protesto mitinglerine katılım (temsilî)", ["Ankara", "Konya", "Sivas", "Kayseri"], [24, 21, 15, 9], "bin kişi"), beceri="hesaplama"))

# 5 K5 tablo Sevr-Lozan · orta
S.append(q("bağlam + uzun şıklı", "orta", "K5",
 "Tabloda bazı konularda Sevr Antlaşması'nın hükümleri ile Lozan Antlaşması'nda varılan sonuçlar karşılaştırılmıştır.\n\n<b>Tablodaki bilgilere göre aşağıdakilerden hangisi söylenebilir?</b>",
 ["Lozan'da Sevr'in hükümleri büyük ölçüde aynen korunmuştur.", "Sevr'in Türk egemenliğini sınırlayan birçok hükmü Lozan'da ortadan kalkmıştır.",
  "Lozan'da Misakımillî sınırlarının tamamı sağlanmıştır.", "Sevr ile Lozan aynı yönetim tarafından imzalanmıştır."],
 ["Tablo okuma hatası: Tablodaki dört konunun hepsinde sonuç değişmiştir.", "Aşırı genelleme: Tablo yalnızca dört konuyu verir; Misakımillî sınırlarının tamamı hakkında bilgi içermez.", "Tabloda olmayan bilgi: Tablo antlaşmaları kimin imzaladığını göstermez."],
 "Tabloda kapitülasyonlar, Doğu Trakya, İzmir ve ordu konularında Sevr'in Türkler aleyhine olan hükümlerinin Lozan'da Türkiye lehine değiştiği görülmektedir.", "Sevr hükümleri Lozan'da kalktı.", cevap="B",
 g=("gk", "tablo_svg", ["Konu", "Sevr (1920)", "Lozan (1923)"],
    [["Kapitülasyonlar", "Genişletilecek", "Kaldırıldı"], ["Doğu Trakya", "Yunanistan'a", "Türkiye'ye"], ["İzmir ve çevresi", "Yunan yönetimine", "Türkiye'ye"], ["Ordu", "50.000 kişiyle sınırlı", "Sınırlama yok"]], [136, 126, 126]),
 beceri="karşılaştırma"))

# 6 K6 eşleştirme kişi/kurum-tepki · kolay
S.append(q("görselli", "kolay", "K6",
 "Şemanın sol sütununda bazı kişi ve kesimler, sağ sütununda bunların Sevr Antlaşması'na karşı tepkileri karışık olarak verilmiştir.\n\n<b>Doğru eşleştirme aşağıdakilerden hangisidir?</b>",
 ["I-a, II-c, III-d, IV-b", "I-c, II-b, III-d, IV-a", "I-d, II-a, III-c, IV-b", "I-c, II-a, III-d, IV-b"],
 ["Karıştırılan tepki: “İdam fermanı” nitelendirmesi Mustafa Kemal'e aittir.", "Karıştırılan tepki: Doğu Cephesi'ndeki başarı Kâzım Karabekir'e aittir.", "Karıştırılan tepki: Vatan haini kararını TBMM almıştır."],
 "TBMM Sevr'i imzalayanları vatan haini ilan etmiş (I-c), Mustafa Kemal Sevr'i “idam fermanı” olarak nitelendirmiş (II-a), Anadolu halkı mitingler düzenleyip bağışta bulunmuş (III-d), Kâzım Karabekir Doğu Cephesi'nde Ermenilere karşı başarı kazanmıştır (IV-b).", "I-c, II-a, III-d, IV-b.", cevap="D",
 g=("gk", "eslestir", [("I", "TBMM"), ("II", "Mustafa Kemal"), ("III", "Anadolu halkı"), ("IV", "Kâzım Karabekir")],
    [("a", "Sevr'i “idam fermanı” olarak nitelendirdi"), ("b", "Doğu Cephesi'nde başarı kazandı"), ("c", "İmzalayanları vatan haini ilan etti"), ("d", "Mitingler düzenleyip bağışta bulundu")], "Kişi / kesim", "Tepki"),
 kok_tipi="eşleştirme", beceri="ilişkilendirme"))

# 7 K7 zaman şeridi · orta
S.append(q("görselli", "orta", "K7",
 "Zaman şeridinde bazı gelişmeler oluş sırasına göre verilmiş, kesik çizgili kutu boş bırakılmıştır.\n\n<b>Boş kutuya aşağıdakilerden hangisi yazılmalıdır?</b>",
 ["Doğu Cephesi'nde Kars geri alındı.", "Sakarya Meydan Muharebesi kazanıldı.", "Mudanya Ateşkes Antlaşması imzalandı.", "Misakımillî kabul edildi."],
 ["Kronoloji: Sakarya Ağustos-Eylül 1921'dedir.", "Kronoloji: Mudanya Ekim 1922'dedir.", "Kronoloji: Misakımillî Ocak 1920'dedir."],
 "Sevr'den sonra Eylül 1920'de başlayan Doğu harekâtında Kars 30 Ekim 1920'de geri alınmış, Aralık 1920'de Gümrü Antlaşması imzalanmıştır.", "Eylül 1920 ile Aralık 1920 arası → Kars.", cevap="A",
 g=("ust", "V29", ["Nisan 1920 · TBMM açıldı", "10 Ağustos 1920 · Sevr imzalandı", "Eylül 1920 · Doğu harekâtı başladı", "?", "Aralık 1920 · Gümrü Antlaşması", "Şubat 1921 · Londra Konferansı"], [], 26),
 kok_tipi="sıralama", beceri="kronoloji"))

# 8 K8 kavram haritası · kolay
S.append(q("görselli", "kolay", "K8",
 "Kavram haritasının merkezine “Sevr Antlaşması” yazılmış, dallardan biri soru işaretiyle boş bırakılmıştır.\n\n<b>Soru işaretli dala aşağıdakilerden hangisi yazılabilir?</b>",
 ["Misakımillî esas alınarak hazırlandı.", "TBMM temsilcileri tarafından imzalandı.", "TBMM tarafından tanınmadı.", "Türk ordusunu güçlendirdi."],
 ["Ters bilgi: Sevr, Misakımillî ile çelişir.", "Ters bilgi: Sevr'i İstanbul hükûmetinin heyeti imzalamıştır.", "Ters bilgi: Sevr Türk ordusunu sınırlandırmıştır."],
 "TBMM Sevr Antlaşması'nı tanımamış, imzalayanları ve onay verenleri vatan haini ilan etmiştir.", "TBMM tanımadı.", cevap="C",
 g=("ust", "V15", ["10 Ağustos 1920'de imzalandı", "Paris yakınlarındaki Sevr'de imzalandı", "İstanbul hükûmeti adına imzalandı", "Mebusan Meclisi'nde onaylanmadı", "?", "Sevr Antlaşması"], [], 26),
 kok_tipi="boşluk", beceri="kavram bilgisi"))

# 9 K9 D/Y miting · zor
S.append(q("görselli", "zor", "K9",
 "Görselde 1920'de bir Anadolu şehrinde cami önünde düzenlenen bir protesto mitingi canlandırılmıştır. Mitingde bir konuşmacı şöyle demiştir: “Bu antlaşmayı imzalayanlar bizi temsil etmez. Malımızı da canımızı da Büyük Millet Meclisinin emrine veriyoruz. Kurtuluşumuz kendi elimizdedir.”\n\n"
 "I. Konuşmacı, antlaşmayı imzalayan heyeti milletin temsilcisi olarak görmektedir.\nII. Konuşmacı, TBMM'ye bağlılığını dile getirmektedir.\n"
 "III. Konuşmacının sözleri, halkın Millî Mücadele'ye destek vermeye hazır olduğunu göstermektedir.\nIV. Konuşmacı, kurtuluşun milletin kendi gücüyle sağlanacağına inanmaktadır.\n\n"
 "<b>Yargıların doğru (D) ya da yanlış (Y) olarak işaretlenmesi aşağıdakilerden hangisidir?</b>",
 ["D - D - D - D", "Y - D - Y - D", "Y - D - D - D", "Y - Y - D - D"],
 ["Okuma hatası: Konuşmacı imzalayanların milleti temsil etmediğini söyler.", "Okuma hatası: “Malımızı da canımızı da” ifadesi desteğe hazır olmayı gösterir.", "Okuma hatası: Konuşmacı TBMM'ye bağlılık bildirir."],
 "Konuşmacı imzalayanların milleti temsil etmediğini söyler (I Y). Mal ve canını TBMM'nin emrine vermesi hem TBMM'ye bağlılığı (II D) hem de Millî Mücadele'ye destek vermeye hazır olmayı (III D) gösterir. “Kurtuluşumuz kendi elimizdedir.” sözü kurtuluşun milletin gücüyle sağlanacağı inancını yansıtır (IV D).", "Y, D, D, D.", cevap="C",
 g=("ust", "V24", ["Sevr'e karşı protesto mitingi, 1920 (temsilî)"], [], 40),
 beceri="değerlendirme"))

# 10 K10 kart6 hata · orta
S.append(q("görselli", "orta", "K10",
 "Bir öğrenci Sevr Antlaşması'nın hükümleriyle ilgili altı bilgi kartı hazırlamıştır.\n\n<b>Hangi numaralı karttaki bilgi yanlıştır?</b>",
 ["1", "2", "3", "4"],
 ["Doğru bilgi: Antalya ve Konya'nın güneyi İtalya'nın nüfuz bölgesiydi.", "Doğru bilgi: Adana ve çevresi Fransa'nın nüfuz bölgesiydi.", "Doğru bilgi: İzmir'de beş yıl sonra halkoylaması öngörülmüştü."],
 "Sevr'e göre Boğazlar Türk ordusunun değil, uluslararası bir komisyonun denetimine bırakılmıştı; Boğazlar bölgesinde Türk askerî varlığı da sınırlanmıştı. Diğer kartlardaki bilgiler doğrudur.", "4 → komisyon.", cevap="D",
 g=("ust", "V30", ["Antalya ve Konya'nın güneyi İtalya'nın nüfuz bölgesi olacaktı.", "Adana ve çevresi Fransa'nın nüfuz bölgesi olacaktı.", "İzmir'de beş yıl sonra halkoylaması yapılacaktı.",
                   "Boğazlar Türk ordusunun denetimine bırakılacaktı.", "Kapitülasyonlar genişletilecekti.", "Ordu 50.000 kişiyle sınırlanacaktı."], [], 26, kart_ek(6)),
 kok_tipi="hata", beceri="hata bulma"))

# 11 K11 hipotez-kanıt · zor
S.append(q("bağlam + uzun şıklı", "zor", "K11",
 "Bir öğrenci şu hipotezi kurmuştur: “Sevr Antlaşması, İstanbul hükûmetinin halk gözündeki meşruluğunu kaybetmesini hızlandırmıştır.”\n\n"
 "<b>Aşağıdakilerden hangisi bu hipotezi destekleyen bir kanıt olarak kullanılabilir?</b>",
 ["Sevr'den sonra Anadolu'dan gönderilen birçok telgrafta İstanbul hükûmetinin artık milleti temsil etmediğinin belirtilmesi",
  "Sevr'e göre İstanbul'un, azınlık haklarına uyulmaması hâlinde Türklerden alınabileceğinin belirtilmesi",
  "Sevr'e göre Türk ordusunun 50.000 kişiyle sınırlandırılması",
  "Kâzım Karabekir'in Doğu Cephesi'nde Kars'ı geri alması"],
 ["İlgisiz kanıt: Bu bir antlaşma hükmüdür, halkın İstanbul hükûmetine bakışını göstermez.", "İlgisiz kanıt: Bu bir askerî hükümdür, halkın tutumunu göstermez.", "İlgisiz kanıt: Bu askerî bir başarıdır, İstanbul hükûmetine bakışla doğrudan ilgili değildir."],
 "Hipotez halkın İstanbul hükûmetine bakışıyla ilgilidir. Halkın telgraflarda İstanbul hükûmetinin milleti temsil etmediğini dile getirmesi bu bakışın değiştiğini doğrudan gösterir; diğer seçenekler doğru bilgiler olsa da halkın tutumunu göstermez.", "Halkın tutumunu gösteren kanıt.", cevap="A",
 kok_tipi="hipotez", beceri="kanıt değerlendirme"))

# 12 Tip3k karar · zor
S.append(q("bağlam + uzun şıklı", "zor", "Tip3k",
 "Belgede 1921'de toplanan Londra Konferansı'nda İtilaf devletlerinin TBMM temsilcilerine yaptığı bir öneri temsilî olarak verilmiştir. TBMM bu öneri karşısında Misakımillî'ye uygun bir karar vermek durumundadır.\n\n"
 "<b>Aşağıdakilerden hangisi TBMM'nin Misakımillî'ye uygun kararı olur?</b>",
 ["Öneriyi kabul ederek Sevr'i küçük değişikliklerle onaylamak",
  "Sevr'in esaslarını koruyan hiçbir öneriyi kabul etmeyip bağımsızlık mücadelesini sürdürmek",
  "Kararı İstanbul hükûmetine bırakarak görüşmelerden çekilmek",
  "Doğu Anadolu'dan vazgeçip batıdaki toprakları korumaya çalışmak"],
 ["Misakımillî ile çelişir: Sevr'in esasları tam bağımsızlığı ortadan kaldırır.", "Misakımillî ile çelişir: TBMM milletin tek temsilcisidir, kararı İstanbul'a bırakamaz.", "Misakımillî ile çelişir: Misakımillî sınırları bölünemez bir bütündür."],
 "Misakımillî tam bağımsızlığı ve millî sınırların bütünlüğünü esas alır. Sevr'in esaslarını koruyan bir öneri bu ilkelerle bağdaşmadığı için TBMM öneriyi kabul etmemiş ve mücadeleyi sürdürmüştür.", "Misakımillî → ret ve mücadele.", cevap="B",
 g=("ust", "V06", ["Londra Konferansı'nda İtilaf devletlerinin önerisi (1921)", "“Sevr Antlaşması'nın bazı hükümleri yumuşatılabilir; ancak antlaşmanın esasları korunacaktır.” (temsilî)"], [], 28),
 kok_tipi="karar", beceri="karar verme"))

O = [
 oy("Görselde 1920 sonbaharında Doğu Cephesi'ndeki bir karargâh canlandırılmıştır.",
    [("Doğu Cephesi'nde Ermenilere karşı kazanılan başarıda komutan olan kişiyi yazınız.", 5, "Kâzım Karabekir."),
     ("Doğu Cephesi'nde kazanılan başarının Sevr Antlaşması açısından önemini açıklayınız.", 10, "Sevr'e göre Doğu Anadolu'da bir Ermeni devleti kurulacaktı. Doğu'daki başarı ve ardından imzalanan Gümrü Antlaşması'yla Ermeniler Sevr'den doğan haklarından vazgeçmiş; böylece Sevr'in ilk kez bir cephede fiilen geçersiz kaldığı görülmüştür.")],
    g=("ust", "V25", ["Doğu Cephesi karargâhı, 1920 (temsilî)"], [], 40)),
 oy("Belgede 1920'de Ankara'da yayımlanan bir gazete yazısından bir bölüm temsilî olarak verilmiştir.",
    [("Yazıya göre gazetenin Sevr karşısındaki tutumunu yazınız.", 5, "Sevr'i tanımamakta, reddetmektedir."),
     ("Yazıdaki “milletin iradesi” ifadesinin Millî Mücadele'nin hangi ilkesine dayandığını açıklayınız.", 10, "Millî egemenlik ilkesine dayanır: Karar yetkisi padişaha ya da İstanbul hükûmetine değil, milletin seçtiği temsilcilerden oluşan TBMM'ye aittir; bu nedenle milletin onayını almayan Sevr geçersiz sayılmıştır.")],
    g=("ust", "V32", ["“Sevr'i tanımıyoruz. Milletin iradesi bu antlaşmayı hükümsüz kılacaktır.” (Ankara'da yayımlanan bir gazeteden, 1920, temsilî)"], [], 30)),
 oy("Görseldeki öğrenciler (soldan sağa Zeynep, Emre ve Defne) Sevr Antlaşması'nın neden uygulanamadığını tartışmaktadır.",
    [("Görüşü hatalı olan öğrencinin adını yazınız.", 5, "Emre."),
     ("Bu öğrencinin görüşünü düzelterek Sevr'in nasıl geçersiz kaldığını açıklayınız.", 10, "Sevr kendiliğinden ortadan kalkmamıştır. TBMM'nin antlaşmayı tanımaması, halkın direnişi ve Doğu, Güney ve Batı cephelerinde kazanılan başarılar Sevr'i fiilen geçersiz kılmış; Lozan Antlaşması'yla Sevr kesin olarak ortadan kalkmıştır.")],
    g=("ust", "V10", ["Sevr, Mebusan Meclisi onaylamadığı için hukuken yürürlüğe girmedi.", "Sevr, İtilaf devletleri kendiliğinden vazgeçtiği için ortadan kalktı.", "Sevr, Türk milletinin direnişi ve cephelerdeki zaferlerle geçersiz kaldı."], [], 28)),
 oy("Haritada Sevr Antlaşması'na göre paylaştırılan bölgeler numaralarla gösterilmiştir " + SEVR7 + ".",
    [("Sevr'e göre 1 ve 2 numaralı bölgelerin bırakıldığı devleti yazınız.", 5, "Yunanistan."),
     ("Sevr'in 1 ve 2 numaralı bölgelerle ilgili hükümlerinin nasıl ortadan kalktığını açıklayınız.", 10, "Batı Cephesi'nde kazanılan zaferlerle (Sakarya, Büyük Taarruz) İzmir Eylül 1922'de kurtarılmış; Mudanya Ateşkesi'yle Doğu Trakya savaşmadan geri alınmış, Lozan Antlaşması'yla bu bölgeler Türkiye'ye bırakılmıştır.")],
    g=("ust", "V02", [], ["1", "2", "3", "4", "5", "6", "7"], 40)),
]
if __name__ == "__main__": set_kaydet("8", 7, S, O, tohum=7)
