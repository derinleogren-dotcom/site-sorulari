from o832 import *
S = []

# 1 · H1 · harita · kolay
S.append(Q("H1", "kolay", "şema",
 "Yukarıdaki haritada Yunan ordusunun Ocak 1921'deki ilerleyişi kesikli okla gösterilmiştir. Yunan ordusu I numaralı yerden ilerlemiş, II numaralı yerde durdurularak geri çekilmek zorunda kalmıştır.\n\n"
 "<b>Haritada gösterilen ilerleyişin sonunda yapılan savaş aşağıdakilerden hangisidir?</b>",
 ["I. İnönü Savaşı", "Kütahya-Eskişehir Savaşları", "Sakarya Meydan Muharebesi", "Gediz baskını"], "A",
 "Ocak 1921'de Bursa'dan ilerleyen Yunan ordusu İnönü'de durdurulmuştur: I. İnönü Savaşı.",
 "Ok I'den (Bursa) II'ye (İnönü) uzanıyor; tarih Ocak 1921; ordu durdurulmuş.",
 "Cevap A.",
 {"B": "Kronoloji ve sonuç: Kütahya-Eskişehir Temmuz 1921'dedir ve Türk ordusu yenilmiştir.", "C": "Kronoloji: Sakarya Ağustos 1921'dedir; ok Sakarya'ya ulaşmıyor.",
  "D": "Kronoloji: Gediz baskını Ekim 1920'dedir ve başarısızdır."},
 kalip="görselli", beceri="harita okuma",
 gorsel=bati([("I", S_["Bursa"], "Bursa"), ("II", S_["İnönü"], "İnönü"), ("III", S_["Ankara"], "Ankara")],
             oklar=[([S_["Bursa"], (29.6, 40.05), S_["İnönü"]], YUN, True)], bbox=(28.0, 38.9, 33.6, 40.9)), baz="harita:bati"))

# 2 · K1 · öncüllü · orta
S.append(Q("K1", "orta", "metin",
 "Temmuz 1921'de Yunan ordusu, cepheye gelen Yunan Kralı Konstantin'in de katılımıyla ve İngiltere'nin desteğine güvenerek güçlendirilmiş bir saldırı başlattı.\n\n"
 "Bu bilgilere göre,\nI. Yunanistan bu saldırıya büyük önem vermiştir.\nII. Yunanistan, İngiltere'nin desteğini arkasında hissetmiştir.\n"
 "III. Yunan ordusu bu saldırıda yenilerek geri çekilmiştir.\n\n<b>yargılarından hangilerine ulaşılabilir?</b>",
 ["Yalnız I", "I ve II", "II ve III", "I, II ve III"], "B",
 "Kralın cepheye gelmesi saldırıya verilen önemi, İngiltere'ye güven dış desteği gösterir. Kütahya-Eskişehir'de Türk ordusu yenilmiştir.",
 "I: Kralın cepheye gelmesi. II: 'İngiltere'nin desteğine güvenerek'. III: Metinde sonuç yok; tarihte Yunan ordusu kazanmıştır.",
 "I ve II. Cevap B.",
 {"A": "Eksik çıkarım: İngiltere'ye güven ifadesi II'yi destekler.", "C": "Tarihî hata: Bu saldırıda Türk ordusu yenilmiştir.",
  "D": "Tarihî hata: III yanlıştır."},
 kalip="öncüllü", kok_tipi="öncüllü"))

# 3 · K2 · sahne · kolay
S.append(Q("K2", "kolay", "resim",
 "Yukarıdaki görselde Ocak 1921'de İnönü'de Yunan saldırısını karşılayan Türk birlikleri canlandırılmıştır.\n\n<b>Görseldeki savaşta Batı Cephesi'nin komutanı kimdir?</b>",
 ["İsmet Bey", "Kâzım Karabekir", "Ali Fuat Paşa", "Refet Bey"], "A",
 "I. İnönü'de Batı Cephesi'ni İsmet Bey yönetmiştir.",
 "Görsel: İnönü, Ocak 1921.",
 "Cevap A.",
 {"B": "Karıştırılan cephe: Kâzım Karabekir Doğu Cephesi komutanıdır.", "C": "Kronoloji: Ali Fuat Paşa Kasım 1920'de görevden alınmıştır.",
  "D": "Karıştırılan bölge: Refet Bey güneydeki cephenin komutanıdır."},
 kalip="görselli", beceri="görsel yorumlama",
 gorsel=sahne("ITA.8.3.2", "inonu_siper", yazilar=[((1000, 40, 540, 90), "İnönü · Ocak 1921", 40)]), baz="ITA832_V04"))

