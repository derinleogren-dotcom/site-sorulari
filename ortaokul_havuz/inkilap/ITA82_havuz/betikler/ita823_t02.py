from arac import *
S = []
MAD = [("Askerî konular", 48), ("Ulaşım ve haberleşme", 20), ("Esirler ve diğer", 32)]
# 1 K2 İstanbul gemiler · kolay
S.append(q("görselli", "kolay", "K2",
 "Görselde Kasım 1918'de İstanbul Boğazı'na demirleyen İtilaf savaş gemileri canlandırılmıştır.\n\n<b>Bu durum, Mondros Ateşkes Antlaşması'nın aşağıdaki maddelerinden hangisinin uygulanmasıdır?</b>",
 ["Boğazların İtilaf devletlerine açılması", "Osmanlı ordusunun terhis edilmesi", "Doğudaki altı vilayette karışıklık çıkarsa buraların işgal edilmesi", "Toros tünellerinin işgal edilmesi"],
 ["İlgisiz madde: Görselde ordu değil gemiler vardır.", "İlgisiz madde: Görsel İstanbul'dadır.", "İlgisiz madde: Toros tünelleri Adana yakınındadır."],
 "Mondros ile Boğazlar İtilaf'a açılmış, 13 Kasım 1918'de İtilaf donanması İstanbul'a gelmiştir.", "Boğazda İtilaf gemileri → Boğazların açılması.",
 g=("ust", "V04", []), beceri="görsel yorumlama"))

# 2 K1 öncüllü · zor
S.append(q("öncüllü", "zor", "K1",
 "Mondros'tan sonra Padişah Vahdettin ve İstanbul hükûmeti, İtilaf devletleriyle iyi geçinerek saltanatı ve devleti koruyabileceklerini düşündü. Meclis-i Mebusan Aralık 1918'de kapatıldı; "
 "işgallere karşı direnenler İtilaf devletlerini kızdırmamak gerekçesiyle durdurulmaya çalışıldı.\n\n"
 "Bu bilgilere göre,\nI. Osmanlı yönetimi işgallere karşı silahlı direnişi desteklemiştir.\nII. Osmanlı yönetimi kurtuluşu İtilaf devletlerinin iyi niyetinde aramıştır.\nIII. Millî iradeyi temsil eden bir kurum devre dışı bırakılmıştır.\n\n"
 "<b>yargılarından hangilerine ulaşılabilir?</b>",
 ["Yalnız I", "Yalnız II", "I ve III", "II ve III"],
 ["Ters bilgi: Yönetim direnişi durdurmaya çalışmıştır.", "Eksik çıkarım: Meclis-i Mebusan'ın kapatılması III'ü gösterir.", "Ters bilgi: I yanlıştır."],
 "Osmanlı yönetimi Mondros'tan sonra teslimiyetçi bir tutum izlemiş, millî direnişe karşı çıkmıştır.", "II ve III doğru.", cevap="D", beceri="çıkarım"))

# 3 K3 üç panel · orta
S.append(q("görselli", "orta", "K3",
 "Yukarıdaki üç panel, Mondros'tan sonra Osmanlı yönetimini, orduyu ve halkı temsil etmektedir.\n\n<b>Aşağıdakilerden hangisi III numaralı panelde temsil edilenlerin tutumuna örnek gösterilemez?</b>",
 ["Meclis-i Mebusan'ın kapatılması", "Müdafaa-i Hukuk cemiyetlerinin kurulması", "İşgalleri protesto eden mitinglerin düzenlenmesi", "Bölgesel silahlı direniş birliklerinin oluşturulması"],
 ["Uygun örnek: Cemiyetleri halk kurmuştur.", "Uygun örnek: Mitingleri halk düzenlemiştir.", "Uygun örnek: Kuvâ-yı Millîye halktan doğmuştur."],
 "Meclis-i Mebusan'ı padişah kapatmıştır; bu, yönetimin tutumudur.", "III halk; Meclis'in kapatılması yönetimin işi.",
 g=("ust", "V05", ["I · Yönetim", "II · Ordu", "III · Halk"], [], 36), kok_tipi="olumsuz", beceri="sınıflama"))

