from arac import *
S = []
BUG = (["1914", "1915", "1916", "1917", "1918"], [("Buğday (bin ton)", [100, 70, 55, 40, 30], 2)])
# 1 K2 harita · kolay
S.append(q("görselli", "kolay", "K2",
 "Haritada Osmanlı Devleti'nin savaştığı cephelerdeki bazı yerler numaralarla gösterilmiştir (1 Sarıkamış, 2 Süveyş, 3 Çanakkale, 4 Kut, 5 Kudüs, 6 Medine).\n\n"
 "<b>Numaralı yerlerden hangisi, Osmanlı Devleti'nin İslam'ın kutsal şehirlerini korumak için savunduğu cephededir?</b>",
 ["1", "4", "5", "6"],
 ["Konum: 1 Sarıkamış, Kafkas Cephesi'ndedir.", "Konum: 4 Kut, Irak Cephesi'ndedir.", "Konum: 5 Kudüs, Suriye-Filistin Cephesi'ndedir."],
 "Hicaz-Yemen Cephesi'nde Mekke ve Medine gibi kutsal şehirler savunulmuştur.", "6 Medine → Hicaz-Yemen.", cevap="D",
 g=("ust", "V02", [], ["1", "2", "3", "4", "5", "6"], 46), beceri="harita okuma"))

# 2 K1 öncüllü çöl · orta
S.append(q("öncüllü + görselli", "orta", "K1",
 "Görselde Kanal Cephesi'nde çölde konaklayan Osmanlı birlikleri canlandırılmıştır.\n\n"
 "Kanal Cephesi'nin açılma nedenleri arasında,\nI. 1882'den beri İngiliz işgalindeki Mısır'ı geri almak\nII. İngiltere'nin Hindistan ile bağlantısını kesmek\nIII. Rusya'nın Boğazlardan yardım almasını engellemek\n"
 "IV. İngiliz kuvvetlerinin bir bölümünü Avrupa'dan uzaklaştırmak\n\n<b>verilenlerden hangileri gösterilebilir?</b>",
 ["I, II ve IV", "I ve III", "II ve III", "III ve IV"],
 ["Karıştırılan cephe: III Çanakkale'nin önemidir; II ve IV de nedendir.", "Karıştırılan cephe: III Çanakkale ile ilgilidir; I eksiktir.", "Karıştırılan cephe: III Çanakkale ile ilgilidir; I ve II eksiktir."],
 "Kanal Cephesi; Mısır'ı geri almak, Süveyş'i kesmek ve Almanya'nın isteğiyle İngiliz kuvvetlerini bölmek amacıyla açılmıştır.", "I, II, IV doğru.",
 g=("ust", "V06", []), beceri="neden-sonuç"))

# 3 K3 yakınsak olumsuz · orta
S.append(q("görselli", "orta", "K3",
 "Şemada Osmanlı Devleti'nin Ekim 1918'de ateşkes istemesinin bazı nedenleri verilmiştir.\n\n<b>Aşağıdakilerden hangisi şemadaki nedenlere eklenemez?</b>",
 ["Çanakkale Boğazı'nın İtilaf donanmasınca geçilmesi", "Almanya'nın da ateşkes arayışına girmesi", "Ordudaki asker sayısının hızla azalması", "Arap topraklarının büyük bölümünün kaybedilmesi"],
 ["Uygun neden: Almanya da yenilgiyi kabul etmek üzereydi.", "Uygun neden: Ordu erimişti.", "Uygun neden: Bağdat, Kudüs ve Şam kaybedilmişti."],
 "Çanakkale Boğazı savaş boyunca geçilememiştir; bu bir ateşkes nedeni olamaz.", "Çanakkale geçilmedi.",
 g=("ust", "V09", ["Bulgaristan'ın savaştan çekilmesi", "Cephelerdeki yenilgiler", "Ekonominin tükenmesi", "Osmanlı ateşkes istedi"], [], 40),
 kok_tipi="olumsuz", beceri="neden-sonuç"))

# 4 K4 grafik · orta
S.append(q("grafikli", "orta", "K4",
 "Grafikte savaş yıllarında İstanbul'a getirilen buğday miktarı temsilî olarak verilmiştir.\n\n<b>Grafiğe göre 1918'de İstanbul'a getirilen buğday miktarı 1914'e göre yüzde kaç azalmıştır?</b>",
 ["%30", "%50", "%70", "%90"],
 ["Hesap hatası: %30, 1918'deki miktarın 1914'e oranıdır.", "Hesap hatası: Azalma 70 bin tondur.", "Hesap hatası: 1918'de hâlâ 30 bin ton vardır."],
 "Tarımsal üretimin düşmesi ve ulaşımın aksaması büyük şehirlerde kıtlığa yol açmıştır.", "100 → 30; azalma %70.", cevap="C",
 g=("cizgi", "İstanbul'a getirilen buğday (temsilî)", BUG[0], BUG[1], "bin ton"), beceri="hesaplama"))

