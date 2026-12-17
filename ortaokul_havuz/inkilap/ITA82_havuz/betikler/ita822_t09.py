from arac import *
S = []
CAN = (["İngiltere", "Fransa", "Avustralya", "Hindistan", "Yeni Zelanda"], [410, 80, 50, 15, 15])
# 1 K2 Sarıkamış · kolay
S.append(q("görselli", "kolay", "K2",
 "Görselde Birinci Dünya Savaşı'nda bir cephede karlı dağlarda ilerleyen Osmanlı askerleri canlandırılmıştır.\n\n<b>Görselin ait olduğu cephe ve bu cephede yaşanan bir gelişme aşağıdakilerin hangisinde birlikte verilmiştir?</b>",
 ["Kafkas Cephesi - Sarıkamış'ta ağır kış koşullarında büyük kayıplar verilmesi", "Kanal Cephesi - Çölde su sıkıntısı çekilmesi",
  "Çanakkale Cephesi - 18 Mart'ta İtilaf donanmasının yenilmesi", "Irak Cephesi - Kutülamare'de İngiliz ordusunun teslim alınması"],
 ["Görsel okuma: Görselde çöl değil kar vardır.", "Görsel okuma: Görselde deniz ve gemi yoktur.", "Görsel okuma: Karlı dağlar Irak'ın coğrafyasına uymaz."],
 "Kafkas Cephesi'nde Aralık 1914'te başlayan Sarıkamış harekâtında çok sayıda asker soğuktan şehit olmuştur.", "Kar + dağ → Kafkas, Sarıkamış.",
 g=("ust", "V05", []), beceri="görsel yorumlama"))

# 2 K1 öncüllü · orta
S.append(q("öncüllü + bağlam", "orta", "K1",
 "Rusya'da 1917'de ihtilal çıktı ve yeni yönetim savaştan çekilmek istedi. Mart 1918'de imzalanan Brest-Litovsk Antlaşması ile Rusya, 1878'den beri elinde tuttuğu Kars, Ardahan ve Batum'u Osmanlı Devleti'ne geri verdi.\n\n"
 "Bu bilgilere göre,\nI. Osmanlı Devleti Kafkasya'da daha önce kaybettiği toprakları geri almıştır.\nII. Rusya'daki iç karışıklıklar Osmanlı Devleti'nin lehine sonuç doğurmuştur.\nIII. Brest-Litovsk Antlaşması, Osmanlı Devleti'nin savaştan galip çıkmasını sağlamıştır.\n\n"
 "<b>yargılarından hangilerine ulaşılabilir?</b>",
 ["I ve II", "Yalnız I", "Yalnız III", "I, II ve III"],
 ["Eksik çıkarım: II de metinden çıkar.", "Ters bilgi: Osmanlı savaştan yenik çıkmıştır.", "Ters bilgi: III yanlıştır."],
 "Brest-Litovsk ile Elviye-i Selase geri alınmıştır; ancak Osmanlı Devleti savaşın sonunda yenilmiştir.", "I ve II doğru, III yanlış.", beceri="çıkarım"))

# 3 K3 olumsuz gemiler · orta
S.append(q("görselli", "orta", "K3",
 "Görselde Ekim 1914'te Karadeniz'e açılan Yavuz ve Midilli gemileri canlandırılmıştır. Alman komutanların yönetimindeki bu gemiler Rus limanlarını bombalamıştır.\n\n<b>Bu olayla ilgili aşağıdakilerden hangisi söylenemez?</b>",
 ["Osmanlı Devleti, İtilaf devletlerinin saldırısına uğradıktan sonra savaşa girmek zorunda kalmıştır.", "Osmanlı Devleti, Almanya'nın yanında savaşa girmiştir.",
  "Bu olay, Osmanlı Devleti ile Rusya arasında savaş durumunu başlatmıştır.", "Almanya, Osmanlı Devleti'ni savaşa sokmak istemiştir."],
 ["Uygun yargı: Osmanlı İttifak tarafında savaşa girmiştir.", "Uygun yargı: Bombardıman savaşı başlatmıştır.", "Uygun yargı: Gemiler Alman komutanların yönetimindedir."],
 "Saldırıyı Osmanlı bayrağı taşıyan gemiler başlatmış, Osmanlı Devleti fiilen savaşa girmiştir.", "Saldırıyı başlatan Osmanlı gemileri.",
 g=("ust", "V27", ["Ekim 1914 · Karadeniz'e açılış"], [], 56), kok_tipi="olumsuz", beceri="çıkarım"))

