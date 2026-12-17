import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_havuz/inkilap/ITA83_ortak")
from ita83 import *
K = "İTA.8.3.1"; S = []
KAFKAS = (40.4, 39.9, 45.6, 42.1); BATUM, ARDAHAN = (41.64, 41.64), (42.70, 41.11)

# 1 · K2 · resmî belge (temsilî karar) · kolay
S.append(Q("K2", "kolay", "belge",
 "Yukarıda, TBMM Hükûmeti'nin 1920 yazında Doğu Cephesi Komutanlığına gönderdiği varsayılan temsilî bir yazı görülmektedir.\n\n"
 "<b>Yazıya göre Doğu harekâtının yapılmasının temel nedeni aşağıdakilerden hangisidir?</b>",
 ["Ermenilerin Doğu Anadolu'daki Türk halkına yönelik saldırıları", "Fransızların Güney'deki şehirleri işgal etmesi",
  "Yunan ordusunun Batı Anadolu'da ilerlemesi", "İstanbul Hükûmeti'nin Kuvayımilliye'ye karşı çıkması"], "A",
 "Doğu harekâtı, Sevr'e dayanarak toprak talep eden Ermenilerin saldırılarına karşı yapılmıştır.",
 "Yazı: 'Ermeni çetelerinin köylerimize saldırıları artmıştır... halkın can güvenliği için harekete geçilmesi'.", "Cevap A.",
 {"B": "Karıştırılan cephe: Fransız işgali Güney Cephesi'ni ilgilendirir.", "C": "Karıştırılan cephe: Yunan ilerleyişi Batı Cephesi'ni ilgilendirir.",
  "D": "İlgisiz: İç isyanlar Doğu harekâtının nedeni değildir."},
 kalip="görselli", beceri="belge yorumlama",
 gorsel=belge_("resmi", ["DOĞU CEPHESİ KOMUTANLIĞINA", "Sevr'e dayanarak topraklarımızı isteyen Ermeni birliklerinin köylerimize saldırıları artmıştır. "
               "Halkımızın can ve mal güvenliği için gerekli harekâtın yapılması uygun görülmüştür."], fs=36), baz="ITA831_V07"))

# 2 · K1 · öncüllü · zor
S.append(Q("K1", "zor", "metin",
 "Ankara Antlaşması'nın imzalanması İngiltere'de büyük tepkiyle karşılandı. İngiliz yetkilileri Fransa'yı, İtilaf devletlerinin ortak politikasından ayrılmakla suçladı. "
 "Fransa ise antlaşmayla Suriye'deki kuvvetlerini güçlendirme imkânı buldu.\n\n"
 "Bu bilgilere göre,\nI. İtilaf devletleri Türk meselesinde ortak hareket edememeye başlamıştır.\n"
 "II. Fransa, antlaşmayı kendi çıkarlarını gözeterek imzalamıştır.\nIII. İngiltere, Ankara Antlaşması'nı desteklemiştir.\n\n"
 "<b>yargılarından hangilerine ulaşılabilir?</b>",
 ["Yalnız I", "I ve II", "II ve III", "I, II ve III"], "B",
 "Ankara Antlaşması İtilaf birliğini bozmuştur; Fransa kendi çıkarlarına göre hareket etmiştir.",
 "I: 'ortak politikasından ayrılmakla suçladı'. II: 'Suriye'deki kuvvetlerini güçlendirme imkânı'. III: İngiltere tepki göstermiştir.", "Cevap B.",
 {"A": "Eksik adım: Fransa'nın Suriye çıkarı II'yi destekler.", "C": "Ters çıkarım: İngiltere tepki göstermiştir.", "D": "Ters çıkarım: III metinle çelişir."},
 kalip="öncüllü", kok_tipi="öncüllü"))

