from arac import *
S = []
SUR = (["Samsun", "Havza", "Amasya", "Erzurum", "Sivas"], [6, 18, 14, 56, 108])
VAP = ["Karadeniz, 19 Mayıs 1919 (temsilî)"]
GZT = ["İRADE-İ MİLLİYE", "Sivas, Eylül 1919 (temsilî)", ""]

# 1 K2 vapur · kolay
S.append(q("görselli", "kolay", "K2",
 "Görselde Mustafa Kemal'i Samsun'a götüren vapur canlandırılmıştır.\n\n<b>Mustafa Kemal'in Samsun'a çıktığı 19 Mayıs 1919 tarihi aşağıdakilerden hangisinin başlangıcı kabul edilir?</b>",
 ["Millî Mücadele'nin", "Birinci Dünya Savaşı'nın", "Mondros Ateşkes Antlaşması'nın", "Kuvâ-yı Millîye'nin dağıtılmasının"],
 ["Kronoloji: Birinci Dünya Savaşı 1914'te başlamıştır.", "Kronoloji: Mondros 1918'de imzalanmıştır.", "Ters bilgi: Kuvâ-yı Millîye bu tarihte dağıtılmamıştır."],
 "Mustafa Kemal'in 19 Mayıs 1919'da Samsun'a çıkışı Millî Mücadele'nin başlangıcı kabul edilir.", "19 Mayıs → Millî Mücadele.", cevap="A",
 g=("ust", "V25", VAP, [], 40), beceri="kavram bilgisi"))

# 2 K1 öncüllü · orta
S.append(q("öncüllü", "orta", "K1",
 "Erzurum Kongresi'nde alındığı ileri sürülen bazı kararlar şunlardır:\n\n"
 "I. Millî sınırlar içinde vatan bir bütündür, parçalanamaz.\nII. Manda ve himaye kabul edilemez.\nIII. Mebusan Meclisi hemen toplanmalıdır.\n\n"
 "<b>Bunlardan hangileri Erzurum Kongresi kararları arasında yer alır?</b>",
 ["Yalnız I", "I ve II", "II ve III", "I, II ve III"],
 ["Eksik değerlendirme: Manda ve Meclis kararları da Erzurum'da alınmıştır.", "Eksik değerlendirme: Mebusan Meclisi kararı da Erzurum'dadır.", "Eksik değerlendirme: Vatanın bütünlüğü de Erzurum kararıdır."],
 "Erzurum Kongresi'nde vatanın bütünlüğü, manda ve himayenin reddi ve Mebusan Meclisi'nin hemen toplanması kararlaştırılmıştır.", "I, II ve III.", cevap="D",
 beceri="değerlendirme"))

# 3 K3 ıraksak · orta
S.append(q("görselli", "orta", "K3",
 "Şemada Sivas Kongresi'nin bazı sonuçları verilmiş, bir kutu boş bırakılmıştır.\n\n<b>Boş kutuya aşağıdakilerden hangisi yazılamaz?</b>",
 ["Temsil Heyeti bütün yurdu temsil eder hâle geldi.", "Temsil Heyeti ilk kez seçildi.",
  "Ali Fuat Paşa Batı Anadolu Kuvâ-yı Millîye Komutanı oldu.", "Damat Ferit hükûmeti istifa etmek zorunda kaldı."],
 ["Gerçek sonuç: Temsil Heyeti genişletilmiştir.", "Gerçek sonuç: Ali Fuat Paşa bu göreve getirilmiştir.", "Gerçek sonuç: Haberleşmenin kesilmesiyle hükûmet düşmüştür."],
 "Temsil Heyeti ilk kez Erzurum Kongresi'nde seçilmiş, Sivas'ta genişletilmiştir.", "İlk seçim → Erzurum.", cevap="B",
 g=("ust", "V18", ["Sivas Kongresi (Eylül 1919)", "Cemiyetler birleştirildi.", "Manda kesin olarak reddedildi.", "İrade-i Milliye çıkarıldı.", "?"], [], 32),
 kok_tipi="olumsuz", beceri="neden-sonuç"))

