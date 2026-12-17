from arac import *
S = []
KAY = [("Salgın hastalıklar", 60), ("Çatışmalar", 30), ("Soğuk, açlık ve diğer", 10)]
# 1 K2 yardım cepheleri · kolay
S.append(q("görselli", "kolay", "K2",
 "Haritada İstanbul'dan (halka) çıkan kesikli yeşil oklar, Osmanlı Devleti'nin Birinci Dünya Savaşı'nda Avrupa'da asker gönderdiği cepheleri göstermektedir.\n\n"
 "<b>Haritaya göre aşağıdakilerden hangisi söylenebilir?</b>",
 ["Osmanlı Devleti, kendi sınırları dışındaki cephelerde müttefiklerine yardım etmiştir.", "Osmanlı Devleti, bu cephelerde İngiltere'ye karşı tek başına savaşmıştır.",
  "Oklar, İtilaf devletlerinin İstanbul'a yönelik saldırılarını göstermektedir.", "Osmanlı Devleti, bu cephelerden Kanal'a asker sevk etmiştir."],
 ["Dayanaksız: Bu cephelerde müttefiklerle birlikte savaşılmıştır.", "Harita okuma: Oklar İstanbul'dan dışarıya yönelir.", "Konum hatası: Kanal Mısır sınırındadır."],
 "Osmanlı Devleti Galiçya, Romanya ve Makedonya cephelerine müttefiklerine yardım için asker göndermiştir.", "Oklar İstanbul'dan Avrupa'ya → yardım.",
 g=("ust", "V03", []), beceri="harita okuma"))

# 2 K1 öncüllü bağlam · orta
S.append(q("öncüllü + bağlam", "orta", "K1",
 "Osmanlı Devleti, İngiltere'ye iki savaş gemisi sipariş etmişti. Gemilerin parasının bir bölümü halktan toplanan bağışlarla ödenmişti. Ağustos 1914'te İngiltere, savaş gerekçesiyle bu gemilere el koydu.\n\n"
 "Bu gelişmeyle ilgili,\nI. Osmanlı kamuoyunda İngiltere'ye karşı tepki doğmuştur.\nII. Osmanlı Devleti'nin Almanya'ya yakınlaşmasını kolaylaştırmıştır.\nIII. Osmanlı donanması İngiltere'nin desteğiyle güçlenmiştir.\n\n"
 "<b>yargılarından hangilerine ulaşılabilir?</b>",
 ["I ve II", "Yalnız I", "Yalnız III", "II ve III"],
 ["Eksik çıkarım: II de çıkarılabilir.", "Ters bilgi: Gemiler teslim edilmemiştir.", "Ters bilgi: III metinle çelişir."],
 "Gemilere el konulması halkı İngiltere'ye karşı tepkili hâle getirmiş; kısa süre sonra gelen Alman gemileri bu boşluğu doldurmuştur.", "Tepki + Almanya'ya yakınlaşma.",
 beceri="çıkarım"))

# 3 K6 eşleştirme 3+3 · orta
S.append(q("görselli", "orta", "K6",
 "Şemanın sol sütununda Osmanlı yönetiminin savaşa girerken dayandığı bazı düşünce ve kararlar, sağ sütununda bunlarla ulaşılmak istenen hedefler karışık olarak verilmiştir.\n\n"
 "<b>Doğru eşleştirme aşağıdakilerden hangisidir?</b>",
 ["1-c, 2-b, 3-a", "1-b, 2-c, 3-a", "1-a, 2-b, 3-c", "1-c, 2-a, 3-b"],
 ["Karıştırılan kavram: Turancılık ile İslamcılık yer değiştirmiş.", "Karıştırılan kavram: Turancılık ekonomik bir hedef değildir.", "Karıştırılan kavram: Kapitülasyonlar ekonomik bağımsızlıkla ilgilidir."],
 "Turancılık Türk dünyasıyla birleşmeyi, İslamcılık halifenin etkisini, kapitülasyonların kaldırılması ekonomik bağımsızlığı amaçlar.", "1-c, 2-b, 3-a.",
 g=("ust", "V13", ["Turancılık", "İslamcılık", "Kapitülasyonların kaldırılması", "Ekonomik bağımsızlığı güçlendirmek",
                   "Halifenin çağrısıyla Müslümanları İtilaf'a karşı harekete geçirmek", "Kafkasya üzerinden Orta Asya Türkleriyle bağlantı kurmak"], [], 40, eslestir_ek(3)),
 kok_tipi="eşleştirme", beceri="sınıflama"))

