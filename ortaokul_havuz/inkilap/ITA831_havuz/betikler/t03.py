import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_havuz/inkilap/ITA83_ortak")
from ita83 import *
K = "İTA.8.3.1"; S = []
DOGU = (39.5, 38.8, 46.0, 42.0); GUNEY = (33.8, 35.6, 40.2, 38.4); SK = (42.59, 40.33)

# 1 · K2 · sahne (şehir savunması) · kolay
S.append(Q("K2", "kolay", "resim",
 "Yukarıdaki görselde, Millî Mücadele yıllarında Güney Cephesi'ndeki bir şehrimizin surları önünde bir araya gelen savunucular canlandırılmıştır.\n\n<b>Görselde canlandırılan durum, Güney Cephesi'nin hangi özelliğini yansıtmaktadır?</b>",
 ["Mücadelenin halkın kendi kurduğu Kuvayımilliye birlikleriyle yürütülmesini", "Cephenin bir barış antlaşmasıyla kapanmasını",
  "Savaşın Ermenistan ordusuna karşı yapılmasını", "Cephenin Kâzım Karabekir tarafından yönetilmesini"], "A",
 "Güney Cephesi'nde düzenli ordu olmadığı için direnişi farklı meslekten insanlardan oluşan halk birlikleri yürütmüştür.",
 "Görsel: çiftçi, esnaf, kadın, gönüllü bir arada. Metin: düzenli ordu yok.", "Cevap A.",
 {"B": "Görselde yok: Antlaşma bilgisi görselden çıkarılamaz.", "C": "Karıştırılan cephe: Ermenistan ordusuna karşı Doğu'da savaşılmıştır.",
  "D": "Karıştırılan cephe: Kâzım Karabekir Doğu Cephesi komutanıdır."},
 kalip="görselli", beceri="görsel yorumlama", gorsel=sahne("ITA.8.3.1", "sehir_savunma"), baz="ITA831_V03"))

# 2 · K4 · hesaplama (unvan yılları) · zor
S.append(Q("K4", "zor", "şema",
 "Yukarıdaki tabloda Güney Cephesi'ndeki direnişleri nedeniyle unvan alan üç şehrimiz ve bu unvanların verildiği yıllar gösterilmiştir.\n\n"
 "<b>Tabloya göre ilk unvanın verilmesinden son unvanın verilmesine kadar kaç yıl geçmiştir?</b>",
 ["11", "52", "59", "63"], "D",
 "Gaziantep 1921'de, Kahramanmaraş 1973'te, Şanlıurfa 1984'te unvan almıştır.",
 "İlk: 1921 (Gazi) · son: 1984 (Şanlı). 1984 − 1921 = 63.", "63 yıl. Cevap D.",
 {"A": "Hesap hatası: Son iki unvan arasındaki fark (1984 − 1973) alınmış.",
  "B": "Hesap hatası: İlk iki unvan arasındaki fark (1973 − 1921) alınmış.",
  "C": "Tablo dışı bilgi: Maraş'a 1925'te verilen İstiklal Madalyası ilk unvan sanılmış (1984 − 1925 = 59); madalya bir unvan değildir."},
 kalip="görselli", beceri="hesaplama", sira_sabit=True,
 gorsel=tablo(["Şehir", "Unvan", "Unvanın verildiği yıl"], [["Antep", "Gazi", "1921"], ["Maraş", "Kahraman", "1973"], ["Urfa", "Şanlı", "1984"]]),
 baz="ITA831_V10"))

