from arac import *
from ita828_ortak import *
S = []
# 1 K2 V21 · kolay
S.append(q("görselli", "kolay", "K2",
 "Haritada Doğu Anadolu ve çevresindeki bazı yerler numaralarla gösterilmiştir (1 Erzurum, 2 Sarıkamış, 3 Kars, 4 Gümrü). Sevr'in Doğu Anadolu ile ilgili hükmünü ortadan kaldıran antlaşma, 4 numaralı yerde Aralık 1920'de imzalanmıştır.\n\n<b>Bu antlaşma aşağıdakilerden hangisidir?</b>",
 ["Moskova Antlaşması", "Gümrü Antlaşması", "Kars Antlaşması", "Ankara Antlaşması"],
 ["Karıştırılan antlaşma: Moskova Antlaşması Mart 1921'de Sovyet Rusya ile imzalanmıştır.", "Karıştırılan antlaşma: Kars Antlaşması Ekim 1921'de Kafkas cumhuriyetleriyle imzalanmıştır.", "Karıştırılan antlaşma: Ankara Antlaşması 1921'de Fransa ile imzalanmıştır."],
 "Doğu Cephesi'nde Ermenilerin yenilmesinden sonra 3 Aralık 1920'de imzalanan Gümrü Antlaşması ile Ermeniler Sevr'den doğan haklarından vazgeçmiştir.", "Gümrü.", cevap="B",
 g=("ust", "V21", [], ["1", "2", "3", "4"], 44), beceri="harita okuma"))

# 2 K1 öncüllü · orta
S.append(q("öncüllü", "orta", "K1",
 "Sevr Antlaşması'nın ekonomik hükümleriyle ilgili şunlar söylenmiştir:\n\nI. Kapitülasyonlar genişletilerek sürdürülecekti.\nII. Devletin bütçesi ve mali işleri İtilaf devletlerinin denetimine girecekti.\nIII. Türk tüccarlarına yabancı ülkelerde ayrıcalıklar tanınacaktı.\n\n"
 "<b>Bunlardan hangileri doğrudur?</b>",
 ["Yalnız I", "I ve II", "II ve III", "I, II ve III"],
 ["Eksik değerlendirme: II de doğrudur.", "Ters bilgi: Ayrıcalıklar Türk tüccarlarına değil yabancılara tanınmıştır.", "Ters bilgi: III yanlıştır."],
 "Sevr'e göre kapitülasyonlar genişletilmiş ve maliye İtilaf devletlerinin denetimine bırakılmıştır; ayrıcalıklar Türklere değil, yabancılara tanınmıştır.", "I ve II.", cevap="B",
 beceri="ayırt etme"))

# 3 K3 kalan toprak · kolay
S.append(q("görselli", "kolay", "K3",
 "Haritada Sevr Antlaşması'na göre Türklere bırakılan alan koyu renkle temsilî olarak gösterilmiştir.\n\n<b>Haritadaki koyu renkli alanla ilgili aşağıdakilerden hangisi söylenemez?</b>",
 ["Orta Anadolu'nun büyük bölümünü kapsamaktadır.", "Karadeniz kıyısının bir kısmını içermektedir.",
  "Ege kıyılarını içine almamaktadır.", "Türk yurdunun bütün kıyılarını kapsamaktadır."],
 ["Söylenebilir: Alan Orta Anadolu'yu kapsar.", "Söylenebilir: Alan Karadeniz kıyısına ulaşır.", "Söylenebilir: Ege kıyıları alanın dışındadır."],
 "Sevr, Türklere yalnızca Orta Anadolu ile Karadeniz kıyısının bir bölümünü bırakmış; Ege ve Akdeniz kıyılarını yabancılara vermiştir.", "Bütün kıyılar değil.", cevap="D",
 g=("ust", "V03", ["Sevr'e göre Türklere bırakılan alan (temsilî)"], [], 40), kok_tipi="olumsuz", beceri="harita okuma"))

