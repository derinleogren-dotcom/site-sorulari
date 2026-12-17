from arac import *
S = []
TUF = [("Halkın bağışı", 50), ("Ordu depoları", 30), ("Düşmandan alınan", 20)]
EFE = ["“Silahımız az ama yurdumuzu bırakmayız. Düşman nereye giderse orada karşısına çıkarız.” (temsilî)"]

# 1 K2 kongre salonu · kolay
S.append(q("görselli", "kolay", "K2",
 "Görselde 1919 yazında Batı Anadolu'da toplanan bölgesel bir kongre canlandırılmıştır.\n\n<b>Bu tür kongrelerin temel amacı aşağıdakilerden hangisidir?</b>",
 ["Kuvâ-yı Millîye birliklerini düzenlemek ve ihtiyaçlarını karşılamak", "İtilaf devletlerinin mandasını kabul etmek",
  "Osmanlı ordusunu terhis etmek", "Meclis-i Mebusan'ı kapatmak"],
 ["Ters tutum: Kongreler bağımsızlıktan yanadır.", "Ters bilgi: Ordu Mondros ile terhis edilmiştir.", "Karıştırılan kişi: Meclisi padişah kapatmıştır."],
 "Balıkesir, Alaşehir ve Nazilli kongreleri Kuvâ-yı Millîye'yi düzene sokmak, asker ve para toplamak için toplanmıştır.", "Bölgesel kongre → Kuvâ-yı Millîye'yi düzenleme.",
 g=("ust", "V05", [], [], 40), beceri="görsel okuma"))

# 2 K1 öncüllü · orta
S.append(q("öncüllü", "orta", "K1",
 "Batı Anadolu'da toplanan Balıkesir ve Alaşehir kongreleriyle ilgili bazı kararlar şunlardır:\n\n"
 "I. Yunan işgali kabul edilmeyecek ve işgale karşı mücadele edilecektir.\nII. Kuvâ-yı Millîye için asker, para ve malzeme toplanacaktır.\n"
 "III. Bölgenin bir İtilaf devletinin mandasına bırakılması istenecektir.\n\n<b>Bu kararlardan hangileri kongrelerin amacına uygundur?</b>",
 ["I ve II", "Yalnız I", "II ve III", "I, II ve III"],
 ["Eksik değerlendirme: II de kongrelerin amacıdır.", "Ters tutum: Manda isteği kongrelerin amacına aykırıdır.", "Ters tutum: III yanlıştır."],
 "Bölgesel kongreler işgali reddetmiş ve Kuvâ-yı Millîye'nin ihtiyaçlarını karşılamaya çalışmıştır.", "I ve II.", cevap="A", beceri="çıkarım"))

# 3 K3 kongre haritası · orta
S.append(q("görselli", "orta", "K3",
 "Haritada Batı Anadolu'da kongrelerin toplandığı bazı şehirler numaralarla, İzmir turuncu nokta ile gösterilmiştir (1 Balıkesir, 2 Alaşehir, 3 Nazilli).\n\n"
 "<b>Bu kongrelerle ilgili aşağıdakilerden hangisi söylenemez?</b>",
 ["Mustafa Kemal'in başkanlığında toplanmışlardır.", "İzmir'in işgalinden sonra toplanmışlardır.",
  "Yunan işgaline karşı alınacak önlemleri görüşmüşlerdir.", "Bölgesel nitelikte kongrelerdir."],
 ["Doğru bilgi: Kongreler İzmir'in işgalinden sonradır.", "Doğru bilgi: Yunan işgaline karşı önlemler görüşülmüştür.", "Doğru bilgi: Kongreler bölgeseldir."],
 "Batı Anadolu kongreleri bölgenin ileri gelenlerince toplanmış bölgesel kongrelerdir; Mustafa Kemal bu kongrelere başkanlık etmemiştir.", "Başkan Mustafa Kemal değil.",
 g=("ust", "V21", [], ["1", "2", "3"], 44), kok_tipi="olumsuz", beceri="harita okuma"))

