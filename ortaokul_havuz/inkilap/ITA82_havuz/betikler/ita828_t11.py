from arac import *
from ita828_ortak import *
S = []
# 1 K2 köy yardım · kolay
S.append(q("görselli", "kolay", "K2",
 "Görselde 1920 sonbaharında bir Anadolu köyünde, Sevr Antlaşması'nın imzalanmasından sonra Millî Mücadele için yardım toplayan köylüler canlandırılmıştır.\n\n"
 "<b>Köylülerin bu davranışı aşağıdakilerden hangisini gösterir?</b>",
 ["Halkın Sevr'i kabul ettiğini", "Köylülerin İstanbul hükûmetine bağlı kaldığını",
  "Halkın TBMM'nin yürüttüğü mücadeleyi desteklediğini", "Köylerde vergilerin kaldırıldığını"],
 ["Ters yorum: Yardım toplamak Sevr'e karşı mücadeleyi destekler.", "Ters yorum: Yardımlar TBMM'nin mücadelesi için toplanmıştır.", "İlgisiz yorum: Görselde vergiyle ilgili bir durum yoktur."],
 "Sevr'den sonra halk para, erzak ve hayvan gibi yardımlarla TBMM'nin yürüttüğü Millî Mücadele'yi desteklemiştir.", "Yardım = destek.", cevap="C",
 g=("ust", "V26", ["Bir Anadolu köyü, 1920 (temsilî)"], [], 40), beceri="çıkarım"))

# 2 K1 öncüllü Mustafa Kemal · orta
S.append(q("öncüllü", "orta", "K1",
 "Mustafa Kemal'in Sevr Antlaşması karşısındaki tutumu hakkında şunlar söylenmiştir:\n\nI. Antlaşmanın milletin onayı olmadan imzalandığını vurgulamıştır.\nII. Sevr'e karşı mücadelenin cephelerde sürdürülmesini savunmuştur.\nIII. Sevr'in uygulanması için İtilaf devletleriyle görüşmeler başlatmıştır.\n\n"
 "<b>Bunlardan hangileri doğrudur?</b>",
 ["Yalnız I", "I ve II", "I ve III", "II ve III"],
 ["Eksik değerlendirme: II de doğrudur.", "Ters bilgi: Mustafa Kemal Sevr'in uygulanmasını değil, ortadan kaldırılmasını amaçlamıştır.", "Ters bilgi: III yanlıştır."],
 "Mustafa Kemal Sevr'i milletin onayı olmadan imzalanmış hükümsüz bir belge saymış (I) ve onu ortadan kaldırmanın yolunu cephelerdeki mücadelede görmüştür (II). Sevr'i uygulamak için görüşme başlatması söz konusu değildir (III yanlış).", "I ve II.", cevap="B",
 beceri="ayırt etme"))

# 3 K3 kart4 · kolay
S.append(q("görselli", "kolay", "K3",
 "Numaralı kartlara bazı hükümler yazılmıştır.\n\n<b>Hangi numaralı karttaki hüküm Sevr Antlaşması'nın hükümlerinden biri değildir?</b>",
 ["1", "2", "3", "4"],
 ["Sevr hükmü: Ordu 50.000 kişiyle sınırlanacaktı.", "Sevr hükmü: İzmir'de beş yıl sonra halkoylaması öngörülmüştü.", "Sevr hükmü: Kapitülasyonlar genişletilecekti."],
 "Kapitülasyonların kaldırılması Sevr'in değil, Lozan Antlaşması'nın sonucudur; Sevr kapitülasyonları genişletmiştir. Diğer kartlar Sevr hükümleridir.", "4 → Lozan.", cevap="D",
 g=("ust", "V11", ["Türk ordusu 50.000 kişiyle sınırlanacak.", "İzmir'de beş yıl sonra halkoylaması yapılacak.", "Kapitülasyonlar genişletilecek.", "Kapitülasyonlar tamamen kaldırılacak."], [], 28, kart_ek(4)),
 kok_tipi="olumsuz", beceri="sınıflama"))