# 4 · K3 · olumsuz · zor
S.append(Q("K3", "zor", "metin",
 "Mart 1921'de Londra Konferansı'nın sonuçsuz kalmasından kısa süre sonra Yunan ordusu yeniden saldırıya geçti ve II. İnönü Savaşı başladı.\n\n"
 "<b>II. İnönü Savaşı ile ilgili aşağıdakilerden hangisi yanlıştır?</b>",
 ["Londra Konferansı'ndan sonra yapılmıştır.", "Türk ordusunu İsmet Paşa yönetmiştir.",
  "Zaferden sonra Mustafa Kemal, İsmet Paşa'yı bir telgrafla kutlamıştır.", "Savaşın sonunda Eskişehir Yunan ordusunun eline geçmiştir."], "D",
 "II. İnönü zaferle sonuçlanmıştır; Eskişehir Temmuz 1921'de, Kütahya-Eskişehir Savaşları'nda kaybedilmiştir.",
 "A, B ve C doğru bilgilerdir. D, sonraki savaşa ait bir sonuçtur.",
 "D. Cevap D.",
 {"A": "Doğru: Konferans 12 Mart'ta bitti, savaş 23 Mart'ta başladı.", "B": "Doğru: Komutan İsmet Paşa'dır.",
  "C": "Doğru: 'Makûs talih' telgrafı bu zaferden sonradır."},
 kalip="", kok_tipi="olumsuz"))

# 5 · K4 · grafik hesaplama · orta
S.append(Q("K4", "orta", "grafik",
 "Yukarıdaki grafikte Batı Cephesi'ndeki bazı gelişmelerin, İzmir'in işgalinden (15 Mayıs 1919) kaç ay sonra yaşandığı gösterilmiştir.\n\n"
 "<b>Grafiğe göre Yunan genel saldırısından I. İnönü Savaşı'na kadar yaklaşık kaç ay geçmiştir?</b>",
 ["5", "7", "9", "13"], "B",
 "Yunan genel saldırısı Haziran 1920'de, I. İnönü Ocak 1921'dedir.",
 "Genel saldırı: 13 · I. İnönü: 20 → 20 - 13 = 7 ay.",
 "7 ay. Cevap B.",
 {"A": "İşlem hatası: 20 - 13 çıkarması yanlış yapılmış.", "C": "İşlem hatası: II. İnönü (22) ile genel saldırı arası hesaplanmış.",
  "D": "Değer okuma: Fark yerine genel saldırının değeri alınmış."},
 kalip="grafikli", beceri="grafik okuma", sira_sabit=True,
 gorsel=cubuk(["Yunan genel\nsaldırısı", "I. İnönü", "II. İnönü", "Kütahya-\nEskişehir"], [13, 20, 22, 26], "İzmir'in işgalinden sonra geçen ay",
              baslik="İzmir'in işgalinden sonra Batı Cephesi'nde gelişmeler", ylim=(0, 30)), baz="grafik"))

