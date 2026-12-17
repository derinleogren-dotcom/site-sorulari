from arac import *
S = []
ORD = (["1914", "1915", "1916", "1917", "1918"], [("Asker (bin)", [800, 800, 750, 550, 400], 0)])
# 1 K2 kanal haritası · kolay
S.append(q("görselli", "kolay", "K2",
 "Haritada Osmanlı ordusunun Kanal Cephesi'nde Kudüs'ten Süveyş'e doğru yaptığı harekât okla gösterilmiştir (1 Kudüs, 2 Süveyş, 3 Kahire).\n\n"
 "<b>Haritaya göre Osmanlı ordusunun bu harekâtta karşılaştığı en büyük doğal güçlük aşağıdakilerden hangisidir?</b>",
 ["Sina Çölü'nü geçerken yaşanan su ve ulaşım sorunu", "Karlı dağlarda yaşanan soğuk", "Boğazdaki mayın hatları", "Geniş ormanlarda yön bulma güçlüğü"],
 ["Karıştırılan cephe: Soğuk Kafkas Cephesi'nin sorunudur.", "Karıştırılan cephe: Mayın hattı Çanakkale'dedir.", "Harita okuma: Güzergâh çöldür."],
 "Kanal harekâtlarında askerler Sina Çölü'nü su ve ikmal sıkıntısı içinde geçmek zorunda kalmıştır.", "Kudüs → Süveyş arası Sina Çölü.",
 g=("ust", "V21", [], ["1", "2", "3"], 46), beceri="harita okuma"))

# 2 K1 öncüllü · orta
S.append(q("öncüllü", "orta", "K1",
 "1914'te Osmanlı ordusu Balkan Savaşları'nın yorgunluğunu henüz atamamıştı. Ülkede silah üretecek bir sanayi yoktu; silah ve cephanenin önemli bir bölümü Almanya'dan geliyordu. Demiryolları ise uzak bölgelere ulaşmaya yetmiyordu.\n\n"
 "Bu bilgilere göre,\nI. Osmanlı Devleti savaşa askerî ve ekonomik açıdan hazırlıksız girmiştir.\nII. Osmanlı ordusu silah ve cephane bakımından dışa bağımlıdır.\nIII. Uzak cephelere asker ve malzeme ulaştırmak zordur.\n\n"
 "<b>yargılarından hangilerine ulaşılabilir?</b>",
 ["Yalnız I", "I ve II", "II ve III", "I, II ve III"],
 ["Eksik çıkarım: II ve III de metinde vardır.", "Eksik çıkarım: Demiryolu bilgisi III'ü destekler.", "Eksik çıkarım: Balkan yorgunluğu ve sanayi yokluğu I'i destekler."],
 "Osmanlı Devleti savaşa yorgun bir orduyla, sanayiden yoksun ve ulaşım bakımından yetersiz biçimde girmiştir.", "Üç yargı da metinden çıkar.", cevap="D", beceri="çıkarım"))

# 3 K3 olumsuz Irak haritası · orta
S.append(q("görselli", "orta", "K3",
 "Haritada Irak Cephesi'nde İngiliz kuvvetlerinin ilerleyişi kesikli okla gösterilmiştir (1 Basra, 2 Kut, 3 Bağdat, 4 Musul).\n\n<b>Haritaya göre aşağıdakilerden hangisi söylenemez?</b>",
 ["İngilizler Irak'a Musul'dan girerek güneye doğru ilerlemiştir.", "İngilizler ilerleyişe Basra Körfezi kıyısından başlamıştır.",
  "Kut, Basra ile Bağdat arasında yer almaktadır.", "İngilizlerin Bağdat'a ulaşması için Kut'u geçmesi gerekmiştir."],
 ["Harita okuma: Ok Basra'dan başlar.", "Harita okuma: Kut, Basra-Bağdat yolu üzerindedir.", "Harita okuma: Ok Kut'a yönelmiştir."],
 "İngilizler 1914'te Basra'ya çıkarak Dicle boyunca kuzeye ilerlemiştir.", "Ok güneyden kuzeye.",
 g=("ust", "V22", [], ["1", "2", "3", "4"], 46), kok_tipi="olumsuz", beceri="harita okuma"))

