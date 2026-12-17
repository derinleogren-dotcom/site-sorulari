import json, sys
OC = "İTA.8.1.1 Avrupa'daki gelişmelerin yansımaları bağlamında Osmanlı Devleti'nin yirminci yüzyılın başlarındaki siyasi ve sosyal durumunu kavrar."
S = []
def q(**k):
    k.setdefault("ogrenme_ciktisi", OC); k.setdefault("baglam", False); k.setdefault("uyaranlar", []); k.setdefault("surum", 1)
    k["no"] = len(S) + 1; S.append(k)
B = lambda s: f"<b>{s}</b>"
GEM = "Gemini ile üretilecek: gemini_kuyruk/inkilap/"

# 1 · Görselli şema · kolay · D
q(kalip="görselli", beceri="kavram ilişkilendirme", zorluk="kolay", uyaran="şema", kok_tipi="olumlu", baglam=True, gorsel="gorseller/1.svg",
  cizim={"tur":"kavram haritası","tarif":"Ortada 'Fransız İhtilali (1789)'; dört kutu: Eşitlik, Özgürlük, Adalet ve '?'.","etiketler":["Fransız İhtilali","Eşitlik","Özgürlük","Adalet","?"],"veri":{},"sizdirma":"? kutusu boş.","durum":"cizildi","cizen":"Claude (SVG)"},
  kok="Tarih öğretmeni Selin Hanım, \"Avrupa'dan Esen Rüzgârlar\" konusunu işlerken tahtaya yukarıdaki kavram haritasını çiziyor. Öğrencilerine, 1789'da başlayan ihtilalin krallara karşı halkın haklarını savunduğunu ve bu fikirlerin kısa sürede bütün Avrupa'ya yayıldığını anlatıyor. Ardından haritadaki \"?\" ile gösterilen fikrin, aynı dili, kültürü ve geçmişi paylaşan toplulukların kendi devletlerini kurma isteğini güçlendirdiğini söylüyor. Bu fikir, farklı milletleri yüzyıllardır bir arada yöneten imparatorlukları derinden sarsmıştır.\n\n"+B("Buna göre kavram haritasında \"?\" yerine aşağıdakilerden hangisi yazılmalıdır?"),
  secenekler=["Hümanizm", "Mutlakiyet", "Merkantilizm", "Milliyetçilik"], cevap="D",
  ilke="Fransız İhtilali'nin yaydığı milliyetçilik, ortak dil ve kültüre dayanan ulus devlet isteğini doğurmuştur.",
  veri="'?' fikri: ortak dil, kültür, geçmiş → kendi devletini kurma isteği; çok uluslu imparatorlukları sarsar.",
  sonuc="Bu tanım milliyetçiliktir. Cevap D.",
  celdiriciler={"A":"Karıştırılan kavram: Hümanizm, Rönesans'ta insanı merkeze alan düşüncedir.","B":"Ters ilişki: Mutlakiyet, ihtilalin karşı çıktığı sınırsız krallık yönetimidir.","C":"Karıştırılan kavram: Merkantilizm, ihracatla altın biriktirmeyi savunan ekonomi anlayışıdır."})

