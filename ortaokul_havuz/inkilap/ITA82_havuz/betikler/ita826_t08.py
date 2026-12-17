from arac import *
from ita826_ortak import *
S = []
# 1 K2 harita masa · kolay
S.append(q("görselli", "kolay", "K2",
 "Görselde Son Osmanlı Mebusan Meclisi'nin 28 Ocak 1920'de kabul ettiği kararları temsil eden bir harita bulunmaktadır.\n\n<b>Bu kararlara verilen “Misakımillî” adının anlamı aşağıdakilerden hangisidir?</b>",
 ["Millî Egemenlik", "Millî Birlik", "Millî Ant", "Millî Kuvvetler"],
 ["Karıştırılan kavram: Millî egemenlik Hâkimiyet-i Milliye demektir.", "Karıştırılan kavram: Misak birlik anlamına gelmez.", "Karıştırılan kavram: Millî kuvvetler Kuvâ-yı Millîye demektir."],
 "Misakımillî “Millî Ant” anlamına gelir; Türk milletinin vazgeçilmez hedeflerini belirleyen bir yemindir.", "Misakımillî = Millî Ant.", cevap="C",
 g=("ust", "V27", ["Mebusan Meclisi, 28 Ocak 1920 (temsilî)"], [], 40), beceri="kavram bilgisi"))

# 2 K1 öncüllü · kolay
S.append(q("öncüllü", "kolay", "K1",
 "Aşağıda bazı gelişmeler verilmiştir:\n\nI. İstanbul'un resmen işgali\nII. TBMM'nin açılması\nIII. Amasya Görüşmeleri\n\n"
 "<b>Bunlardan hangileri Misakımillî'nin kabulünden sonra yaşanmıştır?</b>",
 ["Yalnız I", "I ve II", "I ve III", "II ve III"],
 ["Eksik değerlendirme: TBMM de sonradan açılmıştır.", "Kronoloji: Amasya Görüşmeleri Ekim 1919'dadır.", "Kronoloji: III önce yaşanmıştır."],
 "Misakımillî Ocak 1920'de kabul edilmiş; İstanbul Mart'ta işgal edilmiş, TBMM Nisan'da açılmıştır. Amasya Görüşmeleri ise Ekim 1919'dadır.", "I ve II.", cevap="B",
 kok_tipi="sıralama", beceri="kronoloji"))

# 3 K3 trakya · orta
S.append(q("görselli", "orta", "K3",
 "Haritada Trakya ve Boğazlar çevresindeki bazı yerler numaralarla gösterilmiştir (1 Gümülcine, 2 Edirne, 3 Çanakkale, 4 İstanbul).\n\n<b>Bu yerlerle ilgili aşağıdakilerden hangisi söylenemez?</b>",
 ["1 numaralı yerin bulunduğu bölgenin durumu halk oylamasıyla belirlenecektir.", "3 ve 4 numaralı yerler Boğazlar bölgesindedir.",
  "2 numaralı yer Mondros'ta Türk ordusunun elinde bulunuyordu.", "2 numaralı yerin geleceği Misakımillî'de halk oylamasına bırakılmıştır."],
 ["Doğru bilgi: Batı Trakya için halk oylaması öngörülmüştür.", "Doğru bilgi: Çanakkale ve İstanbul Boğazlar bölgesindedir.", "Doğru bilgi: Edirne Mondros'ta Türk ordusundaydı."],
 "Edirne millî sınırlar içinde sayılmış, halk oylamasına bırakılmamıştır. Halk oylaması Batı Trakya, Kars, Ardahan, Batum ve Arap çoğunluklu yerler içindir.", "Edirne → sınır içinde.", cevap="D",
 g=("ust", "V20", [], ["1", "2", "3", "4"], 44), kok_tipi="olumsuz", beceri="harita okuma"))

# 4 K4 pasta · orta
S.append(q("grafikli", "orta", "K4",
 "Grafikte ilk TBMM üyelerinin yaş gruplarına göre dağılımı temsilî olarak verilmiştir.\n\n<b>Grafiğe göre 40 yaş ve üzerindeki üyelerin oranı yüzde kaçtır?</b>",
 ["60", "65", "70", "75"],
 ["Hesap hatası: Bir dilim eksik toplanmış.", "Hesap hatası: Toplama yanlış yapılmış.", "Hesap hatası: 30-39 yaş grubu da eklenmiş."],
 "Mecliste farklı yaş gruplarından temsilcilerin bulunması, toplumun geniş bir kesiminin temsil edildiğini gösterir.", "35 + 25 + 10 = 70.", cevap="C",
 g=("pasta", "İlk TBMM üyelerinin yaşları", YAS), beceri="hesaplama"))

