from arac import *
S = []
DLG = (["Erzurum", "Trabzon", "Sivas", "Van", "Bitlis"], [18, 12, 8, 6, 6])
KRR = ("gk", "tablo_svg", ["Erzurum Kongresi kararı", "İlişkili ilke"],
       [["Millî sınırlar içinde vatan bir bütündür.", "Vatanın bütünlüğü"], ["Manda ve himaye kabul edilemez.", "Tam bağımsızlık"],
        ["Kuvâ-yı Millîye'yi etken, millî iradeyi hâkim kılmak esastır.", "Millî egemenlik"]], [250, 138])
ERZ = ["Erzurum Kongresi, Temmuz 1919 (temsilî)"]

# 1 K2 istasyon · kolay
S.append(q("görselli", "kolay", "K2",
 "Görselde 1919'da Ankara tren istasyonu önünde bekleyen halk canlandırılmıştır.\n\n<b>Görseldeki yapı, Ankara'nın Temsil Heyeti merkezi olarak seçilmesinde etkili olan hangi özelliği yansıtır?</b>",
 ["Demiryolu bağlantısının olması", "Bir liman şehri olması", "Osmanlı başkenti olması", "İtilaf devletlerinin denetiminde bulunması"],
 ["Ters bilgi: Ankara liman şehri değildir.", "Ters bilgi: Başkent İstanbul'dur.", "Ters bilgi: Ankara işgal altında değildi."],
 "Ankara demiryoluyla İstanbul'a ve Batı Cephesi'ne bağlıydı; bu, haberleşme ve ulaşım için önemliydi.", "İstasyon → demiryolu.", cevap="A",
 g=("ust", "V06", [], [], 40), beceri="görsel okuma"))

# 2 K1 öncüllü · orta
S.append(q("öncüllü", "orta", "K1",
 "Havza Genelgesi'nden sonra yaşanan bazı gelişmeler şunlardır:\n\n"
 "I. İşgalleri protesto eden mitingler yurdun birçok yerine yayıldı.\nII. İstanbul hükûmeti genelgeyi destekleyen bir bildiri yayımladı.\nIII. Mustafa Kemal İstanbul'a geri çağrıldı.\n\n"
 "<b>Bunlardan hangileri doğrudur?</b>",
 ["Yalnız I", "I ve II", "I ve III", "II ve III"],
 ["Eksik değerlendirme: Mustafa Kemal geri çağrılmıştır.", "Ters bilgi: İstanbul hükûmeti genelgeyi desteklemedi.", "Ters bilgi: II yanlıştır."],
 "Havza Genelgesi'yle mitingler yayılmış, İngilizlerin baskısıyla İstanbul hükûmeti Mustafa Kemal'i geri çağırmıştır.", "I ve III.", cevap="C",
 beceri="neden-sonuç"))

# 3 K3 kongre haritası · orta
S.append(q("görselli", "orta", "K3",
 "Haritada hazırlık döneminde toplanan iki kongrenin yeri numaralarla gösterilmiştir (1 Erzurum, 2 Sivas).\n\n<b>Aşağıdakilerden hangisi 1 numaralı yerde toplanan kongrenin kararlarından biri değildir?</b>",
 ["Manda ve himayenin kabul edilmemesi", "Temsil Heyeti'nin seçilmesi", "Mebusan Meclisi'nin hemen toplanması", "Bütün cemiyetlerin tek çatıda birleştirilmesi"],
 ["Erzurum kararı: Manda reddedilmiştir.", "Erzurum kararı: Temsil Heyeti seçilmiştir.", "Erzurum kararı: Meclis'in toplanması istenmiştir."],
 "Cemiyetler 2 numaralı yerde, Sivas Kongresi'nde birleştirilmiştir.", "Birleşme → Sivas.", cevap="D",
 g=("ust", "V22", [], ["1", "2"], 44), kok_tipi="olumsuz", beceri="harita okuma"))

# 4 K4 bar yüzde · kolay
S.append(q("grafikli", "kolay", "K4",
 "Grafikte Erzurum Kongresi'ne katılan delegelerin geldikleri illere göre dağılımı verilmiştir (temsilî).\n\n<b>Grafiğe göre delegelerin yüzde kaçı Erzurum ve Trabzon'dan gelmiştir?</b>",
 ["50", "55", "60", "65"],
 ["Hesap hatası: Toplam yanlış alınmış.", "Hesap hatası: Erzurum ile Sivas toplanmış.", "Hesap hatası: Fazladan bir il eklenmiş."],
 "Toplam delege 18 + 12 + 8 + 6 + 6 = 50'dir. Kongre Doğu illerinin temsilcileriyle toplandığı için bölgeseldir.", "30 ÷ 50 = %60.", cevap="C",
 g=("bar", "Erzurum Kongresi delegeleri", DLG[0], DLG[1], "delege"), beceri="hesaplama"))

