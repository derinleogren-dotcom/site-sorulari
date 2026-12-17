from arac import *
S = []
YIL = (["1914", "1915", "1916", "1917"], [2, 2, 4, 1])
# 1 K2 harita · orta
S.append(q("görselli", "orta", "K2",
 "Haritada Osmanlı Devleti'nin savaştığı cephelerdeki bazı yerler numaralarla gösterilmiştir (1 Galiçya, 2 Bükreş, 3 Selanik, 4 Çanakkale, 5 Sarıkamış, 6 Kut, 7 Kudüs, 8 Süveyş, 9 Medine).\n\n"
 "<b>Numaralı yerlerden hangileri, hem İngiltere'ye karşı savaşılan hem de Mustafa Kemal'in görev yaptığı cephelerdedir?</b>",
 ["4 ve 5", "4 ve 7", "5 ve 7", "6 ve 8"],
 ["Karıştırılan cephe: Sarıkamış'ta Rusya'ya karşı savaşılmıştır.", "Karıştırılan cephe: Sarıkamış'ta Rusya'ya karşı savaşılmıştır.", "Karıştırılan cephe: Irak ve Kanal'da Mustafa Kemal görev yapmamıştır."],
 "Mustafa Kemal Çanakkale ve Suriye-Filistin'de İngilizlere, Kafkas'ta Ruslara karşı savaşmıştır.", "Çanakkale (4) ve Kudüs/Suriye-Filistin (7).", cevap="B",
 g=("ust", "V19", [], [str(i) for i in range(1, 10)], 44), beceri="harita okuma"))

# 2 K1 öncüllü · orta
S.append(q("öncüllü", "orta", "K1",
 "Ekim 1918'e gelindiğinde Osmanlı Devleti'nin durumu şöyleydi: Bağdat, Kudüs ve Şam İngilizlerin eline geçmişti. Kafkasya'da ise Rusya'nın çekilmesinin ardından Kars, Ardahan ve Batum geri alınmış, Osmanlı birlikleri Bakü'ye girmişti. İstanbul ve Boğazlar Osmanlı'nın elindeydi.\n\n"
 "Bu bilgilere göre,\nI. Osmanlı Devleti Arap topraklarının önemli bir bölümünü savaş sırasında kaybetmiştir.\nII. Osmanlı Devleti Kafkasya'da savaşın sonunda toprak kazanmıştır.\n"
 "III. Osmanlı Devleti Çanakkale'de yenilerek İstanbul'u kaybetmiştir.\n\n<b>yargılarından hangilerine ulaşılabilir?</b>",
 ["Yalnız I", "I ve II", "I ve III", "II ve III"],
 ["Eksik çıkarım: Kafkasya'daki kazanım da metinde vardır.", "Ters bilgi: İstanbul ve Boğazlar Osmanlı'nın elindedir.", "Ters bilgi: III metinle çelişir."],
 "Savaşın sonunda Osmanlı güneyde büyük kayıplar vermiş, Kafkasya'da ise Rusya'nın çekilmesiyle ilerlemiştir.", "I ve II doğru, III yanlış.", cevap="B", beceri="çıkarım"))

# 3 K3 olumsuz grafik · orta
S.append(q("grafikli", "orta", "K3",
 "Grafikte Osmanlı Devleti'nin cephelerinin açıldığı yıllara göre sayısı verilmiştir. (1914: Kafkas, Irak; 1915: Kanal, Çanakkale; 1916: Hicaz-Yemen, Galiçya, Romanya, Makedonya; 1917: Suriye-Filistin)\n\n"
 "<b>Grafiğe göre aşağıdakilerden hangisi söylenemez?</b>",
 ["Osmanlı Devleti'nin yardım cepheleri savaşın ilk yılında açılmıştır.", "En çok cephe 1916 yılında açılmıştır.",
  "1917'de yalnızca bir cephe açılmıştır.", "Savaşın ilk iki yılında dört cephe açılmıştır."],
 ["Veri okuma: 1916'da 4 cephe açılmıştır.", "Veri okuma: 1917'de 1 cephe vardır.", "Hesap: 2 + 2 = 4."],
 "Galiçya, Romanya ve Makedonya yardım cepheleri 1916'da açılmıştır.", "Yardım cepheleri 1916'da.",
 g=("bar", "Açıldığı yıllara göre cephe sayısı", YIL[0], YIL[1], "Cephe sayısı", dict(ymax=5)), kok_tipi="olumsuz", beceri="grafik yorumlama"))

