from arac import *
S = []
BOL = (["İç Anadolu", "Karadeniz", "Doğu", "Batı", "Trakya"], [12, 10, 8, 6, 2])
TUT = ("gk", "tablo_svg", ["Gelişme", "İstanbul hükûmetinin tutumu"],
       [["Havza Genelgesi", "Mustafa Kemal'i İstanbul'a geri çağırdı."], ["Sivas Kongresi", "Kongreyi engellemek için Ali Galip'i görevlendirdi."],
        ["Amasya Görüşmeleri", "Temsil Heyeti'ni tanıdı."]], [140, 248])
HKM = ["Hâkimiyet-i Milliye, Ankara, Ocak 1920 (temsilî)"]

# 1 K2 kongre binası · kolay
S.append(q("görselli", "kolay", "K2",
 "Görselde Eylül 1919'da Sivas'ta kongrenin toplandığı bina ve önündeki halk canlandırılmıştır.\n\n<b>Sivas Kongresi'nin toplanış bakımından ulusal sayılmasının nedeni aşağıdakilerden hangisidir?</b>",
 ["Yurdun her yerinden delegelerin katılması", "İstanbul hükûmetinin kongreyi düzenlemesi", "Yalnızca Doğu illerinin temsilcilerinin katılması", "Padişahın kongreye başkanlık etmesi"],
 ["Ters bilgi: İstanbul hükûmeti kongreye karşıydı.", "Karıştırılan kongre: Yalnız Doğu illeri Erzurum'dadır.", "Ters bilgi: Kongreye Mustafa Kemal başkanlık etmiştir."],
 "Sivas Kongresi'ne yurdun dört bir yanından delegeler katıldığı için kongre toplanış bakımından ulusaldır.", "Her yerden delege → ulusal.", cevap="A",
 g=("ust", "V04", [], [], 40), beceri="kavram bilgisi"))

# 2 K1 öncüllü · orta
S.append(q("öncüllü", "orta", "K1",
 "Mustafa Kemal'in Temmuz 1919'da askerlikten istifasıyla ilgili şu yargılar verilmiştir:\n\n"
 "I. İstifa Erzurum Kongresi'nden önce olmuştur.\nII. Mustafa Kemal mücadeleye sivil olarak devam etmiştir.\nIII. İstifadan sonra 9. Ordu Müfettişliğine geri dönmüştür.\n\n"
 "<b>Bunlardan hangileri doğrudur?</b>",
 ["Yalnız I", "I ve II", "II ve III", "I, II ve III"],
 ["Eksik değerlendirme: II de doğrudur.", "Ters bilgi: Mustafa Kemal göreve dönmemiştir.", "Ters bilgi: III yanlıştır."],
 "Mustafa Kemal Temmuz 1919'da, Erzurum Kongresi'nden önce askerlikten istifa etmiş ve mücadeleyi bir sivil olarak sürdürmüştür.", "I ve II.", cevap="B",
 beceri="değerlendirme"))

# 3 K3 yakınsak · orta
S.append(q("görselli", "orta", "K3",
 "Şemada Erzurum Kongresi'nin toplanmasının bazı nedenleri verilmiş, bir neden boş bırakılmıştır.\n\n<b>Boş kutuya aşağıdakilerden hangisi yazılamaz?</b>",
 ["Amasya Genelgesi'nde Doğu illeri adına bir kongre duyurulması", "İşgallere karşı ortak karar alma isteği",
  "Cemiyetlerin Sivas'ta tek çatı altında birleştirilmesi", "Doğu illerini işgal tehlikesine karşı koruma isteği"],
 ["Gerçek neden: Amasya Genelgesi Erzurum Kongresi'ni duyurmuştur.", "Gerçek neden: Ortak karar alınmak istenmiştir.", "Gerçek neden: Doğu illeri tehlike altındaydı."],
 "Cemiyetler Erzurum'dan sonra toplanan Sivas Kongresi'nde birleştirilmiştir; bu, Erzurum Kongresi'nin nedeni olamaz.", "Sivas sonra → neden olamaz.", cevap="C",
 g=("ust", "V20", ["Doğu'da Ermeni devleti kurulması tehlikesi", "Doğu illerindeki cemiyetlerin çağrısı", "?", "Erzurum Kongresi toplandı."], [], 34),
 kok_tipi="olumsuz", beceri="neden-sonuç"))