# 3 · K3 · olumsuz (kartlar) · orta
S.append(Q("K3", "orta", "şema",
 "Yukarıdaki kartlarda Millî Mücadele Dönemi'ne ait dört bilgi verilmiştir.\n\n<b>Bu bilgilerden hangisi Doğu Cephesi ile ilgili <u>değildir</u>?</b>",
 ["I", "II", "III", "IV"], "C",
 "Doğu Cephesi: Sevr'in Ermeni devleti hükmü, Kâzım Karabekir, Gümrü. Fransa ile 20 günlük ateşkes Güney'e aittir.",
 "I Sevr'in Ermeni hükmü (Doğu) · II Kâzım Karabekir'in kolordusu (Doğu) · III Fransa ile ateşkes (Güney) · IV Gümrü (Doğu).", "Cevap C.",
 {"A": "Doğu ile ilgili: Harekâtın nedenidir.", "B": "Doğu ile ilgili: Harekâtı yapan kolordudur.", "D": "Doğu ile ilgili: Cepheyi kapatan antlaşmadır."},
 kalip="görselli", beceri="sınıflama", kok_tipi="olumsuz", sira_sabit=True,
 gorsel=kartlar(["Sevr, Doğu'da bir Ermeni devleti öngördü.", "Erzurum'daki kolordu harekâta katıldı.", "Fransa ile 20 günlük ateşkes yapıldı.", "Gümrü Antlaşması imzalandı."]),
 baz="ITA831_V12"))

# 4 · K4 · hesaplama · orta
S.append(Q("K4", "kolay", "metin",
 "Sakarya Meydan Savaşı 13 Eylül 1921'de Türk ordusunun zaferiyle sona erdi. Fransa, bu zaferden sonra TBMM ile görüşmeleri hızlandırdı ve 20 Ekim 1921'de Ankara Antlaşması imzalandı.\n\n"
 "<b>Buna göre Sakarya Zaferi'nden Ankara Antlaşması'na kadar yaklaşık kaç hafta geçmiştir?</b>",
 ["1", "3", "5", "9"], "C",
 "Sakarya Zaferi'nden yaklaşık 5 hafta sonra Ankara Antlaşması imzalanmıştır; bu yakınlık iki olay arasındaki bağı gösterir.",
 "13 Eylül → 13 Ekim: 30 gün; + 7 gün = 37 gün ≈ 5 hafta.", "Cevap C.",
 {"A": "Hesap hatası: Yalnız 13 Ekim'den 20 Ekim'e kadarki süre alınmış.", "B": "Hesap hatası: Ay farkı (1) hafta sanılmış ya da gün sayısı eksik hesaplanmış.",
  "D": "Hesap hatası: Gün sayısı 4'e bölünmüş."},
 kalip="metin", beceri="hesaplama", sira_sabit=True))

# 5 · K6 · eşleştirme (ilçe adları) · orta
S.append(Q("K6", "orta", "şema",
 "Yukarıdaki şemanın sol sütununda Kahramanmaraş ve Gaziantep'in bazı ilçelerinin adları, sağ sütununda bu adların kaynağı karışık olarak verilmiştir.\n\n"
 "<b>İlçe adları kaynaklarıyla doğru eşleştirildiğinde aşağıdakilerden hangisi elde edilir?</b>",
 ["1-b, 2-c, 3-a", "1-a, 2-b, 3-c", "1-c, 2-a, 3-b", "1-b, 2-a, 3-c"], "A",
 "Onikişubat, Maraş'ın kurtuluş gününü (12 Şubat 1920); Şahinbey, Antep savunmasında şehit düşen Şahin Bey'i; Şehitkamil, şehit edilen çocuk Kâmil'i anar.",
 "1 Onikişubat → b · 2 Şahinbey → c · 3 Şehitkamil → a.", "Cevap A.",
 {"B": "Eşleştirme hatası: Onikişubat bir kişinin değil, kurtuluş gününün adıdır.", "C": "Eşleştirme hatası: Şahinbey ile Şehitkamil'in kaynakları karışmış.",
  "D": "Eşleştirme hatası: Şahinbey ilçesi çocuk kahramanın değil Şahin Bey'in adını taşır."},
 kalip="görselli", beceri="eşleştirme", sira_sabit=True,
 gorsel=eslestir(["Onikişubat", "Şahinbey", "Şehitkamil"], ["Antep savunmasında şehit edilen çocuk kahraman", "Maraş'ın Fransız işgalinden kurtuluş günü",
                                                         "Antep savunmasında şehit düşen kahraman"]), baz="ITA831_V14"))