# 6 · K5 · çok sütunlu · kolay
S.append(Q("K5", "kolay", "metin",
 "Batı Cephesi'nde 1921 başında yaşanan bazı gelişmeler TBMM için bir “ilk” olma özelliği taşır.\n\n"
 "<b>Aşağıdakilerin hangisinde gelişme ile taşıdığı “ilk” özelliği doğru eşleştirilmiştir?</b>",
 ["I. İnönü: Düzenli ordunun ilk zaferi — Londra Konferansı: TBMM'nin İtilaf devletlerince ilk kez muhatap alınması",
  "I. İnönü: TBMM'nin ilk kez muhatap alınması — Londra Konferansı: Düzenli ordunun ilk zaferi",
  "I. İnönü: İlk uluslararası antlaşma — Londra Konferansı: İlk anayasanın kabulü",
  "I. İnönü: Millî Mücadele'nin ilk kurşunu — Londra Konferansı: Saltanatın kaldırılması"], "A",
 "I. İnönü düzenli ordunun ilk zaferi; Londra'da TBMM ilk kez İtilaf devletlerince muhatap alınmıştır.",
 "Her sütun ayrı denetlenir.",
 "Cevap A.",
 {"B": "Yer değiştirme: İki 'ilk' karıştırılmış.", "C": "Karıştırılan ilkler: İlk uluslararası antlaşma Gümrü'dür; ilk anayasa bir konferansta değil TBMM'de kabul edilmiştir.",
  "D": "Karıştırılan ilkler: İlk kurşun 1918'de Dörtyol'da atılmıştır; saltanat 1922'de kaldırılmıştır."},
 kalip="uzun şıklı", beceri="karşılaştırma", uzun=True))

# 7 · K6 · eşleştirme · kolay
S.append(Q("K6", "kolay", "şema",
 "Yukarıda solda bazı sonuçlar, sağda Batı Cephesi'ndeki savaşlar verilmiştir. Sağdaki savaşlardan biri açıkta kalacaktır.\n\n<b>Sonuçlar ile savaşlar nasıl eşleştirilmelidir?</b>",
 ["1-b, 2-a, 3-c", "1-a, 2-b, 3-c", "1-b, 2-c, 3-a", "1-d, 2-a, 3-c"], "A",
 "II. İnönü'den sonra İtilaf devletleri tarafsızlıklarını açıkladı; I. İnönü'den sonra Çerkez Ethem kuvvetleri tamamen dağıtıldı; Kütahya-Eskişehir'den sonra Mustafa Kemal eleştirildi.",
 "1 → b (II. İnönü) · 2 → a (I. İnönü) · 3 → c (Kütahya-Eskişehir) · d (Sakarya) açıkta.",
 "Cevap A.",
 {"B": "Yer değiştirme: İki İnönü savaşının sonuçları karıştırılmış.", "C": "Ters ilişki: Eleştiri bir zaferin sonucu sanılmış.",
  "D": "Kronoloji: Tarafsızlık açıklaması Sakarya'dan önce, II. İnönü'den sonradır."},
 kalip="görselli", beceri="eşleştirme", sira_sabit=True,
 gorsel=eslestir(["İtilaf devletleri tarafsız kaldıklarını açıkladı.", "Çerkez Ethem kuvvetleri tamamen dağıtıldı.", "TBMM'de Mustafa Kemal'e eleştiriler arttı."],
                 ["I. İnönü", "II. İnönü", "Kütahya-Eskişehir", "Sakarya"]), baz="ITA832_V17"))

# 8 · K8 · boşluk · kolay
S.append(Q("K8", "kolay", "metin",
 "Londra Konferansı'nda İtilaf devletleri (I) bazı değişiklikler yaparak Türklere kabul ettirmek istedi. TBMM heyeti ise (II) esas alan görüşlerini anlattı.\n\n"
 "<b>Metindeki numaralı boşluklara sırasıyla aşağıdakilerden hangileri yazılmalıdır?</b>",
 ["I: Sevr Antlaşması'nda — II: Misakımillî'yi", "I: Misakımillî'de — II: Sevr Antlaşması'nı",
  "I: Mondros Ateşkesi'nde — II: Teşkilat-ı Esasiye'yi", "I: Lozan Antlaşması'nda — II: Misakımillî'yi"], "A",
 "İtilaf devletleri Sevr'i değiştirerek kabul ettirmek istemiş; TBMM Misakımillî'yi savunmuştur.",
 "I: İtilaf devletlerinin dayattığı antlaşma Sevr. II: TBMM'nin millî sınırlar belgesi Misakımillî.",
 "Cevap A.",
 {"B": "Yer değiştirme: Taraflar karıştırılmış.", "C": "Kavram karışıklığı: Konferansın konusu ateşkes ya da anayasa değildir.",
  "D": "Kronoloji: Lozan 1923'tedir."}, sira_sabit=True))

