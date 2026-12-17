from arac import *
S = []
DEL = (["Erzurum Kongresi", "Sivas Kongresi"], [56, 38])
AMS = ["“Vatanın bütünlüğü, milletin bağımsızlığı tehlikededir. İstanbul hükûmeti üzerine aldığı sorumluluğun gereğini yerine getirememektedir. Milletin bağımsızlığını yine milletin azim ve kararı kurtaracaktır.” (Amasya Genelgesi, 22 Haziran 1919)"]

# 1 K2 vapur · kolay
S.append(q("görselli", "kolay", "K2",
 "Görselde Mustafa Kemal'i Mayıs 1919'da İstanbul'dan Samsun'a götüren vapur canlandırılmıştır.\n\n<b>Mustafa Kemal Samsun'a hangi resmî görevle gönderilmiştir?</b>",
 ["9. Ordu Müfettişi", "Temsil Heyeti Başkanı", "TBMM Başkanı", "Sivas Valisi"],
 ["Kronoloji: Temsil Heyeti Erzurum Kongresi'nde kurulmuştur.", "Kronoloji: TBMM Nisan 1920'de açılmıştır.", "Ters bilgi: Mustafa Kemal'in böyle bir görevi olmamıştır."],
 "Mustafa Kemal, 19 Mayıs 1919'da 9. Ordu Müfettişi olarak Samsun'a çıkmıştır.", "Resmî görev → 9. Ordu Müfettişliği.", cevap="A",
 g=("ust", "V03", [], [], 40), beceri="kavram bilgisi"))

# 2 K1 öncüllü · kolay
S.append(q("öncüllü", "kolay", "K1",
 "İstanbul hükûmeti Mustafa Kemal'i Samsun'a gönderirken bazı gerekçeler ileri sürmüştür:\n\n"
 "I. Bölgedeki asayişi sağlamak\nII. Halkın elindeki silahları toplatmak\nIII. İşgallere karşı millî bir mücadele başlatmak\n\n"
 "<b>Bunlardan hangileri İstanbul hükûmetinin resmî gerekçeleri arasında yer alır?</b>",
 ["Yalnız I", "I ve II", "II ve III", "I, II ve III"],
 ["Eksik değerlendirme: Silah toplatma da resmî gerekçedir.", "Karıştırılan amaç: Millî mücadele Mustafa Kemal'in gerçek amacıdır.", "Karıştırılan amaç: III resmî gerekçe değildir."],
 "Hükûmet asayişi sağlamak ve silahları toplatmak gerekçesiyle Mustafa Kemal'i görevlendirmiştir; millî mücadeleyi başlatmak ise Mustafa Kemal'in gerçek amacıdır.", "I ve II.", cevap="B",
 beceri="ayırt etme"))

# 3 K3 harita eşleştirme · orta
S.append(q("görselli", "orta", "K3",
 "Haritada Mustafa Kemal'in 1919'daki çalışmalarıyla ilgili bazı yerler numaralarla gösterilmiştir (1 İstanbul, 2 Samsun, 3 Trabzon, 4 Amasya, 5 Erzurum, 6 Sivas, 7 Ankara).\n\n<b>Aşağıdaki eşleştirmelerden hangisi yanlıştır?</b>",
 ["2 – Mustafa Kemal'in Mayıs 1919'da karaya çıktığı yer", "4 – Kurtuluşun millet eliyle olacağını duyuran genelgenin yayımlandığı yer",
  "3 – Temsil Heyeti'nin ilk kez seçildiği kongrenin toplandığı yer", "6 – Bütün cemiyetlerin birleştirildiği kongrenin toplandığı yer"],
 ["Doğru eşleştirme: Mustafa Kemal Samsun'a çıkmıştır.", "Doğru eşleştirme: Amasya Genelgesi.", "Doğru eşleştirme: Sivas Kongresi."],
 "Temsil Heyeti ilk kez Erzurum Kongresi'nde (5) seçilmiştir; Trabzon'da (3) böyle bir kongre toplanmamıştır.", "Temsil Heyeti → 5 Erzurum.", cevap="C",
 g=("ust", "V21", [], [str(i) for i in range(1, 8)], 40), kok_tipi="olumsuz", beceri="harita okuma"))

