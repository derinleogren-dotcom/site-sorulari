import sys, os; sys.path.insert(0, "/home/claude/fw/standart/araclar"); sys.path.insert(0, "/mnt/project-files/gorseller/inkilap/8")
from oyss import *
import gkit as G
import ink_ortak as I
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
KL = "8_ITA814_Yazili_C"; g = KOK / KL / "gorseller"; g.mkdir(parents=True, exist_ok=True)
def kay(s, n): s.kaydet(str(g / str(n)), png_genislik=1600); return f"gorseller/{n}.png"
Y = []
KZ = ("İTA.8.1.4", "Mustafa Kemal'in Askerlik Hayatı ve Kişilik Özellikleri")

# 1 ağaç D/Y · kolay
b, hh = G.agac(["Mustafa Kemal Çanakkale Savaşları'nda 19. Tümen Komutanı olarak görev yaptı.",
                "Mustafa Kemal I. Dünya Savaşı'nda Kafkas Cephesi'nde İtalyanlara karşı savaştı.",
                "Mustafa Kemal'e Mareşal rütbesi Sakarya Meydan Muharebesi'nden sonra verildi."])
G.save(g / "1.svg", b, hh)
Y.append(M(1, "kolay", "şema",
 "Yukarıdaki şemada Mustafa Kemal'in askerlik hayatıyla ilgili üç yargı (Y1, Y2, Y3) verilmiştir. Her yargı doğru (D) ya da yanlış (Y) olarak değerlendirilip oklar izlendiğinde 1-8 numaralı çıkışlardan birine ulaşılmaktadır.\n\nŞemaya ve bilgilerinize göre aşağıdaki soruları yanıtlayınız.",
 [("a", "Yargıları doğru (D) ya da yanlış (Y) olarak değerlendiriniz ve ulaşılan çıkışın numarasını yazınız.", 6, "Y1: D, Y2: Y, Y3: D (her biri 1 puan); 3 numaralı çıkış (3 puan)."),
  ("b", "Yanlış olan yargıyı doğru hâline getirerek yeniden yazınız.", 4, "Mustafa Kemal I. Dünya Savaşı'nda Kafkas Cephesi'nde Ruslara karşı savaştı."),
  ("c", "Yargılarda adı geçen savaşlardan birinde Mustafa Kemal'in gösterdiği bir kişilik özelliğini bir olayla açıklayınız.", 5, "Seçilen savaşla uyumlu bir özellik ve olay. Örnek: Çanakkale'de 25 Nisan'da emir beklemeden harekete geçmesi (inisiyatif, kararlılık), Sakarya'da kaburgası kırıkken savaşı yönetmesi (fedakârlık), Kafkas'ta Muş ve Bitlis'i geri alması (liderlik).")],
 "Mustafa Kemal'in askerlik hayatındaki görevleri ve başarıları doğru bilinmelidir.", "a) D-Y-D; 3 b) Ruslara karşı c) Savaş-özellik-olay",
 gorsel="gorseller/1.svg", cizim=cz("D/Y ağacı", "Üç yargı, sekiz çıkış.")))

# 2 harita Kütahya-Eskişehir'den Sakarya'ya · zor
h = I.Harita((28.6, 38.4, 34.0, 40.9), 1600).kara()
h.ok([(29.98, 39.42), (30.9, 39.5), (31.9, 39.62)], renk="#D9574F"); h.ok([(30.52, 39.78), (31.2, 39.7), (31.9, 39.62)], renk="#D9574F")
for (lo, la), r in (((29.98, 39.42), "I"), ((30.52, 39.78), "II"), ((32.15, 39.58), "III"), ((32.85, 39.93), "IV")):
    x, y = h.xy(lo, la); h.ham(I.halka_yazi(x, y, r, r=84, fs=64))
