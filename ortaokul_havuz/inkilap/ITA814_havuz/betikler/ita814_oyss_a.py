import sys, os; sys.path.insert(0, "/home/claude/fw/standart/araclar"); sys.path.insert(0, "/mnt/project-files/gorseller/inkilap/8")
from oyss import *
import gkit as G
import ink_ortak as I
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
KL = "8_ITA814_Yazili"; g = KOK / KL / "gorseller"; g.mkdir(parents=True, exist_ok=True)
def kay(s, n): s.kaydet(str(g / str(n)), png_genislik=1600); return f"gorseller/{n}.png"
Y = []
KZ = ("İTA.8.1.4", "Mustafa Kemal'in Askerlik Hayatı ve Kişilik Özellikleri")

# 1 kavram kişilik · kolay
b, hh = G.kavram("Mustafa Kemal'in kişilik özellikleri", ["Vatanseverlik", "Liderlik", "İleri görüşlülük", "Kararlılık"])
G.save(g / "1.svg", b, hh)
Y.append(M(1, "kolay", "şema",
 "Yukarıdaki kavram haritasında Mustafa Kemal'in bazı kişilik özellikleri verilmiştir. Bu özellikler onun askerlik hayatındaki pek çok olayda açıkça görülmüştür.\n\nKavram haritasına ve bilgilerinize göre aşağıdaki soruları yanıtlayınız.",
 [("a", "Mustafa Kemal'in kavram haritasında yer almayan iki kişilik özelliğini yazınız.", 4, "Cesaret, soğukkanlılık, fedakârlık, disiplin, sorumluluk, açık sözlülük, öngörü, akılcılık gibi özelliklerden ikisi (her biri 2 puan)."),
  ("b", "Kavram haritasındaki özelliklerden birini seçerek Mustafa Kemal'in askerlik hayatından bir olayla örneklendiriniz.", 6, "Seçilen özellikle uyumlu bir olay yazılmalıdır. Örnek: Çanakkale'de düşmanı durdurması (vatanseverlik, liderlik), Almanya'nın savaşı kaybedeceğini öngörmesi (ileri görüşlülük), Mondros'tan sonra işgallere karşı çıkması (kararlılık) gibi."),
  ("c", "Bir komutanın liderlik özelliğinin savaşın sonucuna etkisini açıklayınız.", 5, "Liderin askerlere güven ve moral vermesi, doğru ve hızlı karar alarak birlikleri yönetmesi, zor anlarda askerleri bir arada tutması doğrultusundaki yanıtlar doğru kabul edilir.")],
 "Mustafa Kemal'in kişilik özellikleri askerlik hayatındaki olaylarda ortaya çıkmıştır.", "a) Cesaret, fedakârlık b) Özellik-olay örneği c) Moral, doğru karar",
 gorsel="gorseller/1.svg", cizim=cz("kavram haritası", "Merkez ve dört kişilik özelliği.")))

# 2 harita cepheler · orta
h = I.Harita((24.5, 31.5, 45.0, 43.0), 1600).kara()
for (lo, la), r in (((26.40, 40.25), "I"), ((42.11, 38.40), "II"), ((37.16, 36.20), "III")):
    x, y = h.xy(lo, la); h.ham(I.halka_yazi(x, y, r, r=70, fs=54))