# 4 K4 bar · orta
S.append(q("grafikli", "orta", "K4",
 "Grafikte Erzurum ve Sivas kongrelerine katılan delege sayıları verilmiştir (temsilî).\n\n<b>Grafiğe göre Erzurum Kongresi'ne Sivas Kongresi'nden kaç delege fazla katılmıştır?</b>",
 ["12", "16", "18", "20"],
 ["Hesap hatası: Çıkarma eksik yapılmış.", "Hesap hatası: Onlar basamağında hata yapılmış.", "Hesap hatası: Sonuç yuvarlanmış."],
 "Sivas Kongresi'ne daha az delege katılmasına rağmen yurdun her yerinden delegeler geldiği için kongre ulusal niteliktedir.", "56 − 38 = 18.", cevap="C",
 g=("bar", "Kongre delegeleri", DEL[0], DEL[1], "delege"), beceri="hesaplama"))

# 5 K5 tablo · orta
S.append(q("görselli", "orta", "K5",
 "Tabloda Mustafa Kemal'in hazırlık dönemindeki bazı çalışmaları verilmiştir.\n\n<b>Tablodaki bilgilere göre aşağıdakilerden hangisi söylenebilir?</b>",
 ["Kongreler genelgelerden önce toplanmıştır.", "Bütün çalışmalar 1920 yılında yapılmıştır.",
  "Temsil Heyeti Sivas Kongresi'nde ilk kez seçilmiştir.", "Çalışmalar genelgelerle başlamış, kongrelerle sürmüştür."],
 ["Tablo okuma hatası: Genelgeler kongrelerden öncedir.", "Tablo okuma hatası: Çalışmalar 1919'dadır.", "Tablo okuma hatası: Temsil Heyeti Erzurum'da seçilmiştir."],
 "Mustafa Kemal önce Havza ve Amasya genelgeleriyle halka seslenmiş, ardından Erzurum ve Sivas kongreleriyle mücadeleyi örgütlemiştir.", "Genelgeler → kongreler.", cevap="D",
 g=("gk", "tablo_svg", ["Çalışma", "Tarih", "Öne çıkan karar"],
    [["Havza Genelgesi", "Mayıs 1919", "Protesto mitingleri yapılması"], ["Amasya Genelgesi", "Haziran 1919", "Sivas'ta kongre toplanması"],
     ["Erzurum Kongresi", "Temmuz 1919", "Temsil Heyeti'nin seçilmesi"], ["Sivas Kongresi", "Eylül 1919", "Cemiyetlerin birleştirilmesi"]], [130, 90, 168]),
 beceri="tablo okuma"))

# 6 K6 eşleştirme 5+5 · kolay
S.append(q("görselli", "kolay", "K6",
 "Şemanın sol sütununda hazırlık dönemine ait bazı gelişmeler, sağ sütununda bu gelişmelerin öne çıkan özellikleri karışık olarak verilmiştir.\n\n<b>Doğru eşleştirme aşağıdakilerden hangisidir?</b>",
 ["1-c, 2-e, 3-a, 4-d, 5-b", "1-e, 2-c, 3-a, 4-d, 5-b", "1-c, 2-e, 3-d, 4-a, 5-b", "1-c, 2-b, 3-a, 4-d, 5-e"],
 ["Karıştırılan gelişme: Havza ile Amasya genelgeleri yer değiştirmiş.", "Karıştırılan gelişme: Erzurum ile Sivas kongreleri yer değiştirmiş.", "Karıştırılan gelişme: Amasya Genelgesi ile Amasya Görüşmeleri yer değiştirmiş."],
 "Havza Genelgesi'nde mitingler istenmiş, Amasya Genelgesi'nde kurtuluşun millet eliyle olacağı belirtilmiş, Erzurum Kongresi Doğu illerinin temsilcileriyle toplanmış, Sivas'ta cemiyetler birleştirilmiş, Amasya Görüşmeleri'nde İstanbul hükûmeti Temsil Heyeti'ni tanımıştır.", "1-c, 2-e, 3-a, 4-d, 5-b.", cevap="A",
 g=("ust", "V14", ["Havza Genelgesi", "Amasya Genelgesi", "Erzurum Kongresi", "Sivas Kongresi", "Amasya Görüşmeleri",
                   "Doğu illerinin temsilcileriyle toplandı.", "İstanbul hükûmeti Temsil Heyeti'ni tanıdı.", "Protesto mitingleri istendi.",
                   "Bütün cemiyetler birleştirildi.", "Kurtuluşun millet eliyle olacağı belirtildi."], [], 30, eslestir_ek(5)),
 kok_tipi="eşleştirme", beceri="kavram bilgisi"))

