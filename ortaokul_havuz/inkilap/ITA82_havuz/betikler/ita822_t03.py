from arac import *
S = []
# 1 K2 kanal haritası · kolay
S.append(q("görselli", "kolay", "K2",
 "Haritada Osmanlı ordusunun 1915'te Kudüs'ten başlayarak Sina Çölü'nü geçtiği bir harekât okla gösterilmiştir (1 Kudüs, 2 Süveyş, 3 Kahire).\n\n"
 "<b>Bu harekâtın temel amacı aşağıdakilerden hangisidir?</b>",
 ["İngiltere'nin Hindistan ile bağlantısını kesmek ve Mısır'ı geri almak", "Boğazlardan Rusya'ya yardım ulaşmasını engellemek",
  "Bakü petrollerine ulaşmak", "Galiçya'da Avusturya-Macaristan'a yardım etmek"],
 ["Karıştırılan cephe: Bu, Çanakkale'nin önemidir.", "Karıştırılan cephe: Bu, Kafkas Cephesi'nin hedefidir.", "Karıştırılan cephe: Galiçya Avrupa'daki yardım cephesidir."],
 "Kanal Cephesi, İngiltere'nin sömürge yolu olan Süveyş Kanalı'nı ele geçirmek ve Mısır'ı geri almak amacıyla açılmıştır.", "Ok Süveyş'e yönelmiş.",
 g=("ust", "V21", [], ["1", "2", "3"], 46), beceri="harita okuma"))

# 2 K1 öncüllü harita · orta
S.append(q("öncüllü + görselli", "orta", "K1",
 "Haritada Irak Cephesi'nde İngiliz kuvvetlerinin ilerleyişi kesikli okla gösterilmiştir (1 Basra, 2 Kut, 3 Bağdat, 4 Musul). Kutülamare'de 1916'da bir İngiliz ordusu teslim alınmıştır.\n\n"
 "Harita ve bilgi birlikte değerlendirildiğinde,\nI. İngilizler ilerleyişe 1 numaralı yerden başlamıştır.\nII. İngiliz ilerleyişi 2 numaralı yerde bir süre durdurulmuştur.\n"
 "III. İngilizler Irak'a kuzeyden, Karadeniz yoluyla girmiştir.\n\n<b>yargılarından hangilerine ulaşılabilir?</b>",
 ["I ve II", "Yalnız I", "Yalnız III", "II ve III"],
 ["Eksik çıkarım: Kut'taki teslim II'yi doğrular.", "Ters bilgi: Ok güneyden (Basra) başlar.", "Ters bilgi: III haritayla çelişir."],
 "İngilizler Basra'dan kuzeye ilerlemiş, Kutülamare'de durdurulmuş, 1917'de Bağdat'ı almıştır.", "Ok Basra'dan Kut'a; Kut'ta teslim.",
 g=("ust", "V22", [], ["1", "2", "3", "4"], 46), beceri="harita okuma"))

# 3 K3 olumsuz Hicaz · orta
S.append(q("bağlam + görselli", "orta", "K3",
 "Haritada Hicaz demiryolu ve bazı şehirler gösterilmiştir (1 Şam, 2 Medine, 3 Mekke, 4 San'a). Savaş sırasında İngiltere, Mekke Emiri Şerif Hüseyin'e bağımsız bir Arap devleti kurma sözü verdi. "
 "1916'da Hicaz'da Osmanlı Devleti'ne karşı bir ayaklanma başladı ve demiryolu sık sık saldırıya uğradı.\n\n<b>Bu bilgilere göre aşağıdakilerden hangisi söylenemez?</b>",
 ["Osmanlı Devleti'ndeki bütün topluluklar savaş boyunca devlete bağlı kalmıştır.", "İngiltere, Osmanlı Devleti'ni içeriden de zayıflatmaya çalışmıştır.",
  "Milliyetçilik akımı Osmanlı Devleti'nin Arap topraklarını da etkilemiştir.", "Demiryoluna yapılan saldırılar, Medine'ye asker ve malzeme ulaştırmayı zorlaştırmıştır."],
 ["Metinle uyumlu: İngiltere ayaklanmayı desteklemiştir.", "Metinle uyumlu: Bağımsız devlet isteği milliyetçiliktir.", "Metinle uyumlu: Demiryolu, Medine'ye ulaşımı sağlar."],
 "Şerif Hüseyin'in İngilizlerle iş birliği yaparak başlattığı ayaklanma, Hicaz-Yemen Cephesi'ni zorlaştırmıştır.", "Ayaklanma → herkes bağlı kalmadı.",
 g=("ust", "V24", [], ["1", "2", "3", "4"], 46), kok_tipi="olumsuz", beceri="çıkarım"))