# 4 K4 grafik hesap · orta
S.append(q("grafikli", "orta", "K4",
 "Grafikte Osmanlı ordusundaki asker sayısının yıllara göre değişimi temsilî olarak verilmiştir.\n\n<b>Grafiğe göre 1916'dan 1918'e asker sayısı yaklaşık yüzde kaç azalmıştır?</b>",
 ["Yaklaşık %25", "Yaklaşık %47", "Yaklaşık %60", "Yaklaşık %75"],
 ["Hesap hatası: 350 / 750 ≈ %47.", "Hesap hatası: Azalma yarıya yakındır.", "Hesap hatası: 400 bin asker kalmıştır."],
 "Kayıplar, hastalıklar ve firarlar nedeniyle Osmanlı ordusu savaşın sonunda büyük ölçüde erimiştir.", "750 → 400; 350 / 750 ≈ 0,47.", cevap="B",
 g=("cizgi", "Osmanlı ordusundaki asker sayısı (temsilî)", ORD[0], ORD[1], "bin kişi"), beceri="hesaplama"))

# 5 K5 tablo · orta
S.append(q("görselli", "orta", "K5",
 "Tabloda Birinci Dünya Savaşı'nda görev yapan bazı Osmanlı komutanları, görev yaptıkları cepheler ve bu cephelerdeki bir gelişme verilmiştir.\n\n"
 "<b>Tabloya göre saldırı amacıyla açılmış bir cephede görev yapan komutan aşağıdakilerden hangisidir?</b>",
 ["Cemal Paşa", "Halil Paşa", "Mustafa Kemal", "Fahrettin Paşa"],
 ["Sınıflama hatası: Irak bir savunma cephesidir.", "Sınıflama hatası: Tabloda Mustafa Kemal Suriye-Filistin'dedir; bu bir savunma cephesidir.", "Sınıflama hatası: Hicaz-Yemen bir savunma cephesidir."],
 "Osmanlı Devleti'nin saldırı cepheleri Kafkas ve Kanal cepheleridir.", "Kanal → saldırı → Cemal Paşa.",
 g=("gk", "tablo_svg", ["Komutan", "Cephe", "Gelişme"],
    [["Cemal Paşa", "Kanal", "Birinci Kanal harekâtı"], ["Halil Paşa", "Irak", "Kutülamare zaferi"], ["Mustafa Kemal", "Suriye-Filistin", "Halep'in kuzeyinde savunma hattı"], ["Fahrettin Paşa", "Hicaz-Yemen", "Medine savunması"]], [104, 104, 180]),
 beceri="tablo okuma"))

# 6 K6 eşleştirme 3+3 · kolay
S.append(q("görselli", "kolay", "K6",
 "Şemanın sol sütununda Birinci Dünya Savaşı ile ilgili bazı kavramlar, sağ sütununda bu kavramların açıklamaları karışık olarak verilmiştir.\n\n<b>Doğru eşleştirme aşağıdakilerden hangisidir?</b>",
 ["1-c, 2-a, 3-b", "1-a, 2-c, 3-b", "1-b, 2-a, 3-c", "1-c, 2-b, 3-a"],
 ["Karıştırılan kavram: Seferberlik ile ateşkes yer değiştirmiş.", "Karıştırılan kavram: Seferberlik ile cihat çağrısı yer değiştirmiş.", "Karıştırılan kavram: Ateşkes ile cihat çağrısı yer değiştirmiş."],
 "Seferberlik kaynakların savaşa hazırlanması, ateşkes çatışmanın durdurulması, cihat çağrısı halifenin savaşa çağrısıdır.", "1-c, 2-a, 3-b.",
 g=("ust", "V13", ["Seferberlik", "Ateşkes", "Cihat çağrısı", "Savaşan tarafların çatışmayı durdurması",
                   "Halifenin Müslümanları İtilaf devletlerine karşı savaşa çağırması", "Ülkenin insan ve ekonomik kaynaklarını savaşa hazırlaması"], [], 40, eslestir_ek(3)),
 kok_tipi="eşleştirme", beceri="kavram"))

