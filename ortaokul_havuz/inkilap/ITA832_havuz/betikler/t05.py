from o832 import *
S = []

# 1 · H1 · harita · orta
S.append(Q("H1", "orta", "şema",
 "Yukarıdaki haritada Yunan ordusunun 1921 yazındaki ilerleyişi kesikli okla gösterilmiştir. Yunan ordusu Kütahya-Eskişehir Savaşları'ndan sonra savaşı kesin olarak bitirmek istiyordu.\n\n"
 "<b>Yunan ordusunun bu ilerleyişte ulaşmayı amaçladığı asıl hedef haritada hangi numarayla gösterilmiştir?</b>",
 ["I", "II", "III", "IV"], "D",
 "Yunan ordusu TBMM'nin merkezi Ankara'yı alarak Millî Mücadele'yi sona erdirmek istiyordu.",
 "Ok I'den (İzmir) II'ye (Eskişehir) ve III'e (Sakarya) uzanıyor; ok yönü IV'e (Ankara) doğru. Savaşı bitirmek için TBMM'nin merkezi alınmalıydı.",
 "IV. Cevap D.",
 {"A": "Ters okuma: İzmir Yunan ordusunun çıkış noktasıdır.", "B": "Eksik çıkarım: Eskişehir zaten Temmuz 1921'de alınmıştı.",
  "C": "Ara durak: Sakarya, Yunan ordusunun Ankara'ya giderken karşılaştığı son savunma hattıdır."},
 kalip="görselli", beceri="harita okuma", sira_sabit=True,
 gorsel=bati([("I", S_["İzmir"], "İzmir"), ("II", S_["Eskişehir"], "Eskişehir"), ("III", S_["Polatlı"], "Sakarya"), ("IV", S_["Ankara"], "Ankara")],
             oklar=[([S_["İzmir"], USAK, S_["Afyon"], S_["Eskişehir"], (31.6, 39.65), (32.0, 39.6)], YUN, True)]), baz="harita:bati"))

# 2 · K1 · öncüllü · orta
S.append(Q("K1", "orta", "metin",
 "Batı Cephesi Komutanı Ali Fuat Paşa, Ekim 1920'deki Gediz baskınının başarısız olmasından sonra görevden alındı ve Moskova'ya büyükelçi olarak gönderildi. "
 "Batı Cephesi ikiye ayrılarak kuzeyine İsmet Bey, güneyine Refet Bey getirildi.\n\n"
 "Bu bilgilere göre,\nI. TBMM, askerî başarısızlığın ardından komuta yapısını değiştirmiştir.\n"
 "II. TBMM, Sovyet Rusya ile ilişkilere önem vermiştir.\nIII. Gediz baskını, düzenli ordunun kazandığı ilk zaferdir.\n\n<b>yargılarından hangilerine ulaşılabilir?</b>",
 ["Yalnız I", "I ve II", "I ve III", "II ve III"], "B",
 "Gediz başarısızlığından sonra komuta yeniden düzenlenmiş; tecrübeli bir komutanın Moskova'ya gönderilmesi Sovyet ilişkilerine verilen önemi gösterir.",
 "I: Görevden alma ve cephenin ikiye ayrılması. II: Büyükelçi atanması. III: Gediz başarısız olmuştur; ilk zafer I. İnönü'dür.",
 "I ve II. Cevap B.",
 {"A": "Eksik çıkarım: Moskova'ya büyükelçi gönderilmesi II'yi destekler.", "C": "Metinle çelişki: Gediz baskını başarısızdır.",
  "D": "Metinle çelişki: III yanlıştır; I ise açıkça desteklenir."},
 kalip="öncüllü", kok_tipi="öncüllü"))

