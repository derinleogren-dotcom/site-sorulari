import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_havuz/inkilap/ITA83_ortak")
from ita83 import *
K = "İTA.8.3.1"; S = []
DOGU = (39.5, 38.8, 46.0, 42.0); GUNEY = (33.8, 35.6, 40.2, 38.4); SK = (42.59, 40.33)

# 1 · K2 · sahne (Kars kalesi) · orta
S.append(Q("K2", "orta", "resim",
 "Yukarıdaki görselde, Millî Mücadele Dönemi'nde alınarak üzerine Türk bayrağı dikilen bir kale ve Türk askerleri canlandırılmıştır.\n\n"
 "<b>Görselde canlandırılan harekâtın kısa süre içinde başarıya ulaşması, aşağıdakilerden hangisine imkân vermiştir?</b>",
 ["TBMM'nin, Doğu'da elde edilen silah ve cephaneyi Batı Cephesi'ne aktarabilmesine",
  "İstanbul Hükûmeti'nin, Kuvayımilliye birliklerini dağıtma kararı almasına",
  "İtilaf devletlerinin, Anadolu'yu aralarında paylaşmak için gizli antlaşmalar yapmasına",
  "Fransızların, Güney'deki işgal ettiği şehirlere yeni birlikler göndermesine"], "A",
 "Kars'ın alınması ve Gümrü Antlaşması ile Doğu Cephesi kapanmış, buradaki birlikler ve ele geçirilen silahlar Batı'da kullanılmıştır.",
 "Görsel: karlı dağlar, kale (Kars), ilerleyen Türk askerleri. Metin: Sevr ile Ermeni devletine bırakılmak istenen kale.",
 "Doğu'nun güvenliği Batı'ya güç aktarımı sağladı. Cevap A.",
 {"B": "Ters ilişki: İstanbul Hükûmeti'nin Kuvayımilliye karşıtı tutumu Doğu harekâtının sonucu değildir.",
  "C": "Kronoloji: Gizli paylaşım antlaşmaları Birinci Dünya Savaşı yıllarında yapılmıştır.",
  "D": "Ters ilişki: Doğu'daki başarı Fransızlara yardım etmemiş, aksine TBMM'yi güçlendirmiştir."},
 kalip="görselli + uzun şıklı", beceri="çıkarım", uzun=True,
 gorsel=sahne("ITA.8.3.1", "kars_kale", yazilar=[((900, 60, 620, 90), "Kars Kalesi · Ekim 1920", 40)]), baz="ITA831_V06"))

# 2 · K4 · hesaplama · orta
S.append(Q("K4", "orta", "şema",
 "Yukarıdaki zaman şeridinde Doğu Cephesi'ndeki bazı gelişmelerin tarihleri verilmiştir.\n\n"
 "<b>Buna göre Türk ordusunun Sarıkamış'a girmesinden Gümrü Antlaşması'nın imzalanmasına kadar yaklaşık kaç ay geçmiştir?</b>",
 ["1", "2", "4", "6"], "B",
 "Doğu harekâtı kısa sürmüş, yaklaşık iki ay içinde barış imzalanmıştır.",
 "Sarıkamış 29 Eylül 1920 → Gümrü Antlaşması 3 Aralık 1920: yaklaşık 2 ay (65 gün).", "Yaklaşık 2 ay. Cevap B.",
 {"A": "Hesap hatası: Sarıkamış'tan Kars'a kadar geçen süre (yaklaşık 1 ay) alınmış.",
  "C": "Hesap hatası: Eylül'den Aralık'a ay adları sayılmış (Eylül, Ekim, Kasım, Aralık = 4) ve süre sanılmış.",
  "D": "Hesap hatası: Harekâtın Haziran 1920'de başladığı düşünülmüş."},
 kalip="görselli", beceri="kronoloji hesabı", sira_sabit=True,
 gorsel=zaman(["29 Eylül 1920\nSarıkamış alındı", "30 Ekim 1920\nKars alındı", "7 Kasım 1920\nGümrü alındı", "3 Aralık 1920\nGümrü Antlaşması"], fs=34),
 baz="ITA831_V15"))

