from arac import *
S = []
DEV = (["İngiltere", "Rusya", "Fransa"], [6, 3, 2])
# 1 K2 mayın haritası · orta
S.append(q("görselli", "orta", "K2",
 "Haritada Çanakkale Boğazı'nın Ege'ye açılan bölümü gösterilmiştir. Siyah noktalar Nusret mayın gemisinin Mart 1915'te Erenköy koyuna döşediği mayınları, gemiler ise İtilaf zırhlılarını temsil etmektedir. "
 "İtilaf zırhlıları kıyıdaki tabyaları bombaladıktan sonra bu koyda dönüş yapıyordu.\n\n<b>Mayınların bu koya döşenmesinin amacı aşağıdakilerden hangisidir?</b>",
 ["İtilaf zırhlılarının dönüş yaptığı alanı tehlikeli hâle getirmek", "Boğazın Karadeniz çıkışını kapatmak",
  "Osmanlı gemilerinin Ege'ye çıkmasını engellemek", "Kara savaşlarında düşman askerlerinin çıkarma yapmasını kolaylaştırmak"],
 ["Harita okuma: Koy Ege tarafındadır.", "Ters çıkarım: Mayınlar düşman gemilerine karşıdır.", "Ters çıkarım: Mayınlar düşmana kolaylık sağlamaz."],
 "Nusret'in Erenköy koyuna döşediği mayınlar 18 Mart'ta İtilaf zırhlılarının batmasında etkili olmuştur.", "Dönüş alanı → mayın.",
 g=("ust", "V04", []), beceri="harita okuma"))

# 2 K1 öncüllü · orta
S.append(q("öncüllü", "orta", "K1",
 "Osmanlı Devleti'nin Birinci Dünya Savaşı'na girme kararı, Meclis'e danışılmadan, yönetimdeki İttihat ve Terakki Cemiyeti'nin önde gelen birkaç ismi tarafından alındı. Almanya ile ittifak antlaşması da gizli tutuldu.\n\n"
 "Bu bilgilere göre,\nI. Savaşa girme kararı dar bir yönetici kadronun etkisiyle alınmıştır.\nII. Halkın ve Meclis'in görüşü karar sürecine yansımamıştır.\nIII. Bu dönemde padişah, savaş kararını tek başına vermiştir.\n\n"
 "<b>yargılarından hangilerine ulaşılabilir?</b>",
 ["I ve II", "Yalnız I", "Yalnız III", "II ve III"],
 ["Eksik çıkarım: II de metinden çıkar.", "Ters bilgi: Kararı birkaç yönetici almıştır.", "Ters bilgi: III metinle çelişir."],
 "İttihat ve Terakki yönetimi savaş kararını Meclis'e danışmadan almıştır.", "I ve II doğru.", beceri="çıkarım"))

# 3 K3 iraksak olumsuz · kolay
S.append(q("görselli", "kolay", "K3",
 "Şemada Osmanlı Devleti'nin Birinci Dünya Savaşı'na girmesinin sonuçları yazılacaktır.\n\n<b>Aşağıdakilerden hangisi sonuç kutularından birine yazılamaz?</b>",
 ["Kapitülasyonların kaldırıldığının ilan edilmesi", "Kafkas Cephesi'nin açılması", "Rusya, İngiltere ve Fransa'nın Osmanlı'ya savaş ilan etmesi", "Osmanlı Devleti'nin çok sayıda cephede savaşması"],
 ["Uygun sonuç: Kafkas Cephesi Kasım 1914'te açılmıştır.", "Uygun sonuç: Kasım 1914'te bu devletler Osmanlı'ya savaş ilan etmiştir.", "Uygun sonuç: Dokuz cephede savaşılmıştır."],
 "Kapitülasyonların kaldırılması Eylül 1914'te, yani Osmanlı savaşa girmeden önce ilan edilmiştir; bu bir sonuç değildir.", "Kapitülasyonlar savaşa girişten önce.",
 g=("ust", "V08", ["OSMANLI SAVAŞA GİRDİ (Kasım 1914)", "", "", "", ""], [], 38), kok_tipi="olumsuz", beceri="neden-sonuç"))