# 3 · K2 · sahne · kolay
S.append(Q("K2", "kolay", "resim",
 "Yukarıdaki görselde I. İnönü zaferinin haberinin Ankara'da halk tarafından sevinçle karşılanışı canlandırılmıştır.\n\n"
 "<b>Bu zaferin halk üzerindeki etkisi aşağıdakilerden hangisidir?</b>",
 ["Halkın TBMM'ye ve düzenli orduya güveninin artması", "Halkın İstanbul Hükûmeti'ni desteklemeye başlaması",
  "Halkın Kuvayımilliye birliklerine geri dönmesi", "Halkın savaşın hemen sona ermesini istemesi"], "A",
 "Düzenli ordunun ilk zaferi, halkın TBMM'ye ve yeni orduya güvenini artırmıştır.",
 "Görsel: Meclis önünde bayraklar ve sevinçli halk, Ocak 1921.",
 "Cevap A.",
 {"B": "Ters ilişki: Zafer TBMM'nin itibarını artırmıştır.", "C": "Ters ilişki: Zafer düzenli ordunun başarısıdır.",
  "D": "İlgisiz: Sevinç, savaşı bırakma isteği değil güven artışıdır."},
 kalip="görselli", beceri="görsel yorumlama",
 gorsel=sahne("ITA.8.3.2", "zafer_kutlama", yazilar=[((560, 40, 480, 90), "Ankara · Ocak 1921", 40)]), baz="ITA832_V06"))

# 4 · K3 · olumsuz · orta
S.append(Q("K3", "orta", "metin",
 "Yunan ordusu Mondros'tan sonra İzmir'i işgal etmiş, 1920 ve 1921 yıllarında İç Anadolu'ya doğru büyük saldırılar düzenlemiştir.\n\n"
 "<b>Yunan ordusunun bu saldırılarla aşağıdakilerden hangisini amaçladığı söylenemez?</b>",
 ["Sevr Antlaşması'nı TBMM'ye zorla kabul ettirmeyi", "Ankara'yı ele geçirerek Millî Mücadele'yi sona erdirmeyi",
  "Megali İdea'yı gerçekleştirmek için Anadolu'da toprak kazanmayı", "Osmanlı Devleti'nin topraklarını İtilaf devletlerine karşı korumayı"], "D",
 "Yunanistan İtilaf devletlerinin desteğiyle Sevr'i uygulatmak, Ankara'yı almak ve Megali İdea'yı gerçekleştirmek istemiştir.",
 "A, B, C Yunanistan'ın amaçlarıdır. D, Yunanistan'ın İtilaf devletleriyle birlikte hareket ettiği gerçeğiyle çelişir.",
 "D. Cevap D.",
 {"A": "Amaçtır: 1920 saldırısı Sevr'i kabul ettirmek içindir.", "B": "Amaçtır: 1921 yazında hedef Ankara'dır.",
  "C": "Amaçtır: Megali İdea Büyük Yunanistan hayalidir."},
 kalip="uzun şıklı", kok_tipi="olumsuz", uzun=True))

# 5 · K4 · grafik hesaplama · zor
S.append(Q("K4", "zor", "grafik",
 "Yukarıdaki grafikte Batı Cephesi'nde art arda gelen gelişmeler arasında geçen yaklaşık süreler ay olarak verilmiştir.\n\n"
 "<b>Grafiğe göre aşağıdaki yorumlardan hangisi yapılabilir?</b>",
 ["Kütahya-Eskişehir yenilgisinden sonra ordunun yeni bir savaşa hazırlanmak için en az zamanı olmuştur.",
  "Düzenli ordu kurulduktan sonra ilk savaşa kadar bir yıldan fazla zaman geçmiştir.",
  "I. İnönü ile II. İnönü arasında geçen süre, gelişmeler arasındaki en uzun süredir.",
  "Grafikteki aralıkların toplamı iki yılı aşmaktadır."], "A",
 "Kütahya-Eskişehir (Temmuz 1921) ile Sakarya (Ağustos 1921) arasında yalnız yaklaşık bir ay vardır; ordu çok kısa sürede toparlanmak zorunda kalmıştır.",
 "En kısa çubuk 'K-E → Sakarya' (1 ay). En uzun 'II. İnönü → K-E' (3 ay). Toplam 2 + 2,5 + 3 + 1 = 8,5 ay.",
 "Cevap A.",
 {"B": "Grafik okuma: Bu aralık yaklaşık 2 aydır.", "C": "Grafik okuma: En uzun aralık II. İnönü ile Kütahya-Eskişehir arasıdır.",
  "D": "İşlem hatası: Toplam yaklaşık 8,5 aydır."},
 kalip="grafikli", beceri="grafik yorumlama", uzun=True,
 gorsel=cubuk(["Düzenli ordu →\nI. İnönü", "I. İnönü →\nII. İnönü", "II. İnönü →\nKütahya-Eskişehir", "Kütahya-Eskişehir →\nSakarya"], [2, 2.5, 3, 1],
              "Aradaki süre (ay, yaklaşık)", baslik="Batı Cephesi'nde gelişmeler arası süreler", ylim=(0, 3.6)), baz="grafik"))