# 4 K4 pasta · orta
S.append(q("grafikli", "orta", "K4",
 "Grafikte 400 tüfeği bulunan bir Kuvâ-yı Millîye birliğinin tüfeklerini nereden sağladığı temsilî olarak verilmiştir.\n\n"
 "<b>Grafiğe göre saklanan ordu depolarından gelen tüfek sayısı, düşmandan alınanlardan kaç fazladır?</b>",
 ["20", "40", "80", "120"],
 ["Hesap hatası: Fark yarıya bölünmüş.", "Hesap hatası: Düşmandan ele geçirilen sayı alınmış.", "Hesap hatası: Depolardan gelen sayı alınmış."],
 "Kuvâ-yı Millîye silah ihtiyacını halkın bağışları, saklanan ordu depoları ve düşmandan ele geçirilen silahlarla karşılamıştır.", "400 × %30 = 120; 400 × %20 = 80; 120 − 80 = 40.", cevap="B",
 g=("pasta", "Tüfeklerin kaynağı (temsilî)", TUF), beceri="hesaplama"))

# 5 K5 tablo · orta
S.append(q("görselli", "orta", "K5",
 "Tabloda Kuvâ-yı Millîye'nin olumlu ve olumsuz yönleri iki sütunda gösterilmiştir. Bir bilgi yanlış sütuna yazılmıştır.\n\n<b>Yanlış sütuna yazılan bilgi aşağıdakilerden hangisidir?</b>",
 ["Merkezî bir komutaya bağlı olması", "Düşmanın ilerleyişini yavaşlatması", "Disiplin eksikliği", "Bölgesel kalması"],
 ["Doğru yerde: Düşmanı yavaşlatması olumludur.", "Doğru yerde: Disiplin eksikliği olumsuzdur.", "Doğru yerde: Bölgesel kalması olumsuzdur."],
 "Kuvâ-yı Millîye merkezî bir komutaya bağlı değildi; bu durum onun olumsuz yönlerindendir.", "Merkezî komuta yoktu → yanlış bilgi, yanlış sütun.",
 g=("gk", "tablo_svg", ["Olumlu yönleri", "Olumsuz yönleri"],
    [["Düşmanın ilerleyişini yavaşlatması", "Disiplin eksikliği"], ["Halkın millî bilincini güçlendirmesi", "Bölgesel kalması"],
     ["Merkezî bir komutaya bağlı olması", "Bazı liderlerin başına buyruk davranması"]], [194, 194]),
 kok_tipi="hata", beceri="tablo okuma"))

# 6 K6 eşleştirme 3+4 · kolay
S.append(q("görselli", "kolay", "K6",
 "Şemanın sol sütununda Kuvâ-yı Millîye döneminde öne çıkan bazı kişiler, sağ sütununda yerler verilmiştir. Sağ sütundaki yerlerden biri fazladır.\n\n<b>Doğru eşleştirme aşağıdakilerden hangisidir?</b>",
 ["1-b, 2-c, 3-a", "1-c, 2-b, 3-a", "1-b, 2-a, 3-c", "1-d, 2-c, 3-a"],
 ["Karıştırılan yer: Ali Bey ile Demirci Mehmet Efe yer değiştirmiş.", "Karıştırılan yer: Demirci Mehmet Efe ile Şahin Bey yer değiştirmiş.", "Karıştırılan yer: Doğu'da düzenli ordu savaşmıştır."],
 "Yüzbaşı Ali Bey Ayvalık'ta, Demirci Mehmet Efe Aydın-Nazilli yöresinde, Şahin Bey Antep'te mücadele etmiştir.", "1-b, 2-c, 3-a.",
 g=("ust", "V34", ["Yüzbaşı Ali Bey", "Demirci Mehmet Efe", "Şahin Bey", "Antep", "Ayvalık", "Aydın-Nazilli yöresi", "Kars"], [], 40, eslestir_ek(3, 4)),
 kok_tipi="eşleştirme", beceri="sınıflama"))

