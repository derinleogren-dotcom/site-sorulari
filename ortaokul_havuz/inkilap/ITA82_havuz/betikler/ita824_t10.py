from arac import *
S = []
KAT = (["Kasım 1920", "Aralık 1920", "Ocak 1921"], [4, 8, 12])
KRS = ("gk", "tablo_svg", ["Özellik", "Kuvâ-yı Millîye", "Düzenli ordu"],
       [["Komuta", "Bölgesel önderler", "TBMM'ye bağlı cephe komutanlığı"], ["Eğitim", "Düzensiz", "Düzenli askerlik eğitimi"],
        ["İkmal", "Halkın yardımı", "Devlet örgütü ve halkın desteği"], ["Savaş yöntemi", "Baskın, vur-kaç", "Cephe savaşı"]], [96, 130, 162])
ORD = ["TBMM ordusu, 1921 (temsilî)"]

# 1 K2 düzenli ordu · kolay
S.append(q("görselli", "kolay", "K2",
 "Görselde 1921'de TBMM'nin düzenli ordusuna ait bir birlik canlandırılmıştır.\n\n<b>Düzenli ordunun Batı Cephesi'nde Yunanlara karşı kazandığı ilk zafer aşağıdakilerden hangisidir?</b>",
 ["I. İnönü Muharebesi", "Sakarya Meydan Muharebesi", "Büyük Taarruz", "Maraş'ın kurtuluşu"],
 ["Kronoloji: Sakarya Ağustos-Eylül 1921'dedir.", "Kronoloji: Büyük Taarruz 1922'dedir.", "Karıştırılan cephe: Maraş Güney'de halk direnişiyle kurtarılmıştır."],
 "Düzenli ordu ilk zaferini Ocak 1921'de I. İnönü Muharebesi'nde kazanmıştır.", "İlk zafer → I. İnönü.", cevap="A",
 g=("ust", "V27", ORD, [], 40), beceri="kavram bilgisi"))

# 2 K1 öncüllü · orta
S.append(q("öncüllü", "orta", "K1",
 "TBMM'nin düzenli orduya geçme kararıyla ilgili şu nedenler ileri sürülmüştür:\n\n"
 "I. Kuvâ-yı Millîye, düzenli Yunan ordusunu durduracak güçte değildi.\nII. Bazı birlikler başına buyruk davranıyordu.\nIII. Birliklerin ihtiyaçları düzenli olarak karşılanamıyordu.\n\n"
 "<b>Bunlardan hangileri düzenli orduya geçişin nedenleri arasında gösterilebilir?</b>",
 ["Yalnız I", "I ve II", "II ve III", "I, II ve III"],
 ["Eksik değerlendirme: Başına buyrukluk ve ikmal sorunu da nedendir.", "Eksik değerlendirme: İkmal sorunu da nedendir.", "Eksik değerlendirme: Askerî yetersizlik de nedendir."],
 "Kuvâ-yı Millîye düzenli bir orduyu durduramıyordu; bazı birlikler başına buyruktu ve ihtiyaçlar düzenli karşılanamıyordu. Bu nedenlerle düzenli orduya geçildi.", "I, II ve III.", cevap="D",
 beceri="neden-sonuç"))

# 3 K3 kavram6 · orta
S.append(q("görselli", "orta", "K3",
 "Şemanın merkezine “Düzenli orduya geçişin sonuçları” yazılmış, kutulardan biri boş bırakılmıştır.\n\n<b>Boş kutuya aşağıdakilerden hangisi yazılamaz?</b>",
 ["Askerî başarılar arttı.", "Birlikler bölgesel önderlere bağlı kaldı.",
  "Birlikler cephe komutanlıklarına bağlandı.", "Askerlerin eğitimi düzenli hâle geldi."],
 ["Gerçek sonuç: I. İnönü gibi başarılar kazanıldı.", "Gerçek sonuç: Merkezî komuta sağlandı.", "Gerçek sonuç: Düzenli eğitim başladı."],
 "Düzenli orduya geçişle birlikler bölgesel önderlerden alınıp merkezî komutaya bağlanmıştır; bölgesel önderlere bağlı kalmak Kuvâ-yı Millîye'nin özelliğidir.", "Bölgesel bağlılık → eski yapı.", cevap="B",
 g=("ust", "V16", ["Disiplin sağlandı.", "Merkezî komuta kuruldu.", "?", "Eğitimli birlikler oluştu.", "İkmal düzenlendi.", "Ordu büyüdü.", "Düzenli orduya geçişin sonuçları"], [], 30),
 kok_tipi="olumsuz", beceri="neden-sonuç"))

