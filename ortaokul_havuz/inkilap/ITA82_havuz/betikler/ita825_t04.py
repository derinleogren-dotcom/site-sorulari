from arac import *
S = []
SUB = (["Haziran 1919", "Eylül 1919", "Aralık 1919", "Mart 1920"], [("Şube sayısı", [20, 40, 80, 100], 0)])
TAL = ["9. ORDU MÜFETTİŞLİĞİ GÖREV TALİMATI (temsilî)",
       "Müfettiş, bölgede asayişi sağlayacak, halkın elindeki silah ve cephaneyi toplatacak, izinsiz kurulan dernekleri kapattıracaktır."]
IST = ["Ankara, 27 Aralık 1919 (temsilî)"]

# 1 K2 istasyon · kolay
S.append(q("görselli", "kolay", "K2",
 "Görselde Ankara'da halkın coşkuyla karşıladığı bir heyet canlandırılmıştır.\n\n<b>Görseldeki karşılama aşağıdaki gelişmelerden hangisiyle ilgilidir?</b>",
 ["Temsil Heyeti'nin Ankara'ya gelmesi", "Mustafa Kemal'in Samsun'a çıkması", "Erzurum Kongresi'nin toplanması", "Amasya Genelgesi'nin yayımlanması"],
 ["Yer hatası: Samsun Karadeniz kıyısındadır.", "Yer hatası: Erzurum Kongresi Erzurum'dadır.", "Yer hatası: Amasya Genelgesi Amasya'da yayımlanmıştır."],
 "Temsil Heyeti 27 Aralık 1919'da Ankara'ya gelmiş ve halk tarafından coşkuyla karşılanmıştır.", "Ankara, Aralık 1919 → Temsil Heyeti.", cevap="A",
 g=("ust", "V29", IST, [], 40), beceri="görsel okuma"))

# 2 K1 öncüllü · zor
S.append(q("öncüllü", "zor", "K1",
 "Sivas Kongresi'yle ilgili şu bilgiler verilmiştir:\n\n"
 "I. Temsil Heyeti ilk kez bu kongrede seçilmiştir.\nII. Bütün cemiyetler tek bir cemiyet çatısı altında birleştirilmiştir.\nIII. Mebusan Meclisi bu kongreden sonra Sivas'ta toplanmıştır.\n\n"
 "<b>Bunlardan hangileri doğrudur?</b>",
 ["Yalnız I", "Yalnız II", "I ve II", "II ve III"],
 ["Kavram yanılgısı: Temsil Heyeti Erzurum'da seçilmiştir.", "Kavram yanılgısı: I yanlıştır.", "Kavram yanılgısı: Mebusan Meclisi İstanbul'da toplanmıştır."],
 "Sivas'ta cemiyetler Anadolu ve Rumeli Müdafaa-i Hukuk Cemiyeti adıyla birleştirilmiştir. Temsil Heyeti Erzurum'da seçilmiş, Mebusan Meclisi İstanbul'da toplanmıştır.", "Yalnız II.", cevap="B",
 beceri="değerlendirme"))

# 3 K3 resmî belge · orta
S.append(q("görselli", "orta", "K3",
 "Belgede Mustafa Kemal'e Samsun'a giderken verilen resmî görev talimatından bir bölüm canlandırılmıştır.\n\n<b>Belgeye göre aşağıdakilerden hangisi Mustafa Kemal'in resmî görevleri arasında yer almaz?</b>",
 ["Bölgede asayişi sağlamak", "Halkın elindeki silahları toplatmak", "İzinsiz kurulan dernekleri kapattırmak", "Millî bir kongre toplamak"],
 ["Belgede var: Asayiş görevi yazılıdır.", "Belgede var: Silah toplatma yazılıdır.", "Belgede var: Dernekleri kapattırma yazılıdır."],
 "Millî kongre toplamak resmî görev değil, Mustafa Kemal'in Millî Mücadele için yürüttüğü çalışmalardandır.", "Kongre → belgede yok.", cevap="D",
 g=("ust", "V08", TAL, [], 32), kok_tipi="olumsuz", beceri="kaynak yorumlama"))

# 4 K4 çizgi · orta
S.append(q("grafikli", "orta", "K4",
 "Grafikte Anadolu'daki Müdafaa-i Hukuk şubelerinin sayısındaki değişim verilmiştir (temsilî).\n\n<b>Grafiğe göre Aralık 1919'daki şube sayısı, Haziran 1919'dakinin kaç katıdır?</b>",
 ["2", "3", "4", "5"],
 ["Hesap hatası: Eylül 1919 değeri alınmış.", "Hesap hatası: Fark ile oran karıştırılmış.", "Hesap hatası: Mart 1920 değeri alınmış."],
 "Sivas Kongresi'nde cemiyetlerin birleştirilmesiyle örgütlenme hızlanmış, şube sayısı artmıştır.", "80 ÷ 20 = 4.", cevap="C",
 g=("cizgi", "Müdafaa-i Hukuk şubeleri", SUB[0], SUB[1], "şube"), beceri="hesaplama"))