# 4 K5 tablo · orta
S.append(q("görselli", "orta", "K5",
 "Tabloda Osmanlı Devleti'nin bazı cepheleri, bu cephelerin türü ve sonuçları verilmiştir.\n\n<b>Tabloya göre aşağıdakilerden hangisi söylenebilir?</b>",
 ["Savunma cephelerinin bazılarında önemli zaferler kazanılmıştır.", "Saldırı cephelerinin hepsinde kalıcı başarı sağlanmıştır.",
  "Savunma cephelerinin hepsi kaybedilmiştir.", "Tablodaki cephelerin hepsi Avrupa'dadır."],
 ["Tablo okuma: Kanal'da başarı sağlanamamıştır.", "Tablo okuma: Çanakkale'de zafer kazanılmıştır.", "Tablo okuma: Cepheler Anadolu ve Orta Doğu'dadır."],
 "Osmanlı Devleti Çanakkale ve Kutülamare'de önemli zaferler kazanmıştır.", "Çanakkale zafer, Irak'ta Kut zaferi.",
 g=("gk", "tablo_svg", ["Cephe", "Türü", "Sonuç"],
    [["Kafkas", "Saldırı", "Sarıkamış yenilgisi; 1918'de kayıplar geri alındı."], ["Kanal", "Saldırı", "İki harekât da başarısız oldu."],
     ["Çanakkale", "Savunma", "İtilaf devletleri geri çekildi."], ["Irak", "Savunma", "Kut'ta zafer; 1917'de Bağdat kaybedildi."]], [96, 80, 212]),
 beceri="tablo okuma"))

# 5 K6 eşleştirme 4+4 · kolay
S.append(q("görselli", "kolay", "K6",
 "Şemanın sol sütununda Birinci Dünya Savaşı ile ilgili bazı adlar, sağ sütununda bunların açıklamaları karışık olarak verilmiştir.\n\n<b>Doğru eşleştirme aşağıdakilerden hangisidir?</b>",
 ["1-c, 2-a, 3-d, 4-b", "1-d, 2-a, 3-c, 4-b", "1-c, 2-b, 3-d, 4-a", "1-a, 2-c, 3-d, 4-b"],
 ["Karıştırılan ad: Nusret mayın gemisi, Yavuz eski Goben'dir.", "Karıştırılan ad: Anzak askerdir, Medine Müdafii Fahrettin Paşa'dır.", "Karıştırılan ad: Nusret ile Anzak yer değiştirmiş."],
 "Nusret mayın gemisi, Anzak Avustralya-Yeni Zelanda askerleri, Yavuz eski Goben, Medine Müdafii Fahrettin Paşa'dır.", "1-c, 2-a, 3-d, 4-b.",
 g=("ust", "V34", ["Nusret", "Anzak", "Yavuz", "Medine Müdafii", "Avustralya ve Yeni Zelanda askerleri", "Fahrettin Paşa'ya verilen unvan",
                   "Erenköy koyuna mayın döşeyen gemi", "Goben adlı Alman gemisinin yeni adı"], [], 40, eslestir_ek(4)),
 kok_tipi="eşleştirme", beceri="kavram"))