# 4 K4 bar oran · kolay
S.append(q("grafikli", "kolay", "K4",
 "Grafikte Sivas Kongresi'ne katılan delegelerin bölgelere göre dağılımı verilmiştir (temsilî).\n\n<b>Grafiğe göre İç Anadolu'dan gelen delegelerin sayısı, Batı'dan gelenlerin kaç katıdır?</b>",
 ["2", "3", "4", "6"],
 ["Hesap hatası: Karadeniz ile Batı karşılaştırılmış gibi işlem yapılmış.", "Hesap hatası: Bölme yanlış yapılmış.", "Hesap hatası: Trakya değeri alınmış."],
 "Sivas Kongresi'ne farklı bölgelerden delegeler katıldığı için kongre ulusaldır.", "12 ÷ 6 = 2.", cevap="A",
 g=("bar", "Sivas Kongresi delegeleri", BOL[0], BOL[1], "delege"), beceri="hesaplama"))

# 5 K5 tablo tutum · orta
S.append(q("görselli", "orta", "K5",
 "Tabloda hazırlık dönemindeki bazı gelişmeler karşısında İstanbul hükûmetinin tutumu verilmiştir.\n\n<b>Tablodaki bilgilere göre İstanbul hükûmeti için aşağıdakilerden hangisi söylenebilir?</b>",
 ["Millî hareketi baştan beri desteklemiştir.", "Millî harekete karşı hiçbir girişimde bulunmamıştır.",
  "Kongrelerin toplanmasını kendisi sağlamıştır.", "Önce millî harekete karşı çıkmış, sonra Temsil Heyeti'ni tanımak zorunda kalmıştır."],
 ["Tablo okuma hatası: Hükûmet Mustafa Kemal'i geri çağırmıştır.", "Tablo okuma hatası: Ali Galip görevlendirilmiştir.", "Tablo okuma hatası: Hükûmet kongreyi engellemeye çalışmıştır."],
 "İstanbul hükûmeti başta Mustafa Kemal'i geri çağırmış ve Sivas Kongresi'ni engellemeye çalışmış, Amasya Görüşmeleri'nde ise Temsil Heyeti'ni tanımıştır.", "Karşı çıkma → tanıma.", cevap="D",
 g=TUT, beceri="tablo okuma"))

# 6 K6 eşleştirme 5+5 · kolay
S.append(q("görselli", "kolay", "K6",
 "Şemanın sol sütununda bazı şehirler, sağ sütununda bu şehirlerde 1919'da yaşanan gelişmeler karışık olarak verilmiştir.\n\n<b>Doğru eşleştirme aşağıdakilerden hangisidir?</b>",
 ["1-c, 2-b, 3-d, 4-e, 5-a", "1-b, 2-c, 3-d, 4-e, 5-a", "1-b, 2-c, 3-d, 4-a, 5-e", "1-b, 2-d, 3-c, 4-e, 5-a"],
 ["Karıştırılan şehir: Samsun ile Havza yer değiştirmiş.", "Karıştırılan şehir: Erzurum ile Sivas yer değiştirmiş.", "Karıştırılan şehir: Havza ile Amasya yer değiştirmiş."],
 "Samsun'da Millî Mücadele'nin ilk adımı atılmış, Havza'da mitingler istenmiş, Amasya'da kurtuluşun millet eliyle olacağı açıklanmış, Erzurum'da Temsil Heyeti seçilmiş, Sivas'ta cemiyetler birleştirilmiştir.", "1-b, 2-c, 3-d, 4-e, 5-a.", cevap="B",
 g=("ust", "V14", ["Samsun", "Havza", "Amasya", "Erzurum", "Sivas",
                   "Bütün cemiyetler birleştirildi.", "Millî Mücadele'nin ilk adımı atıldı.", "Protesto mitingleri istendi.",
                   "Kurtuluşun millet eliyle olacağı açıklandı.", "Temsil Heyeti ilk kez seçildi."], [], 30, eslestir_ek(5)),
 kok_tipi="eşleştirme", beceri="kavram bilgisi"))

