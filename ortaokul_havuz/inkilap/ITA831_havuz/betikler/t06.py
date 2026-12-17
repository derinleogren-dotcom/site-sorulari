import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_havuz/inkilap/ITA83_ortak")
from ita83 import *
K = "İTA.8.3.1"; S = []
DOGU = (39.5, 38.8, 46.0, 42.0); GUNEY = (33.8, 35.6, 40.2, 38.4); SK = (42.59, 40.33)
BATUM, ARDAHAN = (41.64, 41.64), (42.70, 41.11)

# 1 · H1 · harita (Batum) · zor
S.append(Q("H1", "zor", "şema",
 "Yukarıdaki haritada Kafkasya sınırındaki bazı yerler numaralandırılmıştır. Mart 1921'de Sovyet Rusya ile imzalanan Moskova Antlaşması'nda bu yerlerden biri, "
 "Gürcistan'a bırakılmış; ancak burada yaşayan Müslüman halka yerel yönetim hakkı tanınması şart koşulmuştur.\n\n"
 "<b>Sözü edilen yer haritada hangi numarayla gösterilmiştir?</b>",
 ["I", "II", "III", "IV"], "A",
 "Moskova Antlaşması ile Batum, yerel yönetim hakkı tanınması şartıyla Gürcistan'a bırakılmış; Kars ve Ardahan Türkiye'de kalmıştır.",
 "I Batum (Karadeniz kıyısı) · II Ardahan · III Kars · IV Gümrü. Gürcistan'a bırakılan Batum'dur.", "Cevap A.",
 {"B": "Konum hatası: Ardahan Türkiye'de kalmıştır.", "C": "Konum hatası: Kars Türkiye'de kalmıştır.",
  "D": "Konum hatası: Gümrü Ermenistan'da kalmıştır; Gürcistan'a bırakılmamıştır."},
 kalip="görselli", beceri="harita okuma", sira_sabit=True,
 gorsel=harita(DOGU, [("I", BATUM, "Batum"), ("II", ARDAHAN, "Ardahan"), ("III", SEHIR["Kars"], "Kars"), ("IV", SEHIR["Gümrü"], "Gümrü")], yazilar=[("Karadeniz", (40.2, 41.6), 40)]),
 baz="ITA831_V01"))

# 2 · K2 · metin (erteleme) · orta
S.append(Q("K2", "orta", "metin",
 "TBMM, Haziran 1920'de Doğu'da Ermenilere karşı harekâta başlama kararı aldı. Ancak Sovyet Rusya'nın Ermenistan'ı da kapsayan Kafkasya politikası nedeniyle "
 "harekât bir süre ertelendi. Sovyet Rusya ile ilişkilerin netleşmesinin ardından harekât Eylül 1920'de başladı.\n\n"
 "<b>Bu bilgilere göre TBMM'nin Doğu harekâtını ertelemesinin temel nedeni aşağıdakilerden hangisidir?</b>",
 ["Sovyet Rusya ile ilişkileri bozmadan hareket etmek istemesi", "Doğu'daki ordunun Batı'ya gönderilmiş olması",
  "Ermenistan'ın barış teklifinde bulunması", "Fransa'nın Güney'de ateşkes istemesi"], "A",
 "TBMM, Batı'ya karşı mücadelede destek alabileceği Sovyet Rusya'yı karşısına almamak için harekâtı ertelemiştir.",
 "Metin: 'Sovyet Rusya'nın ... politikası nedeniyle ertelendi'.", "Cevap A.",
 {"B": "Ters kronoloji: Birlikler Batı'ya Doğu kapandıktan sonra kaydırılmıştır.", "C": "Kronoloji: Ermenistan barışı harekâtın sonunda istemiştir.",
  "D": "Karıştırılan cephe: Fransa ile ateşkes Güney'le ilgilidir."},
 kalip="metin", beceri="neden belirleme"))