# 4 K4 bar ortalama · orta
S.append(q("grafikli", "orta", "K4",
 "Grafikte bir tümene katılan eski Kuvâ-yı Millîye birliklerinin aylara göre sayısı verilmiştir (temsilî).\n\n<b>Grafiğe göre tümene ayda ortalama kaç birlik katılmıştır?</b>",
 ["6", "7", "8", "9"],
 ["Hesap hatası: Bölen 4 alınmış.", "Hesap hatası: Toplam eksik alınmış.", "Hesap hatası: Toplam fazla alınmış."],
 "Düzenli orduya geçiş sürecinde Kuvâ-yı Millîye birlikleri zamanla cephe komutanlıklarına bağlanmıştır.", "(4 + 8 + 12) ÷ 3 = 8.", cevap="C",
 g=("bar", "Tümene katılan birlikler", KAT[0], KAT[1], "birlik"), beceri="hesaplama"))

# 5 K5 tablo karşılaştırma · orta
S.append(q("görselli", "orta", "K5",
 "Tabloda Kuvâ-yı Millîye ile düzenli ordunun bazı özellikleri karşılaştırılmıştır.\n\n<b>Tablodaki bilgilere göre aşağıdakilerden hangisine ulaşılamaz?</b>",
 ["Düzenli ordunun halktan hiç destek almadığına", "Kuvâ-yı Millîye'nin bölgesel önderlerce yönetildiğine",
  "Düzenli orduda askerlik eğitiminin düzenli verildiğine", "Kuvâ-yı Millîye'nin baskın yöntemini kullandığına"],
 ["Ulaşılabilir: Komuta satırında yazılıdır.", "Ulaşılabilir: Eğitim satırında yazılıdır.", "Ulaşılabilir: Savaş yöntemi satırında yazılıdır."],
 "Tabloya göre düzenli ordunun ikmali devlet örgütü ve halkın desteğiyle sağlanmıştır; halkın desteği sürmüştür.", "İkmal satırı → halk desteği var.", cevap="A",
 g=KRS, kok_tipi="olumsuz", beceri="tablo okuma"))

# 6 K6 eşleştirme olay-tarih · kolay
S.append(q("görselli", "kolay", "K6",
 "Şemada bazı gelişmeler ve tarihleri karışık olarak verilmiştir.\n\n<b>Doğru eşleştirme aşağıdakilerden hangisidir?</b>",
 ["I-a, II-b, III-c", "I-b, II-c, III-a", "I-c, II-a, III-b", "I-c, II-b, III-a"],
 ["Kronoloji: Bütün tarihler kaydırılmış.", "Kronoloji: Ayvalık ile TBMM yer değiştirmiş.", "Kronoloji: TBMM ile I. İnönü yer değiştirmiş."],
 "Ayvalık direnişi 29 Mayıs 1919'da başlamış, TBMM 23 Nisan 1920'de açılmış, I. İnönü Muharebesi Ocak 1921'de yapılmıştır.", "I-c, II-a, III-b.", cevap="C",
 g=("gk", "eslestir", [("I", "Ayvalık direnişi"), ("II", "TBMM'nin açılışı"), ("III", "I. İnönü Muharebesi")],
    [("a", "23 Nisan 1920"), ("b", "Ocak 1921"), ("c", "29 Mayıs 1919")], "Gelişme", "Tarih"),
 kok_tipi="eşleştirme", beceri="kronoloji"))

# 7 K7 iki panel değişmeyen · kolay
S.append(q("görselli", "kolay", "K7",
 "Görselde 1919'daki gönüllü birlikler (I) ile 1921'deki TBMM ordusu (II) iki panelde canlandırılmıştır.\n\n<b>I. panelden II. panele geçişte aşağıdakilerden hangisi değişmemiştir?</b>",
 ["Komuta yapısı", "Yurdu savunma amacı", "Disiplin düzeyi", "Askerlik eğitimi"],
 ["Değişen: Bölgesel önderlerden merkezî komutaya geçilmiştir.", "Değişen: Disiplin artmıştır.", "Değişen: Düzenli eğitim başlamıştır."],
 "Yapı değişse de iki dönemde de amaç yurdu işgalden kurtarmaktır.", "Değişmeyen → amaç.", cevap="B",
 g=("ust", "V06", ["I · 1919", "II · 1921"], [], 40), kok_tipi="karşılaştırma", beceri="karşılaştırma"))

