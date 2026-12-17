from arac import *
S = []
ASK = (["Haziran 1920", "Eylül 1920", "Aralık 1920", "Mart 1921"], [("Düzenli asker", [10, 18, 26, 40], 0)])
KAR = ["KARAR: Kuvâ-yı Millîye birlikleri düzenli ordu içine alınacak, bütün birlikler cephe komutanlığının emrine girecektir. (temsilî)"]

# 1 K2 önce/sonra · kolay
S.append(q("görselli", "kolay", "K2",
 "Görselin sol bölümünde 1919'daki gönüllü bir birlik, sağ bölümünde 1921'deki bir askerî birlik canlandırılmıştır.\n\n<b>Görseldeki değişim aşağıdakilerden hangisini gösterir?</b>",
 ["Kuvâ-yı Millîye'den düzenli orduya geçilmesini", "Mondros ile ordunun terhis edilmesini",
  "Osmanlı ordusunun Birinci Dünya Savaşı'na girmesini", "İtilaf devletlerinin Anadolu'ya asker çıkarmasını"],
 ["Ters sıra: Terhis, düzenli ordunun dağıtılmasıdır.", "Kronoloji: Birinci Dünya Savaşı 1914'te başlamıştır.", "Dayanaksız: Görseldeki birlikler Türk birlikleridir."],
 "TBMM açıldıktan sonra dağınık Kuvâ-yı Millîye birlikleri yerine disiplinli düzenli ordu kurulmuştur.", "Gönüllüler → sıra hâlinde askerler.",
 g=("ust", "V06", ["I · 1919", "II · 1921"], [], 40), beceri="görsel okuma"))

# 2 K1 öncüllü · zor
S.append(q("öncüllü", "zor", "K1",
 "Düzenli orduya geçiş süreciyle ilgili şu bilgiler verilmiştir:\n\n"
 "I. TBMM, merkezî komutaya bağlı düzenli bir ordu kurulmasına karar verdi.\nII. Bazı Kuvâ-yı Millîye liderleri bu karara karşı çıktı.\n"
 "III. Düzenli ordu ilk önemli başarısını I. İnönü Muharebesi'nde kazandı.\nIV. Düzenli ordu kurulunca bütün gönüllüler evlerine gönderildi.\n\n"
 "<b>Bunlardan hangileri doğrudur?</b>",
 ["I, II ve III", "I ve II", "II ve IV", "I, III ve IV"],
 ["Eksik değerlendirme: III de doğrudur.", "Ters bilgi: Gönüllüler düzenli orduya katılmıştır.", "Ters bilgi: IV yanlıştır."],
 "TBMM düzenli orduya geçmiş, Çerkez Ethem gibi bazı liderler buna karşı çıkmış, düzenli ordu ilk başarısını I. İnönü'de kazanmıştır.", "I, II, III.", cevap="A", beceri="bilgi değerlendirme"))

# 3 H1 karargâh kararı · zor
S.append(q("uzun şıklı + görselli", "zor", "H1",
 "Görselde 1920'de bir cephe karargâhına ulaşan bir karar temsilî olarak verilmiştir.\n\n<b>Bu karara göre aşağıdakilerden hangisi söylenebilir?</b>",
 ["Dağınık durumdaki birliklerin tek bir komuta altında toplanması amaçlanmıştır.",
  "Kuvâ-yı Millîye birliklerinin bölgesel liderlere bağlı kalması istenmiştir.",
  "Birliklerin İstanbul hükûmetinin emrine verilmesi kararlaştırılmıştır.",
  "Birliklerin dağıtılarak savaşa son verilmesi istenmiştir."],
 ["Ters bilgi: Karar birlikleri cephe komutanlığına bağlar.", "Dayanaksız: Kararda İstanbul hükûmeti yoktur.", "Ters bilgi: Birlikler düzenli orduya alınacaktır."],
 "Düzenli orduya geçişle dağınık birlikler cephe komutanlıklarına bağlanmış, tek merkezden yönetim sağlanmıştır.", "Düzenli ordu + cephe komutanlığı → tek komuta.",
 g=("ust", "V26", KAR, [], 36), beceri="kaynak yorumlama"))

