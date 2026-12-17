from arac import *
S = []
SUBE = (["Aralık 1918", "Mart 1919", "Mayıs 1919", "Haziran 1919"], [("Şube sayısı", [5, 12, 20, 34], 0)])

# 1 K2 rıhtım · kolay
S.append(q("görselli", "kolay", "K2",
 "Görselde Kasım 1918'de İstanbul'da rıhtımdan İtilaf gemilerine bakan bir öğretmen ve söylediği söz canlandırılmıştır.\n\n<b>Öğretmenin sorusuna verilebilecek en doğru yanıt aşağıdakilerden hangisidir?</b>",
 ["Mondros ile Boğazlar İtilaf devletlerinin gemilerine açılmıştı.", "Osmanlı donanması gemileri İstanbul'a kendisi davet etmişti.",
  "Gemiler Paris Barış Konferansı'nın kararıyla gelmişti.", "Boğazlar savaş boyunca hiç kapatılmamıştı."],
 ["Dayanaksız: Davet söz konusu değildir.", "Kronoloji: Konferans Ocak 1919'da toplanmıştır.", "Ters bilgi: Boğazlar savaşta kapatılmıştı."],
 "Mondros'un ilk maddesiyle Boğazlar İtilaf devletlerine açılmış, Boğaz tabyaları işgal edilmiştir.", "Boğazlar açıldı → gemiler geçti.",
 g=("ust", "V25", ["Çanakkale'de geçemedikleri Boğazlardan bu gemiler bugün nasıl geçebildi?"], [], 40), beceri="görsel okuma"))

# 2 K1 öncüllü · orta
S.append(q("öncüllü", "orta", "K1",
 "Mondros'tan sonra yaşanan bazı gelişmeler şunlardır:\n\n"
 "I. Meclis-i Mebusan kapatılarak yönetim padişah ve hükûmetin elinde toplandı.\n"
 "II. İstanbul hükûmeti, işgallere karşı silahlı direnişe geçen grupları devlete karşı gelmekle suçladı.\n"
 "III. Hükûmet, İngilizlerin İskenderun'a asker çıkarmasına karşı ateşle karşılık verilmesini emretti.\n\n"
 "<b>Bunlardan hangileri Osmanlı yönetiminin Mondros karşısındaki tutumunu yansıtır?</b>",
 ["I ve II", "Yalnız I", "II ve III", "I, II ve III"],
 ["Eksik değerlendirme: II de yönetimin tutumudur.", "Karıştırılan kişi: İskenderun'a karşı çıkan Mustafa Kemal'dir.", "Karıştırılan kişi: III, Mustafa Kemal'in tutumudur."],
 "Osmanlı yönetimi meclisi kapatmış, millî direnişi isyan saymıştır; İskenderun çıkarmasına karşı çıkılmasını isteyen Mustafa Kemal'dir.", "I ve II.", cevap="A", beceri="çıkarım"))

# 3 K5 tablo X · orta
S.append(q("görselli", "orta", "K5",
 "Tabloda Mondros'tan sonraki bazı gelişmelerin hangi kesimin tutumunu yansıttığı (X) ile işaretlenmiştir.\n\n<b>Tablodaki işaretlemelerden hangisi yanlıştır?</b>",
 ["1. satır", "2. satır", "3. satır", "4. satır"],
 ["Doğru işaret: Meclisi padişah kapatmıştır.", "Doğru işaret: Silahları saklamaya Mustafa Kemal önem vermiştir.", "Doğru işaret: Redd-i İlhak halkın kurduğu cemiyettir."],
 "Sultanahmet mitingi halkın tepkisidir; Osmanlı yönetimi mitingleri düzenlememiştir.", "4. satır → Halk olmalı.", cevap="D",
 g=("gk", "tablo_svg", ["Gelişme", "Yönetim", "M. Kemal", "Halk"],
    [["1. Meclis-i Mebusan'ın kapatılması", "X", "", ""], ["2. Silahların teslimini geciktirme", "", "X", ""],
     ["3. Redd-i İlhak'ın kurulması", "", "", "X"], ["4. Sultanahmet mitingi", "X", "", ""]], [196, 64, 64, 64]),
 beceri="tablo okuma"))