# 5 K5 tablo · kolay
S.append(q("görselli", "kolay", "K5",
 "Tabloda Mustafa Kemal'in 1919'daki bazı görev ve sıfatları verilmiştir.\n\n<b>Tablodaki bilgilere göre aşağıdakilerden hangisi söylenebilir?</b>",
 ["Mustafa Kemal resmî görevinden ayrıldıktan sonra da mücadeleyi sürdürmüştür.", "Mustafa Kemal 1919 boyunca 9. Ordu Müfettişi olarak kalmıştır.",
  "Mustafa Kemal Erzurum Kongresi'ne asker olarak katılmıştır.", "Mustafa Kemal Sivas Kongresi'ne katılmamıştır."],
 ["Tablo okuma hatası: Temmuz 1919'da istifa etmiştir.", "Tablo okuma hatası: Erzurum'a sivil olarak katılmıştır.", "Tablo okuma hatası: Sivas Kongresi'nin başkanıdır."],
 "Mustafa Kemal Temmuz 1919'da askerlikten istifa etmiş, sivil olarak Erzurum ve Sivas kongrelerine başkanlık etmiştir.", "İstifa → mücadele sürdü.", cevap="A",
 g=("gk", "tablo_svg", ["Tarih", "Görev / sıfat"],
    [["Mayıs 1919", "9. Ordu Müfettişi"], ["Temmuz 1919", "Askerlikten istifa, sivil"], ["Temmuz 1919", "Erzurum Kongresi Başkanı"], ["Eylül 1919", "Sivas Kongresi ve Temsil Heyeti Başkanı"]], [120, 268]),
 beceri="tablo okuma"))

# 6 K6 eşleştirme 5+5 · kolay
S.append(q("görselli", "kolay", "K6",
 "Şemanın sol sütununda tarihler, sağ sütununda hazırlık dönemine ait gelişmeler karışık olarak verilmiştir.\n\n<b>Doğru eşleştirme aşağıdakilerden hangisidir?</b>",
 ["1-d, 2-b, 3-a, 4-e, 5-c", "1-b, 2-d, 3-e, 4-a, 5-c", "1-b, 2-d, 3-a, 4-e, 5-c", "1-b, 2-c, 3-a, 4-e, 5-d"],
 ["Kronoloji: Samsun ile Amasya yer değiştirmiş.", "Kronoloji: Erzurum ile Sivas yer değiştirmiş.", "Kronoloji: Amasya ile Ankara'ya geliş yer değiştirmiş."],
 "19 Mayıs Samsun, 22 Haziran Amasya Genelgesi, 23 Temmuz Erzurum Kongresi, 4 Eylül Sivas Kongresi, 27 Aralık 1919 Temsil Heyeti'nin Ankara'ya gelişi.", "1-b, 2-d, 3-a, 4-e, 5-c.", cevap="C",
 g=("ust", "V14", ["19 Mayıs 1919", "22 Haziran 1919", "23 Temmuz 1919", "4 Eylül 1919", "27 Aralık 1919",
                   "Erzurum Kongresi açıldı.", "Samsun'a çıkış", "Temsil Heyeti Ankara'ya geldi.", "Amasya Genelgesi", "Sivas Kongresi açıldı."], [], 30, eslestir_ek(5)),
 kok_tipi="eşleştirme", beceri="kronoloji"))

# 7 K7 karşılaştırma · orta
S.append(q("bağlam", "orta", "K7",
 "Amasya Genelgesi ile Erzurum Kongresi'nin kararları karşılaştırılmaktadır.\n\n<b>Aşağıdakilerden hangisi Amasya Genelgesi'nde yer almayıp yalnızca Erzurum Kongresi'nde gerçekleşmiştir?</b>",
 ["Vatanın bütünlüğünün tehlikede olduğunun belirtilmesi", "İstanbul hükûmetinin görevini yapamadığının vurgulanması",
  "Sivas'ta bir kongre toplanacağının duyurulması", "Temsil Heyeti'nin seçilmesi"],
 ["Ortak/Amasya: Genelgede bu tespit vardır.", "Amasya: Genelgede bu tespit vardır.", "Amasya: Sivas Kongresi kararı genelgededir."],
 "Temsil Heyeti ilk kez Erzurum Kongresi'nde seçilmiştir; diğerleri Amasya Genelgesi'nde yer alır.", "Yalnız Erzurum → Temsil Heyeti.", cevap="D",
 kok_tipi="karşılaştırma", beceri="karşılaştırma"))

