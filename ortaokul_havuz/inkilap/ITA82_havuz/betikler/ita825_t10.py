from arac import *
S = []
UYE = (["Erzurum Kongresi", "Sivas Kongresi"], [9, 16])
KIS = ("gk", "tablo_svg", ["Kişi", "1919'daki görevi"],
       [["Mustafa Kemal", "Temsil Heyeti Başkanı"], ["Ali Fuat Paşa", "Batı Anadolu Kuvâ-yı Millîye Komutanı"],
        ["Kâzım Karabekir", "15. Kolordu Komutanı"], ["Salih Paşa", "İstanbul hükûmetinin temsilcisi"]], [140, 248])

# 1 K2 istasyon · kolay
S.append(q("görselli", "kolay", "K2",
 "Görselde Temsil Heyeti'nin Aralık 1919'da geldiği Ankara istasyonu canlandırılmıştır.\n\n<b>Temsil Heyeti Ankara'ya geldikten sonra burada çıkarılan gazete aşağıdakilerden hangisidir?</b>",
 ["Hâkimiyet-i Milliye", "İrade-i Milliye", "Açıksöz", "Takvim-i Vekayi"],
 ["Yer hatası: İrade-i Milliye Sivas'ta çıkarılmıştır.", "Yer hatası: Açıksöz Kastamonu'da çıkarılmıştır.", "Dönem hatası: Takvim-i Vekayi Osmanlı'nın resmî gazetesidir."],
 "Temsil Heyeti Ankara'ya geldikten sonra 10 Ocak 1920'de Hâkimiyet-i Milliye gazetesini çıkarmıştır.", "Ankara → Hâkimiyet-i Milliye.", cevap="A",
 g=("ust", "V29", ["Ankara istasyonu, Aralık 1919 (temsilî)"], [], 40), beceri="kavram bilgisi"))

# 2 K1 öncüllü · orta
S.append(q("öncüllü", "orta", "K1",
 "Ekim 1919'daki Amasya Görüşmeleri ile ilgili şu bilgiler verilmiştir:\n\n"
 "I. İstanbul hükûmeti Temsil Heyeti'ni tanımıştır.\nII. Mebusan Meclisi'nin İstanbul dışında toplanması kabul edilmiştir.\nIII. Mebusan Meclisi bu karar doğrultusunda Ankara'da toplanmıştır.\n\n"
 "<b>Bunlardan hangileri doğrudur?</b>",
 ["Yalnız I", "I ve II", "II ve III", "I, II ve III"],
 ["Eksik değerlendirme: II de doğrudur.", "Ters bilgi: Meclis İstanbul'da toplanmıştır.", "Ters bilgi: III yanlıştır."],
 "Amasya Görüşmeleri'nde Temsil Heyeti tanınmış ve Meclis'in İstanbul dışında toplanması kabul edilmiştir; ancak bu karar uygulanmamış, Meclis İstanbul'da toplanmıştır.", "I ve II.", cevap="B",
 beceri="değerlendirme"))

# 3 K3 zaman şeridi olumsuz · orta
S.append(q("görselli", "orta", "K3",
 "Zaman şeridinde hazırlık dönemine ait bazı gelişmeler verilmiş, kesik çizgili kutu boş bırakılmıştır.\n\n<b>Aşağıdakilerden hangisi boş kutuya yazılamaz?</b>",
 ["Sivas Kongresi", "İrade-i Milliye'nin çıkarılması", "Damat Ferit hükûmetinin istifası", "Havza Genelgesi"],
 ["Yazılabilir: Sivas Kongresi Eylül 1919'dadır.", "Yazılabilir: İrade-i Milliye Eylül 1919'dadır.", "Yazılabilir: Damat Ferit Ekim 1919 başında istifa etmiştir."],
 "Boş kutu Temmuz ile Ekim 1919 (Amasya Görüşmeleri) arasındadır. Havza Genelgesi Mayıs 1919'da yayımlandığı için bu kutuya yazılamaz.", "Mayıs → aralığın dışında.", cevap="D",
 g=("ust", "V16", ["Mayıs 1919 · Samsun'a çıkış", "Haziran 1919 · Amasya Genelgesi", "Temmuz 1919 · Erzurum Kongresi", "?",
                   "Ekim 1919 · Amasya Görüşmeleri", "Aralık 1919 · Temsil Heyeti Ankara'da"], [], 28), kok_tipi="olumsuz", beceri="kronoloji"))

