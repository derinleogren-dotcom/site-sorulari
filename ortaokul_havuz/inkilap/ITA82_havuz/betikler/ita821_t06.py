from arac import *
import arac
S = []
# 1 H1 antlaşma maddesi · orta
S.append(q("görselli + bağlam", "orta", "H1",
 "Yukarıda 1882'de imzalanan Üçlü İttifak Antlaşması'nın bir maddesi sadeleştirilerek verilmiştir.\n\n<b>Bu madde dikkate alındığında aşağıdakilerden hangisi söylenebilir?</b>",
 ["Bir devletin saldırıya uğraması, müttefiklerinin de savaşa girmesine yol açabilir.", "Antlaşmayı imzalayan devletler birbirine karşı savaşmayı amaçlamıştır.",
  "Antlaşma, Fransa'nın da katılımıyla imzalanmıştır.", "Antlaşmaya göre taraflar, savaşta tarafsız kalmak zorundadır."],
 ["Belgeyle çelişir: Taraflar birbirine yardım edecektir.", "Belgeyle çelişir: Fransa olası saldırgan olarak anılmaktadır.", "Belgeyle çelişir: Madde yardım etmeyi zorunlu kılar."],
 "Savunma ittifakları, iki devlet arasındaki bir savaşın zincirleme olarak genişlemesine yol açmıştır.", "“Diğer iki taraf bütün güçleriyle yardım edecektir.”",
 g=("ust", "V33", ["ÜÇLÜ İTTİFAK ANTLAŞMASI · 1882", "Madde 2 (sadeleştirilmiştir):", "İtalya, kendisi kışkırtmadığı hâlde", "Fransa'nın saldırısına uğrarsa", "diğer iki taraf ona bütün güçleriyle", "yardım edecektir.", "Almanya · Avusturya-Macaristan · İtalya"], [], 40),
 beceri="kaynak yorumlama"))

# 2 Tip3c varsayım uzun şıklı · zor
S.append(q("bağlam + uzun şıklı", "zor", "Tip3c",
 "Temmuz 1914'te Avusturya-Macaristan, Sırbistan'a ağır şartlar içeren bir nota vermeden önce müttefiki Almanya'dan koşulsuz destek sözü almıştı. "
 "Rusya ise Sırbistan'ın yanında olduğunu açıkça belli ediyordu.\n\n<b>Almanya, Avusturya-Macaristan'a destek sözü vermeseydi aşağıdakilerden hangisinin gerçekleşmesi beklenirdi?</b>",
 ["Rusya'nın karşısında yalnız kalacağını düşünen Avusturya-Macaristan, Sırbistan'a karşı daha temkinli davranabilir ve kriz genel bir savaşa dönüşmeyebilirdi.",
  "Sırbistan, Avusturya-Macaristan'ın bütün topraklarını ele geçirerek Balkanlarda tek güç olurdu.",
  "İngiltere ve Fransa, Rusya'yı bırakarak Avusturya-Macaristan'ın yanında savaşa girerdi.",
  "Saraybosna suikastı hiç yaşanmaz, Avrupa'da milliyetçilik akımı tamamen sona ererdi."],
 ["Aşırı genelleme: Metinden böyle bir sonuç çıkmaz.", "Kavram yanılgısı: İngiltere ve Fransa Rusya'nın müttefikidir.", "Kronoloji: Suikast destek sözünden önce yaşanmıştır."],
 "Bloklar içindeki destek sözleri, devletleri riskli kararlar almaya cesaretlendirmiş ve krizi büyütmüştür.", "Destek yok → Avusturya yalnız → temkin → kriz sınırlı kalabilir.",
 beceri="varsayım"))

