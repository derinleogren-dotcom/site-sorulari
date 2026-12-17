import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_havuz/inkilap/ITA83_ortak")
from ita83 import *
K = "İTA.8.3.1"; S = []
DOGU = (39.5, 38.8, 46.0, 42.0); GUNEY = (33.8, 35.6, 40.2, 38.4); SK = (42.59, 40.33)

# 1 · Tip3c · tablo (kurtuluş tarihleri) · zor
S.append(Q("Tip3c", "zor", "şema",
 "Yukarıdaki tabloda Güney Cephesi'ndeki dört şehrin düşman işgalinden kurtuluş tarihleri verilmiştir. Bir öğrenci tabloyu inceleyerek "
 "“Bu şehirlerden bazıları silahlı halk direnişiyle, bazıları ise diplomasi yoluyla kurtulmuştur.” sonucuna varmıştır.\n\n"
 "<b>Öğrencinin bu sonuca ulaşabilmesi için tablodaki bilgilere ek olarak aşağıdakilerden hangisini bilmesi gerekir?</b>",
 ["Fransa ile Ankara Antlaşması'nın Ekim 1921'de imzalandığını", "Maraş'a 'Kahraman' unvanının verildiğini",
  "Güney Cephesi'nde düzenli ordu birlikleri bulunmadığını", "Fransızların bölgeye İngilizlerden sonra geldiğini"], "A",
 "Antep ve Adana, Ankara Antlaşması'ndan (20 Ekim 1921) sonra Fransızların çekilmesiyle kurtulmuştur; Maraş ve Urfa 1920'de halk direnişiyle kurtulmuştur.",
 "Tablo: Maraş 12 Şubat 1920 · Urfa 11 Nisan 1920 · Antep 25 Aralık 1921 · Adana 5 Ocak 1922. Antlaşma tarihi bilinirse son ikisinin antlaşma sonrası kurtulduğu anlaşılır.",
 "Gereken bilgi antlaşmanın tarihidir. Cevap A.",
 {"B": "Doğru ama bağ kurmuyor: Unvan bilgisi kurtuluş yolunu göstermez.", "C": "Doğru ama yetersiz: Düzenli ordunun yokluğu diplomasiyi açıklamaz.",
  "D": "Doğru ama ilgisiz: İşgalcilerin değişmesi kurtuluş yolunu açıklamaz."},
 kalip="görselli", beceri="ek bilgi belirleme",
 gorsel=tablo(["Şehir", "Kurtuluş tarihi"], [["Maraş", "12 Şubat 1920"], ["Urfa", "11 Nisan 1920"], ["Antep", "25 Aralık 1921"], ["Adana", "5 Ocak 1922"]]),
 baz="ITA831_V10"))

# 2 · K2 · metin (Suriye İtilafnamesi) · orta
S.append(Q("K2", "orta", "metin",
 "1919 yılının Eylül ayında İngiltere ile Fransa arasında yapılan bir anlaşmaya göre İngiltere, Musul'u kendi denetiminde tutacak; buna karşılık Antep, Maraş ve Urfa'daki "
 "askerlerini çekerek bu bölgeyi Fransa'ya bırakacaktı. Kısa süre sonra Fransız birlikleri, yanlarında Ermeni gönüllülerle birlikte bölgeye yerleşti.\n\n"
 "<b>Bu gelişme dikkate alındığında, aşağıdakilerden hangisi söylenebilir?</b>",
 ["İtilaf devletleri Osmanlı topraklarını kendi çıkarlarına göre aralarında paylaşmıştır.", "İngiltere, güneydeki işgallerini halkın direnişi nedeniyle sona erdirmiştir.",
  "Fransa, Güney'deki işgali TBMM'nin onayıyla gerçekleştirmiştir.", "Güney'deki işgal Mondros Ateşkes Antlaşması'ndan önce başlamıştır."], "A",
 "İngiltere ile Fransa, Mondros sonrası bölgeleri kendi çıkarlarına göre paylaşmıştır.",
 "Metin: İngiltere Musul'u tutacak, karşılığında güneyi Fransa'ya bırakacak.", "Cevap A.",
 {"B": "Metinde yok: İngilizler bir anlaşma gereği çekilmiştir, direniş nedeniyle değil.", "C": "Ters bilgi: TBMM işgali onaylamamış, halk direnmiştir; TBMM 1920'de açılmıştır.",
  "D": "Kronoloji: İşgaller Mondros'tan sonra başlamıştır."},
 kalip="metin", beceri="çıkarım"))