# 4 K6 eşleştirme 4+4 · kolay
S.append(q("görselli", "kolay", "K6",
 "Şemanın sol sütununda bazı gelişmeler, sağ sütununda bu gelişmelerin yaşandığı cepheler karışık olarak verilmiştir.\n\n<b>Doğru eşleştirme aşağıdakilerden hangisidir?</b>",
 ["1-b, 2-d, 3-c, 4-a", "1-b, 2-a, 3-c, 4-d", "1-c, 2-d, 3-b, 4-a", "1-d, 2-b, 3-c, 4-a"],
 ["Karıştırılan cephe: Kudüs Suriye-Filistin'de, Bağdat Irak'tadır.", "Karıştırılan cephe: Bakü Kafkas'ta, ayaklanma Hicaz'dadır.", "Karıştırılan cephe: Bakü Kafkas'ta, Kudüs Suriye-Filistin'dedir."],
 "Bakü Kafkas, Kudüs Suriye-Filistin, Şerif Hüseyin ayaklanması Hicaz-Yemen, Bağdat Irak Cephesi ile ilgilidir.", "1-b, 2-d, 3-c, 4-a.",
 g=("ust", "V34", ["Bakü'ye girilmesi", "Kudüs'ün kaybedilmesi", "Şerif Hüseyin'in ayaklanması", "Bağdat'ın kaybedilmesi",
                   "Irak Cephesi", "Kafkas Cephesi", "Hicaz-Yemen Cephesi", "Suriye-Filistin Cephesi"], [], 42, eslestir_ek(4)),
 kok_tipi="eşleştirme", beceri="sınıflama"))

# 5 K7 sıralama · orta
S.append(q("bağlam", "orta", "K7",
 "Birinci Dünya Savaşı sırasında yaşanan bazı gelişmeler şunlardır:\n\nI. Osmanlı Devleti'nin savaşa girmesi\nII. Bulgaristan'ın İttifak devletlerine katılması\nIII. Rusya'nın Brest-Litovsk Antlaşması ile savaştan çekilmesi\nIV. ABD'nin savaşa girmesi\n\n"
 "<b>Bu gelişmelerin eskiden yeniye doğru sıralanışı aşağıdakilerden hangisidir?</b>",
 ["I - II - IV - III", "I - IV - II - III", "II - I - IV - III", "I - II - III - IV"],
 ["Kronoloji: Bulgaristan (1915) ABD'den (1917) öncedir.", "Kronoloji: Osmanlı (1914) Bulgaristan'dan (1915) öncedir.", "Kronoloji: ABD (Nisan 1917) Brest-Litovsk'tan (Mart 1918) öncedir."],
 "Kasım 1914 Osmanlı, Ekim 1915 Bulgaristan, Nisan 1917 ABD, Mart 1918 Brest-Litovsk.", "I → II → IV → III.", kok_tipi="sıralama", beceri="kronoloji"))

# 6 K9 D/Y tabya · kolay
S.append(q("görselli", "kolay", "K9",
 "Görselde 18 Mart 1915'te Çanakkale Boğazı'ndaki bir kıyı tabyası ve boğaza giren İtilaf zırhlıları canlandırılmıştır.\n\n"
 "I. 18 Mart'ta İtilaf donanması ağır kayıplar vermiştir.\nII. 18 Mart'tan sonra İtilaf devletleri Gelibolu Yarımadası'na asker çıkarmıştır.\nIII. Kıyı topları boğazın savunmasında kullanılmıştır.\nIV. 18 Mart'ta İstanbul İtilaf donanmasınca işgal edilmiştir.\n\n"
 "<b>Yargıların doğru (D) ya da yanlış (Y) olarak işaretlenmesi aşağıdakilerden hangisidir?</b>",
 ["D - D - D - Y", "D - Y - D - Y", "D - D - Y - D", "Y - D - D - Y"],
 ["Kavram yanılgısı: Kara savaşları 25 Nisan'da başlamıştır.", "Kavram yanılgısı: Boğaz geçilemediği için İstanbul işgal edilmemiştir.", "Kavram yanılgısı: Birçok zırhlı batmış ya da hasar görmüştür."],
 "18 Mart'ta İtilaf donanması mayın ve kıyı topları nedeniyle boğazı geçememiş, ardından kara harekâtına başlamıştır.", "D, D, D, Y.", cevap="A",
 g=("ust", "V26", ["18 Mart 1915"], [], 56), beceri="bilgi değerlendirme"))