# 4 K4 çizgi · orta
S.append(q("grafikli", "orta", "K4",
 "Grafikte 1920 yılında Ankara'da yayımlanan Hâkimiyet-i Milliye gazetesinin satış sayısı temsilî olarak verilmiştir.\n\n<b>Grafiğe göre Ağustos-Aralık arasındaki artış, Haziran-Ağustos arasındaki artışın kaç katıdır?</b>",
 ["2", "3", "4", "5"],
 ["Hesap hatası: Yalnızca Ağustos-Ekim farkı alınmış.", "Hesap hatası: Aralık değeri Haziran'a bölünmüş.", "Hesap hatası: Farklar yanlış hesaplanmış."],
 "Sevr'den sonra halkın Ankara'dan gelen haberlere ilgisi artmıştır.", "(6000 − 3000) ÷ (3000 − 2000) = 3.", cevap="B",
 g=("cizgi", "Gazete satışı (1920, temsilî)", SATIS[0], [("Satış", SATIS[1], 1)], "adet"), beceri="hesaplama"))

# 5 K5 tablo · orta
S.append(q("bağlam + uzun şıklı", "orta", "K5",
 "Tabloda Sevr Antlaşması'na karşı farklı kesimlerin gösterdiği bazı tepkiler verilmiştir.\n\n<b>Tablodaki bilgilerden aşağıdakilerden hangisine ulaşılamaz?</b>",
 ["Sevr'e toplumun farklı kesimleri tepki göstermiştir.", "Tepkiler hem siyasi hem askerî alanda ortaya çıkmıştır.",
  "Basın, kamuoyu oluşturmada rol oynamıştır.", "Tepkiler sonucunda Lozan Antlaşması imzalanmıştır."],
 ["Tablodan çıkar: TBMM, halk, basın ve ordu tepki göstermiştir.", "Tablodan çıkar: TBMM kararı siyasi, cephelerdeki mücadele askerî bir tepkidir.", "Tablodan çıkar: Basın yazılarla halkı bilgilendirmiştir."],
 "Tabloda Lozan Antlaşması'yla ilgili bir bilgi yoktur; bu nedenle bu yargıya tablodan ulaşılamaz.", "Lozan tabloda yok.", cevap="D",
 g=("gk", "tablo_svg", ["Kesim", "Sevr'e tepkisi"],
    [["TBMM", "Tanımama ve vatan haini kararı"], ["Halk", "Protesto mitingleri"], ["Basın", "Antlaşmaya karşı yazılar"], ["Millî kuvvetler", "Cephelerde mücadele"]], [130, 258]),
 kok_tipi="olumsuz", beceri="tablo okuma"))

# 6 K6 eşleştirme · kolay
S.append(q("görselli", "kolay", "K6",
 "Şemada Sevr Antlaşması'nın bazı hükümleri ve bu hükümlerin ilgili olduğu alanlar karışık olarak verilmiştir.\n\n<b>Doğru eşleştirme aşağıdakilerden hangisidir?</b>",
 ["I-b, II-a, III-c", "I-a, II-b, III-c", "I-c, II-a, III-b", "I-b, II-c, III-a"],
 ["Karıştırılan alan: Kapitülasyonlar askerî değil ekonomiktir.", "Karıştırılan alan: Kapitülasyonlar egemenlikle ilgili olsa da en doğrudan ekonomiktir; ordu askerîdir.", "Karıştırılan alan: Ordunun sınırlanması askerîdir."],
 "Kapitülasyonların genişletilmesi ekonomik, ordunun sınırlandırılması askerî, Boğazların komisyona verilmesi ise siyasi (egemenlikle ilgili) bir hükümdür.", "I-b, II-a, III-c.", cevap="A",
 g=("gk", "eslestir", [("I", "Kapitülasyonların genişletilmesi"), ("II", "Ordunun sınırlandırılması"), ("III", "Boğazların komisyona verilmesi")],
    [("a", "Askerî"), ("b", "Ekonomik"), ("c", "Siyasi")], "Hüküm", "Alan"),
 kok_tipi="eşleştirme", beceri="sınıflama"))

# 7 K7 merdiven · orta
S.append(q("görselli", "orta", "K7",
 "Basamaklara bazı gelişmeler oluş sırasına göre yazılmış, bir basamak boş bırakılmıştır.\n\n<b>Boş basamağa aşağıdakilerden hangisi yazılmalıdır?</b>",
 ["Sevr Antlaşması imzalandı.", "Lozan Antlaşması imzalandı.", "Mudanya Ateşkesi imzalandı.", "Mondros Ateşkesi imzalandı."],
 ["Kronoloji: Lozan 1923'tedir.", "Kronoloji: Mudanya 1922'dedir.", "Kronoloji: Mondros 1918'dedir."],
 "Saltanat Şurası Temmuz 1920'de toplanmış, Sevr 10 Ağustos 1920'de imzalanmış, Gümrü Antlaşması Aralık 1920'de yapılmıştır.", "Ağustos 1920 → Sevr.", cevap="A",
 g=("ust", "V28", ["Ocak 1920 · Misakımillî", "Nisan 1920 · TBMM açıldı", "Temmuz 1920 · Saltanat Şurası", "?", "Aralık 1920 · Gümrü Antlaşması"], [], 28),
 kok_tipi="sıralama", beceri="kronoloji"))