# 4 K4 grafik · orta
S.append(q("grafikli", "orta", "K4",
 "Grafikte Çanakkale Savaşları'na İtilaf devletleri tarafından gönderilen askerlerin geldikleri yerlere göre sayısı temsilî olarak verilmiştir.\n\n"
 "<b>Grafiğe göre İngiltere'den gelen asker sayısı, Fransa'dan gelenlerin yaklaşık kaç katıdır?</b>",
 ["2 katı", "3 katı", "5 katı", "8 katı"],
 ["Hesap hatası: 2 kat yalnızca 160 bin eder.", "Hesap hatası: 3 kat 240 bin eder; 410 / 80 ≈ 5.", "Hesap hatası: 8 kat 640 bin eder."],
 "Çanakkale'de İngiltere ve sömürgeleri ile Fransa'dan gelen çok uluslu bir ordu savaşmıştır.", "410 ÷ 80 ≈ 5.", cevap="C",
 g=("bar", "Çanakkale'ye gelen İtilaf askerleri (temsilî)", CAN[0], CAN[1], "bin kişi"), beceri="hesaplama"))

# 5 K6 eşleştirme yıllar · kolay
S.append(q("görselli", "kolay", "K6",
 "Şemanın sol sütununda Birinci Dünya Savaşı'na ait bazı gelişmeler, sağ sütununda yıllar karışık olarak verilmiştir.\n\n<b>Doğru eşleştirme aşağıdakilerden hangisidir?</b>",
 ["I-c, II-d, III-a, IV-b", "I-d, II-c, III-a, IV-b", "I-c, II-d, III-b, IV-a", "I-a, II-d, III-c, IV-b"],
 ["Kronoloji: 18 Mart 1915, Kut 1916'dır.", "Kronoloji: Brest-Litovsk 1918, ABD 1917'dir.", "Kronoloji: 18 Mart 1915'tir."],
 "18 Mart 1915, Kutülamare 1916, ABD'nin savaşa girmesi 1917, Brest-Litovsk 1918.", "I-c, II-d, III-a, IV-b.",
 g=("gk", "eslestir", [("I", "18 Mart deniz zaferi"), ("II", "Kutülamare zaferi"), ("III", "Brest-Litovsk Antlaşması"), ("IV", "ABD'nin savaşa girmesi")],
    [("a", "1918"), ("b", "1917"), ("c", "1915"), ("d", "1916")], "Gelişme", "Yıl"),
 kok_tipi="eşleştirme", beceri="kronoloji"))

# 6 K8 zaman şeridi · kolay
S.append(q("görselli", "kolay", "K8",
 "Zaman şeridinde Osmanlı Devleti'nin savaş yıllarına ait gelişmeler tarih sırasıyla verilmiş, kesikli kutu boş bırakılmıştır.\n\n<b>Kesikli kutuya aşağıdakilerden hangisi yazılmalıdır?</b>",
 ["18 Mart deniz zaferi", "Bakü'ye girilmesi", "Brest-Litovsk Antlaşması", "Kudüs'ün kaybedilmesi"],
 ["Kronoloji: Bakü'ye Eylül 1918'de girilmiştir.", "Kronoloji: Brest-Litovsk Mart 1918'dedir.", "Kronoloji: Kudüs Aralık 1917'de kaybedilmiştir."],
 "18 Mart 1915, Birinci Kanal harekâtı (Şubat 1915) ile Kutülamare zaferi (Nisan 1916) arasındadır.", "Şubat 1915 - Nisan 1916 arası → 18 Mart 1915.",
 g=("ust", "V31", ["Ağustos 1914 · Almanya ile gizli ittifak", "Kasım 1914 · Halifenin cihat çağrısı", "Şubat 1915 · Birinci Kanal harekâtı", "?", "Nisan 1916 · Kutülamare zaferi"], [], 36),
 beceri="kronoloji"))

