from arac import *
from ita828_ortak import *
S = []
# 1 K2 miting · kolay
S.append(q("görselli", "kolay", "K2",
 "Görselde 1920 sonbaharında bir Anadolu şehrinde, Sevr Antlaşması'na karşı cami önünde düzenlenen bir protesto mitingi canlandırılmıştır.\n\n<b>Bu tür mitinglerin temel amacı aşağıdakilerden hangisidir?</b>",
 ["İstanbul hükûmetine destek vermek", "Halkın Sevr'i kabul etmediğini göstermek", "İtilaf devletleriyle anlaşma yapmak", "Saltanat Şurası'nın kararını kutlamak"],
 ["Ters yorum: Mitingler Sevr'i imzalatan İstanbul hükûmetine karşı bir tepkidir.", "Ters yorum: Mitingler İtilaf devletlerinin dayattığı antlaşmayı protesto eder.", "Ters yorum: Saltanat Şurası Sevr'e onay vermiştir; mitingler bu karara karşıdır."],
 "Sevr'e karşı düzenlenen mitinglerle halk, antlaşmayı kabul etmediğini ve Millî Mücadele'yi desteklediğini göstermiştir.", "Kabul etmeme.", cevap="B",
 g=("ust", "V24", ["Protesto mitingi, 1920 (temsilî)"], [], 40), beceri="kavram bilgisi"))

# 2 K1 öncüllü · orta
S.append(q("öncüllü", "orta", "K1",
 "Sevr Antlaşması'nın imzalanmasının sonuçlarıyla ilgili şunlar söylenmiştir:\n\nI. İstanbul hükûmetinin halk gözündeki itibarı azalmıştır.\nII. TBMM'nin halk üzerindeki etkisi artmıştır.\nIII. Millî Mücadele sona ermiştir.\n\n"
 "<b>Bunlardan hangileri doğrudur?</b>",
 ["Yalnız I", "I ve II", "I ve III", "II ve III"],
 ["Eksik değerlendirme: II de doğrudur.", "Ters bilgi: Millî Mücadele sona ermemiş, güçlenmiştir.", "Ters bilgi: III yanlıştır; I eksik bırakılmıştır."],
 "Sevr'i imzalatan İstanbul hükûmetinin itibarı azalmış, antlaşmaya karşı çıkan TBMM'nin halk üzerindeki etkisi artmıştır; Millî Mücadele ise güçlenerek sürmüştür.", "I ve II.", cevap="B",
 beceri="neden-sonuç"))

# 3 K3 V02 · kolay
S.append(q("görselli", "kolay", "K3",
 "Haritada Sevr Antlaşması'na göre paylaştırılan bölgeler numaralarla gösterilmiştir " + SEVR7 + ".\n\n<b>Bu haritayla ilgili aşağıdakilerden hangisi söylenemez?</b>",
 ["1 ve 2 numaralı bölgeler Yunanistan'a bırakılmıştır.", "3 numaralı bölge uluslararası komisyona bırakılmıştır.",
  "7 numaralı bölgede bir Ermeni devleti öngörülmüştür.", "4 ve 5 numaralı bölgeler Türklere bırakılmıştır."],
 ["Söylenebilir: İzmir ve Doğu Trakya Yunanistan'a bırakılmıştır.", "Söylenebilir: Boğazlar komisyona bırakılmıştır.", "Söylenebilir: Doğu Anadolu'da Ermeni devleti öngörülmüştür."],
 "4 ve 5 numaralı bölgeler Türklere değil, İtalya ve Fransa'nın nüfuzuna bırakılmıştır.", "4 ve 5 → İtalya, Fransa.", cevap="D",
 g=("ust", "V02", [], [str(i) for i in range(1, 8)], 40), kok_tipi="olumsuz", beceri="harita okuma"))