# 4 K4 çizgi · orta
S.append(q("grafikli", "orta", "K4",
 "Grafikte Batı Cephesi'ndeki düzenli asker sayısının değişimi temsilî olarak verilmiştir.\n\n"
 "<b>Grafiğe göre Eylül 1920 ile Mart 1921 arasındaki artış, Haziran-Eylül 1920 arasındaki artışın kaç katıdır?</b>",
 ["2", "2,5", "2,75", "3"],
 ["Hesap hatası: Aralık 1920 değeri alınmış.", "Hesap hatası: Artışlar yanlış hesaplanmış.", "Hesap hatası: Sonuç yuvarlanmış."],
 "Düzenli orduya geçişle birlikte cephedeki asker sayısı hızla artmıştır.", "(40 − 18) ÷ (18 − 10) = 22 ÷ 8 = 2,75.", cevap="C",
 g=("cizgi", "Batı Cephesi'nde düzenli asker (bin, temsilî)", ASK[0], ASK[1], "bin kişi"), beceri="hesaplama"))

# 5 K5 tablo · orta
S.append(q("görselli", "orta", "K5",
 "Tabloda Kuvâ-yı Millîye döneminde öne çıkan bazı kişiler, mücadele ettikleri bölgeler ve düşmanlar verilmiştir.\n\n<b>Tabloya göre aşağıdakilerden hangisine ulaşılabilir?</b>",
 ["Kuvâ-yı Millîye liderleri farklı bölgelerde farklı düşmanlara karşı mücadele etmiştir.", "Bütün liderler aynı bölgede mücadele etmiştir.",
  "Kuvâ-yı Millîye yalnızca Fransızlara karşı savaşmıştır.", "Liderlerin hepsi düzenli ordunun komutanıdır."],
 ["Ters bilgi: Bölgeler farklıdır.", "Ters bilgi: Yunanlara karşı da savaşılmıştır.", "Dayanaksız: Tabloda düzenli ordu komutanlığı yoktur."],
 "Kuvâ-yı Millîye Batı'da Yunanlara, Güney'de Fransızlara karşı bölgesel liderlerin önderliğinde mücadele etmiştir.", "Farklı bölge + farklı düşman.",
 g=("gk", "tablo_svg", ["Kişi", "Bölge", "Düşman"],
    [["Demirci Mehmet Efe", "Aydın-Nazilli", "Yunanlar"], ["Sütçü İmam", "Maraş", "Fransızlar"], ["Şahin Bey", "Antep", "Fransızlar"], ["Yörük Ali Efe", "Aydın", "Yunanlar"]], [156, 120, 112]),
 beceri="tablo okuma"))

# 6 K6 eşleştirme 3+4 · kolay
S.append(q("görselli", "kolay", "K6",
 "Şemanın sol sütununda Millî Mücadele'nin başlarında direnişin görüldüğü bölgeler, sağ sütununda düşmanlar verilmiştir. Sağ sütundaki seçeneklerden biri fazladır.\n\n<b>Doğru eşleştirme aşağıdakilerden hangisidir?</b>",
 ["1-c, 2-a, 3-b", "1-a, 2-c, 3-b", "1-c, 2-b, 3-a", "1-d, 2-a, 3-b"],
 ["Karıştırılan düşman: Batı ile Güney yer değiştirmiş.", "Karıştırılan düşman: Güney ile Doğu yer değiştirmiş.", "Karıştırılan düşman: Batı'da Yunanlara karşı savaşılmıştır."],
 "Batı Anadolu'da Yunanlara, Güney'de Fransızlara, Doğu'da Ermenilere karşı mücadele edilmiştir.", "1-c, 2-a, 3-b.",
 g=("ust", "V34", ["Batı Anadolu", "Güney Anadolu", "Doğu Anadolu", "Fransızlar", "Ermeniler", "Yunanlar", "İtalyanlar"], [], 40, eslestir_ek(3, 4)),
 kok_tipi="eşleştirme", beceri="sınıflama"))

