from o832 import *
S = []

# 1 · H1 · harita · kolay
S.append(Q("H1", "kolay", "şema",
 "Yukarıdaki haritada Batı Cephesi'ndeki bazı yerler numaralandırılmıştır.\n\n"
 "<b>Yunan ordusunun 1921 yılının ilk aylarında iki kez saldırıp iki kez durdurulduğu yer haritada hangi numarayla gösterilmiştir?</b>",
 ["I", "II", "III", "IV"], "A",
 "Yunan ordusu Ocak 1921'de ve Mart-Nisan 1921'de İnönü'de durdurulmuştur.",
 "I. ve II. İnönü savaşları Eskişehir'in batısındaki İnönü mevkiinde yapılmıştır: I.",
 "Cevap A.",
 {"B": "Kronoloji: Bursa 1920 yazında işgal edilmiş bir şehirdir; Yunan saldırıları buradan başlamıştır.", "C": "Yakın yer karışıklığı: Kütahya, Kütahya-Eskişehir Savaşları'nın yapıldığı yerdir.",
  "D": "Kronoloji: Sakarya'da savaş Ağustos-Eylül 1921'de yapılmıştır."},
 kalip="görselli", beceri="harita okuma", sira_sabit=True,
 gorsel=bati([("I", S_["İnönü"], "İnönü"), ("II", S_["Bursa"], "Bursa"), ("III", S_["Kütahya"], "Kütahya"), ("IV", S_["Polatlı"], "Sakarya")], bbox=(28.4, 38.9, 32.9, 40.7)), baz="harita:bati"))

# 2 · K1 · öncüllü (bağlam) · orta
S.append(Q("K1", "orta", "metin",
 "Düzenli ordu kurulurken Kuvayımilliye önderlerinden Çerkez Ethem, birliklerini düzenli orduya katmayı reddederek TBMM'ye karşı ayaklandı. "
 "Yenilgiye uğrayınca Yunanlılara sığındı. Yunan ordusu da Türk tarafındaki bu karışıklıktan yararlanmak amacıyla Ocak 1921'de saldırıya geçti.\n\n"
 "Bu bilgilere göre,\nI. İç karışıklıklar düşmanın saldırı kararını etkilemiştir.\nII. Düzenli orduya geçiş bazı çevrelerin direnişiyle karşılaşmıştır.\n"
 "III. Çerkez Ethem, Yunanlılara karşı TBMM saflarında savaşmayı sürdürmüştür.\n\n<b>yargılarından hangilerine ulaşılabilir?</b>",
 ["Yalnız I", "I ve II", "II ve III", "I, II ve III"], "B",
 "Çerkez Ethem isyanı düzenli orduya geçişe karşı bir direniştir; Yunan ordusu bu karışıklıktan yararlanmak için I. İnönü'de saldırmıştır.",
 "I: 'karışıklıktan yararlanmak amacıyla'. II: 'katmayı reddederek ayaklandı'. III: Metne göre Yunanlılara sığınmıştır.",
 "I ve II. Cevap B.",
 {"A": "Eksik çıkarım: Ayaklanma II'yi doğrudan destekler.", "C": "Metinle çelişki: Çerkez Ethem Yunanlılara sığınmıştır.",
  "D": "Metinle çelişki: III metindeki bilgiye aykırıdır."},
 kalip="öncüllü + bağlam", kok_tipi="öncüllü", baglam=True))