# 4 K5 tablo · orta
S.append(q("görselli", "orta", "K5",
 "Tabloda Mondros'tan sonra kurulan bazı millî cemiyetler, faaliyet gösterdikleri bölgeler ve karşı oldukları tehlikeler verilmiştir.\n\n<b>Tabloya göre aşağıdakilerden hangisi söylenebilir?</b>",
 ["Millî cemiyetler, bulundukları bölgeye yönelen tehlikeye karşı kurulmuştur.", "Cemiyetlerin hepsi aynı devlete karşı kurulmuştur.",
  "Cemiyetler yalnızca İstanbul'da faaliyet göstermiştir.", "Cemiyetler İtilaf devletlerinin desteğiyle kurulmuştur."],
 ["Tablo okuma: Tehlikeler farklıdır.", "Tablo okuma: Bölgeler farklıdır.", "Dayanaksız: Cemiyetler işgallere karşı kurulmuştur."],
 "Millî cemiyetler bölgesel nitelikte olup kendi yörelerini işgal ve ilhak tehlikesine karşı korumayı amaçlamıştır.", "Her satırda bölge ve ona özgü tehlike.",
 g=("gk", "tablo_svg", ["Cemiyet", "Bölge", "Tehlike"],
    [["Trakya-Paşaeli", "Trakya", "Yunan ve Bulgar"], ["Kilikyalılar", "Adana çevresi", "Fransız ve Ermeni"], ["Şark Vilayetleri M. Hukuk", "Doğu Anadolu", "Ermeni"],
     ["Trabzon Muhafaza-i Hukuk", "Doğu Karadeniz", "Rum (Pontus)"], ["İzmir Müdafaa-i Hukuk", "İzmir", "Yunan"]], [160, 116, 112]),
 beceri="tablo okuma"))

# 5 K6 eşleştirme 4+4 · kolay
S.append(q("görselli", "kolay", "K6",
 "Şemanın sol sütununda Mondros'tan sonra faaliyet gösteren bazı zararlı cemiyetler, sağ sütununda amaçları karışık olarak verilmiştir.\n\n<b>Doğru eşleştirme aşağıdakilerden hangisidir?</b>",
 ["1-d, 2-a, 3-b, 4-c", "1-a, 2-d, 3-b, 4-c", "1-d, 2-a, 3-c, 4-b", "1-b, 2-a, 3-d, 4-c"],
 ["Karıştırılan cemiyet: Pontus Karadeniz'de, Mavri Mira Bizans'ı hedefler.", "Karıştırılan cemiyet: Ermeni cemiyetleri ile Wilson Prensipleri yer değiştirmiş.", "Karıştırılan cemiyet: Mavri Mira Ermeni devleti değil Bizans'ı hedefler."],
 "Mavri Mira Bizans'ı yeniden kurmayı, Pontus Karadeniz'de Rum devletini, Taşnak ve Hınçak Doğu'da Ermeni devletini, Wilson Prensipleri Amerikan mandasını amaçlamıştır.", "1-d, 2-a, 3-b, 4-c.",
 g=("ust", "V34", ["Mavri Mira", "Pontus Rum Cemiyeti", "Taşnak ve Hınçak", "Wilson Prensipleri Cemiyeti",
                   "Karadeniz'de bir Rum devleti kurmak", "Doğu Anadolu'da bir Ermeni devleti kurmak", "Amerikan mandasını savunmak", "Bizans'ı yeniden kurmak"], [], 40, eslestir_ek(4)),
 kok_tipi="eşleştirme", beceri="sınıflama"))

# 6 K7 karşılaştırma terazi · orta
S.append(q("görselli", "orta", "K7",
 "Terazinin sol kefesine Osmanlı yönetiminin, sağ kefesine Mustafa Kemal'in Mondros karşısındaki tutumu yazılmıştır.\n\n<b>Bu iki tutum karşılaştırıldığında aşağıdakilerden hangisi söylenebilir?</b>",
 ["Osmanlı yönetimi İtilaf devletlerine uyum göstermeyi, Mustafa Kemal ise haksız uygulamalara direnmeyi seçmiştir.",
  "İki taraf da İtilaf devletlerine silahla karşı koymayı savunmuştur.", "Mustafa Kemal ateşkesin bütün maddelerine uyulmasını istemiştir.",
  "Osmanlı yönetimi Mustafa Kemal'in görüşlerini benimseyerek ordunun dağıtılmasını engellemiştir."],
 ["Ters karşılaştırma: Yönetim uyumu seçmiştir.", "Ters bilgi: Mustafa Kemal haksız maddelere karşı çıkmıştır.", "Ters bilgi: Yönetim ordunun terhisini uygulamıştır."],
 "Mondros karşısında Osmanlı yönetimi teslimiyetçi, Mustafa Kemal ise direnişçi bir tutum takınmıştır.", "Sol: uyum; sağ: direniş.",
 g=("ust", "V29", ["İtilaf'la iyi geçinmek", "Haksız işgale direnmek"], [], 36), kok_tipi="karşılaştırma", beceri="karşılaştırma"))

