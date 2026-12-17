from arac import *
from ita828_ortak import *
S = []
# 1 K2 köy · kolay
S.append(q("görselli", "kolay", "K2",
 "Görselde 1920'de bir Anadolu köyünde Sevr Antlaşması'nın haberini konuşan köylüler canlandırılmıştır. Köylülerden biri şöyle demiştir: “Askere gitmek zorunlu olmazsa yurdu kim savunacak? Üstelik ordumuz elli bin kişiyle sınırlanacakmış!”\n\n"
 "<b>Köylünün sözlerinde Sevr'in hangi hükümlerine tepki gösterilmektedir?</b>",
 ["Askerî hükümler", "Ekonomik hükümler", "Azınlıklarla ilgili hükümler", "Boğazlarla ilgili hükümler"],
 ["Karıştırılan alan: Kapitülasyonlar ve mali denetim söze konu olmamıştır.", "Karıştırılan alan: Sözde azınlıklardan söz edilmez.", "Karıştırılan alan: Sözde Boğazlardan söz edilmez."],
 "Zorunlu askerliğin kaldırılması ve ordunun 50.000 kişiyle sınırlanması Sevr'in askerî hükümleridir; köylü bu hükümlerin yurdu savunmasız bırakacağını dile getirmektedir.", "Askerlik, ordu → askerî.", cevap="A",
 g=("ust", "V26", ["Bir Anadolu köyü, 1920 (temsilî)"], [], 40), beceri="sınıflama"))

# 2 K1 öncüllü hukuki durum · orta
S.append(q("öncüllü", "orta", "K1",
 "Sevr Antlaşması'nın imzalanması ve hukuki durumu hakkında şunlar söylenmiştir:\n\nI. Osmanlı Mebusan Meclisi'nde onaylanmadığı için hukuken yürürlüğe girmemiştir.\nII. Damat Ferit Paşa'nın sadrazam olduğu dönemde imzalanmıştır.\nIII. TBMM'nin onayıyla yürürlüğe girmiştir.\n\n"
 "<b>Bunlardan hangileri doğrudur?</b>",
 ["Yalnız I", "Yalnız III", "I ve II", "II ve III"],
 ["Eksik değerlendirme: II de doğrudur.", "Ters bilgi: TBMM Sevr'i tanımamıştır.", "Ters bilgi: III yanlıştır."],
 "Mebusan Meclisi İstanbul'un işgalinden sonra dağıtıldığı için Sevr onaylanamamış ve hukuken yürürlüğe girmemiştir (I). Antlaşma Damat Ferit Paşa hükûmeti döneminde imzalanmıştır (II). TBMM ise Sevr'i tanımamıştır (III yanlış).", "I ve II.", cevap="C",
 beceri="ayırt etme"))

# 3 K3 V18 harita · kolay
S.append(q("görselli", "kolay", "K3",
 "Haritada bazı yerler numaralarla gösterilmiştir (1 Edirne, 2 İzmir, 3 Antalya, 4 Adana, 5 Erzurum; kırmızı nokta Ankara).\n\n"
 "<b>Sevr Antlaşması'na göre numaralı yerlerle ilgili aşağıdaki bilgilerden hangisi yanlıştır?</b>",
 ["1 numaralı yer Yunanistan'a bırakılmıştır.", "2 numaralı yer Yunan yönetimine bırakılmıştır.",
  "3 numaralı yer İtalya'nın nüfuz bölgesinde kalmıştır.", "4 numaralı yer Ermeni devletine bırakılmıştır."],
 ["Doğru bilgi: Edirne'nin bulunduğu Doğu Trakya Yunanistan'a bırakılmıştı.", "Doğru bilgi: İzmir ve çevresi Yunan yönetimine bırakılmıştı.", "Doğru bilgi: Antalya İtalya'nın nüfuz bölgesindeydi."],
 "Sevr'e göre Adana ve çevresi Ermenilere değil, Fransa'nın nüfuz bölgesine bırakılmıştı. Ermeni devleti Doğu Anadolu'da kurulacaktı.", "Adana → Fransa.", cevap="D",
 g=("ust", "V18", [], ["1", "2", "3", "4", "5"], 40), kok_tipi="olumsuz", beceri="harita okuma"))