# 9 · K9 · D/Y (tablo) · zor
S.append(Q("K9", "zor", "şema",
 "Yukarıdaki tabloda Kütahya-Eskişehir Savaşları ve sonrasıyla ilgili ifadeler verilmiştir.\n\n<b>İfadeler sırasıyla doğru (D) ya da yanlış (Y) olarak değerlendirildiğinde hangi sıralama elde edilir?</b>",
 ["D - D - Y - D", "D - D - D - D", "D - Y - Y - D", "Y - D - Y - D"], "A",
 "Kral Konstantin cepheye gelmiştir; Afyon kaybedilmiştir; çekilme emrini Mustafa Kemal vermiştir; meclisin Kayseri'ye taşınması tartışılmıştır.",
 "1 D · 2 D · 3 Y (emri Mustafa Kemal verdi) · 4 D.",
 "D - D - Y - D. Cevap A.",
 {"B": "Hatalı değerlendirme: Çekilme kararının TBMM tarafından İsmet Paşa'ya rağmen alındığı doğru sanılmış.", "C": "Hatalı değerlendirme: Afyon'un kaybedildiği yanlış sanılmış.",
  "D": "Hatalı değerlendirme: Kralın cepheye geldiği yanlış sanılmış."},
 kalip="görselli", beceri="doğru-yanlış", sira_sabit=True,
 gorsel=tablo(["İfade", "D / Y"], [["1. Yunan Kralı Konstantin cepheye gelmiştir.", "?"], ["2. Türk ordusu Afyon'u kaybetmiştir.", "?"],
                                   ["3. Çekilme kararını TBMM, İsmet Paşa'nın itirazına rağmen almıştır.", "?"], ["4. Çekilmeden sonra meclisin Kayseri'ye taşınması tartışılmıştır.", "?"]], fs=30), baz="ITA832_V12"))

# 10 · K10 · hata (kavram) · orta
S.append(Q("K10", "orta", "şema",
 "Bir öğrenci II. İnönü Savaşı ile ilgili yukarıdaki kavram haritasını hazırlamıştır. Dallardan birinde hatalı bilgi vardır.\n\n<b>Hatalı bilgi aşağıdakilerden hangisidir?</b>",
 ["Teşkilat-ı Esasiye'ye yol açtı.", "Mart-Nisan 1921", "Komutan: İsmet Paşa", "İtalyanlar çekildi."], "A",
 "Teşkilat-ı Esasiye Ocak 1921'de, I. İnönü'den sonra kabul edilmiştir; II. İnönü'nün sonucu değildir.",
 "Diğer üç dal II. İnönü için doğrudur.",
 "Cevap A.",
 {"B": "Doğru bilgi: Savaş 23 Mart-1 Nisan 1921'dedir.", "C": "Doğru bilgi: Komutan İsmet Paşa'dır.", "D": "Doğru bilgi: İtalyanlar bu zaferden sonra çekilmeye başlamıştır."},
 kalip="görselli", beceri="hata bulma",
 gorsel=kavram("II. İnönü Savaşı", ["Mart-Nisan 1921", "Komutan: İsmet Paşa", "Teşkilat-ı Esasiye'ye yol açtı.", "İtalyanlar çekildi."], fs=42), baz="ITA832_V20"))

