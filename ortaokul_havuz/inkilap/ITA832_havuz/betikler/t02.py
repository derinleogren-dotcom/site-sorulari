from o832 import *
S = []

# 1 · H1 · harita · kolay
S.append(Q("H1", "kolay", "şema",
 "Yukarıdaki haritada Temmuz 1921'deki Kütahya-Eskişehir Savaşları'ndan sonra Yunan ordusunun ilerleyişi kesikli, Türk ordusunun hareketi düz okla gösterilmiştir.\n\n"
 "<b>Haritaya göre aşağıdakilerden hangisi söylenebilir?</b>",
 ["Türk ordusu Eskişehir ve Kütahya'yı bırakarak Sakarya Nehri'nin doğusuna çekilmiştir.", "Yunan ordusu Ankara'yı ele geçirmiştir.",
  "Türk ordusu Eskişehir'den batıya, İzmir yönüne ilerlemiştir.", "Yunan ordusu Sakarya Nehri'nin batısına geri çekilmiştir."], "A",
 "Kütahya-Eskişehir yenilgisinden sonra Türk ordusu Sakarya'nın doğusuna çekilmiş, Yunan ordusu Eskişehir-Kütahya-Afyon hattını almıştır.",
 "Düz ok II'den (Eskişehir) doğuya, Sakarya'nın ötesine (III) uzanıyor; kesikli oklar I ve II'ye ulaşıyor; IV'e (Ankara) ok yok.",
 "Cevap A.",
 {"B": "Veri okuma: Hiçbir ok Ankara'ya ulaşmıyor.", "C": "Yön hatası: Türk okunun yönü doğudur.",
  "D": "Ters okuma: Kesikli oklar Yunan ilerleyişini gösterir, geri çekilmeyi değil."},
 kalip="görselli", beceri="harita okuma",
 gorsel=bati([("I", S_["Kütahya"], "Kütahya"), ("II", S_["Eskişehir"], "Eskişehir"), ("III", S_["Sakarya"], "Sakarya Nehri"), ("IV", S_["Ankara"], "Ankara")],
             oklar=[([S_["Bursa"], (29.6, 40.0), S_["Eskişehir"]], YUN, True), ([USAK, (29.6, 39.0), S_["Kütahya"]], YUN, True),
                    ([S_["Eskişehir"], (31.0, 39.7), (32.3, 39.8)], ANA, False)], bbox=YAKIN), baz="harita:bati"))

# 2 · K1 · öncüllü · orta
S.append(Q("K1", "orta", "metin",
 "I. İnönü Savaşı'ndan kısa süre sonra, 20 Ocak 1921'de TBMM Teşkilat-ı Esasiye Kanunu'nu kabul etti. Kanunun ilk maddesinde “Hâkimiyet bilakayduşart milletindir.” "
 "(Egemenlik kayıtsız şartsız milletindir.) ifadesi yer aldı.\n\n"
 "Bu bilgilere göre,\nI. Millî egemenlik anlayışı yasal bir temele kavuşmuştur.\nII. Saltanat bu kanunla kaldırılmıştır.\n"
 "III. TBMM, savaş sürerken devletin hukuki düzenini kurmaya önem vermiştir.\n\n<b>yargılarından hangilerine ulaşılabilir?</b>",
 ["Yalnız I", "I ve III", "II ve III", "I, II ve III"], "B",
 "Teşkilat-ı Esasiye ilk anayasadır; millî egemenliği esas almıştır. Saltanat 1 Kasım 1922'de kaldırılmıştır.",
 "I: 'Egemenlik milletindir' maddesi. III: Savaş içinde anayasa yapılması. II: Metinde saltanatın kaldırılması yok; 1922'dedir.",
 "I ve III. Cevap B.",
 {"A": "Eksik çıkarım: Savaş sürerken kanun yapılması III'ü destekler.", "C": "Kronoloji: Saltanat 1922'de kaldırılmıştır.",
  "D": "Kronoloji: II metinle ve tarihle desteklenmez."},
 kalip="öncüllü", kok_tipi="öncüllü"))

