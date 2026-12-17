from arac import *
S = []
SEF = (["Rusya", "Almanya", "İngiltere", "Fransa", "Avus.-Mac.", "Osmanlı"], [12.0, 11.0, 8.9, 8.4, 7.8, 2.8])
# 1 K2 harita · orta
S.append(q("görselli", "orta", "K2",
 "Haritada Osmanlı Devleti'nin Birinci Dünya Savaşı'nda savaştığı bazı cephelerdeki önemli yerler numaralarla gösterilmiştir (1 Sarıkamış, 2 Süveyş, 3 Çanakkale, 4 Kut, 5 Kudüs, 6 Medine).\n\n"
 "<b>Mustafa Kemal'in Birinci Dünya Savaşı'nda görev yaptığı cephelerdeki yerler hangi numaralarla gösterilmiştir?</b>",
 ["1, 2 ve 4", "1, 3 ve 5", "2, 3 ve 6", "3, 4 ve 6"],
 ["Karıştırılan cephe: Kanal ve Irak'ta Mustafa Kemal görev yapmamıştır.", "Karıştırılan cephe: Kanal ve Hicaz'da görev yapmamıştır.", "Karıştırılan cephe: Irak ve Hicaz'da görev yapmamıştır."],
 "Mustafa Kemal; Çanakkale, Kafkas ve Suriye-Filistin cephelerinde görev yapmıştır.", "Kafkas (1), Çanakkale (3), Suriye-Filistin (5).", cevap="B",
 g=("ust", "V02", [], ["1", "2", "3", "4", "5", "6"], 46), beceri="harita okuma"))

# 2 K1 öncüllü · kolay
S.append(q("öncüllü", "kolay", "K1",
 "Eylül 1918'de Bulgaristan, İtilaf devletleriyle ateşkes imzalayarak savaştan çekildi.\n\n"
 "Bu gelişmenin sonuçları arasında,\nI. Almanya ile Osmanlı Devleti arasındaki kara bağlantısı kesildi.\nII. Osmanlı Devleti ateşkes istemeye yöneldi.\n"
 "III. Osmanlı Devleti Galiçya'ya yeni ordular gönderdi.\n\n<b>verilenlerden hangileri gösterilebilir?</b>",
 ["I ve II", "Yalnız I", "Yalnız III", "II ve III"],
 ["Eksik çıkarım: II de bir sonuçtur.", "Ters bilgi: Bağlantı kesilince yardım gönderilemezdi.", "Ters bilgi: III yanlıştır."],
 "Bulgaristan'ın çekilmesiyle Almanya'dan yardım gelemeyeceğini anlayan Osmanlı Devleti, Ekim 1918'de Mondros Ateşkes Antlaşması'nı imzalamıştır.", "I ve II doğru.",
 beceri="neden-sonuç"))

# 3 K3 olumsuz harita · orta
S.append(q("görselli", "orta", "K3",
 "Haritada İtilaf devletlerinin Rusya'ya yardım ulaştırmak için kullanmak istediği deniz yolu kesikli çizgiyle gösterilmiştir (1 Çanakkale, 2 İstanbul, 3 Odessa).\n\n"
 "<b>Harita ve Çanakkale'nin geçilememesi birlikte düşünüldüğünde aşağıdakilerden hangisi söylenemez?</b>",
 ["Rusya, İtilaf devletlerinden bu yol üzerinden düzenli olarak silah ve cephane almıştır.", "Boğazlar, İtilaf devletleri için stratejik bir öneme sahiptir.",
  "Rusya'nın buğdayını müttefiklerine ulaştırması zorlaşmıştır.", "Osmanlı Devleti Boğazları kapatarak Rusya'yı müttefiklerinden ayırmıştır."],
 ["Uygun çıkarım: Yol Boğazlardan geçmektedir.", "Uygun çıkarım: Yol kapalıyken Rusya buğday satamamıştır.", "Uygun çıkarım: Boğazlar kapalı kalmıştır."],
 "Çanakkale geçilemediği için bu yol kullanılamamış, Rusya yardım alamamıştır.", "Yol kapalı → düzenli yardım yok.",
 g=("ust", "V23", [], ["1", "2", "3"], 46), kok_tipi="olumsuz", beceri="harita okuma"))