# 4 K8 merdiven · kolay
S.append(q("görselli", "kolay", "K8",
 "Basamaklarda Kafkas Cephesi'ndeki bazı gelişmeler tarih sırasıyla aşağıdan yukarıya doğru verilmiş, bir basamak boş bırakılmıştır.\n\n<b>Boş basamağa aşağıdakilerden hangisi yazılmalıdır?</b>",
 ["Rusya'da ihtilal çıkması ve Rusya'nın savaştan çekilmesi", "Sarıkamış'ta Osmanlı ordusunun taarruza geçmesi",
  "Mondros Ateşkes Antlaşması'nın imzalanması", "Osmanlı Devleti'nin Almanya ile ittifak kurması"],
 ["Kronoloji: Sarıkamış ilk basamaktadır (1914-1915).", "Kronoloji: Mondros (Ekim 1918) son basamaktan sonradır.", "Kronoloji: İttifak (1914) en baştadır."],
 "1917'de Rusya'daki ihtilalden sonra Rusya savaştan çekilmiş, 1918'de Kars, Ardahan ve Batum geri alınmıştır.", "1916 ile 1918 arası → 1917 ihtilali.",
 g=("ust", "V30", ["Sarıkamış harekâtı (1914-1915)", "Rusların Erzurum ve Trabzon'u alması (1916)", "?", "Kars, Ardahan, Batum'un geri alınması (1918)"], [], 34),
 beceri="kronoloji"))

# 5 K10 hata bulma kartlar · orta
S.append(q("görselli", "orta", "K10",
 "Yukarıdaki numaralı kartlara Osmanlı Devleti'nin bazı cepheleri hakkında bilgiler yazılmıştır.\n\n<b>Hangi numaralı kartta bir bilgi yanlışı vardır?</b>",
 ["2", "3", "5", "6"],
 ["Doğru kart: Kut'ta İngiliz ordusu teslim alınmıştır.", "Doğru kart: Fahrettin Paşa Medine'yi savunmuştur.", "Doğru kart: Sarıkamış'ta ağır kayıp verilmiştir."],
 "Osmanlı Devleti, Galiçya'ya Rusya'ya karşı savaşan Avusturya-Macaristan'a yardım için asker göndermiştir.", "5. kart: Rusya'ya değil Avusturya-Macaristan'a yardım.", cevap="C",
 g=("ust", "V12", ["Kanal: İngiltere'nin sömürge yolunu kesmek için açıldı.", "Irak: Kutülamare'de bir İngiliz ordusu teslim alındı.", "Hicaz-Yemen: Fahrettin Paşa Medine'yi savundu.",
                   "Suriye-Filistin: Mustafa Kemal bu cephede görev yaptı.", "Galiçya: Osmanlı, Rusya'ya yardım için asker gönderdi.", "Kafkas: Sarıkamış'ta ağır kayıplar verildi."], [], 34, kart_ek(6)),
 beceri="hata bulma"))

# 6 K6 eşleştirme · kolay
S.append(q("görselli", "kolay", "K6",
 "Şemada Birinci Dünya Savaşı'nda görev yapan bazı Osmanlı komutanları ile görev yaptıkları cepheler karışık olarak verilmiştir.\n\n<b>Doğru eşleştirme aşağıdakilerden hangisidir?</b>",
 ["I-b, II-d, III-c, IV-a", "I-d, II-b, III-c, IV-a", "I-b, II-a, III-c, IV-d", "I-c, II-d, III-b, IV-a"],
 ["Karıştırılan cephe: Hicaz ile Irak yer değiştirmiş.", "Karıştırılan cephe: Irak ile Kafkas yer değiştirmiş.", "Karıştırılan cephe: Fahrettin Paşa Çanakkale'de değil Medine'dedir."],
 "Fahrettin Paşa Medine'yi, Halil (Kut) Paşa Kutülamare'yi, Mustafa Kemal Anafartalar'ı, Enver Paşa Sarıkamış harekâtını yönetmiştir.", "I-b, II-d, III-c, IV-a.",
 g=("gk", "eslestir", [("I", "Fahrettin Paşa"), ("II", "Halil (Kut) Paşa"), ("III", "Mustafa Kemal"), ("IV", "Enver Paşa")],
    [("a", "Kafkas Cephesi: Sarıkamış harekâtı"), ("b", "Hicaz-Yemen Cephesi: Medine savunması"), ("c", "Çanakkale Cephesi: Anafartalar"), ("d", "Irak Cephesi: Kutülamare zaferi")], "Komutan", "Cephe"),
 kok_tipi="eşleştirme", beceri="sınıflama"))

