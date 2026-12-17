from o832 import *
S = []
def yil(a, g): return 1921 + (sum([31, 28, 31, 30, 31, 30, 31][:a - 1]) + g) / 365

# 1 · H1 · harita (olumsuz) · orta
S.append(Q("H1", "orta", "şema",
 "Yunan ordusu 1920 yazında İngiltere'nin onayıyla genel bir saldırı başlattı. Amaç, Sevr Antlaşması'nı Türklere zorla kabul ettirmekti.\n\n"
 "<b>Yukarıdaki haritada numaralandırılan yerlerden hangisi bu saldırı sırasında işgal edilmemiştir?</b>",
 ["I", "II", "III", "IV"], "D",
 "1920 yazında Doğu Trakya (Edirne), Bursa, Balıkesir ve Uşak işgal edildi. Afyon, Temmuz 1921'deki Kütahya-Eskişehir Savaşları'ndan sonra işgal edilmiştir.",
 "I Edirne (Temmuz 1920), II Bursa (Temmuz 1920), III Uşak (Ağustos 1920 sonu) işgal edildi; IV Afyon 1921'e kadar Türk ordusunun elindeydi.",
 "IV. Cevap D.",
 {"A": "Eksik bilgi: Yunan ordusunun 1920 yazında Doğu Trakya'yı da işgal ettiği bilinmiyor.", "B": "Hatalı bilgi: Bursa Temmuz 1920'de işgal edilmiştir.",
  "C": "Hatalı bilgi: Uşak 1920 yazındaki saldırıda işgal edilmiştir."},
 kalip="görselli", beceri="harita okuma", kok_tipi="olumsuz", sira_sabit=True,
 gorsel=bati([("I", S_["Edirne"], "Edirne"), ("II", S_["Bursa"], "Bursa"), ("III", USAK, "Uşak"), ("IV", S_["Afyon"], "Afyon")]), baz="harita:bati"))

# 2 · K1 · öncüllü · zor
S.append(Q("K1", "zor", "metin",
 "Londra Konferansı'nın açılışında İstanbul Hükûmeti heyetinin başkanı Tevfik Paşa, söz alarak konuşma hakkını TBMM heyetine bıraktı. "
 "TBMM heyeti konferansta Misakımillî'yi esas alan görüşlerini anlattı.\n\n"
 "Bu bilgilere göre,\nI. Türk milletinin gerçek temsilcisinin TBMM olduğu uluslararası bir ortamda ortaya çıkmıştır.\n"
 "II. İstanbul Hükûmeti konferansta Sevr Antlaşması'nın uygulanmasını savunmuştur.\n"
 "III. Konferans, Türk tarafının bütün isteklerinin kabul edilmesiyle sona ermiştir.\n\n<b>yargılarından hangilerine ulaşılabilir?</b>",
 ["Yalnız I", "I ve II", "I ve III", "II ve III"], "A",
 "Tevfik Paşa'nın sözü TBMM heyetine bırakması, millî iradenin TBMM'de olduğunu göstermiştir. Konferans sonuçsuz dağılmıştır.",
 "I: Söz hakkının bırakılması. II: İstanbul heyeti Sevr'i savunmamış, sözü bırakmıştır. III: Konferans sonuçsuz kalmıştır.",
 "Yalnız I. Cevap A.",
 {"B": "Ters çıkarım: İstanbul heyeti sözü TBMM'ye bırakmıştır; Sevr'i savunduğuna dair bilgi yok.",
  "C": "Kronoloji/bilgi: Konferans bir sonuç alınamadan dağılmıştır.",
  "D": "Desteklenmeyen iki yargı seçilmiş."},
 kalip="öncüllü", kok_tipi="öncüllü"))

