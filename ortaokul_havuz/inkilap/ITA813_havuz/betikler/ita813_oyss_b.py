import sys, os; sys.path.insert(0, "/home/claude/fw/standart/araclar"); sys.path.insert(0, "/mnt/project-files/gorseller/inkilap/8")
from oyss import *
import gkit as G
import ink_ortak as I
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
KL = "8_ITA813_Yazili_B"; g = KOK / KL / "gorseller"; g.mkdir(parents=True, exist_ok=True)
os.environ["VK_SVG"] = "0"
def kay(s, n): s.kaydet(str(g / str(n)), png_genislik=1600); return f"gorseller/{n}.png"
Y = []
KZ = ("İTA.8.1.3", "Mustafa Kemal'in Fikir Hayatını Etkileyen Kişiler ve Olaylar")

# 1 eşleştir Fransız düşünürler · kolay
b, hh = G.eslestir([("I", "Rousseau"), ("II", "Montesquieu"), ("III", "Voltaire")],
                   [("1", "Devlette yasama, yürütme ve yargı güçlerinin ayrılmasını savundu."), ("2", "Düşünce ve inanç özgürlüğünü, hoşgörüyü savundu."),
                    ("3", "Yönetme yetkisinin halktan geldiğini savundu.")], "Düşünür", "Savunduğu fikir")
G.save(g / "1.svg", b, hh)
Y.append(M(1, "kolay", "şema",
 "Yukarıdaki şemada Mustafa Kemal'in gençlik yıllarında eserlerini okuduğu bazı Fransız düşünürler ve savundukları fikirler karışık olarak verilmiştir.\n\nŞemaya ve bilgilerinize göre aşağıdaki soruları yanıtlayınız.",
 [("a", "I, II ve III numaralı düşünürleri savundukları fikirlerle eşleştiriniz.", 6, "I-3, II-1, III-2 (her doğru eşleştirme 2 puan)."),
  ("b", "Mustafa Kemal'in bu düşünürlerin eserlerini okuyabilmesini kolaylaştıran becerisini yazınız.", 3, "Fransızca bilmesi."),
  ("c", "III numaralı düşünürün savunduğu fikri Atatürk ilkelerinden biriyle ilişkilendiriniz.", 6, "Laiklik ilkesi (3 puan); din ve vicdan özgürlüğünün güvence altına alınması, devletin inançlara eşit uzaklıkta durması (3 puan).")],
 "Fransız düşünürlerinin fikirleri Mustafa Kemal'in yönetim anlayışını beslemiştir.", "a) I-3, II-1, III-2 b) Fransızca c) Laiklik",
 gorsel="gorseller/1.svg", cizim=cz("eşleştirme şeması", "Üç düşünür, üç fikir karışık.")))

# 2 grafik meclis · orta
fig, ax = plt.subplots(figsize=(6.6, 3.5), dpi=280)
mm = ["Türk", "Arap", "Arnavut", "Rum", "Ermeni", "Diğer"]; vv = [142, 60, 25, 23, 12, 13]
bb = ax.bar(mm, vv, color="#4f6fa5", width=0.6)
for b_, v in zip(bb, vv): ax.text(b_.get_x() + b_.get_width() / 2, v + 2, str(v), ha="center", fontsize=11)
ax.set_yticks([]); ax.set_ylim(0, 165); ax.tick_params(axis="x", labelsize=11); [ax.spines[k].set_visible(False) for k in ("top", "right", "left")]
ax.set_title("1908'de açılan Meclis-i Mebusan'da milletvekillerinin dağılımı (yaklaşık)", fontsize=11)
fig.savefig(g / "2.png", bbox_inches="tight"); plt.close(fig)
Y.append(M(2, "orta", "grafik",
 "Yukarıdaki grafikte II. Meşrutiyet'in ilanından sonra 1908'de açılan Meclis-i Mebusan'daki milletvekillerinin ait oldukları topluluklara göre yaklaşık dağılımı gösterilmiştir.\n\nGrafiğe ve bilgilerinize göre aşağıdaki soruları yanıtlayınız.",
 [("a", "Grafikten hareketle Osmanlı Devleti'nin toplumsal yapısı hakkında bir çıkarımda bulununuz.", 4, "Farklı milletlerden oluşan çok uluslu bir yapıya sahip olduğu doğrultusundaki yanıtlar doğru kabul edilir."),
  ("b", "Bu meclisin, farklı milletleri bir arada tutmayı amaçlayan hangi fikir akımını yansıttığını gerekçesiyle yazınız.", 6, "Osmanlıcılık (3 puan); dil, din ve soy farkı gözetmeden bütün toplulukların temsil edilmesi (3 puan)."),
  ("c", "Bu meclisin açılmasından kısa süre sonra Balkan Savaşları'nda bazı toplulukların Osmanlı'ya karşı savaşmasının, Mustafa Kemal'in yeni devlet anlayışına etkisini yorumlayınız.", 8, "Çok uluslu yapının devleti bir arada tutamadığını görmesi, millî kimliğe dayalı bir devlet (ulus devlet) kurma düşüncesinin güçlenmesi doğrultusundaki yanıtlar doğru kabul edilir.")],
 "Çok uluslu meclis deneyimi ve Balkan Savaşları millî devlet fikrini güçlendirmiştir.", "a) Çok uluslu yapı b) Osmanlıcılık c) Ulus devlet düşüncesi",
 gorsel="gorseller/2.png", cizim=cz("sütun grafik", "Altı topluluk, yaklaşık milletvekili sayısı.", "matplotlib")))