# 7 K4 pasta · orta
S.append(q("grafikli", "orta", "K4",
 "Grafikte Osmanlı Devleti'nin savaştığı dokuz cephenin bulunduğu bölgelere göre dağılımı verilmiştir (Anadolu: Çanakkale, Kafkas; Arap toprakları: Kanal, Irak, Suriye-Filistin, Hicaz-Yemen; Avrupa: Galiçya, Romanya, Makedonya).\n\n"
 "<b>Grafiğe göre cephelerin yaklaşık yüzde kaçı Arap topraklarındadır ve bu durum neyi gösterir?</b>",
 ["%44 - Osmanlı Devleti'nin geniş topraklarını savunmak için ordusunu uzak bölgelere dağıtmak zorunda kaldığını",
  "%33 - Osmanlı Devleti'nin bütün kuvvetlerini Avrupa'da topladığını",
  "%22 - Osmanlı Devleti'nin yalnızca Anadolu'da savaştığını",
  "%56 - Osmanlı Devleti'nin Orta Doğu'da hiç savaşmadığını"],
 ["Veri okuma: %33 Avrupa'daki yardım cepheleridir.", "Veri okuma: %22 Anadolu'daki cephelerdir.", "Hesap hatası: 4/9 ≈ %44."],
 "Kanal, Irak, Suriye-Filistin ve Hicaz-Yemen cepheleri Arap topraklarındadır.", "4/9 ≈ %44.",
 g=("pasta", "Osmanlı cephelerinin bölgelere göre dağılımı", [("Anadolu", 22), ("Arap toprakları", 44), ("Avrupa", 33)]),
 beceri="grafik yorumlama"))

# 8 K5 tablo · orta
S.append(q("görselli", "orta", "K5",
 "Tabloda Osmanlı Devleti'nin bazı cepheleri ile ilgili bilgiler verilmiştir.\n\n<b>Tabloya göre aşağıdakilerden hangisi söylenebilir?</b>",
 ["Osmanlı Devleti, İngiltere ile birden fazla cephede savaşmıştır.", "Osmanlı Devleti, bütün cephelerde Rusya ile savaşmıştır.",
  "Tablodaki cephelerin hepsinde Osmanlı Devleti kesin bir zafer kazanmıştır.", "Tablodaki cephelerin hepsi Avrupa'da açılmıştır."],
 ["Tablo okuma: Rusya yalnız Kafkas'tadır.", "Tablo okuma: Kanal'da başarı sağlanamamıştır.", "Tablo okuma: Cepheler Asya ve Afrika'dadır."],
 "Osmanlı Devleti Kanal, Irak, Suriye-Filistin ve Çanakkale gibi cephelerde İngiltere ile savaşmıştır.", "İngiltere 3 satırda.",
 g=("gk", "tablo_svg", ["Cephe", "Karşı taraf", "Sonuç"],
    [["Kafkas", "Rusya", "1918'de kaybedilen yerler geri alındı."], ["Kanal", "İngiltere", "Kanal geçilemedi."], ["Irak", "İngiltere", "Kut'ta zafer, 1917'de Bağdat kaybı"], ["Suriye-Filistin", "İngiltere", "Cephe Halep'in kuzeyinde tutuldu."]], [100, 76, 212]),
 beceri="tablo okuma"))

# 9 K13 görüş balon · kolay
S.append(q("görselli", "kolay", "K13",
 "Görselde soldan sağa Zeynep, Ali ve Can, Hicaz-Yemen Cephesi hakkındaki görüşlerini söylemektedir.\n\n<b>Hangi öğrencinin görüşü yanlıştır?</b>",
 ["Yalnız Can", "Yalnız Ali", "Zeynep ve Can", "Ali ve Can"],
 ["Ters değerlendirme: Ali'nin görüşü doğrudur.", "Ters değerlendirme: Zeynep'in görüşü doğrudur.", "Ters değerlendirme: Ali'nin görüşü doğrudur."],
 "Hicaz-Yemen bir savunma cephesidir; ayaklanma İngilizlerin desteğiyle çıkmış, Medine uzun süre savunulmuştur.", "Can: Hicaz-Yemen saldırı cephesi değil.",
 g=("ust", "V11", ["Medine'nin uzun süre savunulması kutsal yerlere verilen önemi gösterir.", "Hicaz'daki ayaklanma İngilizlerin desteğiyle çıkmıştır.", "Hicaz-Yemen, Osmanlı'nın saldırı cephelerindendir."], [], 38),
 kok_tipi="görüş", beceri="değerlendirme"))