s = h.sahne(0)
Y.append(M(2, "orta", "resim",
 "Yukarıdaki haritada Mustafa Kemal'in I. Dünya Savaşı sırasında görev yaptığı üç cepheden birer bölge I, II ve III numaralarla gösterilmiştir.\n\nHaritaya ve bilgilerinize göre aşağıdaki soruları yanıtlayınız.",
 [("a", "I, II ve III numaralı cephelerin adlarını ve Mustafa Kemal'in bu cephelerde savaştığı devletlerden birer tanesini yazınız.", 6, "I - Çanakkale Cephesi, İngiltere/Fransa (veya İtilaf Devletleri); II - Kafkas Cephesi, Rusya; III - Suriye-Filistin Cephesi, İngiltere (her cephe 2 puan)."),
  ("b", "Mondros Ateşkesi imzalandığında Mustafa Kemal'in görev yaptığı cepheyi numarasıyla yazınız.", 3, "III (Suriye-Filistin Cephesi)."),
  ("c", "Mustafa Kemal'in II numaralı cephede kazandığı başarının, bu cephedeki genel durum düşünüldüğünde önemini yorumlayınız.", 6, "Sarıkamış'taki ağır yenilgiden sonra Rusların doğuda ilerlediği bir dönemde Muş ve Bitlis'i geri alması, cephede kazanılan az sayıdaki başarıdan biri olması, ordunun ve halkın moralini yükseltmesi doğrultusundaki yanıtlar doğru kabul edilir.")],
 "Mustafa Kemal I. Dünya Savaşı'nda farklı cephelerde görev yapmış ve başarılar kazanmıştır.", "a) I Çanakkale, II Kafkas, III Suriye-Filistin b) III c) Sarıkamış sonrası moral",
 gorsel=kay(s, 2), cizim=cz("harita", "Anadolu ve çevresi kara haritası; Gelibolu I, Bitlis II, Halep III halkaları.", "Claude (vektorkit harita)", "Haritada yer ve cephe adı yazılı değil.")))

# 3 grafik rütbe · orta
yil = [1902, 1905, 1907, 1911, 1914, 1915, 1916]
rut = ["Teğmen", "Kurmay yüzbaşı", "Kolağası", "Binbaşı", "Yarbay", "Albay", "Tuğgeneral (Paşa)"]
fig, ax = plt.subplots(figsize=(6.2, 3.6), dpi=300)
ax.step(yil + [1918], list(range(7)) + [6], where="post", color="#4f6fa5", lw=2.2)
ax.plot(yil, range(7), "o", color="#c0504d", ms=6)
ax.set_yticks(range(7)); ax.set_yticklabels(rut, fontsize=10); ax.set_xticks(yil); ax.tick_params(axis="x", labelsize=9, rotation=55)
ax.set_xlim(1901, 1918); ax.grid(axis="y", alpha=.3); [ax.spines[k].set_visible(False) for k in ("top", "right")]
ax.set_title("Mustafa Kemal'in rütbe yükselişi (1902-1916)", fontsize=12)
fig.savefig(g / "3.png", bbox_inches="tight"); plt.close(fig)
Y.append(M(3, "orta", "grafik",
 "Yukarıdaki grafikte Mustafa Kemal'in 1902-1916 yılları arasında aldığı rütbeler ve bu rütbeleri aldığı yıllar gösterilmiştir.\n\nGrafiğe ve bilgilerinize göre aşağıdaki soruları yanıtlayınız.",
 [("a", "Grafiğe göre Mustafa Kemal'in en kısa aralıklarla art arda rütbe aldığı dönemi yazınız ve bu dönemde katıldığı bir savaşı belirtiniz.", 5, "1914-1916 (2 puan); Çanakkale Savaşları ya da Kafkas Cephesi (3 puan)."),
  ("b", "Mustafa Kemal'in rütbelerinin çoğunu savaş yıllarında almasını iki kişilik özelliğiyle ilişkilendiriniz.", 6, "Cesaret, liderlik, askerî deha, kararlılık, sorumluluk gibi özelliklerden ikisi; savaş alanında gösterdiği başarıların rütbe almasını sağladığı açıklanmalıdır (her özellik 3 puan)."),
  ("c", "Mustafa Kemal'in 35 yaşında paşa olmasının, Millî Mücadele'yi başlatırken ona sağladığı avantajı yorumlayınız.", 6, "Orduda saygın ve tanınmış bir komutan olması, komutanların ve halkın ona güvenmesi, emir verebilecek bir konumda bulunması doğrultusundaki yanıtlar doğru kabul edilir.")],
 "Mustafa Kemal savaş alanındaki başarılarıyla hızla yükselmiştir.", "a) 1914-1916; Çanakkale b) Cesaret, liderlik c) Saygınlık ve güven",
 gorsel="gorseller/3.png", cizim=cz("basamak grafik", "Yıllara göre yedi rütbe.", "matplotlib")))

