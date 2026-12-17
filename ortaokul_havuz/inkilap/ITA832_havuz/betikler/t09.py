from o832 import *
S = []
TR = (25.8, 35.8, 45.9, 42.4)

# 1 · H1 · harita · kolay
S.append(Q("H1", "kolay", "şema",
 "Yukarıdaki haritada Millî Mücadele'de savaşların yapıldığı bazı yerler numaralandırılmıştır.\n\n<b>Numaralandırılan yerlerden hangisi Batı Cephesi'nde yer almaz?</b>",
 ["I", "II", "III", "IV"], "C",
 "Afyon, Sakarya ve İzmir Batı Cephesi'ndedir; Kars Doğu Cephesi'ndedir.",
 "III, haritanın doğu ucundaki Kars'tır; diğerleri Batı Anadolu'dadır.",
 "III. Cevap C.",
 {"A": "Batı'da: Afyon 1921 yazında kaybedilen, 1922'de kurtarılan şehirdir.", "B": "Batı'da: Sakarya Meydan Muharebesi'nin yeridir.", "D": "Batı'da: İzmir Yunan işgalinin başladığı ve 1922'de kurtarılan şehirdir."},
 kalip="görselli", beceri="harita okuma", kok_tipi="olumsuz", sira_sabit=True,
 gorsel=harita(TR, [("I", S_["Afyon"], "Afyon"), ("II", S_["Polatlı"], "Sakarya"), ("III", S_["Kars"], "Kars"), ("IV", S_["İzmir"], "İzmir")],
               yazilar=[("Karadeniz", (35.0, 41.75), 36), ("Akdeniz", (31.0, 36.15), 36)]), baz="harita:tr"))

# 2 · K1 · öncüllü · orta
S.append(Q("K1", "orta", "metin",
 "II. İnönü zaferinden sonra İtilaf devletleri, Türk-Yunan savaşında tarafsız kalacaklarını açıkladı.\n\n"
 "Bu bilgiye göre,\nI. İtilaf devletleri TBMM'yi savaşan bir taraf olarak dikkate almıştır.\nII. Yunanistan'ın kesin zafer kazanacağına olan inanç zayıflamıştır.\n"
 "III. İtilaf devletleri Yunanistan'a karşı savaşa girmiştir.\n\n<b>yargılarından hangilerine ulaşılabilir?</b>",
 ["Yalnız I", "I ve II", "II ve III", "I, II ve III"], "B",
 "Tarafsızlık açıklaması TBMM'nin savaşan taraf olarak görüldüğünü ve Yunanistan'a güvenin azaldığını gösterir.",
 "I: Tarafsızlık iki savaşan tarafı varsayar. II: Zaferden sonra İtilaf devletlerinin geri durması. III: Tarafsızlık savaşa girmek değildir.",
 "I ve II. Cevap B.",
 {"A": "Eksik çıkarım: Zaferden hemen sonra geri durma II'yi destekler.", "C": "Kavram yanılgısı: Tarafsızlık savaşa girmek anlamına gelmez.",
  "D": "Kavram yanılgısı: III tarafsızlıkla çelişir."},
 kalip="öncüllü", kok_tipi="öncüllü"))

# 3 · K2 · sahne · kolay
S.append(Q("K2", "kolay", "resim",
 "Yukarıdaki görselde, Kütahya-Eskişehir Savaşları'ndan sonra Sakarya Nehri'nin doğusuna çekilen Türk birliklerinin top, cephane ve malzemeyi kağnılarla taşıması canlandırılmıştır.\n\n"
 "<b>Çekilme sırasında malzemenin geride bırakılmadan taşınmasının amacı aşağıdakilerden hangisidir?</b>",
 ["Ordunun savaş gücünü korumak ve düşmana silah bırakmamak", "Malzemeyi Yunan ordusuna teslim etmek",
  "Malzemeyi İstanbul'a göndermek", "Savaşı bitirip askerleri terhis etmek"], "A",
 "Çekilme, ordunun yok olmasını önlemek ve gücünü koruyarak Sakarya'da yeniden savaşmak için yapılmıştır.",
 "Görsel: Doğuya yönelmiş kol, kağnılarda malzeme.",
 "Cevap A.",
 {"B": "Ters ilişki: Amaç düşmana malzeme bırakmamaktır.", "C": "Yön hatası: İstanbul işgal altındadır; ordu doğuya çekilmiştir.",
  "D": "Ters ilişki: Ordu yeni bir savaşa hazırlanmıştır."},
 kalip="görselli", beceri="görsel yorumlama",
 gorsel=sahne("ITA.8.3.2", "yuruyus", yazilar=[((60, 40, 640, 90), "Temmuz 1921 · Sakarya'ya doğru", 38)]), baz="ITA832_V05"))

