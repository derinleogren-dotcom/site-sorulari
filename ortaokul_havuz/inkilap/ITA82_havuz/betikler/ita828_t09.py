from arac import *
from ita828_ortak import *
S = []
# 1 K2 renkli harita mor · kolay
S.append(q("görselli", "kolay", "K2",
 "Haritada Sevr Antlaşması'na göre Anadolu ve Trakya'nın paylaşımı renklerle temsilî olarak gösterilmiştir.\n\n"
 "<b>Haritada mor renkle gösterilen bölge, Sevr'e göre hangi devletin nüfuz bölgesine bırakılmıştır?</b>",
 ["Yunanistan", "Fransa", "İtalya", "İngiltere"],
 ["Karıştırılan bölge: Yunanistan'a İzmir ve çevresi ile Doğu Trakya bırakılmıştı.", "Karıştırılan bölge: İtalya'nın nüfuz bölgesi Antalya ve Konya'nın güneyiydi.", "Karıştırılan bölge: Haritada İngiltere'ye bırakılan bir Anadolu bölgesi yoktur."],
 "Sevr'e göre Adana ve çevresini kapsayan güney bölgesi Fransa'nın nüfuz bölgesine bırakılmıştı.", "Mor → Fransa.", cevap="B",
 g=("ust", "V01", ["Sevr Antlaşması'na göre paylaşım (temsilî)"], [], 30), beceri="harita okuma"))

# 2 K1 öncüllü toprak · orta
S.append(q("öncüllü", "orta", "K1",
 "Sevr Antlaşması'nın toprakla ilgili hükümleri hakkında şunlar söylenmiştir:\n\nI. Doğu Trakya Yunanistan'a bırakılmıştı.\nII. Antalya ve çevresi Fransa'nın nüfuz bölgesiydi.\nIII. Güneydoğu Anadolu'da özerk bir yönetim kurulması öngörülmüştü.\n\n"
 "<b>Bunlardan hangileri doğrudur?</b>",
 ["Yalnız I", "I ve II", "I ve III", "II ve III"],
 ["Eksik değerlendirme: III de doğrudur.", "Ters bilgi: Antalya İtalya'nın nüfuz bölgesiydi.", "Ters bilgi: II yanlıştır."],
 "Doğu Trakya Yunanistan'a bırakılmış (I), Güneydoğu Anadolu'da özerk bir yönetim öngörülmüştür (III). Antalya ve çevresi ise Fransa'nın değil İtalya'nın nüfuz bölgesiydi (II yanlış).", "I ve III.", cevap="C",
 beceri="ayırt etme"))

# 3 K3 kart4 · kolay
S.append(q("görselli", "kolay", "K3",
 "Numaralı kartlara Millî Mücadele yıllarında dile getirilen bazı düşünceler yazılmıştır.\n\n"
 "<b>Hangi numaralı karttaki düşünce Mustafa Kemal'in Sevr Antlaşması karşısındaki tutumuyla uyuşmaz?</b>",
 ["1", "2", "3", "4"],
 ["Uyumlu düşünce: Mustafa Kemal Sevr'i tanımamıştır.", "Uyumlu düşünce: Tam bağımsızlık Misakımillî'nin esasıdır.", "Uyumlu düşünce: Bu ilke Amasya Genelgesi'nde dile getirilmiştir."],
 "Mustafa Kemal Sevr'i bütünüyle reddetmiş, hiçbir hükmünü kabul etmemiştir; küçük değişikliklerle kabul düşüncesi onun tutumuyla uyuşmaz.", "3 → kısmi kabul.", cevap="C",
 g=("ust", "V11", ["Sevr'i tanımıyoruz.", "Millî sınırlar içinde tam bağımsızlık esastır.", "Sevr'in bazı hükümleri küçük değişikliklerle kabul edilebilir.", "Milletin bağımsızlığını yine milletin azim ve kararı kurtaracaktır."], [], 28, kart_ek(4)),
 kok_tipi="olumsuz", beceri="sınıflama"))