s = h.sahne(0)
Y.append(M(2, "zor", "resim",
 "Yukarıdaki haritada Temmuz 1921'de yaşanan bir yenilginin ardından Türk ordusunun Mustafa Kemal'in kararıyla çekildiği yön oklarla gösterilmiştir. I ve II numaralı yerler savaşın yapıldığı şehirleri, III numaralı yer ordunun çekildiği bölgeyi, IV numaralı yer ise TBMM'nin bulunduğu şehri göstermektedir.\n\nHaritaya ve bilgilerinize göre aşağıdaki soruları yanıtlayınız.",
 [("a", "Ordunun III numaralı bölgeye çekilmesine karar verilmesinin nedenlerinden ikisini açıklayınız.", 6, "Ordunun tamamen yok olmasını önlemek, toparlanmak için zaman kazanmak, düşmanı ikmal merkezlerinden uzaklaştırıp yıpratmak, savunmaya uygun bir bölgede direnmek gibi nedenlerden ikisi (her biri 3 puan)."),
  ("b", "Bu kararı Mustafa Kemal'in iki kişilik özelliğiyle ilişkilendiriniz.", 6, "Gerçekçilik, akılcılık, soğukkanlılık, ileri görüşlülük gibi özelliklerden ikisi (her biri 3 puan)."),
  ("c", "Düşmanın IV numaralı şehre yaklaşması üzerine TBMM'nin Mustafa Kemal'e verdiği görevi yazınız.", 4, "Başkomutanlık (Başkomutanlık Kanunu ile Başkomutan seçilmesi).")],
 "Mustafa Kemal yenilgi karşısında soğukkanlı ve gerçekçi bir karar almıştır.", "a) Ordunun korunması, zaman kazanma b) Gerçekçilik, soğukkanlılık c) Başkomutanlık",
 gorsel=kay(s, 2), cizim=cz("harita", "İç Batı Anadolu kara haritası; Kütahya I, Eskişehir II, Polatlı III, Ankara IV; çekilme okları.", "Claude (vektorkit harita)", "Haritada yer adı yazılı değil.")))

# 3 pasta anket · orta
fig, ax = plt.subplots(figsize=(5.6, 3.4), dpi=300)
ad = ["Vatanseverlik", "Liderlik", "İleri görüşlülük", "Kararlılık", "Fedakârlık"]; pp = [32, 24, 20, 14, 10]
ax.pie(pp, labels=None, autopct="%%%d", startangle=90, colors=["#c0504d", "#4f6fa5", "#9bbb59", "#f79646", "#8064a2"],
       wedgeprops=dict(edgecolor="white"), textprops=dict(fontsize=11, color="white", weight="bold"))
ax.legend(ad, loc="center left", bbox_to_anchor=(1.0, 0.5), fontsize=10, frameon=False)
ax.set_title("8-A sınıfı: En çok örnek alınan kişilik özelliği", fontsize=12)
fig.savefig(g / "3.png", bbox_inches="tight"); plt.close(fig)
Y.append(M(3, "orta", "grafik",
 "8-A sınıfında öğrencilere, Mustafa Kemal'in en çok örnek aldıkları kişilik özelliği sorulmuş ve sonuçlar yukarıdaki grafikte gösterilmiştir.\n\nGrafiğe ve bilgilerinize göre aşağıdaki soruları yanıtlayınız.",
 [("a", "Grafikte en çok seçilen kişilik özelliğini yazınız ve bu özelliği Mustafa Kemal'in askerlik hayatından bir olayla örneklendiriniz.", 5, "Vatanseverlik (2 puan); Trablusgarp'a gönüllü gitmesi, Çanakkale'deki fedakâr mücadelesi gibi uyumlu bir olay (3 puan)."),
  ("b", "Grafikte en az seçilen özelliği gösteren bir olayı Mustafa Kemal'in askerlik hayatından örnek veriniz.", 5, "Fedakârlık: hastalığına rağmen cepheye dönmesi, Sakarya'da kaburgası kırıkken savaşı yönetmesi, askerlikten istifa etmesi gibi uyumlu bir örnek."),
  ("c", "Grafikteki özelliklerden birini seçerek bu özelliği kendi hayatınızda nasıl gösterebileceğinizi açıklayınız.", 5, "Seçilen özellikle uyumlu, günlük ya da okul hayatından somut bir örnek.")],
 "Mustafa Kemal'in kişilik özellikleri örnek alınabilecek niteliktedir.", "a) Vatanseverlik + olay b) Fedakârlık örneği c) Kişisel örnek",
 gorsel="gorseller/3.png", cizim=cz("daire grafik", "Beş özellik ve yüzdeleri.", "matplotlib")))

