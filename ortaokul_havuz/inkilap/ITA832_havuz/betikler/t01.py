from o832 import *
S = []
def yil(a, g): return 1921 + (sum([31, 28, 31, 30, 31, 30, 31][:a - 1]) + g) / 365   # (ay, gün) 1921 → ondalık yıl
AYLAR = [(yil(m, 1), e) for m, e in zip(range(1, 9), ["Oca", "Şub", "Mar", "Nis", "May", "Haz", "Tem", "Ağu"])]

# 1 · H1 · harita · kolay
S.append(Q("H1", "kolay", "şema",
 "Yukarıdaki haritada Yunan ordusunun 1920 yazında başlattığı genel saldırının yönleri kesikli oklarla gösterilmiştir.\n\n"
 "<b>Bu saldırı sonucunda haritada numaralandırılan yerlerden hangileri Yunan ordusunun eline geçmiştir?</b>",
 ["I ve II", "I ve III", "II ve IV", "III ve IV"], "A",
 "Haziran 1920'deki Yunan genel saldırısında Bursa ve Uşak alınmıştır; Eskişehir ve Ankara bu saldırıda düşmemiştir.",
 "Oklar İzmir'den çıkarak I (Bursa) ve II (Uşak) noktalarında bitiyor; III ve IV'e ok ulaşmıyor.",
 "I ve II. Cevap A.",
 {"B": "Veri okuma: Okun ulaşmadığı Eskişehir (III) alınmış sayılmış.",
  "C": "Veri okuma: Ankara (IV) Yunan ordusunun hiç ulaşamadığı yerdir.",
  "D": "Ters okuma: Okların bittiği yerler yerine okların ulaşmadığı yerler seçilmiş."},
 kalip="görselli", beceri="harita okuma", sira_sabit=True,
 gorsel=bati([("I", S_["Bursa"], "Bursa"), ("II", USAK, "Uşak"), ("III", S_["Eskişehir"], "Eskişehir"), ("IV", S_["Ankara"], "Ankara")],
             oklar=[([S_["İzmir"], S_["Balıkesir"], S_["Bursa"]], YUN, True), ([S_["İzmir"], (28.4, 38.55), USAK], YUN, True)]), baz="harita:bati"))

# 2 · K1 · öncüllü · orta
S.append(Q("K1", "orta", "metin",
 "Haziran 1920'de genel saldırıya geçen Yunan ordusu, Kuvayımilliye birliklerinin direnişini kırarak kısa sürede Balıkesir, Bursa ve Uşak'ı ele geçirdi. "
 "Bunun üzerine TBMM, Kasım 1920'den itibaren Kuvayımilliye birliklerini dağıtarak düzenli ordu kurmaya hız verdi.\n\n"
 "Bu bilgilere göre,\nI. Kuvayımilliye birlikleri düzenli bir orduya karşı ülkeyi savunmakta yetersiz kalmıştır.\n"
 "II. TBMM, savunmayı tek merkezden yönetilen bir güç ile sürdürmeyi amaçlamıştır.\n"
 "III. Kuvayımilliye birlikleri Millî Mücadele'ye hiçbir katkı sağlamamıştır.\n\n<b>yargılarından hangilerine ulaşılabilir?</b>",
 ["Yalnız I", "I ve II", "II ve III", "I, II ve III"], "B",
 "Kuvayımilliye düşmanı oyalayıp zaman kazandırmış ama düzenli orduyu durduramamıştır; TBMM bu yüzden düzenli orduya geçmiştir.",
 "I: Yunan ordusu direnişi kırarak ilerledi. II: Düzenli ordu kurma kararı merkezî komutayı amaçlar. III: Metin 'hiçbir katkı yok' demiyor; aşırı genelleme.",
 "I ve II. Cevap B.",
 {"A": "Eksik çıkarım: Düzenli ordu kurma kararı II'yi doğrudan destekler.",
  "C": "Aşırı genelleme: Kuvayımilliye düşmanı oyalamış, zaman kazandırmıştır; III'e ulaşılamaz.",
  "D": "Aşırı genelleme: 'Hiçbir katkı' ifadesi metinle desteklenmez."},
 kalip="öncüllü", kok_tipi="öncüllü"))