# 3 · K7 · zaman şeridi (eksik halka) · kolay
S.append(Q("K7", "kolay", "şema",
 "Yukarıdaki zaman şeridinde Doğu Cephesi'ndeki gelişmeler sıralanmış, bir durak boş bırakılmıştır.\n\n<b>Kesik çizgili boş durağa aşağıdakilerden hangisi yazılmalıdır?</b>",
 ["Türk ordusu Kars'ı aldı.", "Ankara Antlaşması imzalandı.", "Sevr Antlaşması imzalandı.", "Mondros Ateşkes Antlaşması imzalandı."], "A",
 "Sarıkamış (Eylül 1920) → Kars (Ekim 1920) → Gümrü'nün alınması (Kasım 1920) → Gümrü Antlaşması (Aralık 1920).",
 "Boş durak Sarıkamış ile Gümrü'nün alınması arasındadır: Kars.", "Cevap A.",
 {"B": "Kronoloji: Ankara Antlaşması 1921'dedir ve Güney Cephesi'ne aittir.", "C": "Kronoloji: Sevr (Ağustos 1920) harekâttan öncedir.",
  "D": "Kronoloji: Mondros 1918'dedir."},
 kalip="görselli", beceri="kronoloji",
 gorsel=zaman(["Eylül 1920\nSarıkamış alındı", "Ekim 1920\n?", "Kasım 1920\nGümrü alındı", "Aralık 1920\nGümrü Antlaşması"], isaretli=1), baz="ITA831_V15"))

# 4 · K1 · öncüllü (görsel destekli: tablo) · zor
S.append(Q("K1", "zor", "metin",
 "Doğu ve Güney cephelerinde yaşanan gelişmelerle ilgili şu bilgiler veriliyor:\n"
 "– Doğu'da Ermenistan'a karşı yapılan harekât yaklaşık üç ayda sonuçlandı.\n"
 "– Güney'de Fransızlara karşı direniş 1919'dan 1921'e kadar sürdü.\n"
 "– Fransa, Sakarya Meydan Savaşı'ndan sonra TBMM ile antlaşma imzaladı.\n\n"
 "Bu bilgilere göre,\nI. Batı Cephesi'ndeki gelişmeler Güney Cephesi'nin sonucunu etkilemiştir.\n"
 "II. Doğu Cephesi, Güney Cephesi'nden daha önce kapanmıştır.\nIII. Güney Cephesi'nde Fransızlar askerî olarak tamamen yenilgiye uğratılmıştır.\n\n"
 "<b>yargılarından hangilerine ulaşılabilir?</b>",
 ["Yalnız I", "I ve II", "II ve III", "I, II ve III"], "B",
 "Doğu 1920'de, Güney 1921'de (Sakarya'dan sonra Ankara Antlaşması ile) kapanmıştır.",
 "I: Fransa Sakarya'dan sonra antlaşma yaptı → Batı'nın etkisi. II: üç ayda (1920) vs 1921. III: Cephe askerî zaferle değil antlaşmayla kapandı.", "I ve II. Cevap B.",
 {"A": "Eksik adım: Sürelerden Doğu'nun önce kapandığı çıkarılır.", "C": "Aşırı çıkarım: Güney Cephesi bir antlaşmayla kapanmıştır.",
  "D": "Aşırı çıkarım: III verilen bilgilerle desteklenmez."},
 kalip="öncüllü", kok_tipi="öncüllü"))