# 4 · K3 · olumsuz · zor
S.append(Q("K3", "zor", "metin",
 "Kuvayımilliye önderlerinden Çerkez Ethem, düzenli ordunun kurulması sürecinde TBMM ile karşı karşıya geldi.\n\n<b>Çerkez Ethem ile ilgili aşağıdakilerden hangisi söylenemez?</b>",
 ["Birliklerini düzenli orduya katmayı reddetmiştir.", "TBMM'ye karşı ayaklanmıştır.",
  "Yenilgiye uğrayınca Yunanlılara sığınmıştır.", "Birlikleri I. İnönü'de Türk ordusunun en büyük gücünü oluşturmuştur."], "D",
 "Çerkez Ethem düzenli orduya katılmamış, ayaklanmış ve Yunanlılara sığınmıştır; I. İnönü'de düzenli ordu savaşmıştır.",
 "A, B, C doğrudur. D, Çerkez Ethem'in TBMM'ye karşı olduğu gerçeğiyle çelişir.",
 "D. Cevap D.",
 {"A": "Söylenebilir: Düzenli orduya katılmayı reddetmiştir.", "B": "Söylenebilir: TBMM'ye karşı ayaklanmıştır.",
  "C": "Söylenebilir: Yunanlılara sığınmıştır."},
 kalip="", kok_tipi="olumsuz"))

# 5 · K4 · grafik hesaplama · orta
S.append(Q("K4", "orta", "grafik",
 "Yukarıdaki grafikte bazı yerlerin İzmir'e yaklaşık kara yolu uzaklıkları verilmiştir. Yunan ordusu 1921 yazında Eskişehir'den Sakarya Nehri kıyısındaki Polatlı yakınlarına kadar ilerlemiştir.\n\n"
 "<b>Grafiğe göre Yunan ordusu Eskişehir'den Polatlı'ya kadar yaklaşık kaç km ilerlemiştir?</b>",
 ["80", "120", "150", "350"], "C",
 "Kütahya-Eskişehir'den sonra Yunan ordusu Sakarya'ya kadar ilerlemiştir.",
 "Polatlı 560 - Eskişehir 410 = 150 km.",
 "150 km. Cevap C.",
 {"A": "Yanlış çubuk: Afyon (330) ile Eskişehir (410) arası alınmış.", "B": "Yanlış çubuk: Uşak (210) ile Afyon (330) arası alınmış.",
  "D": "Yanlış çubuk: Uşak (210) ile Polatlı (560) arası alınmış."},
 kalip="grafikli", beceri="grafik okuma", sira_sabit=True,
 gorsel=cubuk(["Uşak", "Afyon", "Eskişehir", "Polatlı"], [210, 330, 410, 560], "İzmir'e uzaklık (km, yaklaşık)", baslik="Yunan ordusunun ilerleyiş yolu üzerindeki yerler", ylim=(0, 640)), baz="grafik"))

