from arac import *
from ita828_ortak import *
S = []
# 1 K2 renkli harita · kolay
S.append(q("görselli", "kolay", "K2",
 "Haritada Sevr Antlaşması'na göre Anadolu ve Trakya'nın paylaşımı renklerle temsilî olarak gösterilmiştir. Mavi renkli bölgeler İzmir ve çevresi ile Doğu Trakya'dır.\n\n<b>Mavi renkle gösterilen bölgeler Sevr Antlaşması'na göre hangi devlete bırakılmıştır?</b>",
 ["İtalya", "Yunanistan", "Fransa", "İngiltere"],
 ["Karıştırılan devlet: İtalya'ya Antalya ve Konya'nın güneyi bırakılmıştır.", "Karıştırılan devlet: Fransa'ya Adana ve Güneydoğu'nun bir kısmı bırakılmıştır.", "Karıştırılan devlet: İngiltere'ye Anadolu'da doğrudan bir bölge bırakılmamıştır."],
 "Sevr Antlaşması'na göre İzmir ve çevresi ile Doğu Trakya Yunanistan'a bırakılmıştır.", "Mavi → Yunanistan.", cevap="B",
 g=("ust", "V01", ["Sevr Antlaşması'na göre paylaşım (temsilî)"], [], 40), beceri="harita okuma"))

# 2 K1 öncüllü · orta
S.append(q("öncüllü", "orta", "K1",
 "Sevr Antlaşması'nın hükümleriyle ilgili şunlar söylenmiştir:\n\nI. Boğazlar uluslararası bir komisyonun yönetimine bırakılacaktı.\nII. Kapitülasyonlar tamamen kaldırılacaktı.\nIII. Türk ordusunun asker sayısı sınırlandırılacaktı.\n\n"
 "<b>Bunlardan hangileri doğrudur?</b>",
 ["Yalnız I", "I ve II", "I ve III", "II ve III"],
 ["Eksik değerlendirme: III de doğrudur.", "Ters bilgi: Sevr'e göre kapitülasyonlar kaldırılmamış, genişletilmiştir.", "Ters bilgi: II yanlıştır; I eksik bırakılmıştır."],
 "Sevr'e göre Boğazlar uluslararası bir komisyona bırakılmış, ordu sınırlandırılmış, kapitülasyonlar ise kaldırılmak bir yana genişletilerek sürdürülmüştür.", "I ve III.", cevap="C",
 beceri="ayırt etme"))

# 3 K3 iki panel · kolay
S.append(q("görselli", "kolay", "K3",
 "Görselde 1920'de İstanbul'daki hükûmet ile Ankara'daki TBMM temsil edilmiştir. İki yönetim Sevr Antlaşması karşısında farklı tutumlar almıştır.\n\n<b>Aşağıdakilerden hangisi bu iki yönetimin Sevr karşısındaki tutumu için söylenemez?</b>",
 ["İstanbul hükûmetinin temsilcileri Sevr'i imzalamıştır.", "TBMM Sevr'i tanımamıştır.",
  "TBMM Sevr'i imzalayanları vatan haini saymıştır.", "İki yönetim de Sevr'i reddetmiştir."],
 ["Söylenebilir: Sevr'i İstanbul hükûmetinin temsilcileri imzalamıştır.", "Söylenebilir: TBMM Sevr'i tanımamıştır.", "Söylenebilir: TBMM imzalayanları vatan haini ilan etmiştir."],
 "İstanbul hükûmeti Sevr'i imzalatmış, TBMM ise reddetmiştir; bu nedenle iki yönetimin de reddettiği söylenemez.", "Tutumlar farklı.", cevap="D",
 g=("ust", "V05", ["İstanbul hükûmeti", "TBMM (Ankara)"], [], 30), kok_tipi="olumsuz", beceri="karşılaştırma"))