# 3 · K2 · sahne · kolay
S.append(Q("K2", "kolay", "resim",
 "Yukarıdaki görselde II. İnönü zaferinin haberinin Ankara'da sevinçle karşılanışı canlandırılmıştır.\n\n"
 "<b>Bu zaferin ardından dış politikada yaşanan gelişme aşağıdakilerden hangisidir?</b>",
 ["İtalyanların Anadolu'daki işgal bölgelerinden çekilmeye başlaması", "Lozan Barış Antlaşması'nın imzalanması",
  "Ermenistan ile Gümrü Antlaşması'nın imzalanması", "Londra Konferansı'nın toplanması"], "A",
 "II. İnönü'den sonra İtalyanlar çekilmeye başlamış, Fransa TBMM ile görüşmek için Ankara'ya temsilci göndermiştir.",
 "Görsel: Meclis önünde sevinç, Nisan 1921. II. İnönü (Mart-Nisan 1921) sonrası dış politika gelişmesi aranıyor.",
 "İtalyanların çekilmesi. Cevap A.",
 {"B": "Kronoloji: Lozan 1923'tedir.", "C": "Kronoloji: Gümrü Aralık 1920'dedir.",
  "D": "Kronoloji: Londra Konferansı I. İnönü'den sonra, II. İnönü'den önce toplanmıştır."},
 kalip="görselli", beceri="görsel yorumlama",
 gorsel=sahne("ITA.8.3.2", "zafer_kutlama", yazilar=[((560, 40, 480, 90), "Ankara · Nisan 1921", 40)]), baz="ITA832_V06"))

# 4 · K3 · olumsuz kök · orta
S.append(Q("K3", "orta", "metin",
 "Kasım 1920'de TBMM düzenli ordu kurmaya başladı. Kuvayımilliye birlikleri bu orduya katıldı; Batı Cephesi, Kuzey ve Güney olarak ikiye ayrılıp İsmet Bey ile Refet Bey'in komutasına verildi. "
 "Bazı Kuvayımilliye önderleri ise düzenli orduya katılmayı reddederek TBMM'ye karşı ayaklandı.\n\n"
 "<b>Bu bilgilere göre düzenli ordunun kurulması sürecinde aşağıdakilerden hangisinin yaşandığı söylenemez?</b>",
 ["Kuvayımilliye birliklerinin düzenli orduya katılması", "Cephe komutasının yeniden düzenlenmesi",
  "Düzenli orduya geçişe karşı direnişle karşılaşılması", "Kuvayımilliye birliklerinin Yunan ordusunu İzmir'den çıkarması"], "D",
 "Düzenli ordu sürecinde Kuvayımilliye orduya katıldı, cephe ikiye ayrıldı, Çerkez Ethem gibi bazı önderler isyan etti. İzmir 1922'de Büyük Taarruz ile kurtarıldı.",
 "Metin A, B ve C'yi doğrudan veriyor; İzmir'in kurtarılması metinde yok ve tarihen 1922'dedir.",
 "D söylenemez. Cevap D.",
 {"A": "Söylenebilir: 'Kuvayımilliye birlikleri bu orduya katıldı.'", "B": "Söylenebilir: Cephe ikiye ayrıldı, komutanlar atandı.",
  "C": "Söylenebilir: Bazı önderler ayaklandı."},
 kalip="", kok_tipi="olumsuz"))

# 5 · K4 · hesaplama (grafik) · zor
S.append(Q("K4", "zor", "grafik",
 "Yukarıdaki grafikte Batı Cephesi'ndeki cephe hattının Ankara'ya olan yaklaşık uzaklığı gösterilmiştir.\n\n"
 "<b>Grafiğe göre Kütahya-Eskişehir Savaşları'ndan sonra cephe hattı Ankara'ya, II. İnönü dönemine göre yaklaşık kaç km yaklaşmıştır?</b>",
 ["80", "160", "240", "320"], "B",
 "Kütahya-Eskişehir yenilgisinden sonra ordu Sakarya'nın doğusuna çekilmiş, cephe Ankara'ya yaklaşmıştır.",
 "II. İnönü (Nisan 1921): 240 km · Ağustos 1921 (Kütahya-Eskişehir sonrası): 80 km → 240 - 80 = 160.",
 "160 km. Cevap B.",
 {"A": "Yanlış değer: Son uzaklık (80 km) farkın yerine alınmış.", "C": "Yanlış değer: II. İnönü dönemindeki uzaklık farkın yerine alınmış.",
  "D": "İşlem hatası: Uzaklıklar çıkarılacağına toplanmış."},
 kalip="grafikli", beceri="grafik okuma", sira_sabit=True,
 gorsel=cizgi(["Ocak 1921\n(I. İnönü)", "Nisan 1921\n(II. İnönü)", "Ağustos 1921\n(K.-Eskişehir sonrası)"], [("Cephe hattının Ankara'ya uzaklığı", [240, 240, 80])],
              ybas="km (yaklaşık)", baslik="Cephe hattı ile Ankara arasındaki uzaklık", ylim=(0, 300)), baz="grafik"))

