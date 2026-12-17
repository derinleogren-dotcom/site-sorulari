import sys, os; sys.path.insert(0, "/home/claude/fw/standart/araclar"); sys.path.insert(0, "/mnt/project-files/gorseller/inkilap/8")
from oyss import *
import gkit as G
import ink_ortak as I
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
KL = "8_ITA811_Yazili_C"; g = KOK / KL / "gorseller"; g.mkdir(parents=True, exist_ok=True)
os.environ["VK_SVG"] = "0"
def kay(s, n): s.kaydet(str(g / str(n)), png_genislik=1600); return f"gorseller/{n}.png"
def bar(n, xs, vs, baslik, renk="#4f6fa5", yuzde=False):
    fig, ax = plt.subplots(figsize=(6.4, 3.5), dpi=280)
    bb = ax.bar(xs, vs, color=renk, width=0.6)
    if yuzde:
        for b_, v in zip(bb, vs): ax.text(b_.get_x() + b_.get_width() / 2, v + 1.5, f"%{v}", ha="center", fontsize=11)
    ax.set_yticks([]); ax.tick_params(axis="x", labelsize=11); [ax.spines[k].set_visible(False) for k in ("top", "right", "left")]
    ax.set_ylim(0, max(vs) * 1.15); ax.set_title(baslik, fontsize=12)
    fig.savefig(g / f"{n}.png", bbox_inches="tight"); plt.close(fig); return f"gorseller/{n}.png"
Y = []

# 1 harita Berlin 1878 · kolay
h = I.Harita((17.5, 39.5, 30.5, 47.5), 1600).kara()
for (lo, la), r in (((20.46, 44.79), "I"), ((19.26, 42.44), "II"), ((26.10, 44.43), "III"), ((23.32, 42.70), "IV")):
    x, y = h.xy(lo, la); h.ham(I.halka_yazi(x, y, r, r=74, fs=58))
s = h.sahne(0)
Y.append(M(1, "kolay", "resim",
 "1877-1878 Osmanlı-Rus Savaşı'ndan sonra imzalanan Berlin Antlaşması ile Balkanlarda önemli değişiklikler oldu. Yukarıdaki haritada bu antlaşmayla statüsü değişen bazı Balkan topluluklarının bugünkü başkentleri I, II, III ve IV numaralarla gösterilmiştir. I, II ve III numaralı yerler bağımsız devletlerin, IV numaralı yer ise özerk bir prensliğin merkezidir.\n\nHaritaya ve bilgilerinize göre aşağıdaki soruları yanıtlayınız.",
 [("a", "Berlin Antlaşması ile bağımsızlığını kazanan üç devletin adını yazınız.", 6, "Sırbistan, Karadağ, Romanya (her biri 2 puan)."),
  ("b", "IV numaralı yerin merkezi olduğu özerk prensliğin adını ve bu prensliğin hangi yıl bağımsızlığını ilan ettiğini yazınız.", 4, "Bulgaristan (2 puan); 1908 (2 puan)."),
  ("c", "Berlin Antlaşması'nın Osmanlı Devleti'nin Balkanlardaki durumuna etkisini açıklayınız.", 6, "Balkanlarda toprak ve otorite kaybetmesi, yeni devletlerin kurulmasıyla Balkanlarda milliyetçi hareketlerin hızlanması ya da Osmanlı'nın Balkanlardan çekilme sürecinin başlaması doğrultusundaki yanıtlar doğru kabul edilir.")],
 "Berlin Antlaşması Balkanlarda yeni devletler kurarak Osmanlı'nın bölgedeki gücünü zayıflatmıştır.", "a) Sırbistan, Karadağ, Romanya b) Bulgaristan, 1908 c) Balkanlarda otorite kaybı",
 gorsel=kay(s, 1), cizim=cz("harita", "Balkanlar kara haritası; Belgrad, Podgorica, Bükreş, Sofya üzerinde I–IV halkaları.", "Claude (vektorkit harita)", "Haritada yer adı yazılı değil.")))