# 7 K8 kavram haritası · kolay
S.append(q("görselli", "kolay", "K8",
 "Kavram haritasında Birinci Dünya Savaşı'nın Osmanlı Devleti'ne etkileri verilmiş, bir kutu boş bırakılmıştır.\n\n<b>Boş kutuya aşağıdakilerden hangisi yazılabilir?</b>",
 ["Tarımsal üretimin azalması", "Sanayinin hızla gelişmesi", "Nüfusun hızla artması", "Osmanlı'nın yeni sömürgeler edinmesi"],
 ["Ters bilgi: Savaş ekonomiyi çökertmiştir.", "Ters bilgi: Savaş büyük nüfus kaybına yol açmıştır.", "Ters bilgi: Osmanlı toprak kaybetmiştir."],
 "Erkeklerin cepheye gitmesiyle tarımsal üretim azalmış, kıtlık ve pahalılık yaşanmıştır.", "Boş kutu olumsuz bir ekonomik/sosyal etki olmalı.",
 g=("ust", "V33", ["Büyük nüfus kaybı", "Arap topraklarının kaybı", "Ekonominin çökmesi", "?", "Salgın hastalıkların yayılması", "Kadınların çalışma hayatına katılımının artması", "SAVAŞIN OSMANLI'YA ETKİLERİ"], [], 34),
 beceri="kavram"))

# 8 K12 farklı yargılı ağaç · zor
S.append(q("görselli", "zor", "K12",
 "Yukarıdaki ağaçta en üstteki kutudan başlanarak her kutudaki yargı doğru ise “D”, yanlış ise “Y” yolundan ilerlenecektir.\n\n<b>Bütün yargıları doğru değerlendiren öğrenci hangi çıkışa ulaşır?</b>",
 ["1", "3", "4", "7"],
 ["Kavram yanılgısı: Arıburnu'nun Kafkas'ta olduğu sanılmış.", "Kavram yanılgısı: Seyit Onbaşı'nın Çanakkale'de olmadığı sanılmış.", "Kavram yanılgısı: 18 Mart'ın kara savaşı olduğu sanılmış."],
 "18 Mart bir deniz savaşıdır (D). Arıburnu çıkarması Çanakkale'de yapılmıştır (Y). Seyit Onbaşı Çanakkale'de görev yapmıştır (D).", "D → Y → D = 3.", cevap="B",
 g=("ust", "V15", ["18 Mart 1915 bir deniz savaşıdır.", "Arıburnu çıkarması Kafkas Cephesi'nde yapıldı.", "Galiçya Orta Doğu'dadır.",
                   "Bulgaristan 1915'te İttifak devletlerine katıldı.", "Seyit Onbaşı Çanakkale'de görev yaptı.", "Romanya bir yardım cephesidir.", "Medine Hicaz'dadır."], [], 30, agac_ek()),
 beceri="değerlendirme"))

# 9 K13 görüş kartlar · kolay
S.append(q("görselli", "kolay", "K13",
 "Yukarıda üç öğrencinin Birinci Dünya Savaşı yıllarında kadınların rolü hakkındaki görüşleri verilmiştir.\n\n<b>Hangi öğrencilerin görüşü doğrudur?</b>",
 ["Ayşe ve Kerem", "Yalnız Ayşe", "Ayşe ve Defne", "Kerem ve Defne"],
 ["Eksik değerlendirme: Kerem'in görüşü de doğrudur.", "Ters bilgi: Kadınlar üretimde daha çok yer almıştır.", "Ters bilgi: Defne'nin görüşü yanlıştır."],
 "Savaş yıllarında kadınlar hastanelerde, fabrikalarda ve tarlalarda çalışarak savaşa destek olmuştur.", "Ayşe D, Kerem D, Defne Y.",
 g=("gk", "kartlar", [("Ayşe", "Kadınlar hastanelerde hemşire olarak yaralı askerlere baktı.", 0),
                      ("Kerem", "Erkekler cepheye gidince kadınlar fabrikalarda ve tarlalarda çalışmaya başladı.", 1),
                      ("Defne", "Kadınlar savaş yıllarında üretimden tamamen çekildi.", 2)]),
 kok_tipi="görüş", beceri="değerlendirme"))