# 3 Tip3k grafik · zor
S.append(q("grafikli", "zor", "Tip3k",
 "Bir tarihçi, “20. yüzyılın başında Almanya, İngiltere'nin ticari üstünlüğünü tehdit etmeye başlamıştı.” görüşünü savunmaktadır. "
 "Grafikte iki devletin dünya ticaretindeki payları temsilî olarak verilmiştir.\n\n<b>Tarihçinin görüşünü desteklemek için grafikteki verilerden hangisini kullanması en uygun olur?</b>",
 ["1880'de 13 puan olan iki devlet arasındaki farkın 1913'te 2 puana inmesi", "İngiltere'nin payının 1880'de en yüksek değerde olması",
  "Almanya'nın payının 1880'de %10 olması", "İki devletin paylarının toplamının her yıl %30'un üzerinde olması"],
 ["Kapsam: Tek bir yıl, değişimi göstermez.", "Kapsam: Almanya'nın yükselişini tek başına göstermez.", "İlgisiz: Toplam, rekabeti göstermez."],
 "Almanya'nın ticaret payı artarken İngiltere'ninki azalmış, aradaki fark kapanmıştır.", "1880: 23 − 10 = 13; 1913: 15 − 13 = 2.",
 g=("cizgi", "Dünya ticaretindeki pay (%, temsilî)", ["1880", "1890", "1900", "1913"], [("İngiltere", [23, 21, 18, 15], 0), ("Almanya", [10, 11, 12, 13], 1)], "yüzde"),
 beceri="karar"))

# 4 K6 eşleştirme (V13) · kolay
S.append(q("görselli", "kolay", "K6",
 "Yukarıdaki şemanın solunda Birinci Dünya Savaşı öncesindeki bazı gelişmeler, sağında ise bu gelişmelerin örnek olduğu savaş sebepleri verilmiştir.\n\n"
 "<b>Gelişmeler ile sebeplerin doğru eşleştirilmesi aşağıdakilerden hangisidir?</b>",
 ["1-c, 2-a, 3-d, 4-b", "1-a, 2-c, 3-d, 4-b", "1-c, 2-a, 3-b, 4-d", "1-d, 2-a, 3-c, 4-b"],
 ["Karıştırılan kavram: Fas krizleri ile donanma yarışı karıştırılmış.", "Karıştırılan kavram: Milliyetçilik ile bloklaşma karıştırılmış.", "Karıştırılan kavram: Fas krizleri ile Sırp örgütleri karıştırılmış."],
 "Fas krizleri sömürgecilik, donanma yarışı silahlanma, Bosna'daki Sırp örgütleri milliyetçilik, 1907 İngiliz-Rus anlaşması bloklaşma örneğidir.", "1-c, 2-a, 3-d, 4-b.",
 g=("ust", "V13", ["Fas krizleri (1905, 1911)", "İngiliz-Alman donanma yarışı", "Bosna'da Sırp gizli örgütlerinin kurulması", "İngiltere ile Rusya'nın anlaşması (1907)",
                    "Silahlanma", "Bloklaşma", "Sömürgecilik", "Milliyetçilik"], [], 46, arac.eslestir_ek(4)), kok_tipi="eşleştirme", beceri="eşleştirme"))

# 5 K3 olumsuz · orta (Japonya)
S.append(q("bağlam", "orta", "K3",
 "Japonya, 1902'de İngiltere ile bir ittifak antlaşması imzaladı. Ağustos 1914'te Almanya'ya savaş ilan eden Japonya, kısa sürede Almanya'nın Çin'deki ve Pasifik'teki topraklarını ele geçirdi.\n\n"
 "<b>Bu bilgilere göre Japonya ile ilgili aşağıdakilerden hangisi <u>söylenemez</u>?</b>",
 ["Almanya'nın müttefiki olarak savaşa girmiştir.", "Savaşı Uzak Doğu'da toprak kazanmak için bir fırsat olarak görmüştür.",
  "İtilaf devletlerinin yanında yer almıştır.", "Savaşın Avrupa dışına yayılmasında etkili olmuştur."],
 ["Doğru yargı: Alman topraklarını almıştır.", "Doğru yargı: İngiltere ile müttefiktir.", "Doğru yargı: Savaş Uzak Doğu'ya yayılmıştır."],
 "Japonya, İngiltere ile ittifakı sayesinde İtilaf yanında savaşa girip Uzak Doğu'daki Alman topraklarını almıştır.", "Japonya Almanya'ya savaş ilan etmiştir; müttefiki değildir."))