# 4 kartlar yorum · kolay
b, hh = G.kartlar([("Emre", "1917'deki Almanya gezisinde cepheleri inceleyen Mustafa Kemal, Almanya'nın savaşı kaybedeceğini söyledi. Bu, onun ileri görüşlülüğünü gösterir.", 2),
                   ("Elif", "Bir savaşta göğsüne isabet eden şarapnel parçası cebindeki saate çarptı. Mustafa Kemal bunu askerlerine belli etmeden savaşı yönetti. Bu, onun soğukkanlılığını gösterir.", 1),
                   ("Ali", "25 Nisan 1915'te düşman karaya çıkınca Mustafa Kemal emir beklemeden birliğini düşmanın üzerine gönderdi. Bu, onun kararsızlığını gösterir.", 0)])
G.save(g / "4.svg", b, hh)
Y.append(M(4, "kolay", "şema",
 "Öğrenciler, Mustafa Kemal'in askerlik hayatından birer olay seçmiş ve bu olayı onun bir kişilik özelliğiyle ilişkilendirmiştir.\n\nKartlara ve bilgilerinize göre aşağıdaki soruları yanıtlayınız.",
 [("a", "Hangi öğrencinin yaptığı ilişkilendirmenin yanlış olduğunu yazınız ve bu olayın gösterdiği doğru kişilik özelliğini belirtiniz.", 5, "Ali (2 puan); kararlılık, inisiyatif alma, sorumluluk, cesaret, hızlı karar verme gibi özelliklerden biri (3 puan)."),
  ("b", "Emre'nin kartındaki öngörünün Osmanlı Devleti açısından neden önemli olduğunu açıklayınız.", 5, "Osmanlı'nın Almanya ile müttefik olması, Almanya yenilirse Osmanlı'nın da yenilmiş sayılacağı, bu öngörünün savaş politikasının gözden geçirilmesi gerektiğini göstermesi doğrultusundaki yanıtlar doğru kabul edilir."),
  ("c", "Elif'in kartında anlatılan davranışın askerler üzerindeki etkisini yorumlayınız.", 5, "Komutanın paniğe kapılmaması askerlerin moralini korur, onlara güven verir, birliklerin düzenini bozmaz doğrultusundaki yanıtlar doğru kabul edilir.")],
 "Mustafa Kemal'in askerlik hayatındaki olaylar onun kişilik özelliklerini yansıtır.", "a) Ali; kararlılık b) Müttefik yenilirse Osmanlı da yenilir c) Moral ve güven",
 gorsel="gorseller/4.svg", cizim=cz("öğrenci kartları", "Üç öğrenci kartı.", sizdirma="Ali'nin kartındaki yanlış özellik kasıtlıdır.")))

# 5 akış Mondros-Samsun · orta
b, hh = G.akis(["30 Ekim 1918: Mondros Ateşkesi imzalandı.", "Kasım 1918: Mustafa Kemal'in komutasındaki ordu grubu dağıtıldı; Mustafa Kemal İstanbul'a döndü.",
                "Nisan 1919: Mustafa Kemal 9. Ordu Müfettişi olarak atandı.", "?"], "Mondros'tan Millî Mücadele'ye")
G.save(g / "5.svg", b, hh)
Y.append(M(5, "orta", "şema",
 "Yukarıdaki akış şemasında Mondros Ateşkesi'nden sonra Mustafa Kemal'in askerlik hayatıyla ilgili bazı gelişmeler sıralanmış, son gelişme “?” ile boş bırakılmıştır.\n\nAkış şemasına ve bilgilerinize göre aşağıdaki soruları yanıtlayınız.",
 [("a", "“?” ile gösterilen ve Mustafa Kemal'in Anadolu'ya geçişini gösteren gelişmeyi tarihiyle birlikte yazınız.", 4, "19 Mayıs 1919'da Samsun'a çıkması (tarih 2, olay 2 puan)."),
  ("b", "Mustafa Kemal'in İstanbul'da bulunduğu süre içinde yaptığı gözlemlerin, onun Anadolu'ya geçme kararına etkisini açıklayınız.", 6, "İstanbul'daki işgalleri, İtilaf donanmasını ve hükûmetin teslimiyetçi tutumunu görmesi; kurtuluşun İstanbul'dan değil Anadolu'dan, milletin gücüyle sağlanabileceğine inanması doğrultusundaki yanıtlar doğru kabul edilir."),
  ("c", "Mustafa Kemal'in 9. Ordu Müfettişliği görevini kabul etmesini onun bir kişilik özelliğiyle ilişkilendiriniz.", 5, "Fırsatları değerlendirme, ileri görüşlülük, planlı olma gibi bir özellik; görevin ona geniş yetkilerle Anadolu'ya geçme imkânı verdiği açıklanmalıdır.")],
 "Mustafa Kemal Mondros sonrası gelişmeleri değerlendirerek Anadolu'ya geçmiştir.", "a) 19 Mayıs 1919 Samsun b) İşgaller, teslimiyetçi hükûmet c) Fırsatı değerlendirme",
 gorsel="gorseller/5.svg", cizim=cz("akış şeması", "Dört adım, son adım '?'.")))