# 8 K8 zaman şeridi · kolay
S.append(q("görselli", "kolay", "K8",
 "Zaman şeridinde Mayıs–Eylül 1919 arasındaki bazı gelişmeler verilmiş, kesik çizgili kutu boş bırakılmıştır.\n\n<b>Boş kutuya aşağıdakilerden hangisi yazılmalıdır?</b>",
 ["Amasya Görüşmeleri", "Mustafa Kemal'in askerlikten istifası", "Temsil Heyeti'nin Ankara'ya gelişi", "Misakımillî'nin kabulü"],
 ["Kronoloji: Amasya Görüşmeleri Ekim 1919'dadır.", "Kronoloji: Ankara'ya geliş Aralık 1919'dadır.", "Kronoloji: Misakımillî 1920'dedir."],
 "Mustafa Kemal Amasya Genelgesi'nden sonra, Erzurum Kongresi'nden önce Temmuz 1919'da askerlikten istifa etmiştir.", "Amasya → istifa → Erzurum.", cevap="B",
 g=("ust", "V16", ["Mayıs 1919 · Samsun'a çıkış", "Mayıs 1919 · Havza Genelgesi", "Haziran 1919 · Amasya Genelgesi", "?",
                   "Temmuz 1919 · Erzurum Kongresi", "Eylül 1919 · Sivas Kongresi"], [], 28), beceri="kronoloji"))

# 9 K9 D/Y gazete masa · orta
S.append(q("görselli", "orta", "K9",
 "Görselde Ocak 1920'de Ankara'da yayımlanmaya başlayan Hâkimiyet-i Milliye gazetesinin hazırlandığı bir masa canlandırılmıştır.\n\n"
 "I. Gazete Temsil Heyeti Ankara'ya geldikten sonra çıkarılmıştır.\nII. Gazetenin adı millî egemenlik anlayışını vurgular.\n"
 "III. Gazete İstanbul hükûmetinin yayın organıdır.\nIV. Gazete Sivas Kongresi'nden önce çıkarılmıştır.\n\n"
 "<b>Yargıların doğru (D) ya da yanlış (Y) olarak işaretlenmesi aşağıdakilerden hangisidir?</b>",
 ["D - D - Y - Y", "D - D - D - Y", "D - Y - Y - Y", "Y - D - Y - D"],
 ["Ters bilgi: Gazete millî hareketin yayın organıdır.", "Bilgi eksikliği: Ad millî egemenliği vurgular.", "Kronoloji: Gazete Ocak 1920'de, Ankara'da çıkarılmıştır."],
 "Hâkimiyet-i Milliye, Temsil Heyeti Ankara'ya geldikten sonra Ocak 1920'de çıkarılmış, millî hareketin sesini duyurmuştur.", "D, D, Y, Y.", cevap="A",
 g=("ust", "V28", ["Hâkimiyet-i Milliye, Ankara, Ocak 1920 (temsilî)"], [], 40), beceri="değerlendirme"))

# 10 K10 merdiven hata · zor
S.append(q("görselli", "zor", "K10",
 "Bir öğrenci merdivenin basamaklarına alttan üste doğru şu gelişmeleri yazmıştır: Samsun'a çıkış, Havza Genelgesi, Erzurum Kongresi, Amasya Genelgesi, Sivas Kongresi.\n\n<b>Sıralamanın doğru olması için alttan kaçıncı basamaklardaki gelişmelerin yeri değiştirilmelidir?</b>",
 ["1. ve 2.", "2. ve 3.", "3. ve 4.", "4. ve 5."],
 ["Kronoloji: Samsun Havza'dan öncedir.", "Kronoloji: Havza en önceki genelgedir.", "Kronoloji: Sivas en sondadır."],
 "Amasya Genelgesi (Haziran 1919), Erzurum Kongresi'nden (Temmuz 1919) öncedir; 3. ve 4. basamaklar yer değiştirmelidir.", "Erzurum ↔ Amasya.", cevap="C",
 g=("ust", "V10", ["Samsun'a çıkış", "Havza Genelgesi", "Erzurum Kongresi", "Amasya Genelgesi", "Sivas Kongresi"], [], 32), kok_tipi="hata", beceri="kronoloji"))

# 11 K13 görüş balon · orta
S.append(q("görselli", "orta", "K13",
 "Görseldeki öğrenciler (soldan sağa Elif, Ali ve Defne) Temsil Heyeti'nin Ankara'ya gelmesi hakkında konuşmaktadır.\n\n<b>Hangi öğrencinin söylediği kanıtlanabilir bir bilgi değil, kişisel bir görüştür?</b>",
 ["Elif", "Ali", "Defne", "Hiçbiri"],
 ["Bilgi: Ankara'nın demiryolu bağlantısı kanıtlanabilir.", "Bilgi: Geliş tarihi kanıtlanabilir.", "Eksik değerlendirme: Ali'nin sözü görüştür."],
 "“En güzel şehir” ifadesi kişisel bir değerlendirmedir; diğer iki söz belgelerle kanıtlanabilir.", "Ali → görüş.", cevap="B",
 g=("ust", "V15", ["Ankara'nın demiryolu bağlantısı vardı.", "Ankara, Anadolu'nun en güzel şehriydi.", "Temsil Heyeti Ankara'ya Aralık 1919'da geldi."], [], 32),
 kok_tipi="görüş", beceri="bilgi-görüş ayırt etme"))