# 2 · Görselli resim (Gemini) · orta · C
q(kalip="görselli", beceri="neden-sonuç", zorluk="orta", uyaran="resim", kok_tipi="olumlu",
  cizim={"tur":"iki sahne","tarif":GEM+"ITA811_LGS_02.txt · Sol: el tezgâhında dokuma yapan iki usta (I. Görsel). Sağ: buhar makinesiyle çalışan sıra sıra mekanik dokuma tezgâhları, yığılmış kumaş balyaları (II. Görsel).","etiketler":["I. Görsel","II. Görsel"],"veri":{},"sizdirma":"Görselde yıl ve yer adı yok."},
  kok="Yukarıdaki I. görselde 18. yüzyılın ortalarında, II. görselde ise 19. yüzyılda kumaş üretiminin nasıl yapıldığı gösterilmiştir. I. görseldeki atölyede bir usta günde ancak birkaç metre kumaş dokuyabiliyordu. II. görseldeki üretim biçimi ise kısa sürede bütün Avrupa'ya yayıldı. Bu üretimi yapan devletler, fabrikalarını çalıştıracak ucuz ham maddeye ve ürettikleri bol malı satabilecekleri yeni pazarlara ihtiyaç duymaya başladı.\n\n"+B("II. görseldeki üretim biçiminin yaygınlaşmasının Osmanlı Devleti'ne etkisi aşağıdakilerden hangisidir?"),
  secenekler=["Osmanlı'da milliyetçilik fikrinin yayılması",
              "Osmanlı'da fabrika sayısının Avrupa'yı geçmesi",
              "Osmanlı'nın Avrupa malları için açık pazar hâline gelmesi",
              "Osmanlı ile Avrupa arasındaki ticaretin tamamen durması"], cevap="C",
  ilke="Sanayi İnkılabı Avrupa'nın ham madde ve pazar ihtiyacını artırmıştır; sanayileşemeyen Osmanlı açık pazar olmuştur.",
  veri="I → el tezgâhı, II → buharlı fabrika (Sanayi İnkılabı); metin: ham madde ve pazar ihtiyacı.",
  sonuc="Osmanlı, Avrupa'nın ucuz fabrika mallarının satıldığı açık pazar hâline geldi. Cevap C.",
  celdiriciler={"A":"Karıştırılan kavram: Milliyetçiliği yayan Fransız İhtilali'dir, Sanayi İnkılabı değil.","B":"Ters ilişki: Osmanlı sanayileşmede geride kalmıştır.","D":"Ters ilişki: Pazar arayışı ticareti artırmıştır."})

# 3 · Öncüllü metin · orta · C
q(kalip="öncüllü", beceri="çıkarım", zorluk="orta", uyaran="metin", kok_tipi="öncüllü",
  kok="Osmanlı Devleti, 19. yüzyılda dağılmayı önlemek ve Avrupa devletlerinin iç işlerine karışmasını engellemek için bir dizi düzenleme yaptı. 1839'da okunan Tanzimat Fermanı ile padişah, ilk kez kendi yetkilerini sınırlandırdı ve bütün halkın can ve mal güvenliğinin sağlanacağını duyurdu. 1856'daki Islahat Fermanı, gayrimüslimlere yeni haklar tanıdı. 1876'da ise Kanun-i Esasi ilan edildi ve halkın seçtiği temsilcilerden oluşan Meclis-i Mebusan açıldı.\n\nBuna göre,\nI. Osmanlı Devleti yaşadığı sorunlara çözüm aramıştır.\nII. Yapılan düzenlemeler azınlık isyanlarını tamamen sona erdirmiştir.\nIII. Kanun-i Esasi'nin ilanıyla Osmanlı'da meşrutiyet yönetimine geçilmiştir.\n\n"+B("yargılarından hangilerine ulaşılabilir?"),
  secenekler=["Yalnız I", "Yalnız II", "I ve III", "II ve III"], cevap="C",
  ilke="Meşrutiyet, padişahın yanında halkın seçtiği meclisin bulunduğu yönetimdir.",
  veri="Düzenlemelerin amacı dağılmayı önlemek (I). Anayasa + seçilmiş meclis = meşrutiyet (III, alan bilgisiyle). İsyanların sona erdiğine dair bilgi yok, isyanlar sürmüştür (II).",
  sonuc="I ve III'e ulaşılır. Cevap C.",
  celdiriciler={"A":"Eksik adım: Seçilmiş meclisin meşrutiyet anlamına geldiği bağlantısı kurulmamış.","B":"Kapsam hatası: Düzenlemelerin amacını sonucuyla karıştırmak.","D":"Kapsam hatası: II metinden çıkmaz; isyanlar 20. yüzyılda da sürmüştür."})