# 8 K8 kavram5 boşluk · kolay
S.append(q("görselli", "kolay", "K8",
 "Kavram haritasının merkezine “Düzenli orduya geçiş” yazılmış, dallardan biri boş bırakılmıştır.\n\n<b>Boş dala aşağıdakilerden hangisi yazılabilir?</b>",
 ["Bölgesel önderlere bağlılık", "Gönüllülerin istedikleri zaman ayrılması", "Yalnızca vur-kaç baskınları", "Ordunun ihtiyaçlarının devletçe karşılanması"],
 ["Eski yapı: Bölgesel bağlılık Kuvâ-yı Millîye'ye aittir.", "Eski yapı: Düzenli orduda bu mümkün değildir.", "Eski yapı: Baskın yöntemi Kuvâ-yı Millîye'ye aittir."],
 "Düzenli orduda merkezî komuta, disiplin ve eğitimin yanında ordunun ihtiyaçları devlet örgütüyle karşılanmıştır.", "Düzenli ordu → devletçe ikmal.", cevap="D",
 g=("ust", "V33", ["Merkezî komuta", "Disiplin", "Askerlik eğitimi", "Cephe savaşı", "?", "Düzenli orduya geçiş"], [], 30), beceri="sınıflama"))

# 9 K9 D/Y Batı haritası · zor
S.append(q("görselli", "zor", "K9",
 "Haritada Batı Anadolu'daki bazı yerler numaralarla gösterilmiştir (1 Ayvalık, 2 Soma, 3 Akhisar, 4 Salihli, 5 Ödemiş, 6 Aydın, 7 Nazilli, 8 İzmir).\n\n"
 "I. 8 numaralı şehirde işgalcilere ilk kurşun atılmıştır.\nII. 1 numaralı yerde Yüzbaşı Ali Bey direniş başlatmıştır.\n"
 "III. 6 ve 7 numaralı yerlerin çevresinde efeler Yunanlara karşı savaşmıştır.\nIV. 4 numaralı yerde Fransızlara karşı cephe kurulmuştur.\n\n"
 "<b>Yargıların doğru (D) ya da yanlış (Y) olarak işaretlenmesi aşağıdakilerden hangisidir?</b>",
 ["D - D - Y - Y", "D - Y - D - Y", "D - D - D - D", "D - D - D - Y"],
 ["Bilgi eksikliği: Aydın-Nazilli yöresinde efeler savaşmıştır.", "Bilgi eksikliği: Ayvalık'ta Ali Bey direniş başlatmıştır.", "Karıştırılan düşman: Salihli'de Yunanlara karşı cephe kurulmuştur."],
 "İzmir'de ilk kurşun atılmış, Ayvalık'ta Ali Bey direnişi başlatmış, Aydın-Nazilli yöresinde efeler savaşmıştır; Salihli cephesi Yunanlara karşı kurulmuştur.", "D, D, D, Y.", cevap="D",
 g=("ust", "V18", [], [str(i) for i in range(1, 9)], 40), beceri="harita okuma"))

# 10 K10 paragraf hata · orta
S.append(q("görselli", "orta", "K10",
 "Bir öğrenci görsel hakkında şu paragrafı yazmıştır:\n\n"
 "(I) Görselde kadınlar cepheye cephane taşımaktadır. (II) Kadınlar Millî Mücadele'de cephe gerisinde görev almıştır. "
 "(III) Hiçbir kadın silahlı mücadeleye katılmamıştır. (IV) Kağnılar cepheye taşımacılıkta önemli rol oynamıştır.\n\n"
 "<b>Paragraftaki numaralı cümlelerden hangisi yanlıştır?</b>",
 ["I", "II", "III", "IV"],
 ["Doğru cümle: Görsel bunu gösterir.", "Doğru cümle: Kadınlar cephe gerisinde çalışmıştır.", "Doğru cümle: Kağnılar taşımacılıkta kullanılmıştır."],
 "Kara Fatma, Tayyar Rahmiye gibi kadınlar silahlı mücadeleye de katılmıştır; III numaralı cümle yanlıştır.", "III yanlış.", cevap="C",
 g=("ust", "V24", ["Cepheye cephaneyi biz taşıyacağız!"], [], 44), kok_tipi="hata", beceri="hata bulma"))

