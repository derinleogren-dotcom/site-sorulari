from arac import *
S = []
CEP = ["Galiçya", "Romanya", "Makedonya", "Çanakkale", "Kafkas", "Irak", "Suriye-Filistin", "Kanal", "Hicaz-Yemen"]
# 1 K2 harita · kolay
S.append(q("görselli", "kolay", "K2",
 "Haritada Osmanlı Devleti'nin Birinci Dünya Savaşı'nda savaştığı bazı cephelerin yerleri numaralarla gösterilmiştir.\n\n"
 "<b>Numaralı yerlerden hangileri, Osmanlı Devleti'nin müttefiklerine yardım etmek amacıyla asker gönderdiği cephelerdir?</b>",
 ["1, 2 ve 3", "1, 4 ve 5", "4, 6 ve 7", "5, 8 ve 9"],
 ["Konum: 4 Çanakkale, 5 Kafkas; bunlar yardım cephesi değildir.", "Konum: 4, 6 ve 7 Osmanlı topraklarındaki savunma cepheleridir.", "Konum: 5 ve 8 saldırı, 9 savunma cephesidir."],
 "Osmanlı Devleti, müttefiklerine yardım için Galiçya, Romanya ve Makedonya cephelerine asker göndermiştir.",
 "1 Galiçya, 2 Romanya (Bükreş), 3 Makedonya (Selanik).", cevap="A",
 g=("ust", "V19", [], [str(i) for i in range(1, 10)], 44), beceri="harita okuma"))

# 2 K1 öncüllü bağlam · orta
S.append(q("öncüllü + bağlam", "orta", "K1",
 "Ağustos 1914'te İngiliz donanmasından kaçan Goben ve Breslav adlı iki Alman savaş gemisi Çanakkale Boğazı'ndan geçerek İstanbul'a sığındı. "
 "Osmanlı Devleti bu gemileri satın aldığını açıkladı ve adlarını Yavuz ile Midilli olarak değiştirdi. Ekim 1914'te bu gemiler, Alman komutanların yönetiminde Karadeniz'deki Rus limanlarını bombaladı.\n\n"
 "Bu bilgilere göre,\nI. Almanya, Osmanlı Devleti'nin savaşa girmesinde etkili olmuştur.\nII. Osmanlı Devleti, savaşa İtilaf devletlerinin saldırısına uğradıktan sonra girmiştir.\n"
 "III. Rus limanlarının bombalanması, Osmanlı Devleti'ni fiilen savaşın içine sokmuştur.\n\n<b>yargılarından hangilerine ulaşılabilir?</b>",
 ["Yalnız I", "Yalnız II", "I ve III", "II ve III"],
 ["Eksik çıkarım: III'teki fiilî savaş durumu da metinde vardır.", "Ters bilgi: Saldırıyı Osmanlı gemileri başlatmıştır.", "Ters bilgi: II metinle çelişir."],
 "Osmanlı Devleti, Yavuz ve Midilli'nin Karadeniz'de Rus limanlarını bombalamasıyla İttifak devletlerinin yanında savaşa girmiştir.",
 "Alman gemileri + Alman komutanlar → I; bombardıman → III.", cevap="C", beceri="çıkarım"))

# 3 K3 grafik · kolay
S.append(q("grafikli", "kolay", "K3",
 "Grafikte Osmanlı Devleti'nin Birinci Dünya Savaşı'nda savaştığı cephelerin türlerine göre sayısı verilmiştir.\n\n<b>Grafiğe göre aşağıdakilerden hangisi söylenemez?</b>",
 ["Osmanlı Devleti savaşın büyük bölümünde saldırı cephelerinde savaşmıştır.", "Osmanlı Devleti en çok savunma cephesinde savaşmıştır.",
  "Osmanlı Devleti kendi sınırları dışında da savaşmıştır.", "Osmanlı ordusu çok sayıda cepheye bölünmek zorunda kalmıştır."],
 ["Veri okuma: Savunma cephesi sayısı (4) en yüksektir.", "Veri okuma: Yardım cepheleri sınır dışındadır.", "Veri okuma: Toplam 9 cephe vardır."],
 "Osmanlı Devleti iki saldırı, dört savunma ve üç yardım cephesinde savaşmıştır.", "Saldırı 2 < savunma 4.",
 g=("bar", "Osmanlı Devleti'nin cepheleri", ["Saldırı", "Savunma", "Yardım"], [2, 4, 3], "Cephe sayısı", dict(renkler=["#C8102E", "#2f6496", "#4d7d2a"], ymax=5)),
 kok_tipi="olumsuz", beceri="grafik yorumlama"))

