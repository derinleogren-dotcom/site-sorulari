from arac import *
from ita826_ortak import *
S = []
# 1 K2 telgraf · kolay
S.append(q("görselli", "kolay", "K2",
 "Görselde 19 Mart 1920'de Ankara'da telgrafla bir genelgenin yurda duyurulması canlandırılmıştır.\n\n<b>Mustafa Kemal bu genelgede aşağıdakilerden hangisini istemiştir?</b>",
 ["Mebusan Meclisi'nin İstanbul'da yeniden toplanmasını", "Ankara'da olağanüstü yetkili bir meclis için seçim yapılmasını", "Bir büyük devletin mandasının kabul edilmesini", "Sivas'ta yeni bir kongre toplanmasını"],
 ["Ters bilgi: İstanbul işgal altındadır.", "Ters bilgi: Manda reddedilmiştir.", "Kronoloji: Sivas Kongresi 1919'da toplanmıştır."],
 "Mustafa Kemal 19 Mart 1920 genelgesiyle Ankara'da olağanüstü yetkilere sahip bir meclisin toplanması için seçim yapılmasını istemiştir.", "Ankara'da olağanüstü meclis.", cevap="B",
 g=("ust", "V25", ["Ankara, 19 Mart 1920 (temsilî)"], [], 40), beceri="kavram bilgisi"))

# 2 K1 öncüllü · orta
S.append(q("öncüllü", "orta", "K1",
 "TBMM'nin açılmasıyla ilgili şunlar söylenmiştir:\n\nI. Millî Mücadele tek merkezden yönetilmeye başlanmıştır.\nII. Temsil Heyeti'nin yürüttüğü görevler meclise geçmiştir.\nIII. Saltanat kaldırılmıştır.\n\n"
 "<b>Bunlardan hangileri TBMM'nin açılmasının sonuçlarındandır?</b>",
 ["Yalnız I", "Yalnız II", "I ve II", "I, II ve III"],
 ["Eksik değerlendirme: II de sonuçtur.", "Eksik değerlendirme: I de sonuçtur.", "Kronoloji: Saltanat 1922'de kaldırılmıştır."],
 "TBMM'nin açılmasıyla Millî Mücadele meclis tarafından yönetilmiş, Temsil Heyeti'nin görevi sona ermiştir. Saltanat ise 1 Kasım 1922'de kaldırılmıştır.", "I ve II.", cevap="C",
 beceri="neden-sonuç"))

# 3 K3 İstanbul-Ankara · orta
S.append(q("görselli", "orta", "K3",
 "Haritadaki ok, 1920 yılında millet iradesini temsil eden meclisin 1 numaralı yerden 2 numaralı yere geçişini göstermektedir (1 İstanbul, 2 Ankara).\n\n<b>Bu değişimle ilgili aşağıdakilerden hangisi söylenemez?</b>",
 ["1 numaralı yerin işgali bu değişimde etkili olmuştur.", "2 numaralı yerde açılan meclis kendini millet iradesinin temsilcisi saymıştır.",
  "2 numaralı yerdeki meclise 1 numaralı yerden gelen milletvekilleri de katılmıştır.", "Değişim padişahın isteğiyle gerçekleşmiştir."],
 ["Doğru bilgi: İstanbul'un işgali meclisi dağıtmıştır.", "Doğru bilgi: TBMM millet iradesini temsil etmiştir.", "Doğru bilgi: Dağıtılan meclisin bazı üyeleri TBMM'ye katılmıştır."],
 "Yeni meclis padişahın isteğiyle değil, İstanbul'un işgali üzerine Mustafa Kemal'in çağrısı ve milletin iradesiyle Ankara'da toplanmıştır.", "Padişah isteği → yanlış.", cevap="D",
 g=("ust", "V18", [], ["1", "2"], 44), kok_tipi="olumsuz", beceri="harita okuma"))

# 4 K4 pasta · kolay
S.append(q("grafikli", "kolay", "K4",
 "Grafikte TBMM'nin ilk aylarında görüşülen konuların dağılımı temsilî olarak verilmiştir.\n\n<b>Grafiğe göre savunma ve iç güvenlik konuları toplam yüzde kaçtır?</b>",
 ["55", "60", "65", "70"],
 ["Hesap hatası: Toplama eksik yapılmış.", "Okuma hatası: Ekonomi ile karıştırılmış.", "Hesap hatası: Sonuç yuvarlanmış."],
 "Savaş koşullarında meclisin en çok savunma ve iç güvenlik konularını görüşmesi doğaldır.", "40 + 25 = 65.", cevap="C",
 g=("pasta", "TBMM'de görüşülen konular (1920)", KONU), beceri="hesaplama"))