# 6 · K5 · çok sütunlu · kolay
S.append(Q("K5", "kolay", "metin",
 "Düzenli ordunun kurulmasıyla Batı Cephesi, Kuzey ve Güney olmak üzere iki bölüme ayrıldı.\n\n"
 "<b>Bu düzenlemeden sonra Batı Cephesi'nin kuzey ve güney bölümlerinin komutanları aşağıdakilerin hangisinde doğru verilmiştir?</b>",
 ["Kuzey: İsmet Bey — Güney: Refet Bey", "Kuzey: Refet Bey — Güney: İsmet Bey",
  "Kuzey: Kâzım Karabekir — Güney: Ali Fuat Paşa", "Kuzey: İsmet Bey — Güney: Kâzım Karabekir"], "A",
 "Batı Cephesi'nin kuzeyinde İsmet Bey, güneyinde Refet Bey komutan olmuştur.",
 "Her sütun ayrı denetlenir: Kuzey İsmet Bey, Güney Refet Bey.",
 "Cevap A.",
 {"B": "Yer değiştirme: İki komutanın bölgeleri karıştırılmış.", "C": "Karıştırılan cephe: Kâzım Karabekir Doğu Cephesi komutanıdır.",
  "D": "Karıştırılan cephe: Güney bölümünde Kâzım Karabekir yoktur; o Doğu Cephesi'ndedir."}))

# 7 · K6 · eşleştirme · kolay
S.append(Q("K6", "kolay", "şema",
 "Yukarıda solda Batı Cephesi'yle ilgili bazı kişiler, sağda bu kişilere ait bilgiler verilmiştir.\n\n<b>Kişiler ile bilgiler nasıl eşleştirilmelidir?</b>",
 ["1-b, 2-d, 3-a", "1-a, 2-d, 3-b", "1-b, 2-c, 3-a", "1-d, 2-b, 3-c"], "A",
 "İsmet Paşa İnönü savaşlarında Batı Cephesi komutanı; Bekir Sami Bey Londra'da TBMM heyetinin başkanı; Çerkez Ethem düzenli orduya katılmayı reddetmiştir.",
 "1 İsmet → b · 2 Bekir Sami → d · 3 Çerkez Ethem → a · c (Doğu Cephesi) boşta kalır.",
 "1-b, 2-d, 3-a. Cevap A.",
 {"B": "Ters eşleştirme: Ayaklanma İsmet Paşa'ya, cephe komutanlığı Çerkez Ethem'e verilmiş.",
  "C": "Karıştırılan cephe: Bekir Sami Bey Doğu Cephesi'yle eşleştirilmiş.",
  "D": "Kayma: Bütün kişiler yanlış bilgiyle eşleştirilmiş."},
 kalip="görselli", beceri="eşleştirme", sira_sabit=True,
 gorsel=eslestir(["İsmet Paşa", "Bekir Sami Bey", "Çerkez Ethem"],
                 ["Düzenli orduya katılmayı reddedip ayaklandı.", "İnönü savaşlarında Batı Cephesi'ni yönetti.",
                  "Doğu Cephesi'nde Ermenilere karşı savaştı.", "Londra Konferansı'nda TBMM heyetine başkanlık etti."]), baz="ITA832_V17"))