# 6 K2 gazete okuyan sahne · orta
S.append(q("görselli + bağlam", "orta", "K2",
 "Görselde Ağustos 1914'te bir şehirdeki kahvede gazete okuyan iki kişi canlandırılmıştır. Duvardaki panoya gazetenin manşeti asılmıştır.\n\n<b>Manşete göre aşağıdakilerden hangisi söylenebilir?</b>",
 ["Savaşın başında birçok kişi savaşın kısa süreceğini düşünmüştür.", "Savaş başlamadan önce barış antlaşması imzalanmıştır.",
  "Halk, savaşın yıllarca süreceğini önceden bilmektedir.", "Askerler savaşa katılmadan evlerine geri gönderilmiştir."],
 ["Belgeyle çelişir: Manşet savaş ilanını duyurur.", "Belgeyle çelişir: Manşet kısa bir savaş beklentisini yansıtır.", "Belgeyle çelişir: Askerler savaşa gitmektedir."],
 "1914'te devletler ve halklar savaşın birkaç ay içinde biteceğini sanmış; savaş dört yıldan fazla sürmüştür.", "“Askerlerimiz yılbaşından önce evlerine dönecek.”",
 g=("ust", "V22", ["SAVAŞ İLAN EDİLDİ!\nAskerlerimiz yılbaşından önce evlerine dönecek"], [], 52), beceri="görsel yorumlama"))

# 7 K12 ağaç (V15) · zor
S.append(q("görselli", "zor", "K12",
 "Yukarıdaki etkinlikte Y1'den başlanarak aşağıdaki yargılar doğru (D) ya da yanlış (Y) olarak değerlendirilecek ve oklar izlenerek bir çıkışa ulaşılacaktır.\n\n"
 "Y1: Almanya siyasi birliğini 1871'de tamamladı.\nY2: İngiltere, Almanya'nın deniz gücünün artmasını kendi çıkarına uygun bulmuştur.\n"
 "Y3: Avusturya-Macaristan'ın Bosna-Hersek'i topraklarına katması, Sırbistan ile gerginliği artırmıştır.\n\n<b>Bütün değerlendirmeleri doğru yapan öğrenci hangi çıkışa ulaşır?</b>",
 ["1", "3", "4", "5"],
 ["Kavram yanılgısı: Y2 doğru sanılmış (D-D-D).", "Kavram yanılgısı: Y3 yanlış sanılmış (D-Y-Y).", "Kavram yanılgısı: Y1 yanlış, Y2 doğru sanılmış (Y-D-D)."],
 "Almanya 1871'de birliğini kurdu (D). İngiltere Alman donanmasının büyümesinden kaygı duydu (Y). Bosna-Hersek'in ilhakı Sırbistan'ı kızdırdı (D).", "D → Y → D = 3.",
 cevap="B", sabit=True, g=("ust", "V15", ["Y1", "Y2", "Y2", "Y3", "Y3", "Y3", "Y3"], [], 60, arac.agac_ek()), beceri="değerlendirme"))

# 8 K1 öncüllü harita · orta
S.append(q("öncüllü + görselli", "orta", "K1",
 "Rusya, 1904-1905'te Uzak Doğu'da Japonya'ya yenildi. Bu yenilgiden sonra Rusya dış politikasında yüzünü yeniden Balkanlara ve Boğazlara çevirdi. "
 "Haritadaki mavi oklar Rusya'nın, kırmızı ok Avusturya-Macaristan'ın yöneldiği bölgeleri göstermektedir.\n\n"
 "Buna göre,\nI. Rusya, Uzak Doğu'daki amaçlarına ulaşamamıştır.\nII. Rusya ile Avusturya-Macaristan'ın Balkanlardaki rekabeti artmıştır.\n"
 "III. Japonya, Rusya'yı yendikten sonra Üçlü İttifak'a katılmıştır.\n\n<b>yargılarından hangilerine ulaşılabilir?</b>",
 ["Yalnız I", "Yalnız III", "I ve II", "II ve III"],
 ["Eksik adım: Haritadaki karşılaşan oklar II'yi gösterir.", "Metinde yok: Japonya İtilaf yanında savaşmıştır.", "Metinde yok: III'e ulaşılamaz."],
 "Uzak Doğu'da yenilen Rusya'nın Balkanlara yönelmesi, Avusturya-Macaristan ile çatışmayı keskinleştirmiştir.", "Yenilgi → I; oklar Balkanlarda karşılaşıyor → II.",
 cevap="C", sabit=True, g=("ust", "V20", [], ["", "", "", ""]), beceri="harita okuma"))