# 6 · K5 · çok sütunlu · orta
S.append(Q("K5", "orta", "metin",
 "Yunan ordusu 1921 yılının ilk aylarında İnönü'ye iki kez saldırmıştır.\n\n<b>Yunan ordusunun bu iki saldırıdaki temel amacı aşağıdakilerin hangisinde doğru verilmiştir?</b>",
 ["I. İnönü: Çerkez Ethem isyanının yarattığı karışıklıktan yararlanmak — II. İnönü: Londra'da kabul edilmeyen Sevr'i zorla kabul ettirmek",
  "I. İnönü: Londra'da kabul edilmeyen Sevr'i zorla kabul ettirmek — II. İnönü: Çerkez Ethem isyanından yararlanmak",
  "I. İnönü: İtalyanları Anadolu'dan çıkarmak — II. İnönü: Ankara Antlaşması'nı bozmak",
  "I. İnönü: Doğu Cephesi'ne yardım etmek — II. İnönü: Mudanya Ateşkesi'ni uygulatmak"], "A",
 "I. İnönü'de Yunanlılar Çerkez Ethem karışıklığından yararlanmak, II. İnönü'de Londra'da reddedilen Sevr'i zorla kabul ettirmek istemiştir.",
 "Sıra önemli: Ethem isyanı Ocak 1921'den önce, Londra Konferansı Mart 1921'den önce.",
 "Cevap A.",
 {"B": "Kronoloji: İki amaç yer değiştirmiş; Londra Konferansı I. İnönü'den sonradır.", "C": "Hatalı amaç: Yunanistan İtalyanlarla savaşmamıştır; Ankara Antlaşması Fransa ile Ekim 1921'dedir.",
  "D": "Hatalı amaç: Doğu Cephesi'nde Ermenilerle savaşılmıştır; Mudanya 1922'dedir."},
 kalip="uzun şıklı", beceri="karşılaştırma", uzun=True))

# 7 · K6 · eşleştirme · kolay
S.append(Q("K6", "kolay", "şema",
 "Yukarıda solda Batı Cephesi dönemine ait bazı kişiler, sağda bu kişilerle ilgili bilgiler verilmiştir.\n\n<b>Kişiler ile bilgiler nasıl eşleştirilmelidir?</b>",
 ["1-b, 2-d, 3-a, 4-c", "1-d, 2-b, 3-a, 4-c", "1-b, 2-d, 3-c, 4-a", "1-a, 2-d, 3-b, 4-c"], "A",
 "Refet Bey güneydeki cephenin komutanı; Kral Konstantin 1921 yazında cepheye gelen Yunan kralı; Tevfik Paşa Londra'da İstanbul heyetinin başkanı; Ali Fuat Paşa Moskova'ya büyükelçi.",
 "1 → b · 2 → d · 3 → a · 4 → c.",
 "Cevap A.",
 {"B": "Yer değiştirme: Refet Bey ile Kral Konstantin karıştırılmış.", "C": "Yer değiştirme: Tevfik Paşa ile Ali Fuat Paşa karıştırılmış.",
  "D": "Kayma: Refet Bey ile Tevfik Paşa karıştırılmış."},
 kalip="görselli", beceri="eşleştirme", sira_sabit=True,
 gorsel=eslestir(["Refet Bey", "Kral Konstantin", "Tevfik Paşa", "Ali Fuat Paşa"],
                 ["Londra'da İstanbul Hükûmeti heyetinin başkanıydı.", "Batı Cephesi'nin güney bölümünün komutanıydı.",
                  "Moskova'ya büyükelçi olarak gönderildi.", "1921 yazında Yunan ordusunun başında cepheye geldi."]), baz="ITA832_V17"))

