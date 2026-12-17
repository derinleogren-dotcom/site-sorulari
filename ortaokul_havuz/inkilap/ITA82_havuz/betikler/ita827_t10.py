from arac import *
from ita827_ortak import *
S = []
# 1 K2 mahkeme · kolay
S.append(q("görselli", "kolay", "K2",
 "Görselde TBMM'nin Eylül 1920'de kurduğu mahkemelerden biri canlandırılmıştır.\n\n<b>Bu mahkemelerin üyeleri aşağıdakilerden hangisinin arasından seçilmiştir?</b>",
 ["TBMM üyeleri", "Padişahın atadığı kadılar", "İtilaf devletlerinin subayları", "Mebusan Meclisi üyeleri"],
 ["Karıştırılan kurum: Padişahın bu mahkemelerle ilgisi yoktur.", "Karıştırılan kurum: İtilaf devletleri Millî Mücadele'ye karşıdır.", "Karıştırılan kurum: Mebusan Meclisi İstanbul'daki meclistir ve 1920'de dağılmıştır."],
 "İstiklal Mahkemelerinin üyeleri TBMM üyeleri arasından seçilmiştir; bu durum TBMM'nin yargı yetkisini de kullandığını gösterir.", "TBMM üyeleri.", cevap="A",
 g=("ust", "V03", [], [], 40), beceri="kavram bilgisi"))

# 2 K1 öncüllü · orta
S.append(q("öncüllü", "orta", "K1",
 "Çerkez Ethem ayaklanmasıyla ilgili şunlar söylenmiştir:\n\nI. Düzensiz kuvvetler döneminin sona ermesini hızlandırmıştır.\nII. Ethem'in Yunanlılara sığınmasıyla sonuçlanmıştır.\nIII. İstanbul hükûmetinin kışkırtmasıyla çıkmıştır.\n\n"
 "<b>Bunlardan hangileri doğrudur?</b>",
 ["Yalnız II", "I ve II", "I ve III", "I, II ve III"],
 ["Eksik değerlendirme: I de doğrudur.", "Kavram yanılgısı: Ethem İstanbul'un kışkırtmasıyla ayaklanmamıştır.", "Kavram yanılgısı: III yanlıştır."],
 "Çerkez Ethem, kuvvetlerinin düzenli orduya katılmasını istemediği için ayaklanmış; yenilince Yunanlılara sığınmıştır. Ayaklanmanın bastırılması düzensiz kuvvetler döneminin sona ermesini hızlandırmıştır.", "I ve II.", cevap="B",
 beceri="ayırt etme"))

# 3 K3 V20 · kolay
S.append(q("görselli", "kolay", "K3",
 "Haritada bazı yerler numaralarla gösterilmiştir (1 İstanbul, 2 Hendek, 3 Bolu, 4 Ankara). Kesik ok, 1920 baharında bir yerden diğerine gönderilen kuvveti göstermektedir.\n\n<b>Bu haritayla ilgili aşağıdakilerden hangisi söylenemez?</b>",
 ["1 numaralı yerdeki hükûmet bölgeye kuvvet göndermiştir.", "2 ve 3 numaralı yerlerde ayaklanmalar çıkmıştır.",
  "4 numaralı yerde TBMM bulunmaktadır.", "Ok, TBMM'nin ayaklanmacılara gönderdiği yardımı göstermektedir."],
 ["Söylenebilir: İstanbul hükûmeti Kuvâ-yı İnzibatiye'yi bölgeye göndermiştir.", "Söylenebilir: Hendek ve Bolu'da ayaklanmalar çıkmıştır.", "Söylenebilir: TBMM Ankara'dadır."],
 "Ok İstanbul'dan (1) çıkmaktadır ve İstanbul hükûmetinin gönderdiği Kuvâ-yı İnzibatiye'yi gösterir; TBMM ayaklanmacılara yardım etmemiş, ayaklanmaları bastırmıştır.", "Ok İstanbul'dan çıkıyor.", cevap="D",
 g=("ust", "V20", [], ["1", "2", "3", "4"], 44), kok_tipi="olumsuz", beceri="harita okuma"))