# 5 · K10 · notlar · orta
S.append(Q("K10", "orta", "şema",
 "Emre, Gümrü Antlaşması ile ilgili yukarıdaki notları almıştır. Öğretmeni notlardan birinin yanlış olduğunu söylemiştir.\n\n<b>Emre'nin notlarındaki yanlış bilgi hangisidir?</b>",
 ["I", "II", "III", "IV"], "B",
 "Gümrü Antlaşması Ermenistan ile imzalanmıştır; Ermenistan İtilaf devleti değildir. İtilaf devletiyle ilk antlaşma Fransa ile yapılan Ankara Antlaşması'dır.",
 "I ilk uluslararası antlaşma (doğru) · II 'İtilaf devletleri TBMM'yi tanıdı' (yanlış) · III Sevr'in doğu hükümleri geçersiz (doğru) · IV Kars Türkiye'ye (doğru).", "Cevap B.",
 {"A": "Doğru bilgi: Gümrü, TBMM'nin ilk uluslararası antlaşmasıdır.", "C": "Doğru bilgi: Ermenistan, Sevr'in kendisiyle ilgili hükümlerinden vazgeçmiştir.",
  "D": "Doğru bilgi: Kars ve çevresi Türkiye'ye bırakılmıştır."},
 kalip="görselli", beceri="hata bulma", sira_sabit=True,
 gorsel=notlar("Emre'nin notları · Gümrü Antlaşması", ["TBMM'nin uluslararası alanda imzaladığı ilk antlaşmadır.", "Bu antlaşmayla İtilaf devletleri TBMM'yi resmen tanımıştır.",
   "Sevr'in Ermenistan ile ilgili hükümleri geçersiz sayılmıştır.", "Kars ve çevresi Türkiye'de kalmıştır."]), baz="ITA831_V07"))

# 6 · K6 · eşleştirme (olay-cephe; tablo içinde işaret) · kolay
S.append(Q("K6", "kolay", "metin",
 "I. Kâzım Karabekir'in komuta ettiği harekât\nII. Sütçü İmam'ın öncülük ettiği direniş\nIII. Gümrü Antlaşması\nIV. Şahin Bey'in şehit düşmesi\n\n"
 "<b>Yukarıdaki gelişmelerden hangileri Doğu Cephesi ile ilgilidir?</b>",
 ["I ve II", "I ve III", "II ve IV", "III ve IV"], "B",
 "Kâzım Karabekir ve Gümrü Doğu'ya; Sütçü İmam (Maraş) ve Şahin Bey (Antep) Güney'e aittir.",
 "I Doğu · II Güney · III Doğu · IV Güney.", "I ve III. Cevap B.",
 {"A": "Karıştırılan cephe: Sütçü İmam Maraş'ta, Güney Cephesi'ndedir.", "C": "Karıştırılan cephe: İkisi de Güney Cephesi'ne aittir.",
  "D": "Karıştırılan cephe: Şahin Bey Antep'te, Güney Cephesi'nde savaşmıştır."},
 kalip="metin", beceri="sınıflama", sira_sabit=True))