# 3 · K1 · öncüllü · orta
S.append(Q("K1", "orta", "metin",
 "Fransızlar Güney'e yerleştikten sonra bölgede Ermeni birliklerini silahlandırdı. Bu birlikler halka baskı yaptı, köylere saldırdı. Halk ise Kuvayımilliye birlikleri "
 "kurarak işgalcilere karşı direnişe geçti. Bu direniş sonunda Maraş ve Urfa'dan Fransızlar çekilmek zorunda kaldı.\n\n"
 "Bu bilgilere göre,\nI. Fransa, bölgedeki işgalini güçlendirmek için yerel unsurlardan yararlanmıştır.\n"
 "II. Halkın direnişi işgalcilerin bazı şehirlerden çekilmesini sağlamıştır.\nIII. Güney'de Fransızlar ile Ermeniler arasında çatışmalar yaşanmıştır.\n\n"
 "<b>yargılarından hangilerine ulaşılabilir?</b>",
 ["Yalnız I", "I ve II", "II ve III", "I, II ve III"], "B",
 "Fransa Ermeni birliklerini işgali sürdürmek için kullanmış; Maraş ve Urfa halk direnişiyle kurtulmuştur.",
 "I: 'Ermeni birliklerini silahlandırdı'. II: 'Maraş ve Urfa'dan çekilmek zorunda kaldı'. III: Metinde Fransız-Ermeni iş birliği var, çatışma yok.", "Cevap B.",
 {"A": "Eksik adım: Direnişin sonucu II'yi doğrudan destekler.", "C": "Ters çıkarım: Fransızlar ve Ermeniler birlikte hareket etmiştir.",
  "D": "Ters çıkarım: III metinle çelişir."},
 kalip="öncüllü", kok_tipi="öncüllü"))

# 4 · K3 · olumsuz (kartlar) · kolay
S.append(Q("K3", "kolay", "şema",
 "Yukarıdaki kartlarda Gümrü Antlaşması ile ilgili dört bilgi verilmiştir.\n\n<b>Kartlardaki bilgilerden hangisi Gümrü Antlaşması'nın sonuçları arasında <u>yer almaz</u>?</b>",
 ["I", "II", "III", "IV"], "C",
 "Gümrü ile Doğu Cephesi kapanmış, Ermenistan Sevr'den vazgeçmiş, Kars Türkiye'de kalmıştır. Hatay ile ilgili düzenleme Ankara Antlaşması'na aittir.",
 "I Doğu Cephesi kapandı · II Ermenistan Sevr'den vazgeçti · III Hatay'da özel yönetim (Ankara Antlaşması) · IV Kars Türkiye'de kaldı.", "Cevap C.",
 {"A": "Gerçek sonuç: Doğu Cephesi Gümrü ile kapanmıştır.", "B": "Gerçek sonuç: Ermenistan Sevr'i geçersiz saymıştır.", "D": "Gerçek sonuç: Kars ve çevresi Türkiye'ye bırakılmıştır."},
 kalip="görselli", beceri="sonuç belirleme", kok_tipi="olumsuz", sira_sabit=True,
 gorsel=kartlar(["Doğu Cephesi kapandı.", "Ermenistan, Sevr'in kendisiyle ilgili hükümlerinden vazgeçti.", "Hatay'da özel bir yönetim kurulması kabul edildi.", "Kars ve çevresi Türkiye'de kaldı."]),
 baz="ITA831_V12"))

# 5 · K4 · hesaplama · kolay
S.append(Q("K4", "kolay", "metin",
 "Fransız birlikleri, İngilizlerin yerine Kasım 1919'da Antep'e yerleşti. Şehir uzun bir direnişten sonra Şubat 1921'de teslim olmak zorunda kaldı. "
 "Fransızlar ise Ankara Antlaşması gereğince Aralık 1921'de şehirden ayrıldı.\n\n"
 "<b>Buna göre Fransızlar Antep'te yaklaşık ne kadar süre kalmıştır?</b>",
 ["1 yıl", "1 yıl 3 ay", "2 yıl 1 ay", "3 yıl"], "C",
 "Antep, Kasım 1919'dan Aralık 1921'e kadar Fransız işgalinde kalmıştır.",
 "Kasım 1919 → Kasım 1921 = 2 yıl; + 1 ay (Aralık) = yaklaşık 2 yıl 1 ay.", "Cevap C.",
 {"A": "Hesap hatası: Şubat 1921'deki teslimden itibaren hesaplanmış (yaklaşık 10 ay).", "B": "Hesap hatası: Kasım 1919'dan şehrin teslim olduğu Şubat 1921'e kadar hesaplanmış.",
  "D": "Hesap hatası: Yıl sayıları (1919, 1920, 1921) sayılmış."},
 kalip="metin", beceri="hesaplama", sira_sabit=True))