# 10 Tip3c varsayım harita · zor
S.append(q("görselli", "zor", "Tip3c",
 "Haritada Kafkas Cephesi'nde bazı yerler numaralarla gösterilmiştir (1 Erzurum, 2 Sarıkamış, 3 Kars, 4 Batum). Rusya, 1917'de çıkan ihtilalden sonra savaştan çekilmiş; "
 "1918'de imzalanan Brest-Litovsk Antlaşması ile 3 ve 4 numaralı yerlerin de bulunduğu Elviye-i Selase (Kars, Ardahan, Batum) Osmanlı Devleti'ne geri verilmiştir.\n\n"
 "<b>Rusya'da ihtilal çıkmasaydı aşağıdakilerden hangisinin gerçekleşme ihtimali en yüksek olurdu?</b>",
 ["Rus ordusu Doğu Anadolu'daki işgalini sürdürebilir, Kars, Ardahan ve Batum geri alınamayabilirdi.", "Osmanlı Devleti, Çanakkale'de yenilgiye uğrardı.",
  "Kanal Cephesi'nde Süveyş Kanalı ele geçirilirdi.", "Osmanlı Devleti'nin savaştığı cephe sayısı azalırdı."],
 ["İlgisiz çıkarım: Çanakkale Savaşları 1916'da bitmiştir.", "İlgisiz çıkarım: Kanal Cephesi Rusya ile ilgili değildir.", "Ters çıkarım: Rusya savaşta kalsaydı cephe kapanmazdı."],
 "Rusya'nın savaştan çekilmesi Kafkas Cephesi'nde Osmanlı Devleti'nin kaybettiği yerleri geri almasını sağlamıştır.", "İhtilal yok → Rus işgali sürer.",
 g=("ust", "V20", [], ["1", "2", "3", "4"], 46), kok_tipi="varsayım", beceri="varsayım"))

# 11 H1 belge · zor
S.append(q("uzun şıklı + görselli", "zor", "H1",
 "Görselde Medine'yi savunan bir Osmanlı komutanının Mondros Ateşkes Antlaşması'ndan sonra yazdığı mektuptan bir bölüm temsilî olarak verilmiştir.\n\n<b>Bu belgeye göre aşağıdakilerden hangisine ulaşılabilir?</b>",
 ["Medine'deki Osmanlı birlikleri, ateşkes imzalandıktan sonra da şehri bir süre teslim etmeyerek savunmayı sürdürmüştür.",
  "Medine, savaşın ilk yılında hiç çatışma olmadan düşmana teslim edilmiştir.",
  "Komutan, ateşkesin ardından askerlerini Kafkas Cephesi'ne göndermeyi planlamıştır.",
  "Medine'nin savunulması, Çanakkale Boğazı'nın geçilmesini engellemek amacıyla yapılmıştır."],
 ["Ters bilgi: Belgede teslim edilmeyeceği yazılıdır.", "Dayanaksız: Belgede Kafkas'tan söz edilmez.", "Karıştırılan cephe: Medine Hicaz'dadır."],
 "Fahrettin Paşa, Mondros'tan sonra da Medine'yi uzun süre savunmuş, şehir Ocak 1919'da teslim edilmiştir.", "Ateşkes sonrası 'teslim etmeyeceğim' → savunma sürdü.",
 g=("ust", "V35", ["“Ateşkes imzalandığını duydum. Ancak bana emanet edilen bu şehri ve kutsal emanetleri kendi isteğimle teslim etmeyeceğim. Erzakımız azaldı, askerlerimiz hastalıklarla boğuşuyor; yine de son ana kadar görevimizin başındayız.”"], [], 46),
 beceri="kaynak yorumlama"))

# 12 K7 sıralama · orta
S.append(q("bağlam", "orta", "K7",
 "Osmanlı Devleti'nin güney cephelerinde yaşanan bazı gelişmeler şunlardır:\n\nI. Bağdat'ın İngilizler tarafından ele geçirilmesi\nII. Birinci Kanal harekâtı\nIII. Kudüs'ün kaybedilmesi\nIV. Kutülamare zaferi\n\n"
 "<b>Bu gelişmelerin eskiden yeniye doğru sıralanışı aşağıdakilerden hangisidir?</b>",
 ["II - IV - I - III", "IV - II - I - III", "II - I - IV - III", "II - IV - III - I"],
 ["Kronoloji: Kanal harekâtı (1915) Kut'tan (1916) öncedir.", "Kronoloji: Kut (Nisan 1916) Bağdat'ın kaybından (Mart 1917) öncedir.", "Kronoloji: Bağdat (Mart 1917) Kudüs'ten (Aralık 1917) öncedir."],
 "Ocak-Şubat 1915 Kanal harekâtı, Nisan 1916 Kut, Mart 1917 Bağdat, Aralık 1917 Kudüs.", "II → IV → I → III.", kok_tipi="sıralama", beceri="kronoloji"))