# 6 · K5 · çok sütunlu · kolay
S.append(Q("K5", "kolay", "metin",
 "Batı Cephesi'nde 1921 yılında yapılan savaşlardan biri Ocak ayında, diğeri Temmuz ayında yapılmıştır.\n\n"
 "<b>Bu iki savaşın adı ve sonucu aşağıdakilerin hangisinde doğru verilmiştir?</b>",
 ["Ocak: I. İnönü, zafer — Temmuz: Kütahya-Eskişehir, yenilgi", "Ocak: I. İnönü, yenilgi — Temmuz: Kütahya-Eskişehir, zafer",
  "Ocak: II. İnönü, zafer — Temmuz: Sakarya, zafer", "Ocak: Kütahya-Eskişehir, yenilgi — Temmuz: I. İnönü, zafer"], "A",
 "Ocak 1921 I. İnönü zaferi; Temmuz 1921 Kütahya-Eskişehir yenilgisi.",
 "Ay ve sonuç sütunları ayrı ayrı denetlenir.",
 "Cevap A.",
 {"B": "Ters sonuç: İki savaşın sonuçları yer değiştirmiş.", "C": "Kronoloji: II. İnönü Mart-Nisan, Sakarya Ağustos-Eylül 1921'dedir.",
  "D": "Kronoloji: İki savaşın tarihleri yer değiştirmiş."}))

# 7 · K6 · eşleştirme · kolay
S.append(Q("K6", "kolay", "şema",
 "Yukarıda solda bazı yer adları, sağda bu yerlerde yaşanan gelişmeler verilmiştir.\n\n<b>Yer adları ile gelişmeler nasıl eşleştirilmelidir?</b>",
 ["1-c, 2-a, 3-d, 4-b", "1-a, 2-c, 3-d, 4-b", "1-c, 2-a, 3-b, 4-d", "1-d, 2-a, 3-c, 4-b"], "A",
 "İnönü'de Yunan saldırıları iki kez durduruldu; Londra'da TBMM muhatap alındı; Kütahya'da Türk ordusu yenildi; Gediz'de baskın başarısız oldu.",
 "1 İnönü → c · 2 Londra → a · 3 Kütahya → d · 4 Gediz → b.",
 "Cevap A.",
 {"B": "Yer değiştirme: İnönü ile Londra'nın karşılığı karıştırılmış.", "C": "Yer değiştirme: Kütahya ile Gediz karıştırılmış (ikisi de başarısızlık).",
  "D": "Ters eşleştirme: İnönü yenilgi yeri sanılmış."},
 kalip="görselli", beceri="eşleştirme", sira_sabit=True,
 gorsel=eslestir(["İnönü", "Londra", "Kütahya", "Gediz"],
                 ["TBMM, İtilaf devletlerince muhatap alındı.", "Yunan birliklerine yapılan baskın başarısız oldu.",
                  "Yunan saldırıları iki kez durduruldu.", "Türk ordusu 1921 yazında yenildi."]), baz="ITA832_V17"))

# 8 · K7 · sıralama (üçlü pano) · kolay
S.append(Q("K7", "kolay", "şema",
 "Yukarıdaki panolarda 1921 yılında yaşanan üç gelişme numaralandırılmıştır.\n\n<b>Bu gelişmelerin oluş sırası aşağıdakilerden hangisidir?</b>",
 ["3 - 2 - 1", "2 - 3 - 1", "1 - 2 - 3", "3 - 1 - 2"], "A",
 "Teşkilat-ı Esasiye (Ocak 1921) → Londra Konferansı (Şubat-Mart 1921) → Kral Konstantin'in cepheye gelmesi (Haziran-Temmuz 1921).",
 "3 (Ocak) → 2 (Şubat) → 1 (yaz).",
 "Cevap A.",
 {"B": "Kronoloji: Londra Konferansı Teşkilat-ı Esasiye'den sonradır.", "C": "Ters sıra: Panoların numara sırası olayların sırası sanılmış.",
  "D": "Kronoloji: Kralın cepheye gelmesi en son gelişmedir."},
 kalip="görselli", beceri="kronoloji", sira_sabit=True,
 gorsel=panel3(["1", "2", "3"], ["Yunan Kralı Konstantin cepheye geldi.", "Londra Konferansı toplandı.", "Teşkilat-ı Esasiye Kanunu kabul edildi."], fs=44), baz="panel3"))