# 10 Tip3c varsayım · zor
S.append(q("bağlam", "zor", "Tip3c",
 "Bulgaristan, Ekim 1915'te İttifak devletlerinin yanında savaşa girdi. Sırbistan'ın yenilmesinin ardından Berlin ile İstanbul arasında Bulgaristan üzerinden kesintisiz bir demiryolu bağlantısı kuruldu ve Almanya'dan Osmanlı Devleti'ne silah ve cephane taşınmaya başlandı.\n\n"
 "<b>Bulgaristan İttifak devletlerinin yanında savaşa girmeseydi aşağıdakilerden hangisinin gerçekleşme ihtimali en yüksek olurdu?</b>",
 ["Almanya'dan Osmanlı Devleti'ne kara yoluyla silah ve cephane ulaştırmak zorlaşırdı.", "Rusya'ya Boğazlardan yardım ulaştırılırdı.",
  "Osmanlı Devleti Kanal Cephesi'nde başarılı olurdu.", "Osmanlı Devleti'nin yardım cephesi sayısı artardı."],
 ["Dayanaksız: Boğazlar Osmanlı'nın elindedir.", "İlgisiz çıkarım: Kanal Cephesi'nin durumu bağlantıya bağlı değildir.", "Ters çıkarım: Bağlantı olmasa yardım cephelerine asker göndermek zorlaşırdı."],
 "Bulgaristan'ın katılmasıyla Almanya-Osmanlı kara bağlantısı kurulmuş; 1918'de Bulgaristan'ın çekilmesiyle bu bağlantı kesilmiştir.", "Bağlantı yok → kara yoluyla yardım zor.",
 kok_tipi="varsayım", beceri="varsayım"))

# 11 Tip3k karar · orta
S.append(q("bağlam", "orta", "Tip3k",
 "Bir müze, Birinci Dünya Savaşı'nda Osmanlı Devleti'ni anlatan bir salon hazırlamaktadır. Salonu gezenlerin, Osmanlı Devleti'nin aynı anda birbirinden çok uzak bölgelerde savaştığını tek bakışta anlaması istenmektedir.\n\n"
 "<b>Bu amaç için salonun girişine konacak en uygun materyal aşağıdakilerden hangisidir?</b>",
 ["Bütün cephelerin işaretlendiği büyük bir harita", "Çanakkale'den gönderilmiş tek bir asker mektubu", "Bir cepheden çekilmiş bir fotoğraf", "Savaşın başladığı günün gazete manşeti"],
 ["Amaca uygun değil: Tek cepheyi anlatır.", "Amaca uygun değil: Uzaklık ve çokluk görülmez.", "Amaca uygun değil: Cephelerin dağılımını göstermez."],
 "Osmanlı Devleti Avrupa, Kafkasya, Arabistan ve Mısır sınırına yayılan dokuz cephede savaşmıştır.", "Çok ve uzak cephe → harita.", kok_tipi="karar", beceri="karar verme"))