# 7 · H1 · harita (oklar: İngiliz → Fransız) · orta
S.append(Q("H1", "orta", "şema",
 "Yukarıdaki haritada Güney Cephesi'nde işgale uğrayan bazı şehirler numaralandırılmıştır. Bu şehirlerden ikisi 1920 yılında halkın direnişiyle kurtarılmış, "
 "diğer ikisi ise 1921 sonu ile 1922 başında bir antlaşma gereği Fransızların çekilmesiyle kurtulmuştur.\n\n"
 "<b>Haritada numaralandırılan şehirlerden hangileri halkın direnişiyle 1920'de kurtarılmıştır?</b>",
 ["I ve II", "II ve IV", "I ve III", "III ve IV"], "B",
 "Maraş (Şubat 1920) ve Urfa (Nisan 1920) halk direnişiyle; Antep ve Adana Ankara Antlaşması'ndan sonra kurtulmuştur.",
 "I Adana · II Maraş · III Antep · IV Urfa. 1920'de kurtulanlar II ve IV.", "Cevap B.",
 {"A": "Karıştırılan şehir: Adana, Ankara Antlaşması'ndan sonra kurtulmuştur.", "C": "Karıştırılan şehir: Adana ve Antep antlaşmadan sonra kurtulmuştur.",
  "D": "Karıştırılan şehir: Antep 10 ay direnmiş ama 1921'de teslim olmak zorunda kalmış; kurtuluşu antlaşmadan sonradır."},
 kalip="görselli", beceri="harita okuma", sira_sabit=True,
 gorsel=harita(GUNEY, [("I", SEHIR["Adana"], "Adana"), ("II", SEHIR["Maraş"], "Maraş"), ("III", SEHIR["Antep"], "Antep"), ("IV", SEHIR["Urfa"], "Urfa")], yazilar=[("Akdeniz", (34.6, 36.0), 40)]),
 baz="ITA831_V02"))

# 8 · K3 · olumsuz (görüş kartları) · orta
S.append(Q("K3", "orta", "şema",
 "Yukarıdaki kartlarda Antep savunmasıyla ilgili dört bilgi verilmiştir.\n\n<b>Bu bilgilerden hangisi Antep savunmasının sonuçları arasında <u>gösterilemez</u>?</b>",
 ["I", "II", "III", "IV"], "D",
 "Antep 10 ay direndikten sonra açlık nedeniyle teslim olmak zorunda kalmış; TBMM şehre 'Gazi' unvanı vermiştir. Fransa'yı TBMM ile antlaşmaya yönelten asıl etken Sakarya Zaferi'dir; Fransızlar savunma sonunda şehirden çekilmemiştir.",
 "I Gazi unvanı (sonuç) · II Fransızların kayıp vermesi, bölgede tutunamaması (sonuç) · III halkın millî bilincinin güçlenmesi (sonuç) · IV 'Fransızlar savunmanın hemen ardından şehri terk etti' (yanlış: Antep Şubat 1921'de teslim oldu, Fransızlar Aralık 1921'e kadar kaldı).",
 "IV gösterilemez. Cevap D.",
 {"A": "Gerçek sonuç: TBMM 1921'de Antep'e 'Gazi' unvanını vermiştir.", "B": "Gerçek sonuç: Uzun direniş Fransızları yıpratmıştır.",
  "C": "Gerçek sonuç: Direniş, halkın millî bilincini güçlendirmiştir."},
 kalip="görselli", beceri="sonuç belirleme", kok_tipi="olumsuz", sira_sabit=True,
 gorsel=kartlar(["TBMM, şehre 'Gazi' unvanını verdi.", "Fransızlar ağır kayıplar verdi ve bölgede yıprandı.", "Halkın millî bilinci güçlendi.",
                 "Fransızlar savunmanın hemen ardından şehri terk etti."]), baz="ITA831_V12"))