# 5 K7 karşılaştırma venn · kolay
S.append(q("görselli", "kolay", "K7",
 "Şemada Kanal ve Irak cepheleri karşılaştırılmış, ortak alan boş bırakılmıştır.\n\n<b>Ortak alana aşağıdakilerden hangisi yazılmalıdır?</b>",
 ["İngiltere'ye karşı savaşılmıştır.", "Mustafa Kemal görev yapmıştır.", "Rusya'ya karşı savaşılmıştır.", "Avrupa'da açılmış yardım cepheleridir."],
 ["Karşılaştırma hatası: İkisinde de Mustafa Kemal görev yapmamıştır.", "Karşılaştırma hatası: Rusya Kafkas'tadır.", "Karşılaştırma hatası: İkisi de Avrupa dışındadır."],
 "Kanal ve Irak cephelerinde Osmanlı Devleti İngiltere'ye karşı savaşmıştır.", "Ortak düşman: İngiltere.",
 g=("gk", "venn", "Kanal", "Irak", ["Saldırı cephesi", "Çölde harekât"], ["?"], ["Savunma cephesi", "Kutülamare zaferi"]),
 kok_tipi="karşılaştırma", beceri="karşılaştırma"))

# 6 K8 zaman şeridi · kolay
S.append(q("görselli", "kolay", "K8",
 "Zaman şeridinde Kanal ve Suriye-Filistin cephelerindeki gelişmeler tarih sırasıyla verilmiş, kesikli kutu boş bırakılmıştır.\n\n<b>Kesikli kutuya aşağıdakilerden hangisi yazılmalıdır?</b>",
 ["1917 · Gazze savaşları", "1916 · Kutülamare zaferi", "1915 · Çanakkale kara savaşları", "1918 · Bakü'ye girilmesi"],
 ["Kronoloji ve cephe: Kut Nisan 1916'dadır ve Irak Cephesi'ndedir.", "Kronoloji ve cephe: 1915 ve Çanakkale'dedir.", "Kronoloji ve cephe: Bakü Kafkas'tadır."],
 "İkinci Kanal harekâtından sonra 1917'de Gazze'de çarpışmalar olmuş, Aralık 1917'de Kudüs kaybedilmiştir.", "Ağustos 1916 - Aralık 1917 arası → Gazze 1917.",
 g=("ust", "V17", ["Şubat 1915 · Birinci Kanal harekâtı", "Ağustos 1916 · İkinci Kanal harekâtı", "?", "Aralık 1917 · Kudüs'ün kaybı",
                   "Ekim 1918 · Şam'ın kaybı", "Ekim 1918 · Halep'in kuzeyinde savunma"], [], 32), beceri="kronoloji"))

# 7 K9 D/Y harita · zor
S.append(q("görselli", "zor", "K9",
 "Haritada Osmanlı Devleti'nin savaştığı cephelerdeki bazı yerler numaralarla gösterilmiştir (1 Galiçya, 2 Bükreş, 3 Selanik, 4 Çanakkale, 5 Sarıkamış, 6 Kut, 7 Kudüs, 8 Süveyş, 9 Medine).\n\n"
 "I. 1, 2 ve 3 numaralı yerler Avrupa'daki yardım cephelerindedir.\nII. 5 numaralı yer bir saldırı cephesindedir.\nIII. 8 numaralı yerde Osmanlı Devleti savunma yapmıştır.\nIV. 9 numaralı yer Hicaz-Yemen Cephesi'ndedir.\n\n"
 "<b>Yargıların doğru (D) ya da yanlış (Y) olarak işaretlenmesi aşağıdakilerden hangisidir?</b>",
 ["D - D - Y - D", "D - Y - Y - D", "D - D - D - D", "Y - D - Y - D"],
 ["Kavram yanılgısı: Kafkas bir saldırı cephesidir.", "Kavram yanılgısı: Kanal Cephesi bir saldırı cephesidir.", "Kavram yanılgısı: Galiçya, Romanya ve Makedonya yardım cepheleridir."],
 "Kafkas ve Kanal saldırı, Galiçya, Romanya ve Makedonya yardım, Hicaz-Yemen savunma cephesidir.", "D, D, Y, D.", cevap="A",
 g=("ust", "V19", [], [str(i) for i in range(1, 10)], 44), beceri="harita okuma"))