# 4 K4 bar · orta
S.append(q("grafikli", "orta", "K4",
 "Grafikte Sevr Antlaşması'na göre Türklerin bulundurabileceği silahlı kuvvetler gösterilmiştir.\n\n<b>Grafiğe göre jandarma, izin verilen toplam silahlı kuvvetin yüzde kaçıdır?</b>",
 ["30", "50", "70", "85"],
 ["Hesap hatası: Özel birliklerin payı hesaplanmış.", "Hesap hatası: İki değer eşit sayılmış.", "Hesap hatası: Toplam yanlış alınmış."],
 "Sevr, Türklerin ancak iç güvenliği sağlayacak kadar küçük bir silahlı güce sahip olmasını öngörmüştür; bu durum Türk milletini savunmasız bırakmayı amaçlamıştır.", "35000 ÷ 50000 × 100 = 70.", cevap="C",
 g=("bar", "Sevr'e göre silahlı kuvvetler", ORDU[0], ORDU[1], "asker"), beceri="hesaplama"))

# 5 K5 tablo · orta
S.append(q("bağlam + uzun şıklı", "orta", "K5",
 "Tabloda Sevr Antlaşması'nın bazı bölgelerle ilgili hükümleri verilmiştir.\n\n<b>Tablodaki bilgilere göre aşağıdakilerden hangisi söylenebilir?</b>",
 ["Sevr, Türk yurdunun farklı bölgelerini yabancı yönetimlere bırakmıştır.", "Sevr, Türklere Boğazlar üzerinde tam egemenlik tanımıştır.",
  "Tablodaki bölgelerin hepsi aynı devlete bırakılmıştır.", "Sevr yalnızca Doğu Anadolu'yu ilgilendirmektedir."],
 ["Tablo okuma hatası: Boğazlar uluslararası komisyona bırakılmıştır.", "Tablo okuma hatası: Bölgeler farklı yönetimlere bırakılmıştır.", "Tablo okuma hatası: Tabloda Batı Anadolu ve Trakya da vardır."],
 "Tabloda İzmir, Doğu Trakya, Boğazlar ve Doğu Anadolu'nun farklı yabancı yönetimlere bırakıldığı görülmektedir.", "Parçalanma.", cevap="A",
 g=("gk", "tablo_svg", ["Bölge", "Sevr'e göre durumu"],
    [["İzmir ve çevresi", "Yunan yönetimine (5 yıl sonra halkoylaması)"], ["Doğu Trakya", "Yunanistan'a"],
     ["Boğazlar", "Uluslararası komisyona"], ["Doğu Anadolu", "Ermeni devletine"]], [130, 258]),
 beceri="tablo okuma"))

# 6 K6 eşleştir 4+4 · kolay
S.append(q("görselli", "kolay", "K6",
 "Şemanın sol sütununda bazı bölgeler, sağ sütununda Sevr Antlaşması'na göre bu bölgelerin bırakıldığı taraflar karışık olarak verilmiştir.\n\n<b>Doğru eşleştirme aşağıdakilerden hangisidir?</b>",
 ["1-c, 2-a, 3-d, 4-b", "1-d, 2-c, 3-a, 4-b", "1-c, 2-d, 3-b, 4-a", "1-c, 2-d, 3-a, 4-b"],
 ["Karıştırılan taraf: Antalya İtalya'ya, Adana Fransa'ya bırakılmıştır.", "Karıştırılan taraf: İzmir Yunanistan'a, Antalya İtalya'ya bırakılmıştır.", "Karıştırılan taraf: Adana Fransa'ya, Doğu Anadolu Ermenilere bırakılmıştır."],
 "Sevr'e göre İzmir ve çevresi Yunanistan'a, Antalya ve çevresi İtalya'ya, Adana ve çevresi Fransa'ya, Doğu Anadolu Ermenilere bırakılmıştır.", "1-c, 2-d, 3-a, 4-b.", cevap="D",
 g=("ust", "V13", ["İzmir ve çevresi", "Antalya ve çevresi", "Adana ve çevresi", "Doğu Anadolu",
                   "Fransa", "Ermeniler", "Yunanistan", "İtalya"], [], 30, eslestir_ek(4)),
 kok_tipi="eşleştirme", beceri="harita bilgisi"))