# 6 numaralı sözler · orta
b, hh = G.numarali("Mustafa Kemal'in askerlik hayatıyla ilgili bazı sözleri", [
    "“Ben size taarruzu emretmiyorum, ölmeyi emrediyorum. Biz ölünceye kadar geçecek zaman zarfında yerimize başka kuvvetler ve kumandanlar kaim olabilir.”",
    "“Zafer, ‘Zafer benimdir!’ diyebilenindir. Başarı, ‘Başaracağım!’ diye başlayanın ve ‘Başardım!’ diyebilenindir.”",
    "“Hattı müdafaa yoktur, sathı müdafaa vardır. O satıh bütün vatandır.”"])
G.save(g / "6.svg", b, hh)
Y.append(M(6, "orta", "şema",
 "Yukarıdaki listede Mustafa Kemal'in askerlik hayatıyla ilgili üç sözü verilmiştir.\n\nListeye ve bilgilerinize göre aşağıdaki soruları yanıtlayınız.",
 [("a", "1 numaralı sözün hangi savaşta söylendiğini ve bu sözde öne çıkan kişilik özelliğini yazınız.", 5, "Çanakkale Savaşları (Arıburnu, 1915) (2 puan); vatanseverlik, fedakârlık, kararlılık gibi bir özellik (3 puan)."),
  ("b", "2 numaralı sözde vurgulanan kişilik özelliğini yazınız ve bu özelliği Mustafa Kemal'in askerlik hayatından bir olayla örneklendiriniz.", 6, "Özgüven, azim, kararlılık gibi bir özellik (2 puan); uyumlu bir olay örneği (4 puan)."),
  ("c", "3 numaralı sözün askerlik açısından neden yeni bir anlayış olduğunu açıklayınız.", 5, "Savunmanın tek bir çizgiye bağlı kalmaması, çizgi kırılsa bile bütün vatan toprağının savunulması ve ordunun direnişi sürdürmesi; esnek ve gerçekçi bir savunma anlayışı getirmesi doğrultusundaki yanıtlar doğru kabul edilir.")],
 "Mustafa Kemal'in sözleri onun askerî dehasını ve kişiliğini yansıtır.", "a) Çanakkale; fedakârlık b) Özgüven + olay c) Bütün vatanın savunulması",
 gorsel="gorseller/6.svg", cizim=cz("numaralı liste", "Üç söz.")))