# 8 K13 görüş kartlar · orta
S.append(q("görselli", "orta", "K13",
 "Yukarıda üç öğrencinin Birinci Dünya Savaşı'nın Osmanlı Devleti'ne etkileri hakkındaki görüşleri verilmiştir.\n\n<b>Hangi öğrencinin görüşü tarihî gerçeklerle çelişir?</b>",
 ["Emre", "Ece", "Kerem", "Hiçbiri"],
 ["Doğru görüş: Çok cephe gücü dağıtmıştır.", "Doğru görüş: Halk desteği önemlidir.", "Eksik değerlendirme: Kerem'in görüşü yanlıştır."],
 "Savaş Osmanlı ekonomisini çökertmiştir; çok cepheli savaş gücü dağıtmış, halk desteği ise savaşın sürdürülmesini sağlamıştır.", "Kerem Y.", cevap="C",
 g=("gk", "kartlar", [("Emre", "Çok sayıda cephede savaşmak, Osmanlı ordusunun gücünü dağıttı.", 0),
                      ("Ece", "Halkın cephe gerisindeki desteği, savaşın sürdürülmesinde önemli oldu.", 1),
                      ("Kerem", "Uzun süren savaş, Osmanlı ekonomisini güçlendirdi.", 2)]),
 kok_tipi="görüş", beceri="değerlendirme"))

# 9 Tip3d düzeltme · kolay
S.append(q("bağlam", "kolay", "Tip3d",
 "Defne'nin defterindeki cümle şudur: “Osmanlı Devleti, Galiçya Cephesi'nde müttefiki Avusturya-Macaristan'a yardım etmek için İngiltere'ye karşı savaştı.”\n\n"
 "<b>Bu cümleyi doğru hâle getirmek için aşağıdakilerden hangisi yapılmalıdır?</b>",
 ["“İngiltere” yerine “Rusya” yazılmalıdır.", "“Avusturya-Macaristan” yerine “Fransa” yazılmalıdır.", "“Galiçya” yerine “Kanal” yazılmalıdır.", "“yardım etmek için” yerine “saldırmak için” yazılmalıdır."],
 ["Yanlış düzeltme: Fransa İtilaf'tadır.", "Yanlış düzeltme: Kanal bir saldırı cephesidir.", "Yanlış düzeltme: Galiçya bir yardım cephesidir."],
 "Galiçya'da Osmanlı birlikleri Avusturya-Macaristan ile birlikte Ruslara karşı savaşmıştır.", "Galiçya'daki düşman Rusya.", kok_tipi="düzeltme", beceri="hata düzeltme"))

# 10 Tip3k karar · orta
S.append(q("bağlam", "orta", "Tip3k",
 "Bir sınıf, Çanakkale Savaşları'nı anlatan bir canlandırma hazırlamaktadır. Öğretmen, rollerden birinin cephe gerisindeki halkın savaşa katkısını göstermesini istemektedir.\n\n"
 "<b>Bu amaca en uygun rol aşağıdakilerden hangisidir?</b>",
 ["Kağnısıyla cepheye cephane taşıyan köylü kadın", "Boğaza mayın döşeyen geminin komutanı", "Siperde nöbet tutan asker", "Kıyıdaki tabyada top atan topçu"],
 ["Amaca uygun değil: Cephedeki bir görevdir.", "Amaca uygun değil: Cephedeki bir askerdir.", "Amaca uygun değil: Cephedeki bir askerdir."],
 "Cephe gerisinde halk; cephane, yiyecek ve giyecek taşıyarak, yaralılara bakarak savaşa destek olmuştur.", "Cephe gerisi → kağnıyla cephane taşıyan kadın.", kok_tipi="karar", beceri="karar verme"))

# 11 H1 köy defteri · zor
S.append(q("uzun şıklı + görselli", "zor", "H1",
 "Yukarıda bir Anadolu köyünün 1918 yılına ait kayıt defterinden bazı bilgiler temsilî olarak verilmiştir.\n\n<b>Bu kayıtlara dayanarak aşağıdakilerden hangisine ulaşılabilir?</b>",
 ["Cepheye gidenlerin çoğu köye dönememiş, köyde ekilen tarla miktarı da önemli ölçüde azalmıştır.",
  "Köyden cepheye gidenlerin hepsi savaşın sonunda köye geri dönmüştür.",
  "Savaş yıllarında köyde ekilen tarla miktarı artmıştır.",
  "Köyde savaş boyunca hiç salgın hastalık görülmemiştir."],
 ["Ters bilgi: 64 kişiden 21'i dönmüştür.", "Ters bilgi: Ekilen alan 300'den 110 dönüme düşmüştür.", "Ters bilgi: Hastalıktan ölenler kaydedilmiştir."],
 "Birinci Dünya Savaşı Anadolu'da büyük nüfus kaybına, üretimin düşmesine ve salgın hastalıklara yol açmıştır.", "64 giden, 21 dönen; 300 → 110 dönüm; 18 hastalık ölümü.",
 g=("gk", "numarali", "Köy kayıt defteri, 1918 (temsilî)", ["Köyden cepheye giden erkek sayısı: 64", "Cepheden dönen erkek sayısı: 21",
    "Ekilen tarla: 1914'te 300 dönüm, 1918'de 110 dönüm", "Salgın hastalıklardan ölen köylü sayısı: 18"]),
 beceri="kaynak yorumlama"))