# 4 K13 görüş balon · orta
S.append(q("görselli", "orta", "K13",
 "Görselde soldan sağa Zeynep, Ali ve Can, Osmanlı Devleti'nin Birinci Dünya Savaşı'na girmesi hakkındaki görüşlerini paylaşmaktadır.\n\n<b>Hangi öğrencilerin görüşü tarihî bilgilerle uyumludur?</b>",
 ["Zeynep ve Can", "Yalnız Zeynep", "Zeynep ve Ali", "Ali ve Can"],
 ["Eksik değerlendirme: Can'ın görüşü de doğrudur.", "Ters bilgi: Osmanlı İttifak devletlerinin yanında savaşmıştır.", "Ters bilgi: Ali'nin görüşü yanlıştır."],
 "Osmanlı Devleti kaybettiği toprakları geri almak ve siyasi yalnızlıktan kurtulmak için İttifak devletlerinin yanında savaşa girmiştir.",
 "Zeynep D, Ali Y (İttifak), Can D.",
 g=("ust", "V11", ["Balkan Savaşları'nda kaybedilen toprakları geri almak istendi.", "Osmanlı, savaşa İtilaf devletlerinin yanında girdi.", "Osmanlı, siyasi yalnızlıktan kurtulmak istedi."], [], 38),
 kok_tipi="görüş", beceri="değerlendirme"))

# 5 K6 eşleştirme 3+3 · orta
S.append(q("görselli", "orta", "K6",
 "Yukarıdaki şemanın sol sütununda cephe adları, sağ sütununda bu cephelerde yaşanan gelişmeler karışık olarak verilmiştir.\n\n<b>Cephe ile gelişmelerin doğru eşleştirilmesi aşağıdakilerden hangisidir?</b>",
 ["1-c, 2-a, 3-b", "1-a, 2-c, 3-b", "1-b, 2-a, 3-c", "1-c, 2-b, 3-a"],
 ["Karıştırılan cephe: Sarıkamış Kafkas'tadır.", "Karıştırılan cephe: Kutülamare Irak'tadır.", "Karıştırılan cephe: Irak ile Kafkas yer değiştirmiş."],
 "18 Mart 1915 Çanakkale'de, Sarıkamış harekâtı Kafkas'ta, Kutülamare zaferi Irak Cephesi'nde gerçekleşmiştir.", "1-c, 2-a, 3-b.",
 g=("ust", "V13", ["Çanakkale Cephesi", "Kafkas Cephesi", "Irak Cephesi", "Sarıkamış harekâtı", "Kutülamare zaferi", "18 Mart deniz zaferi"], [], 46, eslestir_ek(3)),
 kok_tipi="eşleştirme", beceri="sınıflama"))

# 6 K7 zaman şeridi · orta
S.append(q("görselli", "orta", "K7",
 "Zaman şeridinde Osmanlı Devleti'nin savaş yıllarına ait bazı gelişmeler tarih sırasıyla verilmiş, kesikli kutu boş bırakılmıştır.\n\n<b>Kesikli kutuya aşağıdakilerden hangisi yazılmalıdır?</b>",
 ["Çanakkale kara savaşlarının başlaması", "Mondros Ateşkes Antlaşması'nın imzalanması", "Saraybosna suikastı", "Rusya'da Bolşevik İhtilali'nin çıkması"],
 ["Kronoloji: Mondros 1918'dedir, Kutülamare'den sonradır.", "Kronoloji: Suikast Haziran 1914'te, ittifaktan öncedir.", "Kronoloji: Bolşevik İhtilali 1917'dedir."],
 "Kara savaşları 25 Nisan 1915'te başlamış, Kutülamare zaferi Nisan 1916'da kazanılmıştır.", "Ekim 1914 ile Nisan 1916 arası → Nisan 1915.",
 g=("ust", "V31", ["Ağustos 1914 · Almanya ile ittifak", "Eylül 1914 · Kapitülasyonların kaldırılması", "Ekim 1914 · Rus limanlarının bombalanması", "?", "Nisan 1916 · Kutülamare zaferi"], [], 36),
 kok_tipi="sıralama", beceri="kronoloji"))