# 4 K4 çift çizgi gazete · orta
S.append(q("grafikli", "orta", "K4",
 "Grafikte Sevr'in imzalanmasından sonraki aylarda Anadolu ve İstanbul gazetelerinde Sevr'e karşı yayımlanan yazıların sayısı temsilî olarak verilmiştir.\n\n"
 "<b>Grafiğe göre Kasım ayında Anadolu gazetelerindeki yazı sayısı, İstanbul gazetelerindekinin kaç katıdır?</b>",
 ["5", "6", "8", "10"],
 ["Grafik okuma hatası: Değerler yanlış okunmuş.", "Grafik okuma hatası: Eylül değerleri kullanılmış (25 ÷ 4 ≈ 6).", "Grafik okuma hatası: Ekim değerleri kullanılmış (40 ÷ 5 = 8)."],
 "İşgal altındaki İstanbul'da basın sansür altındayken Anadolu basını Sevr'e karşı kamuoyu oluşturmuştur.", "50 ÷ 5 = 10.", cevap="D",
 g=("cizgi", "Sevr'e karşı yazı sayısı (temsilî)", ["Ağustos", "Eylül", "Ekim", "Kasım"], [("Anadolu gazeteleri", [12, 25, 40, 50], 0), ("İstanbul gazeteleri", [8, 4, 5, 5], 1)], "yazı"),
 beceri="hesaplama"))

# 5 K5 tablo antlaşmalar · orta
S.append(q("bağlam + uzun şıklı", "orta", "K5",
 "Tabloda Sevr Antlaşması'nın bazı hükümlerini geçersiz kılan antlaşmalar verilmiştir.\n\n<b>Tablodaki bilgilere göre aşağıdakilerden hangisi söylenebilir?</b>",
 ["Sevr'in hükümleri, farklı taraflarla yapılan antlaşmalarla aşamalı olarak ortadan kaldırılmıştır.",
  "Sevr'in bütün hükümleri tek bir antlaşmayla ortadan kaldırılmıştır.",
  "Sevr'in ilk geçersiz kalan hükmü Batı Anadolu ile ilgilidir.",
  "Fransa, Sevr'in Güney'le ilgili hükmünü Lozan'a kadar uygulamıştır."],
 ["Tablo okuma hatası: Tabloda farklı yıllarda yapılan dört antlaşma vardır.", "Tablo okuma hatası: İlk geçersiz kalan hüküm Doğu'daki Ermeni devletiyle ilgilidir.", "Tablo okuma hatası: Fransa 1921'de Ankara Antlaşması'nı imzalamıştır."],
 "Tabloda Gümrü (1920), Ankara (1921), Mudanya (1922) ve Lozan (1923) antlaşmalarıyla Sevr'in hükümlerinin farklı taraflarla, adım adım ortadan kaldırıldığı görülmektedir.", "Aşamalı ortadan kalkma.", cevap="A",
 g=("gk", "tablo_svg", ["Antlaşma", "Taraf", "Geçersiz kalan Sevr hükmü"],
    [["Gümrü (1920)", "Ermeniler", "Doğu'da Ermeni devleti"], ["Ankara (1921)", "Fransa", "Güney'deki Fransız bölgesi"],
     ["Mudanya (1922)", "İtilaf devletleri", "Doğu Trakya'nın Yunanistan'a verilmesi"], ["Lozan (1923)", "İtilaf devletleri ve Yunanistan", "Sevr'in bütün hükümleri"]], [104, 112, 172]),
 beceri="tablo okuma"))