# 4 K4 çizgi · orta
S.append(q("grafikli", "orta", "K4",
 "Grafikte bir bölgede kurulan Müdafaa-i Hukuk cemiyeti şubelerinin sayısı temsilî olarak verilmiştir.\n\n"
 "<b>Grafiğe göre şube sayısındaki en büyük artış kaç olmuştur?</b>",
 ["7", "8", "12", "14"],
 ["Hesap hatası: Aralık-Mart artışı alınmış.", "Hesap hatası: Mart-Mayıs artışı alınmış.", "Hesap hatası: Mart değeri alınmış."],
 "İzmir'in işgalinden sonra halkın örgütlenmesi hızlanmış, cemiyetler çoğalmıştır.", "Mayıs-Haziran: 34 − 20 = 14.", cevap="D",
 g=("cizgi", "Müdafaa-i Hukuk şubeleri (temsilî)", SUBE[0], SUBE[1], "şube"), beceri="hesaplama"))

# 5 K6 eşleştirme · kolay
S.append(q("görselli", "kolay", "K6",
 "Şemada bazı millî cemiyetler ve kuruldukları bölgeler verilmiştir.\n\n<b>Doğru eşleştirme aşağıdakilerden hangisidir?</b>",
 ["I-b, II-d, III-a, IV-c", "I-d, II-b, III-a, IV-c", "I-b, II-d, III-c, IV-a", "I-a, II-d, III-b, IV-c"],
 ["Karıştırılan bölge: Trakya ile Doğu Anadolu yer değiştirmiş.", "Karıştırılan bölge: Batı Anadolu ile Adana yer değiştirmiş.", "Karıştırılan bölge: Trakya ile Batı Anadolu yer değiştirmiş."],
 "Trakya-Paşaeli Edirne'de, Şark Vilayetleri Erzurum'da, Redd-i İlhak İzmir'de, Kilikyalılar Adana çevresinde kurulmuştur.", "I-b, II-d, III-a, IV-c.",
 g=("gk", "eslestir", [("I", "Trakya-Paşaeli"), ("II", "Şark Vilayetleri Müdafaa-i Hukuk"), ("III", "Redd-i İlhak"), ("IV", "Kilikyalılar")],
    [("a", "İzmir ve Batı Anadolu"), ("b", "Edirne ve Trakya"), ("c", "Adana ve çevresi"), ("d", "Erzurum ve Doğu Anadolu")], "Cemiyet", "Bölge"),
 kok_tipi="eşleştirme", beceri="sınıflama"))

# 6 K8 zaman şeridi 6 · kolay
S.append(q("görselli", "kolay", "K8",
 "Zaman şeridinde Mondros'tan sonraki bazı gelişmeler tarih sırasıyla verilmiş, kesikli kutu boş bırakılmıştır.\n\n<b>Kesikli kutuya aşağıdakilerden hangisi yazılmalıdır?</b>",
 ["Paris Barış Konferansı toplandı", "Mondros imzalandı", "İzmir işgal edildi", "Sultanahmet mitingi yapıldı"],
 ["Kronoloji: Mondros ilk sıradadır.", "Kronoloji: İzmir Mayıs 1919'da işgal edilmiştir.", "Kronoloji: Miting İzmir'in işgalinden sonradır."],
 "Paris Barış Konferansı 18 Ocak 1919'da toplanmıştır.", "Aralık 1918 ile Mart 1919 arası → Paris.",
 g=("ust", "V31", ["Ekim 1918 · Mondros imzalandı", "Kasım 1918 · İtilaf donanması İstanbul'da", "Aralık 1918 · Meclis-i Mebusan kapatıldı", "Ocak 1919 · ?",
                   "Mart 1919 · Antalya işgal edildi", "Mayıs 1919 · İzmir işgal edildi"], [], 30), beceri="kronoloji"))