# 5 K5 tablo · orta
S.append(q("bağlam + uzun şıklı", "orta", "K5",
 "Tabloda 1920 yılındaki bazı gelişmelerin nedenleri ve sonuçları verilmiştir.\n\n<b>Tablodaki bilgilere göre aşağıdakilerden hangisi söylenebilir?</b>",
 ["Bir gelişmenin sonucu, başka bir gelişmenin nedeni olmuştur.", "Bütün gelişmelerin nedeni İstanbul hükûmetinin kararlarıdır.",
  "TBMM'nin açılışı Misakımillî'nin kabulüne yol açmıştır.", "Gelişmeler arasında herhangi bir bağlantı yoktur."],
 ["Tablo okuma hatası: Nedenler arasında İstanbul hükûmeti kararı yoktur.", "Tablo okuma hatası: Misakımillî işgalin nedenidir.", "Tablo okuma hatası: Gelişmeler zincir hâlinde bağlıdır."],
 "Mebusan Meclisi'nin dağıtılması işgalin sonucu, 19 Mart genelgesinin nedenidir; Ankara'daki seçimler genelgenin sonucu, TBMM'nin açılışının nedenidir.", "Sonuç → yeni neden.", cevap="A",
 g=("gk", "tablo_svg", ["Gelişme", "Nedeni", "Sonucu"],
    [["İstanbul'un işgali", "Misakımillî'nin kabulü", "Mebusan Meclisi dağıtıldı."], ["19 Mart genelgesi", "Mebusan Meclisi'nin dağıtılması", "Ankara için seçimler yapıldı."],
     ["TBMM'nin açılışı", "Seçimlerin yapılması", "Ulusal egemenlik güçlendi."]], [112, 140, 136]),
 beceri="neden-sonuç"))

# 6 K6 eşleştirme · kolay
S.append(q("görselli", "kolay", "K6",
 "Şemada 1920 yılındaki gelişmelerde rol alan bazı kişi ve kurullar ile yaptıkları verilmiştir.\n\n<b>Doğru eşleştirme aşağıdakilerden hangisidir?</b>",
 ["I-b, II-a, III-c", "I-a, II-b, III-c", "I-c, II-a, III-b", "I-b, II-c, III-a"],
 ["Karıştırılan kişi: İşgali İtilaf devletleri yapmıştır.", "Karıştırılan kişi: Misakımillî'yi Mebusan Meclisi kabul etmiştir.", "Karıştırılan kişi: İşgali İtilaf devletleri, Misakımillî'yi Mebusan Meclisi yapmıştır."],
 "Mustafa Kemal Ankara'da meclis toplanması çağrısı yapmış, İtilaf devletleri İstanbul'u işgal etmiş, Mebusan Meclisi Misakımillî'yi kabul etmiştir.", "I-b, II-a, III-c.", cevap="A",
 g=("gk", "eslestir", [("I", "Mustafa Kemal"), ("II", "İtilaf devletleri"), ("III", "Mebusan Meclisi")],
    [("a", "İstanbul'u resmen işgal etti."), ("b", "Ankara'da meclis toplanması çağrısı yaptı."), ("c", "Misakımillî'yi kabul etti.")], "Kişi / kurul", "Yaptığı"),
 kok_tipi="eşleştirme", beceri="kavram bilgisi"))

# 7 K7 zaman 5 · orta
S.append(q("görselli", "orta", "K7",
 "Zaman şeridinde Ocak–Nisan 1920 arasındaki bazı gelişmeler verilmiş, kesik çizgili kutu boş bırakılmıştır.\n\n<b>Boş kutuya aşağıdakilerden hangisi yazılmalıdır?</b>",
 ["Amasya Görüşmeleri", "Sevr Antlaşması'nın imzalanması", "Erzurum Kongresi", "Ankara'da meclis toplanması için genelge yayımlanması"],
 ["Kronoloji: Amasya Görüşmeleri Ekim 1919'dadır.", "Kronoloji: Sevr Ağustos 1920'dedir.", "Kronoloji: Erzurum Kongresi 1919'dadır."],
 "Misakımillî Şubat 1920'de ilan edilmiş, İstanbul'un işgalinden sonra 19 Mart'ta Ankara'da meclis toplanması için genelge yayımlanmış, TBMM 23 Nisan'da açılmıştır.", "Şubat → Mart genelgesi → Nisan.", cevap="D",
 g=("ust", "V16", ["Ocak 1920 · Mebusan Meclisi toplandı", "Şubat 1920 · Misakımillî ilan edildi", "?", "23 Nisan 1920 · TBMM açıldı", "24 Nisan 1920 · Başkan seçildi"], [], 30),
 kok_tipi="sıralama", beceri="kronoloji"))