# 6 · K7 · zaman (iki cephe) · zor
S.append(Q("K7", "orta", "şema",
 "Yukarıdaki zaman şeridinde Doğu ve Güney cephelerine ait gelişmeler sıralanmış, bir durak boş bırakılmıştır.\n\n<b>Kesik çizgili boş durağa aşağıdakilerden hangisi yazılabilir?</b>",
 ["Gümrü Antlaşması imzalandı.", "Fransızlar Maraş'tan çekildi.", "Ankara Antlaşması imzalandı.", "Hatay yurda katıldı."], "A",
 "Urfa (Nisan 1920) → Kars (Ekim 1920) → Gümrü (Aralık 1920) → Antep'in teslimi (Şubat 1921).",
 "Boş durak Ekim 1920 ile Şubat 1921 arasındadır.", "Cevap A.",
 {"B": "Kronoloji: Maraş Şubat 1920'de, şeridin başından önce kurtulmuştur.", "C": "Kronoloji: Ankara Antlaşması Ekim 1921'dedir.",
  "D": "Kronoloji: Hatay 1939'da katılmıştır."},
 kalip="görselli", beceri="kronoloji",
 gorsel=zaman(["Nisan 1920\nUrfa kurtuldu", "Ekim 1920\nKars alındı", "Aralık 1920\n?", "Şubat 1921\nAntep teslim oldu"], isaretli=2), baz="ITA831_V15"))

# 7 · K8 · kavram (Ankara Antlaşması) · kolay
S.append(Q("K8", "kolay", "şema",
 "Yukarıdaki kavram haritasında Ankara Antlaşması'nın özellikleri verilmiş, bir dal boş bırakılmıştır.\n\n<b>Boş dala aşağıdakilerden hangisi yazılmalıdır?</b>",
 ["Fransa, TBMM'yi tanıyan ilk İtilaf devleti oldu.", "Ermenistan, Sevr'i geçersiz saydı.", "Batum Gürcistan'a bırakıldı.", "Doğu sınırı kesinleşti."], "A",
 "Ankara Antlaşması ile Fransa TBMM'yi tanımıştır.", "Dallar: Fransa ile · Güney Cephesi kapandı · Hatay'a özel yönetim · boş.", "Cevap A.",
 {"B": "Karıştırılan antlaşma: Gümrü'ye aittir.", "C": "Karıştırılan antlaşma: Moskova'ya aittir.", "D": "Karıştırılan antlaşma: Kars Antlaşması'na aittir."},
 kalip="görselli", beceri="kavram tanıma",
 gorsel=kavram("Ankara Antlaşması (1921)", ["Fransa ile imzalandı", "Güney Cephesi kapandı", "Hatay'a özel yönetim", "?"]), baz="ITA831_V16"))

# 8 · K9 · D/Y · orta
S.append(Q("K9", "orta", "metin",
 "• Kâzım Karabekir, Mondros'tan sonra kolordusunu dağıtmamıştır.\n• Sarıkamış, Kars'tan sonra alınmıştır.\n• Ankara Antlaşması Sakarya Zaferi'nden sonra imzalanmıştır.\n"
 "• Fransızlar Güney'e yerleşmeden önce bölge İngiliz işgalindeydi.\n\n"
 "<b>Yukarıdaki yargılar sırasıyla doğru (D) ya da yanlış (Y) olarak değerlendirildiğinde aşağıdakilerden hangisi elde edilir?</b>",
 ["D - Y - D - D", "D - D - D - D", "Y - Y - D - D", "D - Y - Y - D"], "A",
 "Sarıkamış Kars'tan önce alınmıştır (Eylül 1920).", "1 D · 2 Y · 3 D · 4 D.", "Cevap A.",
 {"B": "Kronoloji: Sarıkamış Kars'tan önce alınmıştır.", "C": "Bilgi eksikliği: Karabekir kolordusunu dağıtmamıştır.",
  "D": "Kronoloji: Ankara Antlaşması Sakarya'dan sonra imzalanmıştır."},
 kalip="metin", beceri="doğru-yanlış", sira_sabit=True))