# 8 K8 kavram6 · kolay
S.append(q("görselli", "kolay", "K8",
 "Kavram haritasının merkezine “Sevr'e karşı tepkiler” yazılmış, dallardan biri boş bırakılmıştır.\n\n<b>Boş dala aşağıdakilerden hangisi yazılabilir?</b>",
 ["Saltanat Şurası'nın onay vermesi", "Kapitülasyonların genişletilmesi", "Cephelerde mücadelenin sürdürülmesi", "Mebusan Meclisi'nin dağılması"],
 ["Ters taraf: Şuranın onayı bir tepki değil, kabuldür.", "Konu dışı: Bu Sevr'in bir hükmüdür.", "Kronoloji: Mebusan Meclisi Sevr'den önce dağılmıştır."],
 "Sevr'e karşı mitingler, basında yazılar, TBMM kararı ve gönüllü katılımın yanında cephelerde mücadele sürdürülmüştür.", "Cephelerde mücadele.", cevap="C",
 g=("ust", "V34", ["Protesto mitingleri", "TBMM'nin tanımama kararı", "Basında tepki yazıları", "Gönüllü katılımın artması", "?", "İmzalayanların vatan haini ilan edilmesi", "Sevr'e karşı tepkiler"], [], 26),
 beceri="sınıflama"))

# 9 K9 D/Y meclis balon · zor
S.append(q("görselli", "zor", "K9",
 "Görselde 1920'de TBMM'de Sevr Antlaşması'nın görüşüldüğü bir oturum canlandırılmıştır. Balonlarda iki milletvekilinin sözleri verilmiştir.\n\n"
 "I. Milletvekilleri Sevr'i reddetmektedir.\nII. Sözler TBMM'nin bağımsızlığı esas aldığını göstermektedir.\n"
 "III. Sözler Saltanat Şurası'nın kararını desteklemektedir.\nIV. Sağdaki söz TBMM'nin imzalayanlar hakkında aldığı kararla uyumludur.\n\n"
 "<b>Yargıların doğru (D) ya da yanlış (Y) olarak işaretlenmesi aşağıdakilerden hangisidir?</b>",
 ["D - D - D - D", "D - Y - Y - D", "D - D - Y - D", "Y - D - Y - D"],
 ["Okuma hatası: Sözler Saltanat Şurası'nın onayına karşıdır.", "Bilgi eksikliği: Sözler bağımsızlığı esas alır.", "Okuma hatası: Milletvekilleri Sevr'i reddetmektedir."],
 "Milletvekilleri Sevr'i reddetmekte (D) ve bağımsızlığı esas almaktadır (D). Saltanat Şurası Sevr'e onay verdiği için sözler bu kararı desteklemez (Y). Sağdaki söz, imzalayanları vatan haini sayan TBMM kararıyla uyumludur (D).", "D, D, Y, D.", cevap="C",
 g=("ust", "V04", ["Sevr'i kabul edersek bağımsızlığımız kalmaz.", "Bu antlaşmayı imzalayanlar millete ihanet etmiştir."], [], 30),
 beceri="değerlendirme"))

# 10 K10 hata · orta
S.append(q("bağlam", "orta", "K10",
 "Bir öğrenci Sevr Antlaşması hakkında şu paragrafı yazmıştır:\n\n(I) Sevr Antlaşması 10 Ağustos 1920'de imzalandı. (II) Antlaşmayı İstanbul hükûmeti adına gönderilen bir heyet imzaladı. (III) Antlaşma Osmanlı Mebusan Meclisi'nde onaylanmadı. (IV) TBMM antlaşmayı kabul ederek yürürlüğe koydu.\n\n"
 "<b>Numaralanmış cümlelerden hangisinde bilgi yanlışı yapılmıştır?</b>",
 ["I", "II", "III", "IV"],
 ["Doğru bilgi: Sevr 10 Ağustos 1920'de imzalanmıştır.", "Doğru bilgi: İstanbul hükûmetinin heyeti imzalamıştır.", "Doğru bilgi: Mebusan Meclisi kapalı olduğu için onay yoktur."],
 "TBMM Sevr'i kabul etmemiş, tanımamış ve imzalayanları vatan haini ilan etmiştir; bu nedenle IV numaralı cümle yanlıştır.", "IV yanlış.", cevap="D",
 kok_tipi="hata", beceri="hata bulma"))