# 3 · K2 · sahne · kolay
S.append(Q("K2", "kolay", "resim",
 "Yukarıdaki görselde, Temmuz 1921'de Kütahya-Eskişehir Savaşları'ndan sonra Sakarya Nehri'nin doğusuna çekilen Türk birlikleri canlandırılmıştır. "
 "Bu çekilme kararını Mustafa Kemal vermişti.\n\n<b>Bu kararın TBMM'deki etkisi aşağıdakilerden hangisidir?</b>",
 ["Bazı milletvekillerinin Mustafa Kemal'i eleştirmesi", "Saltanatın kaldırılması",
  "Teşkilat-ı Esasiye Kanunu'nun kabul edilmesi", "TBMM'nin Londra Konferansı'na heyet göndermesi"], "A",
 "Geri çekilme TBMM'de tepkiyle karşılanmış, Mustafa Kemal eleştirilmiş; ardından ordunun başına geçmesi istenmiştir.",
 "Görsel: doğu yönünde (ok) çekilen askerler ve kağnılar, Temmuz 1921.",
 "Cevap A.",
 {"B": "Kronoloji: Saltanat 1 Kasım 1922'de kaldırılmıştır.", "C": "Kronoloji: Teşkilat-ı Esasiye Ocak 1921'dedir.",
  "D": "Kronoloji: Londra Konferansı Şubat-Mart 1921'dedir."},
 kalip="görselli", beceri="görsel yorumlama",
 gorsel=sahne("ITA.8.3.2", "yuruyus", yazilar=[((60, 40, 560, 90), "Temmuz 1921 · doğuya", 40)]), baz="ITA832_V05"))

# 4 · K3 · olumsuz · orta
S.append(Q("K3", "orta", "metin",
 "Mondros'tan sonra işgallere karşı bölgesel olarak kurulan Kuvayımilliye birlikleri, Batı Anadolu'da Yunan ordusuna karşı ilk direnişi gösterdi.\n\n"
 "<b>Aşağıdakilerden hangisi Kuvayımilliye birliklerinin olumlu yönlerinden biri değildir?</b>",
 ["Halkın işgale karşı kendiliğinden örgütlenmesini sağlaması", "Düzenli ordu kurulana kadar düşmanı oyalayarak zaman kazandırması",
  "Yunan ilerleyişini bazı bölgelerde yavaşlatması", "Tek merkezden yönetilen disiplinli bir güç olarak hareket etmesi"], "D",
 "Kuvayımilliye birlikleri bölgesel ve dağınıktı; tek merkezden yönetilememesi en önemli zayıflığıydı.",
 "A, B, C olumlu yönlerdir. D, Kuvayımilliye'nin tam tersine sahip olmadığı bir özelliktir.",
 "D. Cevap D.",
 {"A": "Olumlu yön: Halk kendi imkânlarıyla direniş örgütlemiştir.", "B": "Olumlu yön: Zaman kazandırmıştır.",
  "C": "Olumlu yön: Bazı bölgelerde Yunan ilerleyişini yavaşlatmıştır."},
 kalip="uzun şıklı", kok_tipi="olumsuz", uzun=True))

# 5 · K4 · grafik (tarih karşılaştırma) · orta
S.append(Q("K4", "orta", "grafik",
 "Yukarıdaki zaman çubuklarında 1921 yılının ilk aylarındaki bazı gelişmeler gösterilmiştir.\n\n<b>Grafiğe göre aşağıdakilerden hangisi doğrudur?</b>",
 ["Afganistan ile dostluk antlaşması, Londra Konferansı sürerken imzalanmıştır.", "II. İnönü Savaşı, Londra Konferansı'ndan önce başlamıştır.",
  "İstiklal Marşı, II. İnönü Savaşı'ndan sonra kabul edilmiştir.", "Londra Konferansı yaklaşık iki ay sürmüştür."], "A",
 "Afganistan Antlaşması 1 Mart 1921'de, Londra Konferansı sürerken (21 Şubat-12 Mart) imzalanmıştır.",
 "Afganistan çubuğu (1 Mart), Londra çubuğunun (21 Şubat-12 Mart) içinde kalıyor.",
 "Cevap A.",
 {"B": "Grafik okuma: II. İnönü çubuğu Londra çubuğundan sonra başlıyor.", "C": "Grafik okuma: İstiklal Marşı (12 Mart) II. İnönü'den (23 Mart) öncedir.",
  "D": "Süre hesabı: Konferans yaklaşık üç hafta sürmüştür."},
 kalip="grafikli", beceri="grafik okuma",
 gorsel=gantt(["Londra Konferansı", "Afganistan ile antlaşma (1 Mart)", "İstiklal Marşı'nın kabulü (12 Mart)", "II. İnönü Savaşı"],
              [(yil(2, 21), yil(3, 12)), (yil(3, 1), yil(3, 2.5)), (yil(3, 12), yil(3, 13.5)), (yil(3, 23), yil(4, 1))],
              [(yil(2, 1), "1 Şub"), (yil(2, 15), "15 Şub"), (yil(3, 1), "1 Mar"), (yil(3, 15), "15 Mar"), (yil(4, 1), "1 Nis"), (yil(4, 15), "15 Nis")],
              baslik="1921 başında gelişmeler"), baz="grafik"))