# 5 K5 tablo ilkeler · orta
S.append(q("görselli", "orta", "K5",
 "Tabloda Erzurum Kongresi'nin bazı kararları ve ilişkili oldukları ilkeler verilmiştir.\n\n<b>Tablodaki bilgilere göre aşağıdakilerden hangisi söylenebilir?</b>",
 ["Kongrede padişahın yetkileri artırılmıştır.", "Kongre kararlarında bağımsızlık ve millî egemenlik birlikte vurgulanmıştır.",
  "Kongrede bir büyük devletin yardımı istenmiştir.", "Kongre kararları yalnızca Doğu illerini ilgilendirmiştir."],
 ["Tablo okuma hatası: Tabloda padişahtan söz edilmez.", "Tablo okuma hatası: Manda reddedilmiştir.", "Tablo okuma hatası: Vatanın bütünlüğü bütün yurdu ilgilendirir."],
 "Kararlarda tam bağımsızlık (mandanın reddi), millî egemenlik (millî irade) ve vatanın bütünlüğü birlikte vurgulanmıştır.", "Bağımsızlık + egemenlik.", cevap="B",
 g=KRR, beceri="tablo okuma"))

# 6 K6 eşleştirme 3+4 · kolay
S.append(q("görselli", "kolay", "K6",
 "Şemanın sol sütununda hazırlık dönemine ait bazı gelişmeler, sağ sütununda bunlarla ilgili bilgiler verilmiştir. Sağ sütundaki bilgilerden biri fazladır.\n\n<b>Doğru eşleştirme aşağıdakilerden hangisidir?</b>",
 ["1-c, 2-a, 3-b", "1-a, 2-c, 3-b", "1-c, 2-b, 3-a", "1-d, 2-a, 3-b"],
 ["Karıştırılan gelişme: Amasya Genelgesi ile Erzurum Kongresi yer değiştirmiş.", "Karıştırılan gelişme: Erzurum ile Sivas yer değiştirmiş.", "Kronoloji: TBMM 1920'de açılmıştır."],
 "Amasya Genelgesi'nde kurtuluşun millet eliyle olacağı açıklanmış, Erzurum'da Temsil Heyeti seçilmiş, Sivas'ta cemiyetler birleştirilmiştir.", "1-c, 2-a, 3-b.", cevap="A",
 g=("ust", "V34", ["Amasya Genelgesi", "Erzurum Kongresi", "Sivas Kongresi", "Temsil Heyeti ilk kez seçildi.", "Cemiyetler birleştirildi.",
                   "Kurtuluşun millet eliyle olacağı açıklandı.", "TBMM açıldı."], [], 30, eslestir_ek(3, 4)),
 kok_tipi="eşleştirme", beceri="kavram bilgisi"))

# 7 K7 sıralama · kolay
S.append(q("bağlam", "kolay", "K7",
 "Aşağıda 1919 yılına ait bazı gelişmeler verilmiştir:\n\nI. Amasya Görüşmeleri\nII. Sivas Kongresi\nIII. Temsil Heyeti'nin Ankara'ya gelişi\nIV. Erzurum Kongresi\n\n"
 "<b>Bu gelişmelerin oluş sırası aşağıdakilerden hangisidir?</b>",
 ["IV - I - II - III", "IV - II - I - III", "II - IV - I - III", "IV - II - III - I"],
 ["Kronoloji: Amasya Görüşmeleri Sivas'tan sonradır.", "Kronoloji: Erzurum Sivas'tan öncedir.", "Kronoloji: Ankara'ya geliş en sondadır."],
 "Erzurum (Temmuz–Ağustos), Sivas (Eylül), Amasya Görüşmeleri (Ekim), Temsil Heyeti'nin Ankara'ya gelişi (Aralık 1919).", "IV → II → I → III.", cevap="B",
 kok_tipi="sıralama", beceri="kronoloji"))

