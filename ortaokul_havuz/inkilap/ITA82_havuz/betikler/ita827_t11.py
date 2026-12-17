from arac import *
from ita827_ortak import *
S = []
# 1 K2 mahkeme bant · kolay
S.append(q("görselli", "kolay", "K2",
 "Görselde 1920'de bir İstiklal Mahkemesinde verilen kararın okunduğu an canlandırılmıştır.\n\n<b>Bu mahkemelerin kararlarıyla ilgili aşağıdakilerden hangisi doğrudur?</b>",
 ["İstanbul hükûmetinin onayına bağlıydı.", "Kesindi ve hemen uygulanırdı.", "Padişah tarafından bozulabilirdi.", "İtilaf temsilcilerince denetlenirdi."],
 ["Ters bilgi: Mahkemeler TBMM'ye bağlıdır, İstanbul'un onayı gerekmez.", "Ters bilgi: Padişahın bu mahkemeler üzerinde yetkisi yoktur.", "Ters bilgi: İtilaf devletlerinin bu mahkemelerle ilgisi yoktur."],
 "İstiklal Mahkemelerinin kararları kesindi ve hemen uygulanırdı; bu durum mahkemelerin caydırıcılığını artırmıştır.", "Kesin ve hemen uygulanır.", cevap="B",
 g=("ust", "V25", ["İstiklal Mahkemesi kararı, 1920 (temsilî)"], [], 40), beceri="kavram bilgisi"))

# 2 K1 öncüllü · orta
S.append(q("öncüllü", "orta", "K1",
 "Kuvâ-yı Seyyare ile ilgili şunlar söylenmiştir:\n\nI. Çerkez Ethem'in komutasında bulunmuştur.\nII. TBMM'ye karşı çıkan ayaklanmaların bastırılmasında kullanılmıştır.\nIII. İstanbul hükûmetinin emrinde savaşmıştır.\n\n"
 "<b>Bunlardan hangileri doğrudur?</b>",
 ["Yalnız I", "I ve II", "II ve III", "I, II ve III"],
 ["Eksik değerlendirme: II de doğrudur.", "Karıştırılan kuvvet: İstanbul'un emrindeki kuvvet Kuvâ-yı İnzibatiye'dir.", "Karıştırılan kuvvet: III yanlıştır."],
 "Kuvâ-yı Seyyare, Çerkez Ethem komutasında TBMM'ye bağlı gezici bir kuvvettir ve ayaklanmaların bastırılmasında kullanılmıştır; İstanbul hükûmetiyle ilgisi yoktur.", "I ve II.", cevap="B",
 beceri="ayırt etme"))

# 3 K3 V18 · kolay
S.append(q("görselli", "kolay", "K3",
 "Haritada Batı Anadolu'daki bazı yerler numaralarla gösterilmiştir (1 Biga, 2 Kütahya, 3 Denizli; kırmızı nokta Ankara). 1920 sonunda 2 numaralı yer çevresinde Çerkez Ethem, 3 numaralı yer çevresinde Demirci Mehmet Efe TBMM'ye karşı ayaklanmıştır.\n\n<b>Bu iki liderle ilgili aşağıdakilerden hangisi söylenemez?</b>",
 ["Kuvâ-yı Millîye içinde yer almışlardır.", "Düzenli orduya katılmak istememişlerdir.",
  "Batı Anadolu'da ayaklanmışlardır.", "İstanbul hükûmetinin Kuvâ-yı İnzibatiye'sine komuta etmişlerdir."],
 ["Söylenebilir: İkisi de Kuvâ-yı Millîye liderlerindendir.", "Söylenebilir: İkisi de düzenli orduya katılmaya karşı çıkmıştır.", "Söylenebilir: Kütahya ve Denizli Batı Anadolu'dadır."],
 "Çerkez Ethem ve Demirci Mehmet Efe Kuvâ-yı Millîye liderleridir ve düzenli orduya katılmak istemedikleri için ayaklanmışlardır; Kuvâ-yı İnzibatiye ile ilgileri yoktur.", "Kuvâ-yı İnzibatiye yanlış.", cevap="D",
 g=("ust", "V18", [], ["1", "2", "3"], 44), kok_tipi="olumsuz", beceri="karşılaştırma"))

