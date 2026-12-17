import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_havuz/inkilap/ITA83_ortak")
from ita83 import *
K = "İTA.8.3.1"; S = []
DOGU = (39.5, 38.8, 46.0, 42.0); GUNEY = (33.8, 35.6, 40.2, 38.4); SK = (42.59, 40.33)

# 1 · K2 · harita · kolay
S.append(Q("K2", "kolay", "şema",
 "Sevr Antlaşması'nda Doğu Anadolu'da bir Ermeni devleti kurulması öngörülmüştü. Ermeni birliklerinin bölgedeki Türk köylerine saldırması üzerine "
 "TBMM, Kâzım Karabekir komutasındaki kolordunun harekete geçmesine karar verdi. Yukarıdaki haritada bu kolordunun Eylül-Kasım 1920 arasındaki ilerleyişi okla gösterilmiştir.\n\n"
 "<b>Haritada numaralandırılan yerlerden hangileri bu harekât sırasında Türk ordusu tarafından alınmıştır?</b>",
 ["I ve II", "II ve III", "II, III ve IV", "I, II, III ve IV"], "C",
 "Doğu harekâtı Erzurum'dan başlamış; Sarıkamış, Kars ve Gümrü sırasıyla alınmıştır.",
 "Ok I'den (Erzurum) çıkıp II, III ve IV'ten geçiyor. Erzurum harekâtın başladığı yerdir, zaten Türk ordusunun elindedir.",
 "Alınan yerler II, III ve IV'tür. Cevap C.",
 {"A": "Veri okuma: Okun başladığı yer (I) alınan yer sanılmış, oku izleme yarıda bırakılmış.",
  "B": "Eksik okuma: Okun son durağı olan IV (Gümrü) atlanmış.",
  "D": "Kavram yanılgısı: Harekâtın başladığı üs (Erzurum) da alınan yer sayılmış."},
 kalip="görselli", beceri="harita okuma", sira_sabit=True,
 gorsel=harita(DOGU, [("I", SEHIR["Erzurum"], "Erzurum"), ("II", SK, "Sarıkamış"), ("III", SEHIR["Kars"], "Kars"), ("IV", SEHIR["Gümrü"], "Gümrü")],
               oklar=[([SEHIR["Erzurum"], (42.0, 40.1), SK, SEHIR["Kars"], SEHIR["Gümrü"]], ANA, False)]), baz="ITA831_V01"))

# 2 · K1 · öncüllü · orta
S.append(Q("K1", "orta", "metin",
 "Aralık 1920'de TBMM Hükûmeti ile Ermenistan arasında Gümrü Antlaşması imzalandı. Bu antlaşmayla Ermenistan, Sevr Antlaşması'nı geçersiz saydığını "
 "kabul etti; Kars ve çevresi Türkiye'ye bırakıldı. Antlaşma, Ermenistan'da kısa süre sonra yönetimin değişmesi nedeniyle uygulanamadı ve doğu sınırı "
 "1921'de imzalanan Kars Antlaşması ile kesinleşti.\n\n"
 "Bu bilgilere göre,\nI. TBMM Hükûmeti, uluslararası alanda bir devletle antlaşma imzalayabilecek güce ulaşmıştır.\n"
 "II. Sevr Antlaşması'nın doğu ile ilgili hükümleri geçerliliğini yitirmiştir.\nIII. Türkiye'nin doğu sınırı Gümrü Antlaşması ile kesin olarak çizilmiştir.\n\n"
 "<b>yargılarından hangilerine ulaşılabilir?</b>",
 ["Yalnız I", "I ve II", "II ve III", "I, II ve III"], "B",
 "Gümrü, TBMM'nin imzaladığı ilk uluslararası antlaşmadır; Ermenistan Sevr'i geçersiz saymıştır. Doğu sınırı Kars Antlaşması ile kesinleşmiştir.",
 "I: Antlaşma imzalamak tanınmanın göstergesi. II: 'Sevr'i geçersiz saydı' ifadesi. III: Metin sınırın Kars Antlaşması ile kesinleştiğini söylüyor.",
 "I ve II'ye ulaşılır. Cevap B.",
 {"A": "Eksik adım: Ermenistan'ın Sevr'i geçersiz sayması II'yi doğrudan destekliyor.",
  "C": "Metni eksik okuma: Son cümle sınırın Kars Antlaşması ile kesinleştiğini söylüyor; I de göz ardı edilmiş.",
  "D": "Metni eksik okuma: III, metindeki 'Kars Antlaşması ile kesinleşti' bilgisiyle çelişir."},
 kalip="öncüllü", kok_tipi="öncüllü"))