# 7 K7 zaman6 son kutu · orta
S.append(q("görselli", "orta", "K7",
 "Zaman şeridinde 1920 yılındaki bazı gelişmeler oluş sırasına göre verilmiş, kesik çizgili kutu boş bırakılmıştır.\n\n<b>Boş kutuya aşağıdakilerden hangisi yazılmalıdır?</b>",
 ["TBMM Sevr'i imzalayanları vatan haini ilan etti.", "Amasya Genelgesi yayımlandı.", "Erzurum Kongresi toplandı.", "Sivas Kongresi toplandı."],
 ["Kronoloji: Amasya Genelgesi Haziran 1919'dadır.", "Kronoloji: Erzurum Kongresi 1919'dadır.", "Kronoloji: Sivas Kongresi 1919'dadır."],
 "Sevr 10 Ağustos 1920'de imzalanmış, TBMM de Ağustos 1920'de antlaşmayı imzalayanları ve onaylayanları vatan haini ilan etmiştir.", "Sevr'den sonra → TBMM kararı.", cevap="A",
 g=("ust", "V16", ["Ocak 1920 · Misakımillî", "Mart 1920 · İstanbul işgal edildi", "23 Nisan 1920 · TBMM açıldı", "Temmuz 1920 · Saltanat Şurası toplandı", "10 Ağustos 1920 · Sevr imzalandı", "?"], [], 26),
 kok_tipi="sıralama", beceri="kronoloji"))

# 8 K8 kavram5 · kolay
S.append(q("görselli", "kolay", "K8",
 "Kavram haritasının merkezine “Sevr Antlaşması'nın hükümleri” yazılmış, dallardan biri boş bırakılmıştır.\n\n<b>Boş dala aşağıdakilerden hangisi yazılabilir?</b>",
 ["Saltanat kaldırılacak", "İzmir ve çevresi Yunan yönetimine bırakılacak", "TBMM tanınacak", "Kapitülasyonlar kaldırılacak"],
 ["İlgisiz: Saltanatı 1922'de TBMM kaldırmıştır.", "Ters bilgi: Sevr TBMM'yi tanımamıştır.", "Ters bilgi: Sevr kapitülasyonları genişletmiştir."],
 "Sevr'e göre İzmir ve çevresi Yunan yönetimine bırakılmış, beş yıl sonra halkoylaması yapılması öngörülmüştür.", "İzmir → Yunan.", cevap="B",
 g=("ust", "V15", ["Boğazlar uluslararası komisyona", "Kapitülasyonlar genişletilecek", "Ordu sınırlandırılacak", "Doğu'da Ermeni devleti", "?", "Sevr Antlaşması'nın hükümleri"], [], 28),
 beceri="sınıflama"))

# 9 K9 D/Y belge · zor
S.append(q("görselli", "zor", "K9",
 "Belgede TBMM'nin Sevr Antlaşması'yla ilgili aldığı bir karar verilmiştir.\n\n"
 "I. TBMM Sevr Antlaşması'nı tanımamıştır.\nII. Karar, TBMM'nin kendisini milletin tek meşru temsilcisi olarak gördüğünü gösterir.\n"
 "III. Karar, Sevr'i imzalayan İtilaf devletlerinin temsilcilerini kapsamaktadır.\nIV. Karar, meclise ve millete karşı çıkanları vatan haini sayan anlayışla uyumludur.\n\n"
 "<b>Yargıların doğru (D) ya da yanlış (Y) olarak işaretlenmesi aşağıdakilerden hangisidir?</b>",
 ["D - D - D - D", "D - D - Y - D", "D - Y - Y - D", "Y - D - Y - D"],
 ["Okuma hatası: Karar yalnızca Osmanlı temsilcilerini ve Saltanat Şurası üyelerini kapsar.", "Bilgi eksikliği: Karar TBMM'nin kendini milletin temsilcisi gördüğünü gösterir.", "Okuma hatası: TBMM Sevr'i tanımamıştır."],
 "TBMM Sevr'i tanımamış (D), milletin temsilcisi sıfatıyla imzalayanları vatan haini saymıştır (D). Karar İtilaf temsilcilerini değil, Osmanlı adına imzalayanları ve Saltanat Şurası'nda onay verenleri kapsar (Y). Bu anlayış Hıyanet-i Vataniye Kanunu'yla uyumludur (D).", "D, D, Y, D.", cevap="B",
 g=("ust", "V06", KARAR, [], 30), beceri="değerlendirme"))