# 4 K4 bar Doğu Cephesi · orta
S.append(q("grafikli", "orta", "K4",
 "Grafikte 1920 sonbaharında Doğu Cephesi'ndeki asker sayısı temsilî olarak verilmiştir.\n\n"
 "<b>Grafiğe göre Eylül'den Aralık'a asker sayısı yüzde kaç artmıştır?</b>",
 ["%50", "%75", "%100", "%150"],
 ["Hesap hatası: Artış yanlış hesaplanmış.", "Hesap hatası: Artış Aralık değerine bölünmüş.", "Hesap hatası: Aralık değeri artış sanılmış."],
 "Sevr'in Doğu'daki hükmüne karşı TBMM bu cepheyi güçlendirmiş ve Gümrü Antlaşması'yla Ermenileri Sevr'den doğan haklarından vazgeçirmiştir.", "(30 − 15) ÷ 15 = %100.", cevap="C",
 g=("bar", "Doğu Cephesi'ndeki asker sayısı (temsilî)", ["Eylül", "Ekim", "Kasım", "Aralık"], [15, 20, 25, 30], "bin kişi"), beceri="hesaplama"))

# 5 K5 tablo gazeteler · orta
S.append(q("bağlam + uzun şıklı", "orta", "K5",
 "Tabloda Millî Mücadele yıllarında yayımlanan bazı gazetelerin yayın yerleri ve genel tutumları verilmiştir.\n\n<b>Tablodaki bilgilere göre aşağıdakilerden hangisi söylenebilir?</b>",
 ["Anadolu'da yayımlanan gazeteler Sevr'e karşı ortak bir tutum sergilemiştir.", "İstanbul basınının tamamı Millî Mücadele'yi desteklemiştir.",
  "Tablodaki gazetelerin tamamı Ankara'da yayımlanmıştır.", "Hâkimiyet-i Milliye Sevr'i desteklemiştir."],
 ["Aşırı genelleme ve tabloyla çelişki: Tablodaki İstanbul gazetesi Millî Mücadele'ye karşıdır.", "Tablo okuma hatası: Gazeteler Ankara, Sivas, Kastamonu ve İstanbul'da yayımlanmıştır.", "Tablo okuma hatası: Hâkimiyet-i Milliye Sevr'i reddetmiştir."],
 "Ankara, Sivas ve Kastamonu'da yayımlanan gazetelerin hepsi Sevr'i reddetmiştir; Anadolu basını ortak bir tutum almıştır.", "Anadolu basını ortak tutum.", cevap="A",
 g=("gk", "tablo_svg", ["Gazete", "Yayın yeri", "Genel tutumu"],
    [["Hâkimiyet-i Milliye", "Ankara", "Sevr'i reddetti"], ["İrade-i Milliye", "Sivas", "Sevr'i reddetti"],
     ["Açıksöz", "Kastamonu", "Sevr'i reddetti"], ["Peyam-ı Sabah", "İstanbul", "Millî Mücadele'ye karşı yayın yaptı"]], [140, 96, 152]),
 beceri="tablo okuma"))

# 6 K6 eşleştirme ilke-örnek · kolay
S.append(q("görselli", "kolay", "K6",
 "Şemanın sol sütununda bazı ilkeler, sağ sütununda Sevr'e karşı gösterilen tepkilerden bu ilkelerle ilgili örnekler karışık olarak verilmiştir.\n\n<b>Doğru eşleştirme aşağıdakilerden hangisidir?</b>",
 ["I-a, II-b, III-c", "I-b, II-c, III-a", "I-c, II-a, III-b", "I-b, II-a, III-c"],
 ["Karıştırılan ilke: Mitingler millî birliği gösterir.", "Karıştırılan ilke: Kapitülasyonların reddi tam bağımsızlıkla ilgilidir.", "Karıştırılan ilke: TBMM'nin Sevr'i tanımaması millî egemenlikle ilgilidir."],
 "TBMM'nin milletin onayı olmayan antlaşmayı tanımaması millî egemenlik (I-b), kapitülasyonların reddedilmesi tam bağımsızlık (II-c), halkın mitinglerde birleşmesi millî birlik (III-a) ilkesiyle ilgilidir.", "I-b, II-c, III-a.", cevap="B",
 g=("gk", "eslestir", [("I", "Millî egemenlik"), ("II", "Tam bağımsızlık"), ("III", "Millî birlik")],
    [("a", "Halkın mitinglerde bir araya gelmesi"), ("b", "TBMM'nin milletin onayı olmayan Sevr'i tanımaması"), ("c", "Kapitülasyonları genişleten hükmün reddedilmesi")], "İlke", "Örnek"),
 kok_tipi="eşleştirme", beceri="ilişkilendirme"))