# 6 · K5 · çok sütunlu (iki ölçüt) · orta
S.append(Q("K5", "kolay", "şema",
 "Bir öğrenci Doğu ve Güney cephelerini yukarıdaki tabloda karşılaştırmış, Güney Cephesi satırını boş bırakmıştır.\n\n"
 "<b>Öğrencinin Güney Cephesi için yazması gerekenler aşağıdakilerin hangisinde doğru verilmiştir?</b>",
 ["Mücadele edilen güç: Fransızlar ve Ermeni birlikleri · Antlaşma: Ankara", "Mücadele edilen güç: Ermenistan · Antlaşma: Gümrü",
  "Mücadele edilen güç: İngilizler · Antlaşma: Mudanya", "Mücadele edilen güç: Yunanlılar · Antlaşma: Ankara"], "A",
 "Güney'de Fransızlar ve onlarla birlikte hareket eden Ermeni birlikleriyle savaşılmış, cephe Ankara Antlaşması ile kapanmıştır.",
 "Güney: Fransız + Ermeni birlikleri; Ankara Antlaşması (1921).", "Cevap A.",
 {"B": "Karıştırılan cephe: Bu bilgiler Doğu Cephesi'ne aittir.", "C": "Karıştırılan devlet ve antlaşma: İngilizler güneyden 1919'da çekilmiştir; Mudanya Batı'ya aittir.",
  "D": "Karıştırılan devlet: Yunanlılarla Batı Cephesi'nde savaşılmıştır."},
 kalip="görselli + uzun şıklı", beceri="karşılaştırma", uzun=True,
 gorsel=tablo(["Cephe", "Mücadele edilen güç", "Cepheyi kapatan antlaşma"], [["Doğu", "Ermenistan", "Gümrü Antlaşması"], ["Güney", "?", "?"]],
              ikonlar=["kale_surlari", "osmanli_asker"]), baz="ITA831_V10"))

# 7 · K6 · eşleştirme (olay-sonuç) · zor
S.append(Q("K6", "zor", "şema",
 "Yukarıdaki şemanın sol sütununda Doğu ve Güney cephelerindeki bazı gelişmeler, sağ sütununda ise bu gelişmelerin sonuçları verilmiştir.\n\n"
 "<b>Gelişmeler sonuçlarıyla doğru eşleştirildiğinde aşağıdakilerden hangisi elde edilir?</b>",
 ["1-c, 2-a, 3-b", "1-a, 2-c, 3-b", "1-b, 2-a, 3-c", "1-c, 2-b, 3-a"], "A",
 "Gümrü → Doğu'daki birliklerin Batı'ya kaydırılması; Ankara Antlaşması → İtilaf birliğinin bozulması; Maraş direnişi → Fransızların Şubat 1920'de şehirden çekilmesi.",
 "1 Gümrü Antlaşması → c · 2 Ankara Antlaşması → a · 3 Maraş halkının direnişi → b.", "Cevap A.",
 {"B": "Karıştırılan sonuç: İtilaf birliğinin bozulması Gümrü'nün değil Ankara Antlaşması'nın sonucudur.",
  "C": "Karıştırılan sonuç: Fransızların Maraş'tan çekilmesi Gümrü ile ilgili değildir.", "D": "Karıştırılan sonuç: Ankara Antlaşması ile Maraş direnişinin sonuçları yer değiştirmiş."},
 kalip="görselli", beceri="neden-sonuç", sira_sabit=True,
 gorsel=eslestir(["Gümrü Antlaşması", "Ankara Antlaşması", "Maraş halkının direnişi"],
                 ["İtilaf devletleri arasındaki birlik bozuldu.", "Fransızlar Şubat 1920'de şehirden çekildi.", "Doğu'daki birliklerin bir kısmı Batı'ya kaydırıldı."]),
 baz="ITA831_V14"))

# 8 · K7 · zaman şeridi (Güney) · orta
S.append(Q("K7", "orta", "şema",
 "Yukarıdaki zaman şeridinde Güney Cephesi'ndeki gelişmeler sıralanmış, bir durak boş bırakılmıştır.\n\n<b>Kesik çizgili boş durağa aşağıdakilerden hangisi yazılabilir?</b>",
 ["Fransızlar Urfa'dan çekildi.", "Ankara Antlaşması imzalandı.", "İngilizler bölgeyi işgal etti.", "Adana işgalden kurtuldu."], "A",
 "Maraş (Şubat 1920) → Urfa (Nisan 1920) → Antep'in teslimi (Şubat 1921) → Ankara Antlaşması (Ekim 1921).",
 "Boş durak Şubat 1920 ile Şubat 1921 arasındadır: Nisan 1920'de Fransızların Urfa'dan çekilmesi.", "Cevap A.",
 {"B": "Kronoloji: Ankara Antlaşması şeridin son durağındadır.", "C": "Kronoloji: İngiliz işgali şeridin başından öncedir (1918-1919).",
  "D": "Kronoloji: Adana Ocak 1922'de, antlaşmadan sonra kurtulmuştur."},
 kalip="görselli", beceri="kronoloji",
 gorsel=zaman(["Şubat 1920\nMaraş kurtuldu", "Nisan 1920\n?", "Şubat 1921\nAntep teslim oldu", "Ekim 1921\nAnkara Antlaşması"], isaretli=1), baz="ITA831_V15"))