# 4 K4 bar · orta
S.append(q("grafikli", "orta", "K4",
 "Grafikte Ağustos-Ekim 1920 arasında Sevr'i protesto etmek için bölgelerden TBMM'ye gönderilen telgrafların sayısı temsilî olarak verilmiştir.\n\n<b>Grafiğe göre İç Anadolu'dan gönderilen telgraflar, toplam telgrafların yüzde kaçıdır?</b>",
 ["25", "30", "40", "50"],
 ["Hesap hatası: Karadeniz'in payına yakın bir değer alınmış.", "Hesap hatası: Toplam yanlış hesaplanmış.", "Hesap hatası: İç Anadolu ve Güney birlikte alınmış."],
 "Protesto telgrafları Anadolu'nun her bölgesinden gelmiş; bu durum Sevr'e karşı tepkinin bütün yurda yayıldığını göstermiştir.", "120 ÷ 300 × 100 = 40.", cevap="C",
 g=("bar", "Protesto telgrafları (temsilî)", TELGRAF[0], TELGRAF[1], "telgraf"), beceri="hesaplama"))

# 5 K5 tablo · orta
S.append(q("bağlam + uzun şıklı", "orta", "K5",
 "Tabloda Sevr Antlaşması'nı Osmanlı Devleti adına imzalayan heyetin üyeleri ve görevleri verilmiştir.\n\n<b>Tablodaki bilgilere göre aşağıdakilerden hangisi söylenebilir?</b>",
 ["Antlaşmayı imzalayan heyette milletin seçtiği temsilciler yer almamıştır.", "Heyet TBMM üyelerinden oluşmuştur.",
  "Heyette askerî komutanlar çoğunluktadır.", "Heyetin üyeleri halk tarafından seçilmiştir."],
 ["Tablo okuma hatası: Heyette TBMM üyesi yoktur.", "Tablo okuma hatası: Heyette asker yoktur.", "Tablo okuma hatası: Ayan üyelerini padişah atar, elçiler de atamayla görev yapar."],
 "Heyet, padişahın atadığı Ayan Meclisi üyeleri ve bir büyükelçiden oluşmuştur; milletin seçtiği bir temsilci yoktur. Bu durum TBMM'nin antlaşmayı tanımamasının gerekçelerinden biridir.", "Seçilmiş temsilci yok.", cevap="A",
 g=("gk", "tablo_svg", ["Heyet üyesi", "Görevi"],
    [["Hadi Paşa", "Ayan Meclisi üyesi"], ["Rıza Tevfik", "Ayan Meclisi üyesi"], ["Reşat Halis", "Bern Büyükelçisi"]], [150, 238]),
 beceri="tablo okuma"))

# 6 K6 eşleştir 4+4 · kolay
S.append(q("görselli", "kolay", "K6",
 "Şemanın sol sütununda Sevr Antlaşması ile ilgili bazı kavramlar, sağ sütununda bu kavramların açıklamaları karışık olarak verilmiştir.\n\n<b>Doğru eşleştirme aşağıdakilerden hangisidir?</b>",
 ["1-a, 2-b, 3-d, 4-c", "1-d, 2-a, 3-b, 4-c", "1-d, 2-b, 3-a, 4-c", "1-c, 2-b, 3-a, 4-d"],
 ["Karıştırılan kavram: Saltanat Şurası bir bölge değil, danışma kuruludur.", "Karıştırılan kavram: Kapitülasyon ayrıcalık demektir, nüfuz bölgesi değildir.", "Karıştırılan kavram: Saltanat Şurası halkoylaması değildir."],
 "Saltanat Şurası padişahın başkanlığında toplanan danışma kuruludur; kapitülasyon yabancılara tanınan ayrıcalıklardır; nüfuz bölgesi bir devletin çıkarlarının öncelikli olduğu bölgedir; halkoylaması halkın oyuna başvurulmasıdır.", "1-d, 2-b, 3-a, 4-c.", cevap="C",
 g=("ust", "V13", ["Saltanat Şurası", "Kapitülasyon", "Nüfuz bölgesi", "Halkoylaması",
                   "Bir devletin çıkarlarının öncelikli olduğu bölge", "Yabancılara tanınan ekonomik ve hukuki ayrıcalıklar", "Halkın oyuna başvurularak karar verilmesi", "Padişahın başkanlığında toplanan danışma kurulu"], [], 26, eslestir_ek(4)),
 kok_tipi="eşleştirme", beceri="kavram bilgisi"))