# 4 K4 çizgi · orta
S.append(q("grafikli", "orta", "K4",
 "Grafikte ayaklanmaların bastırıldığı bir bölgede TBMM'ye vergi ödeyen köy sayısı temsilî olarak verilmiştir.\n\n<b>Grafiğe göre Aralık ayında vergi ödeyen köy sayısı, Haziran ayına göre yüzde kaç artmıştır?</b>",
 ["100", "120", "150", "180"],
 ["Hesap hatası: Ekim değeri alınmış.", "Hesap hatası: Fark yanlış hesaplanmış.", "Hesap hatası: Fark Ekim değerine bölünmüş."],
 "Ayaklanmalar bastırıldıkça TBMM'nin otoritesi yerleşmiş, vergi ödeyen köy sayısı artmıştır.", "(300 − 120) ÷ 120 × 100 = 150.", cevap="C",
 g=("cizgi", "Vergi ödeyen köy sayısı (1920, temsilî)", VERGI[0], [("Köy", VERGI[1], 0)], "köy"), beceri="hesaplama"))

# 5 K5 tablo · orta
S.append(q("bağlam + uzun şıklı", "orta", "K5",
 "Tabloda 1920 yılındaki bazı kurumların bulundukları yer ve Millî Mücadele karşısındaki tutumları verilmiştir.\n\n<b>Tablodaki bilgilere göre aşağıdakilerden hangisi söylenebilir?</b>",
 ["Bütün kurumlar Millî Mücadele'yi desteklemiştir.", "Ankara'daki kurumlar İstanbul hükûmetine bağlı çalışmıştır.",
  "Dinî kurumların hepsi aynı tutumu benimsemiştir.", "İstanbul'daki kurumlar Millî Mücadele'ye karşı tutum almıştır."],
 ["Tablo okuma hatası: İstanbul'daki kurumlar karşı tutum almıştır.", "Tablo okuma hatası: Ankara'daki kurumlar Millî Mücadele'yi desteklemiştir.", "Tablo okuma hatası: Şeyhülislamlık ve Ankara müftülüğünün tutumları farklıdır."],
 "Tabloya göre İstanbul'daki Şeyhülislamlık ve Divan-ı Harp Millî Mücadele'ye karşı, Ankara'daki kurumlar ise Millî Mücadele'den yana tutum almıştır.", "İstanbul → karşı.", cevap="D",
 g=("gk", "tablo_svg", ["Kurum", "Yeri", "Tutumu"],
    [["Şeyhülislamlık", "İstanbul", "Millî Mücadele'ye karşı"], ["Divan-ı Harp", "İstanbul", "Millî Mücadele'ye karşı"],
     ["İstiklal Mahkemeleri", "Ankara", "Millî Mücadele'den yana"], ["Ankara müftülüğü", "Ankara", "Millî Mücadele'den yana"]], [140, 78, 170]),
 beceri="tablo okuma"))

# 6 K6 eşleştirme · kolay
S.append(q("görselli", "kolay", "K6",
 "Şemada TBMM'nin 1920'de karşılaştığı bazı sorunlar ve bu sorunlara karşı başvurulan çözümler karışık olarak verilmiştir.\n\n<b>Doğru eşleştirme aşağıdakilerden hangisidir?</b>",
 ["I-a, II-c, III-b", "I-b, II-c, III-a", "I-c, II-b, III-a", "I-b, II-a, III-c"],
 ["Karıştırılan çözüm: Firarilik ajansla değil mahkemeyle çözülmüştür.", "Karıştırılan çözüm: Dinî kışkırtmaya karşı mahkeme değil fetva kullanılmıştır.", "Karıştırılan çözüm: Dinî kışkırtmaya karşı ajans değil fetva kullanılmıştır."],
 "Firarilik İstiklal Mahkemeleriyle, dinî kışkırtma Ankara fetvasıyla, yanlış haberler ise Anadolu Ajansı'yla karşılanmıştır.", "I-b, II-c, III-a.", cevap="B",
 g=("gk", "eslestir", [("I", "Askerlikten kaçma"), ("II", "Dinî gerekçeli kışkırtma"), ("III", "Yanlış haberlerin yayılması")],
    [("a", "Anadolu Ajansı"), ("b", "İstiklal Mahkemeleri"), ("c", "Ankara fetvası")], "Sorun", "Çözüm"),
 kok_tipi="eşleştirme", beceri="sorun-çözüm"))