# 2 grafik nüfus · orta
gy = bar(2, ["1820", "1880", "1914"], [60, 73, 81], "Osmanlı nüfusunda Müslümanların oranı (temsilî)", yuzde=True)
Y.append(M(2, "orta", "grafik",
 "Yukarıdaki temsilî grafikte Osmanlı Devleti'nin toplam nüfusu içinde Müslümanların oranının yıllara göre değişimi gösterilmiştir.\n\nGrafiğe ve bilgilerinize göre aşağıdaki soruları yanıtlayınız.",
 [("a", "Grafikteki değişimi bir cümleyle yorumlayınız.", 4, "Osmanlı nüfusunda Müslümanların oranının sürekli arttığı, nüfusun giderek Müslümanlardan oluştuğu doğrultusundaki yanıtlar doğru kabul edilir."),
  ("b", "Bu değişimin iki nedenini yazınız.", 8, "Hristiyan nüfusun yoğun olduğu Balkan topraklarının kaybedilmesi; kaybedilen topraklardan Anadolu'ya Müslüman göçü; Kafkasya'dan ve Kırım'dan gelen göçler gibi yanıtlardan herhangi ikisi (her biri 4 puan)."),
  ("c", "Bu değişimin Osmanlı aydınlarının savunduğu fikir akımlarına etkisini açıklayınız.", 7, "Farklı dinlerden toplulukları birleştirmeyi amaçlayan Osmanlıcılığın etkisini yitirmesi; İslamcılığın ya da Türkçülüğün güç kazanması doğrultusundaki yanıtlar doğru kabul edilir.")],
 "Toprak kayıpları ve göçler nüfus yapısını değiştirmiş, fikir akımlarını etkilemiştir.", "a) Müslüman oranı arttı b) Balkan kayıpları, göçler c) Osmanlıcılık zayıfladı; İslamcılık/Türkçülük güçlendi",
 gorsel=gy, cizim=cz("sütun grafik", "Üç yıl, temsilî Müslüman oranı.", "matplotlib")))

# 3 kartlar fikir akımları · orta
b, hh = G.kartlar([("Ali", "Devleti kurtarmak için Avrupa'nın bilimini, tekniğini ve kurumlarını örnek almalıyız.", 2),
                   ("Zeynep", "Bütün Müslümanlar halifenin etrafında birleşirse devlet ayakta kalır.", 1),
                   ("Emre", "Türklerin dilini, tarihini ve kültürünü öne çıkararak milletimizi birleştirmeliyiz.", 0)])
G.save(g / "3.svg", b, hh)
Y.append(M(3, "orta", "şema",
 "Bir tarih dersinde öğrenciler, 20. yüzyıl başında yaşayan Osmanlı aydınlarını canlandırarak yukarıdaki görüşleri dile getirmiştir.\n\nKartlara ve bilgilerinize göre aşağıdaki soruları yanıtlayınız.",
 [("a", "Ali, Zeynep ve Emre'nin canlandırdığı aydınların savunduğu fikir akımlarını sırasıyla yazınız.", 6, "Ali: Batıcılık; Zeynep: İslamcılık; Emre: Türkçülük (her biri 2 puan)."),
  ("b", "Bu üç fikir akımının ortak amacını yazınız.", 4, "Osmanlı Devleti'ni dağılmaktan kurtarmak, devleti ayakta tutmak doğrultusundaki yanıtlar doğru kabul edilir."),
  ("c", "Ali'nin savunduğu fikir akımına karşı çıkan bir aydının ileri sürebileceği bir gerekçe yazınız.", 6, "Avrupa'nın her şeyinin alınmasıyla millî ve manevi değerlerin kaybolacağı, toplumun kendi kültüründen kopacağı ya da yeniliklerin topluma uymayacağı doğrultusundaki yanıtlar doğru kabul edilir.")],
 "Batıcılık, İslamcılık ve Türkçülük devleti kurtarmak amacıyla farklı yollar önermiştir.", "a) Batıcılık, İslamcılık, Türkçülük b) Devleti kurtarmak c) Kültürel kopuş kaygısı",
 gorsel="gorseller/3.svg", cizim=cz("öğrenci kartları", "Üç öğrenci balonu.")))

# 4 zaman şeridi meclis · kolay
b, hh = G.zaman([("1876", "Kanun-ı Esasi ilan edildi."), ("1877", "Meclis-i Mebusan açıldı."), ("1878", "Osmanlı-Rus Savaşı gerekçe gösterilerek meclis kapatıldı."),
                 ("1908", "Meclis-i Mebusan yeniden açıldı.")], "Osmanlı Devleti'nde meclis")