# 4 K4 pasta · orta
S.append(q("grafikli", "orta", "K4",
 "Grafikte 1920 yılında ayaklanmalarla mücadelede kullanılan kuvvetlerin oranları temsilî olarak verilmiştir.\n\n<b>Toplam 8000 asker kullanıldığına göre düzenli birliklerde kaç asker bulunmaktadır?</b>",
 ["1600", "2400", "2800", "3600"],
 ["Hesap hatası: Yerel millî kuvvetlerin payı alınmış.", "Hesap hatası: Yüzde 30 alınmış.", "Hesap hatası: Kuvâ-yı Seyyare'nin payı alınmış."],
 "1920'de ayaklanmalarla mücadelede en büyük payı Kuvâ-yı Seyyare almış, düzenli birlikler giderek önem kazanmıştır.", "8000 × 35 ÷ 100 = 2800.", cevap="C",
 g=("pasta", "Kullanılan kuvvetler (temsilî)", KUVVET), beceri="hesaplama"))

# 5 K5 tablo · orta
S.append(q("bağlam + uzun şıklı", "orta", "K5",
 "Tabloda TBMM'ye ve Millî Mücadele'ye karşı çıkan bazı ayaklanmalarda etkili olan etkenler “Var” ya da “Yok” olarak gösterilmiştir.\n\n<b>Tablodaki bilgilere göre aşağıdakilerden hangisi söylenebilir?</b>",
 ["Bütün ayaklanmaları İstanbul hükûmeti kışkırtmıştır.", "Hiçbir ayaklanmada yabancı devletlerin etkisi görülmemiştir.",
  "Bazı ayaklanmalarda birden fazla etken rol oynamıştır.", "Ayrılıkçı istekler bütün ayaklanmalarda etkili olmuştur."],
 ["Tablo okuma hatası: Koçgiri ve Pontus'ta İstanbul'un kışkırtması “Yok” olarak gösterilmiştir.", "Tablo okuma hatası: Koçgiri ve Pontus'ta yabancı kışkırtma “Var” olarak gösterilmiştir.", "Tablo okuma hatası: Ayrılıkçı istek yalnızca Pontus'ta “Var” olarak gösterilmiştir."],
 "Tabloda Pontus satırında hem yabancı kışkırtma hem ayrılıkçı istek “Var” olarak gösterilmiştir; yani bazı ayaklanmalarda birden fazla etken rol oynamıştır.", "Pontus → iki etken.", cevap="C",
 g=("gk", "tablo_svg", ["Ayaklanma", "İstanbul'un kışkırtması", "Yabancı kışkırtma", "Ayrılıkçı istek"],
    [["Anzavur", "Var", "Yok", "Yok"], ["Düzce", "Var", "Yok", "Yok"], ["Koçgiri", "Yok", "Var", "Yok"], ["Pontus", "Yok", "Var", "Var"]], [88, 108, 96, 96]),
 beceri="tablo okuma"))

# 6 K6 eşleştirme · kolay
S.append(q("görselli", "kolay", "K6",
 "Şemada TBMM'nin ve Millî Mücadele yanlılarının ayaklanmalara karşı aldığı bazı tedbirler ve bu tedbirlerin tarihleri karışık olarak verilmiştir.\n\n<b>Doğru eşleştirme aşağıdakilerden hangisidir?</b>",
 ["I-b, II-c, III-a", "I-a, II-b, III-c", "I-c, II-b, III-a", "I-b, II-a, III-c"],
 ["Kronoloji: Ajans Eylül'de değil 6 Nisan 1920'de kurulmuştur.", "Kronoloji: Ajans 29 Nisan'da değil 6 Nisan'da kurulmuştur.", "Kronoloji: Hıyanet-i Vataniye Kanunu Eylül'de değil 29 Nisan 1920'de kabul edilmiştir."],
 "Anadolu Ajansı 6 Nisan 1920'de kurulmuş, Hıyanet-i Vataniye Kanunu 29 Nisan 1920'de kabul edilmiş, İstiklal Mahkemeleri Eylül 1920'de kurulmuştur.", "I-b, II-c, III-a.", cevap="A",
 g=("gk", "eslestir", [("I", "Anadolu Ajansı"), ("II", "Hıyanet-i Vataniye Kanunu"), ("III", "İstiklal Mahkemeleri")],
    [("a", "Eylül 1920"), ("b", "6 Nisan 1920"), ("c", "29 Nisan 1920")], "Tedbir", "Tarih"),
 kok_tipi="eşleştirme", beceri="kronoloji"))