# 11 · K12 · ağaç · orta
S.append(Q("K12", "orta", "şema",
 "Yukarıdaki tanılayıcı ağaçta öğrenci, en üstteki yargıdan başlayarak her yargıyı doğru (D) ya da yanlış (Y) olarak değerlendirmekte ve ilgili oku izleyerek "
 "numaralı çıkışlardan birine ulaşmaktadır.\n\n<b>Bütün yargıları doğru değerlendiren bir öğrenci kaç numaralı çıkışa ulaşır?</b>",
 ["1", "2", "3", "5"], "A",
 "Kütahya-Eskişehir'den sonra ordu Sakarya'nın doğusuna çekilmiş; emri Mustafa Kemal vermiş; ardından TBMM'de eleştirilmiştir.",
 "Kök D → sol kutu 'Çekilme emrini Mustafa Kemal vermiştir.' D → a kutusu 'Çekilmeden sonra Mustafa Kemal TBMM'de eleştirilmiştir.' D → 1.",
 "1. Cevap A.",
 {"B": "Hatalı değerlendirme: Eleştiri bilgisi yanlış sanılmış.", "C": "Hatalı değerlendirme: Emri Mustafa Kemal'in verdiği yanlış sanılmış.",
  "D": "Hatalı başlangıç: Çekilme bilgisi yanlış sanılmış."},
 kalip="görselli", beceri="doğru-yanlış", sira_sabit=True,
 gorsel=agac("Kütahya-Eskişehir'den sonra ordu Sakarya'nın doğusuna çekilmiştir.",
             ["Çekilme emrini Mustafa Kemal vermiştir.", "Ordu Kızılırmak'ın batısında toplanmıştır."],
             ["Çekilmeden sonra Mustafa Kemal TBMM'de eleştirilmiştir.", "Eskişehir çekilmeden önce geri alınmıştır.",
              "Afyon bu savaşlarda kaybedilmiştir.", "Kral Konstantin savaşa katılmamıştır."]), baz="ITA832_V16"))

# 12 · K13 · görüş · orta
S.append(Q("K13", "orta", "şema",
 "Yukarıdaki balonlarda üç öğrencinin Teşkilat-ı Esasiye Kanunu ile ilgili görüşleri verilmiştir.\n\n<b>Hangi öğrencilerin görüşü doğrudur?</b>",
 ["Elif ve Ali", "Yalnız Elif", "Can ve Ali", "Elif, Can ve Ali"], "A",
 "Teşkilat-ı Esasiye, I. İnönü'den sonra (20 Ocak 1921) kabul edilmiş ve millî egemenliği esas almıştır. Cumhuriyet 29 Ekim 1923'te ilan edilmiştir.",
 "Elif (D) · Can (Y: Cumhuriyet 1923) · Ali (D).",
 "Elif ve Ali. Cevap A.",
 {"B": "Eksik değerlendirme: Ali'nin görüşü de doğrudur.", "C": "Hatalı değerlendirme: Cumhuriyet bu kanunla ilan edilmemiştir.",
  "D": "Hatalı değerlendirme: Can'ın görüşü yanlıştır."},
 kalip="görselli", beceri="görüş değerlendirme", sira_sabit=True,
 gorsel=ogrenciler(["elif", "can", "ali"], ["Savaş sırasında anayasa yapılması millî egemenliğe verilen önemi gösterir.",
                                            "Teşkilat-ı Esasiye ile Cumhuriyet ilan edilmiştir.", "Bu kanun, I. İnönü zaferinden sonra kabul edilmiştir."], fs=34), baz="ogrenciler"))

# 13 · Tip3c · ek bilgi · orta
S.append(Q("Tip3c", "orta", "metin",
 "Kütahya-Eskişehir Savaşları'nda Eskişehir'in kaybedilmesini değerlendiren bir öğrenci şöyle demiştir: “Eskişehir'in kaybı, Türk ordusunun asker ve malzeme taşımasını büyük ölçüde zorlaştırdı.”\n\n"
 "<b>Öğrencinin bu yorumu yapabilmesi için aşağıdakilerden hangisini bilmesi gerekir?</b>",
 ["Eskişehir'in önemli bir demiryolu kavşağı olduğunu", "Eskişehir'in Temmuz 1921'de kaybedildiğini",
  "Yunan Kralı'nın bu savaşlarda cepheye geldiğini", "Kütahya'nın da aynı savaşlarda kaybedildiğini"], "A",
 "Eskişehir, İstanbul-Ankara ve Konya yönlerine giden demiryollarının kavşağıydı; kaybı ulaşımı zorlaştırmıştır.",
 "Yorum ulaşım/taşıma üzerine kurulu; Eskişehir'in ulaşımdaki yeri bilinmelidir.",
 "Cevap A.",
 {"B": "Doğru ama yetersiz: Tarih, taşıma üzerindeki etkiyi açıklamaz.", "C": "Doğru ama ilgisiz: Kralın varlığı ulaşımla ilgili değildir.",
  "D": "Doğru ama ilgisiz: Kütahya'nın kaybı Eskişehir'in önemini açıklamaz."},
 kalip="", beceri="ek bilgi belirleme"))