# 4 K3 olumsuz çöl · kolay
S.append(q("görselli", "kolay", "K3",
 "Görselde Kanal Cephesi'ne doğru çölde ilerleyen Osmanlı birlikleri canlandırılmıştır.\n\n<b>Aşağıdakilerden hangisi Kanal harekâtlarının başarısız olmasının nedenleri arasında gösterilemez?</b>",
 ["Rusya'nın Boğazlar üzerinden müttefiklerinden yardım alması", "Çölde su ve ulaşım sorunlarının yaşanması",
  "İngilizlerin kanal boyunca güçlü bir savunma kurması", "Askerlerin aşırı sıcakla mücadele etmek zorunda kalması"],
 ["Uygun neden: Çöl şartları ulaşımı zorlaştırmıştır.", "Uygun neden: İngilizler kanalı tahkim etmiştir.", "Uygun neden: Görseldeki çöl ortamı bunu gösterir."],
 "Kanal harekâtları çöl şartları, ikmal sorunları ve İngiliz savunması nedeniyle başarısız olmuştur; Boğazlar kapalı olduğu için Rusya yardım alamamıştır.", "Rusya'ya yardım ulaşmamıştır, ilgisiz.",
 g=("ust", "V06", []), kok_tipi="olumsuz", beceri="neden-sonuç"))

# 5 K9 pasta D/Y · orta
S.append(q("grafikli", "orta", "K9",
 "Grafikte Birinci Dünya Savaşı'nda Osmanlı ordusunun can kayıplarının nedenlere göre dağılımı temsilî olarak verilmiştir.\n\n"
 "I. Kayıpların çoğu salgın hastalıklardan kaynaklanmıştır.\nII. Çatışmalarda kaybedilenler, toplam kaybın yarısından fazladır.\nIII. Sağlık ve beslenme koşullarının yetersizliği kayıpları artırmıştır.\n\n"
 "<b>Grafiğe göre yargıların doğru (D) ya da yanlış (Y) olarak işaretlenmesi aşağıdakilerden hangisidir?</b>",
 ["D - Y - D", "D - D - D", "Y - Y - D", "D - Y - Y"],
 ["Veri okuma: Çatışma payı %30'dur.", "Veri okuma: Hastalık payı %60'tır.", "Eksik çıkarım: Hastalık payı sağlık koşullarını gösterir."],
 "Savaş boyunca tifüs, kolera ve dizanteri gibi salgınlar çatışmalardan daha fazla can almıştır.", "D (60), Y (30), D.", cevap="A",
 g=("pasta", "Osmanlı ordusunun kayıpları (temsilî)", KAY), beceri="grafik yorumlama"))

# 6 K8 zaman şeridi Kafkas · kolay
S.append(q("görselli", "kolay", "K8",
 "Zaman şeridinde Kafkas Cephesi'ndeki gelişmeler tarih sırasıyla verilmiş, kesikli kutu boş bırakılmıştır.\n\n<b>Kesikli kutuya aşağıdakilerden hangisi yazılmalıdır?</b>",
 ["Rusların Erzurum ve Trabzon'u ele geçirmesi", "Kutülamare zaferi", "18 Mart deniz zaferi", "Mondros Ateşkes Antlaşması"],
 ["Karıştırılan cephe: Kut Irak Cephesi'ndedir.", "Karıştırılan cephe: 18 Mart Çanakkale'dedir.", "Kronoloji: Mondros savaşın sonundadır."],
 "Sarıkamış yenilgisinden sonra Ruslar 1916'da Erzurum ve Trabzon'u almış; Mustafa Kemal aynı yıl Muş ve Bitlis'i geri almıştır.", "Aralık 1914 ile Ağustos 1916 arası, Kafkas'ta → Erzurum'un kaybı (Şubat 1916).",
 g=("ust", "V17", ["Kasım 1914 · Kafkas Cephesi açıldı", "Aralık 1914 · Sarıkamış harekâtı başladı", "?", "Ağustos 1916 · Muş ve Bitlis geri alındı",
                   "Mart 1918 · Brest-Litovsk Antlaşması", "Eylül 1918 · Bakü'ye girildi"], [], 32), beceri="kronoloji"))