# 7 K7 sıralama · kolay
S.append(q("bağlam", "kolay", "K7",
 "Aşağıda Mustafa Kemal'in hazırlık dönemine ait bazı gelişmeler verilmiştir:\n\nI. Sivas Kongresi\nII. Havza Genelgesi\nIII. Erzurum Kongresi\nIV. Amasya Genelgesi\n\n"
 "<b>Bu gelişmelerin oluş sırası aşağıdakilerden hangisidir?</b>",
 ["IV - II - III - I", "II - IV - III - I", "II - III - IV - I", "II - IV - I - III"],
 ["Kronoloji: Havza Genelgesi Amasya'dan öncedir.", "Kronoloji: Amasya Genelgesi Erzurum'dan öncedir.", "Kronoloji: Erzurum Kongresi Sivas'tan öncedir."],
 "Havza Genelgesi (Mayıs 1919), Amasya Genelgesi (Haziran 1919), Erzurum Kongresi (Temmuz–Ağustos 1919), Sivas Kongresi (Eylül 1919).", "II → IV → III → I.", cevap="B",
 kok_tipi="sıralama", beceri="kronoloji"))

# 8 K8 kavram haritası · orta
S.append(q("görselli", "orta", "K8",
 "Kavram haritasının merkezine “Amasya Genelgesi” yazılmış, dallardan biri boş bırakılmıştır.\n\n<b>Boş dala aşağıdakilerden hangisi yazılabilir?</b>",
 ["Temsil Heyeti Ankara'ya taşınacaktır.", "Manda yönetimi kabul edilecektir.", "Saltanat kaldırılacaktır.", "Delegeler Sivas'a gizlice gönderilecektir."],
 ["Kronoloji: Temsil Heyeti Aralık 1919'da Ankara'ya gelmiştir.", "Ters bilgi: Genelgede manda yer almaz.", "Kronoloji: Saltanat 1922'de kaldırılmıştır."],
 "Amasya Genelgesi'nde Sivas'ta bir kongre toplanacağı ve her sancaktan seçilecek delegelerin kimliklerini gizleyerek yola çıkacağı belirtilmiştir.", "Delegeler gizlice → Amasya.", cevap="D",
 g=("ust", "V17", ["Vatanın bütünlüğü tehlikede", "İstanbul hükûmeti görevini yapamıyor", "Sivas'ta kongre toplanacak", "Kurtuluş millet eliyle olacak", "?", "Amasya Genelgesi"], [], 30),
 beceri="sınıflama"))

# 9 K9 D/Y kongre haritası · zor
S.append(q("görselli", "zor", "K9",
 "Haritada iki kongrenin toplandığı yerler numaralarla gösterilmiştir (1 Erzurum, 2 Sivas); turuncu nokta İstanbul'dur.\n\n"
 "I. 1 numaralı yerdeki kongre toplanış bakımından bölgeseldir.\nII. 2 numaralı yerdeki kongrede bütün cemiyetler birleştirilmiştir.\n"
 "III. 1 numaralı yerdeki kongrede Temsil Heyeti seçilmiştir.\nIV. 2 numaralı yerdeki kongre İstanbul hükûmetinin desteğiyle toplanmıştır.\n\n"
 "<b>Yargıların doğru (D) ya da yanlış (Y) olarak işaretlenmesi aşağıdakilerden hangisidir?</b>",
 ["D - D - D - Y", "D - D - Y - Y", "Y - D - D - Y", "D - D - D - D"],
 ["Bilgi eksikliği: Temsil Heyeti Erzurum'da seçilmiştir.", "Bilgi eksikliği: Erzurum Kongresi toplanış bakımından bölgeseldir.", "Ters bilgi: İstanbul hükûmeti Sivas Kongresi'ni engellemeye çalışmıştır."],
 "Erzurum Kongresi bölgesel toplanmış ve Temsil Heyeti'ni seçmiştir; Sivas'ta cemiyetler birleştirilmiştir. İstanbul hükûmeti Sivas Kongresi'ni engellemek istemiştir.", "D, D, D, Y.", cevap="A",
 g=("ust", "V22", [], ["1", "2"], 44), beceri="harita okuma"))