# 4 · Tablo öncüllü · kolay · B
q(kalip="öncüllü", beceri="eşleştirme", zorluk="kolay", uyaran="tablo", kok_tipi="öncüllü",
  kok="18. ve 19. yüzyılda Avrupa'da yaşanan gelişmeler yalnızca Avrupa'yı değil, Osmanlı Devleti'ni de siyasi, ekonomik ve sosyal yönlerden etkiledi. Bir öğrenci bu etkileri incelemek için aşağıdaki tabloyu hazırlamış, her gelişmenin karşısına Osmanlı'ya olan bir etkisini yazmıştır.\n\n"+B("Tablodaki eşleştirmelerden hangileri doğrudur?"),
  tablo={"baslik": ["", "Avrupa'daki gelişme", "Osmanlı Devleti'ne etkisi"],
         "satirlar": [["I", "Fransız İhtilali", "Milliyetçilik fikrinin etkisiyle azınlık isyanları başladı."],
                      ["II", "Sanayi İnkılabı", "Ucuz ve bol Avrupa malları karşısında el sanatları geriledi."],
                      ["III", "Sanayi İnkılabı", "Osmanlı, Avrupa'ya fabrika ürünü satan bir ülke hâline geldi."]]},
  secenekler=["Yalnız I", "I ve II", "I ve III", "II ve III"], cevap="B",
  ilke="Fransız İhtilali siyasi, Sanayi İnkılabı ekonomik sonuçlar doğurmuştur.",
  veri="I doğru. II doğru. III yanlış: Osmanlı ham madde satan, hazır ürün alan ülke olmuştur.",
  sonuc="I ve II doğrudur. Cevap B.",
  celdiriciler={"A":"Eksik adım: II'nin de Sanayi İnkılabı'nın sonucu olduğu görülmemiş.","C":"Ters ilişki: Osmanlı fabrika ürünü satan değil, alan ülke olmuştur.","D":"Karıştırılan kavram: I'deki milliyetçiliğin Fransız İhtilali'nden geldiği bilinmiyor."})

# 5 · Bağlam metin · kolay · A
q(kalip="bağlam", beceri="çıkarım", zorluk="kolay", uyaran="metin", kok_tipi="olumlu", baglam=True,
  kok="Defne, okul gezisinde İstanbul'un Cağaloğlu semtindeki İstanbul Lisesi binasını geziyor. Rehber öğretmen, binanın Osmanlı Devleti'nin son döneminde Düyun-ı Umumiye İdaresi için yapıldığını anlatıyor: \"Kırım Savaşı sırasında ilk kez dış borç alan Osmanlı Devleti, sonraki yıllarda borçlarını ödeyemez duruma geldi. Bunun üzerine 1881'de bu idare kuruldu. İdare; tuz, tütün ve ipek gibi ürünlerden alınan vergileri doğrudan topluyor ve alacaklı Avrupa devletlerine aktarıyordu. Binada çalışan memurların önemli bir kısmı da yabancıydı.\"\n\n"+B("Rehber öğretmenin anlattıklarına göre Düyun-ı Umumiye İdaresi'nin kurulması, Osmanlı Devleti'nin en çok hangi alandaki bağımsızlığını zedelemiştir?"),
  secenekler=["Ekonomik", "Askerî", "Hukuki", "Kültürel"], cevap="A",
  ilke="Bir devletin vergi gelirlerinin yabancılarca toplanması ekonomik bağımsızlığı zedeler.",
  veri="Vergiler idare tarafından toplanıp alacaklı devletlere aktarılmıştır.",
  sonuc="Zarar gören alan ekonomidir. Cevap A.",
  celdiriciler={"B":"Doğru ama ilgisiz: Metinde ordu ya da savaş gücüne dair bir kısıtlama yok.","C":"Karıştırılan kavram: Yabancı memur hukuki ayrıcalık sanılabilir; metin yargı ya da kanundan söz etmez.","D":"Doğru ama ilgisiz: Okul binası olması kültürel alanı çağrıştırır, ama etki ekonomiktir."})