# 7 K7 sıralama · orta
S.append(q("öncüllü", "orta", "K7",
 "Aşağıda Millî Mücadele dönemindeki bazı gelişmeler karışık olarak verilmiştir:\n\nI. Düzenli ordunun kurulması\nII. Hıyanet-i Vataniye Kanunu'nun kabulü\nIII. I. İnönü Muharebesi\nIV. İstiklal Mahkemelerinin kurulması\n\n"
 "<b>Bu gelişmelerin oluş sırası aşağıdakilerden hangisidir?</b>",
 ["II - IV - I - III", "IV - II - I - III", "II - I - IV - III", "II - IV - III - I"],
 ["Kronoloji: Hıyanet-i Vataniye Kanunu (Nisan 1920) İstiklal Mahkemelerinden (Eylül 1920) öncedir.", "Kronoloji: İstiklal Mahkemeleri (Eylül 1920) düzenli ordudan (Kasım 1920) öncedir.", "Sebep-sonuç hatası: I. İnönü'yü düzenli ordu kazanmıştır; ordu önce kurulmuştur."],
 "Hıyanet-i Vataniye Kanunu Nisan 1920'de kabul edilmiş, İstiklal Mahkemeleri Eylül 1920'de kurulmuş, düzenli ordu Kasım 1920'de kurulmaya başlanmış, I. İnönü Muharebesi Ocak 1921'de yapılmıştır.", "II → IV → I → III.", cevap="A",
 kok_tipi="sıralama", beceri="kronoloji"))

# 8 K8 boşluk · kolay
S.append(q("bağlam", "kolay", "K8",
 "Çerkez Ethem komutasındaki, ayaklanmaları bastırmak için bir yerden bir yere hızla hareket eden ve TBMM'ye bağlı olan kuvvetlere ---- denir.\n\n<b>Bu cümledeki boşluğa aşağıdakilerden hangisi getirilmelidir?</b>",
 ["Kuvâ-yı Seyyare", "Kuvâ-yı İnzibatiye", "Kuvâ-yı Millîye", "Kuvâ-yı Nizamiye"],
 ["Karıştırılan kavram: Kuvâ-yı İnzibatiye İstanbul hükûmetinin ordusudur.", "Karıştırılan kavram: Kuvâ-yı Millîye halkın kurduğu yerel millî kuvvetlerin genel adıdır.", "Karıştırılan kavram: Kuvâ-yı Nizamiye düzenli ordu demektir."],
 "Kuvâ-yı Seyyare “gezici kuvvetler” demektir; Çerkez Ethem komutasında ayaklanmaların bastırılmasında kullanılmıştır.", "Kuvâ-yı Seyyare.", cevap="A",
 kok_tipi="boşluk", beceri="kavram bilgisi"))