# 9 · K9 · D/Y (görsel: kavram) · zor
S.append(Q("K9", "zor", "metin",
 "• Doğu harekâtı başlangıçta 1920 yazında yapılmak istenmiş, ancak Sovyet Rusya ile ilişkiler gözetilerek ertelenmiştir.\n"
 "• Doğu Cephesi'ndeki zafer, TBMM'ye halkın güvenini artırmıştır.\n"
 "• Güney Cephesi'nde Fransızlar yalnızca kendi askerleriyle hareket etmiştir.\n"
 "• Gümrü Antlaşması'ndan sonra Doğu sınırı Kars Antlaşması ile kesinleşmiştir.\n\n"
 "<b>Yukarıdaki yargılar sırasıyla doğru (D) ya da yanlış (Y) olarak değerlendirildiğinde aşağıdakilerden hangisi elde edilir?</b>",
 ["D - D - Y - D", "D - Y - Y - D", "Y - D - Y - D", "D - D - D - Y"], "A",
 "Doğu harekâtı Sovyet Rusya'nın tepkisinden çekinilerek Haziran 1920'de ertelenmiş, Eylül'de başlamıştır. Fransızlar Ermeni birliklerinden yararlanmıştır.",
 "1 D · 2 D · 3 Y · 4 D.", "Cevap A.",
 {"B": "Hatalı değerlendirme: Zaferin halkın TBMM'ye güvenini artırdığı doğrudur.", "C": "Bilgi eksikliği: Harekâtın ertelendiği bilgisi doğrudur.",
  "D": "Karıştırılan bilgi: Fransızlar Ermeni birliklerinden yararlanmıştır; sınır Kars Antlaşması ile kesinleşmiştir."},
 kalip="metin", beceri="doğru-yanlış", sira_sabit=True))

# 10 · K13 · görüş (balon) · kolay
S.append(Q("K13", "kolay", "şema",
 "Tarih kulübündeki öğrenciler, Maraş'ta Fransızların kaledeki Türk bayrağını indirmesine halkın gösterdiği tepkiyi yorumlamıştır. Öğrencilerin yorumları yukarıda verilmiştir.\n\n"
 "<b>Buna göre hangi öğrencinin yorumu olayın taşıdığı anlamla <u>uyuşmaz</u>?</b>",
 ["Zeynep", "Can", "Ali", "Hiçbiri"], "C",
 "Maraş halkının bayrağa sahip çıkması, millî bağımsızlık bilincini ve işgale karşı birliği gösterir.",
 "Zeynep: bayrak bağımsızlığın simgesi (uyumlu) · Can: halkı birleştirdi (uyumlu) · Ali: halk Fransız yönetimini kabul etti (uyumsuz).", "Cevap C.",
 {"A": "Uyumlu yorum: Bayrak bağımsızlığın simgesidir.", "B": "Uyumlu yorum: Olay halkı direniş için birleştirmiştir.",
  "D": "Hatalı değerlendirme: Ali'nin yorumu olayın anlamıyla çelişir."},
 kalip="görselli", beceri="görüş değerlendirme", kok_tipi="olumsuz", sira_sabit=True,
 gorsel=ogrenciler(["zeynep", "can", "ali"], ["Halk, bayrağı bağımsızlığın simgesi olarak gördü.", "Bu olay halkı direniş için birleştirdi.",
                                            "Halk tepki gösterse de Fransız yönetimini kabul etti."]), baz="ITA831_V11"))

# 11 · Tip3k · grafik (gruplu) · zor
S.append(Q("Tip3k", "zor", "grafik",
 "Bir öğrenci, Millî Mücadele Dönemi'nde Doğu ve Güney cephelerini karşılaştırmak için yukarıdaki grafiği hazırlamıştır. Grafikte her cephede mücadelenin yaklaşık olarak sürdüğü dönem gösterilmiştir.\n\n"
 "<b>Bu grafik aşağıdaki yargılardan hangisini desteklemek için kullanılabilir?</b>",
 ["Doğu Cephesi, açıldığı yıl içinde kapanmıştır.", "Güney Cephesi'nde düzenli ordu savaşmıştır.",
  "Gümrü Antlaşması TBMM'nin ilk uluslararası antlaşmasıdır.", "Fransa, Sakarya Zaferi'nden etkilenerek antlaşma imzalamıştır."], "A",
 "Grafik yalnız mücadelenin sürdüğü dönemi gösterir.",
 "Doğu: 1920 sonbaharı (birkaç ay) · Güney: 1919 sonu-1921 sonu.", "Cevap A.",
 {"B": "Grafikte yok: Savaşan gücün türü verilmemiştir.", "C": "Doğru ama grafikte yok: Antlaşmanın 'ilk' olduğu grafikle desteklenemez.",
  "D": "Doğru ama grafikte yok: Nedensellik grafikle kanıtlanamaz."},
 kalip="grafikli", beceri="kanıt seçme",
 gorsel=gantt(["Güney Cephesi", "Doğu Cephesi"], [(1919.8, 1921.8), (1920.72, 1920.93)],
              [(1919.5, "1919 ort."), (1920, "1920"), (1920.5, "1920 ort."), (1921, "1921"), (1921.5, "1921 ort."), (1922, "1922")],
              baslik="Cephelerde mücadelenin sürdüğü dönem (yaklaşık)"),
 baz="grafik", cizim=dict(tur="zaman çubuğu", tarif="Doğu Eylül-Aralık 1920, Güney 1919 sonu-1921 sonu.", sizdirma="Yok", durum="cizildi", cizen="matplotlib")))