# 9 · K8 · dallanma (sonuçlar) · kolay
S.append(Q("K8", "kolay", "şema",
 "Yukarıdaki şemada Doğu Cephesi'nin kapanmasının sonuçları gösterilmiş, bir sonuç kutusu boş bırakılmıştır.\n\n<b>Boş kutuya aşağıdakilerden hangisi yazılabilir?</b>",
 ["Sevr'in doğu ile ilgili hükümleri geçersiz hâle geldi.", "Fransa, TBMM Hükûmeti'ni tanıdı.", "Saltanat kaldırıldı.", "Hatay Türkiye'ye katıldı."], "A",
 "Gümrü ile Ermenistan Sevr'den vazgeçmiş, Sevr'in doğu hükümleri geçersiz kalmıştır.",
 "Dolu kutular: birlikler Batı'ya · Sovyet yardımı kolaylaştı · TBMM'ye güven arttı · boş.", "Cevap A.",
 {"B": "Karıştırılan cephe: Fransa'nın tanıması Ankara Antlaşması'nın sonucudur.", "C": "Dönem hatası: Saltanat 1922'de kaldırılmıştır.",
  "D": "Dönem hatası: Hatay 1939'da katılmıştır."},
 kalip="görselli", beceri="neden-sonuç",
 gorsel=dallan("Doğu Cephesi'nin kapanması (Aralık 1920)", ["Birliklerin bir kısmı Batı'ya kaydırıldı.", "Sovyet yardımlarının gelişi kolaylaştı.", "Halkın TBMM'ye güveni arttı.", "?"]),
 baz="ITA831_V08"))

# 10 · K9 · D/Y · zor
S.append(Q("K9", "zor", "metin",
 "• Maraş'taki direnişin simge adlarından biri Sütçü İmam'dır.\n"
 "• Antep savunması, Ankara Antlaşması imzalanana kadar kesintisiz sürmüştür.\n"
 "• Urfa'dan Fransızlar 1920 baharında çekilmek zorunda kalmıştır.\n"
 "• Adana, Ankara Antlaşması'ndan sonra işgalden kurtulmuştur.\n\n"
 "<b>Yukarıdaki yargılar sırasıyla doğru (D) ya da yanlış (Y) olarak değerlendirildiğinde aşağıdakilerden hangisi elde edilir?</b>",
 ["D - Y - D - D", "D - D - D - D", "Y - Y - D - D", "D - Y - Y - D"], "A",
 "Sütçü İmam Maraş direnişinin simgesidir. Antep Şubat 1921'de teslim olmuş, Fransızlar Aralık 1921'de çekilmiştir.",
 "1 D · 2 Y (Antep Şubat 1921'de teslim oldu) · 3 D (Nisan 1920) · 4 D (Ocak 1922).", "Cevap A.",
 {"B": "Bilgi hatası: Antep, antlaşmadan aylar önce teslim olmak zorunda kalmıştır.", "C": "Bilgi hatası: Sütçü İmam Maraş direnişinin simge adıdır.",
  "D": "Bilgi hatası: Fransızlar Urfa'dan Nisan 1920'de çekilmiştir."},
 kalip="metin", beceri="doğru-yanlış", sira_sabit=True))