# 10 K12 ağaç · zor
S.append(q("görselli", "zor", "K12",
 "Yukarıdaki ağaçta en üstteki kutudan başlanarak her kutudaki yargı doğru ise “D”, yanlış ise “Y” yolundan ilerlenecektir.\n\n<b>Bütün yargıları doğru değerlendiren öğrenci hangi çıkışa ulaşır?</b>",
 ["1", "2", "3", "4"],
 ["Kavram yanılgısı: Sevr, Mebusan Meclisi'nde onaylanmamıştır.", "Kavram yanılgısı: Sevr, Mebusan Meclisi'nde onaylanmamıştır.", "Kavram yanılgısı: TBMM Sevr'i geçersiz saymıştır."],
 "Sevr'i İstanbul hükûmetinin temsilcileri imzalamıştır (D). Osmanlı Mebusan Meclisi kapalı olduğu için antlaşma mecliste onaylanmamıştır (Y). TBMM Sevr'i geçersiz saymıştır (D).", "D → Y → D = 3.", cevap="C",
 g=("ust", "V12", ["Sevr'i İstanbul hükûmetinin temsilcileri imzaladı.", "Sevr, Osmanlı Mebusan Meclisi'nde onaylandı.", "Sevr'i TBMM'nin temsilcileri imzaladı.",
                   "Sevr'e göre Boğazlar Türklere bırakıldı.", "TBMM Sevr'i geçersiz saydı.",
                   "Sevr'e göre kapitülasyonlar kaldırıldı.", "Sevr ağır hükümler içermiyordu."], [], 28, agac_ek()),
 beceri="değerlendirme"))

# 11 H1 söz · zor
S.append(q("bağlam + uzun şıklı", "zor", "H1",
 "Belgede Mustafa Kemal'in Sevr Antlaşması hakkındaki bir sözü verilmiştir.\n\n<b>Bu sözden aşağıdakilerden hangisine ulaşılabilir?</b>",
 ["Mustafa Kemal, Sevr'i Türk milletinin varlığını ortadan kaldırmaya yönelik bir belge olarak görmüştür.", "Mustafa Kemal, Sevr'in bazı maddelerinin düzeltilerek kabul edilmesini istemiştir.",
  "Mustafa Kemal, Sevr'i yalnızca ekonomik açıdan değerlendirmiştir.", "Mustafa Kemal, Sevr'in Türk milleti için yeni bir başlangıç olduğunu düşünmüştür."],
 ["Metinle çelişir: “İdam fermanı” ifadesi düzeltilerek kabulü değil, tamamen reddi gösterir.", "Metinde dayanağı yok: Sözde ekonomik bir değerlendirme yoktur.", "Metinle çelişir: Söz Sevr'i bir ölüm kararı olarak görmektedir."],
 "Mustafa Kemal, Sevr'i “idam fermanı” olarak nitelendirerek bu antlaşmanın Türk milletinin varlığını yok etmeyi amaçladığını vurgulamıştır.", "İdam fermanı → yok etme.", cevap="A",
 g=("ust", "V32", [FERMAN], [], 30), kok_tipi="kaynak", beceri="kaynak yorumlama"))

# 12 K13 görüş · orta
S.append(q("görselli", "orta", "K13",
 "Görseldeki öğrenciler (soldan sağa Zeynep, Emre ve Defne) Sevr Antlaşması hakkında konuşmaktadır.\n\n<b>Hangi öğrencilerin söyledikleri doğrudur?</b>",
 ["Yalnız Zeynep", "Zeynep ve Emre", "Emre ve Defne", "Zeynep ve Defne"],
 ["Eksik değerlendirme: Defne'nin söylediği de doğrudur.", "Hatalı bilgi kabulü: Sevr, Misakımillî'ye aykırıdır.", "Hatalı bilgi kabulü: Emre'nin söylediği yanlıştır."],
 "Sevr hiçbir zaman uygulanamamıştır (Zeynep doğru). Sevr, Misakımillî'nin bütünlük ve bağımsızlık ilkelerine aykırıdır (Emre yanlış). Sevr'in ağır hükümleri halkın Millî Mücadele'ye desteğini artırmıştır (Defne doğru).", "Zeynep ve Defne.", cevap="D",
 g=("ust", "V10", ["Sevr, imzalandığı hâliyle hiçbir zaman uygulanamadı.", "Sevr, Misakımillî kararlarıyla uyumludur.", "Sevr'in ağır hükümleri halkın Millî Mücadele'ye desteğini artırdı."], [], 30),
 kok_tipi="görüş", beceri="değerlendirme"))