# 7 K7 zaman6 idx3 · orta
S.append(q("görselli", "orta", "K7",
 "Zaman şeridinde 1920 yılındaki bazı gelişmeler oluş sırasına göre verilmiş, kesik çizgili kutu boş bırakılmıştır.\n\n<b>Boş kutuya aşağıdakilerden hangisi yazılmalıdır?</b>",
 ["Saltanat Şurası Sevr'in imzalanmasına onay verdi.", "Lozan Antlaşması imzalandı.", "Mudanya Ateşkesi imzalandı.", "Misakımillî kabul edildi."],
 ["Kronoloji: Lozan 1923'tedir.", "Kronoloji: Mudanya 1922'dedir.", "Kronoloji: Misakımillî Ocak 1920'de, İstanbul'un işgalinden önce kabul edilmiştir."],
 "TBMM 23 Nisan 1920'de açılmış, Saltanat Şurası Temmuz 1920'de toplanarak imzaya onay vermiş, Sevr 10 Ağustos 1920'de imzalanmıştır.", "Nisan ile Ağustos arası → Saltanat Şurası.", cevap="A",
 g=("ust", "V29", ["Mart 1920 · İstanbul işgal edildi", "11 Nisan 1920 · Mebusan Meclisi dağıtıldı", "23 Nisan 1920 · TBMM açıldı", "?", "10 Ağustos 1920 · Sevr imzalandı", "Aralık 1920 · Gümrü Antlaşması"], [], 26),
 kok_tipi="sıralama", beceri="kronoloji"))

# 8 K8 iraksak · kolay
S.append(q("görselli", "kolay", "K8",
 "Şemada TBMM'nin Sevr Antlaşması'nı tanımamasının bazı sonuçları verilmiş, bir kutu soru işaretiyle boş bırakılmıştır.\n\n<b>Soru işaretli kutuya aşağıdakilerden hangisi yazılabilir?</b>",
 ["Sevr yürürlüğe girdi.", "Saltanat Şurası toplandı.", "Kapitülasyonlar genişletildi.", "TBMM'nin milletin tek temsilcisi olduğu vurgulandı."],
 ["Ters bilgi: Sevr hiç yürürlüğe girmemiştir.", "Kronoloji: Saltanat Şurası Sevr'den önce toplanmıştır.", "Ters bilgi: TBMM kapitülasyonları tanımamıştır."],
 "TBMM Sevr'i tanımayarak milletin iradesini yalnızca kendisinin temsil ettiğini ortaya koymuştur.", "Tek temsilci.", cevap="D",
 g=("ust", "V08", ["TBMM Sevr'i tanımadı", "İstanbul ile Ankara arasındaki ayrılık derinleşti", "Millî Mücadele kararlılıkla sürdürüldü", "İmzalayanlar vatan haini ilan edildi", "?"], [], 26),
 kok_tipi="boşluk", beceri="neden-sonuç"))

# 9 K9 D/Y gazete · zor
S.append(q("görselli", "zor", "K9",
 "Görselde 1920'de Anadolu'da yayımlanan gazeteler canlandırılmıştır. Bu gazetelerden birinde şöyle yazmaktadır: “Sevr'i kabul etmek, milletin kendi idam fermanını imzalaması demektir. Bu kâğıt parçasını ancak süngülerimiz yırtacaktır.” (temsilî)\n\n"
 "I. Yazar Sevr'i reddetmektedir.\nII. Yazar, Sevr'in diplomatik görüşmelerle değiştirilmesini önermektedir.\n"
 "III. Yazar, kurtuluşun askerî mücadeleyle sağlanacağına inanmaktadır.\nIV. Yazı, İstanbul hükûmetinin Sevr hakkındaki görüşünü yansıtmaktadır.\n\n"
 "<b>Yargıların doğru (D) ya da yanlış (Y) olarak işaretlenmesi aşağıdakilerden hangisidir?</b>",
 ["D - D - D - Y", "D - Y - D - D", "D - Y - Y - Y", "D - Y - D - Y"],
 ["Okuma hatası: Yazar diplomatik yol değil, askerî mücadele önerir.", "Bilgi hatası: İstanbul hükûmeti Sevr'i kabul etmiştir; yazı onun görüşünü yansıtmaz.", "Okuma hatası: “Süngülerimiz yırtacaktır” ifadesi askerî mücadeleyi anlatır."],
 "Yazar Sevr'i reddeder (I D). Diplomatik yol önermez (II Y). “Süngülerimiz yırtacaktır” sözüyle kurtuluşu askerî mücadelede görür (III D). Sevr'i kabul eden İstanbul hükûmetinin görüşünü değil, Anadolu'daki millî tutumu yansıtır (IV Y).", "D, Y, D, Y.", cevap="D",
 g=("ust", "V23", ["Anadolu gazeteleri, 1920 (temsilî)"], [], 40), beceri="değerlendirme"))