# 7 venn Arıburnu-Anafartalar · zor
b, hh = G.venn("Arıburnu", "Anafartalar", ["Nisan 1915", "19. Tümen", "Komutanı"], ["?"], ["Ağustos 1915", "Grup", "Komutanı"])
G.save(g / "7.svg", b, hh)
Y.append(M(7, "zor", "şema",
 "Yukarıdaki şemada Mustafa Kemal'in katıldığı iki muharebe ve bu muharebelerdeki görevleri verilmiş, ortak alan “?” ile boş bırakılmıştır.\n\nŞemaya ve bilgilerinize göre aşağıdaki soruları yanıtlayınız.",
 [("a", "“?” ile gösterilen ortak alana yazılabilecek bir özellik yazınız.", 4, "Çanakkale Kara Savaşları kapsamında olması, İtilaf Devletleri'ne karşı yapılması, Mustafa Kemal'in komutasında başarı kazanılması gibi yanıtlardan biri."),
  ("b", "Mustafa Kemal'in yaklaşık dört ay içinde tümen komutanlığından grup komutanlığına getirilmesinin neyi gösterdiğini açıklayınız.", 6, "Gösterdiği başarılar nedeniyle üst komutanların ona güvenmesi, daha büyük birlikleri yönetebilecek bir lider olarak görülmesi doğrultusundaki yanıtlar doğru kabul edilir."),
  ("c", "İtilaf Devletleri'nin Çanakkale'yi geçememesinin Rusya ve I. Dünya Savaşı'nın süresi üzerindeki etkisini yorumlayınız.", 8, "Rusya'ya yardım ulaştırılamaması, Rusya'nın savaştan çekilmesine giden süreci (Bolşevik İhtilali) hızlandırması, savaşın uzaması doğrultusundaki yanıtlar doğru kabul edilir.")],
 "Çanakkale'deki başarılar Mustafa Kemal'in yükselişini ve savaşın seyrini etkilemiştir.", "a) Çanakkale, İtilaf'a karşı b) Güven, liderlik c) Rusya'ya yardım gitmedi, savaş uzadı",
 gorsel="gorseller/7.svg", cizim=cz("Venn şeması", "İki muharebe, ortak alan '?'.")))

# 8 kavram 1918 sonbaharı · zor
b, hh = G.kavram("Mustafa Kemal (Ekim-Kasım 1918)", ["Geri çekilen orduyu toplayıp yeni bir savunma hattı kurdu.",
                 "Ateşkes metninin bazı maddeleri konusunda hükûmeti uyardı.",
                 "İskenderun'un İngilizlere teslim edilmesine karşı çıktı."])
G.save(g / "8.svg", b, hh)
Y.append(M(8, "zor", "şema",
 "Yukarıdaki kavram haritasında I. Dünya Savaşı'nın son günlerinde ve hemen sonrasında Mustafa Kemal'in bazı tutumları verilmiştir.\n\nKavram haritasına ve bilgilerinize göre aşağıdaki soruları yanıtlayınız.",
 [("a", "Şemadaki tutumlarından hareketle Mustafa Kemal'in iki kişilik özelliğini yazınız.", 4, "Vatanseverlik, ileri görüşlülük, kararlılık, sorumluluk, açık sözlülük gibi özelliklerden ikisi (her biri 2 puan)."),
  ("b", "Mustafa Kemal'in hükûmeti uyardığı ateşkes maddelerinden birini yazınız ve bu maddenin neden tehlikeli olduğunu açıklayınız.", 6, "İtilaf Devletleri'nin güvenliklerini tehdit eden bir durum olursa herhangi bir stratejik yeri işgal edebileceği maddesi (7. madde) gibi bir örnek; bu ifadelerin her yerin işgaline bahane yapılabileceği açıklanmalıdır."),
  ("c", "Mustafa Kemal'in bu dönemde hükûmetten farklı bir tutum sergilemesini, onun Millî Mücadele'yi başlatmasıyla ilişkilendirerek yorumlayınız.", 8, "Hükûmetin işgallere karşı koymadığını görmesi, vatanın kurtuluşu için hükûmete bağlı kalmadan milletin gücüyle harekete geçmek gerektiği düşüncesine ulaşması doğrultusundaki yanıtlar doğru kabul edilir.")],
 "Mustafa Kemal Mondros'un tehlikelerini erkenden görmüş ve işgallere karşı çıkmıştır.", "a) İleri görüşlülük, kararlılık b) 7. madde; işgale bahane c) Milletin gücüyle kurtuluş",
 gorsel="gorseller/8.svg", cizim=cz("kavram haritası", "Merkez ve üç tutum.")))

# 9 zaman 1916-1917 · orta
b, hh = G.zaman([("1916 başı", "16. Kolordu Komutanı olarak Kafkas Cephesi'ne atandı."), ("Ağustos 1916", "Muş ve Bitlis Ruslardan geri alındı."),
                 ("Temmuz 1917", "Suriye'deki 7. Ordu Komutanlığına atandı."), ("Ekim 1917", "7. Ordu Komutanlığından istifa etti.")], "Mustafa Kemal (1916-1917)", yil_w=120)
