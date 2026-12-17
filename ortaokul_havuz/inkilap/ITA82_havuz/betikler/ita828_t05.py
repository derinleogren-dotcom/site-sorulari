from arac import *
from ita828_ortak import *
S = []
# 1 K2 meclis bant · kolay
S.append(q("görselli", "kolay", "K2",
 "Görselde Ağustos 1920'de TBMM binası önünde, Sevr Antlaşması'nın imzalandığı haberini konuşan iki kişi canlandırılmıştır.\n\n<b>TBMM'nin bu habere karşı aldığı karar aşağıdakilerden hangisidir?</b>",
 ["Sevr'i onaylamak", "Antlaşmayı imzalayanları vatan haini ilan etmek", "İstanbul'a barış heyeti göndermek", "Saltanat Şurası'na katılmak"],
 ["Ters bilgi: TBMM Sevr'i onaylamamıştır.", "Ters bilgi: TBMM İstanbul'a barış heyeti göndermemiştir.", "Ters bilgi: Saltanat Şurası İstanbul'da toplanmış ve Sevr'e onay vermiştir."],
 "TBMM Sevr'i tanımamış; antlaşmayı imzalayanları ve Saltanat Şurası'nda onay verenleri vatan haini ilan etmiştir.", "Vatan haini kararı.", cevap="B",
 g=("ust", "V22", ["TBMM, Ağustos 1920 (temsilî)"], [], 40), beceri="kavram bilgisi"))

# 2 K1 öncüllü · orta
S.append(q("öncüllü", "orta", "K1",
 "Sevr Antlaşması'nın azınlıklarla ilgili hükümleri hakkında şunlar söylenmiştir:\n\nI. Azınlıklara geniş haklar tanınacaktı.\nII. Azınlık hakları İtilaf devletlerinin denetiminde olacaktı.\nIII. Azınlık haklarının denetimi TBMM'ye bırakılacaktı.\n\n"
 "<b>Bunlardan hangileri doğrudur?</b>",
 ["Yalnız I", "I ve II", "II ve III", "I, II ve III"],
 ["Eksik değerlendirme: II de doğrudur.", "Ters bilgi: Sevr TBMM'yi tanımamıştır; denetim İtilaf devletlerine bırakılmıştır.", "Ters bilgi: III yanlıştır."],
 "Sevr azınlıklara geniş haklar tanımış ve bu hakların uygulanmasını İtilaf devletlerinin denetimine bırakmıştır; TBMM'ye herhangi bir yetki tanımamıştır.", "I ve II.", cevap="B",
 beceri="ayırt etme"))

# 3 K3 kart4 · kolay
S.append(q("görselli", "kolay", "K3",
 "Numaralı kartlara 1920 yılında yaşanan bazı gelişmeler yazılmıştır.\n\n<b>Hangi numaralı karttaki gelişme Türk milletinin Sevr'e gösterdiği tepkilerden biri değildir?</b>",
 ["1", "2", "3", "4"],
 ["Doğru tepki: Mitingler Sevr'e karşı bir tepkidir.", "Doğru tepki: Gazete yazıları Sevr'e karşı bir tepkidir.", "Doğru tepki: Gönüllü katılım Sevr'e karşı bir tepkidir."],
 "Saltanat Şurası Sevr'e onay vermiştir; bu bir tepki değil, antlaşmanın kabulüdür.", "3 → onay.", cevap="C",
 g=("ust", "V11", ["Anadolu'da protesto mitingleri düzenlendi.", "Gazeteler Sevr'e karşı yazılar yayımladı.", "Saltanat Şurası antlaşmaya onay verdi.", "Gönüllüler millî kuvvetlere katıldı."], [], 28, kart_ek(4)),
 kok_tipi="olumsuz", beceri="sınıflama"))