# 8 · K7 · sıralama · orta
S.append(Q("K7", "orta", "şema",
 "Yukarıdaki kartlarda Londra Konferansı sürecine ait gelişmeler karışık olarak verilmiştir.\n\n<b>Bu gelişmelerin oluş sırası aşağıdakilerden hangisidir?</b>",
 ["II - I - IV - III", "I - II - IV - III", "II - I - III - IV", "II - IV - I - III"], "A",
 "Çağrı → TBMM heyetinin Misakımillî'yi savunması → konferansın sonuçsuz dağılması → Bekir Sami Bey'in antlaşmalarının TBMM'de reddi.",
 "II (davet) → I (konferansta savunma) → IV (dağılma, 12 Mart) → III (TBMM'nin onaylamaması, sonrası).",
 "Cevap A.",
 {"B": "Mantık hatası: Heyet çağrılmadan konferansta konuşamaz.", "C": "Kronoloji: Antlaşmaların reddi konferans dağıldıktan sonradır.",
  "D": "Mantık hatası: Konferans, heyet görüşlerini anlatmadan dağılmış sanılmış."},
 kalip="görselli", beceri="kronoloji", sira_sabit=True,
 gorsel=kartlar(["TBMM heyeti Misakımillî'yi savundu.", "İtilaf devletleri TBMM'yi konferansa çağırdı.",
                 "Bekir Sami Bey'in antlaşmalarını TBMM onaylamadı.", "Konferans bir sonuç alınamadan dağıldı."], fs=36), baz="ITA832_V15"))

# 9 · K8 · eksik (dallanma) · kolay
S.append(Q("K8", "kolay", "şema",
 "Yukarıdaki şemada Kütahya-Eskişehir yenilgisinin sonuçları verilmiş, biri soru işaretiyle boş bırakılmıştır.\n\n<b>Soru işaretli kutuya aşağıdakilerden hangisi yazılmalıdır?</b>",
 ["Türk ordusu Sakarya Nehri'nin doğusuna çekildi.", "İtalyanlar Anadolu'dan çekilmeye başladı.",
  "Teşkilat-ı Esasiye Kanunu kabul edildi.", "Londra Konferansı toplandı."], "A",
 "Kütahya-Eskişehir yenilgisinden sonra şehirler kaybedilmiş, ordu Sakarya'nın doğusuna çekilmiş, mecliste eleştiriler artmıştır.",
 "Diğer kutular: şehirlerin kaybı, eleştiriler. Eksik halka: çekilme.",
 "Cevap A.",
 {"B": "Karıştırılan savaş: II. İnönü'nün sonucudur.", "C": "Karıştırılan savaş: I. İnönü'den sonradır.", "D": "Karıştırılan savaş: I. İnönü'nün sonucudur."},
 kalip="görselli", beceri="neden-sonuç",
 gorsel=dallan("Kütahya-Eskişehir\nyenilgisi (Temmuz 1921)", ["Eskişehir, Kütahya ve Afyon kaybedildi.", "?", "TBMM'de eleştiriler arttı."]), baz="ITA832_V10"))

# 10 · K10 · hata (Venn) · orta
S.append(Q("K10", "orta", "şema",
 "Bir öğrenci Kuvayımilliye ile düzenli orduyu yukarıdaki Venn şemasında karşılaştırmış, bilgileri numaralandırmıştır. Bilgilerden biri yanlış alana yazılmıştır.\n\n"
 "<b>Yanlış alana yazılan bilgi hangisidir?</b>",
 ["1", "3", "5", "6"], "D",
 "Komutanlarını kendilerinin seçmesi Kuvayımilliye'ye özgüdür; düzenli orduda komutanları TBMM Hükûmeti atar.",
 "Sağ alan (düzenli ordu) 6: 'Komutanlarını kendileri seçti' → Kuvayımilliye alanına yazılmalıydı.",
 "6. Cevap D.",
 {"A": "Doğru yerleştirme: Bölgesel kuruluş Kuvayımilliye'ye özgüdür.", "B": "Doğru yerleştirme: İkisi de işgale karşı savaşmıştır.",
  "C": "Doğru yerleştirme: Tek merkezden yönetim düzenli orduya özgüdür."},
 kalip="görselli", beceri="hata bulma", sira_sabit=True,
 gorsel=venn("Kuvayımilliye", "Düzenli ordu", "1. Bölgesel kuruldu\n2. Gönüllülerden oluştu", "3. İşgale karşı savaştı\n4. Vatanı savundu",
             "5. Tek merkezden yönetildi\n6. Komutanlarını kendileri seçti", fs=28), baz="ITA832_V11"))