# 5 K5 tablo · orta
S.append(q("bağlam + uzun şıklı", "orta", "K5",
 "Tabloda 1920 yılındaki bazı gelişmeler ve bunların ilişkili olduğu ilkeler verilmiştir.\n\n<b>Tablodaki bilgilere göre aşağıdakilerden hangisi söylenebilir?</b>",
 ["Ulusal egemenlik ilkesi birden fazla gelişmeyle ilişkilendirilmiştir.", "Tam bağımsızlık ilkesi meclisin seçimle oluşmasıyla ilişkilendirilmiştir.",
  "Vatanın bütünlüğü ilkesi kapitülasyonlarla ilişkilendirilmiştir.", "Tablodaki her gelişme farklı bir ilkeyle ilişkilendirilmiştir."],
 ["Tablo okuma hatası: Seçimle oluşma ulusal egemenlikle eşleşmiştir.", "Tablo okuma hatası: Kapitülasyonlar tam bağımsızlıkla eşleşmiştir.", "Tablo okuma hatası: İki gelişme aynı ilkeyle eşleşmiştir."],
 "Tabloda meclis üyelerinin seçimle gelmesi ve meclisin üstünde güç tanınmaması, ikisi de ulusal egemenlikle ilişkilendirilmiştir.", "Ulusal egemenlik → 2 gelişme.", cevap="A",
 g=("gk", "tablo_svg", ["Gelişme", "İlgili ilke"],
    [["Millî sınırların belirlenmesi", "Vatanın bütünlüğü"], ["Kapitülasyonların reddi", "Tam bağımsızlık"],
     ["Meclis üyelerinin seçimle gelmesi", "Ulusal egemenlik"], ["Meclisin üstünde güç tanınmaması", "Ulusal egemenlik"]], [218, 170]),
 beceri="tablo okuma"))

# 6 K6 eşleştirme · kolay
S.append(q("görselli", "kolay", "K6",
 "Şemada 1920 yılına ait bazı belge ve kararlar ile bunların içeriği verilmiştir.\n\n<b>Doğru eşleştirme aşağıdakilerden hangisidir?</b>",
 ["I-b, II-c, III-a", "I-a, II-c, III-b", "I-c, II-b, III-a", "I-b, II-a, III-c"],
 ["Karıştırılan belge: Meclisin üstünlüğü 24 Nisan kararlarındadır.", "Karıştırılan belge: Sınırlar Misakımillî'de belirlenmiştir.", "Karıştırılan belge: Ankara'da meclis 19 Mart genelgesinde istenmiştir."],
 "Misakımillî millî sınırları belirlemiş, 19 Mart genelgesi Ankara'da meclis toplanmasını istemiş, 24 Nisan kararları meclisin üstünde güç olmadığını ilan etmiştir.", "I-b, II-c, III-a.", cevap="A",
 g=("gk", "eslestir", [("I", "Misakımillî"), ("II", "19 Mart 1920 genelgesi"), ("III", "24 Nisan 1920 kararları")],
    [("a", "Meclisin üstünde güç olmadığı"), ("b", "Millî sınırların belirlenmesi"), ("c", "Ankara'da olağanüstü yetkili meclis")], "Belge", "İçerik"),
 kok_tipi="eşleştirme", beceri="kavram bilgisi"))

# 7 K7 sıralama · kolay
S.append(q("bağlam", "kolay", "K7",
 "Aşağıda 1920 yılındaki bazı gelişmeler verilmiştir:\n\nI. Mustafa Kemal'in TBMM Başkanı seçilmesi\nII. İstanbul'un resmen işgali\nIII. Ankara'da meclis toplanması için genelge yayımlanması\nIV. TBMM'nin açılması\n\n"
 "<b>Bu gelişmelerin oluş sırası aşağıdakilerden hangisidir?</b>",
 ["II - IV - III - I", "II - III - IV - I", "III - II - IV - I", "II - III - I - IV"],
 ["Kronoloji: Genelge meclisin açılışından öncedir.", "Kronoloji: Genelge işgalden sonradır.", "Kronoloji: Başkan, meclis açıldıktan sonra seçilmiştir."],
 "İstanbul 16 Mart'ta işgal edilmiş, 19 Mart'ta genelge yayımlanmış, TBMM 23 Nisan'da açılmış, Mustafa Kemal 24 Nisan'da başkan seçilmiştir.", "II → III → IV → I.", cevap="B",
 kok_tipi="sıralama", beceri="kronoloji"))