# 8 · K7 · sıralama (merdiven) · orta
S.append(Q("K7", "orta", "şema",
 "Bir öğrenci, Batı Cephesi'ndeki gelişmeleri oluş sırasına göre yukarıdaki basamaklara yerleştirmek istemiş; ancak iki basamağın yerini karıştırmıştır.\n\n"
 "<b>Doğru sıralama için hangi iki basamağın yeri değiştirilmelidir?</b>",
 ["1 ve 2", "2 ve 3", "3 ve 4", "4 ve 5"], "C",
 "Sıra: Düzenli ordu (Kasım 1920) → I. İnönü (Ocak 1921) → Londra (Şubat-Mart 1921) → II. İnönü (Mart-Nisan 1921) → Kütahya-Eskişehir (Temmuz 1921).",
 "Basamak 3'te II. İnönü, 4'te Londra Konferansı var; Londra II. İnönü'den önce toplanmıştır.",
 "3 ve 4. Cevap C.",
 {"A": "Kronoloji: Düzenli ordu I. İnönü'den öncedir; doğru yerdedir.", "B": "Kronoloji: I. İnönü, II. İnönü'den öncedir.",
  "D": "Kronoloji: Kütahya-Eskişehir en son gelişmedir."},
 kalip="görselli", beceri="kronoloji", sira_sabit=True,
 gorsel=merdiven_(["1. Düzenli ordu kuruldu", "2. I. İnönü Savaşı", "3. II. İnönü Savaşı", "4. Londra Konferansı", "5. Kütahya-Eskişehir"]), baz="ITA832_V19"))

# 9 · K8 · eksik halka (dallanma) · orta
S.append(Q("K8", "orta", "şema",
 "Yukarıdaki şemada II. İnönü zaferinin sonuçları verilmiş, sonuçlardan biri soru işaretiyle boş bırakılmıştır.\n\n<b>Soru işaretli kutuya aşağıdakilerden hangisi yazılabilir?</b>",
 ["Fransa'nın, TBMM ile görüşmek üzere Ankara'ya temsilci göndermesi", "Teşkilat-ı Esasiye Kanunu'nun kabul edilmesi",
  "Ermenistan ile Gümrü Antlaşması'nın imzalanması", "Türk ordusunun Sakarya Nehri'nin doğusuna çekilmesi"], "A",
 "II. İnönü'den sonra İtalyanlar çekilmeye başlamış, Fransa görüşme için temsilci göndermiş, halkın güveni artmıştır.",
 "Şemadaki diğer sonuçlar (İtalyanların çekilmesi, halkın güveni) zaferin olumlu dış ve iç etkilerini gösteriyor.",
 "Cevap A.",
 {"B": "Karıştırılan savaş: Teşkilat-ı Esasiye I. İnönü'den sonradır.", "C": "Karıştırılan cephe: Gümrü Doğu Cephesi'ne aittir.",
  "D": "Ters ilişki: Çekilme Kütahya-Eskişehir yenilgisinin sonucudur."},
 kalip="görselli", beceri="neden-sonuç",
 gorsel=dallan("II. İnönü Zaferi\n(Nisan 1921)", ["İtalyanlar çekilmeye başladı.", "?", "Halkın TBMM'ye güveni arttı."]), baz="ITA832_V10"))

# 10 · K10 · hata bulma (tablo) · orta
S.append(Q("K10", "orta", "şema",
 "Yukarıdaki tabloda Batı Cephesi'ndeki üç savaşa ait bilgiler verilmiştir. Tablodaki bilgilerden yalnız biri hatalıdır.\n\n<b>Hatalı bilgi aşağıdakilerden hangisidir?</b>",
 ["I. İnönü Savaşı'nın tarihi", "II. İnönü Savaşı'nın komutanı", "Kütahya-Eskişehir Savaşları'nın sonucu", "Kütahya-Eskişehir Savaşları'nın tarihi"], "C",
 "Kütahya-Eskişehir Savaşları (Temmuz 1921) Türk ordusunun yenilgisiyle sonuçlanmıştır.",
 "Satır 3, sonuç sütunu: 'Zafer' yazıyor; doğrusu yenilgi ve Sakarya'nın doğusuna çekilmedir.",
 "Cevap C.",
 {"A": "Doğru bilgi: I. İnönü Ocak 1921'dedir.", "B": "Doğru bilgi: II. İnönü'de Batı Cephesi komutanı İsmet Paşa'dır.",
  "D": "Doğru bilgi: Kütahya-Eskişehir Temmuz 1921'dedir."},
 kalip="görselli", beceri="hata bulma",
 gorsel=tablo(["Savaş", "Tarih", "Komutan", "Sonuç"], [["I. İnönü", "Ocak 1921", "İsmet Bey", "Zafer"], ["II. İnönü", "Mart-Nisan 1921", "İsmet Paşa", "Zafer"],
                                                ["Kütahya-Eskişehir", "Temmuz 1921", "İsmet Paşa", "Zafer"]], fs=32), baz="ITA832_V12"))