# 7 K3 kavram haritası · orta
S.append(q("görselli", "orta", "K3",
 "Kavram haritasının merkezine “Kuvâ-yı Millîye'nin önemi” yazılmış, dallardan biri boş bırakılmıştır.\n\n<b>Boş dala aşağıdakilerden hangisi yazılamaz?</b>",
 ["Mondros'un imzalanmasını engelledi.", "Düzenli ordunun çekirdeğini oluşturdu.", "Halkı örgütleyerek direnişe kattı.", "Düşmana karşı ilk silahlı direnişi başlattı."],
 ["Uygun: Kuvâ-yı Millîye birlikleri düzenli orduya katılmıştır.", "Uygun: Halk Kuvâ-yı Millîye ile örgütlenmiştir.", "Uygun: İlk silahlı direniş Kuvâ-yı Millîye ile başlamıştır."],
 "Kuvâ-yı Millîye Mondros'tan sonra ortaya çıkmıştır; ateşkesin imzalanmasını engelleyemezdi.", "Mondros önce → engelleyemez.",
 g=("ust", "V16", ["Düşmanı yavaşlattı.", "Zaman kazandırdı.", "Millî bilinci güçlendirdi.", "?", "Kahramanlık örnekleri sundu.", "Halkın desteğini aldı.", "Kuvâ-yı Millîye'nin önemi"], [], 30),
 kok_tipi="olumsuz", beceri="sınıflama"))

# 8 K8 kavram kartları · kolay
S.append(q("görselli", "kolay", "K8",
 "Numaralı kartlara Millî Mücadele dönemiyle ilgili bazı kavramlar yazılmıştır.\n\n"
 "“TBMM'nin, disiplinli ve merkezî komutaya bağlı bir güç oluşturmak için kurduğu orduya ………… denir.”\n\n<b>Cümledeki boşluğa hangi numaralı karttaki kavram yazılmalıdır?</b>",
 ["1", "2", "3", "6"],
 ["Yanlış kavram: Kuvâ-yı Millîye gönüllü birliklerdir.", "Yanlış kavram: Efe bir halk önderidir.", "Yanlış kavram: Kongre bir toplantıdır."],
 "TBMM'nin kurduğu merkezî komutaya bağlı, disiplinli orduya düzenli ordu denir.", "Düzenli ordu (3).", cevap="C",
 g=("ust", "V32", ["Kuvâ-yı Millîye", "Efe", "Düzenli ordu", "Müdafaa-i Hukuk", "Redd-i İlhak", "Kongre"], [], 36, kart_ek(6)), beceri="kavram bilgisi"))

# 9 K9 D/Y Türkiye haritası · orta
S.append(q("görselli", "orta", "K9",
 "Haritada Millî Mücadele'nin başlarında direnişin görüldüğü bazı yerler numaralarla gösterilmiştir (1 Ayvalık, 2 İzmir, 3 Adana, 4 Maraş, 5 Urfa, 6 Kars).\n\n"
 "I. 3 numaralı şehir çevresinde Fransızlara karşı savaşılmıştır.\nII. 6 numaralı yer çevresinde Fransızlara karşı savaşılmıştır.\n"
 "III. 2 numaralı şehrin işgalinden sonra Yunanlar iç bölgelere ilerlemiştir.\nIV. 5 numaralı şehrin halkı işgalciye karşı kendi gücüyle direnmiştir.\n\n"
 "<b>Yargıların doğru (D) ya da yanlış (Y) olarak işaretlenmesi aşağıdakilerden hangisidir?</b>",
 ["D - Y - D - D", "D - D - D - D", "D - Y - Y - D", "Y - Y - D - D"],
 ["Karıştırılan düşman: Doğu'da Ermenilere karşı savaşılmıştır.", "Bilgi eksikliği: Yunanlar İzmir'den iç bölgelere ilerlemiştir.", "Bilgi eksikliği: Adana çevresinde Fransızlara karşı savaşılmıştır."],
 "Adana çevresinde Fransızlara karşı savaşılmış, Doğu'da (Kars) Ermenilere karşı mücadele edilmiş, Yunanlar İzmir'den ilerlemiş, Urfa halkı direnmiştir.", "D, Y, D, D.", cevap="A",
 g=("ust", "V19", [], [str(i) for i in range(1, 7)], 44), beceri="harita okuma"))

