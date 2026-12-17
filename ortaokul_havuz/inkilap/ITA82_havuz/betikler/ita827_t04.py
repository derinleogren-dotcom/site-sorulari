from arac import *
from ita827_ortak import *
S = []
# 1 K2 gazete bant · kolay
S.append(q("görselli", "kolay", "K2",
 "Görselde 1920'de İstanbul'da çıkan ve Kuvâ-yı Millîye aleyhine yayın yapan gazeteler canlandırılmıştır. Bu yayınlar Anadolu halkını TBMM'ye karşı kışkırtıyordu.\n\n<b>Bu yayınların etkisini azaltmak amacıyla Ankara'da kurulan kuruluş aşağıdakilerden hangisidir?</b>",
 ["Kuvâ-yı İnzibatiye", "Mebusan Meclisi", "Anadolu Ajansı", "Heyet-i Temsiliye"],
 ["Karıştırılan kavram: Kuvâ-yı İnzibatiye İstanbul hükûmetinin ordusudur.", "Karıştırılan kavram: Mebusan Meclisi İstanbul'daki meclistir.", "Karıştırılan kavram: Heyet-i Temsiliye Sivas Kongresi'nde seçilen yürütme kuruludur, bir haber kuruluşu değildir."],
 "Anadolu Ajansı 6 Nisan 1920'de kurulmuş, Millî Mücadele'ye ilişkin doğru haberleri yurt içine ve dışına duyurarak İstanbul basınının olumsuz etkisini azaltmıştır.", "Anadolu Ajansı.", cevap="C",
 g=("ust", "V24", ["İstanbul gazeteleri, 1920 (temsilî)"], [], 40), beceri="kavram bilgisi"))

# 2 K1 öncüllü · orta
S.append(q("öncüllü", "orta", "K1",
 "Kuvâ-yı İnzibatiye ile ilgili şunlar söylenmiştir:\n\nI. İstanbul hükûmeti tarafından kurulmuştur.\nII. Kuvâ-yı Millîye'ye karşı savaşmak amacıyla bölgelere gönderilmiştir.\nIII. Millî kuvvetler karşısında başarılı olamayarak dağılmıştır.\n\n"
 "<b>Bunlardan hangileri doğrudur?</b>",
 ["Yalnız I", "I ve II", "II ve III", "I, II ve III"],
 ["Eksik değerlendirme: II ve III de doğrudur.", "Eksik değerlendirme: III de doğrudur.", "Eksik değerlendirme: I de doğrudur."],
 "Kuvâ-yı İnzibatiye (Hilafet Ordusu) Nisan 1920'de İstanbul hükûmetince kurulmuş, Kuvâ-yı Millîye'ye karşı gönderilmiş ancak millî kuvvetler karşısında başarısız olarak dağılmıştır.", "I, II ve III.", cevap="D",
 beceri="ayırt etme"))

# 3 K3 V01 · kolay
S.append(q("görselli", "kolay", "K3",
 "Haritada TBMM'ye karşı ayaklanmaların çıktığı bazı yerler numaralarla gösterilmiştir " + HARITA7 + ".\n\n<b>Aşağıdaki numaralı yerlerin hangisinde çıkan ayaklanma İstanbul hükûmetinin kışkırtmasıyla çıkmamıştır?</b>",
 ["1", "3", "6", "7"],
 ["Doğru bilgi: Biga'daki Anzavur ayaklanması İstanbul hükûmetince kışkırtılmıştır.", "Doğru bilgi: Bolu'daki ayaklanma İstanbul hükûmetince kışkırtılmıştır.", "Doğru bilgi: Bozkır ayaklanması İstanbul hükûmetince kışkırtılmıştır."],
 "Kütahya'daki (7) Çerkez Ethem ayaklanması, Kuvâ-yı Millîye'den gelen Ethem'in düzenli orduya katılmak istememesinden çıkmıştır; diğerleri İstanbul hükûmetinin kışkırtmasıyla çıkmıştır.", "7 → Çerkez Ethem.", cevap="D",
 g=("ust", "V01", [], [str(i) for i in range(1, 8)], 36), kok_tipi="olumsuz", beceri="harita okuma"))