# 4 K8 kavram haritası · kolay
S.append(q("görselli", "kolay", "K8",
 "Kavram haritasında Mustafa Kemal'in Birinci Dünya Savaşı'ndaki bazı başarıları verilmiş, bir kutu boş bırakılmıştır.\n\n<b>Boş kutuya aşağıdakilerden hangisi yazılmalıdır?</b>",
 ["İngiliz ilerleyişinin Halep'in kuzeyinde durdurulması", "Kutülamare'de bir İngiliz ordusunun teslim alınması",
  "Medine'nin uzun süre savunulması", "Sarıkamış harekâtının yönetilmesi"],
 ["Karıştırılan komutan: Kut zaferi Halil Paşa komutasında kazanılmıştır.", "Karıştırılan komutan: Medine'yi Fahrettin Paşa savunmuştur.", "Karıştırılan komutan: Sarıkamış harekâtını Enver Paşa yönetmiştir."],
 "Mustafa Kemal, 1918'de Suriye-Filistin Cephesi'nde İngiliz ilerleyişini Halep'in kuzeyinde durdurmuştur.", "Boş kutu Mustafa Kemal'in başarısı olmalı.",
 g=("ust", "V18", ["Arıburnu (1915)", "Anafartalar (1915)", "Muş ve Bitlis'in geri alınması (1916)", "?", "MUSTAFA KEMAL"], [], 36), beceri="kavram"))

# 5 K7 karşılaştırma venn · orta
S.append(q("görselli", "orta", "K7",
 "Şemada Çanakkale ve Kafkas cepheleri karşılaştırılmış, ortak alana yazılması gereken bilgi boş bırakılmıştır.\n\n<b>Ortak alana aşağıdakilerden hangisi yazılmalıdır?</b>",
 ["Mustafa Kemal'in görev yaptığı cephelerdir.", "Osmanlı Devleti'nin savunma yaptığı cephelerdir.",
  "İngiltere ve Fransa'ya karşı savaşılan cephelerdir.", "Osmanlı topraklarının dışında açılan yardım cepheleridir."],
 ["Karşılaştırma hatası: Kafkas bir saldırı cephesidir.", "Karşılaştırma hatası: Kafkas'ta Rusya'ya karşı savaşılmıştır.", "Karşılaştırma hatası: İkisi de yardım cephesi değildir."],
 "Mustafa Kemal Çanakkale'de (1915) ve Kafkas'ta (1916) görev yapmıştır.", "Ortak: Mustafa Kemal.",
 g=("gk", "venn", "Çanakkale", "Kafkas", ["Deniz ve kara savaşları", "İngiltere ve Fransa'ya karşı"], ["?"], ["Rusya'ya karşı", "Sarıkamış'ta soğuktan kayıplar"]),
 kok_tipi="karşılaştırma", beceri="karşılaştırma"))

# 6 K4 grafik · orta
S.append(q("grafikli", "orta", "K4",
 "Grafikte Birinci Dünya Savaşı boyunca bazı devletlerin seferber ettiği asker sayıları yaklaşık olarak verilmiştir.\n\n"
 "<b>Grafiğe göre Osmanlı Devleti'nin seferber ettiği asker sayısı, Almanya'nınkinin yaklaşık ne kadarıdır?</b>",
 ["Dörtte biri", "Yarısı", "Üçte ikisi", "İki katı"],
 ["Hesap hatası: 2,8 / 11 ≈ 1/4.", "Hesap hatası: Oran yarının çok altındadır.", "Veri okuma: Osmanlı'nın değeri daha küçüktür."],
 "Osmanlı Devleti, daha az nüfus ve kaynakla dokuz cephede savaşmak zorunda kalmıştır.", "2,8 ÷ 11 ≈ 0,25.", cevap="A",
 g=("bar", "Seferber edilen asker (yaklaşık)", SEF[0], SEF[1], "milyon kişi"), beceri="hesaplama"))