# 7 K10 hata merdiven · orta
S.append(q("görselli", "orta", "K10",
 "Basamaklarda Irak Cephesi'ndeki gelişmeler eskiden yeniye doğru, aşağıdan yukarıya sıralanmak istenmiş; ancak iki basamaktaki olaylar yanlışlıkla yer değiştirmiştir.\n\n"
 "<b>Sıralamanın doğru olması için hangi basamaklardaki olaylar yer değiştirmelidir?</b>",
 ["1 ve 2", "1 ve 4", "2 ve 3", "3 ve 4"],
 ["Kronoloji: Basra çıkarması (1914) ilk olaydır.", "Kronoloji: Basra en başta, Musul en sonda olmalıdır.", "Kronoloji: Musul'un işgali savaştan sonradır."],
 "1914 Basra, 1916 Kutülamare, 1917 Bağdat'ın kaybı, 1918 (Mondros sonrası) Musul'un işgali.", "Kut (1916) Bağdat'tan (1917) önce gelmeli.", cevap="C",
 g=("ust", "V30", ["1. İngilizlerin Basra'ya asker çıkarması", "2. Bağdat'ın İngilizlerce alınması", "3. Kutülamare zaferi", "4. İngilizlerin Musul'u işgal etmesi"], [], 34),
 beceri="hata bulma"))

# 8 K12 ağaç · zor
S.append(q("görselli", "zor", "K12",
 "Yukarıdaki etkinlikte Y1'den başlanarak her yargı doğru (D) ya da yanlış (Y) olarak değerlendirilip ilerlenecektir.\n\n<b>Bütün değerlendirmeleri doğru yapan öğrenci hangi çıkışa ulaşır?</b>",
 ["1", "3", "4", "7"],
 ["Kavram yanılgısı: Y2 doğru sanılmış.", "Kavram yanılgısı: Y3 yanlış sanılmış.", "Kavram yanılgısı: Y1 yanlış sanılmış."],
 "Hicaz demiryolu Şam'ı Medine'ye bağlar (D). Kudüs'ü değil Medine'yi Fahrettin Paşa savunmuştur (Y). Hicaz'daki ayaklanma İngilizlerin desteğiyle çıkmıştır (D).",
 "D → Y → D = 3. çıkış.", cevap="B",
 g=("gk", "agac", ["Hicaz demiryolu Şam ile Medine'yi birbirine bağlıyordu.", "Fahrettin Paşa, savaşın sonuna kadar Kudüs'ü savundu.",
                   "Hicaz'daki Arap ayaklanması İngilizlerin desteğiyle çıktı."]), beceri="değerlendirme"))

# 9 K13 görüş kartlar · kolay
S.append(q("görselli", "kolay", "K13",
 "Yukarıda üç öğrencinin Çanakkale Savaşları'nın etkileri hakkındaki görüşleri verilmiştir.\n\n<b>Hangi öğrencilerin görüşü doğrudur?</b>",
 ["Ece ve Yusuf", "Yalnız Ece", "Ece ve Elif", "Yusuf ve Elif"],
 ["Eksik değerlendirme: Yusuf'un görüşü de doğrudur.", "Ters bilgi: İtalya 1915'te İtilaf'ın yanında savaşa girmiştir.", "Ters bilgi: Elif'in görüşü yanlıştır."],
 "Çanakkale, Rusya'nın çöküşünü hızlandırmış ve Avustralya ile Yeni Zelanda'da millî bilinci etkilemiştir; İtalya ise İtilaf'ın yanında savaşmıştır.", "Ece D, Yusuf D, Elif Y.",
 g=("gk", "kartlar", [("Ece", "Boğazın geçilememesi Rusya'nın çöküşünü ve ihtilali hızlandırdı.", 0),
                      ("Yusuf", "Çanakkale, Avustralya ve Yeni Zelanda'da millî bilincin gelişmesinde etkili oldu.", 1),
                      ("Elif", "Çanakkale'deki başarı, İtalya'nın İttifak devletlerinin yanında savaşa girmesini sağladı.", 2)]),
 kok_tipi="görüş", beceri="değerlendirme"))