G.save(g / "9.svg", b, hh)
Y.append(M(9, "orta", "şema",
 "Yukarıdaki zaman şeridinde Mustafa Kemal'in 1916-1917 yıllarındaki askerlik hayatına ait bazı gelişmeler verilmiştir.\n\nZaman şeridine ve bilgilerinize göre aşağıdaki soruları yanıtlayınız.",
 [("a", "Mustafa Kemal'in Ekim 1917'de görevinden istifa etmesinin nedenini yazınız.", 4, "Bağlı olduğu Yıldırım Orduları Grubu'nun Alman komutanı (Falkenhayn) ile görüş ayrılığına düşmesi; Alman komutanın planlarının Türk ordusunun ve ülkenin çıkarlarına uygun olmadığını düşünmesi."),
  ("b", "Mustafa Kemal'in kısa süre içinde farklı cephelere gönderilmesinin nedenini yorumlayınız.", 5, "Başarılı ve güvenilir bir komutan olması, ordunun zor durumdaki cephelerde onun gibi komutanlara ihtiyaç duyması doğrultusundaki yanıtlar doğru kabul edilir."),
  ("c", "Mustafa Kemal'in bu istifa kararını onun kişilik özellikleriyle ilişkilendiriniz.", 6, "Türk askerinin ve ülke çıkarlarının yabancı bir komutanın planları uğruna harcanmasına karşı çıkması; vatanseverlik, bağımsız düşünce, açık sözlülük, ilkelerinden ödün vermeme gibi özellikler doğrultusundaki yanıtlar doğru kabul edilir.")],
 "Mustafa Kemal farklı cephelerde görev yapmış, ülke çıkarlarını her şeyin üstünde tutmuştur.", "a) Alman komutanla görüş ayrılığı b) Başarılı komutan c) Vatanseverlik, bağımsız düşünce",
 gorsel="gorseller/9.svg", cizim=cz("zaman şeridi", "Dört tarih.")))

# 10 metin Anzak · kolay
Y.append(M(10, "kolay", "metin",
 "Mustafa Kemal, 1934 yılında Avustralya, Yeni Zelanda ve İngiltere'den Türkiye'ye gelen ziyaretçiler için şu sözleri yazmıştır:\n\n“Bu memleketin topraklarında kanlarını döken kahramanlar! Burada dost bir vatanın toprağındasınız. Huzur ve sükûn içinde uyuyunuz. Sizler Mehmetçiklerle yan yana, koyun koyunasınız. Uzak diyarlardan evlatlarını harbe gönderen analar! Göz yaşlarınızı dindiriniz. Evlatlarınız bizim bağrımızdadır. Huzur içindedirler ve huzur içinde uyuyacaklardır.”\n\nMetne göre aşağıdaki soruları yanıtlayınız.",
 [("a", "Mustafa Kemal'in bu sözlerle hangi savaşta hayatını kaybeden yabancı askerlere seslendiğini yazınız.", 3, "Çanakkale Savaşları."),
  ("b", "Bu sözlerde öne çıkan iki kişilik özelliğini yazınız.", 6, "İnsan sevgisi, hoşgörü, barışseverlik, merhamet, saygı gibi özelliklerden ikisi (her biri 3 puan)."),
  ("c", "Bir zamanlar karşısında savaştığı askerlere bu şekilde seslenmesini Atatürk'ün dış politika anlayışıyla ilişkilendiriniz.", 6, "“Yurtta sulh, cihanda sulh” ilkesi; geçmişteki düşmanlıkları geride bırakarak barış ve dostluk içinde yaşama isteği doğrultusundaki yanıtlar doğru kabul edilir.")],
 "Mustafa Kemal savaşta kararlı bir komutan, barışta insan sevgisiyle dolu bir liderdir.", "a) Çanakkale b) İnsan sevgisi, barışseverlik c) Yurtta sulh, cihanda sulh"))