# 4 venn Kafkas-Suriye · orta
b, hh = G.venn("Kafkas Cephesi", "Suriye Cephesi", ["1916-1917", "Ruslara karşı", "16. Kolordu"], ["?"], ["1917-1918", "İngilizlere karşı", "7. Ordu ve", "Yıldırım Orduları"])
G.save(g / "4.svg", b, hh)
Y.append(M(4, "orta", "şema",
 "Yukarıdaki şemada Mustafa Kemal'in görev yaptığı iki cephe karşılaştırılmış, ortak alan “?” ile boş bırakılmıştır.\n\nŞemaya ve bilgilerinize göre aşağıdaki soruları yanıtlayınız.",
 [("a", "“?” ile gösterilen ortak alana yazılabilecek bir özellik yazınız.", 4, "I. Dünya Savaşı cephesi olması, Osmanlı topraklarının savunulması, Mustafa Kemal'in komutan olarak görev alması gibi yanıtlardan biri."),
  ("b", "Mustafa Kemal'in Kafkas Cephesi'nde kazandığı başarıyı yazınız.", 4, "Muş ve Bitlis'in Ruslardan geri alınması (1916)."),
  ("c", "Mustafa Kemal'in 1918'de Suriye Cephesi'nde geri çekilen orduyu toparlayıp Halep'in kuzeyinde düşmanı durdurmasının önemini yorumlayınız.", 7, "Ordunun dağılmasının önlenmesi, düşmanın Anadolu'ya ilerlemesinin durdurulması, bu hattın daha sonra Misak-ı Millî'nin güney sınırına yakın olması doğrultusundaki yanıtlar doğru kabul edilir.")],
 "Mustafa Kemal I. Dünya Savaşı'nda farklı cephelerde başarılı olmuştur.", "a) I. Dünya Savaşı cephesi b) Muş ve Bitlis c) Anadolu'nun korunması",
 gorsel="gorseller/4.svg", cizim=cz("Venn şeması", "İki cephe, ortak alan '?'.")))

# 5 kartlar · kolay
b, hh = G.kartlar([("Defne", "Mondros Ateşkesi'nden sonra İstanbul'a gelen Mustafa Kemal, boğazdaki İtilaf donanmasını görünce “Geldikleri gibi giderler.” dedi.", 1),
                   ("Zeynep", "Büyük Taarruz'da esir düşen Yunan başkomutanı Trikupis'le görüşen Mustafa Kemal, ona saygılı ve nazik davrandı.", 3)])
G.save(g / "5.svg", b, hh)
Y.append(M(5, "kolay", "şema",
 "Defne ve Zeynep, Mustafa Kemal'in askerlik hayatından birer olay paylaşmıştır.\n\nKartlara ve bilgilerinize göre aşağıdaki soruları yanıtlayınız.",
 [("a", "Defne'nin kartındaki sözde öne çıkan iki kişilik özelliğini yazınız.", 4, "Kararlılık, özgüven, vatanseverlik, ileri görüşlülük gibi özelliklerden ikisi (her biri 2 puan)."),
  ("b", "Zeynep'in kartındaki davranışın Mustafa Kemal'in hangi kişilik özelliğini gösterdiğini açıklayınız.", 5, "İnsan sevgisi, hoşgörü, saygı, alçakgönüllülük gibi bir özellik; yenilen düşman komutanına bile saygı göstermesi açıklanmalıdır."),
  ("c", "Defne'nin kartındaki sözün gerçekleşmesini sağlayan süreci kısaca açıklayınız.", 6, "Mustafa Kemal'in Anadolu'ya geçerek Millî Mücadele'yi başlatması, kazanılan zaferler ve Mudanya Ateşkesi'nden sonra İtilaf kuvvetlerinin İstanbul'u boşaltması doğrultusundaki yanıtlar doğru kabul edilir.")],
 "Mustafa Kemal kararlı bir komutan ve insan sevgisi taşıyan bir liderdir.", "a) Kararlılık, özgüven b) İnsan sevgisi c) Millî Mücadele, İstanbul'un boşaltılması",
 gorsel="gorseller/5.svg", cizim=cz("öğrenci kartları", "İki öğrenci kartı.")))

