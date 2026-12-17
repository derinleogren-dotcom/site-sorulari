from arac import *
S = []
MIT = (["İstanbul", "Bursa", "Konya", "Sivas", "Erzurum"], [6, 3, 4, 2, 5])

# 1 K2 Mondros limanı · kolay
S.append(q("görselli", "kolay", "K2",
 "Görselde 30 Ekim 1918'de Mondros Ateşkes Antlaşması'nın imzalandığı liman canlandırılmıştır.\n\n<b>Bu antlaşmayı Osmanlı Devleti adına imzalayan heyetin başkanı aşağıdakilerden hangisidir?</b>",
 ["Bahriye Nazırı Rauf Bey", "Sadrazam Damat Ferit Paşa", "Padişah Vahdettin", "Mustafa Kemal Paşa"],
 ["Karıştırılan kişi: Damat Ferit sonraki hükûmetlerin başındadır.", "Karıştırılan kişi: Padişah antlaşmayı imzalamamıştır.", "Karıştırılan kişi: Mustafa Kemal Mondros'a karşı çıkmıştır."],
 "Mondros Ateşkes Antlaşması'nı Osmanlı Devleti adına Bahriye Nazırı Rauf Bey (Orbay) başkanlığındaki heyet imzalamıştır.", "İmza → Rauf Bey.",
 g=("ust", "V01", [], [], 40), beceri="bilgi hatırlama"))

# 2 K1 öncüllü · orta
S.append(q("öncüllü", "orta", "K1",
 "Mondros'tan sonra faaliyet gösteren bazı zararlı cemiyetler şunlardır:\n\nI. Mavri Mira\nII. Kürt Teali Cemiyeti\nIII. Pontus Rum Cemiyeti\nIV. Teali-i İslam Cemiyeti\n\n"
 "<b>Bunlardan hangileri azınlıklar tarafından kurulmuştur?</b>",
 ["I ve III", "I ve II", "II ve IV", "III ve IV"],
 ["Karıştırılan cemiyet: Kürt Teali azınlık cemiyeti değildir.", "Karıştırılan cemiyet: II ve IV Türk-Müslüman kişilerce kurulmuştur.", "Karıştırılan cemiyet: Teali-i İslam azınlık cemiyeti değildir."],
 "Mavri Mira ve Pontus Rumlar tarafından kurulmuş azınlık cemiyetleridir; Kürt Teali ve Teali-i İslam ise azınlık cemiyeti değildir.", "Rum cemiyetleri → I ve III.", cevap="A", beceri="sınıflama"))

# 3 K10 iraksak şema · orta
S.append(q("görselli", "orta", "K10",
 "Şemada Mondros Ateşkes Antlaşması'ndan sonra ortaya çıkan bazı sonuçlar numaralarla verilmiştir.\n\n<b>Hangi numaralı sonuç yanlıştır?</b>",
 ["1", "2", "3", "4"],
 ["Doğru sonuç: Ordu terhis edilmiştir.", "Doğru sonuç: Haberleşme İtilaf denetimine geçmiştir.", "Doğru sonuç: Antlaşmanın maddelerine dayanılarak işgaller başlamıştır."],
 "Mondros ile Boğazlar Osmanlı'nın denetiminden çıkmış, İtilaf devletlerine açılmıştır.", "3. sonuç yanlış.", cevap="C",
 g=("ust", "V10", ["Mondros Ateşkes Antlaşması", "1 · Ordu terhis edildi.", "2 · Telgraf ve telsiz İtilaf denetimine girdi.",
                   "3 · Boğazlar yalnız Osmanlı gemilerine açık kaldı.", "4 · Anadolu'da işgaller başladı."], [], 32), beceri="hata bulma"))