# 3 · K1 · öncüllü · orta
S.append(Q("K1", "orta", "metin",
 "Doğu Cephesi'nin kapanmasıyla TBMM'nin Kafkasya üzerinden Sovyet Rusya ile doğrudan kara bağlantısı kuruldu. Sovyet Rusya'nın gönderdiği silah, cephane ve "
 "altın yardımı bu yolla Anadolu'ya ulaştı. Mart 1921'de Sovyet Rusya ile Moskova Antlaşması imzalandı.\n\n"
 "Bu bilgilere göre,\nI. Doğu'daki başarı, TBMM'nin dış dünyadan destek almasını kolaylaştırmıştır.\n"
 "II. Doğu Cephesi'ndeki gelişmeler TBMM'nin dış politikasını da etkilemiştir.\n"
 "III. Sovyet Rusya, İtilaf devletlerinin yanında yer almıştır.\n\n<b>yargılarından hangilerine ulaşılabilir?</b>",
 ["Yalnız I", "I ve II", "II ve III", "I, II ve III"], "B",
 "Doğu'nun güvenliği Sovyet yardımlarının Anadolu'ya ulaşmasını ve Moskova Antlaşması'nı mümkün kılmıştır.",
 "I: yardımların bu yolla ulaşması. II: Moskova Antlaşması. III: Sovyet Rusya'nın TBMM'ye yardım etmesi İtilaf yanlısı olmadığını gösterir.", "I ve II. Cevap B.",
 {"A": "Eksik adım: Moskova Antlaşması dış politikaya etkiyi gösterir.", "C": "Ters çıkarım: TBMM'ye yardım eden Sovyet Rusya İtilaf'ın yanında değildir.",
  "D": "Ters çıkarım: III metinle çelişir."},
 kalip="öncüllü", kok_tipi="öncüllü"))

# 4 · K6 · eşleştirme (madalya + unvan) · orta
S.append(Q("K6", "orta", "resim",
 "Yukarıdaki madalyaların altına, unvan alan şehirlerimizin direnişine ait birer bilgi yazılmıştır.\n\n"
 "<b>Madalyalar soldan sağa doğru hangi şehirlere aittir?</b>",
 ["Antep - Maraş - Urfa", "Maraş - Antep - Urfa", "Urfa - Maraş - Antep", "Maraş - Urfa - Antep"], "B",
 "Maraş'ta Sütçü İmam ve kale bayrağının indirilmesine tepki; Antep'te Şahin Bey ve uzun kuşatma; Urfa'da Fransızların 1920 baharında şehirden çekilmek zorunda kalması.",
 "1. madalya: bayrak ve Sütçü İmam → Maraş · 2.: Şahin Bey, 10 ay kuşatma → Antep · 3.: Nisan 1920'de Fransızlar çekildi, 1984 unvanı → Urfa.", "Cevap B.",
 {"A": "Karıştırılan şehir: Sütçü İmam ve bayrak olayı Maraş'a aittir.", "C": "Karıştırılan şehir: Şahin Bey Antep'te savaşmıştır.",
  "D": "Karıştırılan şehir: Uzun kuşatma Antep'e, Fransızların erken çekilmesi Urfa'ya aittir."},
 kalip="görselli", beceri="eşleştirme",
 gorsel=madalya_(["Bayrak olayı ve Sütçü İmam", "Şahin Bey ve 10 aylık kuşatma", "1920 baharında Fransızların çekilmesi · 1984"], fs=36), baz="ITA831_V04"))