# 9 · K8 · eksik halka (önce-sonra) · orta
S.append(Q("K8", "orta", "şema",
 "Yukarıdaki panolarda Batı Cephesi'ndeki bir değişim önce ve sonra olarak verilmiş, ikinci pano boş bırakılmıştır.\n\n<b>İkinci panoya aşağıdakilerden hangisi yazılmalıdır?</b>",
 ["Düzenli ordu, Yunan saldırısını İnönü'de durdurdu.", "Kuvayımilliye birlikleri Yunan ordusunu İzmir'den çıkardı.",
  "Yunan ordusu Ankara'yı ele geçirdi.", "İtilaf devletleri Sevr Antlaşması'nı yürürlükten kaldırdı."], "A",
 "1920 yazında Kuvayımilliye Yunan ilerleyişini durduramamış; düzenli ordu Ocak 1921'de İnönü'de durdurmuştur.",
 "Pano 1 Haziran 1920 başarısızlığı; Pano 2 Ocak 1921: değişimin sonucu → düzenli ordunun başarısı.",
 "Cevap A.",
 {"B": "Kronoloji: İzmir 9 Eylül 1922'de kurtarılmıştır.", "C": "Tarihî hata: Ankara hiçbir zaman düşmemiştir.",
  "D": "Kronoloji: Sevr Lozan ile geçersiz kalmıştır."},
 kalip="görselli", beceri="değişim-süreklilik",
 gorsel=panel2("Haziran 1920", "Ocak 1921", "Kuvayımilliye birlikleri Yunan ilerleyişini durduramadı.", "?", fs=44), baz="panel2"))

# 10 · K9 · D/Y · kolay
S.append(Q("K9", "kolay", "metin",
 "I. Batı Cephesi'nde düzenli ordunun ilk zaferi I. İnönü Savaşı'dır.\nII. Londra Konferansı'na TBMM davet edilmemiştir.\n"
 "III. Kütahya-Eskişehir Savaşları'ndan sonra Eskişehir Yunan ordusunun eline geçmiştir.\nIV. II. İnönü Savaşı Temmuz 1921'de yapılmıştır.\n\n"
 "<b>Yukarıdaki ifadeler sırasıyla doğru (D) ya da yanlış (Y) olarak değerlendirildiğinde hangi sıralama elde edilir?</b>",
 ["D - Y - D - Y", "D - D - D - Y", "Y - Y - D - D", "D - Y - Y - Y"], "A",
 "I. İnönü ilk zaferdir; Londra'ya TBMM davet edilmiştir; Eskişehir Temmuz 1921'de kaybedilmiştir; II. İnönü Mart-Nisan 1921'dedir.",
 "I D · II Y · III D · IV Y.",
 "Cevap A.",
 {"B": "Hatalı değerlendirme: TBMM'nin davet edilmediği doğru sanılmış.", "C": "Hatalı değerlendirme: I yanlış, IV doğru sanılmış.",
  "D": "Hatalı değerlendirme: Eskişehir'in kaybedilmesi yanlış sanılmış."},
 kalip="", beceri="doğru-yanlış", sira_sabit=True))