# 7 K9 D/Y Hicaz haritası · orta
S.append(q("görselli", "orta", "K9",
 "Haritada Hicaz demiryolu ve bazı şehirler gösterilmiştir (1 Şam, 2 Medine, 3 Mekke, 4 San'a).\n\n"
 "I. Hicaz demiryolu Şam'dan Medine'ye uzanır.\nII. 3 numaralı şehir demiryolunun ulaşmadığı bir şehirdir.\nIII. Hicaz-Yemen, Osmanlı Devleti'nin yardım cephelerinden biridir.\nIV. Hicaz'da Osmanlı'ya karşı ayaklanma 1916'da başlamıştır.\n\n"
 "<b>Yargıların doğru (D) ya da yanlış (Y) olarak işaretlenmesi aşağıdakilerden hangisidir?</b>",
 ["D - D - Y - D", "D - Y - Y - D", "D - D - D - D", "Y - D - Y - D"],
 ["Harita okuma: Demiryolu Medine'de biter, Mekke'ye ulaşmaz.", "Kavram yanılgısı: Hicaz-Yemen bir savunma cephesidir.", "Harita okuma: Demiryolu Şam'dan Medine'ye uzanır."],
 "Hicaz demiryolu Şam-Medine arasındadır; Hicaz-Yemen savunma cephesidir; Şerif Hüseyin ayaklanması 1916'da başlamıştır.", "D, D, Y, D.", cevap="A",
 g=("ust", "V24", [], ["1", "2", "3", "4"], 46), beceri="harita okuma"))

# 8 K10 hata kartlar · zor
S.append(q("görselli", "zor", "K10",
 "Numaralı kartlara Osmanlı Devleti'nin farklı cephelerindeki gelişmeler yazılmıştır.\n\n<b>Hangi numaralı karttaki bilgi yanlıştır?</b>",
 ["2", "3", "5", "6"],
 ["Doğru kart: İngilizler 1914'te Basra'ya çıkmıştır.", "Doğru kart: 18 Mart'ta Nusret'in mayınları etkili olmuştur.", "Doğru kart: Bükreş Aralık 1916'da alınmış, Osmanlı birlikleri de bu cephede savaşmıştır."],
 "Kudüs Aralık 1917'de İngilizlerin eline geçmiştir.", "3. kart yanlış.", cevap="B",
 g=("ust", "V12", ["Kafkas: Osmanlı birlikleri 1918'de Bakü'ye girdi.", "Irak: İngilizler 1914'te Basra'ya asker çıkardı.", "Suriye-Filistin: Kudüs savaşın sonuna kadar Osmanlı'da kaldı.",
                   "Kanal: Harekât Cemal Paşa komutasında yapıldı.", "Çanakkale: 18 Mart'ta Nusret'in mayınları etkili oldu.", "Romanya: Osmanlı birlikleri de bu cephede savaştı."], [], 32, kart_ek(6)),
 beceri="hata bulma"))