# 3 · K2 · sahne · kolay
S.append(Q("K2", "kolay", "resim",
 "Yukarıdaki görselde Ocak 1921'de İnönü mevzilerinde Yunan saldırısını bekleyen birlikler canlandırılmıştır. Bu birlikler, TBMM'nin Kasım 1920'den sonra kurduğu ordunun askerleridir.\n\n"
 "<b>Görselde canlandırılan savaşta kazanılan zaferi önemli kılan özellik aşağıdakilerden hangisidir?</b>",
 ["Düzenli ordunun Yunan ordusuna karşı kazandığı ilk zafer olması", "Yunan ordusunun Anadolu'dan tamamen çıkarılmasını sağlaması",
  "Mudanya Ateşkes Antlaşması'nın imzalanmasına yol açması", "Doğu Cephesi'nin kapanmasını sağlaması"], "A",
 "I. İnönü, yeni kurulan düzenli ordunun ilk zaferidir.",
 "Görsel: İnönü mevzisi, Ocak 1921; kök: TBMM'nin yeni kurduğu ordunun askerleri.",
 "Düzenli ordunun ilk zaferi. Cevap A.",
 {"B": "Kronoloji: Yunanlılar Anadolu'dan Büyük Taarruz (1922) ile çıkarılmıştır.",
  "C": "Kronoloji: Mudanya Ateşkesi Büyük Taarruz'dan sonra (Ekim 1922) imzalanmıştır.",
  "D": "Karıştırılan cephe: Doğu Cephesi Gümrü Antlaşması (Aralık 1920) ile kapanmıştır."},
 kalip="görselli", beceri="görsel yorumlama",
 gorsel=sahne("ITA.8.3.2", "inonu_siper", yazilar=[((60, 40, 520, 90), "İnönü · Ocak 1921", 40)]), baz="ITA832_V04"))

# 4 · K4 · hesaplama (grafik) · zor
S.append(Q("K4", "zor", "grafik",
 "Yukarıdaki zaman çubuklarında 1921 yılında Batı Cephesi'nde yaşanan bazı gelişmelerin başlangıç ve bitiş tarihleri gösterilmiştir.\n\n"
 "<b>Grafiğe göre I. İnönü Savaşı'nın sona ermesi ile Kütahya-Eskişehir Savaşları'nın başlaması arasında yaklaşık kaç ay vardır?</b>",
 ["3", "4", "6", "9"], "C",
 "I. İnönü 10 Ocak 1921'de bitmiş, Kütahya-Eskişehir 10 Temmuz 1921'de başlamıştır.",
 "I. İnönü çubuğu Ocak başında biter; Kütahya-Eskişehir çubuğu Temmuz başında başlar: Ocak → Temmuz = 6 ay.",
 "Yaklaşık 6 ay. Cevap C.",
 {"A": "Yanlış çubuk: II. İnönü'nün bitişi (Nisan) ile Kütahya-Eskişehir başlangıcı arası hesaplanmış.",
  "B": "Yanlış çubuk: Londra Konferansı'nın bitişi (Mart) ile Kütahya-Eskişehir başlangıcı arası hesaplanmış.",
  "D": "Hesap hatası: Ay sayımında Ocak-Ekim aralığı alınmış."},
 kalip="grafikli", beceri="grafik okuma", sira_sabit=True,
 gorsel=gantt(["I. İnönü (6-10 Ocak)", "Londra Konferansı (21 Şubat-12 Mart)", "II. İnönü (23 Mart-1 Nisan)", "Kütahya-Eskişehir (10-24 Temmuz)"],
              [(yil(1, 6), yil(1, 10)), (yil(2, 21), yil(3, 12)), (yil(3, 23), yil(4, 1)), (yil(7, 10), yil(7, 24))], AYLAR,
              baslik="1921'de Batı Cephesi'nde gelişmeler"), baz="grafik"))