# 3 · K2 · sahne · kolay
S.append(Q("K2", "kolay", "resim",
 "Yukarıdaki görselde Mart 1921'de İnönü mevzilerindeki Türk birlikleri canlandırılmıştır. Bu tarihte Yunan ordusu ikinci kez İnönü'ye saldırmıştı.\n\n"
 "<b>Görseldeki savaştan kısa süre önce yaşanan ve Yunan ordusunun bu saldırıyı başlatmasında etkili olan gelişme aşağıdakilerden hangisidir?</b>",
 ["Londra Konferansı'nda TBMM'nin Sevr Antlaşması'nı kabul etmemesi", "Türk ordusunun Sakarya Nehri'nin doğusuna çekilmesi",
  "Mudanya Ateşkes Antlaşması'nın imzalanması", "Sakarya Meydan Muharebesi'nin kazanılması"], "A",
 "Londra Konferansı (Şubat-Mart 1921) sonuçsuz kalınca İtilaf devletlerinin desteklediği Yunan ordusu Mart 1921'de yeniden saldırmıştır.",
 "Görsel: İnönü, Mart 1921. Hemen öncesindeki gelişme Londra Konferansı'dır.",
 "Cevap A.",
 {"B": "Kronoloji: Çekilme Temmuz 1921'dedir.", "C": "Kronoloji: Mudanya Ekim 1922'dedir.", "D": "Kronoloji: Sakarya Ağustos-Eylül 1921'dedir."},
 kalip="görselli", beceri="görsel yorumlama",
 gorsel=sahne("ITA.8.3.2", "inonu_siper", yazilar=[((60, 40, 520, 90), "İnönü · Mart 1921", 40)]), baz="ITA832_V04"))

# 4 · K3 · olumsuz · zor
S.append(Q("K3", "zor", "metin",
 "Temmuz 1921'de Yunan ordusu, Kral Konstantin'in de cepheye gelmesiyle güçlü bir saldırı başlattı ve Kütahya-Eskişehir Savaşları'nda Türk ordusunu yendi.\n\n"
 "<b>Aşağıdakilerden hangisi Kütahya-Eskişehir Savaşları'nın sonuçlarından biri değildir?</b>",
 ["Eskişehir, Kütahya ve Afyon'un kaybedilmesi", "Türk ordusunun Sakarya Nehri'nin doğusuna çekilmesi",
  "TBMM'de Mustafa Kemal'e yönelik eleştirilerin artması", "İtalyanların Anadolu'daki işgal bölgelerinden çekilmeye başlaması"], "D",
 "İtalyanların çekilmesi II. İnönü'nün (Nisan 1921) sonucudur. Kütahya-Eskişehir'in sonuçları: şehirlerin kaybı, çekilme, eleştiriler.",
 "A, B ve C Temmuz 1921 yenilgisinin doğrudan sonuçlarıdır.",
 "D. Cevap D.",
 {"A": "Sonuçtur: Üç şehir Yunan ordusunun eline geçmiştir.", "B": "Sonuçtur: Mustafa Kemal'in emriyle ordu çekilmiştir.",
  "C": "Sonuçtur: Yenilgi TBMM'de eleştirilere yol açmıştır."},
 kalip="", kok_tipi="olumsuz"))

# 5 · K4 · hesaplama (grafik) · orta
S.append(Q("K4", "orta", "grafik",
 "Yukarıdaki grafikte Batı Cephesi'ndeki üç savaşın yaklaşık süreleri gün olarak verilmiştir.\n\n<b>Grafiğe göre aşağıdakilerden hangisi doğrudur?</b>",
 ["Kütahya-Eskişehir'in süresi, iki İnönü savaşının toplam süresine eşittir.", "II. İnönü, I. İnönü'nün üç katı sürmüştür.",
  "En kısa süren savaş, Türk ordusunun yenildiği savaştır.", "Üç savaşın toplam süresi 20 gündür."], "A",
 "I. İnönü 6-10 Ocak (5 gün), II. İnönü 23 Mart-1 Nisan (10 gün), Kütahya-Eskişehir 10-24 Temmuz 1921 (15 gün).",
 "5 + 10 = 15 → Kütahya-Eskişehir ile eşit. II. İnönü 2 kat; en kısa I. İnönü (zafer); toplam 30.",
 "Cevap A.",
 {"B": "İşlem hatası: 10, 5'in iki katıdır.", "C": "Grafik okuma: En kısa süren savaş I. İnönü'dür ve zaferle sonuçlanmıştır.",
  "D": "İşlem hatası: 5 + 10 + 15 = 30 gündür."},
 kalip="grafikli", beceri="grafik okuma",
 gorsel=cubuk(["I. İnönü", "II. İnönü", "Kütahya-Eskişehir"], [5, 10, 15], "Süre (gün, yaklaşık)", baslik="Batı Cephesi'nde savaşların süresi", ylim=(0, 18)), baz="grafik"))