# 5 · K12 · ağaç · zor
S.append(Q("K12", "zor", "şema",
 "Yukarıdaki tanılayıcı ağaçta öğrenci, en üstteki yargıdan başlayarak her yargıyı doğru (D) ya da yanlış (Y) olarak değerlendirmekte ve ilgili oku izleyerek "
 "numaralı çıkışlardan birine ulaşmaktadır.\n\n<b>Bütün yargıları doğru değerlendiren bir öğrenci kaç numaralı çıkışa ulaşır?</b>",
 ["4", "5", "6", "7"], "C",
 "Güney'de ilk işgalci İngiltere'dir; Ankara Antlaşması'nı Fransa imzalamış, Hatay sınır dışında kalmıştır.",
 "Kök 'Güney'deki şehirleri ilk işgal eden Fransa'dır.' Y → sağ kutu 'Ankara Antlaşması Fransa ile imzalandı.' D → c kutusu 'Hatay sınırlarımız içinde kaldı.' Y → 6.",
 "6 numaralı çıkış. Cevap C.",
 {"A": "Hatalı değerlendirme: İlk işgalcinin Fransa olduğu yargısı doğru sayılmış.", "B": "Hatalı değerlendirme: Hatay'ın sınırlarımız içinde kaldığı yargısı doğru sayılmış.",
  "D": "Hatalı değerlendirme: Ankara Antlaşması'nın Fransa ile imzalandığı yargısı yanlış sayılmış."},
 kalip="görselli", beceri="doğru-yanlış", sira_sabit=True,
 gorsel=agac("Güney'deki şehirleri ilk işgal eden Fransa'dır.", ["Maraş'ta direniş Ermeni ordusuna karşıydı.", "Ankara Antlaşması Fransa ile imzalandı."],
             ["Sütçü İmam Antep'te savaştı.", "Şahin Bey Maraş'ta şehit oldu.", "Hatay sınırlarımız içinde kaldı.", "Doğu'da Fransızlarla savaşıldı."]),
 baz="ITA831_V13"))

# 6 · Tip3k · grafik (daire, temsilî) · orta
S.append(Q("Tip3k", "orta", "grafik",
 "Bir sınıfta öğrenciler, Antep savunmasıyla ilgili sözlü tarih çalışması yapmış; savunmaya katılan ailelerin torunlarıyla görüşmüştür. Görüşülen kişilerin anlattığı "
 "aile hikâyelerinde en çok sözü edilen konuların oranı yukarıdaki daire grafiğinde gösterilmiştir.\n\n"
 "<b>Bu grafik, aşağıdaki araştırma sorularından hangisine cevap aramak için en uygun kanıttır?</b>",
 ["Antep savunması, aileler tarafından en çok hangi yönleriyle hatırlanmaktadır?", "Antep savunması kaç ay sürmüştür?",
  "Antep'e 'Gazi' unvanı hangi yıl verilmiştir?", "Fransızlar Antep'ten hangi antlaşmayla çekilmiştir?"], "A",
 "Sözlü tarih verisi, olayların toplumsal belleğe nasıl yansıdığını gösterir; tarih ve süre bilgisini kanıtlamaz.",
 "Grafik: aile hikâyelerinde konu oranları (açlık-kıtlık, Şahin Bey, kadınların desteği, çocuk kahramanlar).", "Cevap A.",
 {"B": "Grafikte yok: Süre bilgisi verilmemiştir.", "C": "Grafikte yok: Unvan yılı grafikle kanıtlanamaz.",
  "D": "Grafikte yok: Antlaşma bilgisi grafikte bulunmaz."},
 kalip="grafikli", beceri="kanıt-soru uyumu",
 gorsel=daire(["Açlık ve kıtlık", "Şahin Bey", "Kadınların desteği", "Çocuk kahramanlar"], [35, 30, 20, 15], baslik="Aile hikâyelerinde konular (temsilî)"),
 baz="grafik", cizim=dict(tur="daire grafik", tarif="35-30-20-15 temsilî.", sizdirma="Yok", durum="cizildi", cizen="matplotlib")))