# 5 · K3 · olumsuz kök · orta
S.append(Q("K3", "orta", "metin",
 "I. İnönü Savaşı'ndan sonra İtilaf devletleri, Sevr Antlaşması'nda bazı değişiklikler yaparak onu Türklere kabul ettirmek amacıyla Şubat 1921'de Londra'da bir konferans topladı. "
 "Konferansa İstanbul Hükûmeti ile birlikte TBMM Hükûmeti de çağrıldı. TBMM heyeti konferansta Misakımillî'yi savundu ve konferans bir sonuç alınamadan dağıldı.\n\n"
 "<b>Bu bilgilere göre Londra Konferansı ile ilgili aşağıdakilerden hangisi söylenemez?</b>",
 ["İtilaf devletleri, TBMM'yi bir konferansta muhatap almıştır.", "İtilaf devletleri, Sevr Antlaşması'ndan tamamen vazgeçmiştir.",
  "TBMM, Misakımillî'yi uluslararası bir ortamda duyurmuştur.", "İtilaf devletleri, I. İnönü'den sonra TBMM'nin gücünü dikkate almıştır."], "B",
 "Londra Konferansı'nda İtilaf devletleri Sevr'i değiştirerek kabul ettirmek istemiş; TBMM ilk kez muhatap alınmıştır.",
 "Metin: 'Sevr'de bazı değişiklikler yaparak kabul ettirmek' → Sevr'den vazgeçilmemiştir.",
 "B söylenemez. Cevap B.",
 {"A": "Söylenebilir: TBMM konferansa çağrılmıştır.", "C": "Söylenebilir: Heyet Misakımillî'yi savunmuştur.",
  "D": "Söylenebilir: Konferans I. İnönü'den sonra ve TBMM'nin de çağrılmasıyla toplanmıştır."},
 kalip="", kok_tipi="olumsuz"))

# 6 · K6 · eşleştirme · kolay
S.append(Q("K6", "kolay", "şema",
 "Yukarıda solda Batı Cephesi'ndeki bazı gelişmeler, sağda bu gelişmelerin birer sonucu verilmiştir.\n\n<b>Gelişmeler ile sonuçlar nasıl eşleştirilmelidir?</b>",
 ["1-c, 2-b, 3-a", "1-a, 2-b, 3-c", "1-b, 2-c, 3-a", "1-c, 2-a, 3-b"], "A",
 "I. İnönü'den sonra Teşkilat-ı Esasiye kabul edildi; Londra'da TBMM muhatap alındı; Kütahya-Eskişehir'den sonra ordu Sakarya'nın doğusuna çekildi.",
 "1 (I. İnönü) → c; 2 (Londra) → b; 3 (Kütahya-Eskişehir) → a.",
 "1-c, 2-b, 3-a. Cevap A.",
 {"B": "Ters eşleştirme: Çekilme bir zafer (I. İnönü) sonucu sanılmış.",
  "C": "Kayma: Muhatap alınma savaşın, anayasa konferansın sonucu sanılmış.",
  "D": "Karışıklık: Londra Konferansı'nın sonucu çekilme sanılmış."},
 kalip="görselli", beceri="eşleştirme", sira_sabit=True,
 gorsel=eslestir(["I. İnönü Savaşı", "Londra Konferansı", "Kütahya-Eskişehir Savaşları"],
                 ["Türk ordusu Sakarya'nın doğusuna çekildi.", "TBMM, İtilaf devletlerince muhatap alındı.", "Teşkilat-ı Esasiye Kanunu kabul edildi."]), baz="ITA832_V17"))