# 4 K4 bar ordu · orta
S.append(q("grafikli", "orta", "K4",
 "Sevr Antlaşması'na göre Türk silahlı kuvvetleri en fazla 50.000 kişi olabilecekti. Grafikte Sevr'den sonraki aylarda TBMM'ye bağlı düzenli ordudaki asker sayısı temsilî olarak verilmiştir.\n\n"
 "<b>Grafiğe göre asker sayısı ilk kez hangi ayda Sevr'in öngördüğü sınırı aşmıştır?</b>",
 ["Ağustos 1920", "Ekim 1920", "Aralık 1920", "Şubat 1921"],
 ["Grafik okuma hatası: Ağustos'ta asker sayısı 40 bindir, sınırın altındadır.", "Grafik okuma hatası: Sınır Aralık'tan önce aşılmıştır.", "Grafik okuma hatası: Sınır Şubat'tan önce aşılmıştır."],
 "Ağustos 1920'de 40 bin olan asker sayısı Ekim 1920'de 55 bine çıkarak ilk kez 50 bin sınırını aşmıştır. TBMM, Sevr'in askerî hükümlerini tanımayarak orduyu güçlendirmeyi sürdürmüştür.", "Ekim: 55 > 50.", cevap="B",
 g=("bar", "Düzenli ordudaki asker sayısı (temsilî)", ["Ağustos 1920", "Ekim 1920", "Aralık 1920", "Şubat 1921"], [40, 55, 70, 90], "bin kişi"), beceri="grafik okuma"))

# 5 K5 tablo kurumlar · orta
S.append(q("bağlam + uzun şıklı", "orta", "K5",
 "Tabloda bazı kurumların Sevr Antlaşması karşısındaki tutumları verilmiştir.\n\n<b>Tablodaki bilgilere göre aşağıdakilerden hangisi söylenebilir?</b>",
 ["Sevr, İstanbul'daki yönetim tarafından kabul edilmiş, milletin temsilcisi olan TBMM tarafından ise reddedilmiştir.",
  "Sevr, tablodaki bütün kurumlar tarafından onaylanmıştır.",
  "Mebusan Meclisi Sevr'i görüşerek reddetmiştir.",
  "TBMM, Sevr'e antlaşma imzalanmadan önce onay vermiştir."],
 ["Tablo okuma hatası: TBMM Sevr'i tanımamış, Mebusan Meclisi de onaylayamamıştır.", "Tablo okuma hatası: Mebusan Meclisi kapalı olduğu için Sevr'i görüşememiştir.", "Tablo okuma hatası: TBMM Sevr'e hiçbir zaman onay vermemiştir."],
 "Saltanat Şurası onay vermiş ve İstanbul hükûmetinin heyeti antlaşmayı imzalamıştır; milletin seçtiği temsilcilerden oluşan TBMM ise Sevr'i tanımamıştır.", "İstanbul kabul, TBMM ret.", cevap="A",
 g=("gk", "tablo_svg", ["Kurum / heyet", "Sevr karşısındaki tutumu"],
    [["Saltanat Şurası", "İmzalanmasına onay verdi (Temmuz 1920)"], ["İstanbul hükûmetinin heyeti", "Antlaşmayı imzaladı (10 Ağustos 1920)"],
     ["Osmanlı Mebusan Meclisi", "Dağıtılmış olduğu için onaylayamadı"], ["TBMM", "Tanımadı, imzalayanları vatan haini ilan etti"]], [150, 238]),
 beceri="tablo okuma"))

# 6 K6 eşleştirme tarih-olay · kolay
S.append(q("görselli", "kolay", "K6",
 "Şemanın sol sütununda bazı tarihler, sağ sütununda bu tarihlerde yaşanan gelişmeler karışık olarak verilmiştir.\n\n<b>Doğru eşleştirme aşağıdakilerden hangisidir?</b>",
 ["I-d, II-b, III-c, IV-a", "I-b, II-c, III-d, IV-a", "I-b, II-d, III-c, IV-a", "I-b, II-d, III-a, IV-c"],
 ["Kronoloji: Saltanat Şurası Sevr'in imzalanmasından önce toplanmıştır.", "Kronoloji: Gümrü Aralık 1920'de, Sevr Ağustos 1920'de imzalanmıştır.", "Kronoloji: Lozan 1923'te, Gümrü 1920'de imzalanmıştır."],
 "Saltanat Şurası Temmuz 1920'de toplanmış (I-b), Sevr 10 Ağustos 1920'de (II-d), Gümrü 3 Aralık 1920'de (III-c), Lozan 24 Temmuz 1923'te (IV-a) imzalanmıştır.", "I-b, II-d, III-c, IV-a.", cevap="C",
 g=("gk", "eslestir", [("I", "Temmuz 1920"), ("II", "10 Ağustos 1920"), ("III", "3 Aralık 1920"), ("IV", "24 Temmuz 1923")],
    [("a", "Lozan Antlaşması imzalandı"), ("b", "Saltanat Şurası toplandı"), ("c", "Gümrü Antlaşması imzalandı"), ("d", "Sevr Antlaşması imzalandı")], "Tarih", "Gelişme"),
 kok_tipi="eşleştirme", beceri="kronoloji"))