# 11 Tip3k karar · zor
S.append(q("görselli", "zor", "Tip3k",
 "Görselde 1920 sonunda bir karargâh önündeki askerler canlandırılmıştır. TBMM, Sevr'in hükümlerinin uygulanmasını engellemek için bir yol belirlemek zorundadır.\n\n<b>Bu durumda TBMM'nin alması gereken en etkili karar aşağıdakilerden hangisidir?</b>",
 ["Cephelerde askerî başarı kazanarak antlaşmayı fiilen geçersiz kılmak", "Sevr'i imzalayıp hükümlerinin zamanla değişmesini beklemek",
  "Boğazları İtilaf devletlerine bırakarak barış istemek", "Bütün askerleri terhis ederek iyi niyet göstermek"],
 ["Amaca aykırı: Sevr'i imzalamak onu kabul etmek demektir.", "Amaca aykırı: Boğazları bırakmak Sevr'in hükmünü uygulamaktır.", "Amaca aykırı: Terhis savunmasız kalmaya yol açar."],
 "Sevr'i İtilaf devletleri dayatıyordu; antlaşmayı geçersiz kılmanın en etkili yolu cephelerde kazanılacak askerî zaferlerdi. Nitekim Doğu, Güney ve Batı cephelerindeki başarılar Sevr'i fiilen ortadan kaldırmıştır.", "Askerî başarı.", cevap="A",
 g=("ust", "V25", ["Karargâh, 1920 (temsilî)"], [], 40), kok_tipi="karar", beceri="karar verme"))

# 12 H1 kaynak · zor
S.append(q("bağlam + uzun şıklı", "zor", "H1",
 "Belgede Mustafa Kemal'in 1920'de Sevr Antlaşması hakkında söylediği temsilî bir söz verilmiştir.\n\n<b>Bu sözden aşağıdakilerden hangisine ulaşılabilir?</b>",
 ["Mustafa Kemal, Sevr'in bazı maddelerinin kabul edilebileceğini düşünmüştür.", "Mustafa Kemal, Sevr'in kaldırılması için İstanbul hükûmetine güvenmiştir.",
  "Mustafa Kemal, Sevr'e karşı direnişte milletin kararlılığına güvenmiştir.", "Mustafa Kemal, Sevr'i yalnızca bir sınır düzenlemesi olarak görmüştür."],
 ["Metinle çelişir: Söz antlaşmanın tümüyle reddini anlatır.", "Metinde dayanağı yok: Sözde İstanbul hükûmetinden söz edilmez.", "Metinle çelişir: Söz Sevr'i bağımsızlığı yok eden bir girişim olarak görür."],
 "Mustafa Kemal, Sevr'in bağımsızlığı yok etmeyi amaçladığını ve milletin buna asla razı olmayacağını vurgulayarak direnişte milletin kararlılığına güvendiğini göstermiştir.", "Millete güven.", cevap="C",
 g=("ust", "V32", ["“Sevr'i bize kabul ettirmek isteyenler Türk milletinin bağımsızlığını yok etmek istiyor. Millet buna asla razı olmayacaktır.” (temsilî)"], [], 30),
 kok_tipi="kaynak", beceri="kaynak yorumlama"))