# 7 K7 zaman6 · orta
S.append(q("görselli", "orta", "K7",
 "Zaman şeridinde bazı gelişmeler oluş sırasına göre verilmiş, kesik çizgili kutu boş bırakılmıştır.\n\n<b>Boş kutuya aşağıdakilerden hangisi yazılmalıdır?</b>",
 ["Gümrü Antlaşması imzalandı.", "Lozan Antlaşması imzalandı.", "Mudanya Ateşkesi imzalandı.", "Sakarya Meydan Muharebesi kazanıldı."],
 ["Kronoloji: Lozan 1923'tedir.", "Kronoloji: Mudanya 1922'dedir.", "Kronoloji: Sakarya 1921 yazındadır, II. İnönü'den sonradır."],
 "Boş kutu Ağustos 1920 ile Ocak 1921 arasındadır; seçeneklerden yalnızca 3 Aralık 1920'de imzalanan Gümrü Antlaşması bu aralığa uyar.", "Aralık 1920 → Gümrü.", cevap="A",
 g=("ust", "V29", ["Temmuz 1920 · Saltanat Şurası", "10 Ağustos 1920 · Sevr imzalandı", "Ağustos 1920 · TBMM imzalayanları vatan haini ilan etti", "?",
                   "Ocak 1921 · I. İnönü Muharebesi", "Mart 1921 · II. İnönü Muharebesi"], [], 26),
 kok_tipi="sıralama", beceri="kronoloji"))

# 8 K8 iraksak · kolay
S.append(q("görselli", "kolay", "K8",
 "Şemada Sevr Antlaşması'nın imzalanmasının bazı sonuçları verilmiş, bir kutu boş bırakılmıştır.\n\n<b>Boş kutuya aşağıdakilerden hangisi yazılabilir?</b>",
 ["Misakımillî kabul edildi.", "Mebusan Meclisi yeniden açıldı.", "Kuvâ-yı Millîye dağıldı.", "Millî Mücadele'ye katılım arttı."],
 ["Kronoloji: Misakımillî Sevr'den önce, Ocak 1920'de kabul edilmiştir.", "Ters bilgi: Mebusan Meclisi Sevr'den sonra açılmamıştır.", "Ters bilgi: Sevr millî kuvvetleri dağıtmamış, güçlendirmiştir."],
 "Sevr'in imzalanmasıyla TBMM antlaşmayı tanımamış, mitingler düzenlenmiş, İstanbul hükûmetine güven azalmış ve Millî Mücadele'ye katılım artmıştır.", "Katılım arttı.", cevap="D",
 g=("ust", "V08", ["Sevr Antlaşması'nın imzalanması", "TBMM antlaşmayı tanımadı.", "Protesto mitingleri yapıldı.", "İstanbul hükûmetine güven azaldı.", "?"], [], 28),
 beceri="neden-sonuç"))

# 9 K9 D/Y ajans · zor
S.append(q("görselli", "zor", "K9",
 "Görselde 1920'de Anadolu Ajansı'nda Sevr'le ilgili bir haberin yurda duyurulması canlandırılmıştır. Ajansın yaydığı haberde “Sevr, milletimizin onayı olmadan imzalanmıştır; Büyük Millet Meclisi bu antlaşmayı tanımamaktadır.” denmiştir (temsilî).\n\n"
 "I. Haber, halkı TBMM'nin tutumundan haberdar etmeyi amaçlamaktadır.\nII. Haber, Sevr'in milletin iradesine dayanmadığını vurgulamaktadır.\n"
 "III. Haber, İstanbul hükûmetinin görüşlerini yaymaktadır.\nIV. Haber, Sevr'in TBMM tarafından onaylandığını göstermektedir.\n\n"
 "<b>Yargıların doğru (D) ya da yanlış (Y) olarak işaretlenmesi aşağıdakilerden hangisidir?</b>",
 ["D - D - D - Y", "D - Y - Y - Y", "D - D - Y - Y", "Y - D - Y - Y"],
 ["Okuma hatası: Haber TBMM'nin görüşünü yayar, İstanbul'unkini değil.", "Bilgi eksikliği: Haber milletin onayının olmadığını vurgular.", "Okuma hatası: Haber halkı TBMM'nin tutumundan haberdar eder."],
 "Haber halkı TBMM'nin tutumundan haberdar eder (D) ve Sevr'in milletin onayı olmadan imzalandığını vurgular (D). Haber İstanbul hükûmetinin değil TBMM'nin görüşünü yayar (Y); TBMM Sevr'i onaylamamış, tanımamıştır (Y).", "D, D, Y, Y.", cevap="C",
 g=("ust", "V27", ["Anadolu Ajansı, Ağustos 1920 (temsilî)"], [], 40), beceri="değerlendirme"))