# 3 · K1 · öncüllü (görsel destekli değil) · zor
S.append(Q("K1", "zor", "metin",
 "Güney Cephesi'nde 1920 yılı boyunca Maraş, Antep ve Urfa'da halk, Fransız işgaline karşı silahlı direniş gösterdi. Fransızlar ağır kayıplar verdi. "
 "Bu sırada Fransa, Suriye'de de karışıklıklarla uğraşıyordu. Fransız yetkilileri 1920'de TBMM temsilcileriyle bir ateşkes görüşmesi yaptı; "
 "1921 sonunda ise Ankara Antlaşması imzalanarak bölgeden çekildiler.\n\n"
 "Bu bilgilere göre,\nI. Güney'deki halk direnişi Fransa'yı TBMM ile görüşmeye yöneltmiştir.\n"
 "II. Fransa'nın Ortadoğu'daki başka sorunları, bölgeden çekilme kararını kolaylaştırmıştır.\n"
 "III. Fransa, TBMM'yi Ankara Antlaşması'ndan önce de bir muhatap olarak görmeye başlamıştır.\n\n"
 "<b>çıkarımlarından hangilerine ulaşılabilir?</b>",
 ["Yalnız I", "I ve II", "II ve III", "I, II ve III"], "D",
 "Güney'deki direniş ve Suriye'deki sorunlar Fransa'yı TBMM ile anlaşmaya yöneltmiştir; 1920 ateşkes görüşmesi TBMM'nin muhatap alındığını gösterir.",
 "I: kayıplar + ateşkes görüşmesi. II: 'Suriye'de karışıklıklar'. III: 1920'de TBMM temsilcileriyle görüşme.", "Üçüne de ulaşılır. Cevap D.",
 {"A": "Eksik okuma: Suriye'deki karışıklıklar ve 1920 görüşmesi göz ardı edilmiş.",
  "B": "Eksik okuma: 1920'deki ateşkes görüşmesi, antlaşmadan önce TBMM'nin muhatap alındığını gösterir.",
  "C": "Eksik okuma: Fransız kayıplarıyla görüşme arasındaki bağ kurulmamış."},
 kalip="öncüllü", kok_tipi="öncüllü"))

# 4 · K8 · kavram haritası · kolay
S.append(Q("K8", "kolay", "şema",
 "Bir öğrenci, Millî Mücadele Dönemi'nde imzalanan bir antlaşmanın özelliklerini yukarıdaki kavram haritasında toplamış, ancak antlaşmanın adını merkezdeki kutuya yazmamıştır.\n\n"
 "<b>Kavram haritasının merkezine aşağıdakilerden hangisi yazılmalıdır?</b>",
 ["Gümrü Antlaşması", "Ankara Antlaşması", "Moskova Antlaşması", "Mudanya Ateşkes Antlaşması"], "A",
 "Gümrü Antlaşması (1920), TBMM'nin uluslararası alanda imzaladığı ilk antlaşmadır; Ermenistan ile imzalanmış, Sevr'in doğu hükümlerini geçersiz kılmıştır.",
 "Dallar: TBMM'nin ilk uluslararası antlaşması · Ermenistan ile · Sevr'i geçersiz sayıldı · Doğu Cephesi'ni kapattı.", "Cevap A.",
 {"B": "Karıştırılan antlaşma: Ankara Antlaşması Fransa ile imzalanmış, Güney Cephesi'ni kapatmıştır.",
  "C": "Karıştırılan antlaşma: Moskova Antlaşması Sovyet Rusya ile imzalanmıştır.",
  "D": "Karıştırılan antlaşma: Mudanya Batı Cephesi'nin sonunda imzalanan bir ateşkestir."},
 kalip="görselli", beceri="kavram tanıma",
 gorsel=kavram("?", ["TBMM'nin uluslararası alanda imzaladığı ilk antlaşma", "Ermenistan ile imzalandı", "Sevr'in doğu ile ilgili hükümleri geçersiz sayıldı", "Doğu Cephesi kapandı"]),
 baz="ITA831_V16"))

