from arac import *
S = []
ORDU = (["Ekim 1918", "Ocak 1919", "Mayıs 1919"], [400, 200, 50])

# 1 K5 tablo · orta
S.append(q("görselli", "orta", "K5",
 "Tabloda Mondros Ateşkes Antlaşması'nın bazı maddelerinin konuları ve bu maddelerin uygulanmasıyla ortaya çıkan durumlar verilmiştir.\n\n"
 "<b>Tablodaki bilgilere göre aşağıdakilerden hangisi söylenebilir?</b>",
 ["Maddeler, Osmanlı Devleti'nin hem savunma gücünü hem de iletişimini İtilaf denetimine bırakmıştır.",
  "Maddeler yalnızca Osmanlı donanmasını ilgilendirmektedir.", "Maddeler Osmanlı ordusunu güçlendirmeyi amaçlamaktadır.", "Maddeler İtilaf devletlerinin askerlerini Anadolu'dan çıkarmaktadır."],
 ["Eksik değerlendirme: Ordu ve haberleşmeyle ilgili maddeler de vardır.", "Ters bilgi: Ordu terhis edilmektedir.", "Ters bilgi: Maddeler işgale zemin hazırlamaktadır."],
 "Mondros'un maddeleri Osmanlı Devleti'nin savunma gücünü elinden almış, ulaşım ve haberleşmeyi İtilaf denetimine bırakmıştır.", "Ordu + gemi + haberleşme → savunma ve iletişim denetimde.",
 g=("gk", "tablo_svg", ["Maddenin konusu", "Uygulamadaki sonucu"],
    [["Ordunun terhisi", "Asker sayısı çok azaldı."], ["Savaş gemilerinin teslimi", "Donanma işlevsiz kaldı."],
     ["Telgraf ve telsizin denetimi", "Haberleşme İtilaf'ın eline geçti."], ["Demiryollarının denetimi", "Asker sevkiyatı denetlendi."]], [170, 218]),
 beceri="tablo okuma"))

# 2 K1 öncüllü · zor
S.append(q("öncüllü", "zor", "K1",
 "15 Mayıs 1919'da İzmir'in Yunanlar tarafından işgal edilmesinden sonra şu gelişmeler yaşanmıştır:\n\n"
 "I. Gazeteci Hasan Tahsin, işgalci askerlere ilk kurşunu atmıştır.\nII. İstanbul'da ve Anadolu'nun pek çok yerinde protesto mitingleri düzenlenmiştir.\n"
 "III. Batı Anadolu'da halk, düzenli ordu olmadan silahlı direniş birlikleri kurmaya başlamıştır.\n\n"
 "<b>Bu gelişmelerden hangileri halkın işgallere karşı tepkisini gösterir?</b>",
 ["I, II ve III", "Yalnız II", "I ve II", "II ve III"],
 ["Eksik değerlendirme: Hasan Tahsin'in ilk kurşunu ve silahlı direniş de halkın tepkisidir.", "Eksik değerlendirme: Silahlı direniş birlikleri de halkın tepkisidir.", "Eksik değerlendirme: Hasan Tahsin'in ilk kurşunu da halkın tepkisidir."],
 "İzmir'in işgali halkı derinden etkilemiş; silahlı ve silahsız tepkiler birlikte görülmüştür.", "Üç gelişme de halkın tepkisidir.", cevap="A", beceri="çıkarım"))

# 3 K2 miting · kolay
S.append(q("görselli", "kolay", "K2",
 "Görselde Mayıs 1919'da İstanbul'da düzenlenen bir mitingdeki pankartlar canlandırılmıştır.\n\n<b>Bu miting aşağıdakilerden hangisine tepki olarak düzenlenmiştir?</b>",
 ["İzmir'in Yunanlar tarafından işgal edilmesine", "Meşrutiyet'in ilan edilmesine", "Trablusgarp'ın İtalyanlarca alınmasına", "Osmanlı Devleti'nin savaşa girmesine"],
 ["Kronoloji: Meşrutiyet 1908'de ilan edilmiştir.", "Kronoloji: Trablusgarp 1911-1912'de kaybedilmiştir.", "Kronoloji: Osmanlı Devleti 1914'te savaşa girmiştir."],
 "İzmir'in işgali üzerine İstanbul'da Fatih, Üsküdar ve Sultanahmet'te büyük mitingler düzenlenmiştir.", "Mayıs 1919 + İzmir pankartı → İzmir'in işgali.",
 g=("ust", "V06", ["İZMİR TÜRK'TÜR, TÜRK KALACAK!", "İŞGALİ PROTESTO EDİYORUZ"], [], 32), beceri="görsel okuma"))