# 10 K12 ağaç · zor
S.append(q("görselli", "zor", "K12",
 "Yukarıdaki etkinlikte Y1'den başlanarak her yargı doğru (D) ya da yanlış (Y) olarak değerlendirilip ilerlenecektir.\n\n<b>Bütün değerlendirmeleri doğru yapan öğrenci hangi çıkışa ulaşır?</b>",
 ["2", "4", "6", "8"],
 ["Kavram yanılgısı: Sevr kapitülasyonları kaldırmamış, genişletmiştir.", "Kavram yanılgısı: Sevr 10 Ağustos 1920'de imzalanmıştır.", "Kavram yanılgısı: Sevr 10 Ağustos 1920'de imzalanmıştır."],
 "Sevr 10 Ağustos 1920'de imzalanmıştır (D). İstanbul, azınlık haklarına uyulmazsa Türklerden alınabileceği şartıyla bırakılmıştır, kesin değildir (Y). Kapitülasyonlar kaldırılmamış, genişletilmiştir (Y).", "D → Y → Y = 4.", cevap="B",
 g=("gk", "agac", ["Sevr 10 Ağustos 1920'de imzalandı.", "Sevr'e göre İstanbul hiçbir şart olmadan Türklere bırakıldı.", "Sevr'e göre kapitülasyonlar kaldırıldı."]),
 beceri="değerlendirme"))

# 11 Tip3c varsayım · orta
S.append(q("bağlam + uzun şıklı", "orta", "Tip3c",
 "Mustafa Kemal, Sevr Antlaşması hakkında “Bu antlaşmayı imzalayanlar milleti temsil etmiyordu; bu nedenle antlaşma millet için hükümsüzdür.” anlamında sözler söylemiştir.\n\n<b>Bu yargı aşağıdaki varsayımlardan hangisine dayanmaktadır?</b>",
 ["Bir antlaşmanın geçerli olması için milletin iradesini taşıyan temsilcilerce kabul edilmesi gerekir.", "Antlaşmaları yalnızca padişah imzalayabilir.",
  "İtilaf devletlerinin hazırladığı antlaşmalar her durumda geçerlidir.", "Antlaşmalar imzalandığı anda değiştirilemez."],
 ["Ters yorum: Yargı padişahın imzasını yeterli görmez.", "Ters yorum: Yargı Sevr'i hükümsüz sayar.", "Metinde dayanağı yok: Yargı antlaşmanın geçersizliğini milletin iradesine bağlar."],
 "Sevr'i milleti temsil etmeyenlerin imzaladığı için hükümsüz saymak, bir antlaşmanın meşruluğunun milletin iradesini taşıyan temsilcilerin onayına bağlı olduğu varsayımına dayanır.", "Millî irade.", cevap="A",
 kok_tipi="varsayım", beceri="çıkarım"))

# 12 H1 belge · zor
S.append(q("görselli", "zor", "H1",
 "Belgede Temmuz 1920'de İstanbul'da toplanan Saltanat Şurası'nın tutanağından bir bölüm verilmiştir.\n\n<b>Bu belgeden aşağıdakilerden hangisine ulaşılabilir?</b>",
 ["Şura üyelerinin tamamı antlaşmaya karşı çıkmıştır.", "Antlaşma Osmanlı Mebusan Meclisi'nde onaylanmıştır.",
  "Şura, karar almadan önce TBMM'nin görüşünü almıştır.", "İstanbul yönetimi Sevr'in imzalanmasını büyük çoğunlukla onaylamıştır."],
 ["Metinle çelişir: Yalnızca bir üye karşı çıkmıştır.", "Metinde dayanağı yok: Belge Mebusan Meclisi'nden söz etmez.", "Metinde dayanağı yok: Belgede TBMM'den söz edilmez."],
 "Tutanağa göre üyelerden yalnızca biri (Topçu Rıza Paşa) karşı çıkmış, diğerleri onay vermiştir; yani İstanbul yönetimi antlaşmayı büyük çoğunlukla onaylamıştır.", "Çoğunluk onayı.", cevap="D",
 g=("ust", "V06", SURA, [], 30), kok_tipi="kaynak", beceri="kaynak yorumlama"))