# 6 zaman 1914-1915 · orta
b, hh = G.zaman([("Kasım 1914", "Osmanlı Devleti I. Dünya Savaşı'na girdi."), ("Ocak 1915", "Mustafa Kemal 19. Tümen'i kurmakla görevlendirildi."),
                 ("18 Mart 1915", "İtilaf donanması Çanakkale Boğazı'nı geçemedi."), ("25 Nisan 1915", "?")], "Çanakkale'ye giden süreç", yil_w=130)
G.save(g / "6.svg", b, hh)
Y.append(M(6, "orta", "şema",
 "Yukarıdaki zaman şeridinde I. Dünya Savaşı'nın başlarında yaşanan bazı gelişmeler verilmiş, bir gelişme “?” ile boş bırakılmıştır.\n\nZaman şeridine ve bilgilerinize göre aşağıdaki soruları yanıtlayınız.",
 [("a", "“?” ile gösterilen gelişmeyi yazınız.", 4, "İtilaf Devletleri'nin Gelibolu Yarımadası'na (Arıburnu, Seddülbahir) çıkarma yapması; kara savaşlarının başlaması."),
  ("b", "18 Mart 1915'teki gelişmenin, İtilaf Devletleri'nin savaş planını nasıl değiştirdiğini açıklayınız.", 5, "Boğazı donanmayla geçemeyen İtilaf Devletleri'nin kara harekâtına karar vermesi, yarımadaya asker çıkararak boğazı karadan ele geçirmeyi planlaması doğrultusundaki yanıtlar doğru kabul edilir."),
  ("c", "Mustafa Kemal'in 25 Nisan 1915'te üst komutanlardan emir beklemeden birliğini harekete geçirmesini bir kişilik özelliğiyle ilişkilendiriniz.", 6, "İnisiyatif alma, sorumluluk, kararlılık, hızlı ve doğru karar verme, ileri görüşlülük gibi bir özellik ve kısa açıklaması.")],
 "Mustafa Kemal Çanakkale'de zamanında ve doğru kararlar almıştır.", "a) Gelibolu'ya çıkarma b) Kara harekâtı c) İnisiyatif alma",
 gorsel="gorseller/6.svg", cizim=cz("zaman şeridi", "Dört tarih, sonuncusu '?'.")))

# 7 eşleştir olay-özellik · kolay
b, hh = G.eslestir([("I", "Sakarya'da kaburgası kırıkken savaşı yönetmesi"), ("II", "Almanya'nın yenileceğini önceden söylemesi"), ("III", "Başkomutanlığı süreli kabul etmesi"), ("IV", "Büyük Taarruz'u gizlice hazırlaması")],
                   [("1", "Planlılık"), ("2", "Fedakârlık"), ("3", "İleri görüşlülük"), ("4", "Millî egemenliğe saygı")], "Olay", "Kişilik özelliği")
G.save(g / "7.svg", b, hh)
Y.append(M(7, "kolay", "şema",
 "Yukarıdaki şemada Mustafa Kemal'in askerlik hayatından bazı olaylar ile bu olaylarda öne çıkan kişilik özellikleri karışık olarak verilmiştir.\n\nŞemaya ve bilgilerinize göre aşağıdaki soruları yanıtlayınız.",
 [("a", "I, II, III ve IV numaralı olayları en uygun kişilik özelliğiyle eşleştiriniz.", 8, "I-2, II-3, III-4, IV-1 (her doğru eşleştirme 2 puan)."),
  ("b", "II numaralı olayın hangi yıl ve hangi gezi sırasında yaşandığını yazınız.", 3, "1917-1918; Veliaht Vahdettin ile yapılan Almanya gezisi."),
  ("c", "Mustafa Kemal'in Başkomutanlık yetkisini hangi kurumdan ve hangi koşulla aldığını açıklayınız.", 4, "Yetkiyi milletin temsilcisi olan TBMM'den Başkomutanlık Kanunu ile alması (2 puan) ve bu yetkinin üç ay gibi bir süreyle sınırlı tutulması (2 puan).")],
 "Mustafa Kemal'in askerlik hayatındaki olaylar kişilik özelliklerini yansıtır.", "a) I-2, II-3, III-4, IV-1 b) 1917, Almanya gezisi c) Yetki TBMM'den",
 gorsel="gorseller/7.svg", cizim=cz("eşleştirme şeması", "Dört olay, dört özellik karışık.")))