# 6 · Bağlam + belge kartları (uzun şıklı) · orta · B
q(kalip="bağlam", beceri="kavram ilişkilendirme", zorluk="orta", uyaran="belge", kok_tipi="eşleştirme", baglam=True,
  belge={"tur":"görüş kartları","baslik":"\"Devlet Nasıl Kurtulur?\" Canlandırması","kartlar":[
    {"ad":"Kerem","metin":"Devletteki bütün toplulukları din ve dil farkı gözetmeden eşit haklarla ortak bir vatan etrafında tutmalıyız."},
    {"ad":"Elif","metin":"Bütün Müslümanlar halifenin çevresinde birleşirse devlet yeniden güçlenir."},
    {"ad":"Ahmet","metin":"Türklerin dilini, tarihini ve kültürünü öne çıkararak millî bir birlik kurmalıyız."}]},
  kok="İnkılap Tarihi dersinde öğrenciler, Osmanlı Devleti'nin son döneminde yaşamış aydınları canlandırıyor. Her öğrenci, toprak kayıplarının ve isyanların arttığı bu dönemde devleti kurtarmak için bir aydının savunduğu görüşü sınıfa anlatıyor. Öğrencilerin konuşmaları yukarıdaki kartlarda verilmiştir.\n\n"+B("Buna göre Kerem, Elif ve Ahmet'in canlandırdığı aydınların savunduğu fikir akımları aşağıdakilerin hangisinde doğru verilmiştir?"),
  secenekler=["Kerem: İslamcılık · Elif: Osmanlıcılık · Ahmet: Türkçülük",
              "Kerem: Osmanlıcılık · Elif: İslamcılık · Ahmet: Türkçülük",
              "Kerem: Batıcılık · Elif: İslamcılık · Ahmet: Osmanlıcılık",
              "Kerem: Osmanlıcılık · Elif: Türkçülük · Ahmet: Batıcılık"], cevap="B",
  ilke="Osmanlıcılık bütün tebaayı, İslamcılık Müslümanları, Türkçülük Türkleri birlik temeli yapar.",
  veri="Kerem: din ve dil farkı gözetmeyen ortak vatan. Elif: halife ve Müslümanlar. Ahmet: Türk dili, tarihi ve kültürü.",
  sonuc="Kerem Osmanlıcılık, Elif İslamcılık, Ahmet Türkçülük. Cevap B.",
  celdiriciler={"A":"Karıştırılan kavram: Osmanlıcılık ile İslamcılık yer değiştirmiş.","C":"Karıştırılan kavram: Batıcılık Avrupa'yı örnek almayı savunur; Kerem böyle bir öneri yapmıyor.","D":"Karıştırılan kavram: Halife vurgusu Türkçülük değil İslamcılıktır."})

# 7 · Grafikli · zor · olumsuz · C
q(kalip="grafikli", beceri="grafik yorumlama", zorluk="zor", uyaran="grafik", kok_tipi="olumsuz",
  cizim={"tur":"sütun grafiği","tarif":"Balkanlarda Osmanlı'dan ayrılarak bağımsızlığını kazanan devlet sayısı: 1830'da 1 (Yunanistan), 1878'de 3 (Sırbistan, Karadağ, Romanya), 1908'de 1 (Bulgaristan), 1912'de 1 (Arnavutluk).","etiketler":[],"veri":{"kategoriler":["1830","1878","1908","1912"],"seriler":{"Devlet sayısı":[1,3,1,1]},"x":"Yıl","y":"Bağımsızlığını kazanan devlet sayısı","y_en_cok":4,"y_adim":1},"sizdirma":"Devlet adları grafikte yok."},
  kok="Fransız İhtilali'nin yaydığı milliyetçilik fikri, 19. yüzyılda Balkanlarda yaşayan toplulukları derinden etkiledi. Bu topluluklar önce isyan etti, ardından Avrupa devletlerinin de desteğiyle Osmanlı Devleti'nden ayrılarak bağımsızlıklarını kazandı. Yukarıdaki grafikte Balkanlarda Osmanlı'dan ayrılarak bağımsızlığını kazanan devletlerin sayısı yıllara göre verilmiştir.\n\n"+B("Grafikteki bilgilere göre aşağıdakilerden hangisi <u>söylenemez</u>?"),
  secenekler=["Balkanlarda Osmanlı'dan ayrılan ilk devlet, bağımsızlığını 19. yüzyılda kazanmıştır.",
              "En çok devletin bağımsızlığını kazandığı yıl 1878'dir.",
              "Grafikteki devletlerin tamamı bağımsızlığını 20. yüzyılda kazanmıştır.",
              "Milliyetçilik akımının etkisi 20. yüzyılın başında da sürmüştür."], cevap="C",
  ilke="Yıl yüzyıla çevrilirken ilk iki basamağa 1 eklenir; milliyetçiliğin sonucu ayrılıklardır.",
  veri="1830 ve 1878 19. yüzyıl; 1908 ve 1912 20. yüzyıl. 6 devletin 4'ü 19. yüzyılda bağımsız oldu.",
  sonuc="Devletlerin çoğu 19. yüzyılda bağımsız olduğu için C söylenemez. Cevap C.",
  celdiriciler={"A":"Birim / dönüşüm hatası: 1830 yılını 18. yüzyıl sanan bu seçeneği yanlış bulur.","B":"Veri okuma hatası: En yüksek sütun 1878'dir; doğru bir yargıdır.","D":"Kapsam hatası: 1908 ve 1912'deki ayrılıklar milliyetçiliğin sürdüğünü gösterir; doğrudur."})