# 10 Tip3c varsayım · zor
S.append(q("bağlam + uzun şıklı", "zor", "Tip3c",
 "1920'de TBMM'de bir milletvekili şöyle demiştir: “Sevr'i tanımadığımızı ilan etmemiz yetmez. Bu antlaşmayı ancak cephelerde kazanacağımız zaferler ortadan kaldırabilir.”\n\n"
 "<b>Milletvekilinin bu düşüncesinin dayandığı varsayım aşağıdakilerden hangisidir?</b>",
 ["Bir antlaşmanın fiilen geçersiz kalması, ona karşı güçlü bir direniş ortaya konmasına bağlıdır.",
  "Antlaşmalar yalnızca imzalandıkları yerde geçerlidir.",
  "TBMM'nin aldığı kararlar İtilaf devletlerince hemen kabul edilir.",
  "Askerî başarılar uluslararası ilişkileri etkilemez."],
 ["Düşünceyle ilgisiz: Milletvekili imza yerinden söz etmez.", "Düşünceyle çelişir: Milletvekili tanımama kararının tek başına yetmediğini söyler.", "Düşünceyle çelişir: Milletvekili zaferlerin antlaşmayı kaldıracağını düşünür."],
 "Milletvekili, tanımama kararının yetmeyeceğini, Sevr'in ancak askerî zaferlerle kaldırılabileceğini söyler; bu, bir antlaşmanın geçersiz kalmasının güçlü bir fiilî direnişe bağlı olduğu varsayımına dayanır.", "Fiilî direniş.", cevap="A",
 kok_tipi="varsayım", beceri="varsayım bulma"))

# 11 K13 görüş · orta
S.append(q("bağlam", "orta", "K13",
 "Öğrenciler Sevr Antlaşması'na gösterilen tepkiler hakkında şunları söylemiştir:\n\n"
 "Zeynep: “Sevr'e karşı tepki yalnızca TBMM'den gelmiştir.”\nEmre: “Halk mitingler ve bağışlarla Sevr'e tepki göstermiştir.”\nDefne: “Sevr'e tepki, cephelerde silahlı mücadeleyle de gösterilmiştir.”\n\n"
 "<b>Hangi öğrencilerin söyledikleri doğrudur?</b>",
 ["Yalnız Emre", "Emre ve Defne", "Zeynep ve Emre", "Zeynep, Emre ve Defne"],
 ["Eksik değerlendirme: Defne'nin söylediği de doğrudur.", "Aşırı genelleme: Tepki yalnızca TBMM'den gelmemiş, halk da tepki göstermiştir.", "Aşırı genelleme: Zeynep'in “yalnızca” ifadesi yanlıştır."],
 "Sevr'e TBMM'nin yanı sıra halk mitingler, bağışlar ve gazete yazılarıyla tepki göstermiş (Emre), tepki cephelerde silahlı mücadeleyle de sürmüştür (Defne). Zeynep'in “yalnızca TBMM” ifadesi yanlıştır.", "Emre ve Defne.", cevap="B",
 kok_tipi="görüş", beceri="değerlendirme"))