# 6 · K5 · çok sütunlu · kolay
S.append(Q("K5", "kolay", "metin",
 "İtilaf devletlerinin Şubat 1921'de topladığı konferansa TBMM de bir heyet gönderdi.\n\n"
 "<b>Bu konferansla ilgili bilgiler aşağıdakilerin hangisinde doğru verilmiştir?</b>",
 ["Konferans: Londra — TBMM heyeti başkanı: Bekir Sami Bey — Sonuç: Sonuç alınamadan dağıldı.",
  "Konferans: Londra — TBMM heyeti başkanı: İsmet Paşa — Sonuç: Türk-Yunan barışı imzalandı.",
  "Konferans: Lozan — TBMM heyeti başkanı: Bekir Sami Bey — Sonuç: Sonuç alınamadan dağıldı.",
  "Konferans: Londra — TBMM heyeti başkanı: Bekir Sami Bey — Sonuç: Sevr Antlaşması kabul edildi."], "A",
 "Londra Konferansı'nda TBMM heyetinin başkanı Bekir Sami Bey'dir; konferans sonuçsuz kalmıştır.",
 "Üç sütun ayrı ayrı denetlenir: yer Londra, başkan Bekir Sami Bey, sonuç sonuçsuz.",
 "Cevap A.",
 {"B": "Karıştırılan kişi ve sonuç: İsmet Paşa Lozan'da başkandır; Londra'da barış yapılmamıştır.",
  "C": "Karıştırılan konferans: Lozan 1922-1923'tedir.", "D": "Hatalı sonuç: TBMM Sevr'i hiçbir zaman kabul etmemiştir."},
 kalip="uzun şıklı", beceri="karşılaştırma", uzun=True))

# 7 · K6 · eşleştirme · orta
S.append(Q("K6", "orta", "şema",
 "Yukarıda solda bazı devletler, sağda II. İnönü zaferinden sonra bu devletlerin tutumlarına ilişkin bilgiler verilmiştir. Sağdaki bilgilerden biri açıkta kalacaktır.\n\n"
 "<b>Devletler ile tutumlar nasıl eşleştirilmelidir?</b>",
 ["1-a, 2-b, 3-c", "1-b, 2-a, 3-c", "1-a, 2-d, 3-c", "1-c, 2-b, 3-a"], "A",
 "II. İnönü'den sonra İtalya çekilmeye başlamış, Fransa Ankara'ya temsilci göndermiş, İtilaf devletleri tarafsızlıklarını açıklamıştır.",
 "1 İtalya → a · 2 Fransa → b · 3 İtilaf devletleri → c · d (ilk Müslüman devlet: Afganistan) açıkta.",
 "Cevap A.",
 {"B": "Yer değiştirme: İtalya ile Fransa'nın tutumları karıştırılmış.", "C": "Karıştırılan devlet: TBMM'yi tanıyan ilk Müslüman devlet Afganistan'dır.",
  "D": "Kayma: İtalya ile İtilaf devletlerinin tutumu karıştırılmış."},
 kalip="görselli", beceri="eşleştirme", sira_sabit=True,
 gorsel=eslestir(["İtalya", "Fransa", "İtilaf devletleri"],
                 ["Anadolu'dan çekilmeye başladı.", "TBMM ile görüşmek için Ankara'ya temsilci gönderdi.",
                  "Türk-Yunan savaşında tarafsız kaldığını açıkladı.", "TBMM'yi tanıyan ilk Müslüman devlet oldu."]), baz="ITA832_V17"))

