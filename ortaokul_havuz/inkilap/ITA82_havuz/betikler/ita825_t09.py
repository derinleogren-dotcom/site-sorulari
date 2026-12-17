from arac import *
S = []
DST = (["Eylül", "Ekim", "Kasım", "Aralık"], [("Destek telgrafı", [30, 60, 90, 120], 0)])
ONM = ("gk", "tablo_svg", ["Gelişme", "Önemi"],
       [["Samsun'a çıkış", "Millî Mücadele'nin başlangıcı"], ["Amasya Genelgesi", "Mücadelenin gerekçe, amaç ve yöntemi"],
        ["Erzurum Kongresi", "Temsil Heyeti'nin kurulması"], ["Sivas Kongresi", "Millî güçlerin birleşmesi"]], [150, 238])

# 1 K2 vapur · kolay
S.append(q("görselli", "kolay", "K2",
 "Görselde Mustafa Kemal'i Samsun'a götüren vapur canlandırılmıştır.\n\n<b>Mustafa Kemal Samsun'a çıktıktan sonra yayımladığı ilk genelge aşağıdakilerden hangisidir?</b>",
 ["Havza Genelgesi", "Amasya Genelgesi", "Erzurum Kongresi kararları", "Sivas Kongresi kararları"],
 ["Kronoloji: Amasya Genelgesi Havza'dan sonradır.", "Kronoloji: Erzurum Kongresi Temmuz 1919'dadır.", "Kronoloji: Sivas Kongresi Eylül 1919'dadır."],
 "Mustafa Kemal Samsun'dan sonra Havza'ya geçmiş ve 28 Mayıs 1919'da Havza Genelgesi'ni yayımlamıştır.", "İlk genelge → Havza.", cevap="A",
 g=("ust", "V03", [], [], 40), beceri="kronoloji"))

# 2 K1 öncüllü · kolay
S.append(q("öncüllü", "kolay", "K1",
 "Temsil Heyeti'nin Aralık 1919'da Ankara'yı merkez olarak seçmesinde şu özellikler etkili olmuştur:\n\n"
 "I. Demiryolu bağlantısının bulunması\nII. Batı Cephesi'ne yakın olması\nIII. Telgraf ve demiryoluyla İstanbul'daki gelişmelerin kısa sürede öğrenilebilmesi\n\n"
 "<b>Bunlardan hangileri doğrudur?</b>",
 ["Yalnız I", "I ve II", "II ve III", "I, II ve III"],
 ["Eksik değerlendirme: Cepheye yakınlık ve haberleşme de etkilidir.", "Eksik değerlendirme: Haberleşme de etkilidir.", "Eksik değerlendirme: Demiryolu da etkilidir."],
 "Ankara demiryolu, cepheye yakınlık, güvenlik ve haberleşme kolaylığı nedeniyle seçilmiştir.", "I, II ve III.", cevap="D",
 beceri="neden-sonuç"))

# 3 K3 yakınsak · orta
S.append(q("görselli", "orta", "K3",
 "Şemada Damat Ferit hükûmetinin Ekim 1919'da istifa etmesinin bazı nedenleri verilmiş, bir neden boş bırakılmıştır.\n\n<b>Boş kutuya aşağıdakilerden hangisi yazılamaz?</b>",
 ["Halkın millî harekete desteğinin artması", "Amasya Görüşmeleri'nin yapılması", "Sivas Kongresi'nin başarıyla toplanması", "Komutanların Temsil Heyeti'ni desteklemesi"],
 ["Gerçek neden: Halkın desteği arttı.", "Gerçek neden: Sivas Kongresi engellenemedi.", "Gerçek neden: Komutanlar millî hareketin yanındaydı."],
 "Amasya Görüşmeleri, Damat Ferit'in istifasından sonra kurulan Ali Rıza Paşa hükûmeti döneminde yapılmıştır; istifanın nedeni olamaz.", "Görüşmeler sonra → neden olamaz.", cevap="B",
 g=("ust", "V20", ["Temsil Heyeti haberleşmeyi kesti.", "Ali Galip girişimi başarısız oldu.", "?", "Damat Ferit hükûmeti istifa etti."], [], 34),
 kok_tipi="olumsuz", beceri="neden-sonuç"))

# 4 K4 çizgi ortalama · orta
S.append(q("grafikli", "orta", "K4",
 "Grafikte Sivas Kongresi'nden sonraki aylarda Temsil Heyeti'ne gelen destek telgraflarının sayısı verilmiştir (temsilî).\n\n<b>Grafiğe göre ayda ortalama kaç destek telgrafı gelmiştir?</b>",
 ["60", "70", "75", "80"],
 ["Hesap hatası: Ekim değeri alınmış.", "Hesap hatası: Toplam eksik alınmış.", "Hesap hatası: Bölen 3 alınmış."],
 "Sivas Kongresi'nden sonra yurdun her yerinden Temsil Heyeti'ne destek gelmiş, millî hareket güçlenmiştir.", "(30 + 60 + 90 + 120) ÷ 4 = 75.", cevap="C",
 g=("cizgi", "Destek telgrafları (1919)", DST[0], DST[1], "telgraf"), beceri="hesaplama"))