# 11 · K13 · görüş · kolay
S.append(Q("K13", "kolay", "şema",
 "Mustafa Kemal, II. İnönü zaferinden sonra İsmet Paşa'ya gönderdiği telgrafta “Siz orada yalnız düşmanı değil, milletin makûs talihini de yendiniz.” demiştir. "
 "Yukarıdaki balonlarda iki öğrencinin bu sözle ilgili yorumları verilmiştir.\n\n<b>Öğrencilerin yorumlarıyla ilgili aşağıdakilerden hangisi doğrudur?</b>",
 ["Yalnız Emre'nin yorumu doğrudur.", "Yalnız Elif'in yorumu doğrudur.", "İki yorum da doğrudur.", "İki yorum da yanlıştır."], "A",
 "Makûs talih, uzun süredir yaşanan yenilgileri anlatır; söz savaşın tamamen bittiğini söylemez.",
 "Emre (D) · Elif (Y: savaş Büyük Taarruz'a kadar sürmüştür).",
 "Cevap A.",
 {"B": "Ters değerlendirme: Savaş II. İnönü ile bitmemiştir.", "C": "Hatalı değerlendirme: Elif'in yorumu yanlıştır.",
  "D": "Hatalı değerlendirme: Emre'nin yorumu sözün anlamına uygundur."},
 kalip="görselli", beceri="görüş değerlendirme", sira_sabit=True,
 gorsel=ogrenciler(["emre", "elif"], ["“Makûs talih” sözü, uzun süredir kaybedilen savaşlara gönderme yapar.", "Bu söz, Millî Mücadele'nin tamamen kazanıldığını anlatır."], fs=38), baz="ogrenciler"))

# 12 · Tip3c · ek bilgi · zor
S.append(Q("Tip3c", "zor", "metin",
 "Bir öğrenci şu sonuca ulaşmıştır: “I. İnönü zaferi, TBMM'nin Çerkez Ethem'e karşı yürüttüğü mücadeleyi de kolaylaştırmıştır.”\n\n"
 "<b>Öğrencinin bu sonuca ulaşabilmesi için aşağıdakilerden hangisini bilmesi gerekir?</b>",
 ["Çerkez Ethem'in Yunanlılarla iş birliği yaptığını", "Çerkez Ethem'in Kuvayımilliye önderlerinden olduğunu",
  "I. İnönü'nün Ocak 1921'de yapıldığını", "I. İnönü'de Batı Cephesi komutanının İsmet Bey olduğunu"], "A",
 "Çerkez Ethem Yunanlılara sığınmış ve onlarla birlikte hareket etmişti; Yunan ordusunun yenilmesi onun da dayanağını zayıflattı.",
 "Bir savaş zaferinin bir isyanı etkilemesi için isyancının düşmanla bağlantısı bilinmelidir.",
 "Cevap A.",
 {"B": "Doğru ama yetersiz: Önder olması zaferle bağlantısını göstermez.", "C": "Doğru ama ilgisiz: Tarih bağlantı kurmaz.",
  "D": "Doğru ama ilgisiz: Komutan bilgisi isyanla ilgili değildir."},
 kalip="", beceri="ek bilgi belirleme"))

# 13 · Tip3d · düzelt · zor
S.append(Q("Tip3d", "zor", "metin",
 "Bir öğrencinin sunumunda şu cümle yer almaktadır: “Kütahya-Eskişehir yenilgisinden sonra İtalyanlar Anadolu'dan çekilmeye başladı.”\n\n"
 "<b>Bu cümlenin doğru olması için aşağıdaki düzeltmelerden hangisi yapılmalıdır?</b>",
 ["“Kütahya-Eskişehir yenilgisinden” yerine “II. İnönü zaferinden” yazılmalıdır.", "“İtalyanlar” yerine “Fransızlar” yazılmalıdır.",
  "“Anadolu'dan” yerine “Doğu Trakya'dan” yazılmalıdır.", "“çekilmeye” yerine “ilerlemeye” yazılmalıdır."], "A",
 "İtalyanlar II. İnönü zaferinden (Nisan 1921) sonra çekilmeye başlamıştır.",
 "Hatalı öğe gelişmenin zamanı/nedenidir.",
 "Cevap A.",
 {"B": "Kronoloji: Fransızlar Ankara Antlaşması (Ekim 1921) ile, Sakarya'dan sonra çekilmiştir.", "C": "Hatalı yer: İtalyanlar Doğu Trakya'da bulunmuyordu.",
  "D": "Ters ilişki: İtalyanlar ilerlememiş, çekilmiştir."},
 kalip="", beceri="hatalı ifade düzeltme"))