# 4 K7 terazi karşılaştırma · orta
S.append(q("görselli", "orta", "K7",
 "Terazinin sol kefesine yararlı (millî) cemiyetler, sağ kefesine zararlı cemiyetler yazılmıştır.\n\n<b>Bu iki grup cemiyetin ortak özelliği aşağıdakilerden hangisidir?</b>",
 ["Mondros'tan sonra ortaya çıkan ortamda faaliyet göstermeleri", "Türk milletinin bağımsızlığını savunmaları",
  "İtilaf devletlerinin desteğini almaları", "Yalnız İstanbul'da faaliyet göstermeleri"],
 ["Farklılık: Zararlı cemiyetler bağımsızlığı savunmamıştır.", "Farklılık: Millî cemiyetler İtilaf desteği almamıştır.", "Ters bilgi: Cemiyetler farklı bölgelerde kurulmuştur."],
 "Mondros'tan sonra hem millî hem zararlı cemiyetler kurulmuştur; amaçları birbirine zıttır.", "Ortak nokta → Mondros sonrası ortam.",
 g=("ust", "V29", ["Müdafaa-i Hukuk, Redd-i İlhak", "Mavri Mira, İngiliz Muhipleri"], [], 34), kok_tipi="karşılaştırma", beceri="karşılaştırma"))

# 5 K4 bar · kolay
S.append(q("grafikli", "kolay", "K4",
 "Grafikte İzmir'in işgalinden sonraki iki hafta içinde bazı şehirlerde yapılan protesto mitinglerinin sayısı temsilî olarak verilmiştir.\n\n"
 "<b>Grafiğe göre mitinglerin yüzde kaçı İstanbul'da yapılmıştır?</b>",
 ["%20", "%25", "%30", "%40"],
 ["Hesap hatası: Toplam 30 alınmış.", "Hesap hatası: Toplam 24 alınmış.", "Hesap hatası: Toplam 15 alınmış."],
 "İzmir'in işgali bütün yurtta mitinglerle protesto edilmiş, halkın tepkisi yaygınlaşmıştır.", "Toplam 20; 6 ÷ 20 = %30.", cevap="C",
 g=("bar", "Protesto mitingi sayısı (temsilî)", MIT[0], MIT[1], "miting"), beceri="hesaplama"))

# 6 K6 eşleştirme 3+4 · kolay
S.append(q("görselli", "kolay", "K6",
 "Şemanın sol sütununda Mondros'tan sonraki üç kesim, sağ sütununda tutumlar verilmiştir. Sağ sütundaki tutumlardan biri fazladır.\n\n<b>Doğru eşleştirme aşağıdakilerden hangisidir?</b>",
 ["1-c, 2-a, 3-b", "1-a, 2-c, 3-b", "1-c, 2-b, 3-a", "1-d, 2-a, 3-b"],
 ["Karıştırılan tutum: Yönetim ile Mustafa Kemal yer değiştirmiş.", "Karıştırılan tutum: Mustafa Kemal ile halk yer değiştirmiş.", "Ters bilgi: Osmanlı yönetimi işgallere orduyla karşılık vermemiştir."],
 "Osmanlı yönetimi İtilaf ile iyi geçinmeye çalışmış, Mustafa Kemal terhisi geciktirmiş, halk mitinglerle işgalleri protesto etmiştir.", "1-c, 2-a, 3-b.",
 g=("ust", "V15", ["Osmanlı yönetimi", "Mustafa Kemal", "Halk", "Ordunun terhisini geciktirmeye çalıştı.",
                   "Mitinglerle işgalleri protesto etti.", "İtilaf ile iyi geçinmeye çalıştı.", "İşgallere düzenli orduyla karşılık verdi."], [], 36, eslestir_ek(3, 4)),
 kok_tipi="eşleştirme", beceri="sınıflama"))