# 4 K4 bar · kolay
S.append(q("grafikli", "kolay", "K4",
 "Grafikte Erzurum ve Sivas kongrelerinden sonra Temsil Heyeti'nin üye sayısı verilmiştir (temsilî).\n\n<b>Grafiğe göre Sivas Kongresi'nden sonra Temsil Heyeti'nin üye sayısı kaç artmıştır?</b>",
 ["5", "6", "7", "8"],
 ["Hesap hatası: Çıkarma eksik yapılmış.", "Hesap hatası: Bir eksik alınmış.", "Hesap hatası: Bir fazla alınmış."],
 "Sivas Kongresi'nde Temsil Heyeti genişletilmiş ve bütün yurdu temsil eder hâle getirilmiştir.", "16 − 9 = 7.", cevap="C",
 g=("bar", "Temsil Heyeti üye sayısı", UYE[0], UYE[1], "üye"), beceri="hesaplama"))

# 5 K5 tablo kişiler · orta
S.append(q("görselli", "orta", "K5",
 "Tabloda 1919'da hazırlık döneminde adı geçen bazı kişiler ve görevleri verilmiştir.\n\n<b>Tablodaki bilgilere göre aşağıdakilerden hangisi söylenebilir?</b>",
 ["Millî hareketin yanında askerî komutanlar da yer almıştır.", "Tablodaki herkes Temsil Heyeti üyesidir.",
  "Salih Paşa Kuvâ-yı Millîye komutanıdır.", "Kâzım Karabekir İstanbul hükûmetini temsil etmiştir."],
 ["Tablo okuma hatası: Salih Paşa İstanbul hükûmetinin temsilcisidir.", "Tablo okuma hatası: Kuvâ-yı Millîye komutanı Ali Fuat Paşa'dır.", "Tablo okuma hatası: Kâzım Karabekir kolordu komutanıdır."],
 "Ali Fuat Paşa ve Kâzım Karabekir gibi komutanlar millî hareketi desteklemiştir.", "Komutanlar millî hareketin yanında.", cevap="A",
 g=KIS, beceri="tablo okuma"))

# 6 K6 eşleştirme tarih · kolay
S.append(q("görselli", "kolay", "K6",
 "Şemada bazı gelişmeler ve tarihleri karışık olarak verilmiştir.\n\n<b>Doğru eşleştirme aşağıdakilerden hangisidir?</b>",
 ["I-a, II-b, III-c", "I-b, II-c, III-a", "I-c, II-b, III-a", "I-b, II-a, III-c"],
 ["Kronoloji: Bütün eşleştirmeler kaymış.", "Kronoloji: Amasya Görüşmeleri ile gazete yer değiştirmiş.", "Kronoloji: Amasya Görüşmeleri ile Ankara'ya geliş yer değiştirmiş."],
 "Amasya Görüşmeleri Ekim 1919'da yapılmış, Temsil Heyeti Aralık 1919'da Ankara'ya gelmiş, Hâkimiyet-i Milliye Ocak 1920'de çıkarılmıştır.", "I-b, II-c, III-a.", cevap="B",
 g=("gk", "eslestir", [("I", "Amasya Görüşmeleri"), ("II", "Temsil Heyeti'nin Ankara'ya gelişi"), ("III", "Hâkimiyet-i Milliye'nin çıkarılması")],
    [("a", "Ocak 1920"), ("b", "Ekim 1919"), ("c", "Aralık 1919")], "Gelişme", "Tarih"),
 kok_tipi="eşleştirme", beceri="kronoloji"))

# 7 K7 iki telgrafhane · zor
S.append(q("görselli", "zor", "K7",
 "Görselde Eylül 1919'da Sivas'taki Temsil Heyeti (I) ile İstanbul hükûmeti (II) arasındaki telgraf yazışması canlandırılmıştır.\n\n<b>Bu dönemde I ve II'nin tutumları arasındaki temel fark aşağıdakilerden hangisidir?</b>",
 ["I millî iradeye dayanmayı, II ise İtilaf devletleriyle uyumu esas almıştır.", "I mandayı savunmuş, II ise tam bağımsızlığı istemiştir.",
  "I padişahı tahttan indirmeyi, II ise saltanatı korumayı amaçlamıştır.", "I İstanbul'a taşınmayı, II ise Anadolu'ya geçmeyi istemiştir."],
 ["Ters bilgi: Temsil Heyeti mandayı reddetmiştir.", "Dönem hatası: Temsil Heyeti o dönemde padişaha karşı bir amaç açıklamamıştır.", "Ters bilgi: Temsil Heyeti Ankara'ya geçmiştir."],
 "Temsil Heyeti millî iradeye dayanarak bağımsızlık mücadelesini savunmuş; Damat Ferit hükûmeti ise İtilaf devletleriyle uyumlu bir politika izleyerek millî hareketi engellemeye çalışmıştır.", "Millî irade ↔ İtilaf'la uyum.", cevap="A",
 g=("ust", "V05", ["I · Sivas", "II · İstanbul"], [], 36), kok_tipi="karşılaştırma", beceri="karşılaştırma"))

