from arac import *
S = []
MND = [("Mandaya karşı", 70), ("Manda yanlısı", 30)]
KRS = ("gk", "tablo_svg", ["Karar / gelişme", "Erzurum", "Sivas"],
       [["Manda ve himayenin reddi", "Var", "Var"], ["Temsil Heyeti'nin ilk kez seçilmesi", "Var", "Yok"],
        ["Cemiyetlerin birleştirilmesi", "Yok", "Var"], ["İrade-i Milliye'nin çıkarılması", "Yok", "Var"]], [240, 74, 74])
GZM = ["“Milletin sesi olmak için bu gazeteyi çıkarıyoruz. Kongre kararlarını bütün yurda duyuracağız.” (temsilî)"]

# 1 K2 vapur · kolay
S.append(q("görselli", "kolay", "K2",
 "Görselde Mustafa Kemal ve arkadaşlarını Mayıs 1919'da taşıyan vapur canlandırılmıştır.\n\n<b>Bu vapur yolculuğu hangi iki şehir arasında yapılmıştır?</b>",
 ["İstanbul'dan Samsun'a", "Samsun'dan Trabzon'a", "İzmir'den İstanbul'a", "Trabzon'dan Erzurum'a"],
 ["Yer hatası: Yolculuk Samsun'da bitmiştir.", "Yer hatası: İzmir'den yolculuk yapılmamıştır.", "Yer hatası: Erzurum'a karadan gidilmiştir."],
 "Mustafa Kemal 16 Mayıs 1919'da İstanbul'dan ayrılmış, 19 Mayıs 1919'da Samsun'a çıkmıştır.", "İstanbul → Samsun.", cevap="A",
 g=("ust", "V25", ["Karadeniz, Mayıs 1919 (temsilî)"], [], 40), beceri="kavram bilgisi"))

# 2 K1 öncüllü · orta
S.append(q("öncüllü", "orta", "K1",
 "Mustafa Kemal'in Anadolu'da çalışmalarını kolaylaştıran bazı etkenler şunlardır:\n\n"
 "I. 9. Ordu Müfettişi olarak geniş yetkilerle donatılması\nII. Anadolu'da dağıtılmamış ordu birliklerinin bulunması\nIII. İtilaf devletlerinin onu desteklemesi\n\n"
 "<b>Bunlardan hangileri doğrudur?</b>",
 ["Yalnız I", "I ve II", "II ve III", "I, II ve III"],
 ["Eksik değerlendirme: Dağıtılmamış birlikler de etkendir.", "Ters bilgi: İtilaf devletleri Mustafa Kemal'e karşıydı.", "Ters bilgi: III yanlıştır."],
 "Müfettişlik görevinin geniş yetkileri ve Doğu'daki 15. Kolordu gibi dağıtılmamış birlikler Mustafa Kemal'in işini kolaylaştırmıştır; İtilaf devletleri ise onu geri çağırtmıştır.", "I ve II.", cevap="B",
 beceri="neden-sonuç"))

# 3 K3 zaman şeridi olumsuz · orta
S.append(q("görselli", "orta", "K3",
 "Zaman şeridinde hazırlık dönemine ait bazı gelişmeler verilmiş, kesik çizgili kutu boş bırakılmıştır.\n\n<b>Aşağıdakilerden hangisi boş kutuya yazılamaz?</b>",
 ["Sivas Kongresi", "Amasya Görüşmeleri", "Damat Ferit hükûmetinin istifası", "Hâkimiyet-i Milliye'nin çıkarılması"],
 ["Yazılabilir: Sivas Kongresi Eylül 1919'dadır.", "Yazılabilir: Amasya Görüşmeleri Ekim 1919'dadır.", "Yazılabilir: Damat Ferit Ekim 1919'da istifa etmiştir."],
 "Boş kutu Temmuz ile Aralık 1919 arasındadır. Hâkimiyet-i Milliye Ocak 1920'de çıkarıldığı için bu kutuya yazılamaz.", "Ocak 1920 → aralığın dışında.", cevap="D",
 g=("ust", "V32", ["Mayıs 1919 · Samsun'a çıkış", "Mayıs 1919 · Havza Genelgesi", "Haziran 1919 · Amasya Genelgesi", "Temmuz 1919 · Erzurum Kongresi",
                   "?", "Aralık 1919 · Temsil Heyeti Ankara'da"], [], 28), kok_tipi="olumsuz", beceri="kronoloji"))