# 6 K6 eşleştirme tepki türü · kolay
S.append(q("görselli", "kolay", "K6",
 "Şemanın sol sütununda Sevr Antlaşması'na karşı gösterilen bazı tepkiler, sağ sütununda tepki türleri karışık olarak verilmiştir.\n\n<b>Doğru eşleştirme aşağıdakilerden hangisidir?</b>",
 ["1-a, 2-d, 3-c, 4-b", "1-c, 2-a, 3-d, 4-b", "1-c, 2-d, 3-b, 4-a", "1-c, 2-d, 3-a, 4-b"],
 ["Karıştırılan tür: Mitingler halkın toplu tepkisidir.", "Karıştırılan tür: Vatan haini kararı siyasi bir tepkidir.", "Karıştırılan tür: Doğu harekâtı askerî bir tepkidir."],
 "Protesto mitingleri halkın toplu tepkisi (1-c), vatan haini kararı TBMM'nin siyasi tepkisi (2-d), Doğu harekâtı askerî tepki (3-a), gazete yazıları ise basın yoluyla tepkidir (4-b).", "1-c, 2-d, 3-a, 4-b.", cevap="D",
 g=("ust", "V13", ["Protesto mitingleri", "Vatan haini kararı", "Doğu harekâtı", "Gazete yazıları",
                   "Askerî tepki", "Basın yoluyla tepki", "Halkın toplu tepkisi", "Siyasi tepki"], [], 26, eslestir_ek(4)),
 kok_tipi="eşleştirme", beceri="sınıflama"))

# 7 K7 merdiven · orta
S.append(q("görselli", "orta", "K7",
 "Basamaklara Sevr Antlaşması'nın ortadan kalkması sürecindeki bazı gelişmeler oluş sırasına göre yazılmış, bir basamak boş bırakılmıştır.\n\n<b>Boş basamağa aşağıdakilerden hangisi yazılmalıdır?</b>",
 ["Büyük Taarruz başladı.", "Sevr Antlaşması imzalandı.", "TBMM açıldı.", "Saltanat Şurası toplandı."],
 ["Kronoloji: Sevr Ağustos 1920'de, Gümrü'den önce imzalanmıştır.", "Kronoloji: TBMM Nisan 1920'de açılmıştır.", "Kronoloji: Saltanat Şurası Temmuz 1920'de toplanmıştır."],
 "Ankara Antlaşması Ekim 1921'de imzalanmış, Büyük Taarruz Ağustos 1922'de başlamış, ardından Ekim 1922'de Mudanya Ateşkesi imzalanmıştır.", "1921 ile Ekim 1922 arası → Büyük Taarruz.", cevap="A",
 g=("ust", "V28", ["Aralık 1920 · Gümrü Antlaşması", "Ekim 1921 · Ankara Antlaşması", "?", "Ekim 1922 · Mudanya Ateşkesi", "Temmuz 1923 · Lozan Antlaşması"], [], 26),
 kok_tipi="sıralama", beceri="kronoloji"))

# 8 K8 kavram6 · kolay
S.append(q("görselli", "kolay", "K8",
 "Kavram haritasının merkezine “Mustafa Kemal'in Sevr karşısındaki tutumu” yazılmış, dallardan biri soru işaretiyle boş bırakılmıştır.\n\n<b>Soru işaretli dala aşağıdakilerden hangisi yazılabilir?</b>",
 ["Saltanat Şurası'na katılarak onay verdi.", "Misakımillî'den taviz vermedi.", "Sevr'e karşı yalnızca diplomatik yollarla mücadele etti.", "İtilaf devletleriyle Sevr'i uygulamak için anlaştı."],
 ["Ters bilgi: Saltanat Şurası İstanbul'da toplanmış, Mustafa Kemal katılmamıştır.", "Eksik bilgi: Mustafa Kemal Sevr'e karşı askerî mücadeleyi de yönetmiştir.", "Ters bilgi: Mustafa Kemal Sevr'i tanımamıştır."],
 "Mustafa Kemal Sevr'i tanımamış ve Misakımillî'de belirlenen tam bağımsızlık ve millî sınırlar ilkelerinden taviz vermemiştir.", "Misakımillî'den taviz yok.", cevap="B",
 g=("ust", "V34", ["Sevr'i tanımadı", "Sevr'i “idam fermanı” olarak nitelendirdi", "Millete direniş çağrısı yaptı", "Düzenli orduyu güçlendirdi", "Cephelerde mücadeleyi yönetti", "?", "Mustafa Kemal'in Sevr karşısındaki tutumu"], [], 26),
 kok_tipi="boşluk", beceri="kavram bilgisi"))