# 7 K7 zaman6 · orta
S.append(q("görselli", "orta", "K7",
 "Zaman şeridinde ayaklanmalarla mücadele sürecindeki bazı gelişmeler oluş sırasına göre verilmiş, kesik çizgili kutu boş bırakılmıştır.\n\n<b>Boş kutuya aşağıdakilerden hangisi yazılmalıdır?</b>",
 ["Anadolu Ajansı kuruldu.", "İstiklal Mahkemeleri kuruldu.", "TBMM açıldı.", "Sakarya Savaşı kazanıldı."],
 ["Kronoloji: Ajans Nisan 1920'de, şeridin başındaki gelişmelerden önce kurulmuştur.", "Kronoloji: TBMM 23 Nisan 1920'de açılmıştır.", "Kronoloji: Sakarya Savaşı Eylül 1921'dedir, şeridin sonundan sonradır."],
 "Boş kutu Ağustos 1920 ile Ocak 1921 arasındadır; seçeneklerden yalnızca Eylül 1920'de kurulan İstiklal Mahkemeleri bu aralığa uyar.", "Eylül 1920 → İstiklal Mahkemeleri.", cevap="B",
 g=("ust", "V30", ["Mayıs 1920 · Divan-ı Harp idam kararı verdi", "Haziran 1920 · Kuvâ-yı İnzibatiye dağıldı", "Ağustos 1920 · Çapanoğulları bastırıldı", "?",
                   "Ocak 1921 · Çerkez Ethem yenildi", "Haziran 1921 · Koçgiri bastırıldı"], [], 26),
 kok_tipi="sıralama", beceri="kronoloji"))

# 8 K8 yakinsak · kolay
S.append(q("görselli", "kolay", "K8",
 "Şemada Hıyanet-i Vataniye Kanunu'nun çıkarılmasına yol açan nedenler verilmiş, bir kutu boş bırakılmıştır.\n\n<b>Boş kutuya aşağıdakilerden hangisi yazılabilir?</b>",
 ["Sevr Antlaşması'nın imzalanması", "Düzenli ordunun kurulması", "I. İnönü zaferinin kazanılması", "Meclise karşı çıkanları cezalandıracak bir yasanın olmaması"],
 ["Kronoloji: Sevr Ağustos 1920'dedir, kanundan sonradır.", "Kronoloji: Düzenli ordu 1920 sonunda kurulmuştur.", "Kronoloji: I. İnönü 1921'dedir."],
 "Meclisin meşruluğunun tanınmaması, İstanbul'un propagandası, ayaklanmaların artması ve meclise karşı çıkanları cezalandıracak bir yasanın olmaması, 29 Nisan 1920'de Hıyanet-i Vataniye Kanunu'nun çıkarılmasına yol açmıştır.", "Yasa eksikliği.", cevap="D",
 g=("ust", "V08", ["Meclisin meşruluğunun tanınmaması", "İstanbul hükûmetinin propagandası", "Ayaklanmaların artması", "?", "Hıyanet-i Vataniye Kanunu'nun çıkarılması"], [], 28),
 beceri="neden-sonuç"))