# 13 Tip3c varsayım · orta
S.append(q("görselli", "orta", "Tip3c",
 "Görselde 1920'de TBMM binası önünde Sevr Antlaşması'nı konuşan iki milletvekili canlandırılmıştır. Milletvekillerinden biri şöyle demiştir: “Bu antlaşmayı kabul etmek, milletin bağımsızlığından vazgeçmek demektir.” (temsilî)\n\n<b>Bu söz aşağıdaki varsayımlardan hangisine dayanmaktadır?</b>",
 ["Antlaşmalar her durumda kabul edilmelidir.", "Bağımsızlık, milletin vazgeçilemeyecek bir hakkıdır.",
  "İtilaf devletleri Türk milletinin bağımsızlığını desteklemektedir.", "Sevr'in hükümleri hafiftir."],
 ["Ters yorum: Söz antlaşmanın reddedilmesi gerektiğini savunur.", "Ters yorum: Söz İtilaf devletlerinin bağımsızlığı tehdit ettiğini ima eder.", "Ters yorum: Söz Sevr'i bağımsızlığı yok eden ağır bir antlaşma olarak görür."],
 "Sevr'i kabul etmeyi bağımsızlıktan vazgeçmekle eş tutmak, bağımsızlığın vazgeçilemez bir hak olduğu varsayımına dayanır.", "Bağımsızlık vazgeçilemez.", cevap="B",
 g=("ust", "V22", ["TBMM, Ağustos 1920 (temsilî)"], [], 40), kok_tipi="varsayım", beceri="çıkarım"))

O = [
 oy("Haritada Sevr Antlaşması'na göre paylaştırılan bölgeler numaralarla gösterilmiştir " + SEVR7 + ".",
    [("7 numaralı bölgede kurulması öngörülen devleti yazınız.", 5, "Ermeni devleti."),
     ("Sevr'in Doğu Anadolu ile ilgili hükmünün Doğu Cephesi'ndeki gelişmelerle nasıl ortadan kalktığını açıklayınız.", 10, "Kâzım Karabekir komutasındaki ordu Ermenileri yenmiş, 3 Aralık 1920'de imzalanan Gümrü Antlaşması ile Ermeniler Sevr'den doğan haklarından vazgeçmiştir. Böylece Sevr'in Doğu Anadolu hükmü geçersiz kalmıştır.")],
    g=("ust", "V02", [], [str(i) for i in range(1, 8)], 40)),
 oy("Grafikte Sevr Antlaşması'nın imzalanmasından sonraki aylarda Anadolu'da yapılan protesto mitinglerinin sayısı temsilî olarak verilmiştir.",
    [("Grafiğe göre en çok mitingin yapıldığı ayı yazınız.", 5, "Kasım."),
     ("Sevr'e karşı düzenlenen mitinglerin Millî Mücadele'ye etkisini açıklayınız.", 10, "Mitingler halkın Sevr'i kabul etmediğini göstermiş, millî birlik ve direniş ruhunu güçlendirmiş, TBMM'ye ve Millî Mücadele'ye desteği artırmıştır.")],
    g=("cizgi", "Protesto mitingi sayısı (1920, temsilî)", MITING[0], [("Miting", MITING[1], 0)], "miting")),
 oy("Terazinin sol kefesine “Tam bağımsızlık”, sağ kefesine “Sevr ile gelecek barış” yazılmıştır. Terazinin ağır basan kefesi Türk milletinin tercihini göstermektedir.",
    [("TBMM'nin Sevr karşısında aldığı kararı yazınız.", 5, "Sevr'i tanımamış, imzalayanları ve onaylayanları vatan haini ilan etmiştir."),
     ("Teraziyle anlatılmak istenen tercihi Türk milletinin Sevr'e tepkisi üzerinden açıklayınız.", 10, "Türk milleti, bağımsızlığını kaybettiren bir barışı kabul etmemiş; tam bağımsızlığı her şeyin üstünde tutarak Sevr'e karşı Millî Mücadele'yi sürdürmeyi seçmiştir.")],
    g=("ust", "V17", ["Tam bağımsızlık", "Sevr ile gelecek barış"], [], 28)),
]
if __name__ == "__main__": set_kaydet("8", 1, S, O, tohum=1)