# 11 · K13 · görüş · kolay
S.append(Q("K13", "kolay", "şema",
 "Yukarıdaki balonlarda iki öğrencinin Kuvayımilliye ile ilgili görüşleri verilmiştir.\n\n<b>Öğrencilerin görüşleriyle ilgili aşağıdakilerden hangisi doğrudur?</b>",
 ["Ali'nin görüşü doğru, Can'ın görüşü yanlıştır.", "Can'ın görüşü doğru, Ali'nin görüşü yanlıştır.",
  "İki öğrencinin görüşü de doğrudur.", "İki öğrencinin görüşü de yanlıştır."], "A",
 "Kuvayımilliye düzenli ordu kurulana kadar düşmanı oyalamıştır; birliklerin çoğu düzenli orduya katılmıştır.",
 "Ali: oyalama ve zaman kazandırma (D). Can: 'hepsi dağıtılıp silahsızlandırıldı' (Y) — birlikler düzenli orduya katıldı.",
 "Cevap A.",
 {"B": "Ters değerlendirme: Kuvayımilliye birlikleri düzenli orduya katılmıştır.", "C": "Hatalı değerlendirme: Can'ın görüşü doğru sanılmış.",
  "D": "Hatalı değerlendirme: Kuvayımilliye'nin zaman kazandırdığı unutulmuş."},
 kalip="görselli", beceri="görüş değerlendirme", sira_sabit=True,
 gorsel=ogrenciler(["ali", "can"], ["Kuvayımilliye, düzenli ordu kurulana kadar düşmanı oyalayarak zaman kazandırdı.",
                                    "Düzenli ordu kurulunca Kuvayımilliye birliklerinin hepsi silahsızlandırılıp evlerine gönderildi."], fs=38), baz="ITA832_V14"))

# 12 · Tip3d · düzelt · zor
S.append(Q("Tip3d", "zor", "metin",
 "Bir öğrenci, defterine şu cümleyi yazmıştır: “II. İnönü Savaşı'nın kazanılmasından sonra TBMM, Teşkilat-ı Esasiye Kanunu'nu kabul etti ve İtilaf devletleri Londra Konferansı'nı topladı.”\n\n"
 "<b>Bu cümlenin tarihsel olarak doğru olması için aşağıdaki düzeltmelerden hangisi yapılmalıdır?</b>",
 ["“II. İnönü” yerine “I. İnönü” yazılmalıdır.", "“Teşkilat-ı Esasiye” yerine “Misakımillî” yazılmalıdır.",
  "“Londra” yerine “Lozan” yazılmalıdır.", "“İtilaf devletleri” yerine “İttifak devletleri” yazılmalıdır."], "A",
 "Teşkilat-ı Esasiye (Ocak 1921) ve Londra Konferansı (Şubat 1921) I. İnönü'nün ardından gelmiştir.",
 "Cümledeki iki gelişme de I. İnönü'den sonradır; tek düzeltme savaşın adıdır.",
 "Cevap A.",
 {"B": "Kronoloji: Misakımillî Ocak 1920'de, İnönü'den önce kabul edilmiştir.",
  "C": "Kronoloji: Lozan Konferansı 1922-1923'tedir.",
  "D": "Kavram yanılgısı: Konferansı İtilaf devletleri toplamıştır."},
 kalip="uzun şıklı", beceri="hatalı ifade düzeltme", uzun=True))