# 7 K7 sıralama öncül · orta
S.append(q("öncüllü", "orta", "K7",
 "Aşağıda 1920 yılında yaşanan bazı gelişmeler karışık olarak verilmiştir:\n\nI. Saltanat Şurası'nın toplanması\nII. Osmanlı Mebusan Meclisi'nin dağıtılması\nIII. Sevr Antlaşması'nın imzalanması\nIV. TBMM'nin açılması\n\n"
 "<b>Bu gelişmelerin oluş sırası aşağıdakilerden hangisidir?</b>",
 ["IV - II - I - III", "II - IV - I - III", "II - I - IV - III", "I - II - IV - III"],
 ["Kronoloji: Mebusan Meclisi TBMM'den önce dağıtılmıştır.", "Kronoloji: TBMM Saltanat Şurası'ndan önce açılmıştır.", "Kronoloji: Saltanat Şurası Temmuz 1920'de toplanmıştır."],
 "Mebusan Meclisi 11 Nisan 1920'de dağıtılmış, TBMM 23 Nisan 1920'de açılmış, Saltanat Şurası Temmuz 1920'de toplanmış, Sevr 10 Ağustos 1920'de imzalanmıştır.", "II, IV, I, III.", cevap="B",
 kok_tipi="sıralama", beceri="kronoloji"))

# 8 K8 boşluk · kolay
S.append(q("bağlam", "kolay", "K8",
 "Sevr Antlaşması imzalanmasına rağmen Osmanlı Mebusan Meclisi'nde onaylanmamış ve Türk milletinin direnişi nedeniyle hiçbir zaman uygulanamamıştır. Bu nedenle Sevr, ---- bir antlaşma olarak nitelendirilir.\n\n"
 "<b>Bu metindeki boşluğa aşağıdakilerden hangisi getirilmelidir?</b>",
 ["kalıcı", "eşitlikçi", "karşılıklı çıkarları gözeten", "ölü doğmuş"],
 ["Ters anlam: Sevr hiç uygulanamamıştır.", "Ters anlam: Sevr ağır ve tek taraflı hükümler içerir.", "Ters anlam: Sevr yalnızca İtilaf devletlerinin çıkarlarını gözetir."],
 "İmzalandığı hâlde hiç yürürlüğe girmeyen ve uygulanamayan Sevr, “ölü doğmuş” bir antlaşma olarak nitelendirilir.", "ölü doğmuş.", cevap="D",
 kok_tipi="boşluk", beceri="kavram bilgisi"))

# 9 K9 D/Y iki panel · zor
S.append(q("görselli", "zor", "K9",
 "Görselin sol panelinde Temmuz 1920'de İstanbul'da toplanan Saltanat Şurası, sağ panelinde Ağustos 1920'de Ankara'da toplanan TBMM canlandırılmıştır.\n\n"
 "I. Soldaki kurulda bütün üyeler Sevr'in imzalanmasına karşı çıkmıştır.\nII. Sağdaki meclis Sevr'i tanımamıştır.\n"
 "III. Soldaki kurulun üyeleri halk tarafından seçilmiştir.\nIV. Sağdaki meclisin Sevr karşısındaki kararı millî egemenlik anlayışına dayanmaktadır.\n\n"
 "<b>Yargıların doğru (D) ya da yanlış (Y) olarak işaretlenmesi aşağıdakilerden hangisidir?</b>",
 ["Y - D - D - D", "Y - D - Y - D", "D - D - Y - D", "Y - Y - Y - D"],
 ["Bilgi hatası: Saltanat Şurası üyeleri seçimle değil, padişahın çağrısıyla gelmiştir.", "Bilgi hatası: Şurada yalnızca Topçu Rıza Paşa karşı çıkmıştır.", "Bilgi hatası: TBMM Sevr'i tanımamıştır."],
 "Saltanat Şurası'nda yalnızca Topçu Rıza Paşa imzaya karşı çıkmıştır (I Y). TBMM Sevr'i tanımamıştır (II D). Şura üyeleri halk tarafından seçilmemiştir (III Y). TBMM kararını milletin iradesine dayandırmıştır (IV D).", "Y, D, Y, D.", cevap="B",
 g=("ust", "V05", ["Saltanat Şurası", "TBMM"], [], 30),
 beceri="değerlendirme"))