# 6 · K6 · eşleştirme · kolay
S.append(Q("K6", "kolay", "şema",
 "Yukarıda solda Batı Cephesi'ndeki savaşlar, sağda tarihler verilmiştir. Sağdaki tarihlerden biri açıkta kalacaktır.\n\n<b>Savaşlar ile tarihler nasıl eşleştirilmelidir?</b>",
 ["1-b, 2-d, 3-a", "1-a, 2-b, 3-d", "1-b, 2-a, 3-d", "1-d, 2-b, 3-c"], "A",
 "I. İnönü Ocak 1921, II. İnönü Mart-Nisan 1921, Kütahya-Eskişehir Temmuz 1921'dedir.",
 "1 → b (Ocak 1921) · 2 → d (Mart-Nisan 1921) · 3 → a (Temmuz 1921) · c (Ağustos 1922) açıkta.",
 "Cevap A.",
 {"B": "Kronoloji: I. İnönü Temmuz 1921'e, Kütahya-Eskişehir Mart-Nisan 1921'e konmuş.", "C": "Kayma: II. ve son savaşın tarihleri yer değiştirmiş.",
  "D": "Kronoloji: Ağustos 1922 Büyük Taarruz'un tarihidir."},
 kalip="görselli", beceri="eşleştirme", sira_sabit=True,
 gorsel=eslestir(["I. İnönü Savaşı", "II. İnönü Savaşı", "Kütahya-Eskişehir Savaşları"], ["Temmuz 1921", "Ocak 1921", "Ağustos 1922", "Mart-Nisan 1921"]), baz="ITA832_V17"))

# 7 · K7 · sıralama (neden-sonuç zinciri) · orta
S.append(Q("K7", "orta", "metin",
 "I. Türk ordusu Sakarya Nehri'nin doğusuna çekildi.\nII. Yunan ordusu Eskişehir, Kütahya ve Afyon'u ele geçirdi.\n"
 "III. Yunan ordusu Temmuz 1921'de güçlü bir saldırı başlattı.\nIV. TBMM'de Mustafa Kemal'e yönelik eleştiriler arttı.\n\n"
 "<b>Yukarıdaki gelişmelerin neden-sonuç ilişkisine göre doğru sıralanışı aşağıdakilerden hangisidir?</b>",
 ["III - II - I - IV", "II - III - I - IV", "III - I - II - IV", "IV - III - II - I"], "A",
 "Yunan saldırısı → şehirlerin kaybı → Sakarya'nın doğusuna çekilme → TBMM'de eleştiriler.",
 "Zincirin başı saldırıdır (III); sonucu şehirlerin kaybı (II); bu yenilgi çekilmeyi (I), çekilme de eleştirileri (IV) doğurmuştur.",
 "Cevap A.",
 {"B": "Neden-sonuç: Şehirlerin kaybı saldırıdan önce olamaz.", "C": "Neden-sonuç: Çekilme, şehirlerin kaybından sonra gelmiştir.",
  "D": "Ters zincir: Eleştiriler zincirin sonucudur, başlangıcı değil."},
 kalip="", beceri="neden-sonuç", sira_sabit=True))