# 7 K9 D/Y · kolay
S.append(q("bağlam", "kolay", "K9",
 "Bir öğrenci, Osmanlı Devleti'nin cepheleriyle ilgili aşağıdaki ifadeleri doğru (D) ya da yanlış (Y) olarak işaretleyecektir.\n\n"
 "I. Kafkas Cephesi'nde Osmanlı ordusu Sarıkamış'ta soğuk ve salgın hastalıklar yüzünden ağır kayıp vermiştir.\nII. Kanal Cephesi'nde Osmanlı ordusu Süveyş Kanalı'nı ele geçirmiştir.\n"
 "III. Galiçya, Osmanlı Devleti'nin müttefikine yardım için asker gönderdiği bir cephedir.\nIV. Hicaz-Yemen Cephesi'nde Medine uzun süre savunulmuştur.\n\n<b>Bütün ifadeleri doğru işaretleyen öğrencinin sıralaması aşağıdakilerden hangisidir?</b>",
 ["D - Y - D - D", "D - D - D - Y", "Y - Y - D - D", "D - Y - Y - D"],
 ["Kavram yanılgısı: Kanal ele geçirilememiştir; Medine savunması doğrudur.", "Kavram yanılgısı: Sarıkamış'taki kayıp doğrudur.", "Kavram yanılgısı: Galiçya bir yardım cephesidir."],
 "Kanal seferleri başarısız olmuş; Fahrettin Paşa Medine'yi savaş sonrasına kadar savunmuştur.", "D, Y, D, D.", cevap="A", beceri="bilgi değerlendirme"))

# 8 K10 hata bulma not kartı · orta
S.append(q("görselli", "orta", "K10",
 "Yukarıda Elif'in Çanakkale Savaşları ile ilgili ders notları verilmiştir.\n\n<b>Elif'in numaralı notlarından hangisi yanlıştır?</b>",
 ["1", "2", "3", "4"],
 ["Doğru not: 18 Mart'ta İtilaf donanması boğazı geçememiştir.", "Doğru not: Mustafa Kemal Anafartalar'da başarı kazanmıştır.", "Doğru not: Bulgaristan Ekim 1915'te İttifak devletlerine katılmıştır."],
 "Çanakkale geçilemediği için İtilaf devletleri Rusya'ya yardım ulaştıramamıştır.", "3 yanlış: Yardım ulaştırılamadı.", cevap="C",
 g=("gk", "numarali", "Elif'in notları: Çanakkale", ["18 Mart 1915'te İtilaf donanması Çanakkale Boğazı'nı geçemedi.", "Kara savaşlarında Mustafa Kemal, Anafartalar'da önemli bir başarı kazandı.",
    "Boğazın geçilememesine rağmen İtilaf devletleri Rusya'ya deniz yoluyla yardım ulaştırdı.", "Çanakkale'deki başarı, Bulgaristan'ın İttifak devletlerinin yanında savaşa girmesinde etkili oldu."]),
 beceri="hata bulma"))

# 9 K4 hesap/çıkarım cephe sayısı · orta
S.append(q("bağlam", "orta", "K4",
 "Osmanlı Devleti, Birinci Dünya Savaşı'nda toplam dokuz cephede savaşmıştır. Bu cephelerden ikisi saldırı, üçü müttefiklere yardım amacıyla açılmış; geri kalanlar ise savunma cepheleridir.\n\n"
 "<b>Buna göre, Osmanlı Devleti'nin kendi topraklarında savunma amacıyla savaştığı cephe sayısı ile bu cephelerden biri aşağıdakilerin hangisinde birlikte verilmiştir?</b>",
 ["4 - Irak", "3 - Kafkas", "4 - Galiçya", "5 - Kanal"],
 ["Hesap ve cephe hatası: Kafkas saldırı cephesidir.", "Cephe hatası: Galiçya yardım cephesidir.", "Hesap hatası: 9 − 2 − 3 = 4."],
 "Savunma cepheleri: Çanakkale, Irak, Suriye-Filistin, Hicaz-Yemen.", "9 − 2 − 3 = 4; Irak savunma.", beceri="hesaplama"))