# 3 · K8 · eksik halka (akış) · orta
S.append(Q("K8", "orta", "şema",
 "Bir öğrenci Doğu Cephesi'ndeki gelişmeleri yukarıdaki neden-sonuç şemasıyla göstermiş, ancak sonuç kutusunu soru işaretiyle bırakmıştır.\n\n"
 "<b>Şemadaki “?” ile gösterilen kutuya aşağıdakilerden hangisi yazılmalıdır?</b>",
 ["Ermenistan barış istemiş ve Gümrü Antlaşması imzalanmıştır.", "Fransızlar Adana ve çevresinden çekilmiştir.",
  "İtilaf devletleri Londra Konferansı'nı toplamıştır.", "Doğu'daki birlikler Güney Cephesi'ne gönderilmiştir."], "A",
 "Kars ve Gümrü'nün alınmasından sonra Ermenistan barış istemiş, Gümrü Antlaşması (Aralık 1920) imzalanmıştır.",
 "Kutular: Sevr'deki Ermeni devleti hükmü → Ermeni saldırıları → Kars ve Gümrü'nün alınması. Bu zincirin sonucu barış antlaşmasıdır.",
 "Sonuç kutusu Gümrü Antlaşması'dır. Cevap A.",
 {"B": "Karıştırılan cephe: Fransızların çekilmesi Güney Cephesi'yle ilgilidir.",
  "C": "Neden-sonuç hatası: Londra Konferansı Batı Cephesi'ndeki gelişmelerle (I. İnönü) ilgilidir.",
  "D": "Bilgi hatası: Doğu Cephesi kapanınca birliklerin bir kısmı Batı Cephesi'ne kaydırılmıştır; Güney'de mücadeleyi daha çok halk yürütmüştür."},
 kalip="görselli", beceri="neden-sonuç",
 gorsel=akis(["Sevr Antlaşması, Doğu Anadolu'da bir Ermeni devleti kurulmasını öngördü.",
              "Ermeni birlikleri bölgedeki Türk köylerine saldırdı.",
              "Kâzım Karabekir komutasındaki ordu Kars'ı ve Gümrü'yü aldı."], "?"), baz="ITA831_V17"))

# 4 · K13 · görüş · zor
S.append(Q("K13", "zor", "şema",
 "Tarih dersinde öğretmen, Güney Cephesi ile ilgili bildiklerini paylaşmalarını istemiştir. Can, Elif ve Ali'nin söyledikleri yukarıdaki konuşma balonlarında verilmiştir.\n\n"
 "<b>Buna göre hangi öğrencilerin söyledikleri tarihsel olarak doğrudur?</b>",
 ["Yalnız Can", "Can ve Ali", "Elif ve Ali", "Can, Elif ve Ali"], "B",
 "Güney'de Fransızlar ve onlarla iş birliği yapan Ermeni birliklerine karşı mücadeleyi halk Kuvayımilliye ile yürütmüş; cephe Ankara Antlaşması (1921) ile kapanmıştır.",
 "Can: halk direnişi (doğru). Elif: Gümrü Antlaşması Doğu Cephesi'ni kapatır (yanlış). Ali: Fransızlar Ermeni birliklerinden yararlandı (doğru).",
 "Can ve Ali doğrudur. Cevap B.",
 {"A": "Eksik değerlendirme: Ali'nin söylediği Fransız-Ermeni iş birliği doğrudur.",
  "C": "Karıştırılan antlaşma: Gümrü Doğu Cephesi'ni, Ankara Antlaşması Güney Cephesi'ni kapatmıştır.",
  "D": "Karıştırılan antlaşma: Elif'in söylediği antlaşma Doğu Cephesi'ne aittir."},
 kalip="görselli", beceri="görüş değerlendirme",
 gorsel=ogrenciler(["can", "elif", "ali"], ["Güney'de işgalcilere karşı mücadeleyi daha çok halk, Kuvayımilliye birlikleriyle yürüttü.",
   "Güney Cephesi'ndeki savaş, Gümrü Antlaşması ile sona erdi.", "Fransızlar bu bölgede Ermeni birliklerinden de yararlandı."]), baz="ITA831_V11"))