# 8 · Görselli zaman şeridi · zor · öncüllü · A
q(kalip="öncüllü", beceri="kronoloji", zorluk="zor", uyaran="şema", kok_tipi="öncüllü", gorsel="gorseller/8.svg",
  cizim={"tur":"zaman şeridi","tarif":"Yukarıdan aşağıya altı olay: 1789 Fransız İhtilali, 1804 Sırp İsyanı (ilk milliyetçi isyan), 1839 Tanzimat Fermanı, 1876 Kanun-i Esasi ve I. Meşrutiyet, 1881 Düyun-ı Umumiye kuruldu, 1908 II. Meşrutiyet.","etiketler":[],"veri":{},"sizdirma":"Yalnız yıl ve olay adı.","durum":"cizildi","cizen":"Claude (SVG)"},
  kok="Tarih kulübündeki öğrenciler, Avrupa'daki gelişmelerin Osmanlı Devleti'ne yansımalarını göstermek için bir zaman şeridi hazırlamıştır. Şeritte hem Avrupa'da hem de Osmanlı Devleti'nde yaşanan bazı önemli olaylar, yıllarıyla birlikte sıralanmıştır.\n\nBuna göre,\nI. Osmanlı'daki ilk milliyetçi isyan, Fransız İhtilali'nden sonra çıkmıştır.\nII. Osmanlı Devleti ilk anayasasını Düyun-ı Umumiye kurulduktan sonra ilan etmiştir.\nIII. Osmanlı'da meşrutiyet yönetimine ilk kez 20. yüzyılda geçilmiştir.\n\n"+B("yargılarından hangileri doğrudur?"),
  secenekler=["Yalnız I", "Yalnız II", "I ve III", "II ve III"], cevap="A",
  ilke="Olayların sırası yıllarla, yüzyıl ise yılın ilk iki basamağına 1 eklenerek bulunur.",
  veri="1804 > 1789 (I doğru). Kanun-i Esasi 1876 < 1881 (II yanlış). I. Meşrutiyet 1876 = 19. yüzyıl (III yanlış).",
  sonuc="Yalnız I doğrudur. Cevap A.",
  celdiriciler={"B":"Veri okuma hatası: Anayasa (1876), Düyun-ı Umumiye'den (1881) önce ilan edilmiştir.","C":"Birim / dönüşüm hatası: 1876'yı 20. yüzyıl sanmak ya da 1908'i ilk meşrutiyet saymak.","D":"II ve III birlikte yanlıştır."})

# 9 · Görselli akış şeması · zor · öncüllü · D
q(kalip="öncüllü", beceri="neden-sonuç", zorluk="zor", uyaran="şema", kok_tipi="öncüllü", gorsel="gorseller/9.svg",
  cizim={"tur":"akış şeması","tarif":"Dört kutu, aşağı oklarla: Yeni okullar açıldı (Mekteb-i Tıbbiye, Mekteb-i Harbiye) → Avrupa'daki fikirleri benimseyen aydınlar yetişti → Gazete ve dergilerin sayısı arttı, aydınlar görüşlerini yazmaya başladı → Özgürlük ve meşrutiyet fikirleri halk arasında konuşulmaya başlandı.","etiketler":[],"veri":{},"sizdirma":"Akışta sonuç yorumu yok.","durum":"cizildi","cizen":"Claude (SVG)"},
  kok="Avrupa'daki gelişmeleri yakından izleyen Osmanlı yöneticileri, 19. yüzyılda eğitim alanında da yenilikler yaptı. Yukarıdaki akış şemasında, bu yeniliklerin zamanla toplumda yol açtığı bazı değişiklikler sıralanmıştır.\n\nŞemadaki bilgilerden hareketle,\nI. Eğitim alanındaki yenilikler, siyasi düşüncenin değişmesinde etkili olmuştur.\nII. Basın, halkın siyasi konularda fikir sahibi olmasında rol oynamıştır.\nIII. Bu süreçte Osmanlı'da padişahlık yönetimi tamamen sona ermiştir.\n\n"+B("yargılarından hangilerine ulaşılabilir?"),
  secenekler=["Yalnız I", "Yalnız III", "I ve III", "I ve II"], cevap="D",
  ilke="Meşrutiyet padişahlığı kaldırmaz, padişahın yanına seçilmiş bir meclis ekler.",
  veri="Okullar → aydınlar → meşrutiyet fikri (I). Gazete ve dergiler → halk konuşmaya başladı (II). Meşrutiyette padişah yerinde kalır (III yanlış).",
  sonuc="I ve II'ye ulaşılır. Cevap D.",
  celdiriciler={"A":"Eksik adım: Basının fikirleri halka taşıdığı halkası atlanmış.","B":"Karıştırılan kavram: Meşrutiyet ile cumhuriyet karıştırılmış.","C":"Karıştırılan kavram: Meşrutiyetin padişahlığı kaldırdığı sanılmış."})