# 4 K4 bar · orta
S.append(q("grafikli", "orta", "K4",
 "Grafikte TBMM'nin 1920'de bazı ayaklanma bölgelerine gönderdiği asker sayısı temsilî olarak verilmiştir.\n\n<b>Grafiğe göre en çok asker gönderilen bölgeye gönderilen asker sayısı, en az asker gönderilen bölgeninkinin kaç katıdır?</b>",
 ["2", "3", "4", "5"],
 ["Okuma hatası: Yozgat ile Konya karşılaştırılmış.", "Hesap hatası: Bölme yanlış yapılmış.", "Hesap hatası: Toplam bir değere bölünmüş."],
 "TBMM, İstanbul'a yakın olan ve Ankara ile bağlantıyı tehdit eden Düzce-Hendek bölgesine daha çok kuvvet göndermiştir.", "3000 ÷ 1000 = 3.", cevap="B",
 g=("bar", "Gönderilen asker sayısı (1920)", SEYYARE[0], SEYYARE[1], "asker"), beceri="hesaplama"))

# 5 K5 tablo · orta
S.append(q("bağlam + uzun şıklı", "orta", "K5",
 "Tabloda TBMM'ye karşı çıkan bazı ayaklanmalar ve bu ayaklanmaları bastıran kuvvetler verilmiştir.\n\n<b>Tablodaki bilgilere göre aşağıdakilerden hangisi söylenebilir?</b>",
 ["1920'deki ayaklanmalar düzensiz millî kuvvetlerle, 1921'dekiler ise düzenli ordu birlikleriyle bastırılmıştır.", "Ayaklanmaların tamamı İstanbul hükûmetinin kuvvetlerince bastırılmıştır.",
  "Ayaklanmaların hiçbiri bastırılamamıştır.", "Düzenli ordu, Kuvâ-yı Seyyare'den önce kurulmuştur."],
 ["Tablo okuma hatası: Tabloda İstanbul hükûmetinin kuvvetleri yoktur.", "Tablo okuma hatası: Tablodaki ayaklanmaların hepsi bastırılmıştır.", "Ters çıkarım: Tabloya göre düzenli ordu daha sonraki ayaklanmalarda görülmektedir."],
 "Tabloda 1920'deki Anzavur ve Çapanoğulları ayaklanmalarının Çerkez Ethem komutasındaki düzensiz millî kuvvetlerle (Kuvâ-yı Seyyare), 1921'deki Çerkez Ethem ve Koçgiri ayaklanmalarının ise düzenli ordu birlikleriyle bastırıldığı görülmektedir.", "1920 → Kuvâ-yı Seyyare, 1921 → düzenli ordu.", cevap="A",
 g=("gk", "tablo_svg", ["Ayaklanma", "Bastırıldığı tarih", "Bastıran kuvvet"],
    [["Anzavur (ikinci)", "Nisan 1920", "Ethem'in millî kuvvetleri"], ["Çapanoğulları", "Ağustos 1920", "Kuvâ-yı Seyyare"],
     ["Çerkez Ethem", "Ocak 1921", "Düzenli ordu"], ["Koçgiri", "Haziran 1921", "Düzenli ordu"]], [128, 120, 140]),
 beceri="tablo okuma"))

# 6 K6 eşleştir 3+3 · orta
S.append(q("görselli", "orta", "K6",
 "Şemanın sol sütununda bazı kavramlar, sağ sütununda bu kavramların açıklamaları karışık olarak verilmiştir.\n\n<b>Doğru eşleştirme aşağıdakilerden hangisidir?</b>",
 ["1-a, 2-b, 3-c", "1-c, 2-a, 3-b", "1-b, 2-a, 3-c", "1-b, 2-c, 3-a"],
 ["Karıştırılan kavram: Kuvâ-yı Seyyare TBMM'nin gezici kuvvetidir, İstanbul'un ordusu değildir.", "Karıştırılan kavram: İstiklal Mahkemeleri yargılama yapar, ordu değildir.", "Karıştırılan kavram: Kuvâ-yı İnzibatiye İstanbul hükûmetinin ordusudur."],
 "Kuvâ-yı Seyyare TBMM'nin ayaklanmaları bastırmak için kullandığı gezici kuvvettir; Kuvâ-yı İnzibatiye İstanbul hükûmetinin Kuvâ-yı Millîye'ye karşı kurduğu ordudur; İstiklal Mahkemeleri firarileri ve vatan hainlerini yargılamıştır.", "1-b, 2-a, 3-c.", cevap="C",
 g=("ust", "V14", ["Kuvâ-yı Seyyare", "Kuvâ-yı İnzibatiye", "İstiklal Mahkemeleri",
                   "İstanbul hükûmetinin Kuvâ-yı Millîye'ye karşı kurduğu ordu", "TBMM'nin ayaklanmaları bastırmada kullandığı gezici kuvvet", "Firarileri ve vatan hainlerini yargılayan kurum"], [], 30, eslestir_ek(3)),
 kok_tipi="eşleştirme", beceri="kavram bilgisi"))