# 11 metin Karlsbad · zor
Y.append(M(11, "zor", "metin",
 "Mustafa Kemal, 1918 yazında böbrek rahatsızlığı nedeniyle Viyana ve Karlsbad'da tedavi gördü. Bu sırada tuttuğu notlarda kadınların toplumdaki yeri, eğitim ve dil gibi konulardaki düşüncelerine yer verdi. Tedavisi tamamlanmadan İstanbul'a döndü ve kısa süre sonra yeniden Suriye Cephesi'ndeki 7. Ordu'nun komutanlığına atandı. Sağlığı tam olarak düzelmemesine rağmen hiç vakit kaybetmeden cepheye gitti.\n\nMetne ve bilgilerinize göre aşağıdaki soruları yanıtlayınız.",
 [("a", "Mustafa Kemal'in sağlığı düzelmeden cepheye gitmesini bir kişilik özelliğiyle ilişkilendiriniz.", 4, "Fedakârlık, görev bilinci, sorumluluk, vatanseverlik gibi bir özellik ve kısa açıklaması."),
  ("b", "Tedavi sırasında tuttuğu notlarda toplumsal konulara yer vermesinin, onun hangi yönünü gösterdiğini açıklayınız.", 6, "Yalnızca askerlikle değil toplumun sorunlarıyla da ilgilenmesi, ileri görüşlü ve yenilikçi olması, ilerideki inkılapları önceden düşünmeye başlaması doğrultusundaki yanıtlar doğru kabul edilir."),
  ("c", "Bu notlardaki düşüncelerden birinin Cumhuriyet döneminde hayata geçirildiği bir uygulamayı yazınız.", 6, "Kadınlara seçme ve seçilme hakkı tanınması, Medeni Kanun ile kadın-erkek eşitliği, Tevhid-i Tedrisat Kanunu, Harf İnkılabı, Türk Dil Kurumu'nun kurulması gibi uygulamalardan biri.")],
 "Mustafa Kemal askerlik görevini her şeyin önünde tutmuş, toplumun geleceğini de düşünmüştür.", "a) Görev bilinci b) Yenilikçi, ileri görüşlü c) Kadın hakları, eğitim, dil inkılapları"))

# 12 metin Gelibolu öngörü · zor
Y.append(M(12, "zor", "metin",
 "Mustafa Kemal, Balkan Savaşları sırasında (1912-1913) Bolayır'daki kolorduda görev yaptığı için Gelibolu Yarımadası'nı yakından tanıma fırsatı buldu. 1915 yılının başında yarımadanın savunmasıyla görevli Alman komutan Liman von Sanders, düşmanın büyük ölçüde Saros Körfezi'ne çıkacağını düşünüyordu. Mustafa Kemal ise asıl tehlikenin Kabatepe-Arıburnu bölgesinde olduğunu ileri sürdü. 25 Nisan 1915'te düşman Arıburnu'na çıkarma yaptı.\n\nMetne ve bilgilerinize göre aşağıdaki soruları yanıtlayınız.",
 [("a", "Balkan Savaşları'ndaki görevinin Mustafa Kemal'e Çanakkale Savaşları'nda nasıl bir katkı sağladığını açıklayınız.", 5, "Yarımadanın coğrafyasını, arazisini ve çıkarma yapılabilecek yerleri önceden tanıması; doğru değerlendirme yapabilmesi doğrultusundaki yanıtlar doğru kabul edilir."),
  ("b", "Metindeki olayı Mustafa Kemal'in iki kişilik özelliğiyle ilişkilendiriniz.", 6, "İleri görüşlülük (öngörü), özgüven, araştırmacılık, akılcılık, gözlem gücü gibi özelliklerden ikisi; çıkarmanın onun tahmin ettiği yere yapılması örnek gösterilmelidir (her özellik 3 puan)."),
  ("c", "İtilaf Devletleri'nin Gelibolu Yarımadası'na çıkarma yapmakla ulaşmak istediği amacı açıklayınız.", 7, "Boğazları kara yoluyla ele geçirmek, İstanbul'u alarak Osmanlı Devleti'ni savaş dışı bırakmak, müttefikleri Rusya ile bağlantı kurmak doğrultusundaki yanıtlar doğru kabul edilir.")],
 "Mustafa Kemal deneyimine dayanarak düşmanın çıkarma yerini doğru tahmin etmiştir.", "a) Yarımadayı tanıma b) İleri görüşlülük, özgüven c) Boğazları ve İstanbul'u ele geçirmek"))