# 9 K9 D/Y bar · zor
S.append(q("grafikli", "zor", "K9",
 "Grafikte TBMM'ye ve Millî Mücadele'ye karşı çıkan ayaklanmaların yıllara göre sayısı temsilî olarak verilmiştir.\n\n"
 "I. En çok ayaklanma TBMM'nin açıldığı yıl çıkmıştır.\nII. Millî Mücadele'ye karşı ayaklanmalar TBMM açılmadan önce de görülmüştür.\n"
 "III. 1921 yılında hiç ayaklanma çıkmamıştır.\nIV. 1921'deki azalma, düzenli ordunun kurulmasıyla ilişkilendirilebilir.\n\n"
 "<b>Yargıların doğru (D) ya da yanlış (Y) olarak işaretlenmesi aşağıdakilerden hangisidir?</b>",
 ["D - D - Y - D", "D - Y - Y - D", "D - D - D - Y", "Y - D - Y - D"],
 ["Okuma hatası: 1919'da da ayaklanma vardır.", "Okuma hatası: 1921'de 4 ayaklanma vardır; azalma düzenli orduyla ilişkilendirilebilir.", "Okuma hatası: En çok ayaklanma 1920'dedir."],
 "1920'de 14 ayaklanmayla en yüksek değer görülür (D). 1919'da da 3 ayaklanma vardır (D). 1921'de 4 ayaklanma çıkmıştır (Y). 1920 sonunda kurulan düzenli ordu iç düzeni güçlendirmiş, bu azalmayla ilişkilendirilebilir (D).", "D, D, Y, D.", cevap="A",
 g=("bar", "Ayaklanma sayısı (temsilî)", YIL[0], YIL[1], "ayaklanma"), beceri="grafik yorumlama"))

# 10 K10 hata · orta
S.append(q("bağlam", "orta", "K10",
 "Bir öğrenci Çerkez Ethem hakkında şu paragrafı yazmıştır:\n\n(I) Çerkez Ethem, komutasındaki kuvvetlerle Anzavur ve Çapanoğulları ayaklanmalarının bastırılmasında görev aldı. (II) Daha sonra kuvvetlerinin düzenli orduya katılmasını istemedi. (III) TBMM'ye karşı ayaklandığında düzenli ordu birlikleri tarafından desteklendi. (IV) Yenilince Yunanlılara sığındı.\n\n"
 "<b>Numaralanmış cümlelerden hangisinde bilgi yanlışı yapılmıştır?</b>",
 ["I", "II", "III", "IV"],
 ["Doğru bilgi: Ethem komutasındaki kuvvetlerle bu ayaklanmaları bastırmıştır.", "Doğru bilgi: Ethem düzenli orduya katılmayı reddetmiştir.", "Doğru bilgi: Ethem yenilince Yunanlılara sığınmıştır."],
 "Çerkez Ethem'in ayaklanmasını düzenli ordu birlikleri desteklememiş, bastırmıştır.", "III yanlış.", cevap="C",
 kok_tipi="hata", beceri="hata bulma"))

# 11 H1 fetvalar · zor
S.append(q("görselli", "zor", "H1",
 "Görselde 1920'de İstanbul'da ve Ankara'da verilen iki fetvadan birer bölüm temsil edilmiştir.\n\n<b>İki fetva birlikte değerlendirildiğinde aşağıdakilerden hangisine ulaşılabilir?</b>",
 ["İki fetva aynı amaçla verilmiştir.", "Fetvaların halk üzerinde hiçbir etkisi olmamıştır.",
  "İki taraf da halkı etkilemek için dinî otoriteye başvurmuştur.", "Ankara fetvası İstanbul fetvasından önce verilmiştir."],
 ["Ters yorum: Fetvaların amaçları birbirine karşıttır.", "Metinde dayanağı yok: Fetvalar halkı etkilemek için verilmiştir ve etkili olmuştur.", "Kronoloji: Ankara fetvası İstanbul fetvasına cevap olarak sonra verilmiştir."],
 "İstanbul fetvası halkı millî kuvvetlere karşı, Ankara fetvası ise Millî Mücadele'den yana yönlendirmeye çalışmıştır; iki taraf da halkın dinî duygularına seslenerek dinî otoriteye başvurmuştur.", "Dinî otoriteye başvuru.", cevap="C",
 g=("ust", "V04", ["İstanbul, Nisan 1920", "Ankara, Nisan 1920", "Millî kuvvetlerle savaşmak dinî görevdir.", "Esir halifeden alınan fetva geçersizdir."], [], 26),
 kok_tipi="kaynak", beceri="kaynak karşılaştırma"))