# 9 K9 D/Y terazi · zor
S.append(q("görselli", "zor", "K9",
 "Bir öğrenci, Sevr Antlaşması'nın akıbetini terazi benzetmesiyle anlatmak için yukarıdaki görseli hazırlamıştır. Terazinin bir kefesinde “Türk milletinin direnişi”, diğer kefesinde “Sevr Antlaşması” yazmaktadır.\n\n"
 "I. Görsel, Türk milletinin direnişinin Sevr'i geçersiz kıldığını simgelemektedir.\nII. Görsele göre Sevr kendiliğinden ortadan kalkmıştır.\n"
 "III. Görsel, Sevr'in Türk milletinin iradesine dayandığını göstermektedir.\nIV. Görseldeki düşünce, Sevr'in hiçbir zaman uygulanamamasıyla desteklenebilir.\n\n"
 "<b>Yargıların doğru (D) ya da yanlış (Y) olarak işaretlenmesi aşağıdakilerden hangisidir?</b>",
 ["D - D - Y - D", "D - Y - D - D", "Y - Y - Y - D", "D - Y - Y - D"],
 ["Yorum hatası: Görselde Sevr'i ağır basan direniş etkisiz kılar; kendiliğinden kalkma yoktur.", "Yorum hatası: Sevr milletin onayı olmadan imzalanmıştır.", "Yorum hatası: Ağır basan kefe direnişin üstünlüğünü simgeler."],
 "Direnişin yazılı olduğu kefe ağır basmaktadır; bu, direnişin Sevr'i geçersiz kıldığını simgeler (I D). Sevr kendiliğinden değil, direnişle ortadan kalkmıştır (II Y). Sevr milletin iradesine dayanmaz, milletin onayı olmadan imzalanmıştır (III Y). Sevr'in hiç uygulanamaması bu düşünceyi destekler (IV D).", "D, Y, Y, D.", cevap="D",
 g=("ust", "V17", ["Türk milletinin direnişi", "Sevr Antlaşması"], [], 30),
 beceri="değerlendirme"))

# 10 K11 hipotez · zor
S.append(q("bağlam + uzun şıklı", "zor", "K11",
 "Bir öğrenci şu hipotezi kurmuştur: “İtilaf devletleri, Sevr Antlaşması'nı hazırlarken Türk milletinin direnme gücünü yanlış değerlendirmiştir.”\n\n"
 "<b>Aşağıdakilerden hangisi bu hipotezi destekleyen bir kanıt olarak kullanılabilir?</b>",
 ["Sevr'in Paris yakınlarındaki Sevr kasabasında imzalanması",
  "Sevr'e göre İstanbul'un şartlı olarak Türklere bırakılması",
  "İtilaf devletlerinin Sevr'i uygulayamayıp Lozan'da yeni bir antlaşma imzalamak zorunda kalması",
  "Saltanat Şurası'nın Temmuz 1920'de padişahın başkanlığında toplanması"],
 ["İlgisiz kanıt: İmza yeri, direnme gücünün nasıl değerlendirildiğini göstermez.", "İlgisiz kanıt: Bu bir antlaşma hükmüdür, sonucu göstermez.", "İlgisiz kanıt: Bu, antlaşmanın imzalanma sürecine ait bir bilgidir."],
 "İtilaf devletleri Türk milletinin Sevr'i kabul edeceğini düşünmüştü. Ancak direniş sonucunda Sevr uygulanamamış ve Lozan'da yeni bir antlaşma yapılmak zorunda kalınmıştır; bu durum direnme gücünün yanlış değerlendirildiğini gösterir.", "Sevr uygulanamadı → Lozan.", cevap="C",
 kok_tipi="hipotez", beceri="kanıt değerlendirme"))