# 4 K4 bar · orta
S.append(q("grafikli", "orta", "K4",
 "Grafikte Mustafa Kemal'in 1919'da bazı şehirlerde kaldığı yaklaşık süreler gün olarak verilmiştir.\n\n<b>Grafiğe göre Mustafa Kemal Havza ve Amasya'da toplam yaklaşık kaç gün kalmıştır?</b>",
 ["24", "28", "32", "36"],
 ["Hesap hatası: Samsun ile Havza toplanmış.", "Hesap hatası: Amasya iki kez alınmış.", "Hesap hatası: Havza iki kez alınmış."],
 "Mustafa Kemal Havza'da protesto genelgesini, Amasya'da ise Millî Mücadele'nin yol haritasını çizen genelgeyi yayımlamıştır.", "18 + 14 = 32.", cevap="C",
 g=("bar", "Şehirlerde kalma süresi", SUR[0], SUR[1], "gün"), beceri="hesaplama"))

# 5 K5 tablo gazeteler · kolay
S.append(q("görselli", "kolay", "K5",
 "Tabloda hazırlık döneminde Temsil Heyeti'nin bulunduğu şehirlerde çıkarılan iki gazete verilmiştir.\n\n<b>Tablodaki gazetelerin adlarında ortak olarak vurgulanan kavram aşağıdakilerden hangisidir?</b>",
 ["Millî irade ve egemenlik", "Saltanat", "Manda", "Hilafet"],
 ["Kavram hatası: Gazete adlarında saltanat geçmez.", "Kavram hatası: Manda reddedilmiştir.", "Kavram hatası: Gazete adlarında hilafet geçmez."],
 "İrade-i Milliye “millî irade”, Hâkimiyet-i Milliye “millî egemenlik” demektir; iki ad da milletin iradesini vurgular.", "Milliye → millî irade, egemenlik.", cevap="A",
 g=("gk", "tablo_svg", ["Gazete", "Çıkarıldığı yer", "Tarih"], [["İrade-i Milliye", "Sivas", "Eylül 1919"], ["Hâkimiyet-i Milliye", "Ankara", "Ocak 1920"]], [150, 130, 108]),
 beceri="tablo okuma"))

# 6 K6 eşleştirme kavram · kolay
S.append(q("görselli", "kolay", "K6",
 "Şemada hazırlık dönemine ait bazı kavramlar ve açıklamaları karışık olarak verilmiştir.\n\n<b>Doğru eşleştirme aşağıdakilerden hangisidir?</b>",
 ["I-a, II-b, III-c", "I-b, II-a, III-c", "I-b, II-c, III-a", "I-c, II-a, III-b"],
 ["Karıştırılan kavram: Temsil Heyeti ile manda yer değiştirmiş.", "Karıştırılan kavram: Manda ile genelge yer değiştirmiş.", "Karıştırılan kavram: Bütün eşleştirmeler kaymış."],
 "Temsil Heyeti kongrelerde seçilen yürütme kurulu, manda bir devletin büyük bir devletin yönetimine girmesi, genelge ilgililere gönderilen yazılı bildiridir.", "I-b, II-c, III-a.", cevap="C",
 g=("gk", "eslestir", [("I", "Temsil Heyeti"), ("II", "Manda"), ("III", "Genelge")],
    [("a", "Bir merkezden ilgililere gönderilen yazılı bildiri"), ("b", "Kongrelerde seçilen yürütme kurulu"), ("c", "Bir devletin büyük bir devletin yönetimine girmesi")], "Kavram", "Açıklama"),
 kok_tipi="eşleştirme", beceri="kavram bilgisi"))