# 5 · K13 · görüş (diyalog metni) · orta
S.append(Q("K13", "orta", "metin",
 "Müze gezisinde Güney Cephesi bölümünü inceleyen öğrencilerden bazıları şunları söylemiştir:\n\n"
 "Emre: “Bu cephede işgalci kuvvetler arasında Ermeni birlikleri de vardı.”\n"
 "Defne: “Bu cephede direnişin öncüsü yerel halk ve onların kurduğu birliklerdi.”\n"
 "Zeynep: “Bu cephedeki savaşı sona erdiren antlaşmayla TBMM, bir İtilaf devleti tarafından ilk kez tanındı.”\n\n"
 "<b>Buna göre hangi öğrencilerin söyledikleri doğrudur?</b>",
 ["Yalnız Emre", "Emre ve Defne", "Defne ve Zeynep", "Emre, Defne ve Zeynep"], "D",
 "Güney'de Fransızlar Ermeni birlikleriyle hareket etmiş, direnişi halk yürütmüş; Ankara Antlaşması ile Fransa TBMM'yi tanıyan ilk İtilaf devleti olmuştur.",
 "Emre D · Defne D · Zeynep D (Ankara Antlaşması, 1921).", "Üçü de doğrudur. Cevap D.",
 {"A": "Eksik değerlendirme: Halk direnişi Güney Cephesi'nin temel özelliğidir.",
  "B": "Eksik değerlendirme: Zeynep'in sözü de doğrudur; Ankara Antlaşması ile Fransa, TBMM'yi tanıyan ilk İtilaf devleti olmuştur.",
  "C": "Bilgi eksikliği: Fransız-Ermeni iş birliği doğrudur."},
 kalip="bağlam", beceri="görüş değerlendirme", baglam=True))

# 6 · Tip3c · grafik (temsilî) · zor
S.append(Q("Tip3c", "zor", "grafik",
 "Yukarıdaki temsilî grafikte, TBMM ordusunun Batı Cephesi'ndeki asker sayısının 1920 sonundan 1921 baharına kadarki değişimi gösterilmiştir. Bir öğrenci grafiğe bakarak "
 "“Batı Cephesi'ndeki asker sayısındaki artışta Doğu Cephesi'ndeki gelişmelerin de payı vardır.” sonucuna varmıştır.\n\n"
 "<b>Öğrencinin bu sonuca ulaşabilmesi için grafikteki bilgilere ek olarak aşağıdakilerden hangisini bilmesi gerekir?</b>",
 ["Gümrü Antlaşması'ndan sonra Doğu'daki bazı birliklerin Batı'ya gönderildiğini",
  "Batı Cephesi'nde Yunanlılara karşı savaşıldığını",
  "TBMM'nin düzenli ordu kurma kararı aldığını",
  "Güney Cephesi'nde halkın Fransızlara karşı direndiğini"], "A",
 "Bir sonucu kanıtlamak için sonuçtaki iki öğeyi bağlayan bilgi gerekir: Doğu'dan Batı'ya birlik aktarımı.",
 "Grafik yalnız Batı'daki artışı gösterir. Doğu ile bağ kurmak için Doğu'dan Batı'ya kaydırılan birlik bilgisi gerekir.", "Cevap A.",
 {"B": "Doğru ama bağ kurmuyor: Batı'da kime karşı savaşıldığı, artışın Doğu ile ilgisini göstermez.",
  "C": "Doğru ama bağ kurmuyor: Düzenli ordu kararı artışı açıklar ama Doğu Cephesi ile bağ kurmaz.",
  "D": "İlgisiz: Güney'deki halk direnişi Doğu-Batı ilişkisini açıklamaz."},
 kalip="grafikli", beceri="ek bilgi belirleme",
 gorsel=cizgi(["Kasım 1920", "Ocak 1921", "Mart 1921", "Mayıs 1921"], [("Batı Cephesi (bin asker, temsilî)", [15, 22, 30, 38])],
              "Asker sayısı (bin, temsilî)", baslik="Batı Cephesi'nde asker sayısı (temsilî)", ylim=(0, 45)),
 baz="grafik", cizim=dict(tur="çizgi grafik", tarif="Temsilî 15-22-30-38 bin.", sizdirma="Yok", durum="cizildi", cizen="matplotlib")))