# 5 · K6 · eşleştirme · kolay
S.append(Q("K6", "kolay", "şema",
 "Güney Cephesi'nde işgalcilere karşı gösterdikleri direniş nedeniyle bazı şehirlerimize sonradan unvan verilmiştir. Yukarıdaki şemanın sol sütununda şehirler, "
 "sağ sütununda bu unvanlar karışık olarak verilmiştir.\n\n<b>Şehirler ve unvanlar doğru eşleştirildiğinde aşağıdakilerden hangisi elde edilir?</b>",
 ["1-a, 2-b, 3-c", "1-b, 2-c, 3-a", "1-c, 2-a, 3-b", "1-c, 2-b, 3-a"], "D",
 "Maraş'a Kahraman, Antep'e Gazi, Urfa'ya Şanlı unvanı verilmiştir.",
 "1 Maraş → c Kahraman · 2 Antep → b Gazi · 3 Urfa → a Şanlı.", "1-c, 2-b, 3-a. Cevap D.",
 {"A": "Karıştırılan unvan: Maraş'ın unvanı Şanlı değil Kahramandır.",
  "B": "Karıştırılan unvan: Antep'in unvanı Gazidir.",
  "C": "Karıştırılan unvan: Antep ile Urfa'nın unvanları yer değiştirmiş."},
 kalip="görselli", beceri="eşleştirme", sira_sabit=True,
 gorsel=eslestir(["Maraş", "Antep", "Urfa"], ["Şanlı", "Gazi", "Kahraman"]), baz="ITA831_V14"))

# 6 · Tip3k · grafik · orta
S.append(Q("Tip3k", "orta", "grafik",
 "Yukarıdaki grafikte Güney Cephesi'nde üç şehrin Fransız işgal kuvvetlerine karşı verdiği savunma mücadelesinin yaklaşık süresi gösterilmiştir.\n\n"
 "<b>Bir öğrenci bu grafiği aşağıdaki yargılardan hangisine kanıt olarak gösterebilir?</b>",
 ["Grafikteki şehirler arasında savunmanın en uzun sürdüğü şehir Antep'tir.",
  "Antep'teki direniş, halkın açlık nedeniyle şehri teslim etmesiyle sona ermiştir.",
  "Maraş'taki mücadele, Sütçü İmam'ın Fransız askerine ateş açmasıyla başlamıştır.",
  "Urfa'nın direnişi, TBMM tarafından 'Şanlı' unvanıyla ödüllendirilmiştir."], "A",
 "Bir grafik yalnız gösterdiği veriye kanıt olabilir; grafikte süreler vardır.",
 "Süreler: Maraş ≈22 gün, Urfa ≈62 gün, Antep ≈315 gün. En uzun süre Antep'tedir.",
 "Grafik yalnız A'yı kanıtlar. Cevap A.",
 {"B": "Doğru ama grafikte yok: Antep'in açlık nedeniyle teslim olduğu bilgisi grafikte verilmemiştir.",
  "C": "Doğru ama grafikte yok: Mücadelenin nasıl başladığı grafikten okunamaz.",
  "D": "Grafikte yok ve hatalı: Urfa'ya 'Şanlı' unvanı 1984'te verilmiştir; grafikte unvan bilgisi yoktur."},
 kalip="grafikli", beceri="kanıt seçme",
 gorsel=cubuk(["Maraş", "Urfa", "Antep"], [22, 62, 315], "Savunma süresi (gün, yaklaşık)", baslik="Güney Cephesi'nde şehir savunmaları"),
 baz="grafik", cizim=dict(tur="sütun grafiği", tarif="Maraş 22, Urfa 62, Antep 315 gün (yaklaşık).", sizdirma="Yok", durum="cizildi", cizen="matplotlib")))