# 12 K11 hipotez-kanıt harita · zor
S.append(q("görselli", "zor", "K11",
 "Haritada İtilaf devletlerinin Rusya'ya yardım ulaştırmak için kullanmak istediği deniz yolu gösterilmiştir (1 Çanakkale, 2 İstanbul, 3 Odessa). "
 "Bir öğrenci şu hipotezi kurmuştur: “Çanakkale'nin geçilememesi Rusya'nın savaştan çekilmesinde etkili olmuştur.”\n\n<b>Aşağıdakilerden hangisi bu hipotezi destekleyen bir kanıttır?</b>",
 ["Bu yolun savaş boyunca kapalı kalması nedeniyle Rus ordusunun silah ve cephane sıkıntısı çekmesi", "ABD'nin 1917'de İtilaf devletlerinin yanında savaşa girmesi",
  "Bulgaristan'ın 1918'de savaştan çekilmesi", "Kutülamare'de bir İngiliz ordusunun teslim alınması"],
 ["İlgisiz kanıt: Rusya'nın çekilmesini açıklamaz.", "İlgisiz kanıt: Rusya çekildikten sonraki bir gelişmedir.", "İlgisiz kanıt: Irak Cephesi ile ilgilidir."],
 "Boğazların kapalı kalması Rusya'yı yardımsız bırakmış, ekonomik ve askerî çöküş 1917 ihtilalini kolaylaştırmıştır.", "Yol kapalı → Rus ordusu sıkıntıda → çekilme.",
 g=("ust", "V23", [], ["1", "2", "3"], 46), kok_tipi="hipotez", beceri="kanıt değerlendirme"))

O = [
 oy("Grafikte savaş yıllarında İstanbul'a getirilen buğday miktarı temsilî olarak verilmiştir (1914: 100, 1918: 30 bin ton).",
    [("Grafiğe göre buğday miktarının en düşük olduğu yılı yazınız.", 5, "1918."),
     ("Buğday miktarındaki azalmanın İstanbul halkının hayatına etkilerini açıklayınız.", 10, "Ekmek kıtlığı ve pahalılık yaşandı; karaborsa yaygınlaştı; halk ekmeği karneyle almak zorunda kaldı, yoksulluk arttı.")],
    g=("cizgi", "İstanbul'a getirilen buğday (temsilî)", BUG[0], BUG[1], "bin ton")),
 oy("Ekim 1918'de Bağdat, Kudüs ve Şam kaybedilmiş, Bulgaristan savaştan çekilmiş, Osmanlı ordusu büyük ölçüde erimişti.",
    [("Bu koşullarda Osmanlı Devleti'nin imzaladığı ateşkes antlaşmasını yazınız.", 5, "Mondros Ateşkes Antlaşması (30 Ekim 1918)."),
     ("Osmanlı Devleti'nin savaşı kaybetmesinin üç nedenini açıklayınız.", 15, "Hazırlıksız girilmesi; dokuz cephede savaşılması; ekonomik yetersizlik ve dışa bağımlılık; müttefiklerin çekilmesi; salgın hastalıklar ve kayıplar (her neden 5 puan).")]),
 oy("Birinci Dünya Savaşı yıllarında bir Anadolu köyünden cepheye giden 64 erkekten yalnızca 21'i geri dönebildi (temsilî).",
    [("Bu verilere göre cepheden dönemeyenlerin sayısını yazınız.", 5, "43 kişi."),
     ("Bu kayıpların Millî Mücadele yıllarında Anadolu'ya etkisini açıklayınız.", 10, "İş gücü ve asker sayısı azaldı; tarım ve üretim düştü; buna rağmen halk Millî Mücadele'de yeniden büyük fedakârlık gösterdi.")]),
]
if __name__ == "__main__": set_kaydet("2", 11, S, O, tohum=0)