# 9 · K10 · tablo · zor
S.append(Q("K10", "zor", "şema",
 "Yukarıdaki tabloda 1920-1921 yıllarında TBMM'nin imzaladığı bazı antlaşmalar verilmiştir. Tablonun bir satırında hata vardır.\n\n<b>Hangi satırda hata yapılmıştır?</b>",
 ["1", "2", "3", "4"], "D",
 "Gümrü 1920, Moskova Mart 1921, Kars Ekim 1921, Ankara Ekim 1921'de imzalanmıştır. Ankara Antlaşması Fransa ile imzalanmıştır, İngiltere ile değil.",
 "4. satır: 'Ankara Antlaşması · İngiltere' hatalı.", "Cevap D.",
 {"A": "Doğru satır: Gümrü Ermenistan ile 1920'de imzalanmıştır.", "B": "Doğru satır: Moskova Sovyet Rusya ile 1921'de imzalanmıştır.",
  "C": "Doğru satır: Kars Kafkas cumhuriyetleriyle 1921'de imzalanmıştır."},
 kalip="görselli", beceri="hata bulma", sira_sabit=True,
 gorsel=tablo(["No", "Antlaşma", "Taraf", "Yıl"], [["1", "Gümrü", "Ermenistan", "1920"], ["2", "Moskova", "Sovyet Rusya", "1921"], ["3", "Kars", "Kafkas cumhuriyetleri", "1921"],
                                               ["4", "Ankara", "İngiltere", "1921"]]), baz="ITA831_V10"))

# 10 · K12 · ağaç · zor
S.append(Q("K12", "zor", "şema",
 "Yukarıdaki tanılayıcı ağaçta öğrenci, en üstteki yargıdan başlayarak her yargıyı doğru (D) ya da yanlış (Y) olarak değerlendirmekte ve ilgili oku izleyerek "
 "numaralı çıkışlardan birine ulaşmaktadır.\n\n<b>Bütün yargıları doğru değerlendiren bir öğrenci kaç numaralı çıkışa ulaşır?</b>",
 ["1", "2", "3", "4"], "A",
 "Doğu ve Güney cephelerinin ikisinde de Ermenilerle mücadele edilmiştir; Güney'de İngiltere'den sonra Fransa gelmiştir; Gümrü 1920'de imzalanmıştır.",
 "Kök 'İki cephede de Ermenilerle mücadele edildi.' D → sol kutu 'Güney'deki şehirleri önce İngilizler işgal etti.' D → a kutusu 'Gümrü 1920'de imzalandı.' D → 1.",
 "1 numaralı çıkış. Cevap A.",
 {"B": "Hatalı değerlendirme: Gümrü'nün 1920'de imzalandığı yargısı yanlış sayılmış.", "C": "Hatalı değerlendirme: İlk işgalcinin İngiltere olduğu yanlış sayılmış.",
  "D": "Hatalı değerlendirme: İngiliz işgali ve b kutusu yanlış değerlendirilmiş."},
 kalip="görselli", beceri="doğru-yanlış", sira_sabit=True,
 gorsel=agac("İki cephede de Ermenilerle mücadele edildi.", ["Güney'deki şehirleri önce İngilizler işgal etti.", "Doğu'da Kuvayımilliye savaştı."],
             ["Gümrü 1920'de imzalandı.", "Urfa 1921'de kurtuldu.", "Antep Gazi unvanı aldı.", "Kars 1922'de alındı."]), baz="ITA831_V13"))