# 7 · K7 · sıralama · orta
S.append(Q("K7", "orta", "şema",
 "Yukarıdaki kartlarda Batı Cephesi'ne ait gelişmeler karışık olarak verilmiştir.\n\n<b>Bu gelişmelerin oluş sırası aşağıdakilerden hangisidir?</b>",
 ["II - III - I - IV", "II - I - III - IV", "III - II - I - IV", "II - III - IV - I"], "A",
 "Düzenli ordu (Kasım 1920) → Londra Konferansı (Şubat-Mart 1921) → II. İnönü (Mart-Nisan 1921) → Sakarya'nın doğusuna çekilme (Temmuz 1921).",
 "II (Kasım 1920), III (Şubat 1921), I (Nisan 1921), IV (Temmuz 1921).",
 "II - III - I - IV. Cevap A.",
 {"B": "Kronoloji: II. İnönü, Londra Konferansı'ndan önce sanılmış.",
  "C": "Kronoloji: Konferans düzenli ordunun kurulmasından önce sanılmış.",
  "D": "Kronoloji: Çekilme II. İnönü'den önce sanılmış."},
 kalip="görselli", beceri="kronoloji", sira_sabit=True,
 gorsel=kartlar(["II. İnönü Savaşı kazanıldı.", "Düzenli ordu kurulmaya başlandı.", "Londra Konferansı toplandı.", "Türk ordusu Sakarya'nın doğusuna çekildi."]), baz="ITA832_V15"))

# 8 · K8 · eksik halka · zor
S.append(Q("K8", "zor", "şema",
 "Yukarıdaki şemada bir gelişmenin nedenleri verilmiş, nedenlerden biri soru işaretiyle boş bırakılmıştır.\n\n<b>Soru işaretli kutuya aşağıdakilerden hangisi yazılabilir?</b>",
 ["Kuvayımilliye birliklerinde disiplin ve düzenin bulunmaması", "Kütahya-Eskişehir Savaşları'nda ordunun geri çekilmesi",
  "İtalyanların Anadolu'dan çekilmeye başlaması", "Teşkilat-ı Esasiye Kanunu'nun kabul edilmesi"], "A",
 "Düzenli ordunun kurulmasının nedenleri: Kuvayımilliye'nin Yunan ilerleyişini durduramaması, disiplinsizlik, tek merkezden yönetilememe.",
 "Sonuç kutusu: 'Düzenli ordunun kurulması' (Kasım 1920). Neden, bu tarihten önce olmalı ve Kuvayımilliye'nin yetersizliğiyle ilgili olmalı.",
 "Disiplin eksikliği. Cevap A.",
 {"B": "Kronoloji: Kütahya-Eskişehir (Temmuz 1921) düzenli ordu kurulduktan sonradır.",
  "C": "Kronoloji: İtalyanların çekilmesi II. İnönü'den (1921) sonradır.",
  "D": "Ters ilişki: Teşkilat-ı Esasiye I. İnönü'den sonra kabul edilmiştir; düzenli ordunun nedeni değildir."},
 kalip="görselli", beceri="neden-sonuç",
 gorsel=akis(["Yunan ordusunun Bursa ve Uşak'a kadar ilerlemesi", "?", "Savunmanın tek merkezden yönetilememesi"], "Düzenli ordunun kurulması"), baz="ITA832_V09"))

# 9 · K9 · D/Y · kolay
S.append(Q("K9", "kolay", "şema",
 "Yukarıdaki kartlarda Batı Cephesi ile ilgili numaralı ifadeler verilmiştir.\n\n<b>İfadeler sırasıyla doğru (D) ya da yanlış (Y) olarak değerlendirildiğinde hangi sıralama elde edilir?</b>",
 ["D - Y - D - Y", "D - D - D - Y", "Y - Y - D - Y", "D - Y - Y - Y"], "A",
 "I. İnönü'de komutan İsmet Bey'dir; Londra'ya İstanbul Hükûmeti de çağrılmıştır; II. İnönü'den sonra İtalyanlar çekilmeye başlamıştır; Kütahya-Eskişehir yenilgiyle sonuçlanmıştır.",
 "1 D · 2 Y (İstanbul Hükûmeti de çağrıldı) · 3 D · 4 Y (yenilgi).",
 "D - Y - D - Y. Cevap A.",
 {"B": "Hatalı değerlendirme: Londra'ya yalnız TBMM'nin çağrıldığı doğru sanılmış.",
  "C": "Hatalı değerlendirme: I. İnönü'deki komutan bilgisi yanlış sanılmış.",
  "D": "Hatalı değerlendirme: İtalyanların çekilmesi yanlış sanılmış."},
 kalip="görselli", beceri="doğru-yanlış", sira_sabit=True,
 gorsel=kartlar(["I. İnönü Savaşı'nda Batı Cephesi komutanı İsmet Bey'dir.", "Londra Konferansı'na yalnızca TBMM temsilcileri çağrılmıştır.",
                  "II. İnönü'den sonra İtalyanlar Anadolu'dan çekilmeye başlamıştır.", "Kütahya-Eskişehir Savaşları'nı Türk ordusu kazanmıştır."],
                 etiketler=["1", "2", "3", "4"], fs=36), baz="ITA832_V15"))