# 8 · K8 · eksik halka (zaman) · kolay
S.append(Q("K8", "kolay", "şema",
 "Yukarıdaki zaman şeridinde Batı Cephesi'ne ait gelişmeler sırasıyla verilmiş, biri boş bırakılmıştır.\n\n<b>Boş bırakılan yere aşağıdakilerden hangisi yazılmalıdır?</b>",
 ["Londra Konferansı", "Mudanya Ateşkes Antlaşması", "Büyük Taarruz", "Sakarya Meydan Muharebesi"], "A",
 "I. İnönü (Ocak 1921) ile II. İnönü (Mart-Nisan 1921) arasında Londra Konferansı (Şubat-Mart 1921) toplanmıştır.",
 "Boşluk Ocak 1921 ile Mart 1921 arasında: Şubat 1921.",
 "Cevap A.",
 {"B": "Kronoloji: Mudanya Ekim 1922'dedir.", "C": "Kronoloji: Büyük Taarruz Ağustos 1922'dedir.", "D": "Kronoloji: Sakarya Ağustos-Eylül 1921'dedir."},
 kalip="görselli", beceri="kronoloji",
 gorsel=zaman(["Kasım 1920\nDüzenli ordu", "Ocak 1921\nI. İnönü", "Şubat 1921\n?", "Mart-Nisan 1921\nII. İnönü", "Temmuz 1921\nKütahya-Eskişehir"], isaretli=2), baz="ITA832_V18"))

# 9 · K9 · D/Y · orta
S.append(Q("K9", "orta", "şema",
 "Yukarıdaki not kâğıdında Londra Konferansı ile ilgili ifadeler verilmiştir.\n\n<b>İfadeler sırasıyla doğru (D) ya da yanlış (Y) olarak değerlendirildiğinde hangi sıralama elde edilir?</b>",
 ["D - D - Y - Y", "D - Y - D - Y", "D - D - D - Y", "Y - D - Y - Y"], "A",
 "Konferans Şubat-Mart 1921'de toplandı; İstanbul Hükûmeti de davet edildi. TBMM heyetinin başkanı Bekir Sami Bey'di; konferans sonuçsuz kaldı.",
 "I D · II D · III Y (başkan Bekir Sami Bey) · IV Y (barış sağlanmadı, II. İnönü izledi).",
 "D - D - Y - Y. Cevap A.",
 {"B": "Hatalı değerlendirme: İstanbul Hükûmeti'nin davet edildiği yanlış, heyet başkanı bilgisi doğru sanılmış.",
  "C": "Hatalı değerlendirme: Heyet başkanının İsmet Paşa olduğu doğru sanılmış.",
  "D": "Hatalı değerlendirme: Konferansın tarihi yanlış sanılmış."},
 kalip="görselli", beceri="doğru-yanlış", sira_sabit=True,
 gorsel=notlar("Londra Konferansı", ["Şubat-Mart 1921'de toplandı.", "İstanbul Hükûmeti de konferansa davet edildi.",
                                     "TBMM heyetine İsmet Paşa başkanlık etti.", "Konferans sonunda Türk-Yunan barışı sağlandı."]), baz="notlar"))

# 10 · K12 · ağaç · zor
S.append(Q("K12", "zor", "şema",
 "Yukarıdaki tanılayıcı ağaçta öğrenci, en üstteki yargıdan başlayarak her yargıyı doğru (D) ya da yanlış (Y) olarak değerlendirmekte ve ilgili oku izleyerek "
 "numaralı çıkışlardan birine ulaşmaktadır.\n\n<b>Bütün yargıları doğru değerlendiren bir öğrenci kaç numaralı çıkışa ulaşır?</b>",
 ["1", "2", "3", "5"], "B",
 "Düzenli ordu Kasım 1920'den itibaren kurulmuş; I. İnönü'de düzenli ordu savaşmıştır; Yunan ordusu I. İnönü'de Ankara'ya ulaşamamıştır.",
 "Kök D → sol kutu 'I. İnönü'de düzenli ordu savaştı.' D → a kutusu 'I. İnönü'de Yunan ordusu Ankara'ya ulaştı.' Y → 2.",
 "2 numaralı çıkış. Cevap B.",
 {"A": "Hatalı değerlendirme: Yunan ordusunun Ankara'ya ulaştığı doğru sanılmış.",
  "C": "Hatalı değerlendirme: I. İnönü'de düzenli ordunun savaştığı yanlış sanılmış.",
  "D": "Hatalı başlangıç: Düzenli ordunun kuruluş bilgisi yanlış sanılmış."},
 kalip="görselli", beceri="doğru-yanlış", sira_sabit=True,
 gorsel=agac("TBMM, Kasım 1920'den itibaren düzenli ordu kurmaya başlamıştır.",
             ["I. İnönü'de düzenli ordu savaşmıştır.", "Çerkez Ethem düzenli orduya katılmıştır."],
             ["I. İnönü'de Yunan ordusu Ankara'ya ulaşmıştır.", "Kuvayımilliye Yunan ordusunu İzmir'de yenmiştir.",
              "Batı Cephesi ikiye ayrılmıştır.", "Düzenli ordu Ermenilere karşı kurulmuştur."]), baz="ITA832_V16"))