# 10 Tip3d düzeltme · kolay
S.append(q("bağlam", "kolay", "Tip3d",
 "Nehir'in sunumundaki bir slaytta şu cümle yer almaktadır: “Fahrettin Paşa, Kanal Cephesi'nde Medine'yi Mondros'tan sonra da bir süre savundu.”\n\n"
 "<b>Bu cümledeki yanlışı düzeltmek için aşağıdakilerden hangisi yapılmalıdır?</b>",
 ["“Kanal Cephesi” yerine “Hicaz-Yemen Cephesi” yazılmalıdır.", "“Medine” yerine “Bağdat” yazılmalıdır.",
  "“Mondros'tan sonra” yerine “savaşın ilk yılında” yazılmalıdır.", "“Fahrettin Paşa” yerine “Mustafa Kemal” yazılmalıdır."],
 ["Yanlış düzeltme: Fahrettin Paşa Medine'yi savunmuştur.", "Yanlış düzeltme: Medine savunması Mondros sonrasına uzanmıştır.", "Yanlış düzeltme: Medine'yi Fahrettin Paşa savunmuştur."],
 "Medine, Hicaz-Yemen Cephesi'ndedir; şehir Ocak 1919'a kadar savunulmuştur.", "Yanlış olan cephe adı.", kok_tipi="düzeltme", beceri="hata düzeltme"))

# 11 H1 belge · zor
S.append(q("uzun şıklı + görselli", "zor", "H1",
 "Görselde Mustafa Kemal'e ait olduğu bilinen ve 1934'te Çanakkale'de hayatını kaybeden yabancı askerlerin anneleri için yazılan sözlerden bir bölüm verilmiştir.\n\n"
 "<b>Bu sözlerden aşağıdakilerden hangisine ulaşılabilir?</b>",
 ["Mustafa Kemal, savaşta karşı tarafta yer alan askerlere de saygı göstermiş ve barışçı bir anlayış ortaya koymuştur.",
  "Mustafa Kemal, Çanakkale'ye asker gönderen devletlerden savaş tazminatı istemiştir.",
  "Sözler, Çanakkale Savaşları sırasında düşman askerlerine teslim olmaları için yapılan bir çağrıdır.",
  "Mustafa Kemal, Çanakkale'de hayatını kaybeden yabancı askerlerin mezarlarının ülkelerine taşınmasını istemiştir."],
 ["Dayanaksız: Metinde tazminattan söz edilmez.", "Zaman hatası: Sözler 1934'te, savaştan yıllar sonra söylenmiştir.", "Ters bilgi: Metinde askerlerin bu toprakta huzur içinde yattığı söylenir."],
 "Mustafa Kemal, “Yurtta sulh, cihanda sulh” anlayışıyla eski düşmanlara da saygı göstermiştir.", "Saygı + barış.",
 g=("ust", "V35", ["“Bu memleketin topraklarında kanlarını döken kahramanlar! Burada dost bir vatanın toprağındasınız. Huzur ve sükûn içinde uyuyunuz. Sizler Mehmetçiklerle yan yana, koyun koyunasınız.”"], [], 46),
 beceri="kaynak yorumlama"))