# 11 · K10 · hata bulma (neden şeması) · zor
S.append(Q("K10", "zor", "şema",
 "Bir öğrenci, II. İnönü Savaşı'nın başlamasının nedenlerini yukarıdaki şemayla göstermiştir. Ancak nedenlerden biri sonuçla ilişkili değildir.\n\n"
 "<b>Şemadaki hatalı neden aşağıdakilerden hangisidir?</b>",
 ["Teşkilat-ı Esasiye Kanunu'nun kabul edilmesi", "Londra Konferansı'nın sonuçsuz kalması", "İtilaf devletlerinin Yunanistan'ı desteklemesi", "Yunanistan'ın Sevr'i uygulatmak istemesi"], "A",
 "Yunan ordusu, Londra'da TBMM Sevr'i kabul etmeyince İtilaf desteğiyle yeniden saldırmıştır. Teşkilat-ı Esasiye TBMM'nin iç düzenlemesidir; Yunan saldırısının nedeni değildir.",
 "Şemadaki dört kutudan üçü Yunan tarafının saldırı gerekçesidir; Teşkilat-ı Esasiye bir iç politika gelişmesidir.",
 "Cevap A.",
 {"B": "Gerçek neden: Konferans sonuçsuz kalınca Yunanistan saldırdı.", "C": "Gerçek neden: İngiltere Yunanistan'ı destekliyordu.",
  "D": "Gerçek neden: Yunanistan Sevr'i zorla uygulatmak istiyordu."},
 kalip="görselli", beceri="neden-sonuç",
 gorsel=akis(["Londra Konferansı'nın sonuçsuz kalması", "İtilaf devletlerinin Yunanistan'ı desteklemesi", "Teşkilat-ı Esasiye Kanunu'nun kabul edilmesi",
              "Yunanistan'ın Sevr'i uygulatmak istemesi"], "II. İnönü Savaşı'nın başlaması", fs=34), baz="ITA832_V09"))

# 12 · K12 · ağaç · orta
S.append(Q("K12", "orta", "şema",
 "Yukarıdaki tanılayıcı ağaçta öğrenci, en üstteki yargıdan başlayarak her yargıyı doğru (D) ya da yanlış (Y) olarak değerlendirmekte ve ilgili oku izleyerek "
 "numaralı çıkışlardan birine ulaşmaktadır.\n\n<b>Bütün yargıları doğru değerlendiren bir öğrenci kaç numaralı çıkışa ulaşır?</b>",
 ["5", "6", "7", "8"], "C",
 "Kütahya-Eskişehir yenilgidir; I. İnönü'de Batı Cephesi'ni İsmet Bey yönetmiştir; Batı Cephesi'nin kuzey bölümünün komutanı İsmet Bey'dir.",
 "Kök Y → sağ kutu 'I. İnönü'de Türk ordusunu Mustafa Kemal yönetmiştir.' Y → d kutusu 'Kuzeydeki cephenin komutanı İsmet Bey'dir.' D → 7.",
 "7. Cevap C.",
 {"A": "Hatalı değerlendirme: I. İnönü'de Mustafa Kemal'in komutan olduğu doğru sanılmış.", "B": "Hatalı değerlendirme: İkinci düzeyde de yanlış yol izlenmiş.",
  "D": "Hatalı değerlendirme: İsmet Bey'in kuzey bölümünün komutanı olduğu yanlış sanılmış."},
 kalip="görselli", beceri="doğru-yanlış", sira_sabit=True,
 gorsel=agac("Kütahya-Eskişehir Savaşları Türk ordusunun zaferiyle sonuçlanmıştır.",
             ["Londra Konferansı'na İstanbul Hükûmeti de çağrılmıştır.", "I. İnönü'de Türk ordusunu Mustafa Kemal yönetmiştir."],
             ["Teşkilat-ı Esasiye 1921'de kabul edilmiştir.", "İtalyanlar 1920'de Anadolu'dan çekilmiştir.",
              "Gediz baskını başarılı olmuştur.", "Kuzeydeki cephenin komutanı İsmet Bey'dir."]), baz="ITA832_V16"))

# 13 · K13 · görüş (meclis) · zor
S.append(Q("K13", "zor", "şema",
 "Kütahya-Eskişehir yenilgisinden sonra TBMM'de, Yunan ordusu Ankara'ya yaklaşırsa meclisin Kayseri'ye taşınması tartışıldı. "
 "Yukarıdaki balonlarda üç öğrencinin bu tartışmayla ilgili yorumları verilmiştir.\n\n<b>Hangi öğrencilerin yorumu doğrudur?</b>",
 ["Zeynep ve Defne", "Yalnız Zeynep", "Defne ve Emre", "Zeynep, Defne ve Emre"], "A",
 "Taşınma tartışması Ankara'nın tehlikede olduğunu ve yenilginin TBMM'yi zor durumda bıraktığını gösterir; mecliste farklı görüşler vardır.",
 "Zeynep (D) · Defne (D) · Emre (Y: tartışma görüş farklılığını gösterir).",
 "Zeynep ve Defne. Cevap A.",
 {"B": "Eksik değerlendirme: Defne'nin yorumu da doğrudur.", "C": "Hatalı değerlendirme: Emre'nin yorumu tartışmanın varlığıyla çelişir.",
  "D": "Hatalı değerlendirme: Tartışma herkesin aynı düşünmediğini gösterir."},
 kalip="görselli", beceri="görüş değerlendirme", sira_sabit=True,
 gorsel=ogrenciler(["zeynep", "defne", "emre"], ["Taşınmanın konuşulması, Ankara'nın tehlikede olduğunu gösterir.",
                                                 "Kütahya-Eskişehir yenilgisi TBMM'yi zor durumda bırakmıştır.", "Bu tartışma, mecliste herkesin aynı düşündüğünü gösterir."], fs=34), baz="ITA832_V13"))