# 12 Tip3c varsayım · zor
S.append(q("bağlam + uzun şıklı", "zor", "Tip3c",
 "Sivas Kongresi'ne kadar Anadolu ve Rumeli'de birçok Müdafaa-i Hukuk cemiyeti ayrı ayrı çalışıyordu. Kongrede bu cemiyetler Anadolu ve Rumeli Müdafaa-i Hukuk Cemiyeti adıyla birleştirildi.\n\n"
 "<b>Cemiyetler birleştirilmeseydi aşağıdakilerden hangisinin gerçekleşmesi en olasıdır?</b>",
 ["İtilaf devletleri işgal ettikleri yerlerden hemen çekilirdi.", "İstanbul hükûmeti Temsil Heyeti'ni daha önce tanırdı.",
  "Manda yönetimi kendiliğinden kabul edilmiş olurdu.", "Millî Mücadele tek merkezden yönetilemez, bölgesel çabalar dağınık kalırdı."],
 ["Dayanaksız varsayım: İşgaller birleşmeyle ilgili değildir.", "Dayanaksız varsayım: Tanınma Amasya Görüşmeleri'yle olmuştur.", "Dayanaksız varsayım: Manda kongrelerde reddedilmiştir."],
 "Cemiyetlerin birleştirilmesiyle millî güçler tek çatı altında toplanmış ve Temsil Heyeti'nin yönetiminde birlik sağlanmıştır; birleşme olmasaydı çabalar dağınık kalırdı.", "Birleşme → tek merkez.", cevap="D",
 kok_tipi="varsayım", beceri="varsayım"))

O = [
 oy("Görselde Ankara'da halkın coşkuyla karşıladığı bir heyet canlandırılmıştır.",
    [("Görseldeki heyetin adını yazınız.", 5, "Temsil Heyeti (Heyet-i Temsiliye)."),
     ("Ankara'nın Millî Mücadele'nin merkezi olarak seçilmesinin nedenlerini açıklayınız.", 10, "Demiryolu ve telgrafla iyi bağlantısı vardı; Batı Cephesi'ne yakın ama işgal bölgelerine uzak ve güvenliydi; İstanbul'la haberleşme kolaydı.")],
    g=("ust", "V29", IST, [], 40)),
 oy("Grafikte Anadolu'daki Müdafaa-i Hukuk şubelerinin sayısındaki değişim verilmiştir (temsilî).",
    [("Grafiğe göre Mart 1920'deki şube sayısını yazınız.", 5, "100."),
     ("Şube sayısının artmasının Millî Mücadele'ye katkısını açıklayınız.", 10, "Halk her yerde örgütlendi; Temsil Heyeti'nin kararları yurdun her yerine ulaştı ve millî güçler tek çatı altında toplandı.")],
    g=("cizgi", "Müdafaa-i Hukuk şubeleri", SUB[0], SUB[1], "şube")),
 oy("Belgede Mustafa Kemal'e Samsun'a giderken verilen resmî görev talimatından bir bölüm canlandırılmıştır.",
    [("Belgedeki görevlerden birini yazınız.", 5, "Asayişi sağlamak, silahları toplatmak, izinsiz dernekleri kapattırmak (biri)."),
     ("Mustafa Kemal'in bu görevi Millî Mücadele için nasıl bir fırsata dönüştürdüğünü açıklayınız.", 10, "Geniş yetkilerle Anadolu'ya geçti; silahları toplatmak yerine halkı örgütledi, komutanlarla haberleşerek millî hareketi başlattı.")],
    g=("ust", "V08", TAL, [], 32)),
 oy("Görselde 1919'da bir kongre binası önünde toplanan halk canlandırılmıştır.",
    [("Hazırlık döneminde toplanan ulusal kongrenin adını yazınız.", 5, "Sivas Kongresi."),
     ("Kongrelerin Millî Mücadele'de millet iradesinin ortaya konması açısından önemini açıklayınız.", 10, "Halkın seçtiği temsilciler kararları birlikte aldı; mücadele padişahın değil milletin iradesine dayandırıldı.")],
    g=("ust", "V04", [], [], 40)),
]
if __name__ == "__main__": set_kaydet("5", 4, S, O, tohum=4)