# 8 K8 kavram 5 · orta
S.append(q("görselli", "orta", "K8",
 "Kavram haritasının merkezine “Misakımillî'nin önemi” yazılmış, dallardan biri boş bırakılmıştır.\n\n<b>Boş dala aşağıdakilerden hangisi yazılabilir?</b>",
 ["Cumhuriyet ilan edilmiştir.", "İtilaf devletleri işgalleri sona erdirmiştir.", "Saltanat kaldırılmıştır.", "Türk milletinin istekleri dünyaya duyurulmuştur."],
 ["Kronoloji: Cumhuriyet 1923'te ilan edilmiştir.", "Ters bilgi: İtilaf devletleri İstanbul'u işgal etmiştir.", "Kronoloji: Saltanat 1922'de kaldırılmıştır."],
 "Misakımillî 17 Şubat 1920'de ilan edilerek Türk milletinin istekleri ve millî sınırlar dünyaya duyurulmuştur.", "İstekler dünyaya duyuruldu.", cevap="D",
 g=("ust", "V35", ["Millî sınırlar belirlendi", "Tam bağımsızlık istendi", "Millî Mücadele'nin hedefi belirlendi", "?", "Vatanın bütünlüğü vurgulandı", "Misakımillî'nin önemi"], [], 28),
 beceri="sınıflama"))

# 9 K9 D/Y taşınma · zor
S.append(q("görselli", "zor", "K9",
 "Görselde 1920 yılında İstanbul'da (solda) ve Ankara'da (sağda) toplanan iki meclis gösterilmiştir.\n\n"
 "I. Soldaki meclis Ocak 1920'de toplanmıştır.\nII. Sağdaki meclis Mustafa Kemal'in çağrısıyla toplanmıştır.\n"
 "III. Soldaki meclisin dağıtılması sağdaki meclisin açılmasına yol açmıştır.\nIV. Sağdaki meclis açıldığı gün saltanatı kaldırmıştır.\n\n"
 "<b>Yargıların doğru (D) ya da yanlış (Y) olarak işaretlenmesi aşağıdakilerden hangisidir?</b>",
 ["D - D - Y - Y", "D - Y - D - Y", "D - D - D - Y", "Y - D - D - Y"],
 ["Bilgi eksikliği: Dağıtılma TBMM'nin açılmasına yol açmıştır.", "Bilgi eksikliği: TBMM Mustafa Kemal'in çağrısıyla toplanmıştır.", "Kronoloji: Mebusan Meclisi Ocak 1920'de toplanmıştır."],
 "Mebusan Meclisi Ocak 1920'de toplanmış, dağıtılınca Mustafa Kemal'in çağrısıyla TBMM açılmıştır. Saltanat ise 1922'de kaldırılmıştır.", "D, D, D, Y.", cevap="C",
 g=("ust", "V03", ["İstanbul", "Ankara"], [], 34), beceri="değerlendirme"))

# 10 K10 kart6 · orta
S.append(q("görselli", "orta", "K10",
 "Numaralı kartlara Misakımillî'nin kararları yazılmıştır.\n\n<b>Hangi numaralı karttaki bilgi yanlıştır?</b>",
 ["2", "3", "4", "5"],
 ["Doğru kart: Kapitülasyonların kaldırılması istenmiştir.", "Doğru kart: Boğazlar güvenlik şartıyla ticarete açılacaktır.", "Doğru kart: Azınlık hakları karşılıklılık esasına göre düzenlenmiştir."],
 "Misakımillî'de Kars, Ardahan ve Batum için gerekirse halk oylaması yapılabileceği belirtilmiştir.", "2. kart yanlış.", cevap="A",
 g=("ust", "V31", ["Son Osmanlı Mebusan Meclisi'nde kabul edildi.", "Kars, Ardahan ve Batum'un hiçbir koşulda halk oylamasına sunulmayacağı belirtildi.",
                   "Kapitülasyonların kaldırılması istendi.", "Boğazların güvenlik şartıyla ticarete açılacağı belirtildi.",
                   "Azınlık hakları karşılıklılık esasına göre düzenlendi.", "Gelişmeyi engelleyen borç şartları reddedildi."], [], 28, kart_ek(6)),
 kok_tipi="hata", beceri="hata bulma"))

# 11 Tip3k karar · zor
S.append(q("bağlam + uzun şıklı", "zor", "Tip3k",
 "Mebusan Meclisi dağıtıldıktan sonra Mustafa Kemal, yeni meclisi İstanbul yerine Ankara'da toplamaya karar vermiştir.\n\n<b>Bu kararın gerekçesi aşağıdakilerden hangisidir?</b>",
 ["Ankara'nın Osmanlı Devleti'nin başkenti olması", "Ankara'da İtilaf devletlerinin askerî birliklerinin bulunması",
  "Ankara'nın deniz yoluyla Avrupa'ya en yakın şehir olması", "Ankara'nın işgal altında olmaması, ulaşım ve haberleşme olanaklarına sahip olması ve cepheye yakın bulunması"],
 ["Ters bilgi: Başkent İstanbul'dur.", "Ters bilgi: Ankara işgal altında değildir.", "Ters bilgi: Ankara iç bölgededir."],
 "Ankara işgalden uzak, demiryolu ve telgraf bağlantısı olan, Batı Cephesi'ne yakın bir şehir olduğu için meclisin güvenle toplanabileceği yer olarak seçilmiştir.", "Güvenli + ulaşım + cephe.", cevap="D",
 kok_tipi="karar", beceri="karar verme"))