# 11 · K13 · balon (bilmece) · kolay
S.append(Q("K13", "kolay", "şema",
 "Bir sınıf etkinliğinde üç öğrenci, adını söylemeden birer şehri tarif etmiştir. Öğrencilerin tarifleri yukarıdaki balonlarda verilmiştir.\n\n"
 "<b>Hangi öğrenci Şanlıurfa'yı tarif etmiştir?</b>",
 ["Zeynep", "Emre", "Defne", "Hiçbiri"], "C",
 "Urfa'da direnişin önderi Ali Saip Bey'dir; Fransızlar Nisan 1920'de çekilmiş, şehre 1984'te 'Şanlı' unvanı verilmiştir.",
 "Zeynep: 1921 Gazi unvanı, 10 ay kuşatma → Antep · Emre: 12 Şubat, Sütçü İmam → Maraş · Defne: Ali Saip Bey, 1984 → Urfa.", "Cevap C.",
 {"A": "Karıştırılan şehir: Zeynep Antep'i tarif etmiştir.", "B": "Karıştırılan şehir: Emre Maraş'ı tarif etmiştir.", "D": "Hatalı değerlendirme: Defne Urfa'yı tarif etmiştir."},
 kalip="görselli", beceri="çıkarım", sira_sabit=True,
 gorsel=ogrenciler(["zeynep", "emre", "defne"], ["10 ay süren kuşatma, 1921'de verilen unvan.", "12 Şubat'ta kurtuluş, Sütçü İmam'ın kurşunu.", "Ali Saip Bey'in önderliği, 1984'te verilen unvan."]),
 baz="ITA831_V11"))

# 12 · Tip3d · uzun şıklı · orta
S.append(Q("Tip3d", "orta", "metin",
 "Bir öğrenci ödevine şunu yazmıştır: “Sakarya Zaferi'nden sonra Fransa, TBMM ile Ankara Antlaşması'nı imzaladı. <u>Bu antlaşmayla İtilaf devletlerinin hepsi TBMM'yi tanıdı ve "
 "Anadolu'daki bütün işgaller sona erdi.</u>” Öğretmen altı çizili bölümün hatalı olduğunu belirtmiştir.\n\n<b>Altı çizili bölüm aşağıdakilerden hangisiyle değiştirilirse ifade doğru olur?</b>",
 ["Böylece bir İtilaf devleti TBMM'yi ilk kez tanıdı ve İtilaf devletleri arasındaki birlik bozuldu.",
  "Böylece Fransa, Güney'deki işgalini sürdürme kararı aldı ve Hatay'ı Türkiye'ye bıraktı.",
  "Böylece İngiltere de TBMM'yi tanıyarak Musul'u Türkiye'ye geri verdi.",
  "Böylece Batı Cephesi'ndeki savaş da sona erdi ve Yunan ordusu Anadolu'dan çekildi."], "A",
 "Ankara Antlaşması ile yalnız Fransa TBMM'yi tanımış; İtilaf birliği bozulmuş, Batı'da savaş sürmüştür.",
 "Hata: 'İtilaf devletlerinin hepsi' ve 'bütün işgaller sona erdi'. Doğrusu: bir İtilaf devleti ilk kez tanıdı.", "Cevap A.",
 {"B": "Ters bilgi: Fransa çekilmiş, Hatay sınır dışında kalmıştır.", "C": "Ters bilgi: Musul İngiliz denetiminde kalmıştır.",
  "D": "Kronoloji: Batı'da savaş 1922'de Büyük Taarruz ile sona ermiştir."},
 kalip="bağlam + uzun şıklı", beceri="hata düzeltme", baglam=True, uzun=True))

# 13 · Tip3k · daire grafik (temsilî) · orta
S.append(Q("Tip3k", "orta", "grafik",
 "Yukarıdaki temsilî grafikte, Güney Cephesi'nde Kuvayımilliye birliklerine katılanların meslek dağılımı gösterilmiştir.\n\n"
 "<b>Bu grafik aşağıdaki yargılardan hangisine kanıt olarak gösterilebilir?</b>",
 ["Güney'deki direnişe toplumun farklı kesimleri katılmıştır.", "Güney Cephesi Ankara Antlaşması ile kapanmıştır.",
  "Güney'deki direnişi Kâzım Karabekir yönetmiştir.", "Direniş en uzun Antep'te sürmüştür."], "A",
 "Grafik yalnız katılanların meslek dağılımını gösterir.", "Çiftçi, esnaf, öğretmen-öğrenci, din görevlisi ve diğer meslekler.", "Cevap A.",
 {"B": "Doğru ama grafikte yok.", "C": "Yanlış ve grafikte yok: Kâzım Karabekir Doğu Cephesi komutanıdır.", "D": "Doğru ama grafikte yok: Süre bilgisi verilmemiştir."},
 kalip="grafikli", beceri="kanıt seçme",
 gorsel=daire(["Çiftçi", "Esnaf", "Öğretmen ve öğrenci", "Din görevlisi", "Diğer"], [50, 20, 12, 8, 10], baslik="Kuvayımilliye'ye katılanların meslekleri (temsilî)"),
 baz="grafik", cizim=dict(tur="daire grafik", tarif="50-20-12-8-10 temsilî.", sizdirma="Yok", durum="cizildi", cizen="matplotlib")))