# 9 K5 çok sütunlu · orta (Bismarck)
S.append(q("bağlam", "orta", "K5",
 "Almanya Başbakanı Bismarck, 1871'den sonra Fransa'nın intikam almak için müttefik bulmasını engellemeye çalıştı ve Rusya ile iyi ilişkiler kurdu. "
 "Bismarck 1890'da görevden ayrıldıktan sonra Almanya, Rusya ile antlaşmasını yenilemedi. Rusya kısa süre sonra Fransa ile ittifak yaptı.\n\n"
 "<b>Bismarck döneminde ve sonrasında Fransa'nın uluslararası durumu aşağıdakilerin hangisinde doğru verilmiştir?</b>",
 ["Bismarck döneminde: Yalnız bırakılmış · Sonrasında: Rusya ile müttefik", "Bismarck döneminde: Rusya ile müttefik · Sonrasında: Yalnız bırakılmış",
  "Bismarck döneminde: Almanya ile müttefik · Sonrasında: Rusya ile müttefik", "Bismarck döneminde: Yalnız bırakılmış · Sonrasında: Almanya ile müttefik"],
 ["Ters ilişki: Durumlar yer değiştirmiş.", "Kavram yanılgısı: Fransa Almanya'nın rakibiydi.", "Metinle çelişir: Fransa Rusya ile ittifak yapmıştır."],
 "Bismarck'tan sonra Almanya'nın Rusya'yı kaybetmesi, Fransa-Rusya ittifakını ve bloklaşmayı hızlandırmıştır.", "Önce yalnız (Bismarck), sonra Rusya ile müttefik.",
 beceri="neden-sonuç"))

# 10 K10 hata (kartlar V12) · kolay
S.append(q("görselli", "kolay", "K10",
 "Yukarıdaki kartlarda Birinci Dünya Savaşı ile ilgili dört bilgi verilmiştir. Kartlardan birindeki bilgi yanlıştır.\n\n<b>Yanlış bilgi hangi kartta yer almaktadır?</b>",
 ["1", "2", "3", "4"],
 ["Kavram yanılgısı: Üçlü İttifak 1882'de kurulmuştur.", "Kavram yanılgısı: Üçlü İtilaf 1907'de tamamlanmıştır.", "Kavram yanılgısı: Suikast 1914'te olmuştur."],
 "ABD savaşın başında tarafsız kalmış, 1917'de İtilaf devletlerinin yanında savaşa girmiştir.", "4. kart yanlıştır.", cevap="D", sabit=True,
 g=("ust", "V12", ["Üçlü İttifak 1882'de kuruldu.", "Üçlü İtilaf 1907'de tamamlandı.", "Saraybosna suikastı 1914'te yaşandı.", "ABD, savaşın başından itibaren İttifak devletlerinin yanında savaştı."], [], 46, arac.kart_ek(4)),
 beceri="hata bulma"))

# 11 K9 D/Y · kolay
S.append(q("bağlam", "kolay", "K9",
 "Bir bilgi kartında şu cümleler yer almaktadır:\n\n• İngiltere, Avrupa'da tek bir devletin aşırı güçlenmesini kendi güvenliği için tehlikeli görürdü.\n"
 "• Rusya, Almanca konuşan toplulukları birleştirmeyi amaçlayan Pan-Germenizm politikasının öncüsüdür.\n• Almanya ve İtalya, siyasi birliklerini 19. yüzyılın ikinci yarısında kurmuştur.\n\n"
 "<b>Cümleler sırasıyla doğru (D) ya da yanlış (Y) olarak değerlendirildiğinde hangisi elde edilir?</b>",
 ["D - Y - D", "D - D - D", "Y - Y - D", "D - Y - Y"],
 ["Karıştırılan kavram: Rusya'nın politikası Pan-Slavizmdir.", "Kavram yanılgısı: İngiltere'nin denge politikası doğrudur.", "Kavram yanılgısı: Birlikler 1870-1871'de kurulmuştur."],
 "İngiltere denge politikası izlemiştir; Pan-Germenizm Almanya'nın, Pan-Slavizm Rusya'nın politikasıdır; İtalya 1870, Almanya 1871'de birliğini kurmuştur.", "D, Y, D.",
 cevap="A", sabit=True))