# 12 · S1 · belge (TBMM kararı, temsilî) · orta
S.append(Q("S1", "orta", "belge",
 "Aşağıda, TBMM'nin 1921 yılında aldığı bir karar sade bir dille verilmiştir:\n\n"
 "“Fransız işgaline karşı on bir aya yakın kahramanca direnen, açlık ve yokluk içinde bile teslim olmayı düşünmeyen bu şehrin halkının fedakârlığını takdir eden Meclisimiz, "
 "şehrin adının bundan sonra ‘Gazi’ unvanıyla anılmasına karar vermiştir.”\n\n<b>Bu karar ile TBMM'nin öncelikli amacı aşağıdakilerden hangisidir?</b>",
 ["Millî Mücadele'ye destek veren halkı onurlandırarak diğer bölgelere örnek göstermek", "Fransa ile yapılacak barış görüşmelerini hızlandırmak",
  "Şehri yeni kurulan düzenli ordunun merkezi yapmak", "Şehirdeki yönetimi İstanbul Hükûmeti'ne bağlamak"], "A",
 "Unvan, savaş yıllarında halkın direnişini onurlandırmak ve moral vermek amacı taşır.",
 "Metin: 'fedakârlığını takdir eden', 'Gazi unvanıyla anılmasına'.", "Cevap A.",
 {"B": "Metinde yok: Kararda barış görüşmelerinden söz edilmiyor.", "C": "İlgisiz: Unvan askerî bir merkez kararı değildir.",
  "D": "Ters bilgi: TBMM İstanbul Hükûmeti'ne karşı millî iradeyi temsil eder."},
 kalip="metin", beceri="belge yorumlama"))

# 13 · K8 · yakınsak (Ankara Antlaşması nedenleri) · zor
S.append(Q("K8", "zor", "şema",
 "Yukarıdaki şemada Fransa'yı TBMM ile antlaşma imzalamaya yönelten nedenler gösterilmiş, bir neden kutusu boş bırakılmıştır.\n\n"
 "<b>Boş bırakılan kutuya aşağıdakilerden hangisi yazılabilir?</b>",
 ["Türk ordusunun Sakarya Meydan Savaşı'nı kazanması", "Ermenistan ile Gümrü Antlaşması'nın imzalanması",
  "İngiltere'nin Musul'u Fransa'ya bırakması", "İtalya'nın Anadolu'yu Fransa ile paylaşmak istemesi"], "A",
 "Fransa'yı Ankara Antlaşması'na yönelten nedenler: Güney'deki halk direnişi, Suriye'deki sorunlar, İngiltere ile çıkar çatışması ve Sakarya Zaferi ile TBMM'nin güçlendiğini görmesi.",
 "Dolu kutular: Güney'deki direniş · Suriye'deki karışıklıklar · İngiltere ile çıkar çatışması. Eksik: Sakarya Zaferi.", "Cevap A.",
 {"B": "Zayıf ilişki: Gümrü Ermenistan ile ilgilidir, Fransa'nın kararında belirleyici değildir.", "C": "Ters bilgi: Musul İngiltere'de kalmıştır.",
  "D": "Uydurma ilişki: İtalya ile Fransa arasında böyle bir paylaşım isteği antlaşmanın nedeni değildir."},
 kalip="görselli", beceri="neden-sonuç",
 gorsel=akis(["Güney'de halkın yıpratıcı direnişi", "Fransa'nın Suriye'deki karışıklıklarla uğraşması", "İngiltere ile Fransa arasında çıkar çatışması", ""],
             "Ankara Antlaşması (20 Ekim 1921)"), baz="ITA831_V17"))