# 10 K10 gazete · orta
S.append(q("görselli", "orta", "K10",
 "Görselde bir öğrencinin hazırladığı temsilî gazete sayfası verilmiştir. Manşette bir bilgi hatası vardır.\n\n<b>Manşetteki hata aşağıdakilerden hangisidir?</b>",
 ["Antep'te savaşılan düşmanın Yunanlar olarak yazılması", "Antep'in bir Güney şehri olarak gösterilmesi",
  "Direnişin millî kuvvetlere ait olarak yazılması", "Olayın 1920 yılına ait gösterilmesi"],
 ["Doğru bilgi: Antep bir Güney şehridir.", "Doğru bilgi: Antep'te direnişi millî kuvvetler yapmıştır.", "Doğru bilgi: Antep savunması 1920'de başlamıştır."],
 "Antep'te Fransızlara karşı savaşılmıştır; Yunanlar Batı Anadolu'da ilerlemiştir.", "Antep → Fransız.",
 g=("ust", "V35", ["MİLLÎ KUVVETLER ANTEP'TE YUNANLARI DURDURDU", "Güney Cephesi, 1920 (temsilî)", ""], [], 34), kok_tipi="hata", beceri="hata bulma"))

# 11 K12 ağaç · zor
S.append(q("görselli", "zor", "K12",
 "Yukarıdaki etkinlikte Y1'den başlanarak her yargı doğru (D) ya da yanlış (Y) olarak değerlendirilip ilerlenecektir.\n\n<b>Bütün değerlendirmeleri doğru yapan öğrenci hangi çıkışa ulaşır?</b>",
 ["1", "2", "5", "6"],
 ["Kavram yanılgısı: Bazı Kuvâ-yı Millîye liderleri düzenli orduya karşı çıkmıştır.", "Kavram yanılgısı: TBMM düzenli orduya geçmeye karar vermiştir.", "Kavram yanılgısı: TBMM kararı verilmiş ve bazı liderler karşı çıkmıştır."],
 "TBMM düzenli orduya geçme kararı almıştır (D). Düzenli ordu ilk büyük başarısını I. İnönü'de kazanmıştır (D). Bazı Kuvâ-yı Millîye liderleri bu karara karşı çıkmıştır (D).", "D → D → D = 1.", cevap="A",
 g=("gk", "agac", ["TBMM düzenli orduya geçme kararı aldı.", "Düzenli ordu ilk büyük başarısını I. İnönü Muharebesi'nde kazandı.",
                   "Bazı Kuvâ-yı Millîye liderleri düzenli orduya geçişe karşı çıktı."]), beceri="değerlendirme"))