# 3 kavram 1908 sloganlar · zor
b, hh = G.kavram("1908'de Hürriyet'in ilanı", ["Hürriyet (özgürlük)", "Müsavat (eşitlik)", "Uhuvvet (kardeşlik)", "?"])
G.save(g / "3.svg", b, hh)
Y.append(M(3, "zor", "şema",
 "Temmuz 1908'de II. Meşrutiyet ilan edildiğinde Selanik başta olmak üzere birçok şehirde halk sokaklara çıkarak kutlama yaptı. Yukarıdaki kavram haritasında bu kutlamalarda en çok kullanılan sloganlar verilmiş, biri “?” ile boş bırakılmıştır.\n\nKavram haritasına ve bilgilerinize göre aşağıdaki soruları yanıtlayınız.",
 [("a", "“?” ile gösterilen slogana yazılabilecek kavramı yazınız.", 3, "Adalet."),
  ("b", "“Müsavat” (eşitlik) sloganının Osmanlı'daki gayrimüslim topluluklar açısından ne ifade ettiğini açıklayınız.", 6, "Din ve millet farkı gözetmeden bütün toplulukların kanun önünde eşit sayılması, gayrimüslimlerin Müslümanlarla aynı hak ve görevlere sahip olması doğrultusundaki yanıtlar doğru kabul edilir."),
  ("c", "“Uhuvvet” (kardeşlik) sloganının farklı milletleri bir arada tutma amacına ulaşıp ulaşmadığını sonraki gelişmelerden bir örnekle değerlendiriniz.", 8, "Ulaşamadığı (2 puan); 1908'de Bulgaristan'ın bağımsızlığını ilan etmesi, Balkan Savaşları'nda Balkan milletlerinin Osmanlı'ya karşı birleşmesi ya da Arnavut isyanları gibi bir örnek (6 puan).")],
 "1908 sloganları Fransız İhtilali ilkelerini yansıtmış ancak milletleri bir arada tutamamıştır.", "a) Adalet b) Kanun önünde eşitlik c) Ulaşamadı; Balkan Savaşları",
 gorsel="gorseller/3.svg", cizim=cz("kavram haritası", "Merkez bilgi, üç slogan dolu bir dal '?'.")))

# 4 numarali istibdat · orta
b, hh = G.numarali("Ali'nin notları: II. Abdülhamit'in baskıcı yönetimi (1878-1908)", ["Gazetelere sıkı sansür uygulandı.", "Hükümete karşı olanları gizlice ihbar etme (jurnal) yaygınlaştı.",
                   "Meclis-i Mebusan her yıl düzenli olarak toplandı.", "Bazı şair ve yazarların eserlerinin okunması yasaklandı."])