# 11 K12 ağaç yatay · zor
S.append(q("görselli", "zor", "K12",
 "Yukarıdaki etkinlikte Y1'den başlanarak her yargı doğru (D) ya da yanlış (Y) olarak değerlendirilip ilerlenecektir.\n\n<b>Bütün değerlendirmeleri doğru yapan öğrenci hangi çıkışa ulaşır?</b>",
 ["2", "6", "7", "8"],
 ["Kavram yanılgısı: Düzenli ordu Kuvâ-yı Millîye'den sonra kurulmuştur.", "Kavram yanılgısı: Geçiş kararını TBMM almış, Çerkez Ethem ise geçişe karşı çıkmıştır.", "Kavram yanılgısı: Geçiş kararını TBMM almıştır."],
 "Düzenli ordu Kuvâ-yı Millîye'den sonra kurulmuştur (Y). Düzenli orduya geçiş kararını TBMM almıştır (D). Çerkez Ethem düzenli orduya katılmaya karşı çıkmıştır (Y).", "Y → D → Y = 6.", cevap="B",
 g=("gk", "agac", ["Düzenli ordu, Kuvâ-yı Millîye'den önce kuruldu.", "Düzenli orduya geçiş kararını TBMM aldı.",
                   "Çerkez Ethem düzenli orduya katılmayı hemen kabul etti."]), beceri="değerlendirme"))

# 12 Tip3c varsayım · zor
S.append(q("bağlam + uzun şıklı", "zor", "Tip3c",
 "1920 yılında Yunan ordusu Batı Anadolu'da ilerleyişini sürdürüyordu. Kuvâ-yı Millîye birlikleri baskınlarla düşmanı yavaşlatsa da büyük bir orduyu durduramıyordu.\n\n"
 "<b>TBMM düzenli orduya geçmeseydi aşağıdakilerden hangisinin gerçekleşmesi en olasıdır?</b>",
 ["Düzenli Yunan ordusuna karşı büyük meydan muharebeleri kazanmak güçleşirdi.",
  "Kuvâ-yı Millîye birlikleri kendiliğinden düzenli bir orduya dönüşürdü.",
  "Yunan ordusu Anadolu'dan kendiliğinden çekilirdi.",
  "İstanbul hükûmeti TBMM'yi tanıyarak ordu gönderirdi."],
 ["Dayanaksız varsayım: Düzenli ordu ancak merkezî bir kararla kurulabilirdi.", "Dayanaksız varsayım: Yunanlar ilerliyordu.", "Dayanaksız varsayım: İstanbul hükûmeti TBMM'ye karşıydı."],
 "Düzenli orduya geçilmeseydi disiplinli ve merkezî bir güç oluşturulamaz, büyük meydan muharebeleri kazanmak güçleşirdi.", "Düzenli ordu → büyük zaferler.", cevap="A",
 kok_tipi="varsayım", beceri="varsayım"))

O = [
 oy("Grafikte bir tümene katılan eski Kuvâ-yı Millîye birliklerinin aylara göre sayısı verilmiştir (temsilî).",
    [("Grafiğe göre üç ayda tümene katılan toplam birlik sayısını yazınız.", 5, "24."),
     ("Kuvâ-yı Millîye birliklerinin düzenli orduya katılmasının Millî Mücadele'ye etkisini açıklayınız.", 10, "Merkezî komuta ve disiplin sağlandı; ordu güçlendi ve I. İnönü gibi zaferler kazanıldı.")],
    g=("bar", "Tümene katılan birlikler", KAT[0], KAT[1], "birlik")),
 oy("Tabloda Kuvâ-yı Millîye ile düzenli ordunun bazı özellikleri karşılaştırılmıştır.",
    [("Tabloya göre iki yapının komuta bakımından farkını yazınız.", 5, "Kuvâ-yı Millîye bölgesel önderlere, düzenli ordu TBMM'ye bağlı cephe komutanlığına bağlıydı."),
     ("Kuvâ-yı Millîye'nin savaş yönteminin düzenli bir orduya karşı yetersiz kalmasının nedenini açıklayınız.", 10, "Baskın ve vur-kaç düşmanı yavaşlatır ama büyük bir orduyu durduramaz; cephe savaşı için eğitimli ve merkezden yönetilen bir güç gerekir.")],
    g=KRS),
 oy("Görselde 1921'de TBMM'nin düzenli ordusuna ait bir birlik canlandırılmıştır.",
    [("Düzenli ordunun Batı Cephesi'nde kazandığı ilk zaferi yazınız.", 5, "I. İnönü Muharebesi (Ocak 1921)."),
     ("Bu zaferin TBMM'ye olan güvene etkisini açıklayınız.", 10, "Düzenli ordunun ilk başarısı halkın TBMM'ye güvenini artırdı; düzenli orduya geçiş kararının doğruluğunu gösterdi.")],
    g=("ust", "V27", ORD, [], 40)),
]
if __name__ == "__main__": set_kaydet("4", 10, S, O, tohum=5)