# 11 H1 telgraf · orta → zor
S.append(q("görselli", "zor", "H1",
 "Görselde 1920'de Anadolu'dan gönderilen telgrafların Ankara'da okunması canlandırılmıştır. Bu telgraflardan birinde şöyle yazmaktadır: “Biz Sevr'i tanımıyoruz. Vatanımızın bir karışını bile düşmana bırakmayacağız. Büyük Millet Meclisimizin her kararına uyacağız.” (temsilî)\n\n"
 "<b>Bu telgraftan aşağıdakilerden hangisine ulaşılabilir?</b>",
 ["Halk, Sevr'in bazı hükümlerini kabul etmeye hazırdır.", "Halk, TBMM'yi milletin meşru temsilcisi olarak görmektedir.",
  "Halk, kurtuluşu İstanbul hükûmetinden beklemektedir.", "Telgraf, Sevr imzalanmadan önce gönderilmiştir."],
 ["Kaynakla çelişir: Telgrafta vatanın bir karışının bile bırakılmayacağı söylenir.", "Kaynakla çelişir: Telgrafta İstanbul hükûmetinden söz edilmez, TBMM'ye bağlılık bildirilir.", "Kaynakla çelişir: Telgraf Sevr'i tanımadığını söyler; Sevr imzalanmıştır."],
 "Telgrafı gönderenler TBMM'nin her kararına uyacaklarını söyleyerek onu milletin meşru temsilcisi olarak gördüklerini göstermektedir.", "TBMM'ye bağlılık.", cevap="B",
 g=("ust", "V27", ["Ankara, 1920 (temsilî)"], [], 40), kok_tipi="kaynak", beceri="kaynak yorumlama"))

# 12 Tip3d düzeltme · orta
S.append(q("bağlam + uzun şıklı", "orta", "Tip3d",
 "Bir öğrenci defterine şu cümleyi yazmıştır: “Saltanat Şurası'nda Sevr'in imzalanmasına yalnızca Topçu Rıza Paşa onay vermiş, diğer üyeler karşı çıkmıştır.”\n\n"
 "<b>Bu cümlenin doğru olması için aşağıdaki düzeltmelerden hangisi yapılmalıdır?</b>",
 ["“onay vermiş” ile “karşı çıkmıştır” ifadelerinin yerleri değiştirilmelidir.", "“Topçu Rıza Paşa” yerine “Mustafa Kemal” yazılmalıdır.",
  "“Saltanat Şurası” yerine “TBMM” yazılmalıdır.", "“yalnızca” sözcüğü cümleden çıkarılmalıdır."],
 ["Yanlış düzeltme: Mustafa Kemal Saltanat Şurası'nda bulunmamıştır.", "Yanlış düzeltme: TBMM Sevr'e onay vermemiştir.", "Yetersiz düzeltme: Cümle yine Topçu Rıza Paşa'nın onay verdiğini söyler."],
 "Saltanat Şurası'nda Topçu Rıza Paşa imzaya karşı çıkan tek üye olmuş, diğer üyeler onay vermiştir; iki ifadenin yerleri değiştirilince cümle doğru olur.", "Yer değiştirme.", cevap="A",
 kok_tipi="düzeltme", beceri="hata düzeltme"))