# 12 K13 görüş tablo · zor
S.append(q("görselli", "zor", "K13",
 "Tabloda üç öğrencinin düzenli ordunun kuruluşuyla ilgili görüşleri verilmiştir.\n\n<b>Hangi öğrencilerin görüşleri doğrudur?</b>",
 ["Yalnız Ayşe", "Ayşe ve Burak", "Burak ve Cem", "Ayşe ve Cem"],
 ["Eksik değerlendirme: Cem'in görüşü de doğrudur.", "Hatalı bilgi kabulü: Düzenli ordu İstanbul'un emriyle kurulmamıştır.", "Hatalı bilgi kabulü: Burak'ın görüşü yanlıştır."],
 "Düzenli ordu, millî kuvvetlerin disiplin altına alınmasıyla TBMM tarafından kurulmuştur (Ayşe doğru, Burak yanlış). Düzenli ordu ilk büyük başarısını Ocak 1921'de I. İnönü Muharebesi'nde kazanmıştır (Cem doğru).", "Ayşe ve Cem.", cevap="D",
 g=("gk", "tablo_svg", ["Öğrenci", "Görüşü"],
    [["Ayşe", "Millî kuvvetler disiplin altına alınarak düzenli ordu kuruldu."], ["Burak", "Düzenli ordu İstanbul hükûmetinin emriyle kuruldu."],
     ["Cem", "Düzenli ordunun ilk büyük sınavı I. İnönü Muharebesi oldu."]], [70, 318]),
 kok_tipi="görüş", beceri="değerlendirme"))

O = [
 oy("1920'de hem Ankara'da hem İstanbul'da bazı kişiler “vatan haini” sayılmıştır. TBMM Hıyanet-i Vataniye Kanunu'nu çıkarmış, İstanbul'daki Divan-ı Harp ise bir idam kararı vermiştir.",
    [("İki tarafın vatan haini saydığı kişileri yazınız.", 5, "TBMM: meclisin meşruluğuna karşı çıkanlar; İstanbul (Divan-ı Harp): Mustafa Kemal ve arkadaşları."),
     ("Bu durumun Ankara ile İstanbul arasındaki çatışmayı nasıl yansıttığını açıklayınız.", 10, "İki merkez birbirini meşru saymamış; her biri kendi otoritesine karşı çıkanları vatan haini ilan etmiştir. Bu durum ülkede iki ayrı yönetim olduğunu ve aralarındaki mücadelenin hukuki alana da taşındığını göstermektedir.")]),
 oy("Şemada TBMM'nin aldığı iki tedbir karşılaştırılmış, ortak alan boş bırakılmıştır.",
    [("Ortak alana yazılabilecek bir özellik yazınız.", 5, "İkisi de TBMM'nin ayaklanmalara karşı aldığı tedbirdir / İkisi de 1920'de alınmıştır."),
     ("Bu iki tedbirin TBMM'nin güçler birliği ilkesiyle çalıştığını nasıl gösterdiğini açıklayınız.", 10, "Kanunu çıkaran (yasama) ve mahkemelerde yargılama yapan (yargı) aynı meclistir; ayrıca TBMM yürütmeyi de yönetmektedir. Bu durum bütün yetkilerin mecliste toplandığını gösterir.")],
    g=("gk", "venn", "Hıyanet-i Vataniye", "İstiklal Mahkemeleri", ["Yasama yetkisiyle çıkarıldı", "Meclise karşı çıkanı suçlu saydı"], ["?"], ["Yargı yetkisi kullanıldı", "Firarileri yargıladı"])),
 oy("TBMM, 1920 yılı boyunca hem düşman işgaline hem de iç ayaklanmalara karşı mücadele etmek zorunda kalmıştır.",
    [("Ayaklanmaların ortaya koyduğu en önemli askerî ihtiyacı yazınız.", 5, "Düzenli ordu ihtiyacı."),
     ("Aynı anda iç ve dış tehditlerle mücadele etmenin TBMM için yarattığı zorlukları açıklayınız.", 10, "Kuvvetler bölünmüş, cepheye yeterli asker gönderilememiş, kaynaklar iç ayaklanmalara harcanmış ve düşman ilerlemiştir; ayrıca halkın bir kısmı kışkırtıldığı için meclis hem güven sağlamak hem de savaşmak zorunda kalmıştır.")]),
]
if __name__ == "__main__": set_kaydet("7", 11, S, O, tohum=11)