# 9 K13 görüş karargâh · orta
S.append(q("görselli", "orta", "K13",
 "Görselde Mart 1918'de bir cephe karargâhında konuşan iki askerin sözleri panolara yazılmıştır. Soldaki pano 1. askerin, sağdaki pano 2. askerin sözlerini göstermektedir.\n\n"
 "<b>Askerlerin sözleri tarihî bilgilerle karşılaştırıldığında aşağıdakilerden hangisi doğrudur?</b>",
 ["Yalnız 1. askerin söylediği doğrudur.", "Yalnız 2. askerin söylediği doğrudur.", "İki askerin söylediği de doğrudur.", "İki askerin söylediği de yanlıştır."],
 ["Ters değerlendirme: Çanakkale geçilememiştir.", "Eksik değerlendirme: 2. askerin sözü yanlıştır.", "Ters değerlendirme: 1. askerin sözü doğrudur."],
 "Mart 1918'de Brest-Litovsk ile Kars ve Ardahan geri alınmıştır; Çanakkale ise hiçbir zaman geçilememiştir.", "1 D, 2 Y.", cevap="A",
 g=("ust", "V28", ["1: Rusya savaştan çekildi, Kars ve Ardahan'a dönüyoruz.", "2: Çanakkale geçildi, düşman İstanbul'a girdi."], [], 36), kok_tipi="görüş", beceri="değerlendirme"))

# 10 Tip3d düzeltme · kolay
S.append(q("bağlam", "kolay", "Tip3d",
 "Kerem'in sınav kâğıdındaki cümle şudur: “Bulgaristan'ın Eylül 1918'de savaştan çekilmesiyle Osmanlı Devleti ile Almanya arasındaki deniz bağlantısı kesildi.”\n\n"
 "<b>Cümleyi doğru hâle getirmek için aşağıdakilerden hangisi yapılmalıdır?</b>",
 ["“deniz” yerine “kara” yazılmalıdır.", "“Bulgaristan” yerine “İtalya” yazılmalıdır.", "“1918” yerine “1914” yazılmalıdır.", "“Almanya” yerine “İngiltere” yazılmalıdır."],
 ["Yanlış düzeltme: İtalya İtilaf'tadır.", "Yanlış düzeltme: Bulgaristan 1918'de çekilmiştir.", "Yanlış düzeltme: İngiltere düşman bloktadır."],
 "Bulgaristan, Almanya ile Osmanlı arasındaki kara (demiryolu) bağlantısını sağlıyordu.", "Bağlantı karadan sağlanıyordu.", kok_tipi="düzeltme", beceri="hata düzeltme"))

# 11 H1 mektup · zor
S.append(q("uzun şıklı + görselli", "zor", "H1",
 "Görselde 1916'da bir Osmanlı askerinin cepheden ailesine yazdığı mektup temsilî olarak verilmiştir.\n\n<b>Bu mektuba dayanarak aşağıdakilerden hangisine ulaşılabilir?</b>",
 ["Osmanlı Devleti, müttefikine yardım etmek için kendi topraklarından uzaktaki bir cepheye asker göndermiştir.",
  "Mektubu yazan asker, Osmanlı topraklarını İngilizlere karşı savunmaktadır.",
  "Asker, Avusturya-Macaristan ordusuna karşı savaşmaktadır.",
  "Mektup, Çanakkale'deki kara savaşları sırasında yazılmıştır."],
 ["Ters bilgi: Karşıda Ruslar vardır.", "Ters bilgi: Avusturya askerleri müttefiktir.", "Konum hatası: Galiçya Avrupa'dadır."],
 "Osmanlı Devleti 1916'da Galiçya'ya, Ruslara karşı savaşan Avusturya-Macaristan'a yardım için kolordu göndermiştir.", "Galiçya + Avusturya ile aynı siper + karşıda Rus → yardım cephesi.",
 g=("ust", "V25", ["Galiçya, 1916. Bizi Avusturya askerleriyle aynı siperlere yerleştirdiler. Karşımızda Ruslar var. Memleketten çok uzaktayız, dillerini bilmediğimiz insanlarla omuz omuza savaşıyoruz."], [], 46),
 beceri="kaynak yorumlama"))