# 7 K10 hata notlar · kolay
S.append(q("görselli", "kolay", "K10",
 "Yukarıda Ece'nin Mondros'tan sonraki işgallerle ilgili notları verilmiştir.\n\n<b>Ece'nin numaralı notlarından hangisi yanlıştır?</b>",
 ["1", "2", "3", "4"],
 ["Doğru not: Musul'u İngilizler işgal etmiştir.", "Doğru not: Antalya ve Konya'yı İtalyanlar işgal etmiştir.", "Doğru not: İzmir'i Yunanlar işgal etmiştir."],
 "Adana ve Mersin Fransızlar tarafından işgal edilmiştir.", "2 yanlış: Fransız işgali.", cevap="B",
 g=("gk", "numarali", "Ece'nin notları: İşgaller", ["Musul İngilizlerce işgal edildi.", "Adana ve Mersin İtalyanlarca işgal edildi.", "Antalya ve Konya İtalyanlarca işgal edildi.", "İzmir 15 Mayıs 1919'da Yunanlarca işgal edildi."]),
 beceri="hata bulma"))

# 8 K11 hipotez-kanıt gazete · zor
S.append(q("görselli", "zor", "K11",
 "Görselde Mayıs 1919'a ait bir gazete sayfası temsilî olarak verilmiştir. Bir öğrenci şu hipotezi kurmuştur: “Mondros'tan sonra İstanbul hükûmeti işgallere karşı etkisiz bir tutum izlemiştir.”\n\n"
 "<b>Aşağıdakilerden hangisi bu hipotezi destekleyen bir kanıttır?</b>",
 ["İzmir işgal edilirken hükûmetin askerlere karşı koymamaları yönünde emir vermesi", "Mustafa Kemal'in İskenderun'a çıkarmaya karşı direnme emri vermesi",
  "Redd-i İlhak Cemiyeti'nin kurulması", "İstanbul'da işgali protesto eden mitinglerin yapılması"],
 ["İlgisiz kanıt: Mustafa Kemal'in tutumudur.", "İlgisiz kanıt: Halkın tutumudur.", "İlgisiz kanıt: Halkın tutumudur."],
 "İstanbul hükûmeti İtilaf devletlerini kızdırmamak için işgallere karşı direnmeyi engellemiştir.", "Hükûmetin 'karşı koymayın' emri → etkisizlik.",
 g=("ust", "V28", ["İZMİR İŞGAL EDİLDİ", "Hükûmet: “Askerlerimiz karşı koymayacaktır.”", "Halk, şehrin dört bir yanında toplanarak işgali protesto etti. (temsilî)"], [], 40),
 kok_tipi="hipotez", beceri="kanıt değerlendirme"))

# 9 K13 görüş balon · orta
S.append(q("görselli", "orta", "K13",
 "Görselde soldan sağa Defne, Emre ve Elif, Mondros'tan sonraki gelişmeler hakkındaki görüşlerini paylaşmaktadır.\n\n<b>Hangi öğrencilerin görüşü doğrudur?</b>",
 ["Defne ve Elif", "Yalnız Defne", "Defne ve Emre", "Emre ve Elif"],
 ["Eksik değerlendirme: Elif'in görüşü de doğrudur.", "Ters bilgi: İtilaf devletleri Wilson İlkeleri'ne uymamıştır.", "Ters bilgi: Emre'nin görüşü yanlıştır."],
 "Wilson İlkeleri'nin 12. maddesi Türk çoğunluğa egemenlik öngörmüş, ancak İtilaf devletleri buna uymamıştır; bazı aydınlar manda ve himayeyi savunmuştur.", "Defne D, Emre Y, Elif D.",
 g=("ust", "V12", ["Wilson İlkeleri, Türklerin çoğunlukta olduğu yerlerin Türklere bırakılmasını öngörüyordu.", "İtilaf devletleri işgallerde Wilson İlkeleri'ne uydu.", "Bazı aydınlar kurtuluşu büyük bir devletin mandasında aradı."], [], 36),
 kok_tipi="görüş", beceri="değerlendirme"))