# 5 K5 tablo önem · orta
S.append(q("görselli", "orta", "K5",
 "Tabloda hazırlık dönemindeki bazı gelişmeler ve önemleri verilmiştir.\n\n<b>Tablodaki bilgilere göre aşağıdakilerden hangisi söylenebilir?</b>",
 ["Hazırlık döneminde Millî Mücadele adım adım örgütlenmiştir.", "Temsil Heyeti Samsun'a çıkıştan önce kurulmuştur.",
  "Millî güçler Erzurum'da birleştirilmiştir.", "Mücadelenin yöntemi Sivas'ta ilk kez açıklanmıştır."],
 ["Tablo okuma hatası: Temsil Heyeti Erzurum'da kurulmuştur.", "Tablo okuma hatası: Güçler Sivas'ta birleşmiştir.", "Tablo okuma hatası: Yöntem Amasya'da açıklanmıştır."],
 "Başlangıçtan sonra yol haritası çizilmiş, yönetim kurulu oluşturulmuş ve güçler birleştirilmiştir; bu, adım adım örgütlenmeyi gösterir.", "Aşama aşama örgütlenme.", cevap="A",
 g=ONM, beceri="tablo okuma"))

# 6 K6 eşleştirme ilke · kolay
S.append(q("görselli", "kolay", "K6",
 "Şemada bazı ilkeler ve hazırlık döneminde bu ilkeleri yansıtan ifadeler karışık olarak verilmiştir.\n\n<b>Doğru eşleştirme aşağıdakilerden hangisidir?</b>",
 ["I-a, II-b, III-c", "I-b, II-a, III-c", "I-c, II-a, III-b", "I-c, II-b, III-a"],
 ["Karıştırılan ilke: Bütün eşleştirmeler kaymış.", "Karıştırılan ilke: Tam bağımsızlık ile millî egemenlik karışmış.", "Karıştırılan ilke: Millî egemenlik ile vatanın bütünlüğü karışmış."],
 "Mandanın reddi tam bağımsızlığı, milletin azim ve kararı millî egemenliği, vatanın bir bütün olması vatanın bütünlüğünü yansıtır.", "I-c, II-a, III-b.", cevap="C",
 g=("gk", "eslestir", [("I", "Tam bağımsızlık"), ("II", "Millî egemenlik"), ("III", "Vatanın bütünlüğü")],
    [("a", "Milletin bağımsızlığını yine milletin azim ve kararı kurtaracaktır."), ("b", "Millî sınırlar içinde vatan bir bütündür."), ("c", "Manda ve himaye kabul edilemez.")], "İlke", "İfade"),
 kok_tipi="eşleştirme", beceri="kavram bilgisi"))

# 7 K7 venn · orta
S.append(q("görselli", "orta", "K7",
 "Venn şemasında Havza ve Amasya genelgelerine ait bazı özellikler verilmiş, ortak alan boş bırakılmıştır.\n\n<b>Ortak alana aşağıdakilerden hangisi yazılabilir?</b>",
 ["Protesto mitinglerinin istenmesi", "Sivas'ta kongre toplanacağının duyurulması", "Delegelerin gizlice yola çıkmasının istenmesi", "Mustafa Kemal tarafından yayımlanması"],
 ["Yalnız Havza: Mitingler Havza'da istenmiştir.", "Yalnız Amasya: Kongre çağrısı Amasya'dadır.", "Yalnız Amasya: Gizli yolculuk Amasya'dadır."],
 "İki genelge de Mustafa Kemal tarafından yayımlanmıştır.", "Ortak → Mustafa Kemal.", cevap="D",
 g=("gk", "venn", "Havza Genelgesi", "Amasya Genelgesi", ["Mitingler", "Telgraflar"], ["?"], ["Sivas'ta kongre", "Gizli yolculuk"]),
 kok_tipi="karşılaştırma", beceri="karşılaştırma"))