# 14 · S2 · analoji · zor
S.append(Q("S2", "zor", "metin",
 "Yeni kurulan bir öğrenci kulübü, okul yönetimi tarafından henüz resmî olarak tanınmamıştır. Kulüp, komşu okuldaki bir kulüple ortak etkinlik için yazılı bir anlaşma imzalayınca "
 "okul yönetimi de kulübü ciddiye almaya ve onunla görüşmeye başlamıştır.\n\n<b>Bu durum, Millî Mücadele Dönemi'ndeki hangi gelişmenin TBMM'ye sağladığı katkıya benzer?</b>",
 ["Gümrü Antlaşması'nın, TBMM'nin uluslararası alanda bir devletle imzaladığı ilk antlaşma olması",
  "Güney'de halkın düzenli ordu olmadan Kuvayımilliye birlikleri kurması",
  "İngiltere'nin güneydeki şehirleri Fransa'ya bırakarak çekilmesi",
  "Antep'e TBMM tarafından 'Gazi' unvanının verilmesi"], "A",
 "Gümrü, TBMM'nin uluslararası alanda antlaşma imzalayan bir hükûmet olarak görülmesinin ilk adımıdır.",
 "Tanınmamış kulüp ↔ TBMM; başka kulüple yazılı anlaşma ↔ Gümrü; yönetimin ciddiye alması ↔ uluslararası alanda muhatap alınma.", "Cevap A.",
 {"B": "Benzerlik yok: Örgütlenme bir anlaşma değildir.", "C": "Benzerlik yok: TBMM'nin rolü yoktur.", "D": "Benzerlik yok: Ödüllendirme iç bir karardır."},
 kalip="bağlam + uzun şıklı", beceri="analoji", baglam=True, uzun=True))

# 15 · H1 · harita (Kafkas) · zor
S.append(Q("H1", "zor", "şema",
 "Yukarıdaki haritada Kafkasya sınırındaki bazı yerler numaralandırılmıştır.\n\n<b>Ekim 1921'de imzalanan Kars Antlaşması'ndan sonra bu yerlerden hangileri Türkiye sınırları içinde kalmıştır?</b>",
 ["II ve III", "I ve II", "III ve IV", "I, II ve III"], "A",
 "Kars Antlaşması ile Kars ve Ardahan Türkiye'de kalmış; Batum Gürcistan'a, Gümrü Ermenistan'a bırakılmıştır.",
 "I Batum · II Ardahan · III Kars · IV Gümrü.", "II ve III. Cevap A.",
 {"B": "Karıştırılan yer: Batum Gürcistan'a bırakılmıştır.", "C": "Karıştırılan yer: Gümrü Ermenistan'da kalmıştır.",
  "D": "Karıştırılan yer: Batum Türkiye sınırları dışındadır."},
 kalip="görselli", beceri="harita okuma", sira_sabit=True,
 gorsel=harita(KAFKAS, [("I", BATUM, "Batum"), ("II", ARDAHAN, "Ardahan"), ("III", SEHIR["Kars"], "Kars"), ("IV", SEHIR["Gümrü"], "Gümrü")], yazilar=[("Karadeniz", (40.9, 41.85), 38)]), baz="harita:kafkas"))

set_yaz(K, 9, S)