# 7 K10 hata iraksak · kolay
S.append(q("görselli", "kolay", "K10",
 "Şemada Çanakkale Zaferi'nin sonuçları gösterilmek istenmiş, ancak sonuç kutularından birine yanlış bilgi yazılmıştır.\n\n<b>Yanlış bilgi aşağıdakilerden hangisidir?</b>",
 ["Osmanlı Devleti savaştan galip ayrıldı.", "Rusya'ya yardım ulaştırılamadı.", "Savaşın süresi uzadı.", "Bulgaristan İttifak devletlerinin yanında savaşa girdi."],
 ["Doğru sonuç: Boğazlar kapalı kaldı.", "Doğru sonuç: Savaş en az iki yıl uzadı.", "Doğru sonuç: Bulgaristan Ekim 1915'te katıldı."],
 "Osmanlı Devleti Birinci Dünya Savaşı'ndan yenik ayrılmış ve Mondros Ateşkes Antlaşması'nı imzalamıştır.", "Savaştan galip ayrılmak yanlış.",
 g=("ust", "V08", ["ÇANAKKALE ZAFERİ", "Rusya'ya yardım ulaştırılamadı.", "Savaşın süresi uzadı.", "Bulgaristan İttifak devletlerinin yanında savaşa girdi.", "Osmanlı Devleti savaştan galip ayrıldı."], [], 38),
 beceri="hata bulma"))

# 8 K12 ağaç (farklı yargılı) · zor
S.append(q("görselli", "zor", "K12",
 "Yukarıdaki ağaçta en üstteki kutudan başlanarak her kutudaki yargı doğru ise “D”, yanlış ise “Y” yolundan ilerlenecektir.\n\n<b>Bütün yargıları doğru değerlendiren öğrenci hangi çıkışa ulaşır?</b>",
 ["1", "2", "3", "5"],
 ["Kavram yanılgısı: Kut'un Kafkas'ta olduğu sanılmış.", "Kavram yanılgısı: Kanal'ın savunma cephesi olduğu sanılmış.", "Kavram yanılgısı: Osmanlı'nın İtilaf'ta olduğu sanılmış."],
 "Osmanlı İttifak bloğundadır (D). Kanal saldırı cephesidir (D). Kutülamare Irak Cephesi'ndedir; Kafkas'ta değildir (Y).", "D → D → Y = 2.", cevap="B",
 g=("ust", "V15", ["Osmanlı Devleti İttifak bloğunda savaştı.", "Kanal Cephesi bir saldırı cephesidir.", "Galiçya bir yardım cephesidir.",
                   "Kutülamare zaferi Kafkas Cephesi'nde kazanıldı.", "Çanakkale kara savaşları 1915'te başladı.", "Medine Hicaz-Yemen Cephesi'ndedir.", "Sarıkamış Irak Cephesi'ndedir."], [], 30, agac_ek()),
 beceri="değerlendirme"))

# 9 K13 görüş kartlar · kolay
S.append(q("görselli", "kolay", "K13",
 "Yukarıda üç öğrencinin Osmanlı Devleti'nin savaşın sonundaki durumu hakkındaki görüşleri verilmiştir.\n\n<b>Hangi öğrencilerin görüşü doğrudur?</b>",
 ["Yusuf ve Emre", "Yalnız Yusuf", "Yusuf ve Defne", "Defne ve Emre"],
 ["Eksik değerlendirme: Emre'nin görüşü de doğrudur.", "Ters bilgi: Çanakkale ve Kut'ta zafer kazanılmıştır.", "Ters bilgi: Defne'nin görüşü yanlıştır."],
 "Müttefiklerin çekilmesiyle yalnız kalan Osmanlı Devleti ağır kayıplar vermiştir; ancak Çanakkale ve Kutülamare gibi zaferler de kazanılmıştır.", "Yusuf D, Defne Y, Emre D.",
 g=("gk", "kartlar", [("Yusuf", "Bulgaristan'ın ve Avusturya-Macaristan'ın çekilmesiyle Osmanlı Devleti yalnız kaldı.", 0),
                      ("Defne", "Osmanlı ordusu savaş boyunca girdiği bütün çarpışmalarda yenildi.", 1),
                      ("Emre", "Uzun süren savaş, Osmanlı ekonomisini ve nüfusunu ağır biçimde etkiledi.", 2)]),
 kok_tipi="görüş", beceri="değerlendirme"))