# 7 K8 merdiven · kolay
S.append(q("görselli", "kolay", "K8",
 "Basamak şemasında Mondros'tan düzenli orduya uzanan süreç alttan üste doğru verilmiş, bir basamak boş bırakılmıştır.\n\n<b>Boş basamağa aşağıdakilerden hangisi yazılmalıdır?</b>",
 ["Halk Kuvâ-yı Millîye birliklerini kurdu.", "Mondros Ateşkes Antlaşması imzalandı.", "Osmanlı ordusu güçlendirildi.", "İtilaf devletleri Anadolu'dan çekildi."],
 ["Kronoloji: Mondros ilk basamaktır.", "Ters bilgi: Ordu terhis edilmiştir.", "Dayanaksız: İtilaf devletleri bu dönemde çekilmemiştir."],
 "Ordu terhis edilip işgaller başlayınca halk Kuvâ-yı Millîye'yi kurmuş; TBMM açıldıktan sonra düzenli orduya geçilmiştir.", "İşgaller ile TBMM arası → Kuvâ-yı Millîye.",
 g=("ust", "V30", ["Ordu terhis edildi.", "İşgaller başladı.", "?", "TBMM açıldı.", "Düzenli ordu kuruldu."], [], 34), beceri="kronoloji"))

# 8 K9 D/Y Yunan ilerleyişi · orta
S.append(q("görselli", "orta", "K9",
 "Haritada İzmir'den iç bölgelere uzanan kesik oklar ve bazı yerler gösterilmiştir (1 İzmir, 2 Manisa, 3 Ayvalık, 4 Aydın, 5 Ödemiş).\n\n"
 "I. Oklar, Yunanların İzmir'den sonra ilerleyişini gösterebilir.\nII. 3 numaralı yerde Yüzbaşı Ali Bey düşmana karşı direniş başlatmıştır.\n"
 "III. 4 numaralı yer çevresinde efeler Yunanlara karşı mücadele etmiştir.\nIV. 5 numaralı yerde İtalyanlara karşı savaşılmıştır.\n\n"
 "<b>Yargıların doğru (D) ya da yanlış (Y) olarak işaretlenmesi aşağıdakilerden hangisidir?</b>",
 ["D - D - D - Y", "D - D - Y - Y", "D - Y - D - Y", "D - D - D - D"],
 ["Bilgi eksikliği: Aydın çevresinde efeler savaşmıştır.", "Bilgi eksikliği: Ayvalık'ta Ali Bey direnmiştir.", "Karıştırılan düşman: Ödemiş'te Yunanlara karşı savaşılmıştır."],
 "Yunanlar İzmir'den iç bölgelere ilerlemiş; Ayvalık'ta Ali Bey, Aydın çevresinde efeler direnmiş; Ödemiş'te de Yunanlara karşı savaşılmıştır.", "D, D, D, Y.", cevap="A",
 g=("ust", "V20", [], ["1", "2", "3", "4", "5"], 44), beceri="harita okuma"))

# 9 K10 kartlar · kolay
S.append(q("görselli", "kolay", "K10",
 "Numaralı kartlara Kuvâ-yı Millîye döneminde öne çıkan kişilerle ilgili bilgiler yazılmıştır.\n\n<b>Hangi numaralı karttaki bilgi yanlıştır?</b>",
 ["1", "2", "4", "5"],
 ["Doğru kart: Çerkez Ethem Kuvâ-yı Millîye komutanlarındandır.", "Doğru kart: Demirci Mehmet Efe bu yörede savaşmıştır.", "Doğru kart: Ali Bey Ayvalık'ta direnmiştir."],
 "Sütçü İmam ilk kurşunu Antep'te değil Maraş'ta atmıştır.", "4. kart yanlış.", cevap="C",
 g=("ust", "V11", ["Çerkez Ethem bir Kuvâ-yı Millîye komutanıdır.", "Demirci Mehmet Efe Aydın-Nazilli yöresinde savaştı.", "Kara Fatma Kuvâ-yı Millîye'de savaşan bir kadındır.",
                   "Sütçü İmam ilk kurşunu Antep'te attı.", "Yüzbaşı Ali Bey Ayvalık'ta direniş başlattı."], [], 32, kart_ek(5)),
 beceri="hata bulma"))