# 12 K11 hipotez-kanıt kağnı · zor
S.append(q("görselli", "zor", "K11",
 "Bir öğrenci şu hipotezi savunmaktadır: “Çanakkale'deki başarıda cephe gerisindeki halkın desteği de etkili olmuştur.” Görselde top mermisi taşıyan bir kağnı ve yanında duran bir kadın canlandırılmıştır.\n\n"
 "<b>Aşağıdakilerden hangisi bu hipotezi destekleyen bir kanıttır?</b>",
 ["Kastamonu ve çevresinden kadınların ve yaşlıların kağnılarla cepheye cephane taşıması", "İtilaf donanmasında çok sayıda zırhlının bulunması",
  "Avustralya ve Yeni Zelanda askerlerinin Gelibolu'ya çıkarılması", "Rusya'nın Boğazlar kapalı olduğu için yardım alamaması"],
 ["İlgisiz kanıt: Karşı tarafın gücünü gösterir.", "İlgisiz kanıt: Karşı tarafın askerleriyle ilgilidir.", "İlgisiz kanıt: Sonuçla ilgilidir, halk desteğini göstermez."],
 "Anadolu halkı cepheye asker, cephane, yiyecek ve giyecek göndererek savaşa destek olmuştur.", "Kağnıyla cephane taşıma → halk desteği.",
 g=("ust", "V29", []), kok_tipi="hipotez", beceri="kanıt değerlendirme"))

O = [
 oy("Grafikte Osmanlı Devleti'nin cephelerinin açıldığı yıllara göre sayısı verilmiştir (1914: 2, 1915: 2, 1916: 4, 1917: 1).",
    [("Grafiğe göre en çok cephenin açıldığı yılı yazınız.", 5, "1916."),
     ("Savaş ilerledikçe cephe sayısının artmasının Osmanlı ordusuna etkisini açıklayınız.", 10, "Sınırlı sayıdaki asker çok sayıda cepheye dağıldı; ikmal zorlaştı, ordu yıprandı ve bazı cepheler zayıf kaldı.")],
    g=("bar", "Açıldığı yıllara göre cephe sayısı", YIL[0], YIL[1], "Cephe sayısı", dict(ymax=5))),
 oy("Hicaz-Yemen Cephesi'nde Fahrettin Paşa, Mondros Ateşkes Antlaşması'ndan sonra da Medine'yi teslim etmedi; şehir ancak Ocak 1919'da teslim edildi.",
    [("Fahrettin Paşa'nın savunduğu şehri ve bu şehrin önemini yazınız.", 5, "Medine; İslam'ın kutsal şehirlerinden biridir, kutsal emanetler oradadır."),
     ("Fahrettin Paşa'nın tutumunun hangi değerleri yansıttığını açıklayınız.", 10, "Vatan ve kutsal değerlere bağlılık, görev bilinci, kararlılık ve fedakârlık.")]),
 oy("Çanakkale Savaşları'nda Avustralya ve Yeni Zelanda'dan gelen askerlere “Anzak” denir. Bu iki ülkede her yıl 25 Nisan, Anzak Günü olarak anılmaktadır.",
    [("25 Nisan 1915'te Çanakkale'de ne olduğunu yazınız.", 5, "İtilaf kuvvetleri Gelibolu Yarımadası'na asker çıkardı; kara savaşları başladı."),
     ("Çanakkale Savaşları'nın yalnızca Türkler için değil başka milletler için de önemli olmasının nedenini açıklayınız.", 10, "Birçok ülkeden asker katıldı ve ağır kayıp verdi; savaş bu ülkelerin millî kimliğinde ve tarihinde iz bıraktı.")]),
 oy("Irak Cephesi'nde İngilizler 1914'te Basra'ya asker çıkardı. 1916'da Kutülamare'de bir İngiliz ordusu Osmanlı kuvvetlerine teslim oldu. 1917'de ise Bağdat İngilizlerin eline geçti.",
    [("Kutülamare zaferinin hangi cephede kazanıldığını yazınız.", 5, "Irak Cephesi."),
     ("Kutülamare zaferine rağmen Bağdat'ın kaybedilmesinin nedenlerini açıklayınız.", 10, "İngilizler yeni kuvvetler ve malzeme getirdi; Osmanlı ordusu birçok cepheye bölündüğü için takviye alamadı; ikmal yolları uzundu.")]),
]
if __name__ == "__main__": set_kaydet("2", 7, S, O, tohum=0)