# 13 K13 görüş · orta
S.append(q("görselli", "orta", "K13",
 "Görseldeki öğrenciler (soldan sağa Zeynep, Emre ve Defne) Sevr Antlaşması'nın hükümleri hakkında konuşmaktadır.\n\n<b>Hangi öğrencilerin söyledikleri doğrudur?</b>",
 ["Yalnız Emre", "Zeynep ve Emre", "Emre ve Defne", "Zeynep, Emre ve Defne"],
 ["Eksik değerlendirme: Defne'nin söylediği de doğrudur.", "Hatalı bilgi kabulü: Sevr ordunun güçlendirilmesini değil sınırlandırılmasını öngörmüştür.", "Hatalı bilgi kabulü: Zeynep'in söylediği yanlıştır."],
 "Sevr ordunun sınırlandırılmasını öngörmüştür (Zeynep yanlış). İstanbul, azınlık haklarına uyulmazsa Türklerden alınabilecekti (Emre doğru). Kapitülasyonların genişletilmesi ekonomik bağımsızlığı ortadan kaldırıyordu (Defne doğru).", "Emre ve Defne.", cevap="C",
 g=("ust", "V10", ["Sevr'e göre Türk ordusu güçlendirilecekti.", "Sevr'e göre İstanbul, azınlık haklarına uyulmazsa Türklerden alınabilecekti.", "Sevr, kapitülasyonları genişleterek ekonomik bağımsızlığı ortadan kaldırıyordu."], [], 28),
 kok_tipi="görüş", beceri="değerlendirme"))

O = [
 oy("Haritada Millî Mücadele'de önemli savaşların yapıldığı bazı yerler numaralarla gösterilmiştir (1 İnönü, 2 Sakarya, 3 Kars, 4 Antep).",
    [("Sevr'in Doğu Anadolu ile ilgili hükmünün ortadan kalkmasını sağlayan cephedeki yerin numarasını yazınız.", 5, "3 (Kars, Doğu Cephesi)."),
     ("Numaralı yerlerdeki mücadelelerin Sevr'i nasıl geçersiz kıldığını açıklayınız.", 10, "Doğu'da Ermeniler, Güney'de Fransızlar, Batı'da Yunanlar yenilerek Sevr'in bu bölgelerle ilgili hükümleri uygulanamaz hâle gelmiş; askerî zaferler antlaşmayı fiilen ortadan kaldırmıştır.")],
    g=("ust", "V20", [], ["1", "2", "3", "4"], 44)),
 oy("Görselde Sevr haberinin ulaştığı bir Anadolu köyünde köylüler canlandırılmıştır.",
    [("Sevr haberine karşı köy halkının gösterebileceği bir tepki yazınız.", 5, "Mitinge katılmak / Kuvâ-yı Millîye'ye ya da orduya gönüllü yazılmak / TBMM'ye destek telgrafı göndermek."),
     ("Sevr'in ağır hükümlerinin Anadolu halkını Millî Mücadele etrafında nasıl birleştirdiğini açıklayınız.", 10, "Sevr, halkın yurdunun paylaşılacağını ve bağımsızlığını kaybedeceğini açıkça göstermiş; halk kurtuluşun TBMM önderliğindeki mücadelede olduğunu anlayarak bu mücadeleye daha güçlü destek vermiştir.")],
    g=("ust", "V26", ["Bir Anadolu köyü, 1920 (temsilî)"], [], 40)),
 oy("Grafikte 1920'de Anadolu basınında Sevr'e karşı yayımlanan yazıların konularına göre dağılımı temsilî olarak verilmiştir.",
    [("Grafiğe göre en çok yazının hangi konuda yayımlandığını yazınız.", 5, "Toprak kaybı."),
     ("Toprak kaybının halk arasında en çok tepki çeken konu olmasının nedenini açıklayınız.", 10, "Sevr, Türk yurdunun büyük bölümünü yabancılara ve azınlıklara bırakarak halkın yaşadığı toprakları doğrudan tehdit etmiş; vatanın bölünmesi halkın varlık meselesi olarak görülmüştür.")],
    g=("pasta", "Sevr'e karşı yazıların konuları (temsilî)", YAZI)),
 oy("Misakımillî Ocak 1920'de, Sevr Antlaşması ise Ağustos 1920'de ortaya çıkmıştır.",
    [("Misakımillî ile Sevr arasındaki bir farkı yazınız.", 5, "Misakımillî kapitülasyonların kaldırılmasını isterken Sevr genişletmiştir / Misakımillî vatanın bölünmezliğini savunurken Sevr Anadolu'yu paylaştırmıştır."),
     ("Sevr'in Misakımillî'ye aykırı olmasının Millî Mücadele için ne anlama geldiğini açıklayınız.", 10, "Misakımillî Türk milletinin millî sınırlarını ve bağımsızlık şartlarını belirlemişti; Sevr bunların tamamını çiğnediği için TBMM ve millet antlaşmayı reddetmiş, Misakımillî'yi gerçekleştirmek için mücadeleyi sürdürmüştür.")]),
]
if __name__ == "__main__": set_kaydet("8", 3, S, O, tohum=3)