# 4 K7 sıralama · kolay
S.append(q("bağlam", "kolay", "K7",
 "Mondros'tan sonra yaşanan bazı gelişmeler şunlardır:\n\n"
 "I. Meclis-i Mebusan'ın kapatılması (Aralık 1918)\nII. İzmir'in Yunanlar tarafından işgal edilmesi\nIII. Mondros Ateşkes Antlaşması'nın imzalanması\nIV. Paris Barış Konferansı'nın toplanması (Ocak 1919)\n\n"
 "<b>Bu gelişmelerin oluş sırasına göre dizilişi aşağıdakilerden hangisidir?</b>",
 ["III - I - IV - II", "III - IV - I - II", "I - III - IV - II", "III - I - II - IV"],
 ["Kronoloji: Meclis-i Mebusan Paris'ten önce kapatılmıştır.", "Kronoloji: Mondros her şeyden önce imzalanmıştır.", "Kronoloji: İzmir Paris'ten sonra işgal edilmiştir."],
 "Mondros (Ekim 1918), Meclis-i Mebusan'ın kapatılması (Aralık 1918), Paris Barış Konferansı (Ocak 1919), İzmir'in işgali (Mayıs 1919).", "III → I → IV → II.", cevap="A",
 kok_tipi="sıralama", beceri="kronoloji"))

# 5 K3 olumsuz harita · orta
S.append(q("görselli", "orta", "K3",
 "Haritada Mondros'tan sonra işgal edilen bazı yerler numaralarla gösterilmiştir (1 İstanbul, 2 İzmir, 3 Antalya, 4 Adana, 5 Musul, 6 Kars).\n\n<b>Bu yerlerle ilgili aşağıdakilerden hangisi yanlıştır?</b>",
 ["4 numaralı yer İtalyanlar tarafından işgal edilmiştir.", "2 numaralı yer Yunanlar tarafından işgal edilmiştir.",
  "3 numaralı yer İtalyanlar tarafından işgal edilmiştir.", "5 numaralı yer İngilizler tarafından işgal edilmiştir."],
 ["Doğru bilgi: İzmir'i Yunanlar işgal etmiştir.", "Doğru bilgi: Antalya'yı İtalyanlar işgal etmiştir.", "Doğru bilgi: Musul'u İngilizler işgal etmiştir."],
 "Adana ve çevresi Fransızlar tarafından işgal edilmiştir.", "4 Adana → Fransız.",
 g=("ust", "V03", [], ["1", "2", "3", "4", "5", "6"], 44), kok_tipi="olumsuz", beceri="harita okuma"))

# 6 K4 grafik · orta
S.append(q("grafikli", "orta", "K4",
 "Grafikte Mondros'tan sonra Osmanlı ordusundaki asker sayısının değişimi temsilî olarak verilmiştir.\n\n"
 "<b>Grafiğe göre Ekim 1918'den Mayıs 1919'a kadar asker sayısı yüzde kaç azalmıştır?</b>",
 ["%50", "%75", "%80", "%87,5"],
 ["Hesap hatası: Yalnız Ocak 1919'a kadarki azalma hesaplanmış.", "Hesap hatası: 300 ÷ 400 alınmış.", "Hesap hatası: Oran yanlış kurulmuş."],
 "Mondros'un ordunun terhisine ilişkin maddesi Osmanlı Devleti'nin savunma gücünü büyük ölçüde ortadan kaldırmıştır.", "(400 − 50) ÷ 400 = %87,5.", cevap="D",
 g=("bar", "Ordudaki asker sayısı (temsilî)", ORDU[0], ORDU[1], "bin kişi"), beceri="hesaplama"))