# 8 K8 kavram haritası · orta
S.append(q("görselli", "orta", "K8",
 "Kavram haritasının merkezine “Erzurum Kongresi” yazılmış, dallardan biri boş bırakılmıştır.\n\n<b>Boş dala aşağıdakilerden hangisi yazılabilir?</b>",
 ["Cemiyetler birleştirildi.", "İrade-i Milliye çıkarıldı.", "Saltanat kaldırıldı.", "Azınlıklara ayrıcalık verilmeyecek."],
 ["Karıştırılan kongre: Cemiyetler Sivas'ta birleştirilmiştir.", "Karıştırılan kongre: İrade-i Milliye Sivas'ta çıkarılmıştır.", "Kronoloji: Saltanat 1922'de kaldırılmıştır."],
 "Erzurum Kongresi'nde Hristiyan azınlıklara siyasi egemenliği ve toplumsal dengeyi bozacak ayrıcalıklar verilmeyeceği kararlaştırılmıştır.", "Azınlık kararı → Erzurum.", cevap="D",
 g=("ust", "V17", ["Vatan bir bütündür.", "Manda reddedildi.", "Temsil Heyeti seçildi.", "Meclis hemen toplanmalı.", "?", "Erzurum Kongresi"], [], 30),
 beceri="sınıflama"))

# 9 K9 D/Y harita · zor
S.append(q("görselli", "zor", "K9",
 "Haritada bazı yerler numaralarla gösterilmiştir (1 İstanbul, 2 Samsun, 3 Trabzon, 4 Amasya, 5 Erzurum, 6 Sivas, 7 Ankara).\n\n"
 "I. 4 numaralı yerde İstanbul hükûmetinin temsilcisiyle görüşmeler yapılmıştır.\nII. 3 numaralı yerde ulusal bir kongre toplanmıştır.\n"
 "III. 7 numaralı yere Temsil Heyeti Aralık 1919'da gelmiştir.\nIV. 1 numaralı şehirde Ocak 1920'de Mebusan Meclisi toplanmıştır.\n\n"
 "<b>Yargıların doğru (D) ya da yanlış (Y) olarak işaretlenmesi aşağıdakilerden hangisidir?</b>",
 ["D - D - D - D", "D - Y - D - D", "D - Y - Y - D", "Y - Y - D - D"],
 ["Kavram yanılgısı: Trabzon'da ulusal kongre toplanmamıştır.", "Kronoloji: Temsil Heyeti Aralık 1919'da Ankara'ya gelmiştir.", "Bilgi eksikliği: Amasya Görüşmeleri Amasya'da yapılmıştır."],
 "Amasya'da Salih Paşa ile görüşülmüş, Temsil Heyeti Aralık 1919'da Ankara'ya gelmiş, Mebusan Meclisi Ocak 1920'de İstanbul'da toplanmıştır; Trabzon'da ulusal kongre yapılmamıştır.", "D, Y, D, D.", cevap="B",
 g=("ust", "V21", [], [str(i) for i in range(1, 8)], 40), beceri="harita okuma"))

# 10 K10 kongre notları · orta
S.append(q("görselli", "orta", "K10",
 "Görselde Temmuz 1919'da toplanan bir kongre canlandırılmıştır. Bir öğrenci bu kongreyle ilgili şu notları almıştır:\n\n"
 "(I) Kongre Doğu illerinin temsilcileriyle toplandı. (II) Mustafa Kemal kongreye başkan seçildi. "
 "(III) Kongrede İrade-i Milliye gazetesi çıkarıldı. (IV) Kongrede Temsil Heyeti seçildi.\n\n"
 "<b>Öğrencinin notlarındaki numaralı cümlelerden hangisi yanlıştır?</b>",
 ["I", "II", "III", "IV"],
 ["Doğru not: Erzurum Kongresi Doğu illerinin temsilcileriyle toplanmıştır.", "Doğru not: Mustafa Kemal başkan seçilmiştir.", "Doğru not: Temsil Heyeti Erzurum'da seçilmiştir."],
 "İrade-i Milliye gazetesi Erzurum'da değil, Sivas Kongresi sırasında Sivas'ta çıkarılmıştır.", "III yanlış.", cevap="C",
 g=("ust", "V27", ERZ, [], 40), kok_tipi="hata", beceri="hata bulma"))

# 11 K12 ağaç yatay · zor
S.append(q("görselli", "zor", "K12",
 "Yukarıdaki etkinlikte Y1'den başlanarak her yargı doğru (D) ya da yanlış (Y) olarak değerlendirilip ilerlenecektir.\n\n<b>Bütün değerlendirmeleri doğru yapan öğrenci hangi çıkışa ulaşır?</b>",
 ["2", "4", "6", "8"],
 ["Kavram yanılgısı: Damat Ferit Sivas'tan sonra istifa etmiştir.", "Kavram yanılgısı: Ali Galip kongreyi engellemek istemiştir.", "Kavram yanılgısı: Ali Galip ve Damat Ferit yargıları doğrudur."],
 "Ali Galip Sivas Kongresi'ni engellemek istemiştir (D). Damat Ferit hükûmeti Sivas Kongresi'nden sonra istifa etmiştir (D). Amasya Görüşmeleri Sivas Kongresi'nden sonra yapılmıştır (Y).", "D → D → Y = 2.", cevap="A",
 g=("gk", "agac", ["Ali Galip, Sivas Kongresi'ni engellemek istedi.", "Damat Ferit hükûmeti Sivas Kongresi'nden sonra istifa etti.",
                   "Amasya Görüşmeleri Sivas Kongresi'nden önce yapıldı."]), beceri="değerlendirme"))