# 4 K4 pasta · kolay
S.append(q("grafikli", "kolay", "K4",
 "Grafikte Sivas Kongresi'nde manda tartışmasında delegelerin görüşlerinin dağılımı verilmiştir (temsilî).\n\n<b>Kongreye 40 delege katıldığına göre mandaya karşı olan delege sayısı kaçtır?</b>",
 ["24", "26", "28", "30"],
 ["Hesap hatası: Oran %60 alınmış.", "Hesap hatası: Oran %65 alınmış.", "Hesap hatası: Oran %75 alınmış."],
 "Sivas Kongresi'nde manda düşüncesi tartışılmış, sonunda manda ve himaye kesin olarak reddedilmiştir.", "40 × %70 = 28.", cevap="C",
 g=("pasta", "Manda tartışması", MND), beceri="hesaplama"))

# 5 K5 tablo · orta
S.append(q("görselli", "orta", "K5",
 "Tabloda bazı karar ve gelişmelerin Erzurum ve Sivas kongrelerinde bulunup bulunmadığı gösterilmiştir.\n\n<b>Tablodaki bilgilere göre aşağıdakilerden hangisi söylenemez?</b>",
 ["Manda iki kongrede de reddedilmiştir.", "Cemiyetler Sivas'ta birleştirilmiştir.", "Temsil Heyeti Sivas'ta ilk kez seçilmiştir.", "İrade-i Milliye Sivas Kongresi döneminde çıkarılmıştır."],
 ["Söylenebilir: İki sütunda da Var yazar.", "Söylenebilir: Sivas sütununda Var yazar.", "Söylenebilir: Sivas sütununda Var yazar."],
 "Tabloya göre Temsil Heyeti'nin ilk kez seçilmesi Erzurum'dadır; Sivas sütununda Yok yazar.", "İlk seçim → Erzurum.", cevap="C",
 g=KRS, kok_tipi="olumsuz", beceri="tablo okuma"))

# 6 K6 eşleştirme 3+4 · kolay
S.append(q("görselli", "kolay", "K6",
 "Şemanın sol sütununda hazırlık dönemine ait bazı yayın ve belgeler, sağ sütununda şehirler verilmiştir. Sağ sütundaki şehirlerden biri fazladır.\n\n<b>Doğru eşleştirme aşağıdakilerden hangisidir?</b>",
 ["1-d, 2-a, 3-c", "1-a, 2-d, 3-c", "1-d, 2-b, 3-c", "1-b, 2-a, 3-c"],
 ["Karıştırılan şehir: İki gazete yer değiştirmiş.", "Karıştırılan şehir: Hâkimiyet-i Milliye Ankara'dadır.", "Karıştırılan şehir: İrade-i Milliye Sivas'tadır."],
 "İrade-i Milliye Sivas'ta, Hâkimiyet-i Milliye Ankara'da çıkarılmış, Amasya Genelgesi Amasya'da yayımlanmıştır.", "1-d, 2-a, 3-c.", cevap="A",
 g=("ust", "V34", ["İrade-i Milliye", "Hâkimiyet-i Milliye", "Amasya Genelgesi", "Ankara", "Erzurum", "Amasya", "Sivas"], [], 34, eslestir_ek(3, 4)),
 kok_tipi="eşleştirme", beceri="kavram bilgisi"))

# 7 K7 sıralama · orta
S.append(q("bağlam", "orta", "K7",
 "Aşağıda Eylül 1919 ile Ocak 1920 arasındaki bazı gelişmeler verilmiştir:\n\nI. Damat Ferit hükûmetinin istifası\nII. Sivas Kongresi\nIII. Amasya Görüşmeleri\nIV. Hâkimiyet-i Milliye'nin çıkarılması\n\n"
 "<b>Bu gelişmelerin oluş sırası aşağıdakilerden hangisidir?</b>",
 ["II - III - I - IV", "II - I - III - IV", "I - II - III - IV", "II - I - IV - III"],
 ["Kronoloji: Damat Ferit, Amasya Görüşmeleri'nden önce istifa etmiştir.", "Kronoloji: Sivas Kongresi istifadan öncedir.", "Kronoloji: Hâkimiyet-i Milliye en sondadır."],
 "Sivas Kongresi (Eylül 1919), Damat Ferit'in istifası (Ekim 1919 başı), Amasya Görüşmeleri (Ekim 1919 sonu), Hâkimiyet-i Milliye (Ocak 1920).", "II → I → III → IV.", cevap="B",
 kok_tipi="sıralama", beceri="kronoloji"))