# 7 · K6 · eşleştirme (kişi-şehir) · orta
S.append(Q("K6", "orta", "şema",
 "Yukarıdaki şemanın sol sütununda Millî Mücadele'de öne çıkan bazı kişiler, sağ sütununda ise bu kişilerin adıyla anılan yerler ya da mücadele ettikleri şehirler verilmiştir.\n\n"
 "<b>Kişiler ve şehirler doğru eşleştirildiğinde aşağıdakilerden hangisi elde edilir?</b>",
 ["1-a, 2-b, 3-c", "1-b, 2-a, 3-c", "1-c, 2-b, 3-a", "1-b, 2-c, 3-a"], "B",
 "Şahin Bey ve çocuk kahraman Kâmil Antep savunmasında şehit düşmüştür; Sütçü İmam Maraş'ta direnişin simge adıdır. Kâzım Karabekir Doğu Cephesi komutanıdır.",
 "1 Şahin Bey → b Antep · 2 Sütçü İmam → a Maraş · 3 Kâzım Karabekir → c Kars.", "1-b, 2-a, 3-c. Cevap B.",
 {"A": "Karıştırılan kişi: Şahin Bey Maraş'ta değil Antep'te savaşmıştır.",
  "C": "Karıştırılan cephe: Kâzım Karabekir Güney'de değil Doğu'da savaşmıştır.",
  "D": "Karıştırılan kişi: Sütçü İmam Kars'ta değil Maraş'ta direnişe öncülük etmiştir."},
 kalip="görselli", beceri="eşleştirme", sira_sabit=True,
 gorsel=eslestir(["Şahin Bey", "Sütçü İmam", "Kâzım Karabekir"], ["Maraş", "Antep", "Kars"]), baz="ITA831_V14"))

# 8 · K3 · olumsuz kök (antlaşma maddeleri) · orta
S.append(Q("K3", "orta", "metin",
 "Ankara Antlaşması'nın (20 Ekim 1921) bazı maddeleri şunlardır:\n"
 "• Taraflar arasındaki savaş durumu sona erecektir.\n"
 "• Fransa, işgal ettiği güney topraklarımızdan çekilecektir.\n"
 "• Hatay'da Türklerin kültürel haklarını koruyan özel bir yönetim kurulacaktır.\n"
 "• Sınırlarımız dışında kalan Caber Kalesi'ndeki Süleyman Şah Türbesi ve çevresi Türk toprağı sayılacaktır.\n\n"
 "<b>Bu maddelere göre aşağıdakilerden hangisi <u>söylenemez</u>?</b>",
 ["Güney Cephesi'ndeki savaş sona ermiştir.", "Fransa, işgal ettiği güney topraklarından çekilmeyi kabul etmiştir.",
  "Hatay, Türkiye sınırları içinde bırakılmıştır.", "Sınırlarımız dışında kalan bir yer Türk toprağı sayılmıştır."], "C",
 "Ankara Antlaşması ile Hatay sınır dışında kalmış, ancak özel yönetim kurulmuştur.",
 "Madde 3: Hatay'da özel yönetim → Hatay sınırlarımız dışındadır.", "C söylenemez. Cevap C.",
 {"A": "Maddede var: 'Savaş durumu sona erecektir.'", "B": "Maddede var: 'Fransa ... çekilecektir.'",
  "D": "Maddede var: Süleyman Şah Türbesi sınır dışında olduğu hâlde Türk toprağı sayılmıştır."},
 kalip="metin", beceri="belge yorumlama", kok_tipi="olumsuz"))