# 10 Tip3d düzeltme · kolay
S.append(q("bağlam", "kolay", "Tip3d",
 "Asya'nın ödevindeki cümle şudur: “Mondros Ateşkes Antlaşması'nı Osmanlı Devleti adına Sadrazam Talat Paşa imzalamıştır.”\n\n<b>Bu cümleyi doğru hâle getirmek için aşağıdakilerden hangisi yapılmalıdır?</b>",
 ["“Sadrazam Talat Paşa” yerine “Bahriye Nazırı Rauf Bey” yazılmalıdır.", "“Mondros” yerine “Brest-Litovsk” yazılmalıdır.", "“Osmanlı Devleti” yerine “Almanya” yazılmalıdır.", "“Ateşkes” yerine “Barış” yazılmalıdır."],
 ["Yanlış düzeltme: Brest-Litovsk Rusya ile imzalanmıştır.", "Yanlış düzeltme: Mondros Osmanlı ile imzalanmıştır.", "Yanlış düzeltme: Mondros bir ateşkes antlaşmasıdır."],
 "Mondros'u Osmanlı adına Bahriye Nazırı Rauf (Orbay) Bey imzalamıştır.", "İmzalayan kişi yanlış.", kok_tipi="düzeltme", beceri="hata düzeltme"))

# 11 Tip3k karar toplantı · orta
S.append(q("görselli", "orta", "Tip3k",
 "Görselde 1919'da bir Anadolu kasabasının ileri gelenlerinin yaptığı toplantı canlandırılmıştır. Yakındaki bir şehrin işgal edildiği haberi gelmiş, İstanbul hükûmetinden ise yardım beklenmemektedir.\n\n"
 "<b>Toplantıdakilerin alabileceği en uygun karar aşağıdakilerden hangisidir?</b>",
 ["Bir Müdafaa-i Hukuk cemiyeti kurup halkı örgütlemek", "İşgalci devletten koruma istemek", "Kasabayı boşaltıp İstanbul'a göç etmek", "Hiçbir şey yapmadan barış konferansının kararını beklemek"],
 ["Uygun değil: Bu, manda ve himaye anlayışıdır.", "Uygun değil: Vatan savunması terk edilir.", "Uygun değil: Pasif bekleyiş işgale zemin hazırlar."],
 "Mondros'tan sonra halk, Müdafaa-i Hukuk cemiyetleri kurarak bölgesini savunmak için örgütlenmiştir.", "Hükûmet yok → halk örgütlenmeli.",
 g=("ust", "V27", ["Gündem: İşgal tehlikesi"], [], 44), kok_tipi="karar", beceri="karar verme"))

# 12 H1 telgraf · zor
S.append(q("uzun şıklı + görselli", "zor", "H1",
 "Görselde 1919 baharında Erzurum'dan İstanbul'a gönderilen bir telgraf temsilî olarak verilmiştir.\n\n<b>Bu belgeye göre aşağıdakilerden hangisine ulaşılabilir?</b>",
 ["Doğu Anadolu halkı, bölgede bir Ermeni devleti kurulması tehlikesine karşı örgütlenmeye başlamıştır.",
  "Erzurum halkı, bölgenin bir büyük devletin mandasına bırakılmasını istemektedir.",
  "Telgraf, İstanbul hükûmetinin Erzurum'a asker gönderdiğini bildirmektedir.",
  "Doğu Anadolu'da halk, işgallere karşı hiçbir tepki göstermemiştir."],
 ["Ters bilgi: Halk toprağını bırakmayacağını bildirir.", "Dayanaksız: Telgrafta hükûmetin asker gönderdiği yazmaz.", "Ters bilgi: Cemiyet şubesi açılmıştır."],
 "Doğu Anadolu'da Şark Vilayetleri Müdafaa-i Hukuk Cemiyeti, Ermeni devleti kurulması tehlikesine karşı faaliyet göstermiştir.", "Söylenti → halk ayağa kalktı → cemiyet şubesi.",
 g=("ust", "V35", ["TELGRAF · ERZURUM, 1919", "Vilayetimizde bir Ermeni devleti kurulacağı söylentileri", "halkı ayağa kaldırmıştır.", "Şark Vilayetleri Müdafaa-i Hukuk şubesi açıldı.",
                   "Halk, toprağını kimseye bırakmayacağını bildiriyor.", "Hükûmetin dikkatine sunulur.", "(temsilî belge)"], [], 34),
 beceri="kaynak yorumlama"))