# 11 · K10 · gazete (görsel) · orta
S.append(Q("K10", "orta", "belge",
 "Yukarıda, bir öğrencinin Maraş'ın kurtuluşu için hazırladığı temsilî gazete sayfası görülmektedir. Öğretmeni sayfadaki bilgilerden birinin tarihsel olarak hatalı olduğunu söylemiştir.\n\n"
 "<b>Gazete sayfasındaki hatalı bilgi aşağıdakilerden hangisidir?</b>",
 ["Fransızların Maraş'tan çekilmesine Kâzım Karabekir'in düzenli ordusunun yol açtığı", "Maraş halkının Şubat 1920'de Fransızları şehirden çıkardığı",
  "Direnişin kaledeki bayrağın indirilmesine tepkiyle güçlendiği", "Mücadeleye kadın-erkek bütün halkın katıldığı"], "A",
 "Maraş'ı halk kurtarmıştır; Kâzım Karabekir Doğu Cephesi'nde Ermenilere karşı savaşmıştır.",
 "Manşet: 'Maraş kurtuldu!' Alt başlık: 'Şubat 1920'. Metin: bayrak olayı, halkın katılımı ve hatalı 'Kâzım Karabekir'in ordusu' ifadesi.", "Cevap A.",
 {"B": "Doğru bilgi: Maraş 12 Şubat 1920'de kurtulmuştur.", "C": "Doğru bilgi: Bayrak olayı halkı harekete geçirmiştir.", "D": "Doğru bilgi: Direnişe bütün halk katılmıştır."},
 kalip="görselli + uzun şıklı", beceri="hata bulma", uzun=True,
 gorsel=belge_("gazete", ["MARAŞ KURTULDU!", "12 Şubat 1920 · Fransızlar şehri terk etti", "Kaledeki bayrağımızın indirilmesine öfkelenen halk, kadın erkek ayaklandı. "
               "Kâzım Karabekir'in düzenli ordusunun da yardıma gelmesiyle Fransızlar çekilmek zorunda kaldı."], fs=34), baz="gazete"))

# 12 · K13 · balon · zor
S.append(Q("K13", "zor", "şema",
 "Öğretmen, “Güney Cephesi'nde düzenli ordu olmamasına rağmen halk nasıl başarılı oldu?” diye sormuştur. Öğrencilerin cevapları yukarıda verilmiştir.\n\n"
 "<b>Buna göre hangi öğrencilerin cevabı soruyla ilgili ve doğrudur?</b>",
 ["Defne ve Kerem", "Yalnız Defne", "Kerem ve Ayşe", "Defne, Kerem ve Ayşe"], "A",
 "Güney'deki başarıda halkın topyekûn katılımı ve yerel önderlerin örgütleyiciliği etkili olmuştur.",
 "Defne: halkın her kesimi katıldı (doğru) · Kerem: yerel önderler örgütledi (doğru) · Ayşe: Sovyet ordusu yardım etti (yanlış).", "Cevap A.",
 {"B": "Eksik değerlendirme: Kerem'in yerel önderlerle ilgili cevabı doğrudur.", "C": "Hatalı bilgi: Güney'e Sovyet ordusu yardım etmemiştir.",
  "D": "Hatalı bilgi: Ayşe'nin cevabı yanlıştır."},
 kalip="görselli", beceri="görüş değerlendirme",
 gorsel=ogrenciler(["defne", "kerem", "ayse"], ["Kadın, erkek, genç, yaşlı her kesim mücadeleye katıldı.", "Yerel önderler halkı örgütleyip birlikler kurdu.",
                                             "Sovyet ordusu Güney'e gelip halka yardım etti."]), baz="ITA831_V11"))

# 13 · Tip3d · uzun şıklı · zor
S.append(Q("Tip3d", "zor", "metin",
 "Bir sunumda şu ifade yer almıştır: “Gümrü Antlaşması ile TBMM'nin doğu sınırı bugünkü şeklini aldı. <u>Bu antlaşmayı TBMM adına İstanbul Hükûmeti'nin temsilcileri imzaladı.</u>” "
 "Sunumu dinleyen öğretmen, altı çizili cümlenin hatalı olduğunu belirtmiştir.\n\n<b>Altı çizili cümle aşağıdakilerden hangisiyle değiştirilirse ifade doğru olur?</b>",
 ["Bu antlaşma, TBMM Hükûmeti'nin uluslararası alanda kendi adına imzaladığı ilk antlaşma oldu.",
  "Bu antlaşmayı İtilaf devletleri adına İngiltere imzaladı ve TBMM'yi resmen tanıdı.",
  "Bu antlaşma, Osmanlı Mebusan Meclisi'nin onayından sonra yürürlüğe girdi.",
  "Bu antlaşma ile Ermenistan, Fransa'nın Güney'deki işgalini sona erdirmeyi kabul etti."], "A",
 "Gümrü'yü TBMM Hükûmeti kendi adına imzalamıştır; İstanbul Hükûmeti'nin bir rolü yoktur. (Not: Sınır asıl olarak Kars Antlaşması ile kesinleşmiştir.)",
 "Hata: İstanbul Hükûmeti'nin imzaladığı. Doğrusu: TBMM'nin ilk uluslararası antlaşması.", "Cevap A.",
 {"B": "Ters bilgi: İngiltere Gümrü'nün tarafı değildir.", "C": "Ters bilgi: Mebusan Meclisi Mart 1920'de dağıtılmıştır.",
  "D": "Karıştırılan cephe: Ermenistan'ın Güney'deki Fransız işgaliyle ilgili bir yükümlülüğü yoktur."},
 kalip="bağlam + uzun şıklı", beceri="hata düzeltme", baglam=True, uzun=True))