# 8 K8 kavram 5 · kolay
S.append(q("görselli", "kolay", "K8",
 "Kavram haritasının merkezine “Ulusal egemenlik” yazılmış, dallardan biri boş bırakılmıştır.\n\n<b>Boş dala aşağıdakilerden hangisi yazılabilir?</b>",
 ["Yönetimin babadan oğula geçmesi", "Padişahın tek başına karar vermesi", "Kararların millet temsilcilerince alınması", "Kapitülasyonların sürmesi"],
 ["Ters kavram: Babadan oğula geçiş padişah egemenliğidir.", "Ters kavram: Tek kişinin kararı padişah egemenliğidir.", "İlgisiz kavram: Kapitülasyonlar bağımsızlıkla ilgilidir."],
 "Ulusal egemenlikte yönetme yetkisi millete aittir ve kararlar milletin seçtiği temsilcilerce alınır.", "Millet temsilcileri karar alır.", cevap="C",
 g=("ust", "V35", ["Seçimle gelen temsilciler", "Meclisin üstünde güç yok", "Halkın iradesine saygı", "?", "Hâkimiyet-i Milliye", "Ulusal egemenlik"], [], 28),
 beceri="sınıflama"))

# 9 K9 doğru sayısı kart6 · orta
S.append(q("görselli", "orta", "K9",
 "Numaralı kartlara Misakımillî ve TBMM ile ilgili bilgiler yazılmıştır.\n\n<b>Kartlardaki bilgilerden kaç tanesi doğrudur?</b>",
 ["3", "4", "5", "6"],
 ["Eksik değerlendirme: 6 numaralı kart da doğrudur.", "Hatalı değerlendirme: 4 ya da 5 numaralı kart doğru sayılmış.", "Hatalı değerlendirme: Yanlış kartlar doğru sayılmış."],
 "1, 2, 3 ve 6 numaralı kartlar doğrudur. İlk TBMM'de kuvvetler ayrılığı değil güçler birliği uygulanmış (4), Misakımillî'de manda reddedilmiştir (5).", "4 doğru.", cevap="B",
 g=("ust", "V31", ["Misakımillî 28 Ocak 1920'de kabul edildi.", "İstanbul 16 Mart 1920'de resmen işgal edildi.", "TBMM 23 Nisan 1920'de açıldı.",
                   "İlk TBMM'de kuvvetler ayrılığı uygulandı.", "Misakımillî'de manda kabul edildi.", "TBMM Başkanı aynı zamanda hükûmetin başkanıydı."], [], 28, kart_ek(6)),
 kok_tipi="sayma", beceri="değerlendirme"))

# 10 K12 ağaç · zor
S.append(q("görselli", "zor", "K12",
 "Yukarıdaki ağaçta en üstteki kutudan başlanarak her kutudaki yargı doğru ise “D”, yanlış ise “Y” yolundan ilerlenecektir.\n\n<b>Bütün yargıları doğru değerlendiren öğrenci hangi çıkışa ulaşır?</b>",
 ["1", "2", "3", "4"],
 ["Kavram yanılgısı: TBMM'nin ilk başkanı Rauf Bey değildir.", "Kavram yanılgısı: TBMM'de güçler birliği uygulanmıştır.", "Kavram yanılgısı: TBMM'de güçler birliği uygulanmıştır."],
 "Misakımillî'de kapitülasyonların kaldırılması istenmiştir (D). TBMM'de güçler birliği uygulanmıştır (D). TBMM'nin ilk başkanı Rauf Bey değil Mustafa Kemal'dir (Y).", "D → D → Y = 2.", cevap="B",
 g=("ust", "V13", ["Misakımillî'de kapitülasyonların kaldırılması istendi.", "TBMM'de güçler birliği uygulandı.", "Misakımillî TBMM'de kabul edildi.",
                   "TBMM'nin ilk başkanı Rauf Bey'dir.", "TBMM'de yürütme padişaha bırakıldı.",
                   "TBMM Sivas'ta açıldı.", "Mebusan Meclisi Ankara'da toplandı."], [], 30, agac_ek()),
 beceri="değerlendirme"))