# 12 H1 Topçu Rıza Paşa · zor
S.append(q("bağlam + uzun şıklı", "zor", "H1",
 "Temmuz 1920'de toplanan Saltanat Şurası'nda Topçu Rıza Paşa'nın şöyle dediği aktarılır: “Bu antlaşmayı imzalamak, devletin varlığına son vermek demektir. Ben buna onay veremem.” (sadeleştirilmiş, temsilî)\n\n"
 "<b>Bu sözden aşağıdakilerden hangisine ulaşılabilir?</b>",
 ["Saltanat Şurası'nın bütün üyeleri Sevr'e karşı çıkmıştır.", "Topçu Rıza Paşa TBMM üyesi olarak konuşmuştur.",
  "Saltanat Şurası'nda Sevr'e karşı çıkan görüşler de dile getirilmiştir.", "Söz, Sevr imzalandıktan sonra söylenmiştir."],
 ["Aşırı genelleme: Söz yalnızca bir üyenin görüşünü yansıtır.", "Kaynakla çelişir: Söz Saltanat Şurası'nda söylenmiştir.", "Kaynakla çelişir: Şura imzadan önce, Temmuz 1920'de toplanmıştır."],
 "Topçu Rıza Paşa şurada imzaya karşı çıkmıştır; bu, şurada Sevr'e karşı görüşlerin de dile getirildiğini gösterir. Ancak diğer üyeler onay vermiştir.", "Karşı görüş de var.", cevap="C",
 kok_tipi="kaynak", beceri="kaynak yorumlama"))

O = [
 oy("Şemada Sevr Antlaşması'na karşı gösterilen iki tepki karşılaştırılmış, ortak alan boş bırakılmıştır.",
    [("Ortak alana yazılabilecek bir özellik yazınız.", 5, "İkisi de halkın Sevr'e tepkisini dile getirmiştir / İkisi de kamuoyu oluşturmuştur."),
     ("Sevr'e karşı kamuoyu oluşturulmasının Millî Mücadele için önemini açıklayınız.", 10, "Kamuoyu halkı ortak tehlikeye karşı bilinçlendirmiş, TBMM etrafında birleştirmiş, Millî Mücadele'ye katılımı ve desteği artırmış, Türk milletinin Sevr'i kabul etmediğini dünyaya duyurmuştur.")],
    g=("gk", "venn", "Mitingler", "Gazete yazıları", ["Meydanlarda yapıldı", "Halk katıldı"], ["?"], ["Basında yayımlandı", "Yazarlar kaleme aldı"])),
 oy("Grafikte Sevr'in imzalanmasından sonraki aylarda İstanbul'dan Anadolu'ya geçerek TBMM'ye katılan subay sayısı temsilî olarak verilmiştir.",
    [("Grafiğe göre katılımın en çok arttığı iki ardışık ayı yazınız.", 5, "Ekim-Kasım (200 artış)."),
     ("Sevr'den sonra subayların Anadolu'ya geçişinin artmasının nedenini açıklayınız.", 10, "Sevr, İstanbul hükûmetinin bağımsızlığı koruyamayacağını göstermiş; Türk ordusunu küçültecek hükümleri subayları da tepkiye yöneltmiştir. Subaylar kurtuluşun TBMM'nin yürüttüğü mücadeleyle sağlanacağını düşünerek Anadolu'ya geçmiştir.")],
    g=("bar", "TBMM'ye katılan subay sayısı (temsilî)", ["Ağustos", "Eylül", "Ekim", "Kasım"], [300, 450, 600, 800], "subay")),
 oy("Tabloda Sevr Antlaşması'nın bazı hükümleri ve bu hükümleri geçersiz kılan gelişmeler verilmiş, bir hücre boş bırakılmıştır.",
    [("Boş hücreye yazılması gereken gelişmeyi yazınız.", 5, "Doğu harekâtı ve Gümrü Antlaşması (1920)."),
     ("Tablodaki bilgileri kullanarak Sevr'in neden “ölü doğmuş” bir antlaşma olarak nitelendirildiğini açıklayınız.", 10, "Sevr imzalandıktan sonra hükümleri Doğu'da Gümrü, Güney'de Ankara Antlaşması, Batı'da Büyük Taarruz ile birer birer geçersiz kalmış; hiçbir zaman uygulanamadan Lozan'la kesin olarak ortadan kalkmıştır. Bu nedenle “ölü doğmuş” sayılır.")],
    g=("gk", "tablo_svg", ["Sevr hükmü", "Geçersiz kılan gelişme"],
       [["Doğu'da Ermeni devleti kurulacak", "?"], ["Adana ve çevresi Fransa'nın nüfuz bölgesi olacak", "Ankara Antlaşması (1921)"],
        ["İzmir ve çevresi Yunan yönetimine bırakılacak", "Büyük Taarruz ve İzmir'in kurtuluşu (1922)"]], [200, 188])),
]
if __name__ == "__main__": set_kaydet("8", 11, S, O, tohum=11)