G.save(g / "4.svg", b, hh)
Y.append(M(4, "orta", "şema",
 "Ali, Mustafa Kemal'in gençlik yıllarındaki yönetim anlayışıyla ilgili yukarıdaki notları almıştır.\n\nNotlara ve bilgilerinize göre aşağıdaki soruları yanıtlayınız.",
 [("a", "Ali'nin notlarındaki yanlış bilgiyi bulunuz ve doğru biçimde yeniden yazınız.", 5, "3. not yanlıştır (1 puan). Meclis 1878'de kapatılmış ve 1908'e kadar toplanmamıştır (4 puan)."),
  ("b", "4 numaralı nottaki yasağa rağmen öğrencilerin bu eserleri okumak istemesinin nedenini açıklayınız.", 6, "Eserlerin vatan, hürriyet ve yenilik fikirleri içermesi; gençlerin baskıcı yönetimden hoşnut olmaması, yasaklanan şeye merakın artması doğrultusundaki yanıtlar doğru kabul edilir."),
  ("c", "Bu yönetim anlayışının Mustafa Kemal ve arkadaşlarını nasıl bir yola yönelttiğini yazınız.", 5, "Gizli cemiyetler kurmaya, gizlice toplanmaya ve el yazısı gazete çıkarmaya, özgürlük için örgütlenmeye yöneltmesi doğrultusundaki yanıtlar doğru kabul edilir.")],
 "Baskıcı yönetim gençleri gizli örgütlenmeye yöneltmiştir.", "a) 3. not; meclis kapalıydı b) Hürriyet fikirleri c) Gizli cemiyetler",
 gorsel="gorseller/4.svg", cizim=cz("numaralı not kartı", "Dört not.")))

# 5 venn cemiyetler · orta
b, hh = G.venn("Vatan ve Hürriyet", "İttihat ve Terakki", ["1906, Şam", "Genç subaylar", "kurdu"], ["?"], ["1889, İstanbul", "Askerî Tıbbiye", "öğrencileri"])
G.save(g / "5.svg", b, hh)
Y.append(M(5, "orta", "şema",
 "Yukarıdaki şemada II. Abdülhamit döneminde kurulan iki cemiyetle ilgili bazı bilgiler verilmiş, ortak alan “?” ile boş bırakılmıştır.\n\nŞemaya ve bilgilerinize göre aşağıdaki soruları yanıtlayınız.",
 [("a", "“?” ile gösterilen ortak alana yazılabilecek bir özellik yazınız.", 5, "Meşrutiyetin yeniden ilan edilmesini amaçlamaları; gizli olarak kurulmaları; baskıcı yönetime karşı olmaları gibi yanıtlardan biri."),
  ("b", "Bu cemiyetlerin gizli kurulmasının nedenini açıklayınız.", 5, "Yönetime karşı örgütlenmenin yasak olması, üyelerin cezalandırılma ve sürgün edilme tehlikesi doğrultusundaki yanıtlar doğru kabul edilir."),
  ("c", "Mustafa Kemal'in sonraki yıllarda İttihat ve Terakki'nin bazı uygulamalarına karşı çıkmasının nedenini açıklayınız.", 7, "Cemiyetin orduyu siyasete karıştırmasına karşı olması, ordunun siyasetten ayrılması gerektiğini savunması doğrultusundaki yanıtlar doğru kabul edilir.")],
 "Meşrutiyetçi cemiyetler gizli örgütlenmiş; Mustafa Kemal ordu-siyaset ayrımını savunmuştur.", "a) Meşrutiyet amacı, gizlilik b) Yasak, ceza c) Ordu siyasete karışmamalı",
 gorsel="gorseller/5.svg", cizim=cz("Venn şeması", "İki cemiyet, ortak alan '?'.")))