# 9 · K7 · sıralama (merdiven, yer değiştirme) · zor
S.append(Q("K7", "zor", "şema",
 "Bir öğrenci Güney Cephesi'ndeki gelişmeleri yukarıdaki basamak şemasına, soldaki en alt basamaktan başlayarak eskiden yeniye doğru yazmak istemiştir. "
 "Öğretmeni, iki basamaktaki gelişmelerin yer değiştirmesi gerektiğini söylemiştir.\n\n"
 "<b>Hangi iki basamaktaki gelişmeler yer değiştirirse sıralama doğru olur?</b>",
 ["1 ve 2", "2 ve 3", "3 ve 4", "1 ve 4"], "B",
 "Mondros sonrası İngiliz işgali → 1919 sonunda şehirlerin Fransızlara bırakılması → Fransız-Ermeni baskısı ve halk direnişi → 1921 Ankara Antlaşması.",
 "Şemada 2. basamak 'Fransız baskısı', 3. basamak 'İngilizlerin şehirleri Fransızlara bırakması'. Fransızlar bölgeye gelmeden baskı yapamaz: 2 ile 3 yer değiştirmeli.",
 "2 ve 3. Cevap B.",
 {"A": "Kronoloji: Güney'deki ilk işgalci İngiltere'dir; 1. basamak doğru yerdedir.",
  "C": "Kronoloji: Ankara Antlaşması (1921) en son gelişmedir; 4. basamak doğru yerdedir.",
  "D": "Kronoloji: İlk ve son basamaklar doğru; yanlışlık ortadaki iki basamaktadır."},
 kalip="görselli", beceri="kronoloji", sira_sabit=True,
 gorsel=merdiven_(["1) İngilizler güneydeki şehirleri işgal etti.", "2) Fransızlar Ermeni birlikleriyle halka baskı yaptı.",
                   "3) İngilizler şehirleri Fransızlara bıraktı.", "4) Ankara Antlaşması imzalandı."], fs=30), baz="merdiven"))

# 10 · K9 · D/Y (görsel: tablo) · kolay
S.append(Q("K9", "kolay", "şema",
 "Yukarıdaki tabloda Doğu Cephesi ile ilgili dört bilgi verilmiştir. Elif bu bilgileri doğru (D) ya da yanlış (Y) olarak değerlendirecektir.\n\n"
 "<b>Elif'in bütün bilgileri doğru değerlendirmesi için hangi sırayı yazması gerekir?</b>",
 ["D - D - Y - D", "D - Y - D - D", "Y - D - Y - D", "D - D - D - Y"], "A",
 "Doğu'da Ermenilere karşı Kâzım Karabekir komutasında düzenli ordu savaşmış, Gümrü ile cephe kapanmıştır.",
 "1 Kâzım Karabekir komutan (D) · 2 Sevr'deki Ermeni devleti hükmü (D) · 3 Doğu'da Fransızlarla savaşıldı (Y) · 4 Gümrü ile kapandı (D).", "D-D-Y-D. Cevap A.",
 {"B": "Hatalı değerlendirme: Sevr'in Ermeni devleti öngördüğü bilgisi yanlış sanılmış.",
  "C": "Hatalı değerlendirme: Komutan bilgisi yanlış sanılmış.",
  "D": "Karıştırılan cephe: Fransızlar Güney'de savaşmıştır; Gümrü bilgisi de doğrudur."},
 kalip="görselli", beceri="doğru-yanlış", sira_sabit=True,
 gorsel=tablo(["No", "Bilgi"], [["1", "Doğu Cephesi komutanı Kâzım Karabekir'dir."], ["2", "Sevr, Doğu Anadolu'da bir Ermeni devleti kurulmasını öngörmüştü."],
                                ["3", "Doğu Cephesi'nde Fransızlara karşı savaşılmıştır."], ["4", "Doğu Cephesi, Gümrü Antlaşması ile kapanmıştır."]]),
 baz="ITA831_V10"))