# 7 K7 sıralama · kolay
S.append(q("öncüllü", "kolay", "K7",
 "Çerkez Ethem'le ilgili bazı gelişmeler karışık olarak verilmiştir:\n\nI. Yenilince Yunanlılara sığındı.\nII. Anzavur ayaklanmasının bastırılmasında görev aldı.\nIII. Kuvvetlerinin düzenli orduya katılmasını kabul etmedi.\nIV. TBMM'ye karşı ayaklandı.\n\n"
 "<b>Bu gelişmelerin oluş sırası aşağıdakilerden hangisidir?</b>",
 ["II - III - IV - I", "II - IV - III - I", "III - II - IV - I", "I - II - III - IV"],
 ["Sebep-sonuç hatası: Ayaklanma, düzenli orduya katılmayı reddetmenin sonucudur.", "Kronoloji: Anzavur'un bastırılması daha öncedir.", "Kronoloji: Yunanlılara sığınma en son gerçekleşmiştir."],
 "Çerkez Ethem önce komutasındaki millî kuvvetlerle Anzavur'u bastırmış, sonra düzenli orduya katılmayı reddetmiş, TBMM'ye karşı ayaklanmış ve yenilince Yunanlılara sığınmıştır (Ocak 1921).", "II → III → IV → I.", cevap="A",
 kok_tipi="sıralama", beceri="kronoloji"))

# 8 K8 kavram4 · kolay
S.append(q("görselli", "kolay", "K8",
 "Kavram haritasının merkezine “Kuvâ-yı Seyyare” yazılmış, dallardan biri boş bırakılmıştır.\n\n<b>Boş dala aşağıdakilerden hangisi yazılabilir?</b>",
 ["Yozgat'taki Çapanoğulları ayaklanmasını bastırdı.", "İstanbul hükûmetince kuruldu.", "Şeyhülislam fetvasıyla desteklendi.", "Sevr Antlaşması'nı imzaladı."],
 ["Karıştırılan kavram: İstanbul hükûmetinin kurduğu ordu Kuvâ-yı İnzibatiye'dir.", "Ters bilgi: Şeyhülislam fetvası millî kuvvetlere karşıdır.", "İlgisiz: Sevr'i İstanbul hükûmeti imzalamıştır."],
 "Kuvâ-yı Seyyare, Çerkez Ethem komutasında TBMM'ye bağlı gezici bir kuvvettir; Çapanoğulları gibi ayaklanmaların bastırılmasında kullanılmıştır.", "Çapanoğulları'nı bastırdı.", cevap="A",
 g=("ust", "V15", ["TBMM'ye bağlı gezici kuvvet", "Çerkez Ethem komutasında", "Hızlı hareket edebiliyordu", "?", "Kuvâ-yı Seyyare"], [], 28),
 beceri="sınıflama"))

# 9 K9 D/Y belge · zor
S.append(q("görselli", "zor", "K9",
 "Belgede TBMM'nin 1920'de kabul ettiği bir kanundan bir bölüm verilmiştir.\n\n"
 "I. Bu kanunla TBMM yargı yetkisini de kullanmıştır.\nII. Kanun orduda disiplini sağlamayı amaçlamıştır.\n"
 "III. Mahkeme kararları İstanbul hükûmetinin onayından sonra uygulanmıştır.\nIV. Mahkemeler yalnızca azınlıkları yargılamak için kurulmuştur.\n\n"
 "<b>Yargıların doğru (D) ya da yanlış (Y) olarak işaretlenmesi aşağıdakilerden hangisidir?</b>",
 ["D - Y - Y - Y", "D - D - D - Y", "D - D - Y - Y", "Y - D - Y - D"],
 ["Bilgi eksikliği: Kanun orduda disiplini sağlamayı amaçlamıştır.", "Ters bilgi: Kararlar kesindir, İstanbul'un onayı gerekmez.", "Ters bilgi: Mahkemeler TBMM üyelerinden oluştuğu için I doğrudur; IV yanlıştır."],
 "Mahkemeler TBMM üyelerinden oluştuğu için meclis yargı yetkisini de kullanmıştır (D). Kanun firarileri cezalandırarak disiplini amaçlamıştır (D). Kararlar kesindir (III Y). Mahkemeler askerlikten kaçanları ve onlara yardım edenleri yargılamıştır (IV Y).", "D, D, Y, Y.", cevap="C",
 g=("ust", "V06", FIRARI_KANUN, [], 30), beceri="değerlendirme"))