# 6 K7 sıralama · kolay
S.append(q("bağlam", "kolay", "K7",
 "Mustafa Kemal'in Birinci Dünya Savaşı'ndaki bazı görev ve başarıları şunlardır:\n\nI. Anafartalar Grubu Komutanı olarak düşmanı durdurması\nII. Arıburnu'nda 19. Tümen Komutanı olarak çıkarmayı karşılaması\nIII. Kafkas Cephesi'nde Muş ve Bitlis'i geri alması\nIV. 7. Ordu Komutanı olarak Suriye'de görev yapması\n\n"
 "<b>Bu görev ve başarıların eskiden yeniye doğru sıralanışı aşağıdakilerden hangisidir?</b>",
 ["II - I - III - IV", "I - II - III - IV", "II - III - I - IV", "III - II - I - IV"],
 ["Kronoloji: Arıburnu (Nisan 1915) Anafartalar'dan (Ağustos 1915) öncedir.", "Kronoloji: Anafartalar (1915) Muş-Bitlis'ten (1916) öncedir.", "Kronoloji: Kafkas görevi Çanakkale'den sonradır."],
 "Nisan 1915 Arıburnu, Ağustos 1915 Anafartalar, Ağustos 1916 Muş-Bitlis, 1917-1918 Suriye.", "II → I → III → IV.", kok_tipi="sıralama", beceri="kronoloji"))

# 7 K9 grafik D/Y · zor
S.append(q("grafikli", "zor", "K9",
 "Grafikte Osmanlı Devleti'nin dokuz cephesinde karşısında yer alan bazı İtilaf devletlerinin kaç cephede bulunduğu verilmiştir.\n\n"
 "I. Osmanlı Devleti en çok cephede İngiltere ile karşı karşıya gelmiştir.\nII. Rusya ile savaşılan cephelerin hepsi Osmanlı toprakları içindedir.\nIII. Bazı cephelerde Osmanlı Devleti birden fazla İtilaf devletine karşı savaşmıştır.\n\n"
 "<b>Yargıların doğru (D) ya da yanlış (Y) olarak işaretlenmesi aşağıdakilerden hangisidir?</b>",
 ["D - Y - D", "D - D - D", "D - Y - Y", "Y - Y - D"],
 ["Kavram yanılgısı: Galiçya ve Romanya Osmanlı toprakları dışındadır.", "Hesap hatası: 6 + 3 + 2 = 11 > 9; bazı cephelerde birden fazla devlet vardır.", "Veri okuma: İngiltere 6 ile en yüksektir."],
 "İngiltere altı cephede, Rusya Kafkas, Galiçya ve Romanya'da, Fransa Çanakkale ve Makedonya'da Osmanlı'nın karşısında yer almıştır.", "I D; II Y (Galiçya, Romanya); III D (toplam 11 > 9).", cevap="A",
 g=("bar", "Osmanlı'nın karşısında yer aldığı cephe sayısı", DEV[0], DEV[1], "Cephe sayısı", dict(ymax=7)), beceri="grafik yorumlama"))

# 8 K10 hata notlar · orta
S.append(q("görselli", "orta", "K10",
 "Yukarıda Mert'in Suriye-Filistin Cephesi ile ilgili notları verilmiştir.\n\n<b>Mert'in numaralı notlarından hangisi yanlıştır?</b>",
 ["1", "2", "3", "4"],
 ["Doğru not: Kanal'dan sonra İngilizler karşı saldırıya geçmiştir.", "Doğru not: Kudüs Aralık 1917'de kaybedilmiştir.", "Doğru not: Mustafa Kemal 7. Ordu Komutanı olmuştur."],
 "Mustafa Kemal İngiliz ilerleyişini Halep'in kuzeyinde durdurmuştur; bu hat Misakımillî sınırının belirlenmesinde etkili olmuştur.", "4 yanlış: Kahire değil Halep'in kuzeyi.", cevap="D",
 g=("gk", "numarali", "Mert'in notları: Suriye-Filistin", ["Kanal harekâtlarının başarısızlığından sonra İngilizler Filistin'e doğru ilerledi.", "Kudüs, 1917'de İngilizlerin eline geçti.",
    "Mustafa Kemal, bu cephede 7. Ordu Komutanı olarak görev yaptı.", "Mustafa Kemal, İngiliz ilerleyişini Kahire'de durdurdu."]),
 beceri="hata bulma"))