# 11 · S2 · benzer durum (analoji) · zor
S.append(Q("S2", "zor", "metin",
 "Bir futbol takımı aynı anda üç ayrı turnuvada mücadele etmektedir. Teknik direktör, bir turnuvada şampiyonluğu garantiledikten sonra o turnuvadaki "
 "deneyimli oyuncularını, en zorlu rakiplerle karşılaşılan turnuvaya göndermiştir.\n\n"
 "<b>Teknik direktörün bu kararına en çok benzeyen gelişme aşağıdakilerden hangisidir?</b>",
 ["Doğu Cephesi kapandıktan sonra buradaki birliklerin bir kısmının Batı Cephesi'ne kaydırılması",
  "Güney Cephesi'nde düzenli ordu olmadığı için halkın Kuvayımilliye birlikleri kurması",
  "İngilizlerin Güney'deki şehirleri Fransızlara bırakarak bölgeden çekilmesi",
  "TBMM'nin bazı şehirlere direnişleri nedeniyle unvan vermesi"], "A",
 "Analojide bir alanda iş bitince güç, en zorlu alana aktarılır: Doğu kapanınca birlikler Batı'ya kaydırılmıştır.",
 "Üç turnuva ↔ üç cephe; şampiyonluk ↔ Gümrü; en zorlu rakip ↔ Yunan ordusu (Batı).", "Cevap A.",
 {"B": "Benzerlik kurulmuyor: Analojide güç aktarımı var, yeni birlik kurma yok.",
  "C": "Ters taraf: Analoji TBMM'nin kararını anlatıyor, işgalci devletin el değiştirmesini değil.",
  "D": "Benzerlik kurulmuyor: Ödüllendirme ile kaynak aktarımı farklıdır."},
 kalip="bağlam + uzun şıklı", beceri="analoji", baglam=True, uzun=True))

# 12 · H1 · harita (Kafkas) · orta
S.append(Q("H1", "orta", "şema",
 "Yukarıdaki haritada Doğu Anadolu ve Kafkasya'daki bazı yerler numaralandırılmıştır. Doğu Cephesi'ndeki harekât sonunda Ermenistan barış istemiş ve "
 "antlaşma, Türk ordusunun ulaştığı en doğudaki şehirde imzalanmıştır. Ancak bu antlaşmayla Türkiye'ye bırakılan en önemli şehir, harekâtın en büyük kalesinin bulunduğu yerdir.\n\n"
 "<b>Antlaşmanın imzalandığı yer ve Türkiye'ye bırakılan bu şehir haritada hangi numaralarla gösterilmiştir?</b>",
 ["I ve II", "II ve III", "IV ve III", "IV ve II"], "C",
 "Gümrü Antlaşması Gümrü'de imzalanmış; Kars Türkiye'ye bırakılmıştır.",
 "IV Gümrü (ordunun ulaştığı en doğu şehir) · III Kars (büyük kale). I Erzurum, II Sarıkamış.", "IV ve III. Cevap C.",
 {"A": "Konum hatası: Erzurum ve Sarıkamış antlaşmanın imzalandığı yer değildir.",
  "B": "Konum hatası: Sarıkamış ordunun ulaştığı en doğu nokta değildir.",
  "D": "Konum hatası: Bırakılan şehir Kars'tır, Sarıkamış değil."},
 kalip="görselli", beceri="harita okuma", sira_sabit=True,
 gorsel=harita(DOGU, [("I", SEHIR["Erzurum"], "Erzurum"), ("II", SK, "Sarıkamış"), ("III", SEHIR["Kars"], "Kars"), ("IV", SEHIR["Gümrü"], "Gümrü")], yazilar=[("Karadeniz", (40.3, 41.7), 40)]),
 baz="ITA831_V01"))