# 7 K10 hata kartlar · orta
S.append(q("görselli", "orta", "K10",
 "Numaralı kartlara Çanakkale Savaşları ile ilgili bilgiler yazılmıştır.\n\n<b>Hangi numaralı karttaki bilgi yanlıştır?</b>",
 ["2", "4", "5", "6"],
 ["Doğru kart: Nusret Erenköy koyuna mayın döşemiştir.", "Doğru kart: Saatin Mustafa Kemal'i koruduğu anlatılır.", "Doğru kart: Anzaklar Avustralya ve Yeni Zelanda askerleridir."],
 "Çanakkale kara savaşları 25 Nisan 1915'te başlamıştır; 18 Mart bir deniz savaşıdır.", "6. kart yanlış.", cevap="D",
 g=("ust", "V12", ["Seyit Onbaşı: 18 Mart'ta ağır bir top mermisini sırtında taşıdı.", "Nusret: Erenköy koyuna gizlice mayın döşedi.", "57. Alay: Arıburnu'nda düşmanı durdurdu.",
                   "Conkbayırı: Mustafa Kemal'in cebindeki saat şarapnelden onu korudu.", "Anzaklar: Avustralya ve Yeni Zelanda'dan gelen askerlerdir.", "Kara savaşları: 18 Mart 1915'te başladı."], [], 32, kart_ek(6)),
 beceri="hata bulma"))

# 8 K4 hesap · orta
S.append(q("bağlam", "orta", "K4",
 "Çanakkale'de kara savaşları 25 Nisan 1915'te başladı. İtilaf kuvvetleri, büyük kayıplar verdikten sonra 9 Ocak 1916'da Gelibolu Yarımadası'ndan tamamen çekildi.\n\n"
 "<b>Buna göre Çanakkale kara savaşları yaklaşık ne kadar sürmüştür?</b>",
 ["Yaklaşık 3 ay", "Yaklaşık 6 ay", "Yaklaşık 9 ay", "Yaklaşık 12 ay"],
 ["Hesap hatası: Nisan'dan Ocak'a 8,5 ay vardır.", "Hesap hatası: Ekim'e kadar 6 ay, Ocak'a kadar 9 aya yakındır.", "Hesap hatası: Bir yıl dolmamıştır."],
 "Çanakkale kara savaşları yaklaşık dokuz ay sürmüş ve İtilaf devletlerinin çekilmesiyle sona ermiştir.", "25 Nisan 1915 → 9 Ocak 1916 ≈ 8,5 ay.", cevap="C", beceri="hesaplama"))

# 9 K13 görüş balon · kolay
S.append(q("görselli", "kolay", "K13",
 "Görselde soldan sağa Zeynep, Ali ve Can, Birinci Dünya Savaşı yıllarında cephe gerisindeki hayat hakkında konuşmaktadır.\n\n<b>Hangi öğrencilerin söyledikleri doğrudur?</b>",
 ["Zeynep ve Can", "Yalnız Zeynep", "Zeynep ve Ali", "Ali ve Can"],
 ["Eksik değerlendirme: Can'ın görüşü de doğrudur.", "Ters bilgi: Erkekler cepheye gidince üretim azalmıştır.", "Ters bilgi: Ali'nin görüşü yanlıştır."],
 "Savaş yıllarında vurgunculuk ve karaborsa yaygınlaşmış, üretim düşmüş, salgın hastalıklar can almıştır.", "Zeynep D, Ali Y, Can D.",
 g=("ust", "V11", ["Bazı tüccarlar malları stoklayıp pahalıya satarak zenginleşti.", "Erkekler cepheye gidince tarımsal üretim arttı.", "Salgın hastalıklar cephede ve şehirlerde can aldı."], [], 38),
 kok_tipi="görüş", beceri="değerlendirme"))