# 8 kavram kazanımlar · orta
b, hh = G.kavram("Askerlik hayatının Mustafa Kemal'e kazandırdıkları", ["Farklı bölgeleri ve toplumları tanıma", "Zor koşullarda hızlı karar verme", "Askerleriyle güçlü bağ kurma", "?"])
G.save(g / "8.svg", b, hh)
Y.append(M(8, "orta", "şema",
 "Yukarıdaki kavram haritasında askerlik hayatının Mustafa Kemal'e kazandırdığı bazı deneyimler verilmiş, biri “?” ile boş bırakılmıştır.\n\nKavram haritasına ve bilgilerinize göre aşağıdaki soruları yanıtlayınız.",
 [("a", "“?” ile gösterilen yere yazılabilecek bir deneyim yazınız.", 4, "Halkı ve orduyu örgütleme (teşkilatçılık), strateji geliştirme, farklı düşman ordularını tanıma, büyük birlikleri yönetme gibi yanıtlardan biri."),
  ("b", "“Zor koşullarda hızlı karar verme” deneyimini Mustafa Kemal'in askerlik hayatından bir olayla örneklendiriniz.", 5, "25 Nisan 1915'te emir beklemeden birliğini harekete geçirmesi, Kütahya-Eskişehir'den sonra orduyu Sakarya'nın doğusuna çekmesi gibi uyumlu bir olay."),
  ("c", "Bu deneyimlerden birinin Millî Mücadele'nin başarıya ulaşmasına katkısını açıklayınız.", 6, "Seçilen deneyimle uyumlu açıklama. Örnek: farklı bölgeleri tanıması halkı örgütlemesini kolaylaştırdı; askerleriyle bağı orduyu bir arada tuttu; hızlı karar vermesi kritik anlarda doğru adım atmasını sağladı.")],
 "Askerlik hayatındaki deneyimler Mustafa Kemal'in Millî Mücadele'deki başarısına temel olmuştur.", "a) Teşkilatçılık b) 25 Nisan 1915 c) Deneyim-Millî Mücadele ilişkisi",
 gorsel="gorseller/8.svg", cizim=cz("kavram haritası", "Merkez ve dört dal, biri '?'.")))

# 9 numaralı komutanlık özellikleri · zor
b, hh = G.numarali("Bir tarihçinin Mustafa Kemal'in komutanlığı hakkındaki değerlendirmeleri", [
    "Düşmanın amacını ve hareketlerini önceden kestirmeye çalışırdı.",
    "Kararlarını uygularken askerlerinin moralini her zaman gözetirdi.",
    "Yenilgiden sonra bile soğukkanlılığını korur, orduyu yeniden toparlardı."])