# 10 Tip3k karar · orta
S.append(q("bağlam", "orta", "Tip3k",
 "Ekim 1918'de Osmanlı yönetimi şu durumla karşı karşıyadır: Bulgaristan savaştan çekilmiş, Almanya ile kara bağlantısı kesilmiştir. Suriye ve Irak'ta ordu geri çekilmekte, "
 "Almanya da ateşkes arayışına girmiştir. Ekonomi tükenmiş, ordu yıpranmıştır.\n\n<b>Bu koşullarda Osmanlı yönetiminin alabileceği en gerçekçi karar aşağıdakilerden hangisidir?</b>",
 ["İtilaf devletlerinden ateşkes istemek", "Galiçya'ya yeni ordular göndermek", "Kanal'a üçüncü bir harekât düzenlemek", "Rusya'ya yeniden savaş açmak"],
 ["Gerçekçi değil: Avrupa ile bağlantı kesilmiştir.", "Gerçekçi değil: Ordu geri çekilmektedir.", "Gerçekçi değil: Rusya savaştan çekilmiştir."],
 "Osmanlı Devleti, 30 Ekim 1918'de Mondros Ateşkes Antlaşması'nı imzalayarak savaştan çekilmiştir.", "Tükenmiş ordu + kesik bağlantı → ateşkes.",
 kok_tipi="karar", beceri="karar verme"))

# 11 H1 rapor · zor
S.append(q("uzun şıklı + görselli", "zor", "H1",
 "Görselde 1918'de Suriye-Filistin Cephesi'nden İstanbul'a gönderilen bir rapor temsilî olarak verilmiştir.\n\n<b>Bu belgeden aşağıdakilerden hangisine ulaşılabilir?</b>",
 ["Savaşın sonlarında Osmanlı ordusu güç kaybetmiş, komutanlar daha kısa ve savunulabilir bir hatta çekilmeyi önermiştir.",
  "Osmanlı ordusu 1918'de Süveyş Kanalı'nı ele geçirmek için yeni bir saldırı hazırlamaktadır.",
  "Osmanlı ordusunun asker ve malzeme sayısı İngiliz ordusundan fazladır.",
  "Rapor, Çanakkale'deki çatışmaların sona erdiğini haber vermektedir."],
 ["Ters bilgi: Raporda saldırı değil savunma önerilir.", "Ters bilgi: Düşmanın kuvveti kat kat fazladır.", "Konum hatası: Rapor Suriye-Filistin Cephesi'ndendir."],
 "Mustafa Kemal'in de görev yaptığı bu cephede ordu Halep'in kuzeyine çekilerek İngiliz ilerleyişini durdurmuştur.", "Yıpranmış ordu + savunma hattı önerisi.",
 g=("ust", "V16", ["RAPOR · EYLÜL 1918", "Ordu çok yıpranmıştır.", "Askerlerin önemli bir kısmı hasta ve yorgundur.", "Düşmanın asker ve malzemesi bizden kat kat fazladır.",
                   "Dağınık mevzileri tutmak imkânsızdır.", "Halep'in kuzeyinde yeni bir savunma hattı kurulmalıdır.", "(temsilî belge)"], [], 34),
 beceri="kaynak yorumlama"))