# 10 K12 ağaç · zor
S.append(q("görselli", "zor", "K12",
 "Yukarıdaki etkinlikte Y1'den başlanarak her yargı doğru (D) ya da yanlış (Y) olarak değerlendirilip ilerlenecektir.\n\n<b>Bütün değerlendirmeleri doğru yapan öğrenci hangi çıkışa ulaşır?</b>",
 ["3", "4", "5", "7"],
 ["Kavram yanılgısı: Kongreler Kuvâ-yı Millîye'yi düzenlemek için toplanmıştır.", "Kavram yanılgısı: Batı'da Yunanlara karşı savaşılmış, İstanbul hükûmeti Kuvâ-yı Millîye'yi desteklememiştir.", "Kavram yanılgısı: Batı'da Yunanlara karşı savaşılmıştır."],
 "Batı'da Kuvâ-yı Millîye Yunanlara karşı savaşmıştır (D). İstanbul hükûmeti Kuvâ-yı Millîye'yi desteklememiştir (Y). Bölgesel kongreler Kuvâ-yı Millîye'yi düzenlemek için toplanmıştır (D).", "D → Y → D = 3.", cevap="A",
 g=("gk", "agac", ["Batı'daki Kuvâ-yı Millîye Yunanlara karşı savaştı.", "İstanbul hükûmeti Kuvâ-yı Millîye'yi destekledi.",
                   "Bölgesel kongreler Kuvâ-yı Millîye'yi düzenlemek için toplandı."]), beceri="değerlendirme"))

# 11 K13 görüş · orta
S.append(q("görselli", "orta", "K13",
 "Görselde soldan sağa Can, Zeynep ve Ali, Kuvâ-yı Millîye hakkında konuşmaktadır.\n\n<b>Hangi öğrencilerin söyledikleri doğrudur?</b>",
 ["Can ve Ali", "Yalnız Can", "Zeynep ve Ali", "Can, Zeynep ve Ali"],
 ["Eksik değerlendirme: Ali'nin sözü de doğrudur.", "Ters bilgi: Zeynep'in sözü yanlıştır.", "Ters bilgi: İstanbul hükûmeti Kuvâ-yı Millîye'ye karşı çıkmıştır."],
 "Kuvâ-yı Millîye kongrelerle düzenlenmeye çalışılmış, halktan yardım toplamıştır; İstanbul hükûmeti ise ona karşı çıkmıştır.", "Can D, Zeynep Y, Ali D.",
 g=("ust", "V10", ["Kuvâ-yı Millîye kongrelerle düzenlenmeye çalışıldı.", "İstanbul hükûmeti Kuvâ-yı Millîye'yi destekledi.", "Birlikler ihtiyaçlarını halkın yardımıyla karşıladı."], [], 36),
 kok_tipi="görüş", beceri="değerlendirme"))

# 12 Tip3c varsayım · zor
S.append(q("bağlam + uzun şıklı", "zor", "Tip3c",
 "Kuvâ-yı Millîye düşmanı yavaşlatmış, ancak düzenli ve kalabalık Yunan ordusunu kesin olarak yenebilecek güçte değildi. TBMM açıldıktan sonra düzenli orduya geçilmesine karar verildi.\n\n"
 "<b>Düzenli orduya geçilmeseydi aşağıdakilerden hangisinin gerçekleşmesi beklenirdi?</b>",
 ["Büyük düşman ordularına karşı kesin bir zafer kazanmak çok güçleşirdi.", "Kuvâ-yı Millîye birlikleri kendiliğinden düzenli orduya dönüşürdü.",
  "İtilaf devletleri Mondros'u yürürlükten kaldırırdı.", "İzmir'in işgali hiç gerçekleşmezdi."],
 ["Dayanaksız: Dönüşüm bir karar ve düzenleme gerektirir.", "Dayanaksız: Bu, ordu yapısına bağlı değildir.", "Kronoloji: İzmir zaten işgal edilmişti."],
 "Kuvâ-yı Millîye bölgesel ve düzensiz olduğu için büyük bir orduya karşı kesin zafer kazanmak düzenli ordu ile mümkün olmuştur.", "Düzenli ordu yok → kesin zafer zor.", kok_tipi="varsayım", beceri="varsayım"))