# 10 K8 kavram haritası · kolay
S.append(q("görselli", "kolay", "K8",
 "Yukarıdaki kavram haritasında Osmanlı Devleti'nin Birinci Dünya Savaşı'na girme nedenleri verilmiş, bir kutu boş bırakılmıştır.\n\n<b>Boş kutuya aşağıdakilerden hangisi yazılabilir?</b>",
 ["Kapitülasyonlardan kurtulmak", "Boğazları İtilaf gemilerine açmak", "Sömürgelerini genişletmek için Afrika'ya yerleşmek", "Rusya ile ittifak kurmak"],
 ["Ters bilgi: Osmanlı Boğazları kapatmıştır.", "İlgisiz: Osmanlı'nın sömürge arayışı yoktur.", "Ters bilgi: Rusya düşman bloktadır."],
 "Osmanlı Devleti kapitülasyonları kaldırarak ekonomik bağımsızlık kazanmayı da amaçlamıştır.", "Boş kutu bir giriş nedeni olmalı.",
 g=("ust", "V33", ["Kaybedilen toprakları geri almak", "Siyasi yalnızlıktan kurtulmak", "Almanya'nın savaşı kazanacağına güven", "?", "İttihat ve Terakki'nin Almanya'ya yakınlığı", "Balkanlardaki itibarı yeniden kazanmak", "OSMANLI SAVAŞA NEDEN GİRDİ?"], [], 34),
 beceri="kavram"))

# 11 H1 belge · zor
S.append(q("uzun şıklı + görselli", "zor", "H1",
 "Görseldeki mektubu Çanakkale'de savaşan bir asker 1915 yazında ailesine yazmıştır (temsilîdir).\n\n<b>Bu mektuba dayanarak aşağıdakilerden hangisine ulaşılabilir?</b>",
 ["Çanakkale'de siperler arasındaki mesafenin kısa olması, çatışmaların çok yakından ve ağır kayıplarla sürdüğünü göstermektedir.",
  "Çanakkale'de savaş, yalnızca İtilaf donanmasıyla yapılan deniz çatışmalarından oluşmuştur.",
  "Mektubu yazan asker, savaşın kısa sürede biteceğine ve cephenin dağılacağına inanmaktadır.",
  "Çanakkale'de cepheye yiyecek ve cephane ulaştırılmasında hiçbir sorun yaşanmamıştır."],
 ["Ters bilgi: Mektupta siper ve kara çatışmaları anlatılır.", "Dayanaksız: Asker direnme kararlılığını anlatmaktadır.", "Ters bilgi: Mektupta suyun ve ekmeğin kıt olduğu yazılıdır."],
 "Çanakkale kara savaşlarında siperler bazı yerlerde birkaç metre arayla kazılmış, çatışmalar ağır kayıplarla sürmüştür.", "Siperler arası 8 adım → yakın, ağır çatışma.",
 g=("ust", "V25", ["Anacığım, siperimiz ile düşman siperi arasında sekiz adım var. Gece gündüz bomba sesi eksik olmuyor. Su da ekmek de az geliyor ama arkadaşlarımla omuz omuzayız. Bu toprağı bırakmayacağız. Dua edin."], [], 46),
 beceri="kaynak yorumlama"))

# 12 Tip3c varsayım · zor
S.append(q("bağlam", "zor", "Tip3c",
 "Çanakkale Savaşları'nda İtilaf devletlerinin amaçları şunlardı: İstanbul'u alarak Osmanlı Devleti'ni savaş dışı bırakmak, Boğazlar yoluyla Rusya'ya yardım ulaştırmak ve Balkan devletlerini kendi yanlarına çekmek.\n\n"
 "<b>İtilaf devletleri Çanakkale'yi geçmeyi başarsaydı aşağıdakilerden hangisinin gerçekleşme ihtimali en yüksek olurdu?</b>",
 ["Rusya'ya yardım ulaşacağı için Rusya'nın savaştan çekilmesi gecikebilirdi.", "Bulgaristan, İttifak devletlerinin yanında daha erken savaşa girerdi.",
  "Osmanlı Devleti'nin savaştığı cephe sayısı artardı.", "Almanya'nın Osmanlı Devleti'ne verdiği destek artardı."],
 ["Ters çıkarım: Bulgaristan, İtilaf'ın başarısızlığından sonra İttifak'a katılmıştır.", "Dayanaksız: İstanbul düşerse Osmanlı savaş dışı kalabilirdi.", "Dayanaksız: İstanbul'un düşmesi bağlantıyı keserdi."],
 "Çanakkale geçilemediğinden Rusya'ya yardım ulaşmadı; bu durum Rusya'daki ihtilalde ve Rusya'nın savaştan çekilmesinde etkili oldu.",
 "Geçilseydi → yardım → Rusya'nın çekilmesi gecikir.", kok_tipi="varsayım", beceri="varsayım"))