G.save(g / "9.svg", b, hh)
Y.append(M(9, "zor", "şema",
 "Yukarıdaki listede bir tarihçinin Mustafa Kemal'in komutanlığı hakkındaki üç değerlendirmesi verilmiştir.\n\nListeye ve bilgilerinize göre aşağıdaki soruları yanıtlayınız.",
 [("a", "1 numaralı değerlendirmeyi destekleyen bir olayı Mustafa Kemal'in askerlik hayatından örnek veriniz.", 5, "Çanakkale'de düşmanın Arıburnu-Kabatepe'ye çıkacağını öngörmesi, Almanya'nın savaşı kaybedeceğini önceden görmesi gibi uyumlu bir olay."),
  ("b", "3 numaralı değerlendirmeyi destekleyen bir olayı açıklayınız.", 6, "1918'de Suriye Cephesi'nde çöken orduyu toparlayıp Halep'in kuzeyinde yeni bir hat kurması ya da 1921'de Kütahya-Eskişehir yenilgisinden sonra orduyu Sakarya'nın doğusuna çekip yeniden düzenlemesi gibi uyumlu bir olay ve açıklaması."),
  ("c", "2 numaralı değerlendirmede anlatılan tutumun bir komutan için neden önemli olduğunu yorumlayınız.", 6, "Morali yüksek askerlerin zor koşullara daha iyi dayanması, komutana güvenmesi ve emirleri inançla uygulaması; ordunun direnç gücünün artması doğrultusundaki yanıtlar doğru kabul edilir.")],
 "Mustafa Kemal öngörülü, askerini gözeten ve soğukkanlı bir komutandır.", "a) Kabatepe-Arıburnu öngörüsü b) Halep ya da Sakarya'ya çekilme c) Moral ve güven",
 gorsel="gorseller/9.svg", cizim=cz("numaralı liste", "Üç değerlendirme.")))

# 10 tablo · orta
Y.append(M(10, "orta", "tablo",
 "Aşağıdaki tabloda Mustafa Kemal'in askerlik hayatından bazı olaylar verilmiş, bazı bölümler boş bırakılmıştır.\n\nTabloya ve bilgilerinize göre aşağıdaki soruları yanıtlayınız.",
 [("a", "Tablodaki (A) ile gösterilen yeri doldurunuz.", 4, "1922 (Büyük Taarruz / Başkomutanlık Meydan Muharebesi)."),
  ("b", "Tablodaki (B) ile gösterilen olayı yazınız.", 5, "Tobruk Muharebesi'nde İtalyanlara karşı başarı kazanması ya da Trablusgarp'a gönüllü olarak gitmesi gibi 1911 yılına ait uygun bir olay."),
  ("c", "Tablodaki (C) ile gösterilen kişilik özelliğini yazınız ve seçiminizi açıklayınız.", 6, "Soğukkanlılık, cesaret gibi bir özellik (2 puan); göğsüne şarapnel isabet etmesine rağmen paniğe kapılmadan savaşı yönetmeye devam etmesi (4 puan).")],
 "Mustafa Kemal'in askerlik hayatındaki olaylar kişilik özellikleriyle ilişkilidir.", "a) 1922 b) Tobruk c) Soğukkanlılık",
 tablo=dict(baslik=["Yıl", "Olay", "Öne çıkan kişilik özelliği"],
            satirlar=[["1911", "(B)", "Vatanseverlik"], ["1915", "Conkbayırı'nda göğsüne isabet eden şarapnel parçası cebindeki saate çarptı, o savaşı yönetmeyi sürdürdü.", "(C)"],
                      ["(A)", "Başkomutan olarak taarruzu Kocatepe'den bizzat yönetti.", "Liderlik"]])))

# 11 metin 57. Alay · zor
Y.append(M(11, "zor", "metin",
 "25 Nisan 1915'te Arıburnu'nda düşmanın ilerleyişini durdurmak için Mustafa Kemal, 57. Alay'a “Ben size taarruzu emretmiyorum, ölmeyi emrediyorum.” diyerek saldırı emri verdi. Alayın askerlerinin neredeyse tamamı bu çarpışmalarda şehit oldu. Ancak onların direnişi, yeni birliklerin bölgeye ulaşmasına zaman kazandırdı. Bugün Türk Silahlı Kuvvetleri'nde 57. Alay'ın adı, bu fedakârlığın anısına başka bir alaya verilmemektedir.\n\nMetne ve bilgilerinize göre aşağıdaki soruları yanıtlayınız.",
 [("a", "Metinde Mustafa Kemal'in verdiği emrin amacını açıklayınız.", 5, "Düşmanın tepelere ulaşmasını engellemek, yeni birlikler gelene kadar zaman kazanmak doğrultusundaki yanıtlar doğru kabul edilir."),
  ("b", "Bu emri veren komutanın ve emri yerine getiren askerlerin ortak bir özelliğini yazınız ve açıklayınız.", 6, "Vatanseverlik, fedakârlık, kararlılık gibi bir özellik; vatan için canlarını ortaya koymaları açıklanmalıdır."),
  ("c", "57. Alay'ın adının başka bir alaya verilmemesinin hangi değeri yansıttığını yorumlayınız.", 6, "Şehitlere vefa, saygı ve minnet; fedakârlığın unutulmaması ve gelecek kuşaklara aktarılması doğrultusundaki yanıtlar doğru kabul edilir.")],
 "Çanakkale'de komutan ve askerler vatan için büyük fedakârlık göstermiştir.", "a) Zaman kazanmak b) Fedakârlık c) Vefa ve saygı"))