# 4 K4 çift çizgi · orta
S.append(q("grafikli", "orta", "K4",
 "Grafikte 1920 yılının bazı aylarında TBMM'ye ve İstanbul hükûmetine bağlılık bildiren il sayıları temsilî olarak verilmiştir.\n\n<b>Grafiğe göre Ekim ayında TBMM'ye bağlılık bildiren il sayısı, İstanbul hükûmetine bağlılık bildirenlerin kaç katıdır?</b>",
 ["6", "8", "10", "12"],
 ["Hesap hatası: Eylül değerleri kullanılmış.", "Hesap hatası: Bölme yanlış yapılmış.", "Hesap hatası: Ağustos'a yakın değerler alınmış."],
 "Sevr'den sonra İstanbul hükûmetinin desteği hızla azalırken TBMM'ye bağlılık artmıştır.", "60 ÷ 5 = 12.", cevap="D",
 g=("cizgi", "Bağlılık bildiren il sayısı (temsilî)", BAGLI[0], BAGLI[1], "il"), beceri="hesaplama"))

# 5 K5 tablo · orta
S.append(q("bağlam + uzun şıklı", "orta", "K5",
 "Tabloda Millî Mücadele'de bazı cephelerde yapılan mücadeleler ve sonuçları verilmiştir.\n\n<b>Tablodaki bilgilere göre aşağıdakilerden hangisi söylenebilir?</b>",
 ["Sevr'in hükümleri farklı cephelerde kazanılan başarılarla ortadan kaldırılmıştır.", "Bütün cephelerde aynı devletle savaşılmıştır.",
  "Sevr'in hükümleri tek bir savaşla ortadan kalkmıştır.", "Cephelerdeki mücadeleler aynı yıl sona ermiştir."],
 ["Tablo okuma hatası: Ermeniler, Fransızlar ve Yunanlarla savaşılmıştır.", "Tablo okuma hatası: Üç ayrı cephede mücadele edilmiştir.", "Tablo okuma hatası: Sonuçlar 1920, 1921 ve 1922 yıllarındadır."],
 "Tabloda Doğu'da Ermenilere, Güney'de Fransızlara, Batı'da Yunanlara karşı kazanılan başarılarla Sevr'in bu bölgelerle ilgili hükümlerinin ortadan kalktığı görülmektedir.", "Farklı cepheler.", cevap="A",
 g=("gk", "tablo_svg", ["Cephe", "Rakip", "Sonuç"],
    [["Doğu", "Ermeniler", "Gümrü Antlaşması (1920)"], ["Güney", "Fransızlar", "Ankara Antlaşması (1921)"], ["Batı", "Yunanlar", "Mudanya Ateşkesi (1922)"]], [90, 110, 188]),
 beceri="tablo okuma"))

# 6 K6 eşleştir 3+3 · kolay
S.append(q("görselli", "kolay", "K6",
 "Şemanın sol sütununda Millî Mücadele'deki bazı cepheler, sağ sütununda bu cephelerdeki başarılarla ortadan kalkan Sevr hükümleri karışık olarak verilmiştir.\n\n<b>Doğru eşleştirme aşağıdakilerden hangisidir?</b>",
 ["1-b, 2-c, 3-a", "1-a, 2-b, 3-c", "1-c, 2-b, 3-a", "1-b, 2-a, 3-c"],
 ["Karıştırılan cephe: Doğu Cephesi Ermenilere karşıdır.", "Karıştırılan cephe: Doğu Cephesi Fransızlara karşı değildir.", "Karıştırılan cephe: Güney Cephesi Yunanlara karşı değildir."],
 "Doğu Cephesi'ndeki başarı Ermeni devleti hükmünü, Güney Cephesi'ndeki başarı Fransız nüfuzu hükmünü, Batı Cephesi'ndeki başarı ise İzmir'in Yunanlara bırakılması hükmünü ortadan kaldırmıştır.", "1-b, 2-c, 3-a.", cevap="A",
 g=("ust", "V31", ["Doğu Cephesi", "Güney Cephesi", "Batı Cephesi",
                   "İzmir ve çevresinin Yunanlara bırakılması", "Doğu Anadolu'da Ermeni devleti kurulması", "Adana ve çevresinin Fransız nüfuzuna bırakılması"], [], 28, eslestir_ek(3)),
 kok_tipi="eşleştirme", beceri="neden-sonuç"))