# 8 K8 merdiven · kolay
S.append(q("görselli", "kolay", "K8",
 "Merdivenin basamaklarına Temmuz–Aralık 1919 arasındaki gelişmeler oluş sırasına göre yazılmış, bir basamak boş bırakılmıştır.\n\n<b>Boş basamağa aşağıdakilerden hangisi yazılmalıdır?</b>",
 ["Havza Genelgesi", "Amasya Genelgesi", "Misakımillî'nin kabulü", "Amasya Görüşmeleri"],
 ["Kronoloji: Havza Genelgesi Mayıs 1919'dadır.", "Kronoloji: Amasya Genelgesi Haziran 1919'dadır.", "Kronoloji: Misakımillî 1920'dedir."],
 "Damat Ferit'in istifasından sonra Ekim 1919'da Amasya Görüşmeleri yapılmış, ardından Temsil Heyeti Ankara'ya gelmiştir.", "İstifa → Amasya Görüşmeleri → Ankara.", cevap="D",
 g=("ust", "V31", ["Erzurum Kongresi", "Sivas Kongresi", "Damat Ferit'in istifası", "?", "Ankara'ya geliş"], [], 32), beceri="kronoloji"))

# 9 K9 D/Y miting · orta
S.append(q("görselli", "orta", "K9",
 "Görselde 1919'da yapılan bir protesto mitingi canlandırılmıştır.\n\n"
 "I. Mitingler işgallere karşı halkın tepkisini göstermiştir.\nII. Havza Genelgesi mitinglerin yurt geneline yayılmasını istemiştir.\n"
 "III. Mitingler Sivas Kongresi'nde yasaklanmıştır.\nIV. Havza Genelgesi'nde azınlıklara saldırılması istenmiştir.\n\n"
 "<b>Yargıların doğru (D) ya da yanlış (Y) olarak işaretlenmesi aşağıdakilerden hangisidir?</b>",
 ["D - D - D - Y", "D - Y - Y - Y", "D - D - Y - Y", "D - D - Y - D"],
 ["Ters bilgi: Sivas'ta miting yasağı yoktur.", "Bilgi eksikliği: Havza Genelgesi mitingleri istemiştir.", "Ters bilgi: Azınlıklara kötü davranılmaması istenmiştir."],
 "Mitingler işgallere tepkidir ve Havza Genelgesi'yle yaygınlaşmıştır; genelgede azınlıklara kötü davranılmaması istenmiştir.", "D, D, Y, Y.", cevap="C",
 g=("ust", "V30", ["Bir protesto mitingi, 1919 (temsilî)"], [], 40), beceri="değerlendirme"))

# 10 K13 görüş · orta
S.append(q("bağlam", "orta", "K13",
 "Bir öğrenci Amasya Genelgesi hakkında bazı cümleler yazmıştır.\n\n"
 "<b>Aşağıdakilerden hangisi kanıtlanabilir bir bilgi değil, kişisel bir görüştür?</b>",
 ["Amasya Genelgesi Haziran 1919'da yayımlandı.", "Amasya Genelgesi Türk tarihinin en etkileyici belgesidir.",
  "Amasya Genelgesi'nde Sivas'ta kongre toplanacağı duyuruldu.", "Amasya Genelgesi'ni Mustafa Kemal yayımladı."],
 ["Bilgi: Tarih belgelerle kanıtlanır.", "Bilgi: Kongre çağrısı belgede yazılıdır.", "Bilgi: Genelgeyi yayımlayan bellidir."],
 "“En etkileyici belge” ifadesi kişisel bir değerlendirmedir; diğerleri belgelerle kanıtlanabilir.", "“En etkileyici” → görüş.", cevap="B",
 kok_tipi="görüş", beceri="bilgi-görüş ayırt etme"))