# 14 · S2 · analoji · orta
S.append(Q("S2", "orta", "metin",
 "Bir mahallede çıkan yangına itfaiye ekipleri geç ulaşabilmektedir. Bunun üzerine mahalle sakinleri kendi aralarında örgütlenerek kova, hortum ve su taşıyıp "
 "itfaiye gelene kadar yangının yayılmasını önlemeye çalışmıştır.\n\n<b>Mahalle sakinlerinin bu davranışına en çok benzeyen durum aşağıdakilerden hangisidir?</b>",
 ["Güney'de düzenli ordu bulunmadığı için halkın Kuvayımilliye birlikleri kurarak işgale direnmesi", "Doğu'da Kâzım Karabekir komutasındaki kolordunun Kars'ı alması",
  "TBMM'nin Ermenistan ile Gümrü Antlaşması'nı imzalaması", "İngiltere'nin güneydeki şehirleri Fransa'ya bırakması"], "A",
 "Resmî güç ulaşamadığında halkın kendi imkânlarıyla örgütlenmesi Güney Cephesi'ndeki Kuvayımilliye direnişine benzer.",
 "İtfaiye ↔ düzenli ordu; mahalle sakinleri ↔ halk; kendi örgütlenmesi ↔ Kuvayımilliye.", "Cevap A.",
 {"B": "Benzerlik yok: Düzenli ordu resmî güce karşılık gelir.", "C": "Benzerlik yok: Diplomatik bir adımdır.",
  "D": "Benzerlik yok: İşgalci devletler arasındaki bir devirdir."},
 kalip="bağlam + uzun şıklı", beceri="analoji", baglam=True, uzun=True))

# 15 · K5 · çok sütunlu (iki panel) · kolay
S.append(Q("K5", "kolay", "şema",
 "Yukarıdaki iki panelde Millî Mücadele'de iki cepheyi kapatan antlaşmalar gizlenmiş, yalnız antlaşmayla ilgili birer ipucu yazılmıştır.\n\n"
 "<b>Panellerde ipucu verilen antlaşmalar sırasıyla aşağıdakilerin hangisinde doğru verilmiştir?</b>",
 ["Gümrü · Ankara", "Ankara · Gümrü", "Gümrü · Mudanya", "Kars · Ankara"], "A",
 "Ermenistan ile Gümrü (1920), Fransa ile Ankara Antlaşması (1921) imzalanmıştır.",
 "Panel 1: Ermenistan, Aralık 1920 → Gümrü. Panel 2: Fransa, Ekim 1921, Hatay'a özel yönetim → Ankara.", "Cevap A.",
 {"B": "Sıra hatası: Paneller yer değiştirmiş okunmuş.", "C": "Karıştırılan antlaşma: Mudanya Batı Cephesi'nin sonunda imzalanmıştır.",
  "D": "Karıştırılan antlaşma: Kars Antlaşması Kafkas cumhuriyetleriyle imzalanmıştır."},
 kalip="görselli", beceri="eşleştirme", sira_sabit=True,
 gorsel=panel2("Antlaşma 1", "Antlaşma 2", "Ermenistan ile imzalandı. Aralık 1920. TBMM'nin ilk uluslararası antlaşması.",
               "Fransa ile imzalandı. Ekim 1921. Hatay'da özel yönetim kabul edildi.", ok=False), baz="panel2"))

set_yaz(K, 4, S)