# 7 K7 sıralama · orta
S.append(q("öncüllü", "orta", "K7",
 "Aşağıda Sevr Antlaşması'nın ortadan kalkması sürecindeki bazı gelişmeler karışık olarak verilmiştir:\n\nI. Sakarya Meydan Muharebesi\nII. Gümrü Antlaşması\nIII. Lozan Antlaşması\nIV. Mudanya Ateşkesi\n\n"
 "<b>Bu gelişmelerin oluş sırası aşağıdakilerden hangisidir?</b>",
 ["I - II - IV - III", "II - I - III - IV", "II - IV - I - III", "II - I - IV - III"],
 ["Kronoloji: Gümrü (1920) Sakarya'dan (1921) öncedir.", "Kronoloji: Mudanya (1922) Lozan'dan (1923) öncedir.", "Kronoloji: Sakarya (1921) Mudanya'dan (1922) öncedir."],
 "Gümrü Antlaşması Aralık 1920'de, Sakarya Meydan Muharebesi 1921 yazında, Mudanya Ateşkesi Ekim 1922'de, Lozan Antlaşması Temmuz 1923'te gerçekleşmiştir.", "II → I → IV → III.", cevap="D",
 kok_tipi="sıralama", beceri="kronoloji"))

# 8 K8 kavram5 · kolay
S.append(q("görselli", "kolay", "K8",
 "Kavram haritasının merkezine “Sevr'in uygulanamamasının nedenleri” yazılmış, dallardan biri boş bırakılmıştır.\n\n<b>Boş dala aşağıdakilerden hangisi yazılabilir?</b>",
 ["İtilaf devletleri arasındaki çıkar çatışmaları", "Saltanat Şurası'nın onayı", "Kapitülasyonların genişletilmesi", "İstanbul hükûmetinin desteği"],
 ["Ters etki: Şuranın onayı antlaşmanın uygulanmasını kolaylaştıracak bir gelişmedir.", "Konu dışı: Bu Sevr'in bir hükmüdür.", "Ters etki: İstanbul hükûmeti antlaşmayı desteklemiştir; bu uygulanamamasının nedeni olamaz."],
 "TBMM'nin tanımaması, halkın direnişi, cephelerdeki zaferler ve Mebusan Meclisi'nde onaylanmamasının yanında İtilaf devletleri arasındaki çıkar çatışmaları da Sevr'in uygulanamamasında etkili olmuştur.", "Çıkar çatışmaları.", cevap="A",
 g=("ust", "V15", ["TBMM'nin tanımaması", "Halkın direnişi", "Cephelerdeki zaferler", "Mebusan Meclisi'nde onaylanmaması", "?", "Sevr'in uygulanamamasının nedenleri"], [], 26),
 beceri="neden-sonuç"))

# 9 K9 D/Y gazete · zor
S.append(q("görselli", "zor", "K9",
 "Görselde 1920'de Ankara'da yayımlanan bir gazete haberi temsilî olarak canlandırılmıştır.\n\n"
 "I. Haber TBMM'nin Sevr karşısındaki tutumunu yansıtmaktadır.\nII. Haber dünya kamuoyuna seslenmeyi de amaçlamaktadır.\n"
 "III. Haber Sevr'in uygulanmaya başladığını göstermektedir.\nIV. Haber millî egemenlik anlayışını yansıtmaktadır.\n\n"
 "<b>Yargıların doğru (D) ya da yanlış (Y) olarak işaretlenmesi aşağıdakilerden hangisidir?</b>",
 ["D - D - D - D", "D - Y - Y - D", "D - D - Y - D", "Y - D - Y - D"],
 ["Okuma hatası: Haber antlaşmanın hükümsüz olduğunu bildirir, uygulandığını değil.", "Bilgi eksikliği: Haber kararın bütün dünyaya ilan edildiğini belirtir.", "Okuma hatası: Haber TBMM'nin tutumunu yansıtır."],
 "Haber TBMM'nin tutumunu yansıtır (D) ve kararın bütün dünyaya ilan edildiğini belirtir (D). Antlaşmanın uygulandığını değil, hükümsüz sayıldığını bildirir (Y). Milletin onayını esas alması millî egemenlik anlayışını yansıtır (D).", "D, D, Y, D.", cevap="C",
 g=("ust", "V07", ["Millet Sevr'i tanımıyor", "Ankara, Ağustos 1920 (temsilî)", "Büyük Millet Meclisi, milletin onayı alınmadan imzalanan antlaşmanın hükümsüz olduğunu bütün dünyaya ilan etmiştir."], [], 30),
 beceri="değerlendirme"))