# 7 K6 eşleştirme 4+4 · kolay
S.append(q("görselli", "kolay", "K6",
 "Şemanın sol sütununda Mondros'tan sonra işgal edilen bazı yerler, sağ sütununda işgalci devletler karışık olarak verilmiştir.\n\n<b>Doğru eşleştirme aşağıdakilerden hangisidir?</b>",
 ["1-c, 2-d, 3-a, 4-b", "1-c, 2-a, 3-d, 4-b", "1-d, 2-c, 3-a, 4-b", "1-c, 2-d, 3-b, 4-a"],
 ["Karıştırılan devlet: Antalya ile Adana'nın işgalcileri yer değiştirmiş.", "Karıştırılan devlet: İzmir ile Antalya'nın işgalcileri yer değiştirmiş.", "Karıştırılan devlet: Adana ile Musul'un işgalcileri yer değiştirmiş."],
 "İzmir'i Yunanlar, Antalya'yı İtalyanlar, Adana'yı Fransızlar, Musul'u İngilizler işgal etmiştir.", "1-c, 2-d, 3-a, 4-b.",
 g=("ust", "V34", ["İzmir", "Antalya", "Adana", "Musul", "Fransa", "İngiltere", "Yunanistan", "İtalya"], [], 40, eslestir_ek(4)),
 kok_tipi="eşleştirme", beceri="sınıflama"))

# 8 K9 D/Y Boğaz haritası · orta
S.append(q("görselli", "orta", "K9",
 "Haritada Ege Denizi'nden İstanbul'a uzanan bir ok ile bazı yerler gösterilmiştir (1 Limni Adası, 2 Çanakkale, 3 İstanbul).\n\n"
 "I. Mondros Ateşkes Antlaşması 1 numaralı adanın limanında imzalanmıştır.\nII. Antlaşmaya göre Boğazlar İtilaf gemilerine açılmıştır.\n"
 "III. Antlaşmaya göre Boğazlardaki tabyalar Osmanlı askerinin elinde kalmıştır.\nIV. Ok, Yunan donanmasının İzmir'e çıkarma yapmak için izlediği yolu gösterir.\n\n"
 "<b>Yargıların doğru (D) ya da yanlış (Y) olarak işaretlenmesi aşağıdakilerden hangisidir?</b>",
 ["D - D - Y - Y", "D - D - D - Y", "D - Y - Y - D", "Y - D - Y - Y"],
 ["Kavram yanılgısı: Boğaz tabyaları İtilaf devletlerince işgal edilmiştir.", "Harita okuma: Ok İstanbul'a uzanır, İzmir'e değil.", "Bilgi eksikliği: Mondros Limni Adası'ndaki Mondros Limanı'nda imzalanmıştır."],
 "Mondros Limni'de imzalanmış, Boğazlar açılmış ve tabyalar işgal edilmiş, İtilaf donanması İstanbul'a gelmiştir.", "D, D, Y, Y.", cevap="A",
 g=("ust", "V20", [], ["1", "2", "3"], 44), beceri="harita okuma"))

# 9 K13 görüş · orta
S.append(q("görselli", "orta", "K13",
 "Görselde soldan sağa Defne, Emre ve Elif, Mondros'tan sonra Osmanlı yönetiminin tutumu hakkında konuşmaktadır.\n\n<b>Hangi öğrencilerin söyledikleri tarihî gerçeklerle uyumludur?</b>",
 ["Defne ve Elif", "Yalnız Defne", "Emre ve Elif", "Defne ve Emre"],
 ["Eksik değerlendirme: Elif'in sözü de doğrudur.", "Ters bilgi: Emre'nin sözü yanlıştır.", "Ters bilgi: Osmanlı yönetimi işgallere silahla karşı koymamıştır."],
 "Osmanlı yönetimi İtilaf devletleriyle iyi geçinmeyi seçmiş, Meclis-i Mebusan'ı kapatmış, millî direnişi desteklememiştir.", "Defne D, Emre Y, Elif D.",
 g=("ust", "V12", ["Padişah, İtilaf devletlerinin isteklerine uyarak saltanatı korumaya çalıştı.", "İstanbul hükûmeti İzmir'in işgaline orduyla karşılık verdi.", "Meclis-i Mebusan kapatılınca halkın sesi yönetime ulaşamaz oldu."], [], 36),
 kok_tipi="görüş", beceri="değerlendirme"))