# 12 K11 hipotez-kanıt · zor
S.append(q("bağlam", "zor", "K11",
 "Bir araştırmacı şu hipotezi savunmaktadır: “Osmanlı Devleti'nin Arap topraklarını kaybetmesinde yalnızca cephelerdeki yenilgiler değil, bölgedeki ayaklanmalar da etkili olmuştur.”\n\n"
 "<b>Aşağıdakilerden hangisi bu hipotezi destekleyen bir kanıttır?</b>",
 ["Şerif Hüseyin'in İngiliz desteğiyle ayaklanması ve Hicaz demiryolunun sık sık tahrip edilmesi", "İngilizlerin Basra'ya asker çıkarması",
  "Kanal harekâtlarının çöl koşulları nedeniyle başarısız olması", "Bulgaristan'ın 1918'de savaştan çekilmesi"],
 ["Kısmi kanıt: Askerî bir harekâttır, ayaklanmayı göstermez.", "İlgisiz kanıt: Doğa koşullarıyla ilgilidir.", "İlgisiz kanıt: Balkanlardaki bir gelişmedir."],
 "1916'daki Arap ayaklanması Osmanlı kuvvetlerini bölmüş ve İngilizlerin bölgede ilerlemesini kolaylaştırmıştır.", "Ayaklanma + demiryolu tahribi → hipotezi destekler.",
 kok_tipi="hipotez", beceri="kanıt değerlendirme"))

O = [
 oy("Grafikte Çanakkale Savaşları'na İtilaf devletleri tarafından gönderilen askerlerin geldikleri yerlere göre sayısı temsilî olarak verilmiştir.",
    [("Grafiğe göre en az asker gönderen iki yeri yazınız.", 5, "Hindistan ve Yeni Zelanda."),
     ("Çanakkale'de bu kadar farklı yerden asker bulunmasının nedenini açıklayınız.", 10, "İngiltere ve Fransa sömürgelerinden ve dominyonlarından asker topladı; savaş dünya ölçeğine yayılmıştı.")],
    g=("bar", "Çanakkale'ye gelen İtilaf askerleri (temsilî)", CAN[0], CAN[1], "bin kişi")),
 oy("Brest-Litovsk Antlaşması'ndan sonra Osmanlı birlikleri Kafkasya'da ilerleyerek Eylül 1918'de Bakü'ye girdi.",
    [("Brest-Litovsk Antlaşması'nı Osmanlı Devleti'nin hangi devletle imzaladığını yazınız.", 5, "Rusya (Sovyet Rusya)."),
     ("Kafkasya'daki bu başarıların savaşın genel sonucunu neden değiştirmediğini açıklayınız.", 10, "Güney cephelerinde Arap toprakları kaybedilmişti; müttefikler çöküyordu; Bulgaristan'ın çekilmesiyle Almanya ile bağlantı kesildi ve Osmanlı ateşkes istemek zorunda kaldı.")]),
 oy("Osmanlı Devleti, Birinci Dünya Savaşı'nda Galiçya, Romanya ve Makedonya'ya asker gönderdi.",
    [("Bu cephelere ne ad verildiğini yazınız.", 5, "Yardım cepheleri."),
     ("Bu cephelere asker göndermenin Osmanlı Devleti'nin kendi cephelerine etkisini açıklayınız.", 10, "Kendi topraklarını savunan cephelerdeki asker sayısı azaldı; Irak ve Suriye-Filistin gibi cepheler zayıfladı.")]),
 oy("Ekim 1914'te Yavuz ve Midilli adını alan gemiler Karadeniz'de Rus limanlarını bombaladı.",
    [("Bu gemilerin Osmanlı donanmasına katılmadan önceki adlarını yazınız.", 5, "Goben ve Breslav."),
     ("Bu olayın Osmanlı Devleti'nin savaşa giriş biçimini nasıl belirlediğini açıklayınız.", 10, "Osmanlı, resmî bir savaş ilanı beklemeden fiilen savaşa girmiş oldu; Rusya, İngiltere ve Fransa Osmanlı'ya savaş açtı ve Osmanlı İttifak tarafında yer aldı.")]),
]
if __name__ == "__main__": set_kaydet("2", 9, S, O, tohum=0)