# 7 · K9 · D/Y · orta
S.append(Q("K9", "orta", "metin",
 "• Doğu Cephesi'nde Ermenilere karşı düzenli ordu birlikleri savaşmıştır.\n"
 "• Güney Cephesi'nde Fransızlar, Ermeni birliklerinden yararlanmıştır.\n"
 "• Gümrü Antlaşması, TBMM'nin bir İtilaf devletiyle imzaladığı ilk antlaşmadır.\n"
 "• Maraş, Antep ve Urfa'da halk işgale karşı direniş göstermiştir.\n\n"
 "<b>Yukarıdaki yargılar sırasıyla doğru (D) ya da yanlış (Y) olarak değerlendirildiğinde aşağıdakilerden hangisi elde edilir?</b>",
 ["D - D - Y - D", "D - Y - Y - D", "D - D - D - D", "Y - D - Y - D"], "A",
 "Doğu'da Kâzım Karabekir komutasındaki düzenli ordu savaşmıştır; Ermenistan bir İtilaf devleti değildir.",
 "1 D · 2 D · 3 Y (Ermenistan İtilaf devleti değil; İtilaf devletiyle ilk antlaşma Ankara Antlaşması'dır) · 4 D.",
 "D-D-Y-D. Cevap A.",
 {"B": "Bilgi eksikliği: Fransız-Ermeni iş birliği doğrudur.",
  "C": "Karıştırılan kavram: Ermenistan İtilaf devleti sanılmış.",
  "D": "Karıştırılan cephe: Doğu'da Kuvayımilliye değil düzenli ordu savaşmıştır."},
 kalip="metin", beceri="doğru-yanlış", sira_sabit=True))

# 8 · K3 · olumsuz kök · kolay
S.append(Q("K3", "kolay", "metin",
 "Mondros Ateşkes Antlaşması'ndan sonra İngilizler Antep, Maraş ve Urfa'yı işgal etti. 1919'un sonlarında İngilizler bu şehirlerden çekilerek yerlerini Fransızlara bıraktı. "
 "Fransızlar, bölgede yaşayan Ermenilerden kurdukları birliklerle birlikte halka baskı yapmaya başladı. Düzenli ordunun bölgede bulunmaması nedeniyle halk, "
 "kendi kurduğu Kuvayımilliye birlikleriyle işgalcilere karşı koydu.\n\n<b>Bu metne göre aşağıdakilerden hangisi <u>söylenemez</u>?</b>",
 ["Güney'deki şehirler önce İngilizler tarafından işgal edilmiştir.", "Fransızlar bölgedeki Ermenilerle iş birliği yapmıştır.",
  "Güney'deki direniş halkın öncülüğünde başlamıştır.", "Güney'deki işgallere karşı düzenli ordu birlikleri gönderilmiştir."], "D",
 "Güney Cephesi'nde düzenli ordu yoktu; mücadeleyi halk Kuvayımilliye ile verdi.",
 "Metin: 'Düzenli ordunun bölgede bulunmaması nedeniyle halk... karşı koydu.'", "D metinle çelişir. Cevap D.",
 {"A": "Metinde var: 'İngilizler Antep, Maraş ve Urfa'yı işgal etti.'", "B": "Metinde var: 'Ermenilerden kurdukları birliklerle'.",
  "C": "Metinde var: Halk kendi kurduğu Kuvayımilliye ile karşı koymuştur."},
 kalip="metin", beceri="metin yorumlama", kok_tipi="olumsuz"))

# 9 · K7 · sıralama · orta
S.append(Q("K7", "orta", "şema",
 "Yukarıdaki kartlarda Doğu ve Güney cephelerinde yaşanan bazı gelişmeler karışık olarak verilmiştir.\n\n"
 "<b>Kartlardaki gelişmelerin eskiden yeniye doğru sıralanışı aşağıdakilerden hangisidir?</b>",
 ["II - I - IV - III", "I - II - IV - III", "II - I - III - IV", "I - II - III - IV"], "A",
 "Sarıkamış (Eylül 1920) → Kars (Ekim 1920) → Gümrü Antlaşması (Aralık 1920) → Ankara Antlaşması (Ekim 1921).",
 "I Kars'ın alınması (Ekim 1920), II Sarıkamış'ın alınması (Eylül 1920), III Ankara Antlaşması (1921), IV Gümrü Antlaşması (Aralık 1920).",
 "II - I - IV - III. Cevap A.",
 {"B": "Kronoloji: Ordu Kars'a ulaşmadan önce Sarıkamış'ı almıştır.",
  "C": "Kronoloji: Gümrü Antlaşması (1920), Ankara Antlaşması'ndan (1921) öncedir.",
  "D": "Kronoloji: Kartlar verildiği sırayla bırakılmış."},
 kalip="görselli", beceri="kronoloji", sira_sabit=True,
 gorsel=kartlar(["Türk ordusu Kars'ı aldı.", "Türk ordusu Sarıkamış'ı aldı.", "Fransa ile Ankara Antlaşması imzalandı.", "Ermenistan ile Gümrü Antlaşması imzalandı."]),
 baz="ITA831_V12"))