# 12 K11 hipotez-kanıt sahne · zor
S.append(q("görselli", "zor", "K11",
 "Görselde bir karargâhta askerlere ulaşan bir haber ve tarihi panolara asılmıştır. Bir öğrenci bu haberden yola çıkarak şu hipotezi kurmuştur: “1917'den sonra savaşta güç dengesi İtilaf devletleri lehine değişmiştir.”\n\n"
 "<b>Aşağıdakilerden hangisi bu hipotezi destekleyen bir kanıttır?</b>",
 ["ABD'nin İtilaf devletlerine çok sayıda asker, silah ve para desteği sağlaması", "Rusya'nın ihtilal sonrasında savaştan çekilmesi",
  "Kutülamare'de bir İngiliz ordusunun teslim alınması", "Bulgaristan'ın 1915'te İttifak devletlerine katılması"],
 ["Ters kanıt: Rusya'nın çekilmesi İtilaf'ı zayıflatmıştır.", "Ters kanıt: İttifak tarafının başarısıdır.", "Ters kanıt: 1915'te İttifak'ı güçlendirmiştir."],
 "ABD'nin 1917'de İtilaf devletlerinin yanında savaşa girmesi İtilaf devletlerinin üstünlüğünü artırmıştır.", "ABD desteği → İtilaf güçlendi.",
 g=("ust", "V28", ["Nisan 1917", "ABD, İtilaf devletlerinin yanında savaşa girdi."], [], 44), kok_tipi="hipotez", beceri="kanıt değerlendirme"))

O = [
 oy("Mustafa Kemal Birinci Dünya Savaşı'nda Çanakkale, Kafkas ve Suriye-Filistin cephelerinde görev yaptı.",
    [("Mustafa Kemal'in Kafkas Cephesi'nde geri aldığı iki yeri yazınız.", 5, "Muş ve Bitlis."),
     ("Mustafa Kemal'in Birinci Dünya Savaşı'ndaki başarılarının Millî Mücadele'ye katkısını açıklayınız.", 10, "Askerî yeteneği ve önderliği tanındı; halkın ve ordunun güvenini kazandı; bu güven Millî Mücadele'de onun etrafında birleşmeyi kolaylaştırdı.")],
    g=("ust", "V02", [], ["1", "2", "3", "4", "5", "6"], 46)),
 oy("Grafikte Birinci Dünya Savaşı boyunca bazı devletlerin seferber ettiği asker sayıları yaklaşık olarak verilmiştir.",
    [("Grafiğe göre en çok asker seferber eden devleti yazınız.", 5, "Rusya (yaklaşık 12 milyon)."),
     ("Osmanlı Devleti'nin dokuz cephede savaşmasını grafikteki asker sayısıyla birlikte değerlendiriniz.", 10, "Diğer büyük devletlere göre çok daha az askerle çok sayıda cepheye dağılmak zorunda kaldı; bu durum orduyu yıprattı, cepheleri savunmayı zorlaştırdı.")],
    g=("bar", "Seferber edilen asker (yaklaşık)", SEF[0], SEF[1], "milyon kişi")),
 oy("1917'de ABD İtilaf devletlerinin yanında savaşa girerken Rusya ihtilal nedeniyle savaştan çekildi.",
    [("ABD'nin savaşa girdiği tarafı yazınız.", 5, "İtilaf devletleri."),
     ("Bu iki gelişmenin savaşın gidişine etkisini karşılaştırınız.", 10, "Rusya'nın çekilmesi İtilaf'ı doğuda zayıflattı ve Osmanlı'ya Kafkas'ta rahatlama sağladı; ABD'nin katılması ise İtilaf'a büyük insan ve malzeme gücü kazandırarak savaşın sonucunu belirledi.")]),
 oy("Eylül 1918'de Bulgaristan'ın savaştan çekilmesiyle Osmanlı Devleti ile Almanya arasındaki kara bağlantısı kesildi.",
    [("Bu gelişmeden sonra Osmanlı Devleti'nin imzaladığı ateşkes antlaşmasını yazınız.", 5, "Mondros Ateşkes Antlaşması (30 Ekim 1918)."),
     ("Kara bağlantısının kesilmesinin Osmanlı Devleti'ni neden zor durumda bıraktığını açıklayınız.", 10, "Almanya'dan silah, cephane ve para yardımı gelemez oldu; İstanbul İtilaf saldırısına açık hâle geldi.")]),
]
if __name__ == "__main__": set_kaydet("2", 5, S, O, tohum=0)