# 10 Tip3c varsayım harita · zor
S.append(q("görselli", "zor", "Tip3c",
 "Haritada Kafkas Cephesi'nde bazı yerler gösterilmiştir (1 Erzurum, 2 Sarıkamış, 3 Kars, 4 Batum). Kırmızı ok, Osmanlı ordusunun Aralık 1914'te başlattığı Sarıkamış harekâtını göstermektedir. "
 "Harekâtın başarısızlığından sonra Rus ordusu 1916'da Erzurum, Trabzon ve Erzincan'ı ele geçirmiştir.\n\n"
 "<b>Sarıkamış harekâtı başarılı olsaydı aşağıdakilerden hangisinin gerçekleşme ihtimali en yüksek olurdu?</b>",
 ["Rus ordusunun Doğu Anadolu'da hızla ilerlemesi zorlaşabilirdi.", "Çanakkale'de İtilaf donanması boğazı geçebilirdi.",
  "Osmanlı Devleti İtilaf devletlerinin yanına geçerdi.", "Kanal Cephesi'nde İngiliz savunması güçlenirdi."],
 ["İlgisiz çıkarım: Çanakkale ayrı bir cephedir.", "Dayanaksız: Blok değişikliği söz konusu değildir.", "İlgisiz çıkarım: Kanal Cephesi Kafkas'la bağlantılı değildir."],
 "Sarıkamış'taki büyük kayıplar Kafkas Cephesi'ni zayıflatmış ve Rus ilerleyişini kolaylaştırmıştır.", "Başarı → Rus ilerleyişi zorlaşırdı.",
 g=("ust", "V20", [], ["1", "2", "3", "4"], 46), kok_tipi="varsayım", beceri="varsayım"))

# 11 H1 mektup · zor
S.append(q("uzun şıklı + görselli", "zor", "H1",
 "Görselde 1917'de cephedeki bir askere köyünden gönderilen mektup temsilî olarak verilmiştir.\n\n<b>Bu mektuba dayanarak aşağıdakilerden hangisine ulaşılabilir?</b>",
 ["Savaş, cephe gerisinde iş gücü açığına ve geçim sıkıntısına yol açmış; kadınlar üretimde daha fazla sorumluluk almıştır.",
  "Savaş yıllarında köylerde tarımsal üretim artmış, fiyatlar düşmüştür.",
  "Köydeki erkeklerin hepsi savaş boyunca tarlada çalışmaya devam etmiştir.",
  "Mektubu yazan kişi, askerin cepheden hemen dönmesini istemektedir."],
 ["Ters bilgi: Mektupta fiyatların on kat arttığı yazılıdır.", "Ters bilgi: Köyde erkek kalmadığı yazılıdır.", "Dayanaksız: Mektupta böyle bir istek yoktur."],
 "Erkeklerin cepheye gitmesi üretimi düşürmüş, kadınlar tarlada ve şehirlerde iş hayatına katılmıştır.", "Tarlayı anne ve kız sürdü; fiyat 10 kat; erkek kalmadı.",
 g=("ust", "V25", ["Oğlum, bu yıl tarlayı ben ve kız kardeşin sürdük. Köyde senin yaşında erkek kalmadı. Unun fiyatı on katına çıktı, tuz bile bulunmuyor. Biz dayanıyoruz, sen de kendine iyi bak."], [], 46),
 beceri="kaynak yorumlama"))