# 13 eşleştir savaş-düşman · kolay
b, hh = G.eslestir([("I", "Trablusgarp Savaşı"), ("II", "Balkan Savaşları"), ("III", "Çanakkale Savaşları"), ("IV", "Kafkas Cephesi")],
                   [("1", "Rusya"), ("2", "İtalya"), ("3", "İngiltere ve Fransa"), ("4", "Balkan devletleri")], "Savaş", "Karşı devlet")
G.save(g / "13.svg", b, hh)
Y.append(M(13, "kolay", "şema",
 "Yukarıdaki şemada Mustafa Kemal'in katıldığı bazı savaşlar ile Osmanlı Devleti'nin bu savaşlarda karşı karşıya geldiği devletler karışık olarak verilmiştir.\n\nŞemaya ve bilgilerinize göre aşağıdaki soruları yanıtlayınız.",
 [("a", "I, II, III ve IV numaralı savaşları karşı devletlerle eşleştiriniz.", 8, "I-2, II-4, III-3, IV-1 (her doğru eşleştirme 2 puan)."),
  ("b", "Mustafa Kemal'in bu savaşlardan hangisine gönüllü olarak katıldığını yazınız.", 3, "Trablusgarp Savaşı (I)."),
  ("c", "Mustafa Kemal'in farklı devletlere karşı savaşmasının ona kazandırdığı bir askerî deneyimi açıklayınız.", 4, "Farklı orduları, savaş yöntemlerini ve coğrafyaları tanıması; farklı koşullara uygun stratejiler geliştirebilmesi doğrultusundaki yanıtlar doğru kabul edilir.")],
 "Mustafa Kemal pek çok savaşta farklı düşmanlara karşı görev yapmıştır.", "a) I-2, II-4, III-3, IV-1 b) Trablusgarp c) Farklı savaş yöntemlerini tanıma",
 gorsel="gorseller/13.svg", cizim=cz("eşleştirme şeması", "Dört savaş, dört devlet karışık.")))

# 14 metin Conkbayırı · orta
Y.append(M(14, "orta", "metin",
 "10 Ağustos 1915 sabahı Conkbayırı'nda yapılacak taarruzdan önce Mustafa Kemal askerlerine şöyle seslendi:\n\n“Askerler! Karşımızdaki düşmanı mağlup edeceğimize asla şüphe yok. Siz hiç acele etmeyin. Evvela ben önde gideceğim. Siz kamçımla işaret verdiğim zaman hep birlikte atılırsınız.”\n\nMetne göre aşağıdaki soruları yanıtlayınız.",
 [("a", "Mustafa Kemal'in “Evvela ben önde gideceğim.” sözünü bir kişilik özelliğiyle ilişkilendiriniz.", 5, "Cesaret, liderlik, örnek olma, fedakârlık gibi bir özellik ve kısa açıklaması."),
  ("b", "“Siz hiç acele etmeyin.” sözünün bir komutanın hangi özelliğini yansıttığını açıklayınız.", 5, "Soğukkanlılık, planlı ve disiplinli olma; taarruzun düzenli ve aynı anda yapılmasını istemesi doğrultusundaki yanıtlar doğru kabul edilir."),
  ("c", "Komutanın askerleriyle birlikte en önde savaşmasının askerlerin moraline etkisini yorumlayınız.", 6, "Askerlerin komutanlarına güveninin artması, cesaretlenmeleri, birlik ve beraberlik duygusunun güçlenmesi doğrultusundaki yanıtlar doğru kabul edilir.")],
 "Mustafa Kemal askerlerine örnek olan, cesur ve soğukkanlı bir komutandır.", "a) Cesaret, örnek olma b) Soğukkanlılık c) Güven, moral"))

oyss_yaz(KL, *KZ, "A", Y)