# 7 K7 iki telgrafhane · orta
S.append(q("görselli", "orta", "K7",
 "Görselde Erzurum (I) ve Sivas (II) kongrelerinin kararlarını yurda duyuran iki telgrafhane canlandırılmıştır.\n\n<b>Sivas Kongresi'ni Erzurum Kongresi'nden ayıran özellik aşağıdakilerden hangisidir?</b>",
 ["Manda ve himayenin reddedilmesi", "Kararların ulusal nitelikte olması", "Toplanış bakımından da ulusal olması", "Mustafa Kemal'in başkanlık etmesi"],
 ["Ortak özellik: İki kongrede de manda reddedilmiştir.", "Ortak özellik: İki kongrenin kararları da ulusaldır.", "Ortak özellik: İki kongreye de Mustafa Kemal başkanlık etmiştir."],
 "Erzurum Kongresi bölgesel toplanmış, Sivas Kongresi ise yurdun her yerinden delegelerle ulusal olarak toplanmıştır.", "Fark → ulusal toplanış.", cevap="C",
 g=("ust", "V05", ["I · Erzurum", "II · Sivas"], [], 36), kok_tipi="karşılaştırma", beceri="karşılaştırma"))

# 8 K8 zaman şeridi · kolay
S.append(q("görselli", "kolay", "K8",
 "Zaman şeridinde hazırlık dönemine ait bazı gelişmeler verilmiş, kesik çizgili kutu boş bırakılmıştır.\n\n<b>Boş kutuya aşağıdakilerden hangisi yazılmalıdır?</b>",
 ["Havza Genelgesi", "Erzurum Kongresi", "TBMM'nin açılışı", "Amasya Görüşmeleri"],
 ["Kronoloji: Havza Genelgesi Mayıs 1919'dadır.", "Kronoloji: Erzurum Kongresi Sivas'tan öncedir.", "Kronoloji: TBMM Nisan 1920'de açılmıştır."],
 "Sivas Kongresi'nden (Eylül 1919) sonra Ekim 1919'da Amasya Görüşmeleri yapılmış, ardından Temsil Heyeti Aralık 1919'da Ankara'ya gelmiştir.", "Eylül → Ekim → Aralık.", cevap="D",
 g=("ust", "V16", ["Mayıs 1919 · Samsun'a çıkış", "Haziran 1919 · Amasya Genelgesi", "Eylül 1919 · Sivas Kongresi", "?",
                   "Aralık 1919 · Temsil Heyeti Ankara'da", "Ocak 1920 · Hâkimiyet-i Milliye"], [], 28), beceri="kronoloji"))

# 9 K9 D/Y Karadeniz · zor
S.append(q("görselli", "zor", "K9",
 "Haritada bazı yerler numaralarla gösterilmiştir (1 Samsun, 2 Havza, 3 Amasya, 4 Tokat).\n\n"
 "I. 1 numaralı yere Mustafa Kemal 19 Mayıs 1919'da çıkmıştır.\nII. 2 numaralı yerde mitinglerin yapılmasını isteyen genelge yayımlanmıştır.\n"
 "III. 3 numaralı yerde Ekim 1919'da İstanbul hükûmetinin temsilcisiyle görüşülmüştür.\nIV. 4 numaralı yerde ulusal bir kongre toplanmıştır.\n\n"
 "<b>Yargıların doğru (D) ya da yanlış (Y) olarak işaretlenmesi aşağıdakilerden hangisidir?</b>",
 ["D - D - D - Y", "D - D - Y - Y", "D - Y - D - Y", "D - D - D - D"],
 ["Bilgi eksikliği: Amasya Görüşmeleri Amasya'da yapılmıştır.", "Bilgi eksikliği: Havza Genelgesi Havza'da yayımlanmıştır.", "Kavram yanılgısı: Tokat'ta ulusal kongre toplanmamıştır."],
 "Mustafa Kemal Samsun'a çıkmış, Havza'da genelge yayımlamış, Amasya'da Ekim 1919'da Salih Paşa ile görüşmüştür; ulusal kongre Sivas'ta toplanmıştır.", "D, D, D, Y.", cevap="A",
 g=("ust", "V23", [], ["1", "2", "3", "4"], 44), beceri="harita okuma"))