# 7 K7 venn · orta
S.append(q("görselli", "orta", "K7",
 "Venn şemasında Erzurum ve Sivas kongrelerine ait bazı özellikler verilmiş, ortak alan boş bırakılmıştır.\n\n<b>Ortak alana aşağıdakilerden hangisi yazılabilir?</b>",
 ["Cemiyetlerin birleştirilmesi", "Manda ve himayenin reddedilmesi", "Yalnız Doğu illerinden delege katılması", "İrade-i Milliye gazetesinin çıkarılması"],
 ["Yalnız Sivas: Cemiyetler Sivas'ta birleştirilmiştir.", "Yalnız Erzurum: Sivas'a her yerden delege gelmiştir.", "Yalnız Sivas: Gazete Sivas'ta çıkarılmıştır."],
 "Manda ve himaye hem Erzurum'da hem Sivas'ta reddedilmiştir.", "Ortak → mandanın reddi.", cevap="B",
 g=("gk", "venn", "Erzurum Kongresi", "Sivas Kongresi", ["Bölgesel toplanış", "Temsil Heyeti seçildi"], ["?"], ["Cemiyetler birleşti", "İrade-i Milliye"]),
 kok_tipi="karşılaştırma", beceri="karşılaştırma"))

# 8 K8 zaman şeridi · kolay
S.append(q("görselli", "kolay", "K8",
 "Zaman şeridinde hazırlık dönemine ait bazı gelişmeler verilmiş, kesik çizgili kutu boş bırakılmıştır.\n\n<b>Boş kutuya aşağıdakilerden hangisi yazılmalıdır?</b>",
 ["Mart 1920 · İstanbul'un resmen işgali", "Nisan 1920 · TBMM'nin açılışı", "Ocak 1920 · Misakımillî'nin kabulü", "Eylül 1919 · Sivas Kongresi"],
 ["Kronoloji: İstanbul'un resmen işgali Aralık 1919'dan sonradır.", "Kronoloji: TBMM 1920'de açılmıştır.", "Kronoloji: Misakımillî Aralık 1919'dan sonradır."],
 "Erzurum Kongresi'nden (Temmuz 1919) sonra Eylül 1919'da Sivas Kongresi toplanmış, ardından Temsil Heyeti Aralık 1919'da Ankara'ya gelmiştir.", "Temmuz → Eylül → Aralık.", cevap="D",
 g=("ust", "V32", ["Mayıs 1919 · Samsun'a çıkış", "Mayıs 1919 · Havza Genelgesi", "Haziran 1919 · Amasya Genelgesi", "Temmuz 1919 · Erzurum Kongresi",
                   "?", "Aralık 1919 · Temsil Heyeti Ankara'da"], [], 28), beceri="kronoloji"))

# 9 K9 D/Y miting · orta
S.append(q("görselli", "orta", "K9",
 "Görselde Havza Genelgesi'nden sonra bir şehirde yapılan protesto mitingi canlandırılmıştır.\n\n"
 "I. Mitingler işgalleri protesto etmek için yapılmıştır.\nII. Mitinglerle halkın millî bilinci güçlenmiştir.\n"
 "III. Mitingler İtilaf devletlerinin isteğiyle düzenlenmiştir.\nIV. Havza Genelgesi'nden sonra İstanbul hükûmeti, İtilaf devletlerinin baskısıyla Mustafa Kemal'i İstanbul'a geri çağırmıştır.\n\n"
 "<b>Yargıların doğru (D) ya da yanlış (Y) olarak işaretlenmesi aşağıdakilerden hangisidir?</b>",
 ["D - D - Y - D", "D - D - D - D", "D - Y - Y - D", "D - D - Y - Y"],
 ["Ters bilgi: Mitingler İtilaf devletlerine karşıdır.", "Bilgi eksikliği: Mitingler millî bilinci güçlendirmiştir.", "Bilgi eksikliği: Mustafa Kemal İstanbul'a geri çağrılmıştır."],
 "Havza Genelgesi'yle yapılan mitingler işgalleri protesto etmiş ve millî bilinci güçlendirmiştir; İngilizlerin baskısıyla Mustafa Kemal İstanbul'a geri çağrılmıştır.", "D, D, Y, D.", cevap="A",
 g=("ust", "V30", ["Bir protesto mitingi, 1919 (temsilî)"], [], 40), beceri="değerlendirme"))