# 12 H1 belge · zor
S.append(q("bağlam + uzun şıklı", "zor", "H1",
 "Belgede Misakımillî'nin Boğazlarla ilgili maddesi verilmiştir.\n\n<b>Bu maddeden aşağıdakilerden hangisi çıkarılabilir?</b>",
 ["Boğazların sonsuza kadar bütün gemilere kapatılacağı", "Güvenlik sağlanırsa Türk milletinin uluslararası iş birliğine açık olduğu",
  "Boğazların yönetiminin tamamen yabancı devletlere bırakılacağı", "Marmara Denizi'nin millî sınırların dışında kaldığı"],
 ["Ters yorum: Madde Boğazların ticarete açılmasını kabul eder.", "Ters yorum: Karar ilgili devletlerle birlikte verilecektir ve güvenlik esastır.", "Ters yorum: Marmara'nın güvenliği sağlanmalıdır."],
 "Madde, İstanbul ve Marmara'nın güvenliği sağlanırsa Boğazların dünya ticaretine açılabileceğini belirtir; bu da güvenliği önceleyen ama iş birliğine açık bir tutumu gösterir.", "Güvenlik + iş birliği.", cevap="B",
 g=("ust", "V07", MISAK4, [], 30), kok_tipi="kaynak", beceri="kaynak yorumlama"))

O = [
 oy("Zaman şeridinde Aralık 1919 ile Mayıs 1920 arasındaki bazı gelişmeler verilmiş, kesik çizgili kutu boş bırakılmıştır.",
    [("Boş kutuya yazılması gereken gelişmeyi yazınız.", 5, "İstanbul'un resmen işgali (16 Mart 1920)."),
     ("Bu gelişmenin TBMM'nin açılmasına etkisini açıklayınız.", 10, "İşgalle Mebusan Meclisi dağıtılmış, millet iradesini temsil edecek yeni bir meclis gerekmiş ve TBMM Ankara'da açılmıştır.")],
    g=("ust", "V16", ["Aralık 1919 · Temsil Heyeti Ankara'da", "Ocak 1920 · Misakımillî", "?", "Nisan 1920 · TBMM açıldı", "Mayıs 1920 · Hükûmet kuruldu"], [], 30)),
 oy("Görselde İstanbul kıyısı canlandırılmıştır. İtilaf devletleri 16 Mart 1920'de İstanbul'u resmen işgal etmiştir.",
    [("İşgalden sonra bazı milletvekillerinin ve aydınların sürgün edildiği yeri yazınız.", 5, "Malta."),
     ("İtilaf devletlerinin İstanbul'u resmen işgal etmesinin nedenini açıklayınız.", 10, "Mebusan Meclisi'nin Misakımillî'yi kabul etmesi ve Millî Mücadele'nin güçlenmesi üzerine millî iradeyi bastırmak istemişlerdir.")],
    g=("ust", "V26", ["İstanbul, 16 Mart 1920 (temsilî)"], [], 40)),
 oy("Görselde Ankara'da açılan ilk meclisin binası gösterilmiştir.",
    [("Meclisin açıldığı tarihi yazınız.", 5, "23 Nisan 1920."),
     ("Meclisin “olağanüstü yetkili” olmasının nedenini açıklayınız.", 10, "Ülke işgal altındaydı ve savaş sürüyordu; hızlı karar alabilmek için yasama ve yürütme yetkileri mecliste toplanmıştır.")],
    g=("ust", "V22", ["TBMM, Ankara, 1920 (temsilî)"], [], 40)),
 oy("Grafikte TBMM'nin ilk aylarında görüşülen konuların dağılımı temsilî olarak verilmiştir.",
    [("Grafikte en az görüşülen konuyu yazınız.", 5, "Eğitim."),
     ("Savunma konusunun en çok görüşülmesinin nedenini açıklayınız.", 10, "Ülke işgal altındaydı; meclisin öncelikli görevi vatanı savunmak ve düzenli orduyu kurmaktı.")],
    g=("pasta", "TBMM'de görüşülen konular (1920)", KONU)),
]
if __name__ == "__main__": set_kaydet("6", 5, S, O, tohum=5)