# 10 · K10 · hata bulma · zor
S.append(Q("K10", "zor", "şema",
 "Defne, Güney Cephesi ile ilgili ödevi için yukarıdaki notları hazırlamıştır. Öğretmeni notlardan birinde tarihsel bir hata olduğunu söylemiştir.\n\n"
 "<b>Defne'nin notlarındaki hatalı bilgi hangisidir?</b>",
 ["I", "II", "III", "IV"], "C",
 "Güney Cephesi'nde Fransızlara karşı düzenli ordu değil, Kuvayımilliye birlikleri ve halk savaşmıştır; Kâzım Karabekir Doğu Cephesi komutanıdır.",
 "I Sütçü İmam (doğru) · II Şahin Bey (doğru) · III Karabekir'in Güney'de savaştığı (yanlış) · IV Ankara Antlaşması (doğru).",
 "Hatalı not III'tür. Cevap C.",
 {"A": "Doğru bilgi: Sütçü İmam Maraş'ta direnişin simge adlarından biridir.",
  "B": "Doğru bilgi: Şahin Bey Antep savunmasında şehit düşmüştür.",
  "D": "Doğru bilgi: Güney Cephesi Ankara Antlaşması ile kapanmıştır."},
 kalip="görselli", beceri="hata bulma", sira_sabit=True,
 gorsel=notlar("Defne'nin notları · Güney Cephesi", ["Maraş'ta işgale karşı direnişin simge adlarından biri Sütçü İmam'dır.",
   "Antep savunmasında Şahin Bey kahramanca savaşarak şehit düşmüştür.", "Güney'de Fransızlara karşı Kâzım Karabekir komutasındaki düzenli ordu savaşmıştır.",
   "Güney Cephesi'ndeki savaş Fransa ile imzalanan Ankara Antlaşması ile sona ermiştir."]), baz="ITA831_V07"))

# 11 · K12 · ağaç · zor
S.append(Q("K12", "zor", "şema",
 "Yukarıdaki tanılayıcı ağaçta öğrenci, en üstteki yargıdan başlayarak her yargıyı doğru (D) ya da yanlış (Y) olarak değerlendirmekte ve ilgili oku izleyerek "
 "numaralı çıkışlardan birine ulaşmaktadır.\n\n<b>Bütün yargıları doğru değerlendiren bir öğrenci kaç numaralı çıkışa ulaşır?</b>",
 ["1", "2", "3", "4"], "C",
 "Gümrü, TBMM'nin uluslararası alanda imzaladığı ilk antlaşmadır. Doğu Cephesi Kuvayımilliye ile değil düzenli orduyla kazanılmıştır. Ermenistan Gümrü ile Sevr'i geçersiz saymıştır.",
 "Kök 'Gümrü, TBMM'nin uluslararası alanda imzaladığı ilk antlaşmadır.' D → sol kutu 'Doğu Cephesi Kuvayımilliye birlikleriyle kazanıldı.' Y → bu kutunun Y kolu ikinci sıradaki b kutusuna: 'Ermenistan, Gümrü ile Sevr'i geçersiz saydı.' D → 3.",
 "3 numaralı çıkış. Cevap C.",
 {"A": "Hatalı değerlendirme: Doğu Cephesi'nin Kuvayımilliye ile kazanıldığı yargısı doğru sayılmış, ardından Kars yargısı da doğru sayılmış.",
  "B": "Hatalı değerlendirme: Doğu Cephesi'nin Kuvayımilliye ile kazanıldığı yargısı doğru sayılmış (Doğu'da düzenli ordu savaşmıştır).",
  "D": "Hatalı değerlendirme: Ermenistan'ın Sevr'i geçersiz saydığı yargısı yanlış sayılmış."},
 kalip="görselli", beceri="doğru-yanlış", sira_sabit=True,
 gorsel=agac("Gümrü, TBMM'nin uluslararası alanda imzaladığı ilk antlaşmadır.",
             ["Doğu Cephesi Kuvayımilliye birlikleriyle kazanıldı.", "Gümrü Antlaşması Fransa ile imzalandı."],
             ["Kars, Ankara Antlaşması ile geri alındı.", "Ermenistan, Gümrü ile Sevr'i geçersiz saydı.",
              "Güney'de halk işgalcilere direndi.", "Antep'e 'Gazi' unvanı verildi."]), baz="ITA831_V13"))