# 10 · K10 · hata bulma · orta
S.append(Q("K10", "orta", "şema",
 "Yukarıdaki defter sayfasında bir öğrencinin I. İnönü Savaşı ile ilgili notları verilmiştir.\n\n<b>Numaralanmış notlardan hangisi hatalıdır?</b>",
 ["I", "II", "III", "IV"], "D",
 "I. İnönü Ocak 1921'de yapılmış, düzenli ordunun ilk zaferi olmuş, ardından Teşkilat-ı Esasiye kabul edilmiştir. Yunan ordusu İzmir'e çekilmemiş, yalnız saldırısı durdurulmuştur.",
 "IV: 'Yunan ordusu İzmir'e kadar geri çekildi' — I. İnönü'de yalnız Yunan ilerleyişi durdurulmuştur.",
 "IV hatalı. Cevap D.",
 {"A": "Doğru bilgi: Savaş 6-10 Ocak 1921'de yapılmıştır.", "B": "Doğru bilgi: Düzenli ordunun ilk zaferidir.",
  "C": "Doğru bilgi: Teşkilat-ı Esasiye 20 Ocak 1921'de kabul edilmiştir."},
 kalip="görselli", beceri="hata bulma", sira_sabit=True,
 gorsel=notlar("I. İnönü Savaşı", ["Ocak 1921'de yapıldı.", "Düzenli ordunun kazandığı ilk zaferdir.",
                                   "Savaştan sonra Teşkilat-ı Esasiye Kanunu kabul edildi.", "Bu zaferle Yunan ordusu İzmir'e kadar geri çekildi."]), baz="notlar"))

# 11 · K12 · ağaç · zor
S.append(Q("K12", "zor", "şema",
 "Yukarıdaki tanılayıcı ağaçta öğrenci, en üstteki yargıdan başlayarak her yargıyı doğru (D) ya da yanlış (Y) olarak değerlendirmekte ve ilgili oku izleyerek "
 "numaralı çıkışlardan birine ulaşmaktadır.\n\n<b>Bütün yargıları doğru değerlendiren bir öğrenci kaç numaralı çıkışa ulaşır?</b>",
 ["1", "3", "4", "6"], "B",
 "II. İnönü'den sonra Mustafa Kemal İsmet Paşa'yı kutlamıştır. Londra Konferansı II. İnönü'den önce toplanmıştır. Kütahya-Eskişehir'den sonra ordu Sakarya'nın doğusuna çekilmiştir.",
 "Kök D → sol kutu 'Londra Konferansı II. İnönü'den sonra toplandı.' Y → b kutusu 'Ordu 1921 yazında Sakarya'nın doğusuna çekildi.' D → 3.",
 "3 numaralı çıkış. Cevap B.",
 {"A": "Kronoloji: Londra Konferansı II. İnönü'den sonra sanılmış.",
  "C": "Hatalı değerlendirme: Sakarya'nın doğusuna çekilme bilgisi yanlış sanılmış.",
  "D": "Hatalı başlangıç: Kökteki kutlama bilgisi yanlış sanılmış."},
 kalip="görselli", beceri="doğru-yanlış", sira_sabit=True,
 gorsel=agac("II. İnönü zaferinden sonra Mustafa Kemal, İsmet Paşa'yı bir telgrafla kutlamıştır.",
             ["Londra Konferansı II. İnönü'den sonra toplanmıştır.", "İsmet Paşa, Doğu Cephesi komutanıdır."],
             ["Londra'da Sevr Antlaşması kaldırılmıştır.", "Ordu 1921 yazında Sakarya'nın doğusuna çekildi.",
              "Düzenli ordu 1922'de kurulmuştur.", "Kuvayımilliye Yunan ordusunu İzmir'de durdurmuştur."]), baz="ITA832_V16"))