# 10 K11 hipotez-kanıt · orta
S.append(q("bağlam + uzun şıklı", "orta", "K11",
 "Bir öğrenci şu hipotezi kurmuştur: “TBMM'ye karşı çıkan ayaklanmalar, Batı Cephesi'ndeki mücadeleyi olumsuz etkilemiştir.”\n\n<b>Aşağıdakilerden hangisi bu hipotezi destekleyen bir kanıttır?</b>",
 ["Anadolu Ajansı'nın Nisan 1920'de kurulması",
  "Ayaklanmalar sürerken 1920 yazında Yunan ordusunun Bursa ve Uşak'a kadar ilerleyebilmesi",
  "Ankara müftülerinin İstanbul fetvasına karşı fetva yayımlaması",
  "Hıyanet-i Vataniye Kanunu'nun TBMM'de kabul edilmesi"],
 ["İlgisiz kanıt: Ajansın kurulması cephedeki durumu göstermez.", "İlgisiz kanıt: Fetva iç cephedeki bir tedbirdir.", "İlgisiz kanıt: Kanun bir tedbirdir, cephedeki durumu göstermez."],
 "TBMM kuvvetlerinin bir bölümü ayaklanmalarla uğraşırken Yunan ordusu 1920 yazında Bursa ve Uşak'a kadar ilerlemiştir; bu durum hipotezi destekler.", "Yunan ilerleyişi → kanıt.", cevap="B",
 kok_tipi="hipotez", beceri="kanıt değerlendirme"))

# 11 Tip3c varsayım · zor
S.append(q("görselli", "zor", "Tip3c",
 "Görselde 1920'de TBMM'deki bir oturum canlandırılmıştır. Bu oturumda bir milletvekili şöyle demiştir: “İçeride birliği sağlayamazsak cephede düşmanı durdurmamız mümkün olmaz.” (temsilî)\n\n<b>Milletvekilinin bu sözü aşağıdaki varsayımlardan hangisine dayanmaktadır?</b>",
 ["İstanbul hükûmetiyle iş birliği yapılması zorunludur.", "Düşmanla hemen barış yapılmalıdır.",
  "Ayaklanmalar meclisi güçlendirmektedir.", "İç düzen sağlanmadan dış düşmana karşı başarı kazanılamaz."],
 ["Metinde dayanağı yok: Söz İstanbul hükûmetiyle iş birliğinden söz etmez.", "Ters yorum: Söz mücadeleyi sürdürmeyi amaçlar.", "Ters yorum: Söz ayaklanmaları bir tehlike olarak görür."],
 "Milletvekili cephedeki başarıyı içerideki birliğe bağlamaktadır; yani iç düzen sağlanmadan dış düşmana karşı başarı kazanılamayacağını varsaymaktadır.", "İç birlik → dış başarı.", cevap="D",
 g=("ust", "V22", ["TBMM, 1920 (temsilî)"], [], 40), kok_tipi="varsayım", beceri="çıkarım"))

# 12 K13 görüş · zor
S.append(q("görselli", "zor", "K13",
 "Görseldeki öğrenciler (soldan sağa Emre, Zeynep ve Can) Çerkez Ethem hakkında konuşmaktadır.\n\n<b>Hangi öğrencilerin söyledikleri doğrudur?</b>",
 ["Yalnız Emre", "Emre ve Zeynep", "Zeynep ve Can", "Emre, Zeynep ve Can"],
 ["Eksik değerlendirme: Zeynep'in söylediği de doğrudur.", "Hatalı bilgi kabulü: Çerkez Ethem İstanbul'a değil Yunanlılara sığınmıştır.", "Hatalı bilgi kabulü: Can'ın söylediği yanlıştır."],
 "Çerkez Ethem, Kuvâ-yı Millîye döneminde ayaklanmaları bastırarak TBMM'ye hizmet etmiştir; onun ayaklanması düzenli orduya geçişin önemini göstermiştir. Yenilince İstanbul'a değil, Yunanlılara sığınmıştır.", "Emre ve Zeynep.", cevap="B",
 g=("ust", "V34", ["Çerkez Ethem bir dönem ayaklanmaları bastırarak TBMM'ye hizmet etti.", "Onun ayaklanması düzenli orduya geçişin önemini gösterdi.", "Yenilince İstanbul'a sığındı."], [], 30),
 kok_tipi="görüş", beceri="değerlendirme"))