# 8 K8 kavram haritası · kolay
S.append(q("görselli", "kolay", "K8",
 "Kavram haritasının merkezine “Temsil Heyeti” yazılmış, dallardan biri boş bırakılmıştır.\n\n<b>Boş dala aşağıdakilerden hangisi yazılabilir?</b>",
 ["Saltanatı kaldırdı.", "Padişah tarafından atandı.", "Sevr Antlaşması'nı imzaladı.", "Amasya Görüşmeleri'nde tanındı."],
 ["Kronoloji: Saltanatı 1922'de TBMM kaldırmıştır.", "Ters bilgi: Temsil Heyeti kongrelerde seçilmiştir.", "Ters bilgi: Sevr'i İstanbul hükûmeti imzalamıştır."],
 "Temsil Heyeti Amasya Görüşmeleri'nde İstanbul hükûmeti tarafından tanınmıştır.", "Tanınma → Amasya Görüşmeleri.", cevap="D",
 g=("ust", "V17", ["Erzurum'da seçildi.", "Sivas'ta genişletildi.", "Başkanı Mustafa Kemal", "Aralık 1919'da Ankara'ya geldi.", "?", "Temsil Heyeti"], [], 30),
 beceri="sınıflama"))

# 9 K9 D/Y harita · zor
S.append(q("görselli", "zor", "K9",
 "Haritada bazı yerler numaralarla gösterilmiştir (1 İstanbul, 2 Samsun, 3 Trabzon, 4 Amasya, 5 Erzurum, 6 Sivas, 7 Ankara).\n\n"
 "I. 2 numaralı yere çıkış Millî Mücadele'nin başlangıcı kabul edilir.\nII. 5 ve 6 numaralı yerlerde toplanan kongrelere Mustafa Kemal başkanlık etmiştir.\n"
 "III. 7 numaralı yer 1919 sonunda Temsil Heyeti'nin merkezi olmuştur.\nIV. 3 numaralı yerde Havza Genelgesi yayımlanmıştır.\n\n"
 "<b>Yargıların doğru (D) ya da yanlış (Y) olarak işaretlenmesi aşağıdakilerden hangisidir?</b>",
 ["D - D - D - Y", "D - Y - D - Y", "D - D - Y - Y", "D - D - D - D"],
 ["Bilgi eksikliği: İki kongreye de Mustafa Kemal başkanlık etmiştir.", "Bilgi eksikliği: Temsil Heyeti Aralık 1919'da Ankara'ya gelmiştir.", "Yer hatası: Havza Genelgesi Havza'da yayımlanmıştır."],
 "Samsun'a çıkış Millî Mücadele'nin başlangıcıdır; Erzurum ve Sivas kongrelerine Mustafa Kemal başkanlık etmiş, Temsil Heyeti 1919 sonunda Ankara'ya gelmiştir. Havza Genelgesi Trabzon'da değil Havza'da yayımlanmıştır.", "D, D, D, Y.", cevap="A",
 g=("ust", "V21", [], [str(i) for i in range(1, 8)], 40), beceri="harita okuma"))

# 10 K10 kartlar · orta
S.append(q("görselli", "orta", "K10",
 "Numaralı kartlara hazırlık dönemine ait bilgiler yazılmıştır.\n\n<b>Hangi numaralı karttaki bilgi yanlıştır?</b>",
 ["3", "4", "5", "6"],
 ["Doğru kart: Erzurum'da manda reddedilmiştir.", "Doğru kart: İrade-i Milliye Sivas'ta çıkarılmıştır.", "Doğru kart: İstanbul hükûmeti Temsil Heyeti'ni tanımıştır."],
 "Hâkimiyet-i Milliye Erzurum'da değil, Ocak 1920'de Ankara'da çıkarılmıştır.", "6. kart yanlış.", cevap="D",
 g=("ust", "V12", ["Havza Genelgesi Mayıs 1919'da yayımlandı.", "Amasya Genelgesi'nde Sivas'ta kongre toplanacağı duyuruldu.", "Erzurum Kongresi'nde manda reddedildi.",
                   "Sivas Kongresi sırasında İrade-i Milliye çıkarıldı.", "Amasya Görüşmeleri'nde Temsil Heyeti tanındı.", "Hâkimiyet-i Milliye Erzurum'da çıkarıldı."], [], 28, kart_ek(6)),
 kok_tipi="hata", beceri="hata bulma"))

# 11 K11 hipotez gazete · zor
S.append(q("görselli", "zor", "K11",
 "Görselde hazırlık döneminde bir gazetenin hazırlandığı masa ve gazeteyi çıkaranların sözleri canlandırılmıştır. Bir öğrenci “Millî Mücadele'nin önderleri halkı bilgilendirmeye önem vermiştir.” hipotezini kurmuştur.\n\n<b>Sözlerdeki hangi ifade bu hipotezi en güçlü biçimde destekler?</b>",
 ["“bu gazeteyi çıkarıyoruz”", "“(temsilî)”", "“Kongre kararlarını bütün yurda duyuracağız.”", "“Milletin sesi olmak için”"],
 ["Zayıf kanıt: Yalnızca gazete çıkarıldığını gösterir.", "İlgisiz kanıt: Canlandırma olduğunu belirtir.", "Kısmi kanıt: Amacı belirtir ama bilgilendirmeyi doğrudan göstermez."],
 "Kongre kararlarının bütün yurda duyurulması, önderlerin halkı bilgilendirmeye önem verdiğini doğrudan gösterir.", "Kararları duyurmak → bilgilendirme.", cevap="C",
 g=("ust", "V28", GZM, [], 36), kok_tipi="hipotez", beceri="kanıt değerlendirme"))