# 13 · Tip3k · kanıt · zor
S.append(Q("Tip3k", "zor", "metin",
 "Bir tarihçi şu iddiayı ileri sürmüştür: “I. İnönü zaferi, İtilaf devletlerinin TBMM'ye bakışını değiştirmiştir. İtilaf devletleri o güne kadar yalnız İstanbul Hükûmeti'ni muhatap alırken "
 "bu zaferden sonra TBMM'yi de dikkate almak zorunda kalmıştır.”\n\n<b>Aşağıdakilerden hangisi bu iddiayı destekleyen bir kanıt olarak kullanılabilir?</b>",
 ["TBMM'nin Londra Konferansı'na davet edilmesi", "Teşkilat-ı Esasiye Kanunu'nun kabul edilmesi",
  "Batı Cephesi'nin iki bölüme ayrılması", "Kâzım Karabekir'in Kars'ı alması"], "A",
 "Londra Konferansı'na TBMM'nin çağrılması, İtilaf devletlerinin TBMM'yi ilk kez muhatap aldığını gösterir.",
 "İddia İtilaf devletlerinin tutumuyla ilgili; kanıt da onların bir davranışı olmalı.",
 "Cevap A.",
 {"B": "İç politika: Anayasa İtilaf devletlerinin tutumunu göstermez.",
  "C": "İç düzenleme: Cephe düzeni İtilaf devletlerinin bakışını göstermez.",
  "D": "Karıştırılan cephe: Kars'ın alınması Doğu Cephesi'ne aittir, İtilaf tutumunu göstermez."},
 kalip="bağlam", beceri="kanıt değerlendirme", baglam=True))

# 14 · S2 · analoji · orta
S.append(Q("S2", "orta", "metin",
 "Bir satranç oyuncusu, güçlü rakibine karşı bazı taşlarını geri çekerek rakibi kendi alanının derinlerine çekmiş; rakip taşları birbirinden uzaklaşıp savunmasız kalınca karşı saldırıya geçmiştir.\n\n"
 "<b>Bu durum, Batı Cephesi'ndeki aşağıdaki gelişmelerden hangisine en çok benzemektedir?</b>",
 ["Kütahya-Eskişehir'den sonra ordunun Sakarya Nehri'nin doğusuna çekilmesi", "TBMM'nin Londra Konferansı'na heyet göndermesi",
  "Kuvayımilliye birliklerinin düzenli orduya katılması", "Teşkilat-ı Esasiye Kanunu'nun kabul edilmesi"], "A",
 "Sakarya'nın doğusuna çekilme, düşmanın ikmal hatlarını uzatmış ve orduya toparlanma zamanı kazandırmıştır; ardından Sakarya'da düşman durdurulmuştur.",
 "Ortak öğe: Bilerek geri çekilme → rakibin dağılması → karşı saldırı.",
 "Cevap A.",
 {"B": "Yüzeysel benzerlik: Konferans diplomatik bir adımdır, geri çekilme değildir.",
  "C": "Benzerlik yok: Birliklerin birleşmesi geri çekilme stratejisi değildir.",
  "D": "Benzerlik yok: Hukuki bir düzenlemedir."},
 kalip="", beceri="analoji"))

# 15 · S3 · kodlama/tablo · zor
S.append(Q("S3", "zor", "şema",
 "Yukarıdaki tabloda Batı Cephesi'ndeki üç savaş için verilen özellikler, savaşa uyuyorsa ✓, uymuyorsa ✗ ile işaretlenecektir.\n\n"
 "<b>Tablo doğru doldurulduğunda kaç hücrede ✓ işareti bulunur?</b>",
 ["6", "7", "8", "9"], "C",
 "Üç savaş da 1921'de düzenli orduyla yapılmıştır; I. ve II. İnönü zaferle, Kütahya-Eskişehir yenilgiyle sonuçlanmıştır.",
 "I. İnönü: ✓✓✓ · II. İnönü: ✓✓✓ · Kütahya-Eskişehir: ✓✗✓ → 8.",
 "8. Cevap C.",
 {"A": "Eksik işaretleme: Kütahya-Eskişehir'in düzenli orduyla yapıldığı ya da 1921'de olduğu atlanmış.",
  "B": "Hatalı değerlendirme: I. İnönü'nün düzenli ordunun savaşı olduğu ya da bir başka doğru hücre atlanmış.",
  "D": "Hatalı değerlendirme: Kütahya-Eskişehir zafer sayılmış."},
 kalip="görselli", beceri="tablo okuma", sira_sabit=True,
 gorsel=tablo(["Savaş", "Düzenli ordu savaştı", "Zaferle sonuçlandı", "1921'de yapıldı"],
              [["I. İnönü", "", "", ""], ["II. İnönü", "", "", ""], ["Kütahya-Eskişehir", "", "", ""]], fs=32), baz="ITA832_V12"))

set_yaz(K, 2, S)