# 10 K12 ağaç · zor
S.append(q("görselli", "zor", "K12",
 "Yukarıdaki etkinlikte Y1'den başlanarak her yargı doğru (D) ya da yanlış (Y) olarak değerlendirilip ilerlenecektir.\n\n<b>Bütün değerlendirmeleri doğru yapan öğrenci hangi çıkışa ulaşır?</b>",
 ["3", "4", "6", "7"],
 ["Kavram yanılgısı: TBMM Sevr'i tanımamıştır, Y3 doğrudur.", "Kavram yanılgısı: Sevr İstanbul hükûmeti adına imzalanmıştır, Y1 doğrudur.", "Kavram yanılgısı: Y1 doğrudur; Boğazlar Türk denetiminde kalmamıştır."],
 "Sevr İstanbul hükûmeti adına imzalanmıştır (D). Boğazlar Türk denetiminde kalmamış, uluslararası komisyona bırakılmıştır (Y). TBMM Sevr'i tanımamıştır (D).", "D → Y → D = 3.", cevap="A",
 g=("gk", "agac", ["Sevr, İstanbul hükûmeti adına imzalandı.", "Sevr'e göre Boğazlar Türk denetiminde kaldı.", "TBMM Sevr'i tanımadı."]),
 beceri="değerlendirme"))

# 11 Tip3c varsayım · zor
S.append(q("bağlam + uzun şıklı", "zor", "Tip3c",
 "Görselde 1920'de Anadolu Ajansı'nda Sevr'in askerî hükümleriyle ilgili bir haberin hazırlanışı canlandırılmıştır. Haberde şu yorum yer almaktadır: “Ordusu elli bin kişiyle sınırlanan; ağır silahı, uçağı ve savaş gemisi olmayan bir devlet, yurdunu hiçbir saldırıya karşı savunamaz.”\n\n"
 "<b>Bu yorumun dayandığı varsayım aşağıdakilerden hangisidir?</b>",
 ["Ordunun küçültülmesi devletin bütçesini rahatlatır.",
  "Askerî güç, bir devletin ekonomik gücünden tamamen bağımsızdır.",
  "Sevr'in en ağır hükümleri ekonomik alandadır.",
  "Bir devletin bağımsızlığını koruyabilmesi, yeterli askerî güce sahip olmasına bağlıdır."],
 ["Yorumla ilgisiz: Yorum bütçeden değil, savunmadan söz eder.", "Yorumla ilgisiz: Yorumda ekonomik güçle ilgili bir yargı yoktur.", "Yorumla çelişir: Yorum askerî hükümlerin ağırlığını vurgular."],
 "Yorum, askerî gücü sınırlanan bir devletin yurdunu savunamayacağını söyler; bu yargı, bağımsızlığı korumanın yeterli askerî güce bağlı olduğu varsayımına dayanır.", "Savunma = bağımsızlık.", cevap="D",
 g=("ust", "V27", ["Anadolu Ajansı, 1920 (temsilî)"], [], 40),
 kok_tipi="varsayım", beceri="varsayım bulma"))

# 12 K13 görüş · orta
S.append(q("görselli", "orta", "K13",
 "Görseldeki öğrenciler (soldan sağa Elif, Ali ve Defne) Sevr Antlaşması'nın ekonomik hükümleri hakkında konuşmaktadır.\n\n<b>Hangi öğrencilerin söyledikleri doğrudur?</b>",
 ["Yalnız Elif", "Yalnız Defne", "Elif ve Ali", "Ali ve Defne"],
 ["Eksik değerlendirme: Ali'nin söylediği de doğrudur.", "Ters bilgi: Kapitülasyonlar Lozan'da kaldırılmıştır.", "Ters bilgi: Defne'nin söylediği yanlıştır."],
 "Sevr'e göre kapitülasyonlar genişletilecek (Elif) ve devletin bütçesi İtilaf devletlerinin denetimine girecekti (Ali). Bu hükümler Lozan'da korunmamış, kapitülasyonlar kaldırılmıştır (Defne yanlış).", "Elif ve Ali.", cevap="C",
 g=("ust", "V33", ["Sevr'e göre kapitülasyonlar genişletilecekti.", "Sevr'e göre devletin bütçesi İtilaf devletlerinin denetimine girecekti.", "Sevr'in ekonomik hükümleri Lozan'da da aynen korundu."], [], 28),
 kok_tipi="görüş", beceri="değerlendirme"))