# 14 · Tip3k · kanıt · orta
S.append(Q("Tip3k", "orta", "metin",
 "Bir tarih kitabında şu yargı yer almaktadır: “Yunanistan, Anadolu'daki savaşı büyük ölçüde İngiltere'nin desteğine güvenerek sürdürüyordu. "
 "Bu destek olmadan Yunan ordusunun Batı Anadolu'nun içlerine ilerlemesi zordu.”\n\n<b>Aşağıdakilerden hangisi bu yargıyı destekleyen bir kanıttır?</b>",
 ["Yunan ordusunun Haziran 1920'deki genel saldırıyı İngiltere'nin onayıyla yapması", "Afganistan'ın TBMM'yi tanıması",
  "Teşkilat-ı Esasiye'nin kabul edilmesi", "Çerkez Ethem'in Yunanlılara sığınması"], "A",
 "Yunan genel saldırısı İngiltere'nin onayıyla Milne Hattı aşılarak yapılmıştır.",
 "Yargı İngiltere-Yunanistan ilişkisi üzerine; kanıt bu ilişkiyi göstermelidir.",
 "Cevap A.",
 {"B": "İlgisiz: TBMM'nin dış ilişkisidir.", "C": "İlgisiz: TBMM'nin iç düzenlemesidir.",
  "D": "Yanlış ilişki: Bir isyancının Yunanlılara sığınması İngiliz desteğini göstermez."},
 kalip="bağlam", beceri="kanıt değerlendirme", baglam=True))

# 15 · S1 · belge (telgraf) · zor
S.append(Q("S1", "zor", "belge",
 "Yukarıdaki telgraf, Batı Cephesi Komutanlığı'ndan Ankara'ya gönderilmiş gibi düzenlenmiş temsilî bir metindir.\n\n"
 "<b>Telgrafta sözü edilen savaş ve bu savaştan sonra yaşanan bir gelişme aşağıdakilerin hangisinde birlikte doğru verilmiştir?</b>",
 ["II. İnönü — İtalyanların Anadolu'dan çekilmeye başlaması", "I. İnönü — İtalyanların Anadolu'dan çekilmeye başlaması",
  "II. İnönü — Teşkilat-ı Esasiye'nin kabul edilmesi", "Sakarya — Londra Konferansı'nın toplanması"], "A",
 "Telgraf 31 Mart 1921 tarihli ve Londra Konferansı'ndan sonradır: II. İnönü. Bu zaferden sonra İtalyanlar çekilmeye başlamıştır.",
 "Tarih (31 Mart 1921) ve 'ikinci kez' ifadesi II. İnönü'yü gösterir.",
 "Cevap A.",
 {"B": "Yanlış savaş: I. İnönü Ocak 1921'dedir; telgraf 'ikinci kez' diyor.", "C": "Yanlış sonuç: Teşkilat-ı Esasiye I. İnönü'den sonradır.",
  "D": "Kronoloji: Sakarya Ağustos 1921'dedir; Londra Konferansı ondan önce toplanmıştır."},
 kalip="görselli", beceri="belge yorumlama",
 gorsel=belge_("telgraf", ["BATI CEPHESİ KOMUTANLIĞI · 31 MART 1921", "ANKARA'YA", "Düşman İnönü mevzilerimize ikinci kez saldırmıştır.",
                           "Bütün saldırılar püskürtülmüştür.", "Düşman ağır kayıplarla geri çekilmektedir.", "Ordumuz düşmanı izlemektedir.", "İSMET"], fs=34), baz="telgraf"))

set_yaz(K, 9, S)