# 6 akış Meşrutiyete giden süreç · orta
b, hh = G.akis(["II. Abdülhamit meclisi kapattı, baskıcı bir yönetim kurdu.", "Genç subaylar ve aydınlar gizli cemiyetler kurdu.", "?", "Padişah Kanun-ı Esasi'yi yeniden yürürlüğe koydu (1908)."])
G.save(g / "6.svg", b, hh)
Y.append(M(6, "orta", "şema",
 "Yukarıdaki akış şemasında II. Meşrutiyet'in ilanına giden süreç gösterilmiş, bir adım “?” ile boş bırakılmıştır.\n\nŞemaya ve bilgilerinize göre aşağıdaki soruları yanıtlayınız.",
 [("a", "“?” ile gösterilen kutuya yazılabilecek bir gelişme yazınız.", 5, "Makedonya'daki (Rumeli'deki) bazı subayların askerleriyle dağa çıkarak meşrutiyetin ilanını istemesi; İttihat ve Terakki'nin padişaha baskı yapması gibi yanıtlardan biri."),
  ("b", "Şemadaki süreçte ordunun oynadığı rolün, ordu ile siyaset ilişkisi açısından nasıl bir sonuç doğurduğunu açıklayınız.", 6, "Subayların siyasete karışmasının yaygınlaşması, ordunun siyasi gruplara bölünmesi doğrultusundaki yanıtlar doğru kabul edilir."),
  ("c", "Mustafa Kemal'in bu sürecin sonuçlarını değerlendirerek geliştirdiği görüşü yazınız.", 5, "Ordunun siyasetten uzak durması, siyasetle uğraşmak isteyen subayların ordudan ayrılması gerektiği.")],
 "II. Meşrutiyet ordu eliyle ilan edilmiş; Mustafa Kemal ordunun siyasetten ayrılmasını savunmuştur.", "a) Subayların dağa çıkması b) Ordu siyasete bölündü c) Ordu siyasetten ayrılmalı",
 gorsel="gorseller/6.svg", cizim=cz("akış şeması", "Dört kutu, biri '?'.")))