# 10 Tip3k karar · zor
S.append(q("uzun şıklı + görselli", "zor", "Tip3k",
 "Görselde Kasım 1918'de bir cephanelik önünde nöbet tutan asker ve depoya ulaşan emir canlandırılmıştır. Depo komutanı, Mustafa Kemal'in Mondros karşısındaki tutumunu benimseyen bir subaydır.\n\n"
 "<b>Bu subayın alacağı karar aşağıdakilerden hangisi olur?</b>",
 ["Teslimi mümkün olduğunca geciktirip silah ve cephanenin bir bölümünü Anadolu'nun güvenli yerlerine taşır.",
  "Emri hemen uygular ve bütün silahları eksiksiz olarak İtilaf temsilcilerine teslim eder.",
  "Depoyu boşaltarak silahları İtilaf devletlerinin denetimindeki limanlara gönderir.",
  "Deposunu kapatıp askerlerini terhis eder ve görevinden ayrılır."],
 ["Ters tutum: Mustafa Kemal silahların teslimine karşı çıkmıştır.", "Ters tutum: Silahlar düşmanın eline geçer.", "Ters tutum: Mustafa Kemal ordunun dağıtılmasını istememiştir."],
 "Mustafa Kemal ve onu destekleyen komutanlar silahların teslimini geciktirmiş, cephanenin bir bölümünü Anadolu'ya kaçırmıştır.", "MK tutumu → silahları koruma.",
 g=("ust", "V26", ["EMİR: Depodaki toplar ve cephane İtilaf denetimine teslim edilecektir."], [], 42), kok_tipi="karar", beceri="karar verme"))

# 11 K11 hipotez-kanıt · kolay
S.append(q("bağlam", "kolay", "K11",
 "Bir öğrenci şu hipotezi kurmuştur: “Mondros'tan sonra halk, işgallere karşı kendi imkânlarıyla örgütlenmeye başlamıştır.”\n\n<b>Aşağıdakilerden hangisi bu hipotezi destekleyen bir kanıttır?</b>",
 ["Farklı bölgelerde Müdafaa-i Hukuk cemiyetlerinin kurulması", "Meclis-i Mebusan'ın padişah tarafından kapatılması",
  "Boğazların İtilaf devletlerine açılması", "Paris Barış Konferansı'nın toplanması"],
 ["İlgisiz kanıt: Bu, Osmanlı yönetiminin tutumudur.", "İlgisiz kanıt: Bu, Mondros'un bir maddesidir.", "İlgisiz kanıt: Konferans İtilaf devletlerince toplanmıştır."],
 "Halk, işgallere karşı bölgesel millî cemiyetler kurarak örgütlenmiştir.", "Müdafaa-i Hukuk cemiyetleri → halkın örgütlenmesi.", kok_tipi="hipotez", beceri="kanıt değerlendirme"))