# 10 K13 görüş balon · orta
S.append(q("görselli", "orta", "K13",
 "Görseldeki öğrenciler (soldan sağa Elif, Ali ve Defne) Sivas Kongresi hakkında konuşmaktadır.\n\n<b>Hangi öğrencinin söylediği kanıtlanabilir bir bilgi değil, kişisel bir görüştür?</b>",
 ["Elif", "Ali", "Defne", "Hiçbiri"],
 ["Bilgi: Mandanın reddi belgelerle kanıtlanır.", "Bilgi: Cemiyetlerin birleşmesi belgelerle kanıtlanır.", "Eksik değerlendirme: Defne'nin sözü görüştür."],
 "“En önemli olay” ifadesi kişisel bir değerlendirmedir; diğer iki söz belgelerle kanıtlanabilir.", "Defne → görüş.", cevap="C",
 g=("ust", "V15", ["Sivas Kongresi'nde manda reddedildi.", "Sivas Kongresi'nde cemiyetler birleştirildi.", "Sivas Kongresi hazırlık döneminin en önemli olayıydı."], [], 32),
 kok_tipi="görüş", beceri="bilgi-görüş ayırt etme"))

# 11 K12 ağaç · zor
S.append(q("görselli", "zor", "K12",
 "Yukarıdaki ağaçta en üstteki kutudan başlanarak her kutudaki yargı doğru ise “D”, yanlış ise “Y” yolundan ilerlenecektir.\n\n<b>Bütün yargıları doğru değerlendiren öğrenci hangi çıkışa ulaşır?</b>",
 ["1", "2", "3", "4"],
 ["Kavram yanılgısı: Mebusan Meclisi'nin Ankara'da toplandığı sanılmış.", "Kavram yanılgısı: Meclis İstanbul'da toplanmış, Temsil Heyeti ise Aralık 1919'da Ankara'ya gelmiştir.", "Kavram yanılgısı: Hâkimiyet-i Milliye Ankara'da çıkarılmıştır."],
 "Amasya Görüşmeleri'nde İstanbul hükûmetini Salih Paşa temsil etmiştir (D). Mebusan Meclisi Ocak 1920'de Ankara'da değil İstanbul'da toplanmıştır (Y). Hâkimiyet-i Milliye Sivas'ta değil Ankara'da çıkarılmıştır (Y).", "D → Y → Y = 4.", cevap="D",
 g=("ust", "V13", ["Amasya Görüşmeleri'nde İstanbul hükûmetini Salih Paşa temsil etti.", "Mebusan Meclisi Ocak 1920'de Ankara'da toplandı.", "Amasya Görüşmeleri Ankara'da yapıldı.",
                   "Temsil Heyeti Aralık 1919'da Ankara'ya geldi.", "Hâkimiyet-i Milliye Sivas'ta çıkarıldı.",
                   "Erzurum Kongresi bölgesel toplandı.", "Sivas Kongresi'nde manda kabul edildi."], [], 30, agac_ek()),
 beceri="değerlendirme"))