# 12 K13 görüş · kolay
S.append(q("bağlam", "kolay", "K13",
 "Kuvâ-yı Millîye hakkında üç öğrenci şunları söylemiştir:\n\n"
 "Emre: “Kuvâ-yı Millîye düşmanı yavaşlatarak düzenli ordu için zaman kazandırdı.”\nElif: “Kuvâ-yı Millîye birlikleri merkezî bir komutaya bağlı ve çok disiplinliydi.”\n"
 "Defne: “Kuvâ-yı Millîye halkın millî bilincini güçlendirdi.”\n\n<b>Hangi öğrencilerin söyledikleri doğrudur?</b>",
 ["Emre ve Defne", "Yalnız Emre", "Elif ve Defne", "Emre, Elif ve Defne"],
 ["Eksik değerlendirme: Defne'nin sözü de doğrudur.", "Kavram yanılgısı: Elif'in sözü yanlıştır.", "Kavram yanılgısı: Kuvâ-yı Millîye merkezî ve disiplinli değildi."],
 "Kuvâ-yı Millîye zaman kazandırmış ve millî bilinci güçlendirmiş, ancak merkezî komutası ve güçlü disiplini yoktu.", "Emre D, Elif Y, Defne D.", kok_tipi="görüş", beceri="değerlendirme"))

O = [
 oy("Grafikte Batı Cephesi'ndeki düzenli asker sayısının değişimi temsilî olarak verilmiştir.",
    [("Grafiğe göre Haziran 1920 ile Mart 1921 arasında asker sayısı kaç kat artmıştır?", 5, "40 ÷ 10 = 4 kat."),
     ("Düzenli asker sayısının artmasının Millî Mücadele'ye etkisini açıklayınız.", 10, "Disiplinli ve kalabalık bir ordu oluştu; Yunan ordusuna karşı I. İnönü gibi meydan muharebeleri kazanılabildi.")],
    g=("cizgi", "Batı Cephesi'nde düzenli asker (bin, temsilî)", ASK[0], ASK[1], "bin kişi")),
 oy("Şemada “Düzenli ordunun kurulması” olayından çıkan oklar boş kutulara yönelmektedir.",
    [("Kutulara yazılabilecek iki sonuç yazınız.", 6, "Disiplinli ordu oluştu; birlikler tek merkezden yönetildi; I. İnönü'de ilk büyük başarı kazanıldı; başına buyrukluk sona erdi (ikisi, her biri 3 puan)."),
     ("Düzenli orduya geçişin bazı Kuvâ-yı Millîye liderlerince neden hoş karşılanmadığını açıklayınız.", 9, "Bu liderler kendi birlikleri üzerindeki yetkilerini kaybetmek istemedi; merkezî komutaya bağlanmayı kabullenemedi.")],
    g=("ust", "V08", ["Düzenli ordunun kurulması", "?", "?", "?"], [], 40)),
 oy("Kavram haritasının merkezine “Kuvâ-yı Millîye'nin önemi” yazılmıştır.",
    [("Haritaya eklenebilecek iki önem yazınız.", 6, "Düzenli ordunun çekirdeğini oluşturdu; halkı örgütledi; ilk silahlı direnişi başlattı; düşmanı yavaşlattı (ikisi)."),
     ("Kuvâ-yı Millîye'nin “zaman kazandırması” ifadesini açıklayınız.", 9, "Düzenli ordu kurulana kadar düşmanın ilerleyişini yavaşlatarak hazırlık için gerekli süreyi sağladı.")],
    g=("ust", "V16", ["Düşmanı yavaşlattı.", "Zaman kazandırdı.", "Millî bilinci güçlendirdi.", "?", "Kahramanlık örnekleri sundu.", "Halkın desteğini aldı.", "Kuvâ-yı Millîye'nin önemi"], [], 30)),
 oy("Görselde 1920'de bir cephe karargâhına ulaşan bir karar temsilî olarak verilmiştir.",
    [("Karara göre birliklerin kimin emrine gireceğini yazınız.", 5, "Cephe komutanlığının."),
     ("Bu kararın Kuvâ-yı Millîye'nin olumsuz yönlerini gidermeye nasıl katkı sağladığını açıklayınız.", 10, "Başına buyrukluk ve disiplinsizlik önlendi; birlikler tek merkezden yönetilerek daha etkili bir mücadele sağlandı.")],
    g=("ust", "V26", KAR, [], 36)),
]
if __name__ == "__main__": set_kaydet("4", 5, S, O, tohum=0)