# 11 Tip3k karar · zor
S.append(q("bağlam + uzun şıklı", "zor", "Tip3k",
 "TBMM açıldıktan kısa süre sonra, yürütme işlerini yapmak için kendi üyeleri arasından İcra Vekilleri Heyeti'ni seçmiştir.\n\n<b>TBMM'nin bu kararı almasının amacı aşağıdakilerden hangisidir?</b>",
 ["Yürütme yetkisini padişaha devretmek", "İstanbul hükûmetiyle birleşmek",
  "Meclisi kapatarak yerine yeni bir kurul oluşturmak", "Yürütme yetkisini kendi seçtiği kişiler eliyle kullanarak devlet işlerini düzenli ve hızlı yürütmek"],
 ["Ters yorum: Yürütme mecliste kalmıştır.", "Ters yorum: TBMM İstanbul hükûmetini tanımamıştır.", "Ters yorum: Meclis çalışmalarını sürdürmüştür."],
 "TBMM, yürütme yetkisini kendinde tutmuş ama işlerin düzenli yürümesi için kendi seçtiği bir kurul oluşturmuştur; bu, meclis hükûmeti sisteminin uygulamasıdır.", "Meclis seçer, kurul yürütür.", cevap="D",
 kok_tipi="karar", beceri="karar verme"))

# 12 K13 görüş · zor
S.append(q("görselli", "zor", "K13",
 "Görselde TBMM'de iki milletvekilinin Misakımillî hakkındaki görüşleri canlandırılmıştır.\n\n<b>Bu görüşlerle ilgili aşağıdakilerden hangisi söylenebilir?</b>",
 ["İki görüş de Misakımillî kararlarıyla uyumludur.", "Yalnızca soldaki görüş Misakımillî kararlarıyla uyumludur.",
  "Yalnızca sağdaki görüş Misakımillî kararlarıyla uyumludur.", "İki görüş de Misakımillî kararlarına aykırıdır."],
 ["Eksik değerlendirme: Sağdaki görüş Boğazlar kararıyla uyumludur.", "Eksik değerlendirme: Soldaki görüş vatanın bütünlüğü ilkesiyle uyumludur.", "Ters yorum: İki görüş de kararlarla uyumludur."],
 "Misakımillî'de millî sınırların bölünemeyeceği belirtilmiş, Boğazların ise güvenlik şartıyla ticarete açılabileceği kabul edilmiştir; iki görüş de bu kararlarla uyumludur.", "İkisi de uyumlu.", cevap="A",
 g=("ust", "V04", ["Misakımillî sınırlarından taviz verilmemelidir.", "Güvenlik sağlanırsa Boğazlarda iş birliği yapılabilir."], [], 30),
 kok_tipi="görüş", beceri="değerlendirme"))

O = [
 oy("Görselde Ankara'da açılan ilk meclisin binası gösterilmiştir.",
    [("Bu meclisin açıldığı tarihi yazınız.", 5, "23 Nisan 1920."),
     ("Bu meclisin “kurucu meclis” özelliği taşımasını açıklayınız.", 10, "Osmanlı yönetimi yerine millet egemenliğine dayanan yeni bir devletin temelini atmış, yeni devletin kurumlarını oluşturmuştur.")],
    g=("ust", "V22", ["Büyük Millet Meclisi, Ankara (temsilî)"], [], 40)),
 oy("Haritadaki ok, 1920 yılında millet iradesini temsil eden meclisin 1 numaralı yerden 2 numaralı yere geçişini göstermektedir (1 İstanbul, 2 Ankara).",
    [("1 numaralı yerdeki meclisin dağıtılmasına yol açan olayı yazınız.", 5, "İstanbul'un 16 Mart 1920'de resmen işgali."),
     ("Meclisin 2 numaralı yerde toplanmasının Millî Mücadele'ye katkısını açıklayınız.", 10, "Meclis işgalden uzak, güvenli bir yerde serbestçe karar alabilmiş; mücadele tek merkezden yönetilmiştir.")],
    g=("ust", "V18", [], ["1", "2"], 44)),
 oy("Görselde 1920 yılında İstanbul'da (solda) ve Ankara'da (sağda) toplanan iki meclis gösterilmiştir.",
    [("Soldaki meclisin kabul ettiği önemli kararı yazınız.", 5, "Misakımillî."),
     ("İki meclisin padişahla ilişkisi bakımından farkını açıklayınız.", 10, "Mebusan Meclisi padişahın onayıyla çalışan bir meclisti; TBMM ise millet iradesine dayanmış ve üstünde güç tanımamıştır.")],
    g=("ust", "V03", ["İstanbul", "Ankara"], [], 34)),
 oy("Grafikte ilk TBMM üyelerinin yaş gruplarına göre dağılımı temsilî olarak verilmiştir.",
    [("En kalabalık yaş grubunu yazınız.", 5, "40-49 yaş."),
     ("Mecliste farklı yaş gruplarından üyelerin bulunmasının önemini açıklayınız.", 10, "Farklı deneyim ve bakış açıları meclise yansımış, toplumun geniş kesimleri temsil edilmiştir.")],
    g=("pasta", "İlk TBMM üyelerinin yaşları", YAS)),
]
if __name__ == "__main__": set_kaydet("6", 8, S, O, tohum=8)
