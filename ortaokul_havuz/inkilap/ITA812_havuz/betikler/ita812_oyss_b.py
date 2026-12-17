import sys, os; sys.path.insert(0, "/home/claude/fw/standart/araclar"); sys.path.insert(0, "/mnt/project-files/gorseller/inkilap/8")
from oyss import *
import gkit as G
import ink_ortak as I
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
KL = "8_ITA812_Yazili_B"; g = KOK / KL / "gorseller"; g.mkdir(parents=True, exist_ok=True)
os.environ["VK_SVG"] = "0"
def kay(s, n): s.kaydet(str(g / str(n)), png_genislik=1600); return f"gorseller/{n}.png"
def etiket(h, lo, la, ad, dx=0, dy=-96):
    x, y = h.xy(lo, la); h.ham(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="16" fill="#7a1f3d"/>' + I.yazi(x - 200 + dx, y + dy, 400, 76, ad, 54, kalin=True))
Y = []
KZ = ("İTA.8.1.2", "Mustafa Kemal'in Çocukluk ve Öğrenim Hayatı")

# 1 kartlar aile · kolay
b, hh = G.kartlar([("Elif", "Mustafa Kemal'in annesinin adı Zübeyde Hanım'dır.", 1),
                   ("Can", "Mustafa Kemal'in babası, Selanik'teki askerî okulda öğretmendi.", 0),
                   ("Defne", "Mustafa Kemal'in kardeşlerinin çoğu küçük yaşta öldü; yalnızca kız kardeşi Makbule uzun yıllar yaşadı.", 3)])
G.save(g / "1.svg", b, hh)
Y.append(M(1, "kolay", "şema",
 "Öğrenciler, Mustafa Kemal'in ailesiyle ilgili yukarıdaki bilgileri paylaşmıştır. Ali Rıza Efendi'nin son yıllarında işleri, eşkıyanın verdiği zararlar yüzünden kötüye gitmiştir.\n\nKartlara ve bilgilere göre aşağıdaki soruları yanıtlayınız.",
 [("a", "Hangi öğrencinin paylaştığı bilginin yanlış olduğunu yazınız ve bu bilgiyi doğru biçimde yeniden yazınız.", 5, "Can (2 puan). Ali Rıza Efendi gümrük memurluğu ve kereste ticareti yapmıştır; askerî okulda öğretmen değildir (3 puan)."),
  ("b", "Babasının işlerinin kötüye gitmesinin ailenin yaşamına olası etkisini yazınız.", 5, "Ailenin geçiminin zorlaşması, ekonomik sıkıntı yaşanması; babanın üzüntüsü ve hastalanması doğrultusundaki yanıtlar doğru kabul edilir."),
  ("c", "Defne'nin paylaştığı bilgiden hareketle dönemin yaşam koşulları hakkında bir çıkarımda bulununuz.", 5, "Sağlık hizmetlerinin yetersiz olduğu, çocuk ölümlerinin yaygın olduğu ya da hastalıklarla mücadelenin zor olduğu doğrultusundaki yanıtlar doğru kabul edilir.")],
 "Mustafa Kemal'in çocukluğu ekonomik güçlükler ve kayıplarla geçmiştir.", "a) Can; gümrük memuru, kereste tüccarı b) Geçim sıkıntısı c) Sağlık koşulları yetersiz",
 gorsel="gorseller/1.svg", cizim=cz("öğrenci kartları", "Üç öğrenci balonu.")))

# 2 harita Selanik demiryolu · orta
h = I.Harita((19.5, 39.6, 29.8, 45.4), 1600).kara()
SEL = (22.94, 40.64)
h.ok([SEL, (21.43, 42.0), (20.46, 44.79)], renk="#D9574F"); h.ok([SEL, (21.33, 41.03)], renk="#D9574F"); h.ok([SEL, (25.0, 41.0), (26.55, 41.68), (28.97, 41.0)], renk="#D9574F")
etiket(h, *SEL, "Selanik", dy=20); etiket(h, 21.43, 42.0, "Üsküp", dx=-150); etiket(h, 20.46, 44.79, "Belgrad", dx=120, dy=20)
etiket(h, 21.33, 41.03, "Manastır", dx=-170, dy=-40); etiket(h, 28.97, 41.0, "İstanbul", dx=-80)
s = h.sahne(0)
Y.append(M(2, "orta", "resim",
 "Yukarıdaki haritada 19. yüzyılın sonunda Selanik'i diğer şehirlere bağlayan demiryolu hatları gösterilmiştir. Selanik aynı zamanda Akdeniz'in önemli limanlarından biriydi.\n\nHaritaya ve bilgilere göre aşağıdaki soruları yanıtlayınız.",
 [("a", "Haritadan hareketle Selanik'in ulaşım açısından konumunun bir özelliğini yazınız.", 5, "Hem demiryoluyla Avrupa'ya, İstanbul'a ve Balkan şehirlerine hem de deniz yoluyla Akdeniz'e bağlı bir ulaşım merkezi olması doğrultusundaki yanıtlar doğru kabul edilir."),
  ("b", "Bu ulaşım bağlantılarının Selanik'e kazandırdığı iki şeyi yazınız.", 6, "Ticaretin gelişmesi, zenginleşme, Avrupa'dan gazete, kitap ve yeni fikirlerin hızla gelmesi, nüfusun ve kültürel çeşitliliğin artması gibi yanıtlardan herhangi ikisi (her biri 3 puan)."),
  ("c", "Böyle bir şehirde büyümenin Mustafa Kemal'in dünyaya bakışına olası etkisini açıklayınız.", 7, "Avrupa'daki gelişmeleri yakından izlemesi, yeni fikirlere ve çağdaş yaşama açık olması, geniş bir dünya görüşü kazanması doğrultusundaki yanıtlar doğru kabul edilir.")],
 "Selanik'in ulaşım merkezi olması yeni fikirlerin şehre hızla ulaşmasını sağlamıştır.", "a) Kara ve deniz ulaşım merkezi b) Ticaret, yeni fikirler c) Yeniliğe açıklık",
 gorsel=kay(s, 2), cizim=cz("harita", "Balkanlar kara haritası; Selanik'ten Üsküp-Belgrad, Manastır ve İstanbul'a demiryolu okları.", "Claude (vektorkit harita)", "Cevap haritada yazılı değil.")))

# 3 grafik Selanik nüfusu · orta
fig, ax = plt.subplots(figsize=(6.4, 3.5), dpi=280)
tp = ["Yahudiler", "Müslümanlar", "Rumlar", "Bulgarlar ve\ndiğerleri"]; vv = [47, 28, 16, 9]
bb = ax.bar(tp, vv, color="#4f6fa5", width=0.6)
for b_, v in zip(bb, vv): ax.text(b_.get_x() + b_.get_width() / 2, v + 1, f"%{v}", ha="center", fontsize=11)
ax.set_yticks([]); ax.set_ylim(0, 55); ax.tick_params(axis="x", labelsize=11); [ax.spines[k].set_visible(False) for k in ("top", "right", "left")]
ax.set_title("19. yüzyıl sonunda Selanik'in nüfusu (temsilî)", fontsize=12)
fig.savefig(g / "3.png", bbox_inches="tight"); plt.close(fig)
Y.append(M(3, "orta", "grafik",
 "Yukarıdaki temsilî grafikte 19. yüzyılın sonunda Selanik'te yaşayan toplulukların şehir nüfusundaki oranları gösterilmiştir.\n\nGrafiğe ve bilgilerinize göre aşağıdaki soruları yanıtlayınız.",
 [("a", "Grafiğe göre Selanik'te en kalabalık topluluğu ve Müslümanların oranını yazınız.", 4, "Yahudiler (2 puan); %28 (2 puan)."),
  ("b", "Grafikten hareketle Selanik'in toplumsal yapısı hakkında bir çıkarımda bulununuz.", 5, "Farklı din ve milletlerden toplulukların bir arada yaşadığı, hiçbir topluluğun tek başına çoğunluk olmadığı çok kültürlü bir şehir olduğu doğrultusundaki yanıtlar doğru kabul edilir."),
  ("c", "Farklı toplulukları yakından tanımasının, Mustafa Kemal'in Balkanlardaki milliyetçi hareketleri anlamasına nasıl katkı sağlamış olabileceğini yorumlayınız.", 7, "Toplulukların farklı amaçlarını ve bağımsızlık isteklerini yakından görmesi, milliyetçiliğin çok uluslu devlete etkisini erken yaşta fark etmesi, millî bilincinin gelişmesi doğrultusundaki yanıtlar doğru kabul edilir.")],
 "Selanik'in çok kültürlü yapısı Mustafa Kemal'e farklı toplulukları tanıma fırsatı vermiştir.", "a) Yahudiler, %28 b) Çok kültürlü şehir c) Milliyetçiliği yakından tanıma",
 gorsel="gorseller/3.png", cizim=cz("sütun grafik", "Dört topluluk, temsilî oranlar.", "matplotlib")))

# 4 venn Selanik-Manastır · orta
b, hh = G.venn("Selanik", "Manastır", ["Doğduğu şehir", "Liman şehri"], ["?"], ["İç kesimde", "Dağlık bölgede"])
G.save(g / "4.svg", b, hh)
Y.append(M(4, "orta", "şema",
 "Yukarıdaki şemada Mustafa Kemal'in çocukluk ve gençlik yıllarında yaşadığı iki şehirle ilgili bazı bilgiler verilmiş, ortak alan “?” ile boş bırakılmıştır.\n\nŞemaya ve bilgilerinize göre aşağıdaki soruları yanıtlayınız.",
 [("a", "“?” ile gösterilen ortak alana yazılabilecek bir özellik yazınız.", 5, "İkisinin de Balkanlarda (Rumeli'de) bir Osmanlı şehri olması; farklı toplulukların bir arada yaşaması; Mustafa Kemal'in ikisinde de askerî okulda okuması gibi yanıtlardan biri."),
  ("b", "Mustafa Kemal'in Manastır'da okuduğu okulun adını ve bu okulun onun öğrenim hayatındaki yerini yazınız.", 5, "Manastır Askerî İdadisi (2 puan); Askerî Rüştiyeden sonra okuduğu, onu Harbiye'ye hazırlayan askerî lise olduğu (3 puan)."),
  ("c", "Selanik'in liman şehri, Manastır'ın ise iç kesimde bir şehir olmasının, iki şehrin dış dünyayla ilişkisine etkisini karşılaştırınız.", 7, "Selanik'in deniz yoluyla Avrupa ve dünya ile ticaret yapan, yeni fikirlere daha hızlı açılan bir şehir olduğu; Manastır'ın ise dış dünyayla daha sınırlı ilişkisi olan, daha çok askerî ve bölgesel merkez niteliği taşıyan bir şehir olduğu doğrultusundaki karşılaştırmalar doğru kabul edilir.")],
 "Selanik ve Manastır Mustafa Kemal'in kişiliğinin şekillendiği Balkan şehirleridir.", "a) Balkan şehri, çok kültürlü b) Manastır Askerî İdadisi c) Liman şehri daha dışa açık",
 gorsel="gorseller/4.svg", cizim=cz("Venn şeması", "İki şehir, ortak alan '?'.")))

# 5 akış Kaymak Hafız · zor
b, hh = G.akis(["Mustafa Kemal, Selanik'te Mülkiye Rüştiyesine başladı.", "Bir arkadaşıyla kavga ettiği gerekçesiyle öğretmeni Kaymak Hafız tarafından ağır biçimde dövüldü.", "?", "Askerî Rüştiyenin giriş sınavına girdi."])
G.save(g / "5.svg", b, hh)
Y.append(M(5, "zor", "şema",
 "Yukarıdaki akış şemasında Mustafa Kemal'in öğrenim hayatından bir kesit verilmiş, bir adım “?” ile boş bırakılmıştır.\n\nŞemaya ve bilgilerinize göre aşağıdaki soruları yanıtlayınız.",
 [("a", "“?” ile gösterilen kutuya yazılabilecek gelişmeyi yazınız.", 4, "Mustafa Kemal'in bu olaydan sonra Mülkiye Rüştiyesinden ayrılması; okulu bırakması ya da annesinin onu okuldan alması doğrultusundaki yanıtlar doğru kabul edilir."),
  ("b", "Mustafa Kemal'in bu olaya verdiği tepkinin onun hangi kişilik özelliğini yansıttığını gerekçesiyle yazınız.", 6, "Haksızlığa ve kötü muameleye boyun eğmemesi, onurlu ve kararlı olması gibi bir özellik (3 puan); haksız bulduğu bir ortamda kalmayı reddedip okulu bırakması gerekçesi (3 puan)."),
  ("c", "Bu olaydan hareketle, eğitimde öğretmen-öğrenci ilişkisinin öğrencinin geleceğine etkisini değerlendiriniz.", 8, "Kötü bir öğretmen davranışının öğrencinin okuldan soğumasına ya da okul değiştirmesine yol açabileceği, buna karşılık değer veren öğretmenlerin (ör. Askerî Rüştiyede ona Kemal adını veren öğretmen) öğrenciyi geliştirdiği doğrultusundaki yanıtlar doğru kabul edilir.")],
 "Kaymak Hafız olayı Mustafa Kemal'i askerî okula yönelten olaylardan biridir.", "a) Okulu bıraktı b) Haksızlığa boyun eğmemek c) Öğretmen tutumu belirleyicidir",
 gorsel="gorseller/5.svg", cizim=cz("akış şeması", "Dört kutu, biri '?'.")))

# 6 harita Makedonya · zor
h = I.Harita((19.0, 39.3, 25.6, 43.6), 1600).kara()
etiket(h, 22.94, 40.64, "Selanik", dy=20); etiket(h, 21.33, 41.03, "Manastır", dx=-60, dy=20); etiket(h, 21.43, 42.0, "Üsküp")
s = h.sahne(0)
Y.append(M(6, "zor", "resim",
 "Yukarıdaki haritada gösterilen üç şehir, 19. yüzyılın sonunda Osmanlı Devleti'nin aynı bölgesinde yer alıyordu. Bu bölgede Rum, Bulgar ve Sırp silahlı çeteleri hem Osmanlı yönetimine hem de birbirlerine karşı mücadele ediyordu. Komşu Balkan devletleri de bu çeteleri destekliyordu.\n\nHaritaya ve bilgilere göre aşağıdaki soruları yanıtlayınız.",
 [("a", "Haritadaki üç şehrin bulunduğu bölgenin adını yazınız.", 4, "Makedonya (Rumeli de kabul edilir)."),
  ("b", "Komşu Balkan devletlerinin bu çeteleri desteklemesinin amacını açıklayınız.", 7, "Bölgeyi Osmanlı'dan koparıp kendi topraklarına katmak; kendi milletinden olanları kışkırtarak bölgede hak iddia etmek doğrultusundaki yanıtlar doğru kabul edilir."),
  ("c", "Bu bölgede yetişen bir Osmanlı subay adayının, ileride vatanın savunulmasına ilişkin bakış açısını nasıl etkilemiş olabileceğini yorumlayınız.", 8, "Vatanın parçalanma tehlikesini yakından görmesi, millî birliğin ve güçlü bir devletin önemini kavraması, vatanı korumak için mücadele etme isteğinin güçlenmesi doğrultusundaki yanıtlar doğru kabul edilir.")],
 "Makedonya'daki çete savaşları Mustafa Kemal kuşağının vatan bilincini güçlendirmiştir.", "a) Makedonya b) Toprak kazanmak c) Millî birlik ve vatan savunması bilinci",
 gorsel=kay(s, 6), cizim=cz("harita", "Makedonya ve çevresi kara haritası; Selanik, Manastır, Üsküp.", "Claude (vektorkit harita)", "Bölge adı haritada yazılı değil.")))

# 7 numarali hata · kolay
b, hh = G.numarali("Ece'nin notları: Mustafa Kemal'in öğrenim hayatı", ["Mahalle mektebinde öğrenime başladı.", "Askerî Rüştiyeyi Selanik'te okudu.",
                   "Harbiye'den 1902'de teğmen olarak mezun oldu.", "Harp Akademisini 1905'te piyade er olarak bitirdi."])
G.save(g / "7.svg", b, hh)
Y.append(M(7, "kolay", "şema",
 "Ece, Mustafa Kemal'in öğrenim hayatıyla ilgili yukarıdaki notları almıştır.\n\nNotlara ve bilgilerinize göre aşağıdaki soruları yanıtlayınız.",
 [("a", "Ece'nin notlarındaki yanlış bilgiyi bulunuz ve doğru biçimde yeniden yazınız.", 5, "4. not yanlıştır (1 puan). Harp Akademisini 1905'te kurmay yüzbaşı olarak bitirdi (4 puan)."),
  ("b", "Mustafa Kemal'in Harbiye ve Harp Akademisinde okuduğu şehri yazınız.", 4, "İstanbul."),
  ("c", "Kurmay subay olmanın bir askere kazandırdığı yetkinliği yazınız.", 5, "Büyük birlikleri yönetme, savaş planlama, strateji geliştirme ya da üst düzey komuta görevleri alabilme doğrultusundaki yanıtlar doğru kabul edilir.")],
 "Mustafa Kemal 1905'te kurmay yüzbaşı olarak öğrenimini tamamlamıştır.", "a) 4. not; kurmay yüzbaşı b) İstanbul c) Planlama, strateji, komuta",
 gorsel="gorseller/7.svg", cizim=cz("numaralı not kartı", "Dört not.")))

# 8 akış askerî okul kademeleri · kolay
b, hh = G.akis(["Askerî Rüştiye", "?", "Harbiye (Harp Okulu)", "Harp Akademisi"], "Osmanlı'da askerî öğrenim basamakları")
G.save(g / "8.svg", b, hh)
Y.append(M(8, "kolay", "şema",
 "Yukarıdaki şemada Osmanlı Devleti'nde 19. yüzyılın sonundaki askerî öğrenim basamakları verilmiş, bir basamak “?” ile boş bırakılmıştır. Askerî okullar parasız ve yatılıydı.\n\nŞemaya ve bilgilere göre aşağıdaki soruları yanıtlayınız.",
 [("a", "“?” ile gösterilen basamağı yazınız.", 4, "Askerî İdadi (askerî lise)."),
  ("b", "Askerî okullarda okutulan ve Batı tarzı eğitimi yansıtan iki ders örneği yazınız.", 6, "Matematik, geometri, fen bilimleri, coğrafya, Fransızca gibi yabancı dil dersleri, harita bilgisi gibi yanıtlardan herhangi ikisi (her biri 3 puan)."),
  ("c", "Askerî okulların parasız ve yatılı olmasının dönemin aileleri açısından önemini yazınız.", 5, "Ekonomik durumu iyi olmayan ailelerin çocuklarına da nitelikli eğitim imkânı sunması, barınma ve geçim yükünü azaltması doğrultusundaki yanıtlar doğru kabul edilir.")],
 "Askerî okullar modern eğitim veren ve herkese açık kurumlar olmuştur.", "a) Askerî İdadi b) Matematik, Fransızca… c) Yoksul ailelere eğitim imkânı",
 gorsel="gorseller/8.svg", cizim=cz("akış şeması", "Dört basamak, biri '?'.")))

# 9 kavram Manastır İdadisi · orta
b, hh = G.kavram("", ["Ömer Naci ile tanışıp edebiyata ilgi duydu.", "Tarih dersine büyük ilgi gösterdi.", "1897'de cepheye gitmek istedi.", "Fransızca çalışmaya başladı."], merkez_q=True)
G.save(g / "9.svg", b, hh)
Y.append(M(9, "orta", "şema",
 "Yukarıdaki kavram haritasında Mustafa Kemal'in okuduğu bir okulda yaşadığı bazı gelişmeler verilmiş, okulun adı “?” ile boş bırakılmıştır.\n\nKavram haritasına ve bilgilerinize göre aşağıdaki soruları yanıtlayınız.",
 [("a", "“?” ile gösterilen okulun adını yazınız.", 4, "Manastır Askerî İdadisi."),
  ("b", "Tarih öğrenmenin, ileride devlet yöneten bir kişiye sağlayabileceği bir katkıyı yazınız.", 6, "Geçmişteki olaylardan ders çıkarabilmesi, milletin geçmişini tanıyarak doğru kararlar alması, millî bilinç kazanması doğrultusundaki yanıtlar doğru kabul edilir."),
  ("c", "Kavram haritasındaki gelişmelerden hareketle bu okul yıllarının Mustafa Kemal'in kişiliğinin şekillenmesindeki yerini değerlendiriniz.", 7, "Edebiyat, tarih ve yabancı dil ilgisiyle fikir dünyasının genişlediği, vatanseverlik duygusunun belirginleştiği, çok yönlü bir kişilik kazanmaya başladığı doğrultusundaki yanıtlar doğru kabul edilir.")],
 "Manastır yılları Mustafa Kemal'in fikir dünyasının ve vatanseverliğinin şekillendiği dönemdir.", "a) Manastır Askerî İdadisi b) Geçmişten ders çıkarma c) Çok yönlü kişilik, vatanseverlik",
 gorsel="gorseller/9.svg", cizim=cz("kavram haritası", "Merkez '?' ve dört gelişme.")))

# 10 Frerler · kolay
Y.append(M(10, "kolay", "metin",
 "Mustafa Kemal, askerî okuldaki Fransızca derslerinde arkadaşlarının gerisinde kaldığını fark etti. Bu eksikliğini gidermek için yaz tatilinde Selanik'teki Frerler Okulunda özel Fransızca dersleri aldı. Tatil dönüşünde Fransızca dersinde sınıfının en başarılı öğrencilerinden biri oldu.\n\nMetne göre aşağıdaki soruları yanıtlayınız.",
 [("a", "Mustafa Kemal'in tatilde özel ders almasının nedenini metinden bularak yazınız.", 4, "Fransızca derslerinde arkadaşlarının gerisinde kalması, bu eksikliğini gidermek istemesi."),
  ("b", "Bu davranışın Mustafa Kemal'in hangi kişilik özelliğini gösterdiğini yazınız.", 5, "Çalışkanlık, azim, kararlılık ya da eksikliklerini fark edip gidermeye çalışma (öz eleştiri) gibi yanıtlardan biri."),
  ("c", "Günümüzde bir öğrencinin bir dersteki eksikliğini gidermek için aynı tutumu nasıl gösterebileceğine bir örnek veriniz.", 5, "Ek kaynaklardan çalışması, öğretmeninden destek istemesi, düzenli tekrar programı yapması gibi uygun bir örnek.")],
 "Mustafa Kemal eksikliklerini azimle gideren bir öğrencidir.", "a) Fransızcada geride kalması b) Azim, çalışkanlık c) Uygun güncel örnek"))

# 11 1905 tutuklanma · orta
Y.append(M(11, "orta", "metin",
 "Mustafa Kemal ve bazı arkadaşları, Harp Akademisindeki son yıllarında ülkenin durumunu konuşmak için kiraladıkları bir evde toplanmaya başladı. 1905'te Harp Akademisinden mezun olduktan kısa süre sonra bu toplantılar haber alındı; Mustafa Kemal bir süre tutuklu kaldı. Serbest bırakıldıktan sonra İstanbul'dan uzakta, Şam'daki 5. Orduya atandı.\n\nMetne göre aşağıdaki soruları yanıtlayınız.",
 [("a", "Mustafa Kemal ve arkadaşlarının bu toplantıları gizlice yapmasının nedenini, dönemin yönetim anlayışıyla ilişkilendirerek açıklayınız.", 6, "II. Abdülhamit döneminde yönetimi eleştiren toplantıların ve yayınların yasak olması, sıkı denetim ve baskı (istibdat) uygulanması doğrultusundaki yanıtlar doğru kabul edilir."),
  ("b", "Mustafa Kemal'in İstanbul'dan uzak bir yere atanmasının yönetimin hangi amacını yansıttığını yazınız.", 5, "Yönetime karşı görülen subayları merkezden uzaklaştırmak, aralarındaki bağlantıyı koparmak doğrultusundaki yanıtlar doğru kabul edilir."),
  ("c", "Bu olaydan hareketle Mustafa Kemal'in gençlik yıllarındaki ilgi alanları hakkında bir çıkarımda bulununuz.", 5, "Yalnızca askerlikle değil, ülkenin siyasi sorunları ve geleceğiyle de ilgilendiği doğrultusundaki yanıtlar doğru kabul edilir.")],
 "Mustafa Kemal gençlik yıllarında ülke sorunlarıyla ilgilenmiş, baskıyla karşılaşmıştır.", "a) İstibdat, yasaklar b) Merkezden uzaklaştırma c) Ülke sorunlarına ilgi"))

# 12 kaynak eleştirisi · zor
Y.append(M(12, "zor", "metin",
 "Mustafa Kemal'in çocukluk ve öğrenim yıllarına ait bilgilerin önemli bir kısmı, onun yıllar sonra yakınlarına ve gazetecilere anlattığı anılara dayanır. Bazı bilgiler ise okul kayıtları, dönemin resmî belgeleri ve arkadaşlarının hatıralarından elde edilmiştir.\n\nMetne göre aşağıdaki soruları yanıtlayınız.",
 [("a", "Bir kişinin kendi anılarının, o kişinin hayatını araştıran biri için güçlü yanını yazınız.", 5, "Olayları yaşayan kişinin kendi duygu, düşünce ve gözlemlerini doğrudan aktarması; başka kaynaklarda bulunmayan ayrıntılar içermesi doğrultusundaki yanıtlar doğru kabul edilir."),
  ("b", "Yıllar sonra anlatılan anıların bir sınırlılığını açıklayınız.", 6, "Zamanla bazı ayrıntıların unutulabilmesi ya da değişebilmesi, kişinin olayları kendi bakış açısıyla anlatması (öznellik) doğrultusundaki yanıtlar doğru kabul edilir."),
  ("c", "Mustafa Kemal'in hayatına ait bir bilginin doğruluğunu sınamak isteyen bir öğrencinin neler yapması gerektiğini açıklayınız.", 8, "Anıyı okul kayıtları, resmî belgeler ve arkadaşlarının hatıraları gibi farklı kaynaklarla karşılaştırması, kaynakların birbirini doğrulayıp doğrulamadığını incelemesi doğrultusundaki yanıtlar doğru kabul edilir.")],
 "Tarihî bilgiler farklı kaynakların karşılaştırılmasıyla sınanır.", "a) Doğrudan tanıklık b) Unutma, öznellik c) Kaynakları karşılaştırma"))

# 13 Selanik modern yaşam · zor
Y.append(M(13, "zor", "metin",
 "Mustafa Kemal'in çocukluğunda Selanik'te atlı tramvay çalışıyor, birçok dilde gazete yayımlanıyor, tiyatro ve kafelerde Avrupa'daki yeni akımlar konuşuluyordu. Şehirde Avrupa tarzı giyinen insanlara sıkça rastlanıyordu.\n\nMetne göre aşağıdaki soruları yanıtlayınız.",
 [("a", "Metinde anlatılan unsurların ortak özelliğini yazınız.", 4, "Avrupa'dan gelen, çağdaş (modern) yaşamı yansıtan unsurlar olmaları."),
  ("b", "Bu ortamda büyümenin Mustafa Kemal'in çağdaş yaşama bakışını nasıl etkilemiş olabileceğini açıklayınız.", 7, "Çağdaş yaşamı erken yaşta tanıması, yenilikleri doğal karşılaması, ülkesinin de çağdaş medeniyet düzeyine ulaşması gerektiğini düşünmesi doğrultusundaki yanıtlar doğru kabul edilir."),
  ("c", "Mustafa Kemal'in Cumhuriyet döneminde gerçekleştirdiği inkılaplardan birini, çocukluğunda gördüğü bu ortamla ilişkilendiriniz.", 8, "Kılık kıyafet inkılabı, Harf İnkılabı, çağdaş eğitim ya da sanata (tiyatro, müzik) verilen önem gibi bir inkılabı (3 puan) Selanik'teki çağdaş yaşamla anlamlı biçimde ilişkilendirme (5 puan).")],
 "Selanik'in çağdaş yaşamı Mustafa Kemal'in çağdaşlaşma anlayışını beslemiştir.", "a) Çağdaş/Avrupai yaşam b) Yeniliğe açıklık c) İnkılapla ilişkilendirme"))

oyss_yaz(KL, *KZ, "B", Y)