# 12 H1 resmî belge · zor
S.append(q("görselli", "zor", "H1",
 "Görselde İzmir'in işgalinden sonra İstanbul hükûmetinin yayımladığı bir bildiri temsilî olarak verilmiştir.\n\n<b>Bu belgeye göre İstanbul hükûmetinin tutumu ile ilgili aşağıdakilerden hangisi söylenebilir?</b>",
 ["İşgallere karşı direnmek yerine İtilaf devletlerinin vereceği karara güvenmeyi seçmiştir.", "Halkı işgallere karşı silahlı direnişe çağırmıştır.",
  "Mustafa Kemal'e Anadolu'da direnişi örgütleme görevi vermiştir.", "İtilaf devletleriyle bütün ilişkilerini kesmiştir."],
 ["Ters bilgi: Bildiri sakin kalmayı istemektedir.", "Dayanaksız: Belgede böyle bir görevlendirme yoktur.", "Ters bilgi: Bildiri İtilaf'ın adaletine güvenmektedir."],
 "İstanbul hükûmeti işgallere karşı direnişi zararlı görmüş, sorunun barış konferansında İtilaf devletlerince çözüleceğini düşünmüştür.", "Sükûnet + İtilaf'ın adaleti → direnmeme.",
 g=("ust", "V08", ["BİLDİRİ (temsilî)", "Halkımız sükûnetini korumalı, işgal kuvvetlerine karşı hiçbir harekette bulunmamalıdır. Hakkımızı, barış konferansında İtilaf devletlerinin adaletinden bekliyoruz."], [], 38),
 beceri="kaynak yorumlama"))

O = [
 oy("Haritada Mondros'tan sonra işgal edilen bazı yerler numaralarla gösterilmiştir (1 İstanbul, 2 İzmir, 3 Antalya, 4 Adana, 5 Musul, 6 Kars).",
    [("2, 3 ve 4 numaralı yerleri işgal eden devletleri yazınız.", 6, "2 İzmir: Yunanistan; 3 Antalya: İtalya; 4 Adana: Fransa (her biri 2 puan)."),
     ("Bu işgallerin halkın tutumunu nasıl etkilediğini açıklayınız.", 9, "İşgaller halkın tepkisini artırdı; mitingler yapıldı, Müdafaa-i Hukuk cemiyetleri kuruldu, silahlı direniş başladı.")],
    g=("ust", "V03", [], ["1", "2", "3", "4", "5", "6"], 44)),
 oy("Grafikte Mondros'tan sonra Osmanlı ordusundaki asker sayısının değişimi temsilî olarak verilmiştir.",
    [("Grafiğe göre Ekim 1918 ile Ocak 1919 arasındaki azalmayı bin kişi olarak yazınız.", 5, "200 bin kişi."),
     ("Ordunun terhis edilmesinin Millî Mücadele'nin başlangıcında yarattığı güçlüğü açıklayınız.", 10, "Düzenli ordu olmadığından direniş önce halkın kurduğu yerel birliklerle (Kuvâ-yı Millîye) başladı; silah ve asker bulmak zorlaştı.")],
    g=("bar", "Ordudaki asker sayısı (temsilî)", ORDU[0], ORDU[1], "bin kişi")),
 oy("23 Mayıs 1919'da Sultanahmet Meydanı'nda İzmir'in işgalini protesto etmek için büyük bir miting düzenlendi. Halide Edip bu mitingde halka seslendi.",
    [("Bu mitingin düzenlenme nedenini yazınız.", 5, "İzmir'in Yunanlar tarafından işgal edilmesi."),
     ("Mitinglerin halkın tutumu açısından taşıdığı anlamı açıklayınız.", 10, "Halkın işgalleri kabul etmediğini, millî bilincin uyandığını ve dünyaya haklılığını duyurmak istediğini gösterir.")]),
 oy("Mondros'tan sonra bazı kişiler kurtuluşun büyük bir devletin mandasında olduğunu savunurken bazıları da millî cemiyetler kurarak bağımsızlığı korumaya çalıştı.",
    [("Manda ve himaye düşüncesini savunan bir cemiyet adı yazınız.", 5, "Wilson Prensipleri Cemiyeti ya da İngiliz Muhipleri Cemiyeti."),
     ("Manda düşüncesi ile millî cemiyetlerin bakış açısı arasındaki farkı açıklayınız.", 10, "Manda düşüncesi kurtuluşu yabancı bir devletin korumasında arar ve bağımsızlıktan vazgeçer; millî cemiyetler ise milletin kendi gücüyle bağımsızlığı korumayı savunur.")]),
]
if __name__ == "__main__": set_kaydet("3", 4, S, O, tohum=1)