# 8 · K7 · sıralama · zor
S.append(Q("K7", "zor", "şema",
 "Yukarıdaki kartlarda 1920-1921 yıllarında Batı Cephesi'nde yaşanan gelişmeler karışık olarak verilmiştir.\n\n<b>Bu gelişmelerin oluş sırası aşağıdakilerden hangisidir?</b>",
 ["III - I - II - IV", "I - III - II - IV", "III - II - I - IV", "II - III - I - IV"], "A",
 "Yunan genel saldırısı (yaz 1920) → Gediz baskını (Ekim 1920) → Çerkez Ethem isyanı (Aralık 1920-Ocak 1921) → I. İnönü (6-10 Ocak 1921).",
 "III (1920 yazı) → I (Ekim 1920) → II (Aralık 1920) → IV (Ocak 1921).",
 "Cevap A.",
 {"B": "Kronoloji: Gediz baskını Yunan genel saldırısından sonradır.", "C": "Kronoloji: Çerkez Ethem isyanı Gediz'den sonradır.",
  "D": "Kronoloji: İsyan, 1920 yazındaki Yunan saldırısından sonradır."},
 kalip="görselli", beceri="kronoloji", sira_sabit=True,
 gorsel=kartlar(["Gediz'de Yunan birliklerine yapılan baskın başarısız oldu.", "Çerkez Ethem TBMM'ye karşı ayaklandı.",
                 "Yunan ordusu Bursa ve Uşak'ı ele geçirdi.", "I. İnönü Savaşı kazanıldı."], fs=36), baz="ITA832_V15"))

# 9 · K8 · eksik halka (kavram) · kolay
S.append(Q("K8", "kolay", "şema",
 "Yukarıdaki kavram haritasında bir savaşa ait bilgiler verilmiş, savaşın adı soru işaretiyle gizlenmiştir.\n\n<b>Soru işaretli yere aşağıdakilerden hangisi yazılmalıdır?</b>",
 ["I. İnönü Savaşı", "II. İnönü Savaşı", "Kütahya-Eskişehir Savaşları", "Sakarya Meydan Muharebesi"], "A",
 "I. İnönü Ocak 1921'de İsmet Bey komutasında kazanılmış, düzenli ordunun ilk zaferi olmuş, Teşkilat-ı Esasiye'nin kabulüne zemin hazırlamıştır.",
 "Dallar: Ocak 1921, İsmet Bey, düzenli ordunun ilk zaferi, Teşkilat-ı Esasiye.",
 "Cevap A.",
 {"B": "Yakın kavram: II. İnönü Mart-Nisan 1921'dedir; ilk zafer değildir.", "C": "Ters sonuç: Kütahya-Eskişehir yenilgidir.",
  "D": "Kronoloji: Sakarya Ağustos-Eylül 1921'dedir; komutan Mustafa Kemal'dir."},
 kalip="görselli", beceri="kavram",
 gorsel=kavram("?", ["Ocak 1921", "İsmet Bey", "Düzenli ordunun ilk zaferi", "Teşkilat-ı Esasiye'ye zemin"], fs=40), baz="ITA832_V20"))

# 10 · K9 · D/Y · zor
S.append(Q("K9", "zor", "metin",
 "I. Afganistan, TBMM Hükûmeti'ni tanıyan ilk Müslüman devlettir.\nII. İstiklal Marşı, II. İnönü Savaşı'ndan sonra kabul edilmiştir.\n"
 "III. Moskova Antlaşması, Londra Konferansı başlamadan önce imzalanmıştır.\nIV. I. İnönü'den sonra İsmet Bey'e generallik (paşalık) rütbesi verilmiştir.\n\n"
 "<b>Yukarıdaki ifadeler sırasıyla doğru (D) ya da yanlış (Y) olarak değerlendirildiğinde hangi sıralama elde edilir?</b>",
 ["D - Y - Y - D", "D - D - Y - D", "D - Y - D - D", "Y - Y - Y - D"], "A",
 "Afganistan Mart 1921'de TBMM'yi tanıdı. İstiklal Marşı 12 Mart 1921'de, II. İnönü'den (23 Mart) önce kabul edildi. Londra Konferansı 21 Şubat 1921'de başlamış, Moskova Antlaşması ise 16 Mart 1921'de imzalanmıştır. İsmet Bey I. İnönü'den sonra paşa oldu.",
 "I D · II Y (12 Mart < 23 Mart) · III Y (konferans 21 Şubat'ta başladı, Moskova 16 Mart) · IV D.",
 "D - Y - Y - D. Cevap A.",
 {"B": "Kronoloji: İstiklal Marşı II. İnönü'den sonra sanılmış.", "C": "Kronoloji: Moskova Antlaşması konferanstan önce sanılmış.",
  "D": "Hatalı bilgi: Afganistan'ın ilk tanıyan Müslüman devlet olduğu yanlış sanılmış."},
 kalip="", beceri="doğru-yanlış", sira_sabit=True))