# 11 · K13 · görüş · kolay
S.append(Q("K13", "kolay", "şema",
 "Yukarıdaki balonlarda üç öğrencinin Londra Konferansı ile ilgili görüşleri verilmiştir.\n\n<b>Hangi öğrencilerin görüşü doğrudur?</b>",
 ["Zeynep ve Emre", "Yalnız Zeynep", "Defne ve Emre", "Zeynep, Defne ve Emre"], "A",
 "TBMM konferansta Misakımillî'yi duyurmuş, barıştan yana olduğunu göstermiştir. Bekir Sami Bey'in imzaladığı antlaşmaları TBMM Misakımillî'ye aykırı bularak onaylamamıştır.",
 "Zeynep (D) · Defne (Y: TBMM onaylamadı) · Emre (D).",
 "Zeynep ve Emre. Cevap A.",
 {"B": "Eksik değerlendirme: Emre'nin görüşü de doğrudur.", "C": "Hatalı değerlendirme: Defne'nin görüşü yanlıştır.",
  "D": "Hatalı değerlendirme: TBMM, Bekir Sami Bey'in antlaşmalarını onaylamamıştır."},
 kalip="görselli", beceri="görüş değerlendirme", sira_sabit=True,
 gorsel=ogrenciler(["zeynep", "defne", "emre"], ["TBMM konferansta Misakımillî'yi dünyaya duyurdu.",
                                                 "Bekir Sami Bey'in konferansta imzaladığı antlaşmaları TBMM onayladı.", "Konferansa katılmak TBMM'nin barıştan yana olduğunu gösterdi."], fs=34), baz="ITA832_V13"))

# 12 · Tip3c · ek bilgi · zor
S.append(Q("Tip3c", "zor", "metin",
 "Kütahya-Eskişehir Savaşları'ndan sonra Yunan ordusu Ankara'ya doğru ilerlemeyi hedefledi. Bir öğrenci şu yorumu yaptı: "
 "“Yunan ordusu Ankara'yı alsaydı Millî Mücadele'nin yönetim merkezi ortadan kalkabilirdi.”\n\n"
 "<b>Öğrencinin bu yoruma ulaşabilmesi için aşağıdakilerden hangisini bilmesi gerekir?</b>",
 ["TBMM'nin Ankara'da toplandığını ve mücadeleyi buradan yönettiğini", "Yunan Kralı'nın Kütahya-Eskişehir sırasında cepheye geldiğini",
  "Eskişehir'in önemli bir demiryolu kavşağı olduğunu", "Afyon'un Kütahya-Eskişehir Savaşları'nda kaybedildiğini"], "A",
 "Ankara, TBMM'nin bulunduğu yer olarak Millî Mücadele'nin yönetim merkeziydi.",
 "Yorum 'yönetim merkezi' kavramına dayanıyor; bunun için Ankara'nın TBMM'nin merkezi olduğu bilinmeli.",
 "Cevap A.",
 {"B": "Doğru ama ilgisiz: Kralın cepheye gelmesi Ankara'nın önemini açıklamaz.",
  "C": "Doğru ama ilgisiz: Eskişehir'in önemi Ankara'nın yönetim merkezi olmasıyla ilgili değildir.",
  "D": "Doğru ama ilgisiz: Afyon'un kaybı yorumu desteklemez."},
 kalip="bağlam", beceri="ek bilgi belirleme", baglam=True))