# 10 K10 kartlar4 · orta
S.append(q("görselli", "orta", "K10",
 "Numaralı kartlara Amasya Görüşmeleri ile ilgili bilgiler yazılmıştır.\n\n<b>Hangi numaralı karttaki bilgi yanlıştır?</b>",
 ["1", "2", "3", "4"],
 ["Doğru kart: Görüşmeler Ekim 1919'dadır.", "Doğru kart: Salih Paşa İstanbul hükûmetini temsil etmiştir.", "Doğru kart: İstanbul hükûmeti Temsil Heyeti'ni tanımıştır."],
 "Görüşmelerde Mebusan Meclisi'nin İstanbul dışında toplanması kabul edilmiş, ancak bu karar uygulanmamış ve Meclis İstanbul'da toplanmıştır.", "4. kart yanlış.", cevap="D",
 g=("ust", "V33", ["Ekim 1919'da yapıldı.", "İstanbul hükûmetini Salih Paşa temsil etti.", "İstanbul hükûmeti Temsil Heyeti'ni tanıdı.",
                   "Mebusan Meclisi Ankara'da toplandı."], [], 32, kart_ek(4)), kok_tipi="hata", beceri="hata bulma"))

# 11 H1 gazete · zor
S.append(q("görselli", "zor", "H1",
 "Görselde Sivas Kongresi sırasında çıkarılan bir gazetenin ilk sayfası canlandırılmıştır.\n\n<b>Bu gazetenin çıkarılmasıyla aşağıdakilerden hangisinin amaçlandığı söylenebilir?</b>",
 ["İstanbul hükûmetinin görüşlerini yaymak", "Manda yönetimini halka tanıtmak",
  "Millî Mücadele'nin amaç ve kararlarını halka duyurmak", "İtilaf devletleriyle anlaşma zemini aramak"],
 ["Ters yorum: Gazete millî hareketin yayın organıdır.", "Ters yorum: Sivas'ta manda reddedilmiştir.", "Ters yorum: Amaç halkı bilgilendirmektir."],
 "İrade-i Milliye, Sivas Kongresi kararlarını ve Millî Mücadele'nin amaçlarını halka duyurmak için çıkarılmıştır.", "Gazete → halkı bilgilendirme.", cevap="C",
 g=("ust", "V35", GZT, [], 34), kok_tipi="kaynak", beceri="kaynak yorumlama"))

# 12 K12 ağaç · zor
S.append(q("görselli", "zor", "K12",
 "Yukarıdaki ağaçta en üstteki kutudan başlanarak her kutudaki yargı doğru ise “D”, yanlış ise “Y” yolundan ilerlenecektir.\n\n<b>Bütün yargıları doğru değerlendiren öğrenci hangi çıkışa ulaşır?</b>",
 ["1", "2", "3", "4"],
 ["Kavram yanılgısı: Sivas'ta manda reddedilmiş, Temsil Heyeti 1919'da Ankara'ya gelmiştir.", "Kavram yanılgısı: Sivas'ta manda reddedilmiştir.", "Kavram yanılgısı: Temsil Heyeti Aralık 1919'da Ankara'ya gelmiştir."],
 "Erzurum Kongresi Doğu illerinin temsilcileriyle toplanmıştır (D). Sivas Kongresi'nde manda kabul edilmemiştir (Y). Temsil Heyeti Aralık 1919'da Ankara'ya gelmiştir (D).", "D → Y → D = 3.", cevap="C",
 g=("ust", "V13", ["Erzurum Kongresi Doğu illerinin temsilcileriyle toplandı.", "Sivas Kongresi'nde manda kabul edildi.", "Erzurum Kongresi İstanbul'da toplandı.",
                   "Amasya Genelgesi Havza Genelgesi'nden önce yayımlandı.", "Temsil Heyeti Aralık 1919'da Ankara'ya geldi.",
                   "Havza Genelgesi'nde mitingler istendi.", "İrade-i Milliye Sivas'ta çıkarıldı."], [], 30, agac_ek()),
 beceri="değerlendirme"))