# 7 · K9 · D/Y (öğrenci kartı) · orta
S.append(Q("K9", "orta", "metin",
 "Kerem, Doğu Cephesi ile ilgili şu bilgileri doğru (D) ya da yanlış (Y) olarak işaretlemiştir:\n\n"
 "• Ermeniler, Sevr Antlaşması'na dayanarak Doğu Anadolu'da toprak talep etmiştir. → D\n"
 "• Türk ordusu Kars'ı Gümrü Antlaşması'ndan sonra almıştır. → D\n"
 "• Doğu Cephesi'nin kapanması TBMM'nin Batı'ya daha fazla güç ayırmasını sağlamıştır. → D\n"
 "• Gümrü Antlaşması'nı TBMM adına Ermenistan ile İstanbul Hükûmeti imzalamıştır. → Y\n\n"
 "<b>Kerem'in yaptığı işaretlemelerden kaç tanesi doğrudur?</b>",
 ["1", "2", "3", "4"], "C",
 "Kars Ekim 1920'de alınmış, ardından Aralık 1920'de Gümrü Antlaşması imzalanmıştır; antlaşmayı TBMM Hükûmeti imzalamıştır.",
 "1. D (doğru işaret) · 2. Aslında Y, Kerem D demiş (hatalı) · 3. D (doğru işaret) · 4. Aslında Y, Kerem Y demiş (doğru işaret).", "3 işaret doğru. Cevap C.",
 {"A": "Hatalı sayım: Kerem'in yanlış dediği dördüncü madde de doğru işaretlenmiştir.",
  "B": "Hatalı sayım: Dördüncü maddedeki Y işaretinin doğru olduğu gözden kaçmış.",
  "D": "Kronoloji hatası: Kars, antlaşmadan önce alınmıştır; ikinci işaret hatalıdır."},
 kalip="metin", beceri="doğru-yanlış", sira_sabit=True))

# 8 · K3 · olumsuz kök (gazete) · zor
S.append(Q("K3", "zor", "belge",
 "Aşağıda, Fransızların Urfa'dan çekildiği günlerde yayımlanmış gibi yazılmış temsilî bir gazete haberi verilmiştir:\n\n"
 "“Urfa'da iki aydır süren direniş zaferle sonuçlandı. Ali Saip Bey'in önderliğinde bir araya gelen halk, şehri kuşatan Fransız garnizonunu çekilmeye mecbur etti. "
 "Şehirde düzenli bir ordu birliği bulunmamasına rağmen köylerden gelen gönüllüler mücadeleye katıldı.”\n\n"
 "<b>Bu habere dayanarak aşağıdakilerden hangisine ulaşılamaz?</b>",
 ["Urfa'daki direniş yerel bir önderin çevresinde örgütlenmiştir.", "Mücadeleye şehrin çevresindeki köylerden de katılım olmuştur.",
  "Urfa'da Fransızlar şehri terk etmek zorunda kalmıştır.", "Urfa'nın kurtuluşu Güney Cephesi'ni tamamen kapatmıştır."], "D",
 "Güney Cephesi ancak 1921'deki Ankara Antlaşması ile kapanmıştır; tek bir şehrin kurtuluşu cepheyi kapatmaz.",
 "Haberde: önder (Ali Saip Bey), köylerden gönüllüler, Fransızların çekilmesi. Cephenin kapandığına dair bilgi yok.", "Cevap D.",
 {"A": "Haberde var: Ali Saip Bey'in önderliği.", "B": "Haberde var: 'köylerden gelen gönüllüler'.", "C": "Haberde var: Fransız garnizonu çekilmeye mecbur edilmiştir."},
 kalip="bağlam", beceri="metin yorumlama", kok_tipi="olumsuz", baglam=True))