# 8 K8 merdiven · kolay
S.append(q("görselli", "kolay", "K8",
 "Merdivenin basamaklarına hazırlık dönemine ait gelişmeler oluş sırasına göre yazılmış, bir basamak boş bırakılmıştır.\n\n<b>Boş basamağa aşağıdakilerden hangisi yazılmalıdır?</b>",
 ["Samsun'a çıkış", "Amasya Genelgesi", "Temsil Heyeti'nin Ankara'ya gelişi", "Misakımillî'nin kabulü"],
 ["Kronoloji: Samsun'a çıkış Havza'dan öncedir.", "Kronoloji: Ankara'ya geliş Amasya Görüşmeleri'nden sonradır.", "Kronoloji: Misakımillî 1920'dedir."],
 "Havza Genelgesi'nden sonra Amasya Genelgesi yayımlanmış, ardından Erzurum ve Sivas kongreleri toplanmış, Amasya Görüşmeleri yapılmıştır.", "Havza → Amasya → Erzurum.", cevap="B",
 g=("ust", "V31", ["Havza Genelgesi", "?", "Erzurum Kongresi", "Sivas Kongresi", "Amasya Görüşmeleri"], [], 32), beceri="kronoloji"))

# 9 K9 D/Y kongre haritası · zor
S.append(q("görselli", "zor", "K9",
 "Haritada iki kongrenin toplandığı yerler numaralarla gösterilmiştir (1 Erzurum, 2 Sivas); turuncu nokta İstanbul'dur.\n\n"
 "I. Ok, Mustafa Kemal'in ve Temsil Heyeti'nin Erzurum'dan Sivas'a gidişini gösterir.\nII. 2 numaralı yerdeki kongrede Erzurum kararları bütün yurda genişletilmiştir.\n"
 "III. 1 numaralı yerdeki kongreye yurdun her yerinden delegeler katılmıştır.\nIV. Turuncu noktayla gösterilen şehirdeki hükûmet 2 numaralı yerdeki kongreyi desteklemiştir.\n\n"
 "<b>Yargıların doğru (D) ya da yanlış (Y) olarak işaretlenmesi aşağıdakilerden hangisidir?</b>",
 ["D - D - Y - Y", "D - D - D - Y", "D - Y - Y - Y", "D - D - Y - D"],
 ["Kavram yanılgısı: Erzurum'a yalnız Doğu illerinden delege gelmiştir.", "Bilgi eksikliği: Sivas'ta Erzurum kararları genişletilmiştir.", "Ters bilgi: İstanbul hükûmeti Sivas Kongresi'ni engellemeye çalışmıştır."],
 "Erzurum'dan Sivas'a geçilmiş, Sivas'ta Erzurum kararları bütün yurda genişletilmiştir. Erzurum'a yalnız Doğu illerinden delege gelmiş, İstanbul hükûmeti Sivas Kongresi'ne karşı çıkmıştır.", "D, D, Y, Y.", cevap="A",
 g=("ust", "V22", [], ["1", "2"], 44), beceri="harita okuma"))

# 10 K10 kartlar4 · orta
S.append(q("görselli", "orta", "K10",
 "Numaralı kartlara Erzurum Kongresi ile ilgili bilgiler yazılmıştır.\n\n<b>Hangi numaralı karttaki bilgi yanlıştır?</b>",
 ["1", "2", "3", "4"],
 ["Doğru kart: Kongre Temmuz–Ağustos 1919'da toplanmıştır.", "Doğru kart: Mustafa Kemal başkan seçilmiştir.", "Doğru kart: Temsil Heyeti seçilmiştir."],
 "Bütün cemiyetler Erzurum'da değil, Sivas Kongresi'nde birleştirilmiştir.", "3. kart yanlış.", cevap="C",
 g=("ust", "V33", ["Temmuz–Ağustos 1919'da toplandı.", "Mustafa Kemal başkan seçildi.", "Bütün cemiyetler birleştirildi.", "Temsil Heyeti seçildi."], [], 32, kart_ek(4)),
 kok_tipi="hata", beceri="hata bulma"))

# 11 K12 ağaç yatay · zor
S.append(q("görselli", "zor", "K12",
 "Yukarıdaki etkinlikte Y1'den başlanarak her yargı doğru (D) ya da yanlış (Y) olarak değerlendirilip ilerlenecektir.\n\n<b>Bütün değerlendirmeleri doğru yapan öğrenci hangi çıkışa ulaşır?</b>",
 ["1", "2", "3", "4"],
 ["Kavram yanılgısı: Temsil Heyeti Erzurum'da seçilmiştir.", "Kavram yanılgısı: Amasya Genelgesi Erzurum Kongresi'ni de duyurmuş, Temsil Heyeti Erzurum'da seçilmiştir.", "Kavram yanılgısı: Amasya Genelgesi Erzurum Kongresi'ni de duyurmuştur."],
 "Havza Genelgesi'nden sonra Mustafa Kemal geri çağrılmıştır (D). Amasya Genelgesi'nde Erzurum'da bir kongre toplanacağı da duyurulmuştur (D). Temsil Heyeti ilk kez Sivas'ta değil Erzurum'da seçilmiştir (Y).", "D → D → Y = 2.", cevap="B",
 g=("gk", "agac", ["Havza Genelgesi'nden sonra Mustafa Kemal İstanbul'a geri çağrıldı.", "Amasya Genelgesi'nde Erzurum'da bir kongre toplanacağı da duyuruldu.",
                   "Temsil Heyeti ilk kez Sivas Kongresi'nde seçildi."]), beceri="değerlendirme"))