# 12 metin İnönü telgrafı · orta
Y.append(M(12, "orta", "metin",
 "1921 yılının Mart ayı sonunda Batı Cephesi'nde kazanılan bir zaferin ardından TBMM Başkanı Mustafa Kemal, 1 Nisan 1921'de cephe komutanı İsmet Bey'e bir telgraf gönderdi. Telgrafta şu ifadeler yer alıyordu: “Siz orada yalnız düşmanı değil, milletin makûs talihini de yendiniz.”\n\nMetne ve bilgilerinize göre aşağıdaki soruları yanıtlayınız.",
 [("a", "Telgrafın hangi zaferden sonra gönderildiğini yazınız.", 3, "II. İnönü Muharebesi."),
  ("b", "Mustafa Kemal'in bu telgrafı göndermesini onun bir kişilik özelliğiyle ilişkilendiriniz.", 6, "Başarıyı takdir etme, vefa, liderlik, çalışma arkadaşlarına değer verme gibi bir özellik ve kısa açıklaması."),
  ("c", "“Milletin makûs talihi” ifadesiyle neyin anlatılmak istendiğini açıklayınız.", 6, "Osmanlı Devleti'nin son dönemde art arda yenilgiler alması, toprak kaybetmesi ve milletin kötü gidişe alışmış olması; bu zaferle bu gidişin tersine dönmeye başlaması doğrultusundaki yanıtlar doğru kabul edilir.")],
 "Mustafa Kemal başarıyı takdir eden, millete umut veren bir liderdir.", "a) II. İnönü b) Takdir etme, vefa c) Art arda yenilgiler"))

# 13 metin günlük · kolay
Y.append(M(13, "kolay", "metin",
 "Defne'nin günlüğünden:\n“Bugün ailemle Çanakkale Şehitler Abidesi'ni ziyaret ettik. Rehberimiz, Mustafa Kemal'in Çanakkale'de askerleriyle aynı siperlerde kaldığını, zor anlarda onlara moral verdiğini anlattı. Şehitlikte dolaşırken bu topraklar için canını veren insanları düşündüm. Ben de ülkem için elimden gelenin en iyisini yapmak istiyorum.”\n\nGünlüğe göre aşağıdaki soruları yanıtlayınız.",
 [("a", "Rehberin anlattıklarından Mustafa Kemal'in hangi kişilik özelliğinin çıkarılabileceğini yazınız.", 4, "Liderlik, fedakârlık, askerlerine değer verme, örnek olma gibi bir özellik."),
  ("b", "Defne'nin günlüğünde öne çıkan değeri yazınız.", 4, "Vatanseverlik, şehitlere saygı, minnet, sorumluluk gibi bir değer."),
  ("c", "Defne'nin “ülkem için elimden gelenin en iyisini yapmak istiyorum” düşüncesini gerçekleştirmek için bir öğrenci olarak neler yapabileceğini iki örnekle açıklayınız.", 6, "Derslerine düzenli çalışmak, kurallara uymak, çevreyi korumak, gönüllü çalışmalara katılmak, kültürel değerlere sahip çıkmak gibi uygun iki örnek (her biri 3 puan).")],
 "Mustafa Kemal'in Çanakkale'deki tutumu gençlere örnek olmaktadır.", "a) Liderlik, fedakârlık b) Vatanseverlik c) Ders çalışma, kurallara uyma"))

oyss_yaz(KL, *KZ, "C", Y)