# 9 · K8 · boşluk (dallanma şeması) · kolay
S.append(Q("K8", "kolay", "şema",
 "Yukarıdaki şemada bir antlaşmanın sonuçları gösterilmiş, ancak antlaşmanın adı yazılmamıştır.\n\n<b>Şemanın sol tarafındaki “?” ile gösterilen yere aşağıdakilerden hangisi yazılmalıdır?</b>",
 ["Ankara Antlaşması", "Gümrü Antlaşması", "Kars Antlaşması", "Moskova Antlaşması"], "A",
 "Ankara Antlaşması (1921) ile Güney Cephesi kapanmış, Fransa TBMM'yi tanımış, Hatay'da özel yönetim kurulmuştur.",
 "Sonuçlar: Güney Cephesi kapandı · Fransa TBMM'yi tanıdı · İtilaf birliği bozuldu · Hatay'a özel yönetim.", "Cevap A.",
 {"B": "Karıştırılan antlaşma: Gümrü Doğu Cephesi'ni kapatmıştır.", "C": "Karıştırılan antlaşma: Kars Antlaşması doğu sınırını kesinleştirmiştir.",
  "D": "Karıştırılan antlaşma: Moskova Antlaşması Sovyet Rusya ile imzalanmıştır."},
 kalip="görselli", beceri="kavram tanıma",
 gorsel=dallan("?", ["Güney Cephesi kapandı.", "Fransa, TBMM Hükûmeti'ni tanıdı.", "İtilaf devletleri arasındaki birlik bozuldu.", "Hatay'da özel bir yönetim kurulması kabul edildi."]),
 baz="ITA831_V08"))

# 10 · K13 · görüş (öğrenciler) · zor
S.append(Q("K13", "zor", "şema",
 "Öğretmen, “Doğu Cephesi'nin TBMM için önemi nedir?” sorusunu sormuştur. Elif, Emre ve Defne'nin verdiği cevaplar yukarıdaki balonlarda yer almaktadır.\n\n"
 "<b>Buna göre hangi öğrencilerin cevabı Doğu Cephesi'nin sonuçlarıyla uyumludur?</b>",
 ["Yalnız Elif", "Elif ve Emre", "Emre ve Defne", "Elif ve Defne"], "D",
 "Doğu Cephesi TBMM'nin ilk askerî başarısıdır; Sovyet yardımının gelmesini kolaylaştırmıştır. Fransa'nın tanıması ise Ankara Antlaşması'nın sonucudur.",
 "Elif: ilk askerî başarı (uyumlu) · Emre: Fransa'nın tanıması (Güney) · Defne: Sovyet yardımlarının kara yoluyla gelmesi (uyumlu).", "Elif ve Defne. Cevap D.",
 {"A": "Eksik değerlendirme: Defne'nin Sovyet yardımı ile ilgili cevabı da doğrudur.", "B": "Karıştırılan cephe: Emre'nin söylediği Güney Cephesi'nin sonucudur.",
  "C": "Karıştırılan cephe: Emre'nin cevabı Ankara Antlaşması'na aittir; Elif'in cevabı göz ardı edilmiştir."},
 kalip="görselli", beceri="görüş değerlendirme",
 gorsel=ogrenciler(["elif", "emre", "defne"], ["TBMM'nin düzenli ordusuyla kazandığı ilk askerî başarıdır.", "Bir İtilaf devleti TBMM'yi ilk kez bu cephenin sonunda tanıdı.",
                                             "Sovyet Rusya'nın yardımları Kafkasya üzerinden Anadolu'ya ulaşabildi."], fs=36), baz="ITA831_V11"))

# 11 · Tip3d · uzun şıklı bağlam · orta
S.append(Q("Tip3d", "orta", "metin",
 "Ece'nin günlüğünden: “Bugün Gaziantep'te Şehitkamil ilçesindeki teyzemlere gittik. Babam bana ilçenin adının, <u>Doğu Cephesi'nde Ermenilere karşı savaşan bir komutandan</u> "
 "geldiğini anlattı.” Öğretmeni günlüğü okuyunca altı çizili bölümün hatalı olduğunu belirtmiştir.\n\n"
 "<b>Altı çizili bölüm aşağıdakilerden hangisiyle değiştirilirse bilgi doğru olur?</b>",
 ["Antep savunması sırasında Fransız askerlerince şehit edilen çocuk yaştaki Kâmil'den",
  "Maraş'ta Fransız askerine ilk kurşunu atarak direnişi başlatan halk kahramanından",
  "Urfa'da Fransız garnizonunu şehirden çıkaran direnişin önderinden",
  "Sakarya Savaşı'ndan sonra Fransızlarla yapılan antlaşmayı imzalayan devlet adamından"], "A",
 "Gaziantep'in Şehitkamil ilçesi, Antep savunmasında şehit düşen çocuk kahraman Kâmil'in adını taşır.",
 "İlçe adı 'Şehit + Kâmil'. Antep'te çocuk yaşta şehit edilen Kâmil.", "Cevap A.",
 {"B": "Karıştırılan şehir: Bu bilgi Maraş'taki Sütçü İmam'a aittir.", "C": "Karıştırılan şehir: Bu bilgi Urfa'daki direnişe aittir.",
  "D": "İlgisiz: İlçenin adı bir antlaşmayı imzalayan kişiden gelmez."},
 kalip="bağlam + uzun şıklı", beceri="hata düzeltme", baglam=True, uzun=True))