# 12 H1 gazete · zor
S.append(q("bağlam + uzun şıklı", "zor", "H1",
 "Görselde Ocak 1920'de Ankara'da yayımlanmaya başlayan bir gazetenin ilk sayfası canlandırılmıştır.\n\n<b>Bu gazetenin Ankara'da çıkarılması aşağıdaki gelişmelerden hangisiyle doğrudan ilişkilendirilebilir?</b>",
 ["İstanbul hükûmetinin Ankara'yı başkent ilan etmesiyle", "İtilaf devletlerinin Ankara'da bir yönetim kurmasıyla",
  "Mebusan Meclisi'nin Ankara'da toplanmasıyla", "Temsil Heyeti'nin Aralık 1919'da Ankara'ya gelerek burayı merkez yapmasıyla"],
 ["Ters bilgi: İstanbul hükûmeti böyle bir karar almamıştır.", "Ters bilgi: Ankara işgal altında değildi.", "Ters bilgi: Mebusan Meclisi İstanbul'da toplanmıştır."],
 "Temsil Heyeti Aralık 1919'da Ankara'ya gelmiş, Ocak 1920'de burada Hâkimiyet-i Milliye gazetesini çıkarmıştır.", "Temsil Heyeti Ankara'da → gazete.", cevap="D",
 g=("ust", "V35", ["HÂKİMİYET-İ MİLLİYE", "Ankara, Ocak 1920 (temsilî)", ""], [], 34), kok_tipi="kaynak", beceri="kaynak yorumlama"))

O = [
 oy("Grafikte Sivas Kongresi'nden sonraki aylarda Temsil Heyeti'ne gelen destek telgraflarının sayısı verilmiştir (temsilî).",
    [("Grafiğe göre dört ayda gelen toplam telgraf sayısını yazınız.", 5, "300."),
     ("Destek telgraflarının artmasının Temsil Heyeti'nin gücüne etkisini açıklayınız.", 10, "Temsil Heyeti'nin milleti temsil ettiği güçlendi; İstanbul hükûmeti karşısında elini güçlendirdi ve Amasya Görüşmeleri'nde tanınmasını kolaylaştırdı.")],
    g=("cizgi", "Destek telgrafları (1919)", DST[0], DST[1], "telgraf")),
 oy("Tabloda hazırlık dönemindeki bazı gelişmeler ve önemleri verilmiştir.",
    [("Tablodaki gelişmelerden Temsil Heyeti'nin kurulduğu kongreyi yazınız.", 5, "Erzurum Kongresi."),
     ("Hazırlık döneminin TBMM'nin açılmasına nasıl zemin hazırladığını açıklayınız.", 10, "Millî irade ilkesi benimsendi, Temsil Heyeti millet adına hareket etti, güçler birleşti ve Ankara merkez oldu; bunlar yeni meclisin açılmasını kolaylaştırdı.")],
    g=ONM),
 oy("Şemada Mustafa Kemal'in Samsun'a çıkışının bazı sonuçları verilmiş, kutular boş bırakılmıştır.",
    [("Boş kutulardan birine yazılabilecek bir sonuç yazınız.", 5, "Havza Genelgesi yayımlandı / Millî Mücadele başladı / halk örgütlendi (biri)."),
     ("Samsun'a çıkışın Millî Mücadele açısından önemini açıklayınız.", 10, "Mücadelenin önderi Anadolu'ya geçti; dağınık direniş tek amaç etrafında örgütlenmeye başladı.")],
    g=("ust", "V18", ["Samsun'a çıkış (19 Mayıs 1919)", "?", "?", "?", "?"], [], 32)),
 oy("Amasya Genelgesi'nde “Milletin bağımsızlığını yine milletin azim ve kararı kurtaracaktır.” denilmiştir.",
    [("Bu ifadede kurtuluşun kime dayandırıldığını yazınız.", 5, "Millete (milletin azim ve kararına)."),
     ("Bu ifadenin padişahlık yönetimi anlayışıyla çelişen yönünü açıklayınız.", 10, "Padişahlıkta egemenlik padişaha aittir; ifade ise kurtuluşu ve kararı millete bırakarak millî egemenliği öne çıkarır.")]),
]
if __name__ == "__main__": set_kaydet("5", 9, S, O, tohum=9)