# 7 K9 D/Y harita · orta
S.append(q("görselli", "orta", "K9",
 "Haritada Mondros'tan sonra işgal edilen bazı yerler numaralarla gösterilmiştir (1 İstanbul, 2 İzmir, 3 Antalya, 4 Konya, 5 Adana, 6 Antep, 7 Urfa, 8 Musul).\n\n"
 "I. 3 ve 4 numaralı yerleri aynı devlet işgal etmiştir.\nII. 6 ve 7 numaralı yerler Yunanlar tarafından işgal edilmiştir.\n"
 "III. 8 numaralı yer, ateşkes imzalandıktan sonra işgal edilmiştir.\nIV. 5 numaralı yeri Fransızlar işgal etmiştir.\n\n"
 "<b>Yargıların doğru (D) ya da yanlış (Y) olarak işaretlenmesi aşağıdakilerden hangisidir?</b>",
 ["D - Y - D - D", "D - D - D - D", "Y - Y - D - D", "D - Y - Y - D"],
 ["Kavram yanılgısı: Antep ve Urfa'yı önce İngilizler işgal etmiştir.", "Kavram yanılgısı: Antalya ve Konya İtalyan işgalindedir.", "Kavram yanılgısı: Musul ateşkesten sonra işgal edilmiştir."],
 "Antalya ve Konya İtalyanlarca; Antep ve Urfa önce İngilizlerce; Musul ateşkesten sonra İngilizlerce; Adana Fransızlarca işgal edilmiştir.", "D, Y, D, D.", cevap="A",
 g=("ust", "V18", [], [str(i) for i in range(1, 9)], 44), beceri="harita okuma"))

# 8 K13 görüş · orta
S.append(q("görselli", "orta", "K13",
 "Görselde soldan sağa Defne, Emre ve Elif, Mustafa Kemal'in Mondros'tan sonraki tutumu hakkında konuşmaktadır.\n\n<b>Hangi öğrencilerin görüşü doğrudur?</b>",
 ["Defne ve Emre", "Yalnız Defne", "Emre ve Elif", "Defne, Emre ve Elif"],
 ["Eksik değerlendirme: Emre'nin görüşü de doğrudur.", "Ters bilgi: Elif'in görüşü yanlıştır.", "Ters bilgi: Mustafa Kemal İtilaf ile iş birliğine karşıdır."],
 "Mustafa Kemal ordunun dağıtılmasına karşı çıkmış, İstanbul'da çözüm aramış, İtilaf ile iş birliğini reddetmiştir.", "Defne D, Emre D, Elif Y.",
 g=("ust", "V12", ["Mustafa Kemal ordunun dağıtılmasını istemedi.", "İstanbul'a gelince kurtuluş için hükûmet çevreleriyle görüştü.", "İtilaf devletleriyle iş birliği yapmayı savundu."], [], 36),
 kok_tipi="görüş", beceri="değerlendirme"))

# 9 K12 ağaç taban · zor
S.append(q("görselli", "zor", "K12",
 "Yukarıdaki ağaçta en üstteki kutudan başlanarak her kutudaki yargı doğru ise “D”, yanlış ise “Y” yolundan ilerlenecektir.\n\n<b>Bütün yargıları doğru değerlendiren öğrenci hangi çıkışa ulaşır?</b>",
 ["2", "3", "4", "6"],
 ["Kavram yanılgısı: Sultanahmet mitingi işgalden sonradır.", "Kavram yanılgısı: Meclisi padişah kapatmıştır.", "Kavram yanılgısı: Mondros'u Rauf Bey imzalamıştır."],
 "Mondros'u Rauf Bey imzalamıştır (D). Meclis-i Mebusan'ı Mustafa Kemal değil Vahdettin kapatmıştır (Y). Sultanahmet mitingi İzmir'in işgalinden sonra yapılmıştır (D).", "D → Y → D = 3.", cevap="B",
 g=("ust", "V14", ["Mondros'u Osmanlı adına Rauf Bey imzaladı.", "Meclis-i Mebusan'ı Mustafa Kemal kapattı.", "Mondros Ağustos 1914'te imzalandı.",
                   "İzmir Yunanlarca işgal edildi.", "Sultanahmet mitingi İzmir'in işgalinden sonra yapıldı.", "Antalya'yı İtalyanlar işgal etti.", "Ordu terhis edildi."], [], 30, agac_ek()),
 beceri="değerlendirme"))