# 10 K10 kartlar · orta
S.append(q("görselli", "orta", "K10",
 "Numaralı kartlara Mustafa Kemal'in hazırlık dönemindeki çalışmalarıyla ilgili bilgiler yazılmıştır.\n\n<b>Hangi numaralı karttaki bilgi yanlıştır?</b>",
 ["2", "3", "4", "5"],
 ["Doğru kart: Havza'da mitingler istenmiştir.", "Doğru kart: Amasya Genelgesi'nde Sivas Kongresi kararı vardır.", "Doğru kart: Temsil Heyeti Erzurum'da seçilmiştir."],
 "Sivas Kongresi'nde Kuvâ-yı Millîye kaldırılmamış, tersine Ali Fuat Paşa Batı Anadolu Kuvâ-yı Millîye Komutanlığına getirilmiştir.", "5. kart yanlış.", cevap="D",
 g=("ust", "V12", ["Samsun'a 19 Mayıs 1919'da çıktı.", "Havza'dan mitingler yapılmasını istedi.", "Amasya'dan Sivas'ta kongre toplanacağını duyurdu.",
                   "Erzurum'da Temsil Heyeti seçildi.", "Sivas'ta Kuvâ-yı Millîye kaldırıldı.", "Temsil Heyeti Aralık 1919'da Ankara'ya geldi."], [], 30, kart_ek(6)),
 kok_tipi="hata", beceri="hata bulma"))

# 11 K12 ağaç · zor
S.append(q("görselli", "zor", "K12",
 "Yukarıdaki ağaçta en üstteki kutudan başlanarak her kutudaki yargı doğru ise “D”, yanlış ise “Y” yolundan ilerlenecektir.\n\n<b>Bütün yargıları doğru değerlendiren öğrenci hangi çıkışa ulaşır?</b>",
 ["1", "2", "3", "4"],
 ["Kavram yanılgısı: Erzurum'da Mebusan Meclisi'nin hemen toplanması istenmiştir.", "Kavram yanılgısı: Havza'da mitingler istenmiştir.", "Kavram yanılgısı: Havza'da mitingler istenmiştir."],
 "Mustafa Kemal Samsun'a 9. Ordu Müfettişi olarak gitmiştir (D). Havza Genelgesi'nde protesto mitingleri istenmiştir (D). Erzurum Kongresi'nde Mebusan Meclisi'nin kapatılması değil, hemen toplanması istenmiştir (Y).", "D → D → Y = 2.", cevap="B",
 g=("ust", "V13", ["Mustafa Kemal Samsun'a 9. Ordu Müfettişi olarak gitti.", "Havza Genelgesi'nde protesto mitingleri istendi.", "Mustafa Kemal Samsun'a kendi isteğiyle, görevsiz gitti.",
                   "Erzurum Kongresi'nde Mebusan Meclisi'nin kapatılması istendi.", "Amasya Genelgesi'nde manda kabul edildi.",
                   "Sivas Kongresi'nde cemiyetler birleştirildi.", "Temsil Heyeti 1919 sonunda Ankara'ya geldi."], [], 30, agac_ek()),
 beceri="değerlendirme"))