# 11 · K10 · hata bulma (Venn) · orta
S.append(Q("K10", "orta", "şema",
 "Bir öğrenci I. ve II. İnönü savaşlarını yukarıdaki Venn şemasıyla karşılaştırmış, bilgileri numaralandırmıştır. Bilgilerden biri yanlış alana yazılmıştır.\n\n"
 "<b>Yanlış alana yazılan bilgi hangisidir?</b>",
 ["2", "3", "5", "6"], "C",
 "Londra Konferansı I. İnönü'den sonra toplanmıştır; II. İnönü'ye değil I. İnönü'ye ait bir sonuçtur.",
 "Sağ alan (II. İnönü) 5: 'Londra Konferansı'na yol açtı' → I. İnönü alanına yazılmalıydı.",
 "5. Cevap C.",
 {"A": "Doğru yerleştirme: Teşkilat-ı Esasiye I. İnönü'den sonradır.", "B": "Doğru yerleştirme: İki savaşta da komutan İsmet'tir.",
  "D": "Doğru yerleştirme: İtalyanlar II. İnönü'den sonra çekilmeye başlamıştır."},
 kalip="görselli", beceri="hata bulma", sira_sabit=True,
 gorsel=venn("I. İnönü", "II. İnönü", "1. Ocak 1921\n2. Teşkilat-ı Esasiye'ye zemin", "3. Komutan İsmet\n4. Düzenli ordu kazandı",
             "5. Londra Konferansı'na yol açtı\n6. İtalyanlar çekilmeye başladı", fs=28), baz="ITA832_V11"))

# 12 · K13 · görüş · orta
S.append(Q("K13", "orta", "şema",
 "Londra Konferansı sırasında TBMM heyetinin başkanı Bekir Sami Bey, İngiltere, Fransa ve İtalya ile ayrı ayrı antlaşmalar imzaladı. "
 "Yukarıdaki balonlarda iki öğrencinin bu konudaki görüşleri verilmiştir.\n\n<b>Öğrencilerin görüşleriyle ilgili aşağıdakilerden hangisi doğrudur?</b>",
 ["Yalnız Ali'nin görüşü doğrudur.", "Yalnız Can'ın görüşü doğrudur.", "İki öğrencinin görüşü de doğrudur.", "İki öğrencinin görüşü de yanlıştır."], "C",
 "TBMM bu antlaşmaları Misakımillî'ye aykırı bularak onaylamamış; Bekir Sami Bey görevinden ayrılmıştır.",
 "Ali: TBMM onaylamadı (D). Can: TBMM Misakımillî'den taviz vermeme kararlılığındaydı (D).",
 "Cevap C.",
 {"A": "Eksik değerlendirme: Can'ın yorumu Ali'nin bilgisinden doğru biçimde çıkar.", "B": "Eksik değerlendirme: Ali'nin bilgisi doğrudur.",
  "D": "Hatalı değerlendirme: TBMM'nin antlaşmaları onayladığı sanılmış."},
 kalip="görselli", beceri="görüş değerlendirme", sira_sabit=True,
 gorsel=ogrenciler(["ali", "can"], ["TBMM, bu antlaşmaları Misakımillî'ye aykırı bulduğu için onaylamadı.",
                                    "Bu durum, TBMM'nin Misakımillî'den taviz vermemeye kararlı olduğunu gösterir."], fs=38), baz="ITA832_V14"))