# 7 K8 zaman şeridi · kolay
S.append(q("görselli", "kolay", "K8",
 "Zaman şeridinde Mondros'tan sonraki bazı işgaller tarih sırasıyla verilmiş, kesikli kutu boş bırakılmıştır.\n\n<b>Kesikli kutuya aşağıdakilerden hangisi yazılmalıdır?</b>",
 ["İzmir'in Yunanlar tarafından işgali", "Meclis-i Mebusan'ın kapatılması", "Mondros'un imzalanması", "Paris Barış Konferansı'nın toplanması"],
 ["Kronoloji: Meclis Aralık 1918'de kapatılmış, ayrıca bir işgal değildir.", "Kronoloji: Mondros Ekim 1918'dedir.", "Kronoloji: Konferans Ocak 1919'da toplanmış, bir işgal değildir."],
 "İzmir 15 Mayıs 1919'da Yunanlar tarafından işgal edilmiştir.", "Mayıs 1919 + işgal → İzmir.",
 g=("ust", "V17", ["Kasım 1918 · İstanbul'a İtilaf donanması geldi", "Kasım 1918 · Musul İngilizlerce işgal edildi", "Aralık 1918 · Adana Fransızlarca işgal edildi",
                   "Mart 1919 · Antalya İtalyanlarca işgal edildi", "Mayıs 1919 · ?"], [], 30), beceri="kronoloji"))

# 8 K3 kavram haritası · orta
S.append(q("görselli", "orta", "K3",
 "Kavram haritasının merkezine “Mondros'tan sonra halkın tutumu” yazılmış, dallardan biri boş bırakılmıştır.\n\n<b>Boş dala aşağıdakilerden hangisi yazılamaz?</b>",
 ["Meclis-i Mebusan'ın kapatılması", "Redd-i İlhak Cemiyeti'nin kurulması", "Kuvâ-yı Millîye birliklerinin oluşturulması", "Gazetelerde işgallere karşı yazılar yazılması"],
 ["Uygun: Redd-i İlhak halkın kurduğu bir cemiyettir.", "Uygun: Kuvâ-yı Millîye halkın silahlı direnişidir.", "Uygun: Basın yoluyla tepki halkın tutumudur."],
 "Meclis-i Mebusan'ı padişah kapatmıştır; bu, Osmanlı yönetiminin tutumudur.", "Meclisin kapatılması → yönetimin tutumu.",
 g=("ust", "V33", ["Müdafaa-i Hukuk cemiyetleri", "Protesto mitingleri", "İlk kurşun: Hasan Tahsin", "Silah ve cephane saklama", "?", "Mondros'tan sonra halkın tutumu"], [], 30),
 kok_tipi="olumsuz", beceri="sınıflama"))

# 9 K9 D/Y kartlar · orta
S.append(q("görselli", "orta", "K9",
 "Kartlarda Paris Barış Konferansı ile ilgili bazı bilgiler verilmiştir.\n\n<b>Kartlardaki bilgilerin doğru (D) ya da yanlış (Y) olarak işaretlenmesi aşağıdakilerden hangisidir?</b>",
 ["D - Y - D - Y", "D - D - D - Y", "D - Y - Y - Y", "Y - Y - D - D"],
 ["Kavram yanılgısı: Osmanlı Devleti konferansa eşit taraf olarak çağrılmamıştır.", "Kavram yanılgısı: İzmir'in Yunanlara verilmesi konferansta kararlaştırılmıştır.", "Kavram yanılgısı: Konferans 1919'da toplanmıştır."],
 "Konferans Ocak 1919'da galip devletlerce toplanmış; Osmanlı topraklarının paylaşımı görüşülmüş, Wilson İlkeleri'ne uyulmamıştır.", "D, Y, D, Y.", cevap="A",
 g=("ust", "V13", ["Ocak 1919'da galip devletler tarafından toplandı.", "Osmanlı Devleti konferansa eşit bir taraf olarak katıldı.",
                   "İzmir'in Yunanlara verilmesi burada kararlaştırıldı.", "Wilson İlkeleri bütünüyle uygulandı."], [], 32, kart_ek(4)), beceri="bilgi değerlendirme"))