# 12 · H1 · harita (güney, Hatay) · zor
S.append(Q("H1", "zor", "şema",
 "Yukarıdaki haritada güney bölgemizdeki bazı yerler numaralandırılmıştır. 1921'de imzalanan bir antlaşma ile bu yerlerden biri sınırlarımız dışında kalmış, "
 "ancak burada yaşayan Türklere özel haklar tanınmıştır. Bu yer, Atatürk'ün çabalarıyla 1939'da yeniden yurdumuza katılmıştır.\n\n"
 "<b>Sözü edilen yer haritada hangi numarayla gösterilmiştir ve sınır dışında kalmasına yol açan antlaşma hangisidir?</b>",
 ["IV · Ankara Antlaşması", "IV · Gümrü Antlaşması", "II · Ankara Antlaşması", "III · Mudanya Ateşkes Antlaşması"], "A",
 "Hatay, Ankara Antlaşması (1921) ile sınır dışında kalmış, özel yönetimle Türklerin hakları korunmuş, 1939'da yurda katılmıştır.",
 "I Adana · II Maraş · III Antep · IV Hatay. Antlaşma: Ankara.", "IV · Ankara Antlaşması. Cevap A.",
 {"B": "Karıştırılan antlaşma: Gümrü Doğu Cephesi'ne aittir.", "C": "Konum hatası: II Maraş'tır; Maraş sınırlarımız içinde kalmıştır.",
  "D": "Konum ve antlaşma hatası: III Antep'tir; Mudanya Batı Cephesi'ni sona erdiren ateşkestir."},
 kalip="görselli", beceri="harita okuma",
 gorsel=harita(GUNEY, [("I", SEHIR["Adana"], "Adana"), ("II", SEHIR["Maraş"], "Maraş"), ("III", SEHIR["Antep"], "Antep"), ("IV", SEHIR["Hatay"], "Hatay")], yazilar=[("Akdeniz", (34.6, 36.0), 40)]),
 baz="ITA831_V02"))

# 13 · S1 · telgraf belgesi · orta
S.append(Q("S1", "orta", "belge",
 "Yukarıda, Kars'ın alınmasından sonra Doğu Cephesi Komutanlığından Ankara'ya gönderilmiş gibi düzenlenen temsilî bir telgraf metni görülmektedir.\n\n"
 "<b>Telgraftaki bilgilere göre Doğu Cephesi Komutanlığının Ankara'dan istediği karar aşağıdakilerden hangisidir?</b>",
 ["Ermenistan'ın barış teklifine karşılık verilmesi ve barış görüşmelerine yetki verilmesi", "Doğu'daki birliklerin hemen Güney Cephesi'ne gönderilmesi",
  "Kars Kalesi'nin yıkılarak birliklerin Erzurum'a geri çekilmesi", "Fransızlarla ateşkes görüşmelerine başlanması"], "A",
 "Kars ve Gümrü'nün alınmasından sonra Ermenistan barış istemiş; barış görüşmeleri Gümrü Antlaşması ile sonuçlanmıştır.",
 "Telgraf satırları: Kars alındı · Gümrü'ye ilerleniyor · Ermeni hükûmeti ateşkes ve barış istedi · görüşme yetkisi bekleniyor.", "Cevap A.",
 {"B": "Telgrafta yok: Güney'e birlik gönderilmesinden söz edilmiyor.", "C": "Ters bilgi: Telgraf ilerlemenin sürdüğünü söylüyor.",
  "D": "Karıştırılan cephe: Fransızlar Güney Cephesi'nde bulunur."},
 kalip="görselli", beceri="belge yorumlama",
 gorsel=belge_("telgraf", ["ANKARA · BÜYÜK MİLLET MECLİSİ'NE", "Kars Kalesi ordumuz tarafından alınmıştır.", "Birliklerimiz Gümrü yönünde ilerlemektedir.",
                           "Ermeni hükûmeti ateşkes ve barış istemiştir.", "Barış görüşmelerine başlamak için", "yetki verilmesini arz ederim.", "DOĞU CEPHESİ KOMUTANLIĞI"], fs=34),
 baz="telgraf"))