# 13 K9 grafik D/Y · orta
S.append(q("grafikli", "orta", "K9",
 "Grafikte Mondros Ateşkes Antlaşması'nın maddelerinin konularına göre dağılımı temsilî olarak verilmiştir.\n\n"
 "I. Maddelerin yarıya yakını askerî konularla ilgilidir.\nII. Ulaşım ve haberleşmeyle ilgili maddeler en büyük paya sahiptir.\nIII. Antlaşma, Osmanlı Devleti'nin askerî gücünü sınırlamayı öne çıkarmıştır.\n\n"
 "<b>Yargıların doğru (D) ya da yanlış (Y) olarak işaretlenmesi aşağıdakilerden hangisidir?</b>",
 ["D - Y - D", "D - D - D", "Y - Y - D", "D - Y - Y"],
 ["Veri okuma: Ulaşım ve haberleşme %20'dir.", "Veri okuma: Askerî konular %48'dir.", "Eksik çıkarım: En büyük pay askerî konulardadır."],
 "Mondros, Osmanlı ordusunu terhis ederek ve stratejik noktaları işgale açarak Osmanlı'yı savunmasız bırakmıştır.", "D (48), Y (20), D.", cevap="A",
 g=("pasta", "Mondros maddelerinin konuları (temsilî)", MAD), beceri="grafik yorumlama"))

O = [
 oy("Mondros'tan sonra Osmanlı yönetimi İtilaf devletleriyle iyi geçinmeye çalıştı, Meclis-i Mebusan'ı kapattı ve işgallere karşı direnenleri durdurmaya çalıştı.",
    [("Meclis-i Mebusan'ın kapatıldığı tarihi yazınız.", 5, "Aralık 1918."),
     ("Osmanlı yönetiminin bu tutumunun nedenini ve sonuçlarını açıklayınız.", 10, "Saltanatı ve kendi konumunu korumak istedi; bu tutum işgalleri kolaylaştırdı, halkın yönetime güveni azaldı ve millî direniş halkın öncülüğünde gelişti.")]),
 oy("Tabloda Mondros'tan sonra kurulan bazı millî cemiyetler ve karşı oldukları tehlikeler verilmiştir.",
    [("Millî cemiyetlerin ortak amacını yazınız.", 5, "Bulundukları bölgeyi işgal ve ilhak tehlikesine karşı korumak."),
     ("Millî cemiyetlerin Millî Mücadele'ye katkılarını açıklayınız.", 10, "Halkı örgütlediler, kamuoyu oluşturdular, Kuvâ-yı Millîye'ye destek verdiler; daha sonra Sivas Kongresi'nde birleştirildiler.")],
    g=("gk", "tablo_svg", ["Cemiyet", "Bölge", "Tehlike"],
       [["Trakya-Paşaeli", "Trakya", "Yunan ve Bulgar"], ["Kilikyalılar", "Adana çevresi", "Fransız ve Ermeni"], ["Şark Vilayetleri M. Hukuk", "Doğu Anadolu", "Ermeni"],
        ["Trabzon Muhafaza-i Hukuk", "Doğu Karadeniz", "Rum (Pontus)"], ["İzmir Müdafaa-i Hukuk", "İzmir", "Yunan"]], [160, 116, 112])),
 oy("Mondros'tan sonra bazı aydınlar, Osmanlı Devleti'nin tek başına kurtulamayacağını düşünerek Amerikan ya da İngiliz mandasını savundu.",
    [("Manda ve himaye düşüncesinin ne anlama geldiğini yazınız.", 5, "Bir ülkenin yönetiminin güçlü bir devletin denetimine bırakılması."),
     ("Mustafa Kemal'in manda ve himayeye karşı çıkmasının nedenini açıklayınız.", 10, "Manda, tam bağımsızlığı ortadan kaldırır; Mustafa Kemal'e göre millet bağımsızlığını kendi gücüyle kazanmalıydı.")]),
 oy("Görselde Mondros'tan sonra İstanbul Boğazı'na demirleyen İtilaf savaş gemileri canlandırılmıştır.",
    [("Bu gelişmenin Mondros'un hangi maddesiyle ilgili olduğunu yazınız.", 5, "Boğazların İtilaf devletlerine açılması / Boğaz istihkâmlarının işgali."),
     ("İstanbul'un İtilaf denetimine girmesinin halk üzerindeki etkisini açıklayınız.", 10, "Halkın moral ve güven duygusu sarsıldı; başkentin bağımsız karar alamadığı anlaşıldı; millî direniş Anadolu'ya kaydı.")],
    g=("ust", "V04", [])),
]
if __name__ == "__main__": set_kaydet("3", 2, S, O, tohum=0)