# 7 harita fikirlerin yayılışı · kolay
h = I.Harita((-6.0, 34.5, 32.0, 52.5), 1600).kara()
PAR = (2.35, 48.86)
h.ok([PAR, (12.0, 46.5), (20.46, 44.79)], renk="#D9574F"); h.ok([PAR, (14.0, 44.0), (23.73, 37.98)], renk="#D9574F"); h.ok([PAR, (16.0, 45.5), (28.97, 41.0)], renk="#D9574F")
x, y = h.xy(*PAR); h.ham(I.halka_yazi(x, y, "?", r=60, fs=54))
for (lo, la), ad in (((20.46, 44.79), "Belgrad"), ((23.73, 37.98), "Atina"), ((28.97, 41.0), "İstanbul")):
    x, y = h.xy(lo, la); h.ham(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="14" fill="#7a1f3d"/>' + I.yazi(x - 170, y + 18, 340, 66, ad, 50, kalin=True))
s = h.sahne(0)
Y.append(M(7, "kolay", "resim",
 "Yukarıdaki haritada 18. yüzyılın sonunda Avrupa'da bir şehirde başlayan büyük bir ihtilalin ardından yayılan fikirlerin Osmanlı topraklarına ulaşması oklarla gösterilmiştir. İhtilalin başladığı şehir “?” ile belirtilmiştir.\n\nHaritaya ve bilgilerinize göre aşağıdaki soruları yanıtlayınız.",
 [("a", "“?” ile gösterilen şehrin adını ve bu şehirde başlayan ihtilalin adını yazınız.", 4, "Paris (2 puan); Fransız İhtilali (2 puan)."),
  ("b", "Okların Belgrad ve Atina'ya ulaşmasının bu şehirlerin bulunduğu bölgedeki sonucunu yazınız.", 5, "Milliyetçilik fikrinin yayılması, Sırp ve Yunan ayaklanmaları, bağımsız devletlerin kurulması doğrultusundaki yanıtlar doğru kabul edilir."),
  ("c", "Bu fikirlerin İstanbul'a ulaşmasının Osmanlı aydınları ve Mustafa Kemal üzerindeki etkisini yazınız.", 6, "Aydınların özgürlük, eşitlik ve meşrutiyet istemesi; Mustafa Kemal'in millî egemenlik ve özgürlük düşüncesini benimsemesi doğrultusundaki yanıtlar doğru kabul edilir.")],
 "Fransız İhtilali fikirleri Balkanlarda milliyetçiliği, İstanbul'da özgürlük düşüncesini beslemiştir.", "a) Paris, Fransız İhtilali b) Milliyetçi ayaklanmalar c) Özgürlük, millî egemenlik",
 gorsel=kay(s, 7), cizim=cz("harita", "Avrupa kara haritası; Paris '?' halkası, Belgrad, Atina, İstanbul'a oklar.", "Claude (vektorkit harita)", "İhtilal şehri '?' ile gizli.")))

# 8 kartlar tartışma · zor
b, hh = G.kartlar([("Elif", "Bence Mustafa Kemal'in fikirleri en çok okuduğu kitaplar ve yazarlarla oluştu.", 1),
                   ("Emre", "Bence onun fikirlerini asıl yaşadığı olaylar ve gördüğü savaşlar şekillendirdi.", 2)])
G.save(g / "8.svg", b, hh)
Y.append(M(8, "zor", "şema",
 "Yukarıdaki kartlarda iki öğrencinin Mustafa Kemal'in fikir hayatıyla ilgili görüşleri verilmiştir.\n\nKartlara ve bilgilerinize göre aşağıdaki soruları yanıtlayınız.",
 [("a", "Elif'in görüşünü destekleyen iki kanıt yazınız.", 6, "Namık Kemal, Tevfik Fikret, Ziya Gökalp, Mehmet Emin Yurdakul ya da Fransız düşünürlerin eserlerini okuması ve bunlardan etkilenmesi gibi kanıtlardan herhangi ikisi (her biri 3 puan)."),
  ("b", "Emre'nin görüşünü destekleyen iki kanıt yazınız.", 6, "II. Meşrutiyet, 31 Mart Olayı, Trablusgarp Savaşı, Balkan Savaşları, Sofya'daki gözlemleri gibi olaylardan herhangi ikisi ve etkisi (her biri 3 puan)."),
  ("c", "Siz hangi görüşe katılıyorsunuz? Görüşünüzü gerekçesiyle açıklayınız.", 7, "Öğrenci bir görüşü seçip tarihî kanıtla gerekçelendirirse tam puan; okumalar ile olayların birlikte etkili olduğunu gerekçesiyle açıklarsa da tam puan; gerekçesiz seçim 2 puan.")],
 "Mustafa Kemal'in fikir hayatını hem okumaları hem yaşadığı olaylar şekillendirmiştir.", "a) Okuduğu yazarlar b) Yaşadığı olaylar c) Gerekçeli görüş",
 gorsel="gorseller/8.svg", cizim=cz("öğrenci kartları", "İki öğrenci balonu.")))

# 9 olay kartları sıralama · kolay
b, hh = G.olay_kartlari(["II. Meşrutiyet ilan edildi.", "Vatan ve Hürriyet Cemiyeti kuruldu.", "Trablusgarp Savaşı başladı.", "31 Mart Olayı yaşandı.", "Balkan Savaşları başladı."])
G.save(g / "9.svg", b, hh)
Y.append(M(9, "kolay", "şema",
 "Yukarıdaki kartlarda Mustafa Kemal'in fikir hayatını etkileyen bazı olaylar karışık olarak verilmiştir.\n\nKartlara ve bilgilerinize göre aşağıdaki soruları yanıtlayınız.",
 [("a", "Kartlardaki olayları oluş sırasına göre numaralarıyla yazınız.", 5, "II - I - IV - III - V."),
  ("b", "Kartlardaki olaylardan hangisinin kurucuları arasında Mustafa Kemal'in de bulunduğunu yazınız.", 3, "II (Vatan ve Hürriyet Cemiyeti)."),
  ("c", "Kartlardaki savaşlardan birinin Mustafa Kemal'in fikir hayatına etkisini açıklayınız.", 6, "Trablusgarp'ta halkı örgütleyerek direnişin önemini görmesi ya da Balkan Savaşları'nda doğduğu şehri ve Rumeli'yi kaybetmenin millî devlet düşüncesini güçlendirmesi gibi uygun bir açıklama.")],
 "Mustafa Kemal'in fikir hayatı 1906-1913 olaylarıyla şekillenmiştir.", "a) II-I-IV-III-V b) II c) Savaşların etkisi",
 gorsel="gorseller/9.svg", cizim=cz("olay kartları", "Beş numaralı kart.")))

# 10 Mehmet Emin · kolay
Y.append(M(10, "kolay", "metin",
 "Mehmet Emin Yurdakul, 1899'da yayımlanan şiirlerinde ağır Osmanlıca yerine halkın konuştuğu sade Türkçeyi ve halk şiirinde kullanılan hece ölçüsünü kullandı. Şiirlerinde Türk milletine ait duyguları işledi. Mustafa Kemal de gençlik yıllarında bu şiirleri okuyanlar arasındaydı.\n\nMetne göre aşağıdaki soruları yanıtlayınız.",
 [("a", "Mehmet Emin Yurdakul'un şiirlerinin dil bakımından özelliğini yazınız.", 4, "Sade Türkçe ve hece ölçüsüyle yazılması."),
  ("b", "Sade bir dil kullanmanın, fikirlerin halka ulaşmasındaki önemini açıklayınız.", 5, "Halkın eserleri kolayca anlayabilmesi, düşüncelerin geniş kitlelere yayılması, aydın ile halk arasındaki uzaklığın azalması doğrultusundaki yanıtlar doğru kabul edilir."),
  ("c", "Mehmet Emin Yurdakul'un sade dil anlayışını Cumhuriyet döneminde dil alanında yapılan bir çalışmayla ilişkilendiriniz.", 6, "Harf İnkılabı, Türk Dil Kurumu'nun kurulması ve Türkçenin sadeleştirilmesi çalışmalarından biriyle anlamlı bir ilişki kurulması.")],
 "Mehmet Emin'in sade Türkçesi dilde millîleşmenin öncülerindendir.", "a) Sade Türkçe, hece b) Halka ulaşma c) Dilde sadeleşme, TDK"))

# 11 el yazısı gazete · orta
Y.append(M(11, "orta", "metin",
 "Mustafa Kemal ve bazı arkadaşları Harbiye'de okurken ülkenin yönetimindeki aksaklıkları anlatan yazılar yazdılar. Bu yazıları el yazısıyla çoğaltarak gizli bir gazete hâline getirdiler ve güvendikleri arkadaşları arasında dolaştırdılar. Okul yönetimi bunu fark edince bazı öğrenciler cezalandırıldı.\n\nMetne göre aşağıdaki soruları yanıtlayınız.",
 [("a", "Öğrencilerin gazeteyi matbaada değil el yazısıyla çoğaltmasının nedenini açıklayınız.", 5, "Matbaalarda yönetime karşı yayın basılamaması, sansür ve yakalanma tehlikesi doğrultusundaki yanıtlar doğru kabul edilir."),
  ("b", "Bu olayın dönemin basın özgürlüğü hakkında gösterdiği durumu yazınız.", 5, "Basın özgürlüğünün olmadığı, yönetimi eleştirmenin yasak olduğu doğrultusundaki yanıtlar doğru kabul edilir."),
  ("c", "Günümüzde bir öğrencinin düşüncelerini paylaşma imkânlarını bu dönemle karşılaştırınız.", 6, "Günümüzde okul gazeteleri, dergiler ve dijital ortamlar gibi yollarla düşüncelerin yasalar çerçevesinde açıkça paylaşılabildiği; o dönemde ise gizlice ve ceza riski altında paylaşıldığı doğrultusundaki karşılaştırmalar doğru kabul edilir.")],
 "Mustafa Kemal'in gençliği basın özgürlüğünün olmadığı bir dönemde geçmiştir.", "a) Sansür, yakalanma b) Basın özgürlüğü yok c) Bugün açık paylaşım"))

# 12 Jön Türkler Paris · zor
Y.append(M(12, "zor", "metin",
 "II. Abdülhamit döneminde yönetime karşı olan bazı Osmanlı aydınları yurt dışına, özellikle Paris'e gitti. Avrupa'da “Jön Türkler” olarak tanınan bu aydınlar, orada çıkardıkları gazeteleri gizli yollarla Osmanlı ülkesine gönderdi. Bu gazeteler askerî okullardaki öğrenciler arasında da okunuyordu.\n\nMetne göre aşağıdaki soruları yanıtlayınız.",
 [("a", "Bu aydınların gazetelerini yurt dışında çıkarmasının nedenini açıklayınız.", 5, "Osmanlı ülkesinde sansür ve baskı nedeniyle yönetimi eleştiren yayın yapılamaması, yurt dışında daha özgür olmaları doğrultusundaki yanıtlar doğru kabul edilir."),
  ("b", "Aydınların daha çok Paris'i tercih etmesini, bu şehrin fikir hayatındaki yeriyle ilişkilendirerek açıklayınız.", 6, "Paris'in Fransız İhtilali'nin doğduğu, özgürlük ve eşitlik fikirlerinin merkezi olan, düşünce özgürlüğünün geniş olduğu bir şehir olması doğrultusundaki yanıtlar doğru kabul edilir."),
  ("c", "Bu gazetelerin askerî okullarda okunmasının, Mustafa Kemal kuşağının fikir hayatına ve sonraki olaylara etkisini yorumlayınız.", 8, "Genç subayların özgürlük ve meşrutiyet fikirlerini benimsemesi, gizli cemiyetler kurması ve II. Meşrutiyet'in ilanında etkili olması doğrultusundaki yanıtlar doğru kabul edilir.")],
 "Jön Türk yayınları genç subayları meşrutiyet fikrine yöneltmiştir.", "a) Sansür b) Paris özgürlük merkezi c) Genç subaylar meşrutiyetçi oldu"))

# 13 Rousseau ve saltanat · zor
Y.append(M(13, "zor", "metin",
 "Fransız düşünür Rousseau, Toplum Sözleşmesi adlı eserinde yönetme yetkisinin halktan geldiğini, yöneticilerin bu yetkiyi halk adına kullandığını savunmuştur. Mustafa Kemal'in gençlik yıllarında bu eseri okuduğu bilinmektedir. O dönemde Osmanlı Devleti'nde ise yönetme yetkisinin kaynağı padişah ve hanedandı.\n\nMetne göre aşağıdaki soruları yanıtlayınız.",
 [("a", "Rousseau'nun yönetme yetkisinin kaynağı konusundaki görüşünü Osmanlı'daki anlayışla karşılaştırınız.", 6, "Rousseau'ya göre yetkinin kaynağı halk, Osmanlı'da ise padişah ve hanedandır (her biri 3 puan)."),
  ("b", "Bu fikrin Mustafa Kemal'in Kurtuluş Savaşı yıllarında açılmasını sağladığı meclise yansımasını açıklayınız.", 6, "TBMM'nin halkın seçtiği temsilcilerle açılması, egemenliğin millete ait olduğu ilkesine dayanması doğrultusundaki yanıtlar doğru kabul edilir."),
  ("c", "Bu fikrin saltanatın kaldırılması ve Cumhuriyet'in ilanıyla ilişkisini yorumlayınız.", 7, "Yetkinin kaynağı millet olunca padişahlığın (saltanatın) yerini halkın seçtiği yöneticilerin aldığı; Cumhuriyet'in bu düşüncenin en uygun yönetim biçimi olduğu doğrultusundaki yanıtlar doğru kabul edilir.")],
 "Rousseau'nun halk egemenliği fikri Mustafa Kemal'in millî egemenlik anlayışını beslemiştir.", "a) Halk / padişah b) TBMM c) Saltanatın kaldırılması, Cumhuriyet"))

# 14 Trablusgarp 1908 görevi · orta
Y.append(M(14, "orta", "metin",
 "II. Meşrutiyet ilan edildikten sonra Mustafa Kemal, 1908'de İttihat ve Terakki Cemiyeti tarafından Trablusgarp'a gönderildi. Bu görevde bölge halkına ve yöneticilerine meşrutiyetin ne olduğunu anlatarak yeni yönetime karşı oluşan huzursuzluğu gidermeye çalıştı.\n\nMetne göre aşağıdaki soruları yanıtlayınız.",
 [("a", "Mustafa Kemal'in 1908'de Trablusgarp'a gönderilme amacını yazınız.", 4, "Bölge halkına meşrutiyeti anlatmak ve yeni yönetime karşı huzursuzluğu gidermek."),
  ("b", "Farklı bir kültürden topluluklara yeni bir yönetim biçimini anlatmanın zorluklarından birini yazınız.", 5, "Dil ve kültür farklılıkları, alışılmış düzenin değişmesine karşı direnç, yeniliklerin dine ya da geleneklere aykırı sanılması gibi yanıtlardan biri."),
  ("c", "Bu görevin Mustafa Kemal'in hangi becerilerini geliştirdiğini açıklayınız.", 6, "İkna etme, etkili konuşma (hitabet), halkla iletişim kurma ve liderlik becerilerini geliştirmesi doğrultusundaki yanıtlar doğru kabul edilir.")],
 "Mustafa Kemal genç yaşta halka yeni fikirleri anlatma deneyimi kazanmıştır.", "a) Meşrutiyeti anlatmak b) Kültür farkı, direnç c) İkna, hitabet"))

oyss_yaz(KL, *KZ, "B", Y)