O = [
 oy("Görselde Ağustos 1920'de TBMM'de Sevr Antlaşması'nın görüşüldüğü bir oturum canlandırılmıştır.",
    [("TBMM'nin Sevr'i imzalayanlar ve onay verenler hakkında aldığı kararı yazınız.", 5, "Vatan haini ilan etmiştir."),
     ("Bu kararın TBMM'nin hangi niteliğini gösterdiğini açıklayınız.", 10, "TBMM kendisini milletin tek meşru temsilcisi olarak görmektedir; milletin onayı olmadan yapılan antlaşmaları ve İstanbul yönetiminin kararlarını tanımadığını bu kararla ortaya koymuştur.")],
    g=("ust", "V22", ["TBMM, Ağustos 1920 (temsilî)"], [], 40)),
 oy("Grafikte Sevr'den sonra halkın TBMM'ye yaptığı bağışların türlere göre dağılımı temsilî olarak verilmiştir.",
    [("Grafiğe göre en büyük payı alan bağış türünü yazınız.", 5, "Para."),
     ("Halkın yaptığı bağışların Millî Mücadele için önemini açıklayınız.", 10, "TBMM'nin imkânları sınırlıydı; halkın para, hayvan, erzak ve cephane bağışları ordunun ihtiyaçlarını karşılamış, halkın Sevr'i tanımadığını ve mücadeleyi desteklediğini göstermiştir.")],
    g=("pasta", "TBMM'ye yapılan bağışların türleri (temsilî)", [("Para", 40), ("Hayvan", 25), ("Erzak", 20), ("Cephane", 15)])),
 oy("Haritada Millî Mücadele'de önemli savaşların yapıldığı bazı yerler numaralarla gösterilmiştir (1 İnönü, 2 Sakarya, 3 Kars, 4 Antep).",
    [("Sevr'den sonra Ermenilere karşı başarı kazanılan yerin numarasını yazınız.", 5, "3 (Kars)."),
     ("1 ve 2 numaralı yerlerde kazanılan zaferlerin Sevr'in geçersiz kalmasına katkısını açıklayınız.", 10, "İnönü ve Sakarya zaferleriyle Yunan ilerleyişi durdurulmuş, TBMM'nin askerî gücü kanıtlanmıştır. Bu zaferlerden sonra İtilaf devletleri Sevr'i olduğu gibi uygulatamayacaklarını anlamış, Fransa Ankara Antlaşması'nı imzalamış ve Sevr fiilen geçersiz kalmaya başlamıştır.")],
    g=("ust", "V20", [], ["1", "2", "3", "4"], 44)),
 oy("Şemada Saltanat Şurası ile TBMM karşılaştırılmış, ortak alan boş bırakılmıştır.",
    [("Ortak alana yazılabilecek bir özellik yazınız.", 5, "İkisi de 1920'de Sevr Antlaşması hakkında karar vermiştir / İkisi de 1920'de toplanmıştır."),
     ("İki kurulun Sevr karşısındaki farklı tutumlarının nedenini açıklayınız.", 10, "Saltanat Şurası padişahın başkanlığında, saltanatın ve İstanbul yönetiminin devamını gözeterek İtilaf devletlerine boyun eğmiştir. TBMM ise milletin seçtiği temsilcilerden oluştuğu için millî egemenliği ve tam bağımsızlığı esas almış, Sevr'i tanımamıştır.")],
    g=("gk", "venn", "Saltanat Şurası", "TBMM", ["Padişah başkanlığında", "Sevr'e onay verdi"], ["?"], ["Seçilmiş temsilciler", "Sevr'i tanımadı"])),
]
if __name__ == "__main__": set_kaydet("8", 8, S, O, tohum=8)