# 10 Tip3c varsayım · zor
S.append(q("bağlam", "zor", "Tip3c",
 "Padişah Vahdettin Aralık 1918'de Meclis-i Mebusan'ı kapattı. Böylece halkın seçtiği temsilciler yönetimde söz sahibi olamadı.\n\n"
 "<b>Meclis-i Mebusan kapatılmasaydı aşağıdakilerden hangisinin gerçekleşmesi beklenirdi?</b>",
 ["Halkın temsilcileri işgallere karşı yönetime baskı yapabilir, millî iradeyi dile getirebilirdi.", "Mondros Ateşkes Antlaşması hiç imzalanmazdı.",
  "Osmanlı ordusu terhis edilmeden savaşa devam ederdi.", "İtilaf devletleri Boğazlardan hiç geçemezdi."],
 ["Kronoloji: Mondros meclis kapatılmadan önce imzalanmıştı.", "Dayanaksız: Savaş sona ermişti.", "Dayanaksız: Boğazlar Mondros ile açılmıştı."],
 "Meclisin kapatılması millî iradenin yönetime yansımasını engellemiş, halkı kendi örgütlerini kurmaya yöneltmiştir.", "Meclis açık → millî irade sesi.", kok_tipi="varsayım", beceri="varsayım"))

# 11 H1 cemiyet panosu · zor
S.append(q("uzun şıklı + görselli", "zor", "H1",
 "Görselde 1919'da Edirne'de toplanan Trakya-Paşaeli Cemiyeti üyelerinin panoya astığı bildiri temsilî olarak verilmiştir.\n\n<b>Bu bildiriye göre cemiyet ile ilgili aşağıdakilerden hangisi söylenebilir?</b>",
 ["Önce hakkını barışçı yollarla savunmayı, sonuç alamazsa silahlı direnişe geçmeyi benimsemiştir.",
  "Trakya'nın Yunan yönetimine bırakılmasını uygun bulmuştur.",
  "Bölgenin büyük bir devletin mandasına girmesini istemiştir.",
  "Bütün kararlarını İstanbul hükûmetinin onayına bağlamıştır."],
 ["Ters bilgi: Bildiri Yunan yönetimine karşıdır.", "Dayanaksız: Bildiride manda isteği yoktur.", "Dayanaksız: Bildiride hükûmet onayından söz edilmez."],
 "Trakya-Paşaeli Cemiyeti Trakya'nın Yunanlara verilmesine karşı çıkmış, gerekirse silahlı direnişi göze almıştır.", "Haklılık + gerekirse silah → aşamalı yöntem.",
 g=("ust", "V27", ["Trakya Türk yurdudur. Haklarımızı önce barış konferansı nezdinde savunacağız. Sonuç alınamazsa yurdumuzu silahla koruyacağız. (temsilî)"], [], 38),
 beceri="kaynak yorumlama"))