# 13 K12 ağaç · zor
S.append(q("görselli", "zor", "K12",
 "Yukarıdaki etkinlikte Y1'den başlanarak her yargı doğru (D) ya da yanlış (Y) olarak değerlendirilip ilerlenecektir.\n\n<b>Bütün değerlendirmeleri doğru yapan öğrenci hangi çıkışa ulaşır?</b>",
 ["1", "2", "3", "5"],
 ["Kavram yanılgısı: Y3 yanlış sanılmış.", "Kavram yanılgısı: Y2 yanlış sanılmış.", "Kavram yanılgısı: Y1 yanlış sanılmış."],
 "Osmanlı kapitülasyonları Eylül 1914'te kaldırdığını ilan etti (D). Kanal Cephesi bir saldırı cephesidir (D). Mustafa Kemal Çanakkale'de görev yapmıştır (D).",
 "D → D → D = 1. çıkış.", cevap="A",
 g=("gk", "agac", ["Osmanlı Devleti, Eylül 1914'te kapitülasyonları kaldırdığını ilan etti.", "Kanal Cephesi, Osmanlı Devleti'nin saldırı amacıyla açtığı cephelerdendir.",
                   "Mustafa Kemal, Çanakkale Savaşları'nda görev yapmıştır."]), beceri="değerlendirme"))

O = [
 oy("Osmanlı Devleti, Birinci Dünya Savaşı'nda dokuz ayrı cephede savaşmıştır. Bu cephelerin bir kısmı Osmanlı topraklarından binlerce kilometre uzaktaydı.",
    [("Osmanlı Devleti'nin asker gönderdiği yardım cephelerinden ikisini yazınız.", 5, "Galiçya, Romanya, Makedonya (herhangi ikisi)."),
     ("Çok sayıda cephede savaşmanın Osmanlı Devleti'ni nasıl etkilediğini iki yönüyle açıklayınız.", 10,
      "Ordu bölündü ve zayıfladı; insan ve ekonomik kaynaklar tükendi; asıl toprakları savunmak zorlaştı (her yön 5 puan).")], g=("ust", "V01", [])),
 oy("Almanya, Osmanlı Devleti'nin yanında savaşa girmesini istiyordu. Halifenin “cihat” ilanıyla İngiltere ve Fransa'nın sömürgelerindeki Müslümanları ayaklandırmayı ve Boğazları kapatmayı amaçlıyordu.",
    [("Almanya'nın Osmanlı Devleti'ni yanında istemesinin bir nedenini yazınız.", 5, "Halifenin etkisinden yararlanmak / Boğazları kapatmak / yeni cepheler açtırmak."),
     ("Boğazların kapatılmasının Rusya'yı nasıl etkilediğini açıklayınız.", 10, "Rusya, müttefiklerinden silah ve cephane alamadı, buğdayını satamadı; ekonomik ve askerî olarak zayıfladı.")]),
 oy("Çanakkale'de Mustafa Kemal'in askerlerine söylediği “Ben size taarruzu emretmiyorum, ölmeyi emrediyorum.” sözü bilinmektedir.",
    [("Bu sözün söylendiği cephenin adını yazınız.", 5, "Çanakkale Cephesi (Arıburnu)."),
     ("Bu sözün askerler üzerindeki etkisini ve Çanakkale Savaşları'nın Mustafa Kemal'e kazandırdıklarını açıklayınız.", 10,
      "Askerler fedakârca savaştı, düşmanın ilerleyişi durduruldu; Mustafa Kemal tanındı, halkın ve ordunun güvenini kazandı.")]),
]
if __name__ == "__main__": set_kaydet("2", 1, S, O, tohum=0)