# 14 · S2 · karşılaştırma (iki panel) · kolay
S.append(Q("S2", "kolay", "şema",
 "Yukarıdaki iki panelde Millî Mücadele'nin iki cephesine ait birer bilgi kartı verilmiştir.\n\n<b>Panellerdeki bilgilere göre iki cephe arasındaki temel fark aşağıdakilerden hangisidir?</b>",
 ["Mücadeleyi yürüten gücün düzenli ordu ya da halk birlikleri olması", "Cephelerin Millî Mücadele Dönemi'nde açılmış olması",
  "Her iki cephede de işgalcilere karşı savaşılması", "Cephelerin birer antlaşmayla kapanması"], "A",
 "Doğu'da düzenli ordu, Güney'de halkın Kuvayımilliye birlikleri savaşmıştır.",
 "Panel 1: Doğu · düzenli ordu (Kâzım Karabekir). Panel 2: Güney · Kuvayımilliye, halk.", "Cevap A.",
 {"B": "Ortak özellik: İki cephe de Millî Mücadele'de açılmıştır; fark değildir.", "C": "Ortak özellik: Her iki cephede de işgalcilerle savaşılmıştır.",
  "D": "Ortak özellik: Doğu Gümrü ile, Güney Ankara Antlaşması ile kapanmıştır."},
 kalip="görselli", beceri="karşılaştırma",
 gorsel=panel2("Doğu Cephesi", "Güney Cephesi", "Kâzım Karabekir komutasındaki düzenli ordu birlikleri savaştı. Cephe Gümrü Antlaşması ile kapandı.",
               "Düzenli ordu yoktu. Halk Kuvayımilliye birlikleriyle direndi. Cephe Ankara Antlaşması ile kapandı.", ok=False), baz="panel2"))

# 15 · K7 · sıralama (metin) · kolay
S.append(Q("K7", "kolay", "metin",
 "I. Ermenistan ile Gümrü Antlaşması'nın imzalanması\nII. Sevr Antlaşması'nın imzalanması\nIII. Türk ordusunun Kars'ı alması\n\n"
 "<b>Yukarıdaki gelişmelerin eskiden yeniye doğru sıralanışı aşağıdakilerden hangisidir?</b>",
 ["II - III - I", "III - II - I", "II - I - III", "I - III - II"], "A",
 "Sevr (Ağustos 1920) → Kars'ın alınması (Ekim 1920) → Gümrü Antlaşması (Aralık 1920).",
 "II → III → I.", "Cevap A.",
 {"B": "Kronoloji: Sevr Antlaşması Doğu harekâtından önce imzalanmıştır.", "C": "Kronoloji: Kars, antlaşmadan önce alınmıştır.",
  "D": "Kronoloji: Sıralama tersten yapılmıştır."},
 kalip="metin", beceri="kronoloji", sira_sabit=True))

set_yaz(K, 3, S)