# 12 · S1 · belge (temsilî mektup) · kolay
S.append(Q("S1", "kolay", "belge",
 "Aşağıda, 1920 sonbaharında Doğu Cephesi'nde bulunan bir askerin ailesine yazdığı temsilî bir mektuptan bölüm verilmiştir:\n\n"
 "“Sevgili anneciğim, Sarıkamış'tan sonra Kars'a da girdik. Kale burçlarında yeniden bayrağımız dalgalanıyor. Köylerine dönen insanların gözlerindeki sevinci görmeliydin. "
 "Komutanımız, Ermenistan'ın barış istediğini, yakında savaşın biteceğini söylüyor. Bu cephe kapanınca bizi batıya, Yunan'a karşı savaşan kardeşlerimizin yanına göndereceklermiş.”\n\n"
 "<b>Mektupta sözü edilen gelişmelerin TBMM'ye en önemli katkısı aşağıdakilerden hangisidir?</b>",
 ["Doğu'daki birliklerin Batı Cephesi'nde kullanılabilecek olması", "Fransa'nın TBMM Hükûmeti'ni tanıması",
  "Saltanatın kaldırılarak yeni bir yönetim kurulması", "Boğazların savaşmadan geri alınması"], "A",
 "Doğu Cephesi'nin kapanması, buradaki asker ve silahların Batı Cephesi'ne kaydırılmasını sağlamıştır.",
 "Mektup: 'Bu cephe kapanınca bizi batıya ... göndereceklermiş.'", "Cevap A.",
 {"B": "Karıştırılan cephe: Fransa'nın tanıması Ankara Antlaşması (Güney) ile ilgilidir.",
  "C": "Dönem hatası: Saltanat 1922'de, Millî Mücadele'nin sonunda kaldırılmıştır.",
  "D": "Dönem hatası: Boğazlar Mudanya Ateşkesi (1922) ile savaşmadan alınmıştır."},
 kalip="metin", beceri="belge yorumlama"))

# 13 · Tip3d · bağlam + uzun şıklı · zor
S.append(Q("Tip3d", "zor", "metin",
 "Zeynep, sınıfta Güney Cephesi ile ilgili bir sunum yapmış ve sunumunu şu cümleyle bitirmiştir: “Sakarya Zaferi'nden sonra Fransa ile Ankara Antlaşması imzalandı. "
 "Böylece Güney Cephesi kapandı ve <u>Hatay da dâhil olmak üzere güneydeki bütün topraklarımız Türkiye sınırları içinde kaldı.</u>” Öğretmen, altı çizili bölümün tarihsel olarak hatalı olduğunu söylemiştir.\n\n"
 "<b>Altı çizili bölüm aşağıdakilerden hangisiyle değiştirilirse cümle doğru olur?</b>",
 ["Hatay sınırlarımız dışında kaldı, ancak burada yaşayan Türklere bazı haklar tanınarak özel bir yönetim kurulması kabul edildi.",
  "Hatay ile birlikte Musul da Türkiye'ye bırakıldı ve güney sınırımız Misakımillî'ye tam olarak uygun biçimde çizildi.",
  "Güneydeki bütün topraklarımız Fransa'nın yönetimine bırakıldı, ancak halka kendi yöneticilerini seçme hakkı tanındı.",
  "Fransa, güneydeki şehirlerden çekilmeyi kabul etmedi ve sınır sorununun Milletler Cemiyeti'nde çözülmesi kararlaştırıldı."], "A",
 "Ankara Antlaşması (1921) ile Güney Cephesi kapanmış; Hatay sınır dışında kalmış, ancak Hatay'daki Türkler için özel bir yönetim kurulması kabul edilmiştir.",
 "Hata: Hatay'ın sınırlarımız içinde kaldığı. Doğrusu: sınır dışında, özel yönetim.", "Cevap A.",
 {"B": "Karıştırılan konu: Musul sorunu Lozan'da çözülememiş, sonra Türkiye aleyhine sonuçlanmıştır.",
  "C": "Ters bilgi: Antlaşmayla Fransa güneydeki şehirlerimizden çekilmiştir.",
  "D": "Ters bilgi: Fransa çekilmeyi kabul etmiş, sınır büyük ölçüde antlaşmayla belirlenmiştir."},
 kalip="bağlam + uzun şıklı", beceri="hata düzeltme", baglam=True, uzun=True))