# 13 Tip3d düzeltme · zor
S.append(q("bağlam + uzun şıklı", "zor", "Tip3d",
 "Bir öğrenci defterine şu cümleyi yazmıştır: “Ekim 1919'daki Amasya Görüşmeleri'nde İstanbul hükûmeti Kuvâ-yı Millîye birliklerini dağıtma kararı almıştır.”\n\n<b>Bu cümle aşağıdakilerden hangisi biçiminde düzeltilmelidir?</b>",
 ["Amasya Görüşmeleri'nde İstanbul hükûmeti manda yönetimini kabul ettiğini açıklamıştır.",
  "Amasya Görüşmeleri'nde İstanbul hükûmeti Temsil Heyeti'ni ve Sivas Kongresi kararlarını tanımıştır.",
  "Amasya Görüşmeleri'nde TBMM'nin Ankara'da açılması kararlaştırılmıştır.",
  "Amasya Görüşmeleri'nde Mustafa Kemal 9. Ordu Müfettişliğine geri dönmüştür."],
 ["Yanlış düzeltme: Manda kabul edilmemiştir.", "Yanlış düzeltme: TBMM kararı İstanbul'un işgalinden sonradır.", "Yanlış düzeltme: Mustafa Kemal askerlikten istifa etmişti."],
 "Amasya Görüşmeleri'nde İstanbul hükûmeti Temsil Heyeti'ni hukuken tanımış, böylece Sivas Kongresi kararlarını da kabul etmiş olmuştur.", "Amasya Görüşmeleri → Temsil Heyeti'nin tanınması.", cevap="B",
 kok_tipi="düzeltme", beceri="düzeltme"))

O = [
 oy("Görselde Mustafa Kemal'i Samsun'a götüren vapur canlandırılmıştır.",
    [("Mustafa Kemal'in Samsun'a çıkış tarihinin bugün hangi bayram olarak kutlandığını yazınız.", 5, "19 Mayıs Atatürk'ü Anma, Gençlik ve Spor Bayramı."),
     ("Mustafa Kemal'in mücadeleyi başlatmak için Anadolu'ya geçmeyi seçmesinin nedenlerini açıklayınız.", 10, "İstanbul İtilaf devletlerinin denetimindeydi; Anadolu'da halkı örgütleyebilir, ordunun dağıtılmamış birliklerinden destek alabilirdi.")],
    g=("ust", "V25", VAP, [], 40)),
 oy("Grafikte Mustafa Kemal'in 1919'da bazı şehirlerde kaldığı yaklaşık süreler gün olarak verilmiştir.",
    [("Grafiğe göre en uzun kalınan şehri yazınız.", 5, "Sivas (yaklaşık 108 gün)."),
     ("Sivas'ta uzun süre kalınmasının hazırlık dönemindeki önemini açıklayınız.", 10, "Sivas Kongresi toplandı, cemiyetler birleştirildi; Temsil Heyeti Sivas'tan bütün yurdu yönetti ve İstanbul hükûmetiyle mücadele etti.")],
    g=("bar", "Şehirlerde kalma süresi", SUR[0], SUR[1], "gün")),
 oy("Görselde Sivas Kongresi sırasında çıkarılan bir gazetenin ilk sayfası canlandırılmıştır.",
    [("Gazetenin adının günümüz Türkçesindeki anlamını yazınız.", 5, "Millî irade."),
     ("Hazırlık döneminde basının önemini açıklayınız.", 10, "Kongre kararlarını ve Millî Mücadele'nin amacını halka ulaştırdı; İstanbul basınının olumsuz yayınlarına karşı halkı doğru bilgilendirdi.")],
    g=("ust", "V35", GZT, [], 34)),
 oy("Görselde Haziran 1919'da Amasya'da bir gece hazırlanan genelge kâğıtları canlandırılmıştır.",
    [("Bu genelgede toplanacağı duyurulan millî kongrenin yerini yazınız.", 5, "Sivas."),
     ("Genelgede delegelerin kimliklerini gizleyerek yola çıkmalarının istenmesinin nedenini açıklayınız.", 10, "İstanbul hükûmeti ve İtilaf devletleri kongreyi engellemek isteyebilirdi; delegelerin yolda yakalanmasının önüne geçilmek istendi.")],
    g=("ust", "V07", [], [], 40)),
]
if __name__ == "__main__": set_kaydet("5", 3, S, O, tohum=3)