O = [
 oy("Haritada bazı yerler numaralarla gösterilmiştir (1 Edirne, 2 İzmir, 3 Antalya, 4 Adana, 5 Erzurum; kırmızı nokta Ankara).",
    [("Sevr'e göre 2 numaralı yer ve çevresinin durumunu yazınız.", 5, "Yunan yönetimine bırakılmış, beş yıl sonra halkoylaması yapılması öngörülmüştür."),
     ("Bu bölge için öngörülen halkoylaması şartının Türk milleti açısından neden kabul edilemez olduğunu açıklayınız.", 10, "Bölge Yunan işgali altındaydı; işgal altında yapılacak bir halkoylaması halkın özgür iradesini yansıtamazdı. Ayrıca Misakımillî'ye göre Türk çoğunluğun yaşadığı yerler bölünemezdi.")],
    g=("ust", "V18", [], ["1", "2", "3", "4", "5"], 40)),
 oy("Görselde 1920'de İstanbul'daki yönetim ile Ankara'daki TBMM temsil edilmiştir.",
    [("Sevr Antlaşması'nı imzalatan yönetimin bulunduğu şehri yazınız.", 5, "İstanbul."),
     ("Sevr'in imzalanmasının iki yönetim arasındaki meşruluk mücadelesini nasıl etkilediğini açıklayınız.", 10, "Sevr'i imzalatan İstanbul hükûmeti halkın gözünde meşruluğunu yitirmiş; antlaşmayı tanımayan TBMM ise milletin gerçek temsilcisi olarak görülmüş, otoritesi güçlenmiştir.")],
    g=("ust", "V05", ["İstanbul", "Ankara"], [], 30)),
 oy("Terazinin sol kefesine “TBMM'nin tanımama kararı”, sağ kefesine “Saltanat Şurası'nın onayı” yazılmıştır. Terazinin ağır basan kefesi, Türk milletinin desteklediği kararı göstermektedir.",
    [("Türk milletinin desteklediği kararı alan kurumu yazınız.", 5, "TBMM."),
     ("Milletin bu kararı desteklemesinin nedenlerini açıklayınız.", 10, "TBMM milletin seçtiği temsilcilerden oluşuyordu ve bağımsızlığı savunuyordu; Saltanat Şurası ise padişahın danışma kuruluydu ve ağır hükümler içeren Sevr'e onay vermişti.")],
    g=("ust", "V17", ["TBMM'nin tanımama kararı", "Saltanat Şurası'nın onayı"], [], 26)),
 oy("Mustafa Kemal, Sevr Antlaşması'na karşı hem siyasi hem askerî alanda çeşitli yollara başvurmuştur.",
    [("Mustafa Kemal'in Sevr'e karşı başvurduğu siyasi bir yolu yazınız.", 5, "TBMM'de antlaşmanın tanınmaması ve imzalayanların vatan haini ilan edilmesi / halkı ve dünya kamuoyunu bilgilendirmek."),
     ("Sevr'in ortadan kaldırılmasında askerî başarıların neden belirleyici olduğunu açıklayınız.", 10, "İtilaf devletleri Sevr'i silah gücüyle dayatıyordu; antlaşmanın hükümleri ancak cephelerde düşmanın yenilmesiyle uygulanamaz hâle getirilebilirdi. Nitekim zaferler Sevr'i fiilen ortadan kaldırmış, Lozan'ın yolunu açmıştır.")]),
]
if __name__ == "__main__": set_kaydet("8", 4, S, O, tohum=4)