# 14 · K5 · çok sütunlu (tablo) · kolay
S.append(Q("K5", "kolay", "şema",
 "Yukarıdaki tabloda Doğu ve Güney cephelerine ait bazı bilgiler verilmiş, iki hücre boş bırakılmıştır.\n\n"
 "<b>Tablodaki K ve L ile gösterilen hücrelere yazılması gerekenler aşağıdakilerin hangisinde doğru verilmiştir?</b>",
 ["K: Ermeniler · L: Ankara Antlaşması", "K: Fransızlar · L: Gümrü Antlaşması", "K: Ermeniler · L: Mudanya Ateşkesi", "K: İngilizler · L: Ankara Antlaşması"], "A",
 "Doğu'da Ermenilere karşı savaşılmış, Gümrü ile cephe kapanmıştır; Güney'de Fransızlara karşı savaşılmış, Ankara Antlaşması ile cephe kapanmıştır.",
 "Doğu satırı: K (mücadele edilen) = Ermeniler. Güney satırı: L (cepheyi kapatan antlaşma) = Ankara Antlaşması.", "Cevap A.",
 {"B": "Karıştırılan cephe: Doğu'da Fransızlarla savaşılmamıştır; Gümrü Doğu Cephesi'ni kapatmıştır.",
  "C": "Karıştırılan antlaşma: Mudanya Ateşkesi Batı Cephesi'nin sonunda imzalanmıştır.",
  "D": "Karıştırılan devlet: İngilizler 1919 sonunda güneydeki yerlerini Fransızlara bırakmıştır."},
 kalip="görselli", beceri="tablo okuma",
 gorsel=tablo(["Cephe", "Mücadele edilen güç", "Cepheyi kapatan antlaşma"], [["Doğu", "K", "Gümrü Antlaşması"], ["Güney", "Fransızlar ve Ermeni birlikleri", "L"]],
              ikonlar=["kale_surlari", "osmanli_asker"]), baz="ITA831_V10"))

# 15 · H1 · harita · zor
S.append(Q("H1", "zor", "şema",
 "Yukarıdaki haritada Güney Cephesi'nde işgale uğrayan bazı yerleşim yerleri numaralandırılmıştır. Bu yerlerden bazıları, işgalcilere karşı gösterdikleri direniş "
 "nedeniyle daha sonra adlarının önüne bir unvan almıştır.\n\n<b>Haritada numaralandırılan yerlerden hangileri bu şekilde unvan almıştır?</b>",
 ["I ve II", "II ve III", "II, III ve IV", "I, II, III ve IV"], "C",
 "Unvan alan şehirler Maraş (Kahraman), Antep (Gazi) ve Urfa'dır (Şanlı); Adana unvan almamıştır.",
 "I Adana · II Maraş · III Antep · IV Urfa. Unvan alanlar II, III ve IV.", "Cevap C.",
 {"A": "Konum hatası: Adana unvan almamıştır; Urfa da atlanmıştır.", "B": "Eksik bilgi: Urfa'nın 'Şanlı' unvanı atlanmıştır.",
  "D": "Genelleme hatası: Adana'da da direniş olmuştur, ancak şehir bir unvan almamıştır."},
 kalip="görselli", beceri="harita okuma", sira_sabit=True,
 gorsel=harita(GUNEY, [("I", SEHIR["Adana"], "Adana"), ("II", SEHIR["Maraş"], "Maraş"), ("III", SEHIR["Antep"], "Antep"), ("IV", SEHIR["Urfa"], "Urfa")], yazilar=[("Akdeniz", (34.6, 36.0), 40)]), baz="ITA831_V02"))

set_yaz(K, 1, S)