# 10 · Harita (Gemini) · kolay · A
q(kalip="görselli", beceri="harita okuma", zorluk="kolay", uyaran="şema", kok_tipi="olumlu",
  cizim={"tur":"tarihî harita","tarif":GEM+"ITA811_LGS_10.txt · 1908 Avrupa, Kuzey Afrika ve Orta Doğu siyasi haritası; Osmanlı toprakları koyu kırmızı (Trakya, Makedonya, Arnavutluk; Anadolu, Irak, Suriye, Filistin, Hicaz, Yemen; Trablusgarp). Komşular adlarıyla; Kafkasya'da Rusya sınırı görünür; kıta ve deniz adları.","etiketler":["Osmanlı Devleti (1908)","AVRUPA","ASYA","AFRİKA","Rusya","Karadeniz","Akdeniz","Kızıldeniz","Basra Körfezi"],"veri":{},"sizdirma":"Haritada yorum yok."},
  kok="20. yüzyılın başında Osmanlı Devleti, kaybettiği topraklara rağmen hâlâ geniş bir coğrafyaya yayılmış çok uluslu bir devletti. Yukarıdaki haritada, II. Meşrutiyet'in ilan edildiği 1908 yılında Osmanlı Devleti'nin toprakları ve çevresindeki devletler gösterilmiştir.\n\n"+B("Haritaya göre 1908 yılında Osmanlı Devleti ile ilgili aşağıdakilerden hangisi söylenebilir?"),
  secenekler=["Üç kıtada toprakları bulunmaktadır.","Avrupa'daki bütün topraklarını kaybetmiştir.","Hiçbir denize kıyısı yoktur.","Rusya ile ortak sınırı bulunmamaktadır."], cevap="A",
  ilke="Harita yargısı sınır, kıta ve deniz adlarıyla sınanır.",
  veri="Osmanlı toprakları Avrupa (Balkanlar), Asya (Anadolu, Orta Doğu) ve Afrika'da (Trablusgarp); Kafkasya'da Rusya sınırı var.",
  sonuc="Osmanlı'nın üç kıtada toprağı vardır. Cevap A.",
  celdiriciler={"B":"Kapsam hatası: Balkan Savaşları'ndaki (1912-13) kayıplar 1908'e taşınmış.","C":"Veri okuma hatası: Osmanlı dört denize kıyısı olan bir devlettir.","D":"Veri okuma hatası: Kafkasya'daki ortak sınır gözden kaçmış."})