# 10 K10 hata kart6 · zor
S.append(q("görselli", "zor", "K10",
 "Numaralı kartlara Sevr Antlaşması'nın ortadan kalkma süreciyle ilgili bilgiler yazılmıştır.\n\n<b>Hangi numaralı karttaki bilgi yanlıştır?</b>",
 ["2", "3", "4", "5"],
 ["Doğru bilgi: Ankara Antlaşması'yla Fransızlar Güney'den çekilmiştir.", "Doğru bilgi: Sevr Lozan'la kesin olarak geçersiz olmuştur.", "Doğru bilgi: Sakarya zaferi Yunan ilerleyişini durdurmuştur."],
 "Osmanlı Mebusan Meclisi kapalı olduğu için Sevr hiçbir zaman onaylanmamış ve yürürlüğe girmemiştir; bu nedenle 4 numaralı kart yanlıştır.", "4 yanlış.", cevap="C",
 g=("ust", "V30", ["Gümrü Antlaşması'yla Ermeniler Sevr'den doğan haklarından vazgeçti.", "Ankara Antlaşması'yla Fransızlar Güney'den çekildi.", "Sevr, Lozan Antlaşması'yla kesin olarak geçersiz oldu.",
                   "Sevr, Mebusan Meclisi'nin onayıyla yürürlüğe girdi.", "Sakarya zaferi Yunan ilerleyişini durdurdu.", "İtalyanlar Anadolu'dan çekildi."], [], 24, kart_ek(6)),
 kok_tipi="hata", beceri="hata bulma"))

# 11 K11 hipotez-kanıt · zor
S.append(q("bağlam + uzun şıklı", "zor", "K11",
 "Bir öğrenci şu hipotezi kurmuştur: “Sevr Antlaşması, Türk milletinin bağımsızlık bilincini güçlendirmiştir.”\n\n<b>Aşağıdakilerden hangisi bu hipotezi en iyi destekleyen kanıttır?</b>",
 ["Sevr'in Paris yakınlarındaki Sevr kasabasında imzalanması", "Sevr'i imzalayan heyetin Ayan Meclisi üyelerinden oluşması",
  "Saltanat Şurası'nın Temmuz 1920'de toplanması", "Sevr'den sonra halkın protesto telgraflarında “Bağımsızlıktan asla vazgeçmeyeceğiz.” ifadesinin sıkça yer alması"],
 ["İlgisiz kanıt: İmza yeri halkın bilincini göstermez.", "İlgisiz kanıt: Heyetin yapısı halkın tepkisini göstermez.", "İlgisiz kanıt: Şura Sevr'den önce toplanmıştır ve halkın tepkisini göstermez."],
 "Sevr'den sonra halkın telgraflarında bağımsızlık vurgusunun artması, antlaşmanın bağımsızlık bilincini güçlendirdiği hipotezini doğrudan destekler.", "Telgraflardaki bağımsızlık vurgusu.", cevap="D",
 kok_tipi="hipotez", beceri="kanıt değerlendirme"))

# 12 K13 görüş · orta
S.append(q("görselli", "orta", "K13",
 "Görseldeki öğrenciler (soldan sağa Elif, Ali ve Defne) Sevr Antlaşması'nın nasıl ortadan kalktığı hakkında konuşmaktadır.\n\n<b>Hangi öğrencilerin söyledikleri doğrudur?</b>",
 ["Yalnız Elif", "Elif ve Ali", "Ali ve Defne", "Elif, Ali ve Defne"],
 ["Eksik değerlendirme: Ali'nin söylediği de doğrudur.", "Hatalı bilgi kabulü: Sevr'i İngiltere iptal etmemiştir.", "Hatalı bilgi kabulü: Defne'nin söylediği yanlıştır."],
 "Sevr, Lozan Antlaşması'yla kesin olarak geçersiz olmuştur (Elif doğru). Gümrü Antlaşması Sevr'in Doğu'daki hükmünü ortadan kaldırmıştır (Ali doğru). Sevr'i İngiltere iptal etmemiş, Türk milletinin mücadelesi geçersiz kılmıştır (Defne yanlış).", "Elif ve Ali.", cevap="B",
 g=("ust", "V33", ["Sevr, Lozan Antlaşması'yla kesin olarak geçersiz oldu.", "Gümrü Antlaşması, Sevr'in Doğu'daki hükmünü ortadan kaldırdı.", "Sevr'i ilk olarak İngiltere iptal etti."], [], 28),
 kok_tipi="görüş", beceri="değerlendirme"))