# 12 K5 tablo · zor
S.append(q("görselli", "zor", "K5",
 "Tabloda Osmanlı Devleti'nin savaştığı bazı cepheler ve bu cephelerdeki karşı taraf verilmiştir.\n\n"
 "<b>Tabloya göre Osmanlı Devleti'nin hem Rusya'ya karşı savaştığı hem de müttefiklerine yardım amacıyla asker gönderdiği cepheler hangileridir?</b>",
 ["Galiçya ve Romanya", "Kafkas ve Galiçya", "Kafkas ve Makedonya", "Romanya ve Irak"],
 ["Kavram hatası: Kafkas bir yardım cephesi değildir.", "Tablo okuma: Makedonya'da Rusya yoktur; Kafkas yardım cephesi değildir.", "Tablo okuma: Irak'ta karşı taraf İngiltere'dir."],
 "Galiçya'da Avusturya-Macaristan'a, Romanya'da Almanya ve Avusturya-Macaristan'a yardım edilmiş; iki cephede de Ruslarla savaşılmıştır.", "Rusya + yardım → Galiçya, Romanya.",
 g=("gk", "tablo_svg", ["Cephe", "Karşı taraf"],
    [["Kafkas", "Rusya"], ["Galiçya", "Rusya"], ["Romanya", "Romanya ve Rusya"], ["Makedonya", "İngiltere, Fransa ve Sırbistan"], ["Irak", "İngiltere"]], [130, 258]),
 beceri="tablo okuma"))

O = [
 oy("Haritada Osmanlı Devleti'nin İstanbul'dan Avrupa'daki üç cepheye asker gönderdiği gösterilmiştir.",
    [("Osmanlı Devleti'nin asker gönderdiği bu üç cepheyi yazınız.", 5, "Galiçya, Romanya, Makedonya."),
     ("Kendi toprakları tehdit altındayken Osmanlı Devleti'nin bu cephelere asker göndermesini değerlendiriniz.", 10,
      "Müttefiklerine destek vermek ve Almanya'nın yardımını sürdürmek istedi; ancak bu durum kendi cephelerindeki asker sayısını azalttı ve orduyu yıprattı.")],
    g=("ust", "V03", [])),
 oy("Grafikte Osmanlı ordusunun can kayıplarının nedenlere göre dağılımı temsilî olarak verilmiştir.",
    [("Grafiğe göre kayıpların en büyük nedenini yazınız.", 5, "Salgın hastalıklar (%60)."),
     ("Hastalıklardan kaynaklanan kayıpların bu kadar yüksek olmasının iki nedenini açıklayınız.", 10, "Sağlık hizmetleri ve ilaç yetersizdi; beslenme ve temizlik koşulları kötüydü; uzak ve zorlu cephelerde ulaşım güçtü (her neden 5 puan).")],
    g=("pasta", "Osmanlı ordusunun kayıpları (temsilî)", KAY)),
 oy("Savaş yıllarında bazı tüccarlar ihtiyaç maddelerini depolarında saklayıp fiyatlar yükselince satarak büyük kazanç sağladı. Halk bu kişilere “harp zengini” adını verdi.",
    [("Bu davranışa verilen adı yazınız.", 5, "Vurgunculuk / karaborsacılık / istifçilik."),
     ("Bu durumun halkın günlük hayatına etkilerini açıklayınız.", 10, "Fiyatlar hızla arttı, temel ihtiyaçlara ulaşmak zorlaştı; yoksulluk ve açlık yaygınlaştı; halkın yönetime güveni azaldı.")]),
 oy("Çanakkale Savaşları'nda Arıburnu'nda görevli 57. Alay'ın neredeyse tamamı şehit oldu. Bu alayın adı bugün Türk ordusunda saygıyla yaşatılmaktadır.",
    [("57. Alay'ın görev yaptığı cepheyi yazınız.", 5, "Çanakkale Cephesi (Arıburnu)."),
     ("57. Alay'ın fedakârlığının Çanakkale Savaşları'nın sonucuna etkisini açıklayınız.", 10, "Düşmanın tepelere ilerleyişi durduruldu, takviye kuvvetlere zaman kazandırıldı; yarımadanın ele geçirilmesi engellendi.")]),
]
if __name__ == "__main__": set_kaydet("2", 6, S, O, tohum=0)