# Not: ilk cümle de tartışmalı (sınır Kars ile kesinleşti); kökü sadeleştir:
S[-1]["kok"] = S[-1]["kok"].replace("Gümrü Antlaşması ile TBMM'nin doğu sınırı bugünkü şeklini aldı.", "Gümrü Antlaşması ile Doğu Cephesi kapandı.")

# 14 · Tip3k · grafik (temsilî) · orta
S.append(Q("Tip3k", "orta", "grafik",
 "Yukarıdaki temsilî grafikte, Doğu Cephesi'nde Kars'ın alınmasıyla ele geçirilen bazı silah ve malzemelerin miktarı gösterilmiştir.\n\n"
 "<b>Bu grafik aşağıdaki yargılardan hangisine kanıt olarak gösterilebilir?</b>",
 ["Doğu'daki zafer, TBMM ordusuna önemli miktarda savaş malzemesi kazandırmıştır.", "Kars, Gümrü Antlaşması ile Türkiye'ye bırakılmıştır.",
  "Doğu harekâtı Sovyet Rusya'nın isteğiyle ertelenmiştir.", "Ele geçirilen silahlar Güney Cephesi'ne gönderilmiştir."], "A",
 "Grafik ele geçirilen malzeme miktarını gösterir; yalnız bununla ilgili yargıya kanıt olur.",
 "Top, makineli tüfek, tüfek ve mermi sandığı miktarları (temsilî).", "Cevap A.",
 {"B": "Doğru ama grafikte yok: Antlaşma maddesi grafikle kanıtlanamaz.", "C": "Grafikte yok: Erteleme bilgisi grafikte bulunmaz.",
  "D": "Grafikte yok ve hatalı: Silahların çoğu Batı Cephesi'nde kullanılmıştır."},
 kalip="grafikli", beceri="kanıt seçme",
 gorsel=cubuk(["Top", "Makineli tüfek", "Tüfek (yüz)", "Mermi sandığı (yüz)"], [70, 100, 120, 80], "Miktar (temsilî)", baslik="Kars'ta ele geçirilen malzeme (temsilî)", ylim=(0, 140)),
 baz="grafik", cizim=dict(tur="sütun grafiği", tarif="Temsilî.", sizdirma="Yok", durum="cizildi", cizen="matplotlib")))

# 15 · S1 · halk anlatısı · kolay
S.append(Q("S1", "kolay", "belge",
 "Maraş'ta kuşaktan kuşağa anlatılan bir olay şöyledir: “1919'un sonbaharında çarşıda bazı Fransız askerleri kadınlara saldırınca Sütçü İmam silahını çekip ateş etti. "
 "Bu kurşun, Maraş halkının işgale karşı başkaldırısının simgesi oldu.”\n\n<b>Bu anlatıya göre Maraş'taki direnişin başlamasında aşağıdakilerden hangisi etkili olmuştur?</b>",
 ["İşgalcilerin halkın onuruna yönelik saldırıları", "TBMM'nin Maraş'a düzenli ordu göndermesi", "Ankara Antlaşması'nın imzalanması", "İngilizlerin şehri yeniden işgal etmesi"], "A",
 "Maraş'taki direniş, işgalcilerin halkın onuruna dokunan davranışlarına tepkiyle başlamıştır.",
 "Anlatı: Fransız askerlerinin kadınlara saldırması → Sütçü İmam'ın kurşunu → başkaldırının simgesi.", "Cevap A.",
 {"B": "Ters bilgi: Güney'de düzenli ordu yoktu.", "C": "Kronoloji: Ankara Antlaşması 1921'dedir.", "D": "Anlatıda yok: Olay Fransız askerleriyle ilgilidir."},
 kalip="metin", beceri="belge yorumlama"))

set_yaz(K, 6, S)