# 14 · Tip3k · kanıt · zor
S.append(Q("Tip3k", "zor", "metin",
 "Bir öğrenci şu yorumu yapmıştır: “Mustafa Kemal'in Londra Konferansı'na heyet göndermesi, TBMM'nin Misakımillî'den taviz vermeye hazır olduğu anlamına gelmez.”\n\n"
 "<b>Aşağıdakilerden hangisi bu yorumu destekleyen bir kanıttır?</b>",
 ["TBMM'nin, Bekir Sami Bey'in Misakımillî'ye aykırı antlaşmalarını onaylamaması", "Konferansa İstanbul Hükûmeti'nin de çağrılması",
  "Konferansın Şubat 1921'de toplanması", "İtilaf devletlerinin Sevr'i değiştirerek kabul ettirmek istemesi"], "A",
 "TBMM, kendi heyet başkanının imzaladığı ve Misakımillî'ye uymayan antlaşmaları reddetmiş; taviz vermediğini göstermiştir.",
 "Yorum TBMM'nin tavizsiz tutumu hakkında; kanıt TBMM'nin bir davranışı olmalı.",
 "Cevap A.",
 {"B": "İlgisiz: İstanbul Hükûmeti'nin daveti TBMM'nin tutumunu göstermez.", "C": "İlgisiz: Tarih bilgisi tutumu göstermez.",
  "D": "Yanlış taraf: İtilaf devletlerinin isteğidir, TBMM'nin tutumu değildir."},
 kalip="bağlam", beceri="kanıt değerlendirme", baglam=True))

# 15 · S1 · belge · zor
S.append(Q("S1", "zor", "belge",
 "Yukarıdaki belge, Kasım 1920'de TBMM Hükûmeti'nin aldığı bir kararın sadeleştirilmiş temsilî özetidir.\n\n<b>Bu kararla aşağıdakilerden hangisi amaçlanmıştır?</b>",
 ["Askerî gücü TBMM'ye bağlı, tek merkezden yönetilen bir yapıya kavuşturmak", "Kuvayımilliye birliklerini tamamen dağıtıp silahsızlandırmak",
  "Batı Cephesi'ndeki savaşı sona erdirmek için Yunanistan'la barış yapmak", "Komutan atama yetkisini her bölgenin halkına bırakmak"], "A",
 "Düzenli ordu kararıyla Kuvayımilliye birlikleri orduya katılmış, komutanlar TBMM Hükûmeti'nce atanmıştır.",
 "Belge: 'birlikler düzenli orduya katılacak', 'komutanlar Hükûmetçe atanacak', 'emir tek merkezden'.",
 "Cevap A.",
 {"B": "Aşırı yorum: Birlikler dağıtılmamış, orduya katılmıştır.", "C": "Belgede yok: Barış söz konusu değildir.",
  "D": "Belgeyle çelişki: Atama yetkisi Hükûmete verilmiştir."},
 kalip="görselli", beceri="belge yorumlama",
 gorsel=belge_("resmi", ["TBMM HÜKÛMETİ KARARI (Kasım 1920, temsilî özet)",
                         "• Kuvayımilliye birlikleri düzenli ordu birliklerine katılacaktır.\n• Bütün komutanlar TBMM Hükûmeti'nce atanacaktır.\n• Cephedeki bütün birlikler emri tek merkezden alacaktır."], fs=34), baz="belge:resmi"))

set_yaz(K, 7, S)