O = [
 oy("Şemada Sevr Antlaşması'nın imzalanmasının bazı sonuçları verilmiş, bir kutu boş bırakılmıştır.",
    [("Boş kutuya yazılabilecek bir sonuç yazınız.", 5, "Gazetelerde Sevr'e karşı yazılar yayımlandı / Halk TBMM'ye bağışta bulundu / İstanbul hükûmetinin itibarı azaldı."),
     ("Sevr'in Türk milletinin birliğine etkisini açıklayınız.", 10, "Sevr'in ağır hükümleri milletin varlığını tehdit ettiği için farklı kesimler ortak tehlikeye karşı birleşmiş, TBMM etrafında toplanarak Millî Mücadele'ye destek vermiştir.")],
    g=("ust", "V08", ["Sevr Antlaşması imzalandı", "Mitingler düzenlendi", "TBMM imzalayanları vatan haini ilan etti", "Millî Mücadele'ye katılım arttı", "?"], [], 26)),
 oy("Haritada Marmara çevresindeki bazı yerler numaralarla gösterilmiştir (1 Çanakkale, 2 İstanbul, 3 Edirne). Taralı alan Sevr Antlaşması'nda özel olarak düzenlenen bölgeyi göstermektedir.",
    [("Sevr'e göre taralı bölgenin yönetiminin kime bırakıldığını yazınız.", 5, "Uluslararası Boğazlar Komisyonu'na."),
     ("Boğazların bu şekilde yönetilmesinin Türk egemenliğine etkisini açıklayınız.", 10, "Boğazlar Türk yurdunun güvenliği ve ekonomisi için hayati önemdedir; yönetiminin yabancılardan oluşan bir komisyona bırakılması Türklerin kendi topraklarında söz sahibi olamaması, başkent İstanbul'un savunmasız kalması demekti.")],
    g=("ust", "V19", [], ["1", "2", "3"], 44)),
 oy("Görselde 1920'de TBMM'de Sevr Antlaşması'nın görüşüldüğü bir oturum canlandırılmıştır. Balonlarda iki milletvekilinin sözleri verilmiştir.",
    [("Milletvekillerinin Sevr karşısındaki ortak tutumunu yazınız.", 5, "Sevr'i tanımamakta, reddetmektedirler."),
     ("Milletvekillerinin sözlerini Misakımillî'nin tam bağımsızlık ilkesiyle ilişkilendirerek açıklayınız.", 10, "Misakımillî siyasi, askerî ve ekonomik bağımsızlığı kısıtlayan her türlü sınırlamayı reddeder. Milletvekilleri de Sevr'in bağımsızlığı yok eden hükümlerini kabul etmeyerek bu ilkeye bağlı kalmıştır.")],
    g=("ust", "V04", ["Sevr'i kabul eden bir millet bağımsızlığını kendi eliyle yok etmiş olur.", "Misakımillî sınırlarından bir karış toprak bile verilemez."], [], 28)),
 oy("Tabloda bazı konularda Sevr Antlaşması'nın hükümleri ile Misakımillî kararları karşılaştırılmış, bir hücre boş bırakılmıştır.",
    [("Boş hücreye yazılması gereken Misakımillî kararını yazınız.", 5, "Kapitülasyonlar kaldırılacaktır (siyasi, adli ve mali gelişmemizi engelleyen kayıtlar kabul edilmeyecektir)."),
     ("Tablodaki karşılaştırmaya göre Sevr'in TBMM tarafından neden kabul edilemeyeceğini açıklayınız.", 10, "Sevr, Misakımillî'nin tam bağımsızlık ve millî sınırların bütünlüğü ilkeleriyle çelişir; kapitülasyonları genişletir, Boğazları yabancılara bırakır, azınlıkları yabancı denetimine verir. Misakımillî'yi esas alan TBMM bu nedenle Sevr'i kabul edemezdi.")],
    g=("gk", "tablo_svg", ["Konu", "Sevr Antlaşması", "Misakımillî"],
       [["Kapitülasyonlar", "Genişletilecek", "?"], ["Boğazlar", "Uluslararası komisyona bırakılacak", "İstanbul'un güvenliği sağlanarak ticarete açılacak"],
        ["Azınlık hakları", "İtilaf devletlerinin denetiminde", "Komşu ülkelerdeki Müslümanlara tanınan haklar ölçüsünde"]], [124, 116, 148])),
]
if __name__ == "__main__": set_kaydet("8", 9, S, O, tohum=9)