# 12 H1 eski belge · zor
S.append(q("bağlam + uzun şıklı", "zor", "H1",
 "Belgede Erzurum Kongresi kararlarından bir bölüm verilmiştir.\n\n<b>Bu bölümde aşağıdakilerden hangisi vurgulanmıştır?</b>",
 ["Saltanatın kaldırılması ve yeni bir devlet kurulması gerektiği", "Bir büyük devletin mandasının kabul edileceği",
  "İstanbul hükûmetinin vatanı savunmada tek yetkili olduğu", "Vatanın bölünmez bir bütün olduğu ve millet tarafından topyekûn savunulacağı"],
 ["Kronoloji: Saltanat 1922'de kaldırılmıştır.", "Ters yorum: Kongrede manda reddedilmiştir.", "Ters yorum: Belgede savunmayı millet yapacaktır."],
 "Belgede vatanın millî sınırlar içinde bütün olduğu ve her türlü işgale karşı milletin birlikte savunacağı belirtilmiştir.", "Bütünlük + topyekûn savunma.", cevap="D",
 g=("ust", "V09", ["“Millî sınırlar içinde vatan bir bütündür, parçalanamaz. Her türlü yabancı işgal ve müdahalesine karşı millet topyekûn savunma ve direnme yapacaktır.” (Erzurum Kongresi, 1919)"], [], 32),
 kok_tipi="kaynak", beceri="kaynak yorumlama"))

O = [
 oy("Görselde 1919'da Ankara tren istasyonu önünde bekleyen halk canlandırılmıştır.",
    [("Temsil Heyeti'nin Ankara'ya geliş tarihini yazınız.", 5, "27 Aralık 1919."),
     ("Ankara'nın merkez olmasının Millî Mücadele'nin yönetimine etkisini açıklayınız.", 10, "Cephelere ve İstanbul'a kolay ulaşıldı; haberleşme hızlandı; Ankara daha sonra TBMM'nin açıldığı merkez oldu.")],
    g=("ust", "V06", [], [], 40)),
 oy("Grafikte Erzurum Kongresi'ne katılan delegelerin geldikleri illere göre dağılımı verilmiştir (temsilî).",
    [("Grafiğe göre en çok delegenin geldiği ili yazınız.", 5, "Erzurum."),
     ("Erzurum Kongresi'nin toplanış bakımından bölgesel, kararlar bakımından ulusal olmasını açıklayınız.", 10, "Delegeler yalnızca Doğu illerinden geldi; ancak vatanın bütünlüğü, manda reddi gibi kararlar bütün yurdu ilgilendirdi.")],
    g=("bar", "Erzurum Kongresi delegeleri", DLG[0], DLG[1], "delege")),
 oy("Tabloda Erzurum Kongresi'nin bazı kararları ve ilişkili oldukları ilkeler verilmiştir.",
    [("Tablodaki kararlardan tam bağımsızlıkla ilişkili olanı yazınız.", 5, "Manda ve himaye kabul edilemez."),
     ("Millî iradenin hâkim kılınması kararının yeni bir yönetim anlayışının işareti olduğunu açıklayınız.", 10, "Yetki padişaha değil millete dayandırıldı; bu, millî egemenliğe ve sonra TBMM'nin açılmasına giden yolu açtı.")],
    g=KRR),
 oy("Görselde Temmuz 1919'da toplanan bir kongre canlandırılmıştır.",
    [("Mustafa Kemal'in bu kongreye hangi sıfatla katıldığını yazınız.", 5, "Askerlikten istifa etmiş bir sivil, Erzurum delegesi olarak."),
     ("Mustafa Kemal'in askerlikten istifa ederek mücadeleyi sürdürmesinin önemini açıklayınız.", 10, "Resmî görev ve rütbeden vazgeçerek milletle birlikte mücadeleyi seçtiğini gösterdi; halkın güvenini kazandı.")],
    g=("ust", "V27", ERZ, [], 40)),
]
if __name__ == "__main__": set_kaydet("5", 5, S, O, tohum=5)