# 13 · K10 · hata bulma (gazete) · zor
S.append(Q("K10", "zor", "belge",
 "Bir öğrenci, Gümrü Antlaşması'nın imzalandığı günlerde yayımlanmış gibi düşünerek temsilî bir gazete haberi yazmıştır:\n\n"
 "“(I) Doğu'da kahraman ordumuz Ermeni saldırılarına son verdi. (II) Ermenistan ile imzalanan antlaşma, Büyük Millet Meclisi Hükûmeti'nin uluslararası alanda imzaladığı ilk antlaşma oldu. "
 "(III) Antlaşmayla Kars ve çevresi yurdumuza katıldı. (IV) Böylece Sevr Antlaşması bütün hükümleriyle geçersiz hâle geldi.”\n\n"
 "<b>Haberdeki numaralı cümlelerden hangisi tarihsel olarak hatalıdır?</b>",
 ["I", "II", "III", "IV"], "D",
 "Gümrü yalnız Sevr'in doğu ile ilgili hükümlerini geçersiz kılmıştır; Sevr'in tamamen ortadan kalkması Lozan ile olmuştur.",
 "IV: 'bütün hükümleriyle' ifadesi aşırı genelleme.", "Hatalı cümle IV. Cevap D.",
 {"A": "Doğru bilgi: Doğu harekâtı Ermeni saldırılarına karşı yapılmıştır.", "B": "Doğru bilgi: Gümrü TBMM'nin ilk uluslararası antlaşmasıdır.",
  "C": "Doğru bilgi: Kars ve çevresi Türkiye'ye bırakılmıştır."},
 kalip="bağlam", beceri="hata bulma", baglam=True, sira_sabit=True))

# 14 · Tip3k · venn (görsel) · kolay
S.append(Q("Tip3k", "kolay", "şema",
 "Yukarıdaki Venn şemasında Doğu ve Güney cephelerine ait bazı özellikler gösterilmiş, ortak alana bir bilgi yazılması unutulmuştur.\n\n"
 "<b>Şemadaki ortak alana aşağıdakilerden hangisi yazılmalıdır?</b>",
 ["Ermenilerle mücadele edilmiştir.", "Düzenli ordu birlikleri savaşmıştır.", "Fransızlarla savaşılmıştır.", "Mücadele halkın kurduğu birliklerle yürütülmüştür."], "A",
 "Doğu'da Ermenistan'a, Güney'de Fransızlarla birlikte hareket eden Ermeni birliklerine karşı savaşılmıştır.",
 "Sol (Doğu): düzenli ordu, Gümrü. Sağ (Güney): Fransızlar, Kuvayımilliye, Ankara Antlaşması. Ortak: Ermenilerle mücadele.", "Cevap A.",
 {"B": "Yalnız Doğu: Güney'de düzenli ordu yoktu.", "C": "Yalnız Güney: Doğu'da Fransızlarla savaşılmamıştır.",
  "D": "Yalnız Güney: Doğu'da mücadeleyi düzenli ordu yürütmüştür."},
 kalip="görselli", beceri="karşılaştırma",
 gorsel=venn("Doğu Cephesi", "Güney Cephesi", "Düzenli ordu savaştı.\nGümrü Antlaşması ile kapandı.", "?",
             "Fransız işgali vardı.\nHalk Kuvayımilliye ile direndi.\nAnkara Antlaşması ile kapandı."), baz="ITA831_V09"))

# 15 · K5 · çok sütunlu · kolay
S.append(Q("K5", "kolay", "metin",
 "Mondros Ateşkes Antlaşması'ndan sonra güneydeki bazı şehirlerimiz önce bir devlet tarafından işgal edilmiş, 1919 yılının sonunda bu devlet "
 "bölgedeki yerini başka bir devlete bırakmıştır.\n\n<b>Buna göre güneydeki şehirleri ilk işgal eden ve sonra bölgeye yerleşen devletler sırasıyla aşağıdakilerden hangisidir?</b>",
 ["İngiltere · Fransa", "Fransa · İngiltere", "İtalya · Fransa", "İngiltere · İtalya"], "A",
 "Antep, Maraş ve Urfa önce İngilizlerce işgal edilmiş, 1919 sonunda Fransızlara bırakılmıştır.",
 "İlk işgalci İngiltere, sonra Fransa.", "Cevap A.",
 {"B": "Sıra hatası: Fransa sonradan gelmiştir.", "C": "Karıştırılan devlet: İtalya Antalya ve çevresini işgal etmiştir.",
  "D": "Karıştırılan devlet: İtalya Güney Cephesi'nde yer almamıştır."},
 kalip="metin", beceri="bilgi"))

set_yaz(K, 2, S)