# 12 K11 hipotez-kanıt · kolay
S.append(q("bağlam", "kolay", "K11",
 "Bir öğrenci şu hipotezi kurmuştur: “Mondros'tan sonra İstanbul hükûmeti İtilaf devletleriyle iyi geçinmeyi seçmiştir.”\n\n<b>Aşağıdakilerden hangisi bu hipotezi destekler?</b>",
 ["Hükûmetin işgallere karşı direnen grupları suçlaması", "Mustafa Kemal'in İskenderun çıkarmasına karşı çıkması",
  "Halkın Sultanahmet'te miting düzenlemesi", "Redd-i İlhak Cemiyeti'nin kurulması"],
 ["İlgisiz kanıt: Bu, Mustafa Kemal'in tutumudur.", "İlgisiz kanıt: Bu, halkın tutumudur.", "İlgisiz kanıt: Bu, halkın örgütlenmesidir."],
 "İstanbul hükûmeti İtilaf'ı kızdırmamak için millî direnişi engellemeye çalışmıştır.", "Direnişi suçlama → iyi geçinme.", kok_tipi="hipotez", beceri="kanıt değerlendirme"))

O = [
 oy("Grafikte bir bölgede kurulan Müdafaa-i Hukuk cemiyeti şubelerinin sayısı temsilî olarak verilmiştir.",
    [("Grafiğe göre Aralık 1918 ile Haziran 1919 arasında şube sayısı kaç kat artmıştır?", 5, "34 ÷ 5 = 6,8 kat (yaklaşık 7 kat)."),
     ("Mayıs 1919'dan sonra şube sayısının hızla artmasının nedenini açıklayınız.", 10, "15 Mayıs 1919'da İzmir'in Yunanlarca işgali halkı derinden etkiledi; tepki büyüdü ve halk hızla örgütlendi.")],
    g=("cizgi", "Müdafaa-i Hukuk şubeleri (temsilî)", SUBE[0], SUBE[1], "şube")),
 oy("Görselde Kasım 1918'de İstanbul'da rıhtımdan İtilaf gemilerine bakan bir öğretmen ve söylediği söz canlandırılmıştır.",
    [("İtilaf donanmasının İstanbul'a geldiği tarihi yazınız.", 5, "13 Kasım 1918."),
     ("Öğretmenin sözündeki Çanakkale vurgusunun halkın duygularını nasıl yansıttığını açıklayınız.", 10, "Çanakkale'de büyük fedakârlıkla korunan Boğazların ateşkesle düşmana açılması halkı derinden üzdü; bu kırgınlık direniş duygusunu güçlendirdi.")],
    g=("ust", "V25", ["Çanakkale'de geçemedikleri Boğazlardan bu gemiler bugün nasıl geçebildi?"], [], 40)),
 oy("Trakya-Paşaeli, Şark Vilayetleri Müdafaa-i Hukuk, Redd-i İlhak ve Kilikyalılar cemiyetleri Mondros'tan sonra farklı bölgelerde kuruldu.",
    [("Bu cemiyetlerin ortak amacını yazınız.", 5, "Bulundukları bölgeyi işgale ve paylaşılmaya karşı korumak."),
     ("Bu cemiyetlerin Millî Mücadele'ye katkısını açıklayınız.", 10, "Halkı örgütlediler, millî bilinci güçlendirdiler, kongrelerin ve Kuvâ-yı Millîye'nin temelini oluşturdular.")]),
 oy("Mustafa Kemal 13 Kasım 1918'de İstanbul'a geldi. Bir süre kurtuluş için hükûmet çevreleriyle görüştü, ancak sonuç alamadı.",
    [("Mustafa Kemal'in İstanbul'da sonuç alamamasının bir nedenini yazınız.", 5, "Padişah ve hükûmetin İtilaf ile iyi geçinmeyi seçmesi; İstanbul'un işgal altında olması."),
     ("Bu deneyimin Mustafa Kemal'i Anadolu'ya geçme kararına nasıl yönelttiğini açıklayınız.", 10, "İstanbul'dan kurtuluş çıkmayacağını gördü; kurtuluşun millî iradeye dayanan bir direnişle Anadolu'da başlatılması gerektiğine karar verdi.")]),
]
if __name__ == "__main__": set_kaydet("3", 7, S, O, tohum=0)