G.save(g / "4.svg", b, hh)
Y.append(M(4, "kolay", "şema",
 "Yukarıdaki zaman şeridinde Osmanlı Devleti'nde meclisle ilgili bazı gelişmeler verilmiştir.\n\nZaman şeridine ve bilgilerinize göre aşağıdaki soruları yanıtlayınız.",
 [("a", "1876 yılında başlayan yönetim döneminin adını yazınız.", 4, "I. Meşrutiyet."),
  ("b", "Meclisin kapalı kaldığı süreyi hesaplayınız ve bu dönemde Osmanlı'yı yöneten padişahın adını yazınız.", 6, "30 yıl (3 puan); II. Abdülhamit (3 puan)."),
  ("c", "Meclisin kapatılmasının halkın yönetime katılması açısından sonucunu yazınız.", 5, "Halkın temsilcileri aracılığıyla yönetime katılma imkânının ortadan kalkması, yetkinin yeniden padişahta toplanması doğrultusundaki yanıtlar doğru kabul edilir.")],
 "I. Meşrutiyet kısa sürmüş, meclis 30 yıl kapalı kalmıştır.", "a) I. Meşrutiyet b) 30 yıl, II. Abdülhamit c) Halkın katılımı sona erdi",
 gorsel="gorseller/4.svg", cizim=cz("zaman şeridi", "1876, 1877, 1878, 1908.")))

# 5 venn İhtilal-Sanayi · kolay
b, hh = G.venn("Fransız İhtilali", "Sanayi İnkılabı", ["1789", "Fransa'da", "başladı"], ["?"], ["18. yüzyıl", "İngiltere'de", "başladı"])
G.save(g / "5.svg", b, hh)
Y.append(M(5, "kolay", "şema",
 "Yukarıdaki şemada Avrupa'da yaşanan iki büyük gelişme karşılaştırılmış, ortak alan “?” ile boş bırakılmıştır.\n\nŞemaya ve bilgilerinize göre aşağıdaki soruları yanıtlayınız.",
 [("a", "“?” ile gösterilen ortak alana yazılabilecek bir özellik yazınız.", 4, "Avrupa'da başlaması; etkisinin bütün dünyaya ve Osmanlı Devleti'ne yayılması; Avrupa'yı köklü biçimde değiştirmesi gibi yanıtlardan biri."),
  ("b", "Fransız İhtilali'nin Osmanlı Devleti'ni hangi alanda (siyasi, ekonomik, kültürel) daha çok etkilediğini bir örnekle yazınız.", 5, "Siyasi alanda (2 puan); milliyetçilik nedeniyle Balkanlardaki ayaklanmalar ya da toprak kayıpları gibi bir örnek (3 puan)."),
  ("c", "Sanayi İnkılabı'nın Osmanlı Devleti'ni hangi alanda daha çok etkilediğini bir örnekle yazınız.", 5, "Ekonomik alanda (2 puan); yerli üretimin gerilemesi, Osmanlı'nın açık pazar ve ham madde kaynağı olması gibi bir örnek (3 puan).")],
 "Fransız İhtilali siyasi, Sanayi İnkılabı ekonomik açıdan Osmanlı'yı etkilemiştir.", "a) Avrupa'da başladı, dünyayı etkiledi b) Siyasi; Balkan ayaklanmaları c) Ekonomik; açık pazar",
 gorsel="gorseller/5.svg", cizim=cz("Venn şeması", "İki gelişme, ortak alan '?'.")))