# 12 H1 belge · zor
S.append(q("bağlam + uzun şıklı", "zor", "H1",
 "Belgede Amasya Genelgesi'nden bir bölüm verilmiştir.\n\n<b>Belgedeki “Milletin bağımsızlığını yine milletin azim ve kararı kurtaracaktır.” ifadesiyle aşağıdakilerden hangisi vurgulanmıştır?</b>",
 ["Kurtuluşun İtilaf devletlerinin yardımıyla sağlanacağı", "Kurtuluşun İstanbul hükûmetinin kararıyla gerçekleşeceği",
  "Kurtuluşun milletin kendi gücü ve iradesiyle sağlanacağı", "Kurtuluş için bir büyük devletin mandasının kabul edileceği"],
 ["Ters yorum: İtilaf devletleri işgalcidir.", "Ters yorum: Belgede İstanbul hükûmetinin görevini yapamadığı belirtilir.", "Ters yorum: Bu ifade mandayı reddeder."],
 "İfade, kurtuluşun milletin kendi azim ve kararıyla gerçekleşeceğini belirtir; bu, millî egemenlik anlayışının ilk açık ifadesidir.", "Millet → kendi gücü.", cevap="C",
 g=("ust", "V09", AMS, [], 32), kok_tipi="kaynak", beceri="kaynak yorumlama"))

# 13 K13 görüş balon · orta
S.append(q("görselli", "orta", "K13",
 "Görseldeki öğrenciler (soldan sağa Elif, Ali ve Defne) Erzurum Kongresi hakkında konuşmaktadır.\n\n<b>Hangi öğrencinin söylediği doğrudur?</b>",
 ["Elif", "Ali", "Defne", "Hiçbiri"],
 ["Yanlış görüş: Erzurum'da bütün yurdu ilgilendiren kararlar alınmıştır.", "Yanlış görüş: Erzurum'da manda reddedilmiştir.", "Eksik değerlendirme: Elif'in söylediği doğrudur."],
 "Erzurum Kongresi Doğu illerinin temsilcileriyle toplandığı için bölgesel, aldığı kararlar bütün yurdu ilgilendirdiği için ulusaldır.", "Elif doğru.", cevap="A",
 g=("ust", "V15", ["Toplanış bakımından bölgesel, kararlar bakımından ulusaldır.", "Yalnızca Doğu illerini ilgilendiren kararlar alınmıştır.", "Kongrede manda yönetimi kabul edilmiştir."], [], 32),
 kok_tipi="görüş", beceri="değerlendirme"))

O = [
 oy("Görselde Mustafa Kemal'i Mayıs 1919'da İstanbul'dan Samsun'a götüren vapur canlandırılmıştır.",
    [("Mustafa Kemal'in Samsun'a çıktığı tarihi yazınız.", 5, "19 Mayıs 1919."),
     ("Mustafa Kemal'in resmî görevi ile gerçek amacı arasındaki farkı açıklayınız.", 10, "Resmî görevi asayişi sağlamak ve silahları toplatmaktı; gerçek amacı ise halkı örgütleyerek millî mücadeleyi başlatmaktı.")],
    g=("ust", "V03", [], [], 40)),
 oy("Grafikte Erzurum ve Sivas kongrelerine katılan delege sayıları verilmiştir (temsilî).",
    [("İki kongreye katılan toplam delege sayısını yazınız.", 5, "94."),
     ("Sivas Kongresi'ne daha az delege katılmasına rağmen ulusal bir kongre sayılmasının nedenini açıklayınız.", 10, "Delegeler yurdun farklı bölgelerinden gelmiş, alınan kararlar bütün yurdu ilgilendirmiştir; bu nedenle hem toplanış hem karar bakımından ulusaldır.")],
    g=("bar", "Kongre delegeleri", DEL[0], DEL[1], "delege")),
 oy("Belgede Amasya Genelgesi'nden bir bölüm verilmiştir.",
    [("Belgede İstanbul hükûmeti hakkında belirtilen durumu yazınız.", 5, "İstanbul hükûmeti üzerine aldığı sorumluluğun gereğini yerine getirememektedir."),
     ("Amasya Genelgesi'nin “ihtilal beyannamesi” olarak nitelendirilmesinin nedenini açıklayınız.", 10, "İstanbul hükûmeti tanınmayarak millet adına yeni bir yol çizilmiş; Millî Mücadele'nin gerekçesi, amacı ve yöntemi ilk kez açıklanmıştır.")],
    g=("ust", "V09", AMS, [], 32)),
]
if __name__ == "__main__": set_kaydet("5", 1, S, O, tohum=1)