# 13 · Tip3k · kanıt · orta
S.append(Q("Tip3k", "orta", "metin",
 "Bir öğrenci araştırma ödevinde şu sonuca ulaşmıştır: “Düzenli ordu, Yunan ilerleyişine karşı Kuvayımilliye birliklerinden daha etkili bir savunma yapmıştır.”\n\n"
 "<b>Aşağıdakilerden hangisi öğrencinin bu sonucunu destekleyen bir kanıttır?</b>",
 ["Düzenli ordunun Yunan saldırısını İnönü'de iki kez durdurması", "Kuvayımilliye birliklerinin halkın desteğini alması",
  "Londra Konferansı'nın bir sonuç alınamadan dağılması", "Teşkilat-ı Esasiye Kanunu'nun kabul edilmesi"], "A",
 "1920 yazında Kuvayımilliye Yunan ilerleyişini durduramamış; düzenli ordu I. ve II. İnönü'de Yunan saldırılarını durdurmuştur.",
 "Sonuç bir karşılaştırma içeriyor: Kanıt düzenli ordunun askerî başarısını göstermelidir.",
 "Cevap A.",
 {"B": "Ters yön: Halk desteği Kuvayımilliye'nin güçlü yanıdır; düzenli ordunun üstünlüğünü göstermez.",
  "C": "İlgisiz: Diplomatik bir gelişmedir.", "D": "İlgisiz: Hukuki bir düzenlemedir."},
 kalip="", beceri="kanıt değerlendirme"))

# 14 · S1 · belge · kolay
S.append(Q("S1", "kolay", "belge",
 "Yukarıdaki belge, Kütahya-Eskişehir Savaşları'ndan sonra TBMM'de yapılan bir oturumdaki konuşmalardan sadeleştirilerek hazırlanmış temsilî bir metindir.\n\n"
 "<b>Belgeden aşağıdakilerden hangisi çıkarılabilir?</b>",
 ["TBMM'de ordu ile ilgili kararların açıkça tartışılabildiği", "TBMM'nin savaşı sona erdirmeye karar verdiği",
  "Yunan ordusunun Ankara'yı ele geçirdiği", "Milletvekillerinin Londra Konferansı'na katılmak istediği"], "A",
 "Kütahya-Eskişehir yenilgisinden sonra TBMM'de çekilme kararı sorgulanmıştır; bu, meclisin denetim işlevini gösterir.",
 "Belgede milletvekilleri 'Ordu neden geri çekildi?' diye soruyor.",
 "Cevap A.",
 {"B": "Belgede yok: Savaşı bitirme kararı söz konusu değildir.", "C": "Tarihî hata: Ankara düşmemiştir.",
  "D": "Kronoloji: Londra Konferansı bu tarihten aylar önce sona ermişti."},
 kalip="görselli", beceri="belge yorumlama",
 gorsel=belge_("eski", ["Bir milletvekili: “Ordumuz Eskişehir'i neden bıraktı? Bu geri çekilmenin sorumlusu kimdir? Meclis bunu bilmek ister!” "
                        "Bir başka milletvekili: “Ordunun kurtulması her şeyden önemlidir; ama Meclise hesap verilmelidir.”"], fs=34), baz="belge:eski"))

# 15 · S2 · analoji · zor
S.append(Q("S2", "zor", "metin",
 "Bir şehirde yangınlara, mahallelerde kendiliğinden kurulan gönüllü ekipler müdahale ediyordu. Ekipler cesurdu ama birbirinden habersiz hareket ediyor, büyük yangınlarda yetersiz kalıyordu. "
 "Belediye, bu ekipleri tek merkezden yönetilen, eğitimli bir itfaiye teşkilatında birleştirdi.\n\n"
 "<b>Bu durum, Millî Mücadele'deki aşağıdaki gelişmelerden hangisine en çok benzemektedir?</b>",
 ["Kuvayımilliye birliklerinin düzenli ordu içinde toplanması", "Londra Konferansı'na TBMM heyetinin gönderilmesi",
  "Ordunun Sakarya Nehri'nin doğusuna çekilmesi", "Teşkilat-ı Esasiye Kanunu'nun kabul edilmesi"], "A",
 "Dağınık, bölgesel Kuvayımilliye birlikleri, Kasım 1920'den itibaren tek komuta altındaki düzenli orduda birleştirilmiştir.",
 "Ortak öğeler: Gönüllü, dağınık ekipler → yetersizlik → tek merkezli, disiplinli teşkilat.",
 "Cevap A.",
 {"B": "Yüzeysel benzerlik: Diplomatik bir adımdır.", "C": "Benzerlik yok: Askerî bir geri çekilmedir.",
  "D": "Yanıltıcı benzerlik: Teşkilat-ı Esasiye devlet düzenini kurar ama dağınık birliklerin birleştirilmesi değildir."},
 kalip="", beceri="analoji"))

set_yaz(K, 3, S)