# 6 harita Bağdat Demiryolu · zor
h = I.Harita((26.0, 28.5, 50.5, 42.5), 1600).kara()
h.ok([(29.02, 41.0), (30.52, 39.78), (32.49, 37.87), (35.32, 37.0), (37.16, 36.2), (43.13, 36.34), (44.36, 33.31), (47.78, 30.5)], renk="#D9574F")
for (lo, la), r in (((29.02, 41.0), "İstanbul"), ((44.36, 33.31), "Bağdat"), ((47.78, 30.5), "Basra")):
    x, y = h.xy(lo, la); h.ham(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="16" fill="#7a1f3d"/>' + I.yazi(x - 200, y - 96, 400, 76, r, 58, kalin=True))
s = h.sahne(0)
Y.append(M(6, "zor", "resim",
 "Yukarıdaki haritada, Almanya'nın 1903'te Osmanlı Devleti'nden imtiyazını aldığı Bağdat Demiryolu'nun planlanan güzergâhı gösterilmiştir. İngiltere bu projeye karşı çıkmıştır.\n\nHaritaya ve bilgilerinize göre aşağıdaki soruları yanıtlayınız.",
 [("a", "Almanya'nın bu demiryolunu yapmak istemesinin iki nedenini yazınız.", 8, "Osmanlı topraklarındaki ham maddelere ulaşmak; Osmanlı'yı pazar olarak kullanmak; Basra Körfezi'ne ve Orta Doğu'ya ulaşmak; Mezopotamya'daki petrol kaynaklarına yaklaşmak gibi yanıtlardan herhangi ikisi (her biri 4 puan)."),
  ("b", "İngiltere'nin bu projeye karşı çıkmasının nedenini haritadan hareketle açıklayınız.", 6, "Hattın Basra Körfezi'ne ulaşmasının İngiltere'nin Hindistan yolunu ve bölgedeki çıkarlarını tehdit etmesi doğrultusundaki yanıtlar doğru kabul edilir."),
  ("c", "Bu projenin Osmanlı Devleti'nin I. Dünya Savaşı'ndaki tarafını belirlemesine nasıl etki etmiş olabileceğini yorumlayınız.", 8, "Almanya ile ekonomik ve siyasi yakınlaşmayı artırarak Osmanlı'nın savaşa Almanya'nın yanında girmesine zemin hazırlaması; İngiltere ile arasının açılması doğrultusundaki yanıtlar doğru kabul edilir.")],
 "Bağdat Demiryolu Alman-İngiliz rekabetini artırmış, Osmanlı-Alman yakınlaşmasını güçlendirmiştir.", "a) Ham madde, pazar, Basra-Orta Doğu b) Hindistan yolu tehdidi c) Almanya safına yakınlaşma",
 gorsel=kay(s, 6), cizim=cz("harita", "Anadolu-Irak kara haritası; İstanbul-Bağdat-Basra hattı.", "Claude (vektorkit harita)", "Cevap haritada yazılı değil.")))

# 7 akış kapitülasyon · orta
b, hh = G.akis(["Kapitülasyonlar 1740'ta sürekli hâle getirildi.", "Yabancı tüccarlar yerli tüccarlardan daha az vergi ödedi.", "?", "Osmanlı'da yerli ticaret ve üretim geriledi."])
G.save(g / "7.svg", b, hh)
Y.append(M(7, "orta", "şema",
 "Yukarıdaki akış şemasında kapitülasyonların Osmanlı ekonomisine etkisi adım adım gösterilmiş, bir adım “?” ile boş bırakılmıştır.\n\nŞemaya ve bilgilerinize göre aşağıdaki soruları yanıtlayınız.",
 [("a", "“?” ile gösterilen kutuya yazılabilecek bir gelişme yazınız.", 5, "Yerli tüccarların yabancı tüccarlarla rekabet edememesi; yabancı malların daha ucuza satılması doğrultusundaki yanıtlar doğru kabul edilir."),
  ("b", "Kapitülasyonların “sürekli hâle getirilmesinin” ne anlama geldiğini açıklayınız.", 5, "Ayrıcalıkların her padişah değiştiğinde yenilenmesine gerek kalmadan kalıcı olması, Osmanlı'nın bunları tek taraflı olarak kaldırmasının zorlaşması doğrultusundaki yanıtlar doğru kabul edilir."),
  ("c", "Kapitülasyonların başlangıçta Osmanlı Devleti güçlüyken verildiği düşünülürse, devlet zayıfladığında nasıl bir sorun hâline geldiğini yorumlayınız.", 7, "Güçlü dönemde dostluk ve ticaret aracıyken, zayıf dönemde Avrupa'nın ekonomik sömürüsünün ve iç işlere karışmasının aracı hâline gelmesi doğrultusundaki yanıtlar doğru kabul edilir.")],
 "Kapitülasyonlar sürekli hâle gelince Osmanlı ekonomisini çökerten bir araca dönüşmüştür.", "a) Yerli tüccar rekabet edemedi b) Kalıcı oldu c) Sömürü aracına dönüştü",
 gorsel="gorseller/7.svg", cizim=cz("akış şeması", "Dört kutu, biri '?'.")))

# 8 grafik şehirleşme · orta
gy = bar(8, ["1750", "1800", "1850", "1900"], [20, 30, 50, 75], "İngiltere'de şehirlerde yaşayan nüfusun oranı (temsilî)", "#c0504d", yuzde=True)
Y.append(M(8, "orta", "grafik",
 "Yukarıdaki temsilî grafikte İngiltere'de şehirlerde yaşayan nüfusun toplam nüfusa oranının yıllara göre değişimi gösterilmiştir.\n\nGrafiğe ve bilgilerinize göre aşağıdaki soruları yanıtlayınız.",
 [("a", "Grafikteki değişimi Sanayi İnkılabı ile ilişkilendirerek açıklayınız.", 6, "Fabrikaların şehirlerde kurulmasıyla köylerden şehirlere iş için göç edilmesi, şehir nüfusunun artması doğrultusundaki yanıtlar doğru kabul edilir."),
  ("b", "Bu hızlı değişimin şehirlerde yol açtığı iki sorunu yazınız.", 6, "Konut yetersizliği, sağlıksız yaşam koşulları ve salgınlar, ağır çalışma koşulları, çocuk işçiliği, düşük ücretler gibi yanıtlardan herhangi ikisi (her biri 3 puan)."),
  ("c", "İşçilerin bu sorunlara karşı geliştirdiği bir tepkiyi ve bunun sonucunu yazınız.", 6, "Sendikalar kurarak örgütlenmeleri ya da grev yapmaları (3 puan); çalışma saatlerinin kısaltılması, çocuk işçiliğinin sınırlandırılması, işçi haklarının genişlemesi gibi bir sonuç (3 puan).")],
 "Sanayi İnkılabı hızlı şehirleşmeye, işçi sorunlarına ve işçi hareketlerine yol açmıştır.", "a) Fabrikalar, göç b) Konut, sağlık, çocuk işçi c) Sendika/grev; işçi hakları",
 gorsel=gy, cizim=cz("sütun grafik", "Dört yıl, temsilî şehirli nüfus oranı.", "matplotlib")))

# 9 kavram milliyetçilik · zor
b, hh = G.kavram("", ["Fransız İhtilali ile yayıldı.", "Almanya ve İtalya'nın birliğini sağladı.", "Balkanlarda bağımsızlık hareketlerine yol açtı.", "Çok uluslu imparatorlukları zayıflattı."], merkez_q=True)
G.save(g / "9.svg", b, hh)
Y.append(M(9, "zor", "şema",
 "Yukarıdaki kavram haritasında merkezdeki “?” ile gösterilen kavramla ilgili bazı bilgiler verilmiştir.\n\nKavram haritasına ve bilgilerinize göre aşağıdaki soruları yanıtlayınız.",
 [("a", "“?” ile gösterilen kavramı yazınız.", 3, "Milliyetçilik."),
  ("b", "Bu kavramın Almanya ve İtalya için birleştirici, Osmanlı Devleti için ise bölücü olmasının nedenini açıklayınız.", 9, "Almanya ve İtalya'da aynı milletten olup farklı küçük devletlere bölünmüş toplulukları tek devlette topladığı için birleştirici (4 puan); Osmanlı'da ise farklı milletler bir arada yaşadığı için her milletin ayrı devlet kurmak istemesine yol açtığından bölücü olduğu (5 puan)."),
  ("c", "Bu kavramdan olumsuz etkilenen, Osmanlı Devleti dışındaki çok uluslu bir devlet örneği yazınız.", 4, "Avusturya-Macaristan ya da Rusya.")],
 "Milliyetçilik tek milletli parçalı toplumları birleştirmiş, çok uluslu devletleri bölmüştür.", "a) Milliyetçilik b) Aynı millet birleşti / farklı milletler ayrıldı c) Avusturya-Macaristan",
 gorsel="gorseller/9.svg", cizim=cz("kavram haritası", "Merkez '?' ve dört bilgi.")))

# 10 Nizam-ı Cedid · kolay
Y.append(M(10, "kolay", "metin",
 "18. yüzyılın sonlarında Avrupa orduları yeni silahlar ve savaş yöntemleri geliştirirken Osmanlı ordusu yenilgiler almaya başladı. Padişah III. Selim, 1793'te Avrupa tarzında eğitim gören Nizam-ı Cedid adlı yeni bir ordu kurdu. Ancak yeniçeriler ve yenilikleri istemeyen bazı çevreler bu orduya karşı çıktı. 1807'de çıkan bir isyanla Nizam-ı Cedid dağıtıldı ve III. Selim tahttan indirildi.\n\nMetne göre aşağıdaki soruları yanıtlayınız.",
 [("a", "Nizam-ı Cedid ordusunun kurulma amacını yazınız.", 5, "Avrupa ordularıyla baş edebilecek güçte, Avrupa tarzında eğitilmiş bir ordu oluşturmak; yenilgileri önlemek doğrultusundaki yanıtlar doğru kabul edilir."),
  ("b", "Yeniçerilerin bu yeni orduya karşı çıkmasının nedenini yazınız.", 5, "Kendi ayrıcalıklarını, güçlerini ya da konumlarını kaybetmekten korkmaları doğrultusundaki yanıtlar doğru kabul edilir."),
  ("c", "Bu olaydan hareketle Osmanlı yenileşme hareketlerinin karşılaştığı bir güçlüğü yazınız.", 5, "Yeniliklere karşı iç direnç, ayrıcalıklı grupların tepkisi ya da yeniliklerin halka ve kurumlara benimsetilememesi doğrultusundaki yanıtlar doğru kabul edilir.")],
 "Osmanlı yenileşmesi askerî alanda başlamış ve iç dirençle karşılaşmıştır.", "a) Avrupa tarzı güçlü ordu b) Ayrıcalık kaybı korkusu c) İç direnç"))

# 11 Hicaz Demiryolu · orta
Y.append(M(11, "orta", "metin",
 "II. Abdülhamit, 1900'de İstanbul'u Müslümanların kutsal şehirlerine bağlayacak Hicaz Demiryolu'nun yapımını başlattı. Demiryolunun masrafının önemli bir kısmı yabancı borç alınmadan, Osmanlı halkının ve dünyanın farklı yerlerindeki Müslümanların bağışlarıyla karşılandı. Hat 1908'de Medine'ye ulaştı.\n\nMetne göre aşağıdaki soruları yanıtlayınız.",
 [("a", "II. Abdülhamit'in bu projeyle güçlendirmek istediği fikir akımını yazınız.", 4, "İslamcılık."),
  ("b", "Hicaz Demiryolu'nun yapılmasının Osmanlı Devleti açısından iki amacını yazınız.", 8, "Hac yolculuğunu kolaylaştırmak; Müslümanları halifenin etrafında birleştirmek; Arap Yarımadası'ndaki Osmanlı otoritesini güçlendirmek; bölgeye asker sevkiyatını kolaylaştırmak gibi yanıtlardan herhangi ikisi (her biri 4 puan)."),
  ("c", "Demiryolunun dış borç alınmadan bağışlarla yapılmasının önemini, o dönemde yabancı şirketlerin yaptığı demiryollarıyla karşılaştırarak açıklayınız.", 7, "Yabancı şirketlere imtiyaz verilmediği için ekonomik bağımsızlığa zarar vermemesi, gelirin ve denetimin Osmanlı'da kalması; Müslümanlar arasında dayanışma bilinci oluşturması doğrultusundaki yanıtlar doğru kabul edilir.")],
 "Hicaz Demiryolu İslamcılık politikasının ve yerli kaynakla yatırımın simgesidir.", "a) İslamcılık b) Hac, birlik, otorite c) Bağımsız finansman, dayanışma"))

# 12 Yeni Osmanlılar · zor
Y.append(M(12, "zor", "metin",
 "19. yüzyılın ikinci yarısında Namık Kemal, Ziya Paşa ve Ali Suavi gibi aydınlar Yeni Osmanlılar adıyla bir araya geldi. Avrupa'daki anayasal yönetimlerden etkilenen bu aydınlar, devletin kurtuluşu için padişahın yetkilerinin bir anayasa ile sınırlandırılmasını ve halkın seçtiği temsilcilerden oluşan bir meclis açılmasını savundu. Görüşlerini yaymak için gazeteler çıkardılar. Bu çalışmalar 1876'da Kanun-ı Esasi'nin ilanında etkili oldu. Ancak Kanun-ı Esasi'de padişaha meclisi kapatma yetkisi de tanınmıştı.\n\nMetne göre aşağıdaki soruları yanıtlayınız.",
 [("a", "Yeni Osmanlıların savunduğu yönetim biçimini yazınız.", 4, "Meşrutiyet (anayasal monarşi)."),
  ("b", "Yeni Osmanlıların görüşlerini yaymak için gazeteleri kullanmasının önemini açıklayınız.", 6, "Fikirlerin geniş kitlelere ulaşması, kamuoyu oluşturulması ve halkın siyasi konularda bilinçlenmesi doğrultusundaki yanıtlar doğru kabul edilir."),
  ("c", "Padişaha meclisi kapatma yetkisi tanınmasının, Yeni Osmanlıların savunduğu yönetimi nasıl zayıflattığını açıklayınız.", 9, "Meclisin varlığının padişahın iradesine bağlı kalması, halkın yönetime katılmasının güvence altında olmaması, yetkinin yine padişahta toplanabilmesi doğrultusundaki yanıtlar doğru kabul edilir. II. Abdülhamit'in 1878'de meclisi kapatması örnek olarak verilirse de tam puan alır.")],
 "Yeni Osmanlılar meşrutiyeti savunmuş; Kanun-ı Esasi'deki padişah yetkileri meşrutiyeti zayıf bırakmıştır.", "a) Meşrutiyet b) Kamuoyu oluşturma c) Meclis padişahın iradesine bağlı kaldı"))

# 13 Rus-Japon · zor
Y.append(M(13, "zor", "metin",
 "1904-1905 yıllarında Japonya ile Rusya arasında yapılan savaşı Japonya kazandı. Japonya, 19. yüzyılın ikinci yarısında kendi geleneklerini koruyarak Batı'nın bilim ve tekniğini hızla almış, güçlü bir ordu ve sanayi kurmuştu. Bu zafer, Osmanlı aydınları arasında büyük ilgi uyandırdı. Savaştan sonra Uzak Doğu'da ilerleyemeyen Rusya ise dikkatini yeniden Balkanlara ve Boğazlara çevirdi.\n\nMetne göre aşağıdaki soruları yanıtlayınız.",
 [("a", "Japonya'nın Rusya'yı yenebilmesini sağlayan gelişmeyi metinden hareketle yazınız.", 5, "Kendi değerlerini koruyarak Batı'nın bilim ve tekniğini alması, güçlü bir ordu ve sanayi kurması doğrultusundaki yanıtlar doğru kabul edilir."),
  ("b", "Osmanlı aydınlarının bu savaştan çıkarabileceği bir dersi açıklayınız.", 7, "Doğulu bir devletin de modernleşerek büyük bir Avrupa devletini yenebileceği; Batı'nın bilim ve tekniğinin kendi kültürünü kaybetmeden alınabileceği doğrultusundaki yanıtlar doğru kabul edilir."),
  ("c", "Rusya'nın yenilgiden sonra dikkatini Balkanlara çevirmesinin Osmanlı Devleti açısından olası sonucunu yorumlayınız.", 8, "Rusya'nın Balkan Slavlarını Osmanlı'ya karşı daha çok desteklemesi, Balkanlarda gerginliğin artması, Balkan Savaşları'na zemin hazırlanması ya da Boğazlar üzerindeki baskının artması doğrultusundaki yanıtlar doğru kabul edilir.")],
 "Rus-Japon Savaşı modernleşmenin gücünü göstermiş, Rusya'yı Balkanlara yöneltmiştir.", "a) Batı'nın bilim-tekniğini alma b) Modernleşerek güçlenmek mümkün c) Balkanlarda Rus baskısı arttı"))

oyss_yaz(KL, "İTA.8.1.1", "Avrupa'daki Gelişmeler ve Osmanlı", "C", Y)