# 9 K12 ağaç · zor
S.append(q("görselli", "zor", "K12",
 "Yukarıdaki etkinlikte Y1'den başlanarak her yargı doğru (D) ya da yanlış (Y) olarak değerlendirilip ilerlenecektir.\n\n<b>Bütün değerlendirmeleri doğru yapan öğrenci hangi çıkışa ulaşır?</b>",
 ["2", "3", "4", "8"],
 ["Kavram yanılgısı: ABD'nin İttifak tarafında olduğu sanılmış.", "Kavram yanılgısı: Y3 doğru sanılmış.", "Kavram yanılgısı: Y1 yanlış sanılmış."],
 "Rusya 1917 ihtilalinden sonra savaştan çekilmiştir (D). ABD İtilaf tarafında savaşa girmiştir (Y). Brest-Litovsk Rusya ile imzalanmıştır (Y).", "D → Y → Y = 4.", cevap="C",
 g=("gk", "agac", ["Rusya, 1917'deki ihtilalden sonra savaştan çekildi.", "ABD, 1917'de İttifak devletlerinin yanında savaşa girdi.",
                   "Brest-Litovsk Antlaşması, Osmanlı Devleti ile İngiltere arasında imzalandı."]), beceri="değerlendirme"))

# 10 K13 iki görüş · orta
S.append(q("bağlam", "orta", "K13",
 "Osmanlı Devleti'nin Birinci Dünya Savaşı'na girmesi hakkında iki tarihçinin görüşleri şöyledir:\n\n"
 "Tarihçi A: “Osmanlı Devleti yalnız kalırsa paylaşılacağından korkuyordu; bu yüzden güçlü bir bloğa katılmayı zorunlu gördü.”\n"
 "Tarihçi B: “Osmanlı ordusu Balkan Savaşları'ndan yeni çıkmıştı; hazırlıksız bir orduyla dokuz cephede savaşmak büyük kayıplara yol açtı.”\n\n"
 "<b>Bu görüşlerle ilgili aşağıdakilerden hangisi doğrudur?</b>",
 ["Tarihçi A kararın nedenine, Tarihçi B ise kararın sonuçlarına odaklanmıştır.", "İki tarihçi de Osmanlı'nın tarafsız kalabileceğini savunmuştur.",
  "Tarihçi B, Osmanlı ordusunun savaşa hazırlıklı girdiğini düşünmektedir.", "Tarihçi A, Osmanlı'nın İtilaf bloğuna katılmasını savunmaktadır."],
 ["Dayanaksız: A, tarafsızlığın tehlikeli olduğunu düşünür.", "Ters okuma: B hazırlıksızlıktan söz eder.", "Dayanaksız: A belirli bir blok adı vermez."],
 "Osmanlı'nın savaşa girişi, nedenleri ve sonuçları bakımından farklı biçimlerde değerlendirilebilir.", "A neden (yalnızlık korkusu), B sonuç (kayıplar).",
 kok_tipi="görüş", beceri="değerlendirme"))

# 11 Tip3c varsayım · zor
S.append(q("bağlam", "zor", "Tip3c",
 "Hicaz demiryolu Şam'dan Medine'ye uzanıyordu. Hicaz-Yemen Cephesi'nde Medine'yi savunan Osmanlı birliklerine asker, yiyecek ve cephane bu demiryoluyla ulaştırılıyordu. "
 "Arap ayaklanması sırasında demiryolu sık sık tahrip edilmesine rağmen Medine, Mondros'tan sonra da bir süre savunuldu.\n\n"
 "<b>Hicaz demiryolu hiç yapılmamış olsaydı aşağıdakilerden hangisinin gerçekleşme ihtimali en yüksek olurdu?</b>",
 ["Medine'ye yardım ulaştırmak çok zorlaşır, şehir bu kadar uzun süre savunulamayabilirdi.", "Arap ayaklanması hiç çıkmazdı.",
  "Kanal Cephesi'nde Süveyş Kanalı ele geçirilirdi.", "İngilizler Irak Cephesi'nde Basra'ya asker çıkaramazdı."],
 ["Dayanaksız: Ayaklanmanın nedeni demiryolu değildir.", "İlgisiz çıkarım: Kanal ayrı bir cephedir.", "İlgisiz çıkarım: Basra çıkarması denizden yapılmıştır."],
 "Hicaz demiryolu, Medine savunmasının can damarı olmuştur.", "Demiryolu yok → ikmal yok → savunma kısa sürerdi.", kok_tipi="varsayım", beceri="varsayım"))