# 14 · Tip3c · ek bilgi · orta
S.append(Q("Tip3c", "orta", "metin",
 "II. İnönü zaferinden sonra İtalyanlar Anadolu'daki işgal bölgelerinden çekilmeye başladı. Bir öğrenci bu gelişmeden “İtilaf devletleri arasındaki birlik bozulmaya başlamıştır.” sonucunu çıkardı.\n\n"
 "<b>Öğrencinin bu sonuca ulaşabilmesi için aşağıdakilerden hangisini bilmesi gerekir?</b>",
 ["İtalya'nın, İzmir'in Yunanistan'a verilmesinden ve paylaşımdan hoşnut olmadığını", "İtalyanların Antalya ve Konya çevresini işgal ettiğini",
  "II. İnönü Savaşı'nın Mart-Nisan 1921'de yapıldığını", "İsmet Paşa'nın Batı Cephesi komutanı olduğunu"], "A",
 "İtalya, kendisine vaat edilen İzmir'in Yunanistan'a bırakılmasından rahatsızdı; çekilmesi İtilaf birliğindeki çatlağı gösterir.",
 "Sonuç 'birlik bozuldu' diyor; bunun için İtalya'nın diğer İtilaf devletleriyle çıkar çatışması bilinmeli.",
 "Cevap A.",
 {"B": "Doğru ama yetersiz: İşgal bölgesi bilgisi anlaşmazlığı göstermez.", "C": "Doğru ama ilgisiz: Tarih bilgisi birliğin bozulmasını açıklamaz.",
  "D": "Doğru ama ilgisiz: Komutan bilgisi İtilaf ilişkileriyle ilgili değildir."},
 kalip="", beceri="ek bilgi belirleme"))

# 15 · Tip3k · kanıt · zor
S.append(Q("Tip3k", "zor", "metin",
 "Bir tarih öğretmeni sınıfta şunu söylemiştir: “Kuvayımilliye döneminde bazı birlikler TBMM'nin emirlerini dinlemiyordu. Bu nedenle TBMM'nin otoritesi tam olarak kurulamamıştı. "
 "Düzenli ordunun kurulmasıyla bu sorun büyük ölçüde çözüldü.”\n\n<b>Aşağıdakilerden hangisi öğretmenin ilk iki cümlesini destekleyen bir kanıttır?</b>",
 ["Çerkez Ethem'in TBMM'nin emrine uymayarak ayaklanması", "Londra Konferansı'na TBMM'nin davet edilmesi",
  "İstiklal Marşı'nın TBMM'de kabul edilmesi", "I. İnönü'de Yunan saldırısının durdurulması"], "A",
 "Çerkez Ethem'in düzenli orduya katılmayı reddedip ayaklanması, TBMM otoritesinin Kuvayımilliye üzerinde tam olmadığını gösterir.",
 "Desteklenecek yargı: 'Bazı birlikler TBMM'nin emirlerini dinlemiyordu.' Kanıt, emre itaatsizlik örneği olmalı.",
 "Cevap A.",
 {"B": "İlgisiz: Dış politikayla ilgilidir.", "C": "İlgisiz: Kültürel bir gelişmedir.",
  "D": "Ters yön: Düzenli ordunun başarısını gösterir; üçüncü cümleyi destekler."},
 kalip="bağlam", beceri="kanıt değerlendirme", baglam=True))

set_yaz(K, 5, S)