# 10 K11 hipotez-kanıt işgal haritası · zor
S.append(q("görselli", "zor", "K11",
 "Haritada Mondros'tan sonra İtilaf devletlerinin işgal ettiği bazı yerler renkli noktalarla gösterilmiştir (mavi: İngiltere, mor: Fransa, yeşil: İtalya, turuncu: Yunanistan). "
 "Bir öğrenci şu hipotezi kurmuştur: “İtilaf devletleri, savaş sırasında gizli antlaşmalarla aralarında paylaştıkları bölgeleri işgal etmiştir.”\n\n<b>Aşağıdakilerden hangisi bu hipotezi destekler?</b>",
 ["Savaş sırasında İtalya'ya bırakılması kararlaştırılan Antalya ve Konya çevresinin İtalyanlarca işgal edilmesi", "İtilaf donanmasının İstanbul'a gelmesi",
  "İşgallere karşı İstanbul'da mitingler düzenlenmesi", "Mondros'un bir İngiliz zırhlısında imzalanması"],
 ["İlgisiz kanıt: Donanmanın gelişi gizli antlaşmaları göstermez.", "İlgisiz kanıt: Mitingler halkın tutumudur.", "İlgisiz kanıt: İmza yeri paylaşımı göstermez."],
 "İtilaf devletleri savaş sırasında yaptıkları gizli antlaşmalarla Osmanlı topraklarını paylaşmış, Mondros'tan sonra bu bölgeleri işgal etmiştir.", "Gizli antlaşmadaki bölge = işgal edilen bölge.",
 g=("ust", "V02", [], [], 40), kok_tipi="hipotez", beceri="kanıt değerlendirme"))

# 11 H1 Redd-i İlhak telgrafı · zor
S.append(q("uzun şıklı + görselli", "zor", "H1",
 "Görselde İzmir'de kurulan Redd-i İlhak Cemiyeti'nin 1919'da Paris Barış Konferansı'na gönderdiği bir telgraf temsilî olarak verilmiştir.\n\n<b>Bu telgrafa göre cemiyet ile ilgili aşağıdakilerden hangisi söylenebilir?</b>",
 ["Bölgenin Türk yurdu olduğunu savunurken nüfus çoğunluğunu temel dayanak olarak kullanmıştır.",
  "Bölgenin İtilaf devletlerinden birinin yönetimine bırakılmasını istemiştir.",
  "İstanbul hükûmetinden bölgeye düzenli ordu gönderilmesini talep etmiştir.",
  "Bölgede yaşayan bütün toplulukların ayrı devletler kurmasını önermiştir."],
 ["Ters bilgi: Telgraf işgale ve ilhaka karşıdır.", "Dayanaksız: Telgraf hükûmete değil konferansa gönderilmiştir.", "Ters bilgi: Telgraf bölgenin Türk yurdu olduğunu savunur."],
 "Redd-i İlhak Cemiyeti, Batı Anadolu'nun Yunanistan'a katılmasına karşı çıkmış, nüfusun çoğunluğunun Türk olduğunu kanıt olarak sunmuştur.", "Nüfusun çoğunluğu Türk → dayanak.",
 g=("ust", "V35", ["PARİS BARIŞ KONFERANSI'NA", "", "İzmir ve çevresinde nüfusun büyük çoğunluğu Türk'tür.", "Bu topraklar hiçbir devlete bırakılamaz.",
                   "Haklarımızın tanınmasını bekliyoruz.", "", "Redd-i İlhak Cemiyeti (temsilî)"], [], 34), beceri="kaynak yorumlama"))

# 12 Tip3k Musul · zor
S.append(q("bağlam", "zor", "Tip3k",
 "Mondros imzalandığında Musul Osmanlı askerinin elindeydi. Ateşkesten birkaç gün sonra İngilizler, Musul'un boşaltılmasını istedi. Bölgedeki Osmanlı komutanı, Mustafa Kemal'in Mondros karşısındaki tutumunu benimseyen biridir.\n\n"
 "<b>Bu komutanın vereceği ilk karar aşağıdakilerden hangisi olur?</b>",
 ["Ateşkesten sonra yapılan bu isteğin antlaşmaya aykırı olduğunu bildirip şehri boşaltmayı reddetmek",
  "İngilizlerin isteğine uyarak askerlerini hemen şehirden çekmek",
  "Şehrin yönetimini İngilizlere bırakıp askerlerini terhis etmek",
  "İsteği değerlendirmesi için Paris Barış Konferansı'nın toplanmasını beklemek"],
 ["Ters tutum: Bu, İstanbul hükûmetinin uzlaşmacı tutumudur.", "Ters tutum: Mustafa Kemal terhise karşı çıkmıştır.", "Ters tutum: Bekleme, uzlaşmacı tutumdur."],
 "Musul, ateşkesten sonra İngilizlerce işgal edilmiştir; Mustafa Kemal'in tutumu ateşkese aykırı işgallere karşı çıkmaktır.", "Aykırı istek → reddetme.", kok_tipi="karar", beceri="karar verme"))