# 13 · Tip3d · düzelt · zor
S.append(Q("Tip3d", "zor", "metin",
 "Bir öğrencinin defterinde şu cümle yer almaktadır: “Kütahya-Eskişehir Savaşları'ndan sonra Türk ordusu, Mustafa Kemal'in emriyle Kızılırmak'ın doğusuna çekildi.”\n\n"
 "<b>Bu cümlenin doğru olması için aşağıdaki düzeltmelerden hangisi yapılmalıdır?</b>",
 ["“Kızılırmak” yerine “Sakarya Nehri” yazılmalıdır.", "“Kütahya-Eskişehir” yerine “II. İnönü” yazılmalıdır.",
  "“Mustafa Kemal” yerine “Çerkez Ethem” yazılmalıdır.", "“doğusuna” yerine “batısına” yazılmalıdır."], "A",
 "Ordu, Kütahya-Eskişehir'den sonra Sakarya Nehri'nin doğusuna çekilmiştir.",
 "Hatalı öğe nehrin adıdır; savaş, emri veren kişi ve yön doğrudur.",
 "Cevap A.",
 {"B": "Ters ilişki: II. İnönü zaferdir, çekilme yenilgiden sonradır.", "C": "Hatalı kişi: Çerkez Ethem Yunanlılara sığınmıştı.",
  "D": "Yön hatası: Ordu Ankara yönüne, doğuya çekilmiştir."},
 kalip="", beceri="hatalı ifade düzeltme"))

# 14 · S1 · belge · orta
S.append(Q("S1", "orta", "belge",
 "Yukarıdaki belge, Kütahya-Eskişehir Savaşları sırasında Mustafa Kemal'in verdiği emrin sadeleştirilmiş temsilî bir özetidir.\n\n"
 "<b>Belgeden aşağıdakilerden hangisi çıkarılabilir?</b>",
 ["Geri çekilmenin, ordunun yeniden güç toplaması amacıyla planlı olarak yapıldığı", "Ordunun düşmandan kaçarak dağıldığı",
  "Savaşın kesin olarak kaybedildiği ve barış istendiği", "Ankara'nın düşmana bırakılmasına karar verildiği"], "A",
 "Mustafa Kemal, ordunun yok olmasını önlemek ve yeniden güç toplamak için Sakarya'nın doğusuna planlı çekilme emri vermiştir.",
 "Belge: 'düşmandan uzaklaşarak toplanabileceği bir mesafeye', 'düzen içinde'.",
 "Cevap A.",
 {"B": "Belgeyle çelişki: Çekilme 'düzen içinde' yapılacaktır.", "C": "Belgede yok: Barış isteği söz konusu değildir.",
  "D": "Belgeyle çelişki: Amaç Ankara'yı savunacak gücü toplamaktır."},
 kalip="görselli", beceri="belge yorumlama",
 gorsel=belge_("resmi", ["BATI CEPHESİ'NE EMİR (Temmuz 1921, temsilî özet)",
                         "Ordu, düşmandan uzaklaşarak kendini toplayabileceği bir mesafeye, Sakarya Nehri'nin doğusuna düzen içinde çekilecektir. "
                         "Amaç, orduyu korumak ve yeniden güçlendirmektir."], fs=36), baz="belge:resmi"))

# 15 · S3 · tablo kodlama · kolay
S.append(Q("S3", "kolay", "şema",
 "Bir öğrenci, Batı Cephesi dönemindeki bazı gelişmeleri iç politika ya da dış politika olarak sınıflandırmış ve yukarıdaki tabloda ● ile işaretlemiştir.\n\n"
 "<b>Tablodaki hangi gelişmenin işaretlemesi hatalıdır?</b>",
 ["Teşkilat-ı Esasiye Kanunu", "Londra Konferansı", "Afganistan ile dostluk antlaşması", "Çerkez Ethem isyanı"], "C",
 "Afganistan ile antlaşma bir dış politika gelişmesidir; tabloda iç politika olarak işaretlenmiştir.",
 "Satır 3: ● 'İç politika' sütununda. Diğer satırlar doğru.",
 "Cevap C.",
 {"A": "Doğru işaret: Anayasa iç politikadır.", "B": "Doğru işaret: Konferans dış politikadır.", "D": "Doğru işaret: İsyan iç politikadır."},
 kalip="görselli", beceri="tablo okuma", sira_sabit=True,
 gorsel=tablo(["Gelişme", "İç politika", "Dış politika"], [["Teşkilat-ı Esasiye Kanunu", "●", ""], ["Londra Konferansı", "", "●"],
                                                         ["Afganistan ile dostluk antlaşması", "●", ""], ["Çerkez Ethem isyanı", "●", ""]], fs=32), baz="ITA832_V12"))

set_yaz(K, 4, S)