# 12 · K13 · görüş · orta
S.append(Q("K13", "orta", "şema",
 "Yukarıdaki balonlarda üç öğrencinin, Kütahya-Eskişehir Savaşları'ndan sonra Türk ordusunun Sakarya Nehri'nin doğusuna çekilmesiyle ilgili görüşleri verilmiştir.\n\n"
 "<b>Hangi öğrencilerin görüşü doğrudur?</b>",
 ["Yalnız Zeynep", "Zeynep ve Defne", "Defne ve Emre", "Zeynep, Defne ve Emre"], "B",
 "Çekilme orduya toparlanma zamanı kazandırmış, Yunan ordusunun ikmal hatlarını uzatmıştır; Ankara düşmana bırakılmamıştır.",
 "Zeynep: zaman kazanma (D). Defne: ikmal hattının uzaması (D). Emre: Ankara bırakıldı (Y) — Sakarya'da savunma yapılmıştır.",
 "Zeynep ve Defne. Cevap B.",
 {"A": "Eksik değerlendirme: İkmal hattının uzaması da çekilmenin amacıdır.",
  "C": "Hatalı değerlendirme: Ankara düşmana bırakılmamış, Sakarya'da savunulmuştur.",
  "D": "Hatalı değerlendirme: Emre'nin görüşü doğru sanılmış."},
 kalip="görselli", beceri="görüş değerlendirme", sira_sabit=True,
 gorsel=ogrenciler(["zeynep", "defne", "emre"], ["Çekilme, ordunun toparlanması için zaman kazandırdı.",
                                                 "Çekilme, Yunan ordusunun ikmal yollarını uzattı.", "Çekilme kararıyla Ankara düşmana bırakıldı."], fs=36), baz="ITA832_V13"))

# 13 · Tip3c · ek bilgi · zor
S.append(Q("Tip3c", "zor", "metin",
 "Mustafa Kemal, Londra Konferansı'na TBMM heyeti gönderilmesini kabul etti. Bir öğrenci bu kararı şöyle yorumladı: "
 "“Mustafa Kemal konferanstan olumlu bir sonuç beklemiyordu; ama TBMM'nin barıştan yana olduğunu dünyaya göstermek istedi.”\n\n"
 "<b>Öğrencinin bu yoruma ulaşabilmesi için aşağıdakilerden hangisini bilmesi gerekir?</b>",
 ["İtilaf devletlerinin Sevr Antlaşması'ndan vazgeçmeye niyetli olmadığını", "Konferansın İngiltere'nin başkentinde toplandığını",
  "TBMM heyetinin başkanının Bekir Sami Bey olduğunu", "Konferansın Şubat 1921'de başladığını"], "A",
 "İtilaf devletleri Sevr'i küçük değişikliklerle kabul ettirmek istiyordu; TBMM bunu kabul etmeyecekti. Katılım, barış yanlısı görünme ve Misakımillî'yi duyurma amaçlıydı.",
 "Yorumun ilk kısmı ('olumlu sonuç beklemiyordu') ancak İtilaf devletlerinin Sevr'den vazgeçmeyeceği bilinirse desteklenir.",
 "Cevap A.",
 {"B": "Doğru ama ilgisiz: Konferansın yeri sonuç beklentisini açıklamaz.",
  "C": "Doğru ama ilgisiz: Heyet başkanının adı yorumu desteklemez.",
  "D": "Doğru ama ilgisiz: Tarih bilgisi sonuç beklentisiyle ilgili değildir."},
 kalip="bağlam", beceri="ek bilgi belirleme", baglam=True))