# 9 K9 D/Y V21 · zor
S.append(q("görselli", "zor", "K9",
 "Haritada İç Anadolu'daki bazı yerler numaralarla gösterilmiştir (1 Ankara, 2 Yozgat, 3 Zile, 4 Konya).\n\n"
 "I. 2 numaralı yerde Çapanoğulları ayaklanmıştır.\nII. 4 numaralı yerde Delibaş Mehmet ayaklanmıştır.\n"
 "III. 3 numaralı yerdeki ayaklanmayı Pontus Rumları çıkarmıştır.\nIV. Bu yerlerdeki ayaklanmalar 1 numaralı yerdeki meclisi doğrudan tehdit etmiştir.\n\n"
 "<b>Yargıların doğru (D) ya da yanlış (Y) olarak işaretlenmesi aşağıdakilerden hangisidir?</b>",
 ["D - D - Y - D", "D - Y - Y - D", "D - D - D - Y", "Y - D - Y - D"],
 ["Bilgi eksikliği: Delibaş Mehmet Konya'da ayaklanmıştır.", "Kavram yanılgısı: Zile'deki ayaklanma Pontus Rumlarına ait değildir; ayaklanmalar Ankara'yı tehdit etmiştir.", "Bilgi eksikliği: Yozgat'ta Çapanoğulları ayaklanmıştır."],
 "Yozgat'ta Çapanoğulları (D), Konya'da Delibaş Mehmet (D) ayaklanmıştır. Zile'deki ayaklanma İstanbul'un kışkırtmasıyla çıkmıştır, Pontus Rumlarıyla ilgisi yoktur (Y). Ankara'ya yakın bu ayaklanmalar meclisi doğrudan tehdit etmiştir (D).", "D, D, Y, D.", cevap="A",
 g=("ust", "V21", [], ["1", "2", "3", "4"], 44), beceri="harita okuma"))

# 10 K11 hipotez-kanıt · orta
S.append(q("bağlam + uzun şıklı", "orta", "K11",
 "Bir öğrenci şu hipotezi kurmuştur: “Ayaklanmaların bastırılmasında halkın desteği de etkili olmuştur.”\n\n<b>Aşağıdakilerden hangisi bu hipotezi destekleyen bir kanıttır?</b>",
 ["İstanbul hükûmetinin Kuvâ-yı İnzibatiye'yi kurması", "Şeyhülislamın Kuvâ-yı Millîye aleyhine fetva vermesi",
  "Bazı bölgelerde halkın ayaklanmacılara katılmayıp millî kuvvetlere yardım etmesi", "Divan-ı Harp'in Mustafa Kemal hakkında idam kararı vermesi"],
 ["İlgisiz kanıt: Bu gelişme halkın desteğini değil, İstanbul'un girişimini gösterir.", "İlgisiz kanıt: Fetva halkın desteğini göstermez, kışkırtma amaçlıdır.", "İlgisiz kanıt: İdam kararı İstanbul'un tutumunu gösterir."],
 "Halkın ayaklanmacılara katılmayıp millî kuvvetlere yardım etmesi, ayaklanmaların bastırılmasında halk desteğinin etkili olduğunu gösteren bir kanıttır.", "Halk yardımı → kanıt.", cevap="C",
 kok_tipi="hipotez", beceri="kanıt değerlendirme"))

# 11 K12 ağaç · zor
S.append(q("görselli", "zor", "K12",
 "Yukarıdaki etkinlikte Y1'den başlanarak her yargı doğru (D) ya da yanlış (Y) olarak değerlendirilip ilerlenecektir.\n\n<b>Bütün değerlendirmeleri doğru yapan öğrenci hangi çıkışa ulaşır?</b>",
 ["2", "4", "6", "8"],
 ["Kavram yanılgısı: Koçgiri ayaklanması Karadeniz kıyısında değil, Sivas-Zara çevresinde çıkmıştır.", "Kavram yanılgısı: Koçgiri ayaklanmasını Kuvâ-yı İnzibatiye bastırmamıştır.", "Kavram yanılgısı: Koçgiri ayaklanması Sivas çevresinde çıkmıştır."],
 "Koçgiri ayaklanması Sivas çevresinde çıkmıştır (D). Karadeniz kıyısında değil, Sivas'ın Zara ilçesi çevresinde çıkmıştır (Y). Kuvâ-yı İnzibatiye değil, TBMM'nin düzenli birlikleri bastırmıştır (Y).", "D → Y → Y = 4.", cevap="B",
 g=("gk", "agac", ["Koçgiri ayaklanması Sivas çevresinde çıktı.", "Koçgiri ayaklanması Karadeniz kıyısında çıktı.", "Koçgiri ayaklanmasını Kuvâ-yı İnzibatiye bastırdı."]),
 beceri="değerlendirme"))