O = [
 oy("Görselde 1920'de bir İstiklal Mahkemesi duruşması canlandırılmıştır. Bu mahkemeler TBMM üyelerinden oluşmuştur.",
    [("İstiklal Mahkemelerinin kurulmasıyla TBMM'nin yasama ve yürütmenin yanında hangi yetkiyi de kullandığını yazınız.", 5, "Yargı yetkisini."),
     ("İstiklal Mahkemelerinin ayaklanmaların önlenmesine katkısını açıklayınız.", 10, "Firarileri, ayaklanmaya katılanları ve vatan hainlerini hızlı ve kesin kararlarla yargılayarak caydırıcılık sağlamış, iç düzeni ve TBMM'nin otoritesini güçlendirmiştir.")],
    g=("ust", "V25", ["İstiklal Mahkemesi, 1920 (temsilî)"], [], 40)),
 oy("Haritada İç Anadolu'daki bazı yerler numaralarla gösterilmiştir (1 Ankara, 2 Yozgat, 3 Zile, 4 Konya).",
    [("2 numaralı yerde TBMM'ye karşı ayaklanan ailenin adını yazınız.", 5, "Çapanoğulları."),
     ("Bu bölgedeki ayaklanmaların TBMM için neden özellikle tehlikeli olduğunu açıklayınız.", 10, "Ayaklanmalar TBMM'nin merkezi Ankara'ya yakın yerlerde çıktığı için meclisin güvenliğini ve Ankara'nın diğer bölgelerle bağlantısını doğrudan tehdit etmiştir.")],
    g=("ust", "V21", [], ["1", "2", "3", "4"], 44)),
 oy("Grafikte 1920 yılının bazı aylarında TBMM'ye karşı çıkan ayaklanmaların sayısı temsilî olarak verilmiştir.",
    [("Grafiğe göre en çok ayaklanmanın çıktığı ayı yazınız.", 5, "Mayıs."),
     ("Nisan ve Mayıs 1920'de ayaklanmaların artmasının nedenlerini açıklayınız.", 10, "TBMM yeni açılmıştı ve otoritesi henüz yerleşmemişti; Şeyhülislam fetvası yayımlanmış, Kuvâ-yı İnzibatiye kurulmuş ve İstanbul hükûmeti halkı meclise karşı kışkırtmıştı.")],
    g=("cizgi", "Ayaklanma sayısı (1920)", AYLIK[0], [("Ayaklanma", AYLIK[1], 2)], "ayaklanma")),
 oy("Şemada Çerkez Ethem Ayaklanması'nın bazı sonuçları verilmiş, bir kutu boş bırakılmıştır.",
    [("Boş kutuya yazılabilecek bir sonuç yazınız.", 5, "Düzenli ordunun otoritesi güçlendi / Kuvâ-yı Millîye dönemi sona erdi."),
     ("Bu ayaklanmanın, düzensiz kuvvetlerle düzenli ordu arasındaki farkı nasıl ortaya koyduğunu açıklayınız.", 10, "Düzensiz kuvvetlerin liderleri merkeze bağlı kalmayıp kendi bildiklerini yapabilmiştir; düzenli ordu ise disiplinli ve TBMM'nin emrindedir. Ethem'in ayaklanması bu farkı göstermiş, düzenli orduya geçişi zorunlu kılmıştır.")],
    g=("ust", "V09", ["Çerkez Ethem Ayaklanması", "Düzenli orduya geçiş hızlandı.", "Ethem Yunanlılara sığındı.", "Batı Cephesi'nde düzen sağlandı.", "?"], [], 28)),
]
if __name__ == "__main__": set_kaydet("7", 4, S, O, tohum=4)