# 11 · Harita (Gemini) · orta · B
q(kalip="görselli", beceri="harita okuma", zorluk="orta", uyaran="şema", kok_tipi="olumlu",
  cizim={"tur":"tarihî harita","tarif":GEM+"ITA811_LGS_11.txt · 1914 Afrika siyasi haritası; sömürgeler yöneten devlete göre renkli (İngiltere, Fransa, Almanya, Belçika, Portekiz, İtalya, İspanya); bağımsız Etiyopya ve Liberya beyaz; lejant.","etiketler":["Afrika (1914)","İngiltere","Fransa","Almanya","Belçika","Portekiz","İtalya","İspanya","Bağımsız devlet","Etiyopya","Liberya"],"veri":{},"sizdirma":"Haritada yorum yok."},
  kok="Sanayi İnkılabı'ndan sonra Avrupa devletleri, fabrikalarını çalıştıracak ucuz ham madde ve ürünlerini satabilecekleri pazarlar bulmak için Asya ve Afrika'ya yöneldi. Bu yarış kısa sürede Osmanlı Devleti'nin Kuzey Afrika'daki topraklarını da etkiledi. Yukarıdaki haritada 1914 yılında Afrika'nın siyasi durumu gösterilmiştir.\n\n"+B("Haritaya göre aşağıdakilerden hangisi söylenebilir?"),
  secenekler=["Afrika'daki devletlerin çoğu bağımsızlığını korumuştur.",
              "Afrika'nın büyük bölümü Avrupa devletlerinin sömürgesi hâline gelmiştir.",
              "Almanya'nın Afrika'da hiç sömürgesi bulunmamaktadır.",
              "Osmanlı Devleti'nin Afrika'da hâlâ toprakları bulunmaktadır."], cevap="B",
  ilke="Sanayileşen Avrupa devletleri ham madde ve pazar için sömürge edinmiştir.",
  veri="Haritada yalnız Etiyopya ve Liberya bağımsız; Libya İtalya'nın, Mısır İngiltere'nin; Almanya'nın dört sömürgesi var.",
  sonuc="Afrika'nın neredeyse tamamı Avrupa sömürgesidir. Cevap B.",
  celdiriciler={"A":"Ters ilişki: Yalnız iki bağımsız devlet vardır.","C":"Veri okuma hatası: Lejanttaki Almanya rengi gözden kaçmış.","D":"Kapsam hatası: 1908 haritasındaki Trablusgarp 1914'e taşınmış; 1912'de İtalya'ya geçmiştir."})

# 12 · Görselli şema · zor · D
q(kalip="görselli", beceri="karşılaştırma", zorluk="zor", uyaran="şema", kok_tipi="eşleştirme", gorsel="gorseller/12.svg",
  cizim={"tur":"neden-sonuç şeması","tarif":"Üç satır: I. gelişme → Topluluklar kendi devletlerini kurmak için isyan etti. II. gelişme → Osmanlı ham madde satan, hazır ürün alan bir ülke hâline geldi. III. gelişme → Avrupa devletleri Asya ve Afrika'da sömürge yarışına girdi.","etiketler":[],"veri":{},"sizdirma":"Gelişme adları yok.","durum":"cizildi","cizen":"Claude (SVG)"},
  kok="Bir öğrenci, \"Avrupa'daki gelişmeler Osmanlı'yı nasıl etkiledi?\" sorusuna yanıt aramak için yukarıdaki şemayı hazırlamıştır. Şemada adını yazmadığı üç gelişmenin sonuçlarını sıralamış, gelişmelerin adlarını ise arkadaşlarının bulmasını istemiştir.\n\n"+B("Buna göre şemadaki I., II. ve III. gelişmeler aşağıdakilerin hangisinde doğru verilmiştir?"),
  secenekler=["I. Sanayi İnkılabı · II. Fransız İhtilali · III. Fransız İhtilali",
              "I. Fransız İhtilali · II. Sanayi İnkılabı · III. Fransız İhtilali",
              "I. Rönesans · II. Sanayi İnkılabı · III. Sanayi İnkılabı",
              "I. Fransız İhtilali · II. Sanayi İnkılabı · III. Sanayi İnkılabı"], cevap="D",
  ilke="Milliyetçilik Fransız İhtilali'nin; ham madde, pazar ve sömürge yarışı Sanayi İnkılabı'nın sonucudur.",
  veri="I: ayrılık isyanları (milliyetçilik). II: ham madde satan, ürün alan ülke. III: sömürge yarışı.",
  sonuc="I Fransız İhtilali, II ve III Sanayi İnkılabı. Cevap D.",
  celdiriciler={"A":"Ters ilişki: Siyasi ve ekonomik sonuçların kaynakları yer değiştirmiş.","B":"Eksik adım: Sömürge yarışının ham madde ve pazar ihtiyacından doğduğu bağlantısı kurulmamış.","C":"Karıştırılan kavram: Rönesans sanat ve düşünce alanındadır; ayrılık isyanlarına yol açmamıştır."})

d = {"kademe": "ortaokul", "ders": "T.C. İnkılap Tarihi ve Atatürkçülük", "ders_kod": "inkilap", "sinif": 8, "program": "2018",
     "baslik": "İTA.8.1.1 · Avrupa'daki Gelişmeler ve Osmanlı · LGS Kazanım Testi", "sinav_profili": "LGS", "sorular": S}
json.dump(d, open(sys.argv[1], "w", encoding="utf-8"), ensure_ascii=False, indent=1)