# 12 Tip3c varsayım · zor
S.append(q("bağlam + uzun şıklı", "zor", "Tip3c",
 "Sivas Kongresi'nden sonra Temsil Heyeti, İstanbul hükûmetiyle bütün haberleşmeyi kesmiş; bunun sonucunda Damat Ferit hükûmeti istifa etmek zorunda kalmıştır.\n\n"
 "<b>Temsil Heyeti haberleşmeyi kesmeseydi aşağıdakilerden hangisinin gerçekleşmesi en olasıdır?</b>",
 ["İtilaf devletleri Anadolu'dan hemen çekilirdi.", "Damat Ferit hükûmeti iş başında kalarak millî harekete baskı yapmayı sürdürebilirdi.",
  "Erzurum Kongresi hiç toplanmamış olurdu.", "Manda yönetimi Sivas Kongresi'nde kabul edilmiş olurdu."],
 ["Dayanaksız varsayım: Haberleşmenin kesilmesi işgalcileri doğrudan etkilememiştir.", "Kronoloji: Erzurum Kongresi daha önce toplanmıştır.", "Kronoloji: Manda kararı haberleşmeden önce verilmiştir."],
 "Haberleşmenin kesilmesi Damat Ferit hükûmetinin düşmesinde etkili olmuştur; kesilmeseydi hükûmet iş başında kalarak millî harekete baskıyı sürdürebilirdi.", "Haberleşme kesildi → hükûmet düştü.", cevap="B",
 kok_tipi="varsayım", beceri="varsayım"))

O = [
 oy("Görselde Eylül 1919'da Sivas'ta kongrenin toplandığı bina ve önündeki halk canlandırılmıştır.",
    [("Sivas Kongresi'nde birleştirilen cemiyetin adını yazınız.", 5, "Anadolu ve Rumeli Müdafaa-i Hukuk Cemiyeti."),
     ("Sivas Kongresi'nde manda konusunun tartışılıp reddedilmesinin tam bağımsızlık ilkesiyle ilişkisini açıklayınız.", 10, "Bir büyük devletin koruması altına girmek bağımsızlığı kısıtlardı; mandanın reddiyle bağımsızlığın hiçbir koşula bağlanmayacağı kesinleşti.")],
    g=("ust", "V04", [], [], 40)),
 oy("Grafikte Sivas Kongresi'ne katılan delegelerin bölgelere göre dağılımı verilmiştir (temsilî).",
    [("Grafiğe göre toplam delege sayısını yazınız.", 5, "38."),
     ("Delegelerin farklı bölgelerden gelmesinin kongrenin kararlarına etkisini açıklayınız.", 10, "Kararlar bütün yurdun ortak iradesini yansıttı; Temsil Heyeti bütün milleti temsil eder hâle geldi.")],
    g=("bar", "Sivas Kongresi delegeleri", BOL[0], BOL[1], "delege")),
 oy("Tabloda hazırlık dönemindeki bazı gelişmeler karşısında İstanbul hükûmetinin tutumu verilmiştir.",
    [("İstanbul hükûmetinin Sivas Kongresi'ni engellemek için görevlendirdiği kişiyi yazınız.", 5, "Ali Galip."),
     ("İstanbul hükûmetinin sonunda Temsil Heyeti'ni tanımak zorunda kalmasının nedenlerini açıklayınız.", 10, "Millî hareket halkın desteğini aldı; haberleşmenin kesilmesiyle Damat Ferit düştü ve yeni hükûmet millî hareketle uzlaşmak zorunda kaldı.")],
    g=TUT),
 oy("Görselde Ocak 1920'de Ankara'da yayımlanmaya başlayan gazetenin hazırlandığı masa canlandırılmıştır.",
    [("Bu gazetenin adını yazınız.", 5, "Hâkimiyet-i Milliye."),
     ("Temsil Heyeti'nin Ankara'ya gelir gelmez gazete çıkarmasının amacını açıklayınız.", 10, "Millî Mücadele'nin haberlerini ve kararlarını halka duyurmak, İstanbul basınının olumsuz propagandasına karşı halkı doğru bilgilendirmek.")],
    g=("ust", "V28", HKM, [], 40)),
]
if __name__ == "__main__": set_kaydet("5", 7, S, O, tohum=7)