# 12 H1 manşet · kolay
S.append(q("görselli + uzun şıklı", "kolay", "H1",
 "Görselde 19 Mart 1915 tarihli bir gazetenin manşeti kıyı tabyası resminin üzerine yerleştirilmiştir (temsilî).\n\n<b>Bu manşete dayanarak aşağıdakilerden hangisine ulaşılabilir?</b>",
 ["Bir gün önce İtilaf donanmasının boğazı geçme girişimi başarısızlıkla sonuçlanmıştır.",
  "İtilaf donanması boğazı geçerek İstanbul önlerine ulaşmıştır.",
  "Çanakkale'de kara savaşları sona ermiş, İtilaf askerleri çekilmiştir.",
  "Manşet, Kafkas Cephesi'ndeki bir zaferi duyurmaktadır."],
 ["Ters bilgi: Manşet boğazın geçilemediğini söyler.", "Zaman hatası: Kara savaşları 1916'da bitmiştir.", "Konum hatası: Boğaz Çanakkale'dedir."],
 "18 Mart 1915'te İtilaf donanması Çanakkale Boğazı'nı geçemeyerek geri çekilmiştir.", "19 Mart manşeti → 18 Mart başarısı.",
 g=("ust", "V26", ["“DÜŞMAN DONANMASI BOĞAZI GEÇEMEDİ”"], [], 48), beceri="kaynak yorumlama"))

O = [
 oy("Grafikte Osmanlı Devleti'nin dokuz cephesinde karşısında yer alan bazı İtilaf devletlerinin kaç cephede bulunduğu verilmiştir (İngiltere 6, Rusya 3, Fransa 2).",
    [("Osmanlı Devleti'nin Rusya ile savaştığı cephelerden ikisini yazınız.", 5, "Kafkas, Galiçya, Romanya (herhangi ikisi)."),
     ("İngiltere'nin Osmanlı'ya karşı en çok cephede yer almasının nedenlerini açıklayınız.", 10, "Hindistan yolu, Süveyş Kanalı, Orta Doğu petrolleri ve Boğazlar İngiltere için hayati önemdeydi; İngiltere Osmanlı'nın Arap topraklarını ele geçirmek istiyordu.")],
    g=("bar", "Osmanlı'nın karşısında yer aldığı cephe sayısı", DEV[0], DEV[1], "Cephe sayısı", dict(ymax=7))),
 oy("Mustafa Kemal 1918'de Suriye-Filistin Cephesi'nde İngiliz ilerleyişini Halep'in kuzeyinde durdurdu.",
    [("Mustafa Kemal'in bu cephedeki görevini yazınız.", 5, "7. Ordu Komutanı (Yıldırım Orduları Grubu içinde)."),
     ("Bu savunma hattının sonraki yıllardaki önemini açıklayınız.", 10, "Mondros sırasında Türk ordusunun elinde kalan bu hat, Misakımillî'de güney sınırının belirlenmesinde temel alındı.")]),
 oy("Osmanlı Devleti'nin savaşa girme kararı, Meclis'e danışılmadan İttihat ve Terakki yönetimindeki birkaç kişi tarafından alındı.",
    [("Bu dönemde Osmanlı yönetiminde etkili olan cemiyeti yazınız.", 5, "İttihat ve Terakki Cemiyeti."),
     ("Önemli kararların dar bir kadro tarafından alınmasının olası sakıncalarını açıklayınız.", 10, "Halkın ve Meclis'in görüşü alınmaz; kararlar yeterince tartışılmaz; yanlış kararların sorumluluğu belirsizleşir ve bedelini toplum öder.")]),
]
if __name__ == "__main__": set_kaydet("2", 10, S, O, tohum=0)