# 14 · S1 · belge (telgraf) · orta
S.append(Q("S1", "orta", "belge",
 "Yukarıdaki telgraf, II. İnönü Savaşı'nın kazanılması üzerine Mustafa Kemal tarafından Batı Cephesi Komutanı İsmet Paşa'ya gönderilmiştir.\n\n"
 "<b>Telgrafın son cümlesinde vurgulanan düşünce aşağıdakilerden hangisidir?</b>",
 ["Kazanılan zaferin, uzun süredir yaşanan yenilgilerin yarattığı kötü gidişi tersine çevirdiği", "Yunan ordusunun Anadolu'dan tamamen çıkarıldığı",
  "Zaferin İtilaf devletlerinin desteğiyle kazanıldığı", "Savaşın Doğu Cephesi'nin kapanmasını sağladığı"], "A",
 "Makûs talih: kötü kader. Balkan Savaşları ve I. Dünya Savaşı'ndan beri süren yenilgiler zincirinin kırıldığı vurgulanır.",
 "Telgraf: 'yalnız düşmanı değil, milletin makûs talihini de yendiniz.'",
 "Kötü gidişin tersine dönmesi. Cevap A.",
 {"B": "Aşırı genelleme: Yunan ordusu Büyük Taarruz'a kadar Anadolu'da kalmıştır.",
  "C": "Ters ilişki: İtilaf devletleri Yunanistan'ı desteklemiştir.",
  "D": "Karıştırılan cephe: Doğu Cephesi Gümrü ile kapanmıştır."},
 kalip="görselli", beceri="belge yorumlama",
 gorsel=belge_("telgraf", ["ANKARA · 1 NİSAN 1921", "BATI CEPHESİ KOMUTANI İSMET PAŞA'YA", "Düşman ordusu ağır kayıplarla geri çekilmiştir.",
                           "Ordumuzun kahramanlığını kutlarım.", "Siz orada yalnız düşmanı değil,", "milletin makûs talihini de yendiniz.", "TBMM BAŞKANI MUSTAFA KEMAL"], fs=34), baz="telgraf"))

# 15 · K5 · çok sütunlu · kolay
S.append(Q("K5", "kolay", "metin",
 "Batı Cephesi'nde yapılan I. ve II. İnönü savaşlarından sonra TBMM'nin iç ve dış politikasında önemli gelişmeler yaşanmıştır.\n\n"
 "<b>I. İnönü ve II. İnönü savaşlarından sonra yaşanan gelişmeler aşağıdakilerin hangisinde doğru verilmiştir?</b>",
 ["I. İnönü sonrası: Teşkilat-ı Esasiye Kanunu kabul edildi. — II. İnönü sonrası: İtalyanlar Anadolu'dan çekilmeye başladı.",
  "I. İnönü sonrası: İtalyanlar Anadolu'dan çekilmeye başladı. — II. İnönü sonrası: Teşkilat-ı Esasiye Kanunu kabul edildi.",
  "I. İnönü sonrası: Mudanya Ateşkesi imzalandı. — II. İnönü sonrası: Londra Konferansı toplandı.",
  "I. İnönü sonrası: Ordu Sakarya'nın doğusuna çekildi. — II. İnönü sonrası: Gümrü Antlaşması imzalandı."], "A",
 "I. İnönü → Teşkilat-ı Esasiye (Ocak 1921), Londra Konferansı. II. İnönü → İtalyanların çekilmesi, İtilaf devletlerinin tarafsızlık açıklaması.",
 "Sütunlar ayrı ayrı denetlenir: I. İnönü sütununda anayasa, II. İnönü sütununda İtalyanların çekilmesi.",
 "Cevap A.",
 {"B": "Yer değiştirme: İki savaşın sonuçları karıştırılmış.",
  "C": "Kronoloji: Mudanya 1922'dedir; Londra Konferansı I. İnönü'nün sonucudur.",
  "D": "Kronoloji ve cephe: Çekilme Kütahya-Eskişehir'den sonradır; Gümrü Doğu Cephesi'ne aittir."},
 kalip="uzun şıklı", beceri="karşılaştırma", uzun=True))

set_yaz(K, 1, S)