# 11 K12 ağaç yatay · zor
S.append(q("görselli", "zor", "K12",
 "Yukarıdaki etkinlikte Y1'den başlanarak her yargı doğru (D) ya da yanlış (Y) olarak değerlendirilip ilerlenecektir.\n\n<b>Bütün değerlendirmeleri doğru yapan öğrenci hangi çıkışa ulaşır?</b>",
 ["1", "2", "3", "4"],
 ["Kavram yanılgısı: Erzurum'a yalnız Doğu illerinden delege gelmiştir.", "Kavram yanılgısı: Erzurum'a yalnız Doğu illerinden delege gelmiş, Sivas'ta kararlar genişletilmiştir.", "Kavram yanılgısı: Sivas'ta Erzurum kararları genişletilmiştir."],
 "Hâkimiyet-i Milliye Ocak 1920'de Ankara'da çıkarılmıştır (D). Erzurum Kongresi'ne Batı Anadolu'dan delege katılmamıştır (Y). Sivas'ta Erzurum kararları bütün yurda genişletilmiştir (D).", "D → Y → D = 3.", cevap="C",
 g=("gk", "agac", ["Hâkimiyet-i Milliye Ocak 1920'de Ankara'da çıkarıldı.", "Erzurum Kongresi'ne Batı Anadolu'dan da delegeler katıldı.",
                   "Sivas Kongresi'nde Erzurum kararları bütün yurda genişletildi."]), beceri="değerlendirme"))

# 12 Tip3k karar · zor
S.append(q("bağlam + uzun şıklı", "zor", "Tip3k",
 "Temmuz 1919'da İstanbul hükûmeti, Mustafa Kemal'in görevine son vermiş ve İstanbul'a dönmesini istemiştir. Mustafa Kemal ise Anadolu'da başlattığı millî hareketi sürdürmeyi en önemli görevi saymaktadır.\n\n"
 "<b>Mustafa Kemal'in bu durumda aldığı karar aşağıdakilerden hangisidir?</b>",
 ["İstanbul'a dönerek hükûmetten yeni bir görev istemek", "Anadolu'da kalıp hükûmetin emirlerine uyarak silahları toplatmak",
  "Yurt dışına giderek mücadeleyi oradan yönetmek", "Askerlikten istifa ederek mücadeleyi bir sivil olarak sürdürmek"],
 ["Ters tutum: Bu, mücadeleyi bırakmak olurdu.", "Ters tutum: Silah toplatmak direnişi zayıflatırdı.", "Dayanaksız seçenek: Mustafa Kemal Anadolu'da kalmıştır."],
 "Mustafa Kemal 8-9 Temmuz 1919'da askerlikten istifa etmiş ve mücadeleyi bir sivil olarak sürdürmüştür.", "İstifa → sivil mücadele.", cevap="D",
 kok_tipi="karar", beceri="karar verme"))

O = [
 oy("Görselde 1919'da Ankara tren istasyonu önündeki halk canlandırılmıştır.",
    [("Temsil Heyeti'nin Ankara'dan önce bulunduğu şehri yazınız.", 5, "Sivas."),
     ("Ankara'nın Millî Mücadele'nin merkezi olmasının sonraki yıllardaki önemini açıklayınız.", 10, "TBMM Ankara'da açıldı, Millî Mücadele buradan yönetildi; Cumhuriyet'in ilanından önce Ankara başkent yapıldı.")],
    g=("ust", "V06", [], [], 40)),
 oy("Grafikte Erzurum ve Sivas kongrelerinden sonra Temsil Heyeti'nin üye sayısı verilmiştir (temsilî).",
    [("Temsil Heyeti'nin başkanını yazınız.", 5, "Mustafa Kemal."),
     ("Temsil Heyeti'nin Sivas Kongresi'nden sonra bir hükûmet gibi çalışmasını örneklerle açıklayınız.", 10, "İstanbul hükûmetiyle haberleşmeyi keserek onu düşürdü, komutan atadı (Ali Fuat Paşa), gazete çıkardı ve İstanbul hükûmetiyle görüşme yaptı.")],
    g=("bar", "Temsil Heyeti üye sayısı", UYE[0], UYE[1], "üye")),
 oy("Belgede Mustafa Kemal'e Samsun'a giderken verilen görev talimatından bir bölüm canlandırılmıştır.",
    [("Mustafa Kemal'in askerlikten istifa ettiği ayı ve yılı yazınız.", 5, "Temmuz 1919."),
     ("Mustafa Kemal'in resmî görevini kullanarak Millî Mücadele'yi nasıl başlattığını açıklayınız.", 10, "Görevin sağladığı yetkiyle komutanlarla ve sivil yöneticilerle haberleşti, genelgeler yayımladı, halkı ve orduyu örgütledi.")],
    g=("ust", "V08", ["9. ORDU MÜFETTİŞLİĞİ GÖREV TALİMATI (temsilî)",
                      "Müfettiş, bölgede asayişi sağlayacak, halkın elindeki silah ve cephaneyi toplatacak, izinsiz kurulan dernekleri kapattıracaktır."], [], 32)),
]
if __name__ == "__main__": set_kaydet("5", 10, S, O, tohum=10)