# 13 K11 hipotez-kanıt · zor
S.append(q("uzun şıklı", "zor", "K11",
 "Bir öğrenci şu hipotezi araştırmaktadır: “İngiltere'nin Orta Doğu'daki savaşta temel amaçlarından biri petrol bölgelerini ele geçirmekti.”\n\n<b>Aşağıdakilerden hangisi bu hipotezi en güçlü biçimde destekler?</b>",
 ["İngiltere'nin savaşın hemen başında Basra'ya asker çıkarıp Bağdat ve Musul yönünde kuzeye ilerlemesi",
  "İngiltere'nin Çanakkale'de boğazı geçerek Rusya'ya yardım götürmeyi amaçlaması",
  "Osmanlı Devleti'nin Galiçya'ya asker göndermesi",
  "Rusya'nın 1917'de savaştan çekilmesi"],
 ["İlgisiz kanıt: Çanakkale Boğazlarla ilgilidir.", "İlgisiz kanıt: Osmanlı'nın yardım cephesidir.", "İlgisiz kanıt: Rusya ile ilgilidir."],
 "İngiltere, Basra Körfezi ve Musul-Kerkük bölgesindeki petrol kaynaklarına ulaşmak için Irak Cephesi'nde ilerlemiştir.", "Basra → Musul ilerleyişi petrol bölgesine yönelir.",
 kok_tipi="hipotez", beceri="kanıt değerlendirme"))

O = [
 oy("Haritada Irak Cephesi'nde İngiliz kuvvetlerinin Basra'dan kuzeye ilerleyişi gösterilmiştir (1 Basra, 2 Kut, 3 Bağdat, 4 Musul).",
    [("İngiliz ilerleyişinin durdurulduğu ve bir İngiliz ordusunun teslim alındığı yeri yazınız.", 5, "Kutülamare (2 numaralı yer, Kut)."),
     ("İngiltere'nin bu cephede ilerlemek istemesinin iki nedenini açıklayınız.", 10, "Petrol bölgelerini ele geçirmek; Hindistan yolunu güvenceye almak; Osmanlı'yı güneyden sıkıştırmak (her neden 5 puan).")],
    g=("ust", "V22", [], ["1", "2", "3", "4"], 46)),
 oy("Kanal Cephesi'nde Osmanlı ordusu 1915 ve 1916'da iki harekât düzenledi. Çölün geçilmesi, su ve ulaşım sorunları harekâtları zorlaştırdı.",
    [("Kanal harekâtlarının sonucunu yazınız.", 5, "Başarısız oldu, kanal ele geçirilemedi."),
     ("Bu cephenin başarısız olmasının Osmanlı Devleti'nin güneydeki topraklarına etkisini açıklayınız.", 10, "İngilizler karşı saldırıya geçerek Filistin ve Suriye'ye ilerledi; Kudüs ve Şam kaybedildi.")],
    g=("ust", "V06", [])),
 oy("Rusya'da 1917'de çıkan ihtilalden sonra yeni yönetim savaştan çekildi ve 1918'de Brest-Litovsk Antlaşması imzalandı.",
    [("Bu antlaşmayla Osmanlı Devleti'ne geri verilen yerleri yazınız.", 5, "Kars, Ardahan, Batum (Elviye-i Selase)."),
     ("Rusya'nın savaştan çekilmesinin Çanakkale Savaşları ile ilişkisini açıklayınız.", 10, "Çanakkale geçilemeyince Rusya'ya yardım ulaşmadı; Rusya ekonomik ve askerî olarak çöktü, ihtilal kolaylaştı ve savaştan çekildi.")]),
 oy("Hicaz'da 1916'da başlayan ayaklanma sırasında Medine ile Şam arasındaki demiryolu sık sık tahrip edildi.",
    [("Bu ayaklanmayı destekleyen İtilaf devletini yazınız.", 5, "İngiltere."),
     ("Ayaklanmanın Osmanlı Devleti'nin savaşını nasıl zorlaştırdığını açıklayınız.", 10, "Ordu hem dış düşmanla hem isyancılarla uğraştı; Medine'ye asker ve malzeme ulaştırmak zorlaştı; kuvvetler bölündü.")],
    g=("ust", "V24", [], ["1", "2", "3", "4"], 46)),
]
if __name__ == "__main__": set_kaydet("2", 3, S, O, tohum=0)