O = [
 oy("Şemada Sevr Antlaşması'nın uygulanamamasına yol açan nedenler verilmiş, bir kutu boş bırakılmıştır.",
    [("Boş kutuya yazılabilecek bir neden yazınız.", 5, "Antlaşmanın Mebusan Meclisi'nde onaylanmaması / İtilaf devletleri arasındaki çıkar çatışmaları."),
     ("Bu nedenlerden hangisinin en belirleyici olduğunu gerekçesiyle açıklayınız.", 10, "Cephelerdeki zaferler en belirleyicidir; çünkü İtilaf devletleri Sevr'i silah gücüyle dayatıyordu ve antlaşma ancak düşmanın askerî olarak yenilmesiyle fiilen geçersiz kılınabilirdi. (Gerekçeli farklı cevaplar da kabul edilir.)")],
    g=("ust", "V35", ["TBMM'nin tanımaması", "Halkın direnişi", "Cephelerdeki zaferler", "?", "Sevr'in uygulanamaması"], [], 28)),
 oy("Zaman şeridinde Sevr Antlaşması'nın ortadan kalkma sürecindeki bazı gelişmeler verilmiş, kesik çizgili kutu boş bırakılmıştır.",
    [("Boş kutuya yazılması gereken gelişmeyi yazınız.", 5, "Lozan Antlaşması'nın imzalanması (24 Temmuz 1923)."),
     ("Bu gelişmenin Sevr Antlaşması açısından önemini açıklayınız.", 10, "Lozan Antlaşması ile yeni Türk devletinin bağımsızlığı uluslararası alanda tanınmış, Sevr'in hükümleri kesin olarak ortadan kalkmıştır.")],
    g=("ust", "V16", ["Ağustos 1920 · Sevr imzalandı", "Aralık 1920 · Gümrü Antlaşması", "Ekim 1921 · Ankara Antlaşması", "Eylül 1922 · İzmir kurtarıldı", "Ekim 1922 · Mudanya Ateşkesi", "?"], [], 26)),
 oy("Sevr Antlaşması'na karşı tepkilerde toplumun hemen her kesimi yer almıştır.",
    [("Sevr'e karşı tepki gösteren toplum kesimlerinden ikisini yazınız.", 5, "Halk, basın, din adamları, öğrenciler, kadınlar, milletvekilleri (herhangi ikisi)."),
     ("Toplumun farklı kesimlerinin birlikte tepki göstermesinin Millî Mücadele'ye katkısını açıklayınız.", 10, "Farklı kesimlerin ortak tepkisi millî birliği güçlendirmiş, TBMM'nin milletin tamamını temsil ettiğini göstermiş ve cephelere insan, para ve malzeme desteğini artırmıştır.")]),
 oy("Görselde 1920 sonunda Batı Cephesi'ndeki bir karargâh canlandırılmıştır.",
    [("Sevr'den sonra Batı Cephesi'nde düzenli ordunun kazandığı ilk zaferi yazınız.", 5, "I. İnönü Muharebesi (Ocak 1921)."),
     ("Sevr'e karşı en etkili tepkinin askerî direniş olmasının nedenini açıklayınız.", 10, "Sevr, İtilaf devletlerinin silah gücüne dayanıyordu; protestolar tek başına antlaşmayı ortadan kaldıramazdı. Cephelerdeki zaferler düşmanın Sevr'i uygulama gücünü yok ederek antlaşmayı fiilen geçersiz kılmıştır.")],
    g=("ust", "V25", ["Batı Cephesi karargâhı, 1920 (temsilî)"], [], 40)),
]
if __name__ == "__main__": set_kaydet("8", 5, S, O, tohum=5)