# 12 H1 telgraf · zor
S.append(q("uzun şıklı + görselli", "zor", "H1",
 "Görselde Nisan 1916'da Irak Cephesi'nden İstanbul'a gönderilen bir telgraf temsilî olarak verilmiştir.\n\n<b>Bu belgeye göre aşağıdakilerden hangisine ulaşılabilir?</b>",
 ["Irak Cephesi'nde uzun süren bir kuşatmanın ardından Osmanlı ordusu İngilizlere karşı önemli bir başarı kazanmıştır.",
  "İngilizler Kutülamare'yi ele geçirerek Bağdat yolunu açmıştır.",
  "Kuşatma, Çanakkale Boğazı'nı geçmeye çalışan İtilaf donanmasına karşı yapılmıştır.",
  "Telgraf, Osmanlı Devleti'nin savaştan çekildiğini bildirmektedir."],
 ["Ters bilgi: Teslim olan İngiliz kuvvetleridir.", "Konum hatası: Kut Irak Cephesi'ndedir.", "Dayanaksız: Telgrafta böyle bir bilgi yoktur."],
 "Halil Paşa komutasındaki Osmanlı kuvvetleri, Nisan 1916'da Kutülamare'de kuşatılan İngiliz ordusunu teslim almıştır.", "Kuşatma sonu İngiliz teslimi → Osmanlı başarısı.",
 g=("ust", "V16", ["TELGRAF · NİSAN 1916", "Kutülamare'deki İngiliz kuvvetleri teslim oldu.", "Kuşatma yaklaşık beş ay sürmüştür.", "İngiliz komutanı ve binlerce asker esir alındı.",
                   "Kurtarma birlikleri geri püskürtüldü.", "Ordumuzun durumu iyidir.", "(temsilî belge)"], [], 34),
 beceri="kaynak yorumlama"))

O = [
 oy("Grafikte Osmanlı ordusundaki asker sayısının yıllara göre değişimi temsilî olarak verilmiştir.",
    [("Grafiğe göre asker sayısının azalmaya başladığı yılı yazınız.", 5, "1916 (1915'ten 1916'ya azalma başlar)."),
     ("Asker sayısındaki azalmanın nedenlerini ve savaşın sonuna etkisini açıklayınız.", 10, "Çatışmalar, salgın hastalıklar, soğuk ve firarlar orduyu eritti; cepheler tutulamadı ve Osmanlı ateşkes istemek zorunda kaldı.")],
    g=("cizgi", "Osmanlı ordusundaki asker sayısı (temsilî)", ORD[0], ORD[1], "bin kişi")),
 oy("Osmanlı Devleti, savaşa girmeden önce Ağustos 1914'te seferberlik ilan etti ve tarafsız kalacağını bildirdi.",
    [("Seferberliğin anlamını yazınız.", 5, "Ülkenin insan ve ekonomik kaynaklarının savaşa hazırlanması."),
     ("Osmanlı Devleti'nin tarafsızlığını uzun süre koruyamamasının nedenlerini açıklayınız.", 10, "Almanya ile gizli ittifak yapılmıştı; Alman gemileri Osmanlı donanmasına katıldı; Rus limanlarının bombalanmasıyla savaşa girildi.")]),
 oy("Savaş yıllarında Osmanlı kadınları hastanelerde hemşire olarak çalıştı, cepheye giyecek dikti; 1916'da kadınların çalışma hayatına katılmasını destekleyen cemiyetler kuruldu.",
    [("Kadınların savaş yıllarında üstlendiği iki görevi yazınız.", 5, "Hemşirelik, tarımda ve fabrikalarda çalışma, cepheye giyecek dikme (herhangi ikisi)."),
     ("Bu gelişmelerin kadınların toplumsal hayattaki yerine uzun vadeli etkisini açıklayınız.", 10, "Kadınlar ekonomik hayatta görünür oldu; toplumun kadınların çalışmasına bakışı değişti; Cumhuriyet dönemindeki haklara zemin hazırlandı.")]),
 oy("Kanal Cephesi'nde Osmanlı ordusu 1915 ve 1916'da Süveyş Kanalı'na iki harekât düzenledi.",
    [("Kanal Cephesi'nin Osmanlı Devleti için hangi tür (saldırı / savunma / yardım) cephe olduğunu yazınız.", 5, "Saldırı cephesi."),
     ("Kanal'ın İngiltere için önemini ve bu cephenin Almanya'nın beklentileriyle ilişkisini açıklayınız.", 10, "Süveyş, İngiltere'nin Hindistan'a giden en kısa yoluydu; Almanya, Osmanlı'nın bu yolu tehdit ederek İngiliz kuvvetlerini bölmesini istiyordu.")]),
]
if __name__ == "__main__": set_kaydet("2", 8, S, O, tohum=0)