# 12 K8 boşluk (silah deposu sahnesi) · kolay
S.append(q("görselli", "kolay", "K8",
 "Görselde 1871-1914 yıllarında Avrupa'daki bir tersane canlandırılmıştır. Bu dönemde büyük devletler birbirleriyle savaşmadıkları hâlde sürekli top, mermi ve savaş gemisi üretmişlerdir.\n\n"
 "<b>Görselin üstündeki boş banda bu dönemi anlatmak için aşağıdakilerden hangisi yazılmalıdır?</b>",
 ["Silahlı barış dönemi", "Kapitülasyonlar dönemi", "Meşrutiyet dönemi", "Lale Devri"],
 ["Karıştırılan kavram: Ticari ayrıcalıklarla ilgilidir.", "Karıştırılan kavram: Osmanlı yönetim biçimiyle ilgilidir.", "Karıştırılan kavram: 18. yüzyıl Osmanlı dönemidir."],
 "Savaş olmadığı hâlde silahlanmanın sürdüğü 1871-1914 dönemine silahlı barış denir.", "Savaş yok + silahlanma = silahlı barış.",
 g=("ust", "V27", ["1871-1914 · ……………"], [], 50), beceri="kavram"))

O = [
 oy("1882 Üçlü İttifak Antlaşması'nda, taraflardan biri saldırıya uğrarsa diğerlerinin ona bütün güçleriyle yardım edeceği yazılıdır.",
    [("Bu tür maddelerin bir savaşın yayılmasına etkisini açıklayınız.", 10, "Bir devlet savaşa girince müttefikleri de zincirleme olarak savaşa girer; yerel savaş genel savaşa dönüşür."),
     ("Temmuz 1914'te bu zincirin işlediği bir örnek yazınız.", 10, "Avusturya-Macaristan Sırbistan'a, Rusya Sırbistan'ı korumak için Avusturya'ya, Almanya Avusturya'yı korumak için Rusya'ya ve Fransa'ya karşı savaşa girdi (doğru bir zincir 10 puan).")]),
 oy("Ağustos 1914'te birçok Avrupa gazetesi askerlerin yılbaşından önce evlerine döneceğini yazdı. Ancak savaş Kasım 1918'e kadar sürdü.",
    [("Gazetelerin beklentisi ile gerçekleşen durumu karşılaştırınız.", 5, "Kısa bir savaş beklenmiş, savaş dört yılı aşmıştır."),
     ("Savaşın beklenenden uzun sürmesinin bir nedenini yazınız.", 10, "Bloklar nedeniyle çok sayıda devletin katılması, iki tarafın gücünün dengede olması, siper savaşları, cephelerin çoğalması vb. herhangi biri.")]),
 oy("Ağaçtaki Y2 yargısı: “İngiltere, Almanya'nın deniz gücünün artmasını kendi çıkarına uygun bulmuştur.”",
    [("Bu yargının doğru ya da yanlış olduğunu yazınız.", 5, "Yanlış."),
     ("Yargının doğru hâlini yazarak İngiltere'nin kaygısını açıklayınız.", 10, "İngiltere, Almanya'nın deniz gücünün artmasından kaygı duymuştur; çünkü deniz üstünlüğü ve sömürge yolları tehlikeye giriyordu.")]),
 oy("Bismarck 1890'da görevden ayrıldıktan sonra Almanya, Rusya ile antlaşmasını yenilemedi; Rusya 1894'te Fransa ile ittifak yaptı.",
    [("Bu gelişmenin Fransa'ya kazandırdığı durumu yazınız.", 5, "Fransa yalnızlıktan kurtuldu, müttefik kazandı."),
     ("Bu gelişmenin Almanya'yı savaşta hangi zor durumla karşı karşıya bıraktığını açıklayınız.", 10, "Almanya batıda Fransa, doğuda Rusya arasında kaldı; iki cepheli bir savaş tehlikesi doğdu.")]),
]
if __name__ == "__main__": set_kaydet("1", 6, S, O, tohum=2)