O = [
 oy("Grafikte İzmir'in işgalinden sonraki iki hafta içinde bazı şehirlerde yapılan protesto mitinglerinin sayısı temsilî olarak verilmiştir.",
    [("Grafiğe göre en az mitingin yapıldığı şehri ve miting sayısını yazınız.", 5, "Sivas, 2 miting."),
     ("Mitinglerin farklı şehirlere yayılmasından halkın tutumuyla ilgili hangi sonuç çıkarılabilir? Açıklayınız.", 10, "İşgallere tepki yalnız işgal edilen yerlerle sınırlı kalmamış, bütün yurtta millî bilinç ve dayanışma güçlenmiştir.")],
    g=("bar", "Protesto mitingi sayısı (temsilî)", MIT[0], MIT[1], "miting")),
 oy("Kavram haritasının merkezine “Mondros'tan sonra halkın tutumu” yazılmıştır.",
    [("Halkın işgallere karşı kurduğu iki yararlı cemiyeti yazınız.", 6, "Örnek: İzmir Müdafaa-i Hukuk-ı Osmaniye, Redd-i İlhak, Trakya-Paşaeli, Kilikyalılar, Şark Vilayetleri Müdafaa-i Hukuk, Trabzon Muhafaza-i Hukuk (her biri 3 puan)."),
     ("Halkın kurduğu cemiyetlerin bölgesel olmasının nedenini açıklayınız.", 9, "Cemiyetler, yaşadıkları bölgeyi tehdit eden işgal ya da azınlık faaliyetine karşı kurulmuş; ortak bir merkez ve önder henüz yoktu.")],
    g=("ust", "V33", ["Müdafaa-i Hukuk cemiyetleri", "Protesto mitingleri", "İlk kurşun: Hasan Tahsin", "Silah ve cephane saklama", "?", "Mondros'tan sonra halkın tutumu"], [], 30)),
 oy("Mondros'tan birkaç gün sonra İngilizler, ateşkes imzalandığında Osmanlı askerinin elinde olan Musul'u işgal etti.",
    [("Bu işgalde İngilizlerin dayandığı Mondros maddesini yazınız.", 5, "7. madde (güvenliği tehdit eden durumda stratejik noktaları işgal etme)."),
     ("Musul'un işgalinin, Mondros maddelerinin nasıl yorumlandığını gösterdiğini açıklayınız.", 10, "Belirsiz ifadeli 7. madde İtilaf devletlerince geniş yorumlanmış; ateşkesten sonra bile istedikleri yeri işgal edebilmişlerdir.")]),
 oy("Görselde 30 Ekim 1918'de Mondros Ateşkes Antlaşması'nın imzalandığı liman canlandırılmıştır.",
    [("Antlaşmanın imzalandığı adayı ve gemiyi yazınız.", 5, "Limni Adası'ndaki Mondros Limanı'nda, Agamemnon zırhlısında."),
     ("Mondros ile Osmanlı Devleti'nin fiilen sona erdiği söylenir. Bu yargıyı açıklayınız.", 10, "Ordu terhis edildi, silahlar ve gemiler teslim edildi, ulaşım ve haberleşme İtilaf'a geçti, işgallerin yolu açıldı; devlet kendini savunamaz hâle geldi.")],
    g=("ust", "V01", [], [], 40)),
]
if __name__ == "__main__": set_kaydet("3", 6, S, O, tohum=3)