# 12 H1 telgraf · zor
S.append(q("görselli", "zor", "H1",
 "Görselde 1920'de Ankara'yı Anadolu'ya bağlayan haber ağı temsilî olarak gösterilmiştir. Bu ağ üzerinden Ankara'ya şu telgraf gelmiştir: “Bölgemizdeki isyan bastırılmıştır. Halk, meclisin yanında olduğunu göstermiş; isyancıların bir kısmı silahlarını bırakarak teslim olmuştur.” (temsilî)\n\n<b>Bu telgraftan aşağıdakilerden hangisine ulaşılabilir?</b>",
 ["İsyan İstanbul hükûmetinin yardımıyla bastırılmıştır.", "Halk isyancıları desteklemeye devam etmiştir.",
  "İsyancıların tamamı yakalanarak yargılanmıştır.", "Halkın meclise destek vermesi isyanın bastırılmasında etkili olmuştur."],
 ["Metinde dayanağı yok: Telgrafta İstanbul hükûmetinden söz edilmemektedir.", "Metinle çelişir: Halk meclisin yanında yer almıştır.", "Metinle çelişir: İsyancıların bir kısmı teslim olmuştur, tamamının yakalandığı söylenmemektedir."],
 "Telgrafta halkın meclisin yanında olduğu ve isyancıların teslim olduğu belirtilmektedir; buna göre halk desteği isyanın bastırılmasında etkili olmuştur.", "Halk desteği.", cevap="D",
 g=("ust", "V05", [], [], 40), kok_tipi="kaynak", beceri="kaynak yorumlama"))

O = [
 oy("Grafikte 1920 yılının bazı aylarında Anadolu Ajansı'nın bir günde gönderdiği haber sayısı temsilî olarak verilmiştir.",
    [("Grafiğe göre Nisan'dan Ekim'e günlük haber sayısındaki artışı yazınız.", 5, "50."),
     ("Ajansın haber sayısının artmasının ayaklanmalarla mücadeleye katkısını açıklayınız.", 10, "Daha çok doğru haber daha çok yere ulaşmış, İstanbul'un yanlış haberleri ve kışkırtmaları etkisini yitirmiş, halkın TBMM'ye güveni artmıştır.")],
    g=("cizgi", "Günlük haber sayısı (temsilî)", HABER[0], [("Haber", HABER[1], 1)], "haber")),
 oy("TBMM, ayaklanmalara karşı önce Hıyanet-i Vataniye Kanunu'nu çıkarmış, ardından İstiklal Mahkemelerini kurmuştur.",
    [("Hıyanet-i Vataniye Kanunu'nun kabul edildiği tarihi yazınız.", 5, "29 Nisan 1920."),
     ("İstiklal Mahkemelerinin kurulmasıyla bu tür kanunların uygulanmasının nasıl kolaylaştığını açıklayınız.", 10, "Kanun meclise karşı çıkmayı suç saymıştı; İstiklal Mahkemeleri ise bu suçları ve firarileri hızlı ve kesin kararlarla yargılayarak kanunun caydırıcılığını artırmıştır.")]),
 oy("Tabloda TBMM'ye karşı çıkan bazı ayaklanmalar ve nedenleri verilmiş, bir hücre boş bırakılmıştır.",
    [("Boş hücreye yazılması gereken nedeni yazınız.", 5, "Kuvvetlerinin düzenli orduya katılmasını istememesi."),
     ("Çerkez Ethem ayaklanmasının nedeninin diğer ayaklanmaların nedenlerinden farkını açıklayınız.", 10, "Diğer ayaklanmalar İstanbul hükûmetinin ya da yabancı devletlerin kışkırtmasıyla, Pontus ise ayrılıkçı isteklerle çıkmıştır; Çerkez Ethem ise Millî Mücadele içinden çıkmış bir lider olarak kendi gücünü korumak için ayaklanmıştır.")],
    g=("gk", "tablo_svg", ["Ayaklanma", "Nedeni"],
       [["Anzavur", "İstanbul hükûmetinin kışkırtması"], ["Koçgiri", "İngilizlerin kışkırtması"], ["Pontus", "Ayrılıkçı istekler"], ["Çerkez Ethem", "?"]], [130, 258])),
]
if __name__ == "__main__": set_kaydet("7", 10, S, O, tohum=10)