# 12 Tip3d düzeltme · zor
S.append(q("bağlam + uzun şıklı", "zor", "Tip3d",
 "Bir öğrenci defterine şu cümleyi yazmıştır: “Havza Genelgesi'nde Sivas'ta ulusal bir kongre toplanması istenmiştir.”\n\n<b>Bu cümle aşağıdakilerden hangisi biçiminde düzeltilmelidir?</b>",
 ["Havza Genelgesi'nde Temsil Heyeti'nin Ankara'ya taşınması istenmiştir.",
  "Havza Genelgesi'nde işgallerin mitinglerle ve telgraflarla protesto edilmesi istenmiştir.",
  "Havza Genelgesi'nde manda yönetiminin kabul edilmesi istenmiştir.",
  "Havza Genelgesi'nde Mebusan Meclisi'nin kapatılması istenmiştir."],
 ["Yanlış düzeltme: Ankara'ya geçiş Aralık 1919'dadır.", "Yanlış düzeltme: Manda istenmemiştir.", "Yanlış düzeltme: Meclis'in kapatılması istenmemiştir."],
 "Havza Genelgesi'nde işgallerin mitinglerle ve telgraflarla protesto edilmesi istenmiş; Sivas'ta kongre toplanması ise Amasya Genelgesi'nde duyurulmuştur.", "Havza → protesto.", cevap="B",
 kok_tipi="düzeltme", beceri="düzeltme"))

O = [
 oy("Grafikte Sivas Kongresi'nde manda tartışmasında delegelerin görüşlerinin dağılımı verilmiştir (temsilî).",
    [("Kongrede manda konusunda alınan son kararı yazınız.", 5, "Manda ve himaye kabul edilemez (kesin olarak reddedildi)."),
     ("Mandayı savunan bazı aydınların gerekçesini ve Mustafa Kemal'in buna karşı tutumunu açıklayınız.", 10, "Bazıları devletin tek başına kurtulamayacağını düşünüp bir büyük devletin korumasını istedi; Mustafa Kemal ise tam bağımsızlıktan taviz verilemeyeceğini savundu.")],
    g=("pasta", "Manda tartışması", MND)),
 oy("Tabloda bazı karar ve gelişmelerin Erzurum ve Sivas kongrelerinde bulunup bulunmadığı gösterilmiştir.",
    [("Tabloya göre iki kongrede de alınan kararı yazınız.", 5, "Manda ve himayenin reddi."),
     ("Sivas Kongresi'nde cemiyetlerin birleştirilmesinin Millî Mücadele'ye etkisini açıklayınız.", 10, "Dağınık bölgesel cemiyetler tek çatı altında toplandı; mücadele Temsil Heyeti'nin yönetiminde tek merkezden yürütüldü.")],
    g=KRS),
 oy("Merdivende hazırlık döneminin bazı aşamaları verilmiş, üç basamak boş bırakılmıştır.",
    [("Boş basamaklara gelmesi gereken gelişmeleri sırasıyla yazınız.", 5, "Örnek: Amasya Genelgesi, Erzurum Kongresi, Sivas Kongresi (sıraya uygun her doğru dizi)."),
     ("Hazırlık döneminin genelgelerden kongrelere doğru ilerlemesini açıklayınız.", 10, "Önce halka çağrı yapıldı ve tepki örgütlendi; ardından seçilmiş temsilcilerle kararlar alınarak mücadele kurumsallaştı.")],
    g=("ust", "V10", ["Samsun'a çıkış", "?", "?", "?", "Ankara'ya geliş"], [], 32)),
 oy("Havza Genelgesi'nden sonra yurdun birçok yerinde işgalleri protesto eden mitingler yapıldı.",
    [("Havza Genelgesi'nin yayımlandığı ayı ve yılı yazınız.", 5, "Mayıs 1919."),
     ("Havza Genelgesi'nde azınlıklara kötü davranılmamasının istenmesinin nedenini açıklayınız.", 10, "İtilaf devletlerine işgal ve müdahale için bahane verilmek istenmedi; mücadelenin haklılığı dünyaya gösterilmek istendi.")]),
]
if __name__ == "__main__": set_kaydet("5", 8, S, O, tohum=8)