# 13 H1 dağ gönüllüler · zor
S.append(q("uzun şıklı + görselli", "zor", "H1",
 "Görselde 1919'da Batı Anadolu'da dağ eteğinde toplanan gönüllüler ve onlara önderlik eden bir efenin sözü temsilî olarak verilmiştir.\n\n<b>Bu söze göre aşağıdakilerden hangisine ulaşılabilir?</b>",
 ["Gönüllüler, imkânları kısıtlı olsa da hareketli bir mücadeleyle düşmanı her yerde yıpratmaya kararlıdır.",
  "Gönüllüler, yeterli silahları olduğu için düşmanla açık savaşa girmeyi planlamaktadır.",
  "Efe, düşmanla anlaşma yoluna gidilmesini önermektedir.",
  "Efe, mücadelenin İstanbul hükûmetinin emriyle yürütüleceğini belirtmektedir."],
 ["Ters bilgi: Silahlarının az olduğu belirtilmiştir.", "Ters tutum: Söz direnme kararlılığını gösterir.", "Dayanaksız: Sözde hükûmet emrinden söz edilmez."],
 "Kuvâ-yı Millîye birlikleri az silahla, baskın ve vur-kaç yöntemleriyle düşmanı yıpratmıştır.", "Silah az + her yerde karşısına çıkmak → kararlı, hareketli direniş.",
 g=("ust", "V22", EFE, [], 38), beceri="kaynak yorumlama"))

O = [
 oy("Haritada Batı Anadolu'da kongrelerin toplandığı bazı şehirler gösterilmiştir (1 Balıkesir, 2 Alaşehir, 3 Nazilli).",
    [("Bu kongrelerin hangi işgale karşı toplandığını yazınız.", 5, "Yunanların İzmir'i ve Batı Anadolu'yu işgaline karşı."),
     ("Bölgesel kongrelerin Kuvâ-yı Millîye'ye katkısını açıklayınız.", 10, "Birlikler için asker, para ve malzeme toplandı; dağınık birlikler düzene sokulmaya çalışıldı; halkın direniş iradesi ortaya kondu.")],
    g=("ust", "V21", [], ["1", "2", "3"], 44)),
 oy("Grafikte 400 tüfeği bulunan bir Kuvâ-yı Millîye birliğinin tüfeklerini nereden sağladığı temsilî olarak verilmiştir.",
    [("Grafiğe göre halkın bağışladığı tüfek sayısını hesaplayınız.", 5, "400 × %50 = 200."),
     ("Saklanan ordu depolarının Kuvâ-yı Millîye için önemini açıklayınız.", 10, "Mondros'a rağmen teslim edilmeyen silah ve cephane direnişin en önemli kaynaklarından biri oldu; Mustafa Kemal gibi komutanların silahları koruma çabası sonuç verdi.")],
    g=("pasta", "Tüfeklerin kaynağı (temsilî)", TUF)),
 oy("Görselde 1919'da Batı Anadolu'da dağ eteğinde toplanan gönüllüler ve bir efenin sözü temsilî olarak verilmiştir.",
    [("Batı Anadolu'da Kuvâ-yı Millîye'ye önderlik eden bir efe adı yazınız.", 5, "Demirci Mehmet Efe, Yörük Ali Efe gibi (biri)."),
     ("Kuvâ-yı Millîye'nin baskın ve vur-kaç yöntemini neden kullandığını açıklayınız.", 10, "Sayıca az ve silahça zayıf oldukları için açık savaştan kaçınıp araziyi kullanarak düşmanı yıprattılar.")],
    g=("ust", "V22", EFE, [], 38)),
 oy("TBMM açıldıktan sonra Kuvâ-yı Millîye birlikleri yavaş yavaş düzenli ordunun içine alındı.",
    [("Düzenli orduya geçilmesinin bir nedenini yazınız.", 5, "Kuvâ-yı Millîye'nin disiplinsiz ve bölgesel olması, büyük düşman ordusuna karşı yetersiz kalması (biri)."),
     ("Kuvâ-yı Millîye'nin düzenli orduya geçişte nasıl bir rol oynadığını açıklayınız.", 10, "Düzenli ordu kurulana kadar zaman kazandırdı; savaş deneyimli insan gücü ve millî ruh sağladı; birlikleri düzenli ordunun çekirdeğini oluşturdu.")]),
]
if __name__ == "__main__": set_kaydet("4", 3, S, O, tohum=2)
