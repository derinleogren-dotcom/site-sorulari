import sys, os; sys.path.insert(0, "/home/claude/fw/standart/araclar"); sys.path.insert(0, "/mnt/project-files/gorseller/inkilap/8")
from oyss import *
import gkit as G
import ink_ortak as I
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
KL = "8_ITA811_Yazili_B"; g = KOK / KL / "gorseller"; g.mkdir(parents=True, exist_ok=True)
os.environ["VK_SVG"] = "0"
def kay(s, n): s.kaydet(str(g / str(n)), png_genislik=1600); return f"gorseller/{n}.png"
Y = []

# 1 harita Kuzey Afrika · kolay
h = I.Harita((-3.0, 24.0, 36.0, 39.5), 1600).kara()
for (lo, la), r in (((3.06, 36.75), "I"), ((10.18, 36.8), "II"), ((31.24, 30.04), "III"), ((13.19, 32.89), "IV")):
    x, y = h.xy(lo, la); h.ham(I.halka_yazi(x, y, r, r=60, fs=46))
s = h.sahne(0)
Y.append(M(1, "kolay", "resim",
 "Yukarıdaki haritada Osmanlı Devleti'nin 19. yüzyıl ile 20. yüzyıl başında Kuzey Afrika'da kaybettiği bazı yerler I, II, III ve IV numaralarla gösterilmiştir.\n\nHaritaya ve bilgilerinize göre aşağıdaki soruları yanıtlayınız.",
 [("a", "I ve II numaralı yerleri işgal eden Avrupa devletinin adını yazınız.", 4, "Fransa."),
  ("b", "III numaralı yeri 1882'de işgal eden devleti yazınız ve bu devletin burayı neden önemsediğini açıklayınız.", 6, "İngiltere (2 puan). Süveyş Kanalı'nın bu toprakta olması, Hindistan'a giden yolun güvenliği ya da ticaret yolunun denetimi doğrultusundaki yanıtlar (4 puan)."),
  ("c", "IV numaralı yerin Osmanlı Devleti'nden hangi savaş sonunda koptuğunu yazınız.", 4, "Trablusgarp Savaşı (1911-1912)."),],
 "Sömürgeci Avrupa devletleri Osmanlı'nın Kuzey Afrika topraklarını 19. yüzyıldan itibaren ele geçirmiştir.", "a) Fransa b) İngiltere; Süveyş-Hindistan yolu c) Trablusgarp Savaşı",
 gorsel=kay(s, 1), cizim=cz("harita", "Kuzey Afrika kara haritası; Cezayir, Tunus, Mısır, Trablus üzerinde I–IV halkaları.", "Claude (vektorkit harita)", "Harita üzerinde yer adı yazılı değil.")))

# 2 zaman şeridi modernleşme · kolay
b, hh = G.zaman([("1793", "Nizam-ı Cedid ordusu kuruldu."), ("1839", "Tanzimat Fermanı ilan edildi."), ("1856", "Islahat Fermanı ilan edildi."),
                 ("1876", "Kanun-ı Esasi ilan edildi."), ("1908", "Kanun-ı Esasi yeniden yürürlüğe girdi.")], "Osmanlı Devleti'nde yenileşme adımları")
G.save(g / "2.svg", b, hh)
Y.append(M(2, "kolay", "şema",
 "Yukarıdaki zaman şeridinde Osmanlı Devleti'nin 18. yüzyılın sonundan 20. yüzyılın başına kadar attığı bazı yenileşme adımları verilmiştir.\n\nZaman şeridine göre aşağıdaki soruları yanıtlayınız.",
 [("a", "1856'da ilan edilen fermanın Osmanlı Devleti'ndeki gayrimüslimlere getirdiği bir yeniliği yazınız.", 5, "Gayrimüslimlere Müslümanlarla eşit haklar tanınması; devlet memuru olabilmeleri, askerlik ve vergi gibi konularda eşitlik sağlanması doğrultusundaki yanıtlar doğru kabul edilir."),
  ("b", "1876 yılındaki gelişmenin Osmanlı yönetim anlayışı açısından önemini yazınız.", 5, "İlk anayasanın ilan edilmesi, meşrutiyete geçilmesi, padişahın yanında halkın da yönetime katılması doğrultusundaki yanıtlar doğru kabul edilir."),
  ("c", "Zaman şeridindeki yenileşme adımlarının ortak amacını yazınız.", 5, "Osmanlı Devleti'ni dağılmaktan kurtarmak, güçlendirmek ya da Avrupa'nın gerisinde kalmayı önlemek doğrultusundaki yanıtlar doğru kabul edilir.")],
 "Osmanlı yenileşme hareketleri devleti kurtarma amacı taşır.", "a) Gayrimüslimlere eşitlik b) İlk anayasa, meşrutiyet c) Devleti kurtarmak",
 gorsel="gorseller/2.svg", cizim=cz("zaman şeridi", "Dikey zaman şeridi: 1793, 1839, 1856, 1876, 1908.")))

# 3 grafik dış borç · orta
fig, ax = plt.subplots(figsize=(6.4, 3.5), dpi=280)
yl = ["1854", "1860", "1865", "1870", "1874"]; vv = [5, 20, 45, 75, 100]
ax.bar(yl, vv, color="#c0504d", width=0.6)
ax.set_ylabel("Toplam dış borç (temsilî)", fontsize=10); ax.set_yticks([]); ax.tick_params(axis="x", labelsize=11)
[ax.spines[k].set_visible(False) for k in ("top", "right", "left")]
ax.set_title("Osmanlı Devleti'nin dış borçlarındaki değişim (temsilî)", fontsize=12)
fig.savefig(g / "3.png", bbox_inches="tight"); plt.close(fig)
Y.append(M(3, "orta", "grafik",
 "Osmanlı Devleti ilk dış borcunu 1854'te Kırım Savaşı sırasında aldı. Yukarıdaki temsilî grafikte sonraki yıllarda Osmanlı'nın toplam dış borcundaki değişim gösterilmiştir. 1875'te Osmanlı Devleti borç taksitlerini ödeyemeyeceğini açıkladı; 1881'de ise Düyun-ı Umumiye İdaresi kuruldu.\n\nGrafiğe ve bilgilere göre aşağıdaki soruları yanıtlayınız.",
 [("a", "Grafikteki değişimden hareketle Osmanlı maliyesinin durumu hakkında bir çıkarımda bulununuz.", 5, "Dış borçların sürekli arttığı, maliyenin giderek borca bağımlı hâle geldiği ya da gelirlerin giderleri karşılayamadığı doğrultusundaki yanıtlar doğru kabul edilir."),
  ("b", "Osmanlı Devleti'nin dış borç almak zorunda kalmasının iki nedenini yazınız.", 6, "Uzun süren savaşların (Kırım Savaşı, 1877-1878 Osmanlı-Rus Savaşı) masrafları; kapitülasyonlar ve yerli üretimin çökmesiyle vergi gelirlerinin azalması; yenileşme harcamaları ya da saray harcamaları gibi yanıtlardan herhangi ikisi (her biri 3 puan)."),
  ("c", "Düyun-ı Umumiye İdaresi'nin kurulmasının Osmanlı Devleti'nin bağımsızlığına etkisini açıklayınız.", 7, "Bazı vergi gelirlerinin yabancı alacaklıların denetimine geçmesiyle ekonomik bağımsızlığın zedelenmesi, devletin iç işlerine yabancıların karışması doğrultusundaki yanıtlar doğru kabul edilir.")],
 "Dış borçlar Osmanlı'nın ekonomik bağımsızlığını zedelemiştir.", "a) Borç sürekli arttı b) Savaşlar, gelir kaybı c) Ekonomik bağımsızlık zedelendi",
 gorsel="gorseller/3.png", cizim=cz("sütun grafik", "Beş yıl, artan temsilî borç sütunları.", "matplotlib")))

# 4 venn Tanzimat-Islahat · orta
b, hh = G.venn("Tanzimat Fermanı", "Islahat Fermanı", ["1839", "Can, mal,", "namus", "güvencesi"], ["?"], ["1856", "Gayrimüslimlere", "geniş haklar"])
G.save(g / "4.svg", b, hh)
Y.append(M(4, "orta", "şema",
 "Yukarıdaki şemada Osmanlı Devleti'nde ilan edilen iki fermanla ilgili bazı bilgiler verilmiş, ortak alan “?” ile boş bırakılmıştır.\n\nŞemaya ve bilgilerinize göre aşağıdaki soruları yanıtlayınız.",
 [("a", "“?” ile gösterilen ortak alana yazılabilecek bir özellik yazınız.", 5, "Padişahın yetkilerini sınırlaması; hukukun üstünlüğü ilkesine katkısı; Avrupa devletlerinin desteğini kazanmak ya da iç işlere karışmalarını önlemek amacı taşıması; Osmanlı'daki bütün toplulukları devlete bağlamayı amaçlaması gibi yanıtlardan biri."),
  ("b", "Islahat Fermanı'nın Kırım Savaşı'nın hemen ardından ilan edilmesinin nedenini açıklayınız.", 6, "Barış görüşmeleri öncesinde Avrupa devletlerinin desteğini almak, gayrimüslimleri bahane ederek iç işlere karışmalarını önlemek doğrultusundaki yanıtlar doğru kabul edilir."),
  ("c", "Bu fermanlarla yapılan düzenlemelerin, Osmanlı'daki milliyetçi ayaklanmaları durdurup durduramadığını gerekçesiyle değerlendiriniz.", 7, "Durduramadığı (2 puan); ayaklanmaların sürmesi, Balkanlarda yeni devletlerin kurulması ya da Avrupa devletlerinin müdahalelerinin devam etmesi gibi gerekçelerden biri (5 puan).")],
 "Tanzimat ve Islahat fermanları devleti kurtarma ve dış müdahaleyi önleme amacı taşımış ancak ayrılıkçılığı durduramamıştır.", "a) Padişah yetkisi sınırlandı / dış müdahaleyi önleme b) Avrupa'nın desteği c) Durduramadı",
 gorsel="gorseller/4.svg", cizim=cz("Venn şeması", "İki ferman, ortak alan '?'.")))

# 5 kartlar Sanayi İnkılabı Avrupa · orta
b, hh = G.kartlar([("Elif", "Sanayi İnkılabı'yla Avrupa'da fabrikalarda seri üretim başladı.", 1),
                   ("Can", "Sanayi İnkılabı'ndan sonra Avrupa'da köylerin nüfusu arttı, şehirler küçüldü.", 0),
                   ("Defne", "Fabrikalarda çalışan işçiler zamanla haklarını aramak için örgütlendi.", 3)])
G.save(g / "5.svg", b, hh)
Y.append(M(5, "orta", "şema",
 "Öğrenciler, Sanayi İnkılabı'nın Avrupa'daki sonuçlarıyla ilgili yukarıdaki bilgileri paylaşmıştır.\n\nKartlara ve bilgilerinize göre aşağıdaki soruları yanıtlayınız.",
 [("a", "Hangi öğrencinin paylaştığı bilginin yanlış olduğunu yazınız ve bu bilgiyi doğru biçimde yeniden yazınız.", 6, "Can (2 puan). Köylerden şehirlere göç arttı, şehirler büyüdü (4 puan)."),
  ("b", "Defne'nin paylaştığı gelişmenin Avrupa'da ortaya çıkardığı yeni toplumsal sınıfı yazınız.", 4, "İşçi sınıfı (sanayi işçileri). Burjuvazinin güçlenmesi yazılırsa da kabul edilir."),
  ("c", "Seri üretimin Avrupa devletlerini dış dünyada hangi arayışlara yönelttiğini açıklayınız.", 6, "Ham madde ve pazar arayışına, bunun için sömürge edinmeye yöneltmesi doğrultusundaki yanıtlar doğru kabul edilir.")],
 "Sanayi İnkılabı şehirleşme, işçi sınıfı ve sömürgecilik doğurmuştur.", "a) Can; şehirler büyüdü b) İşçi sınıfı c) Ham madde-pazar, sömürge",
 gorsel="gorseller/5.svg", cizim=cz("öğrenci kartları", "Üç öğrenci balonu.")))

# 6 eşleştirme kavramlar · kolay
b, hh = G.eslestir([("I", "Kapitülasyon"), ("II", "Moratoryum"), ("III", "Sömürgecilik"), ("IV", "Meşrutiyet")],
                   [("1", "Güçlü devletlerin başka toprakları ekonomik ve siyasi denetim altına alması"), ("2", "………………"),
                    ("3", "Yabancı devletlerin tüccarlarına tanınan ticari ayrıcalıklar"), ("4", "………………")], "Kavram", "Açıklama")
G.save(g / "6.svg", b, hh)
Y.append(M(6, "kolay", "şema",
 "Yukarıdaki şemada Osmanlı Devleti'nin son dönemiyle ilgili bazı kavramlar ve açıklamalar karışık olarak verilmiş, iki açıklama boş bırakılmıştır.\n\nŞemaya göre aşağıdaki soruları yanıtlayınız.",
 [("a", "1 ve 3 numaralı açıklamaların hangi kavramlara ait olduğunu yazınız.", 4, "1: Sömürgecilik (III); 3: Kapitülasyon (I). Her biri 2 puan."),
  ("b", "Moratoryum kavramının açıklamasını yazınız (2 numaralı boş kutu).", 5, "Bir devletin borçlarını ödeyemeyeceğini ilan etmesi ya da borç ödemelerini durdurması/ertelemesi doğrultusundaki yanıtlar doğru kabul edilir."),
  ("c", "Meşrutiyet kavramının açıklamasını yazınız (4 numaralı boş kutu).", 5, "Padişahın yanında halkın seçtiği temsilcilerden oluşan bir meclisin bulunduğu, anayasaya dayanan yönetim biçimi doğrultusundaki yanıtlar doğru kabul edilir.")],
 "Kavramların tanımları dönemi anlamanın temelidir.", "a) 1-Sömürgecilik, 3-Kapitülasyon b) Borcu ödeyememe ilanı c) Padişah + seçilmiş meclis",
 gorsel="gorseller/6.svg", cizim=cz("eşleştirme şeması", "Dört kavram, iki açıklama dolu iki boş.")))

# 7 grafik sömürge alanları · zor
fig, ax = plt.subplots(figsize=(6.4, 3.5), dpi=280)
dv = ["İngiltere", "Fransa", "Almanya", "İtalya"]; vv = [100, 35, 9, 5]
bars = ax.bar(dv, vv, color=["#4f6fa5", "#4f6fa5", "#d08b3e", "#d08b3e"], width=0.6)
ax.set_yticks([]); ax.tick_params(axis="x", labelsize=11); [ax.spines[k].set_visible(False) for k in ("top", "right", "left")]
ax.set_title("1914'te bazı devletlerin sömürge alanları (temsilî)", fontsize=12)
fig.savefig(g / "7.png", bbox_inches="tight"); plt.close(fig)
Y.append(M(7, "zor", "grafik",
 "Yukarıdaki temsilî grafikte 1914 yılında bazı Avrupa devletlerinin sahip olduğu sömürge alanlarının büyüklüğü karşılaştırılmıştır. İtalya 1870'te, Almanya 1871'de siyasi birliğini tamamlamıştır.\n\nGrafiğe ve bilgilere göre aşağıdaki soruları yanıtlayınız.",
 [("a", "Almanya ve İtalya'nın sömürge alanlarının küçük olmasının nedenini bilgilerden hareketle açıklayınız.", 6, "Siyasi birliklerini geç kurdukları için sömürge yarışına geç katılmaları, iyi toprakların İngiltere ve Fransa tarafından önceden paylaşılmış olması doğrultusundaki yanıtlar doğru kabul edilir."),
  ("b", "Bu durumun Almanya'nın Osmanlı Devleti'ne yönelik politikasını nasıl etkilediğini açıklayınız.", 7, "Almanya'nın Osmanlı ile yakınlaşarak ekonomik çıkar (demiryolu imtiyazı, pazar, ham madde) ve Orta Doğu'ya açılma peşine düşmesi doğrultusundaki yanıtlar doğru kabul edilir."),
  ("c", "Grafikte görülen dengesizliğin Avrupa'daki devletler arası ilişkilere bir etkisini yazınız.", 7, "Sömürge rekabetinin artması, bloklaşma (Üçlü İttifak–Üçlü İtilaf) ya da I. Dünya Savaşı'na giden gerginliğin büyümesi doğrultusundaki yanıtlar doğru kabul edilir.")],
 "Geç birleşen devletlerin sömürge arayışı Avrupa'da bloklaşmayı ve savaşı hazırlamıştır.", "a) Geç birlik, geç katılım b) Almanya Osmanlı'ya yaklaştı c) Rekabet, bloklaşma, savaş",
 gorsel="gorseller/7.png", cizim=cz("sütun grafik", "Dört devlet, temsilî sömürge alanı.", "matplotlib")))

# 8 akış Sanayi → açık pazar · orta
b, hh = G.akis(["Avrupa'da Sanayi İnkılabı gerçekleşti.", "Fabrikalarda üretim çok arttı.", "?", "Osmanlı ülkesi Avrupa malları için açık pazar hâline geldi."])
G.save(g / "8.svg", b, hh)
Y.append(M(8, "orta", "şema",
 "Yukarıdaki akış şemasında Sanayi İnkılabı'nın Osmanlı Devleti'ne etkisi adım adım gösterilmiş, bir adım “?” ile boş bırakılmıştır.\n\nŞemaya ve bilgilerinize göre aşağıdaki soruları yanıtlayınız.",
 [("a", "“?” ile gösterilen kutuya yazılabilecek bir gelişme yazınız.", 5, "Avrupa devletlerinin ürünlerini satacak pazar ve ham madde arayışına girmesi; üretim fazlasının dış pazarlara yönelmesi doğrultusundaki yanıtlar doğru kabul edilir."),
  ("b", "Şemadaki son gelişmenin Osmanlı'daki loncalara ve el tezgâhlarına etkisini açıklayınız.", 6, "Ucuz fabrika mallarıyla rekabet edemedikleri için gerilemeleri, kapanmaları doğrultusundaki yanıtlar doğru kabul edilir."),
  ("c", "Osmanlı Devleti'nin bu duruma karşı yerli üretimi koruyamamasında etkili olan bir antlaşma ya da uygulamayı yazınız.", 5, "Kapitülasyonlar ya da 1838 Balta Limanı Ticaret Antlaşması (düşük gümrük vergisi).")],
 "Sanayi İnkılabı Osmanlı'yı açık pazara çevirmiş, yerli üretimi çökertmiştir.", "a) Pazar-ham madde arayışı b) El tezgâhları geriledi c) Kapitülasyonlar / Balta Limanı",
 gorsel="gorseller/8.svg", cizim=cz("akış şeması", "Dört kutu, biri '?'.")))

# 9 numarali notlar Üçlü İttifak/İtilaf · zor
b, hh = G.numarali("I. Dünya Savaşı öncesi Avrupa", ["Almanya, Avusturya-Macaristan ve İtalya Üçlü İttifak'ı kurdu.",
                   "İngiltere, Fransa ve Rusya Üçlü İtilaf'ı kurdu.", "Osmanlı Devleti iki bloğa da alınmadı.", "Almanya, Bağdat Demiryolu imtiyazını aldı."])
G.save(g / "9.svg", b, hh)
Y.append(M(9, "zor", "şema",
 "Yukarıdaki notlarda I. Dünya Savaşı öncesinde Avrupa'daki bazı gelişmeler verilmiştir.\n\nNotlara ve bilgilerinize göre aşağıdaki soruları yanıtlayınız.",
 [("a", "1 ve 2 numaralı notlardaki gelişmelerin ortaya çıkmasında etkili olan bir nedeni yazınız.", 5, "Sömürge, ham madde ve pazar rekabeti; Almanya'nın hızla güçlenmesi; devletlerin güvenlik arayışı gibi yanıtlardan biri."),
  ("b", "Osmanlı Devleti'nin bloklar dışında kalmasının ona nasıl bir risk oluşturduğunu açıklayınız.", 7, "Siyasi yalnızlığa düşmesi, saldırılara karşı destek bulamaması (ör. Trablusgarp ve Balkan Savaşları'nda yalnız kalması) doğrultusundaki yanıtlar doğru kabul edilir."),
  ("c", "4 numaralı notu dikkate alarak Almanya ile Osmanlı Devleti'nin yakınlaşmasında her iki tarafın beklentisini yazınız.", 8, "Almanya: Ham madde, pazar, Orta Doğu'ya ve Basra Körfezi'ne ulaşma (4 puan). Osmanlı: Yalnızlıktan kurtulma, güçlü bir müttefik bulma, ordunun ve ekonominin güçlendirilmesi (4 puan).")],
 "Bloklaşma Osmanlı'yı yalnız bırakmış, Almanya ile yakınlaşmaya itmiştir.", "a) Sömürge rekabeti b) Yalnızlık, destek yok c) Almanya pazar/yol; Osmanlı müttefik",
 gorsel="gorseller/9.svg", cizim=cz("numaralı not kartı", "Dört not.")))

# 10 Yunan isyanı · kolay
Y.append(M(10, "kolay", "metin",
 "Mora'daki Rumlar 1821'de Osmanlı Devleti'ne karşı ayaklandı. Osmanlı Devleti, Mısır Valisi Mehmet Ali Paşa'nın da yardımıyla isyanı bastırmak üzereyken İngiltere, Fransa ve Rusya isyancıları destekledi. 1827'de bu devletlerin donanmaları Navarin'de Osmanlı-Mısır donanmasını yaktı. 1830'da Yunanistan bağımsız bir devlet olarak tanındı.\n\nMetne göre aşağıdaki soruları yanıtlayınız.",
 [("a", "Rumların ayaklanmasında etkili olan, Fransız İhtilali ile yayılan fikir akımını yazınız.", 4, "Milliyetçilik."),
  ("b", "Avrupa devletlerinin bu isyandaki tutumunu metinden hareketle yazınız.", 5, "İsyancıları desteklemeleri, Osmanlı'ya karşı askerî müdahale yapmaları (Navarin'de donanmayı yakmaları) doğrultusundaki yanıtlar doğru kabul edilir."),
  ("c", "Yunanistan'ın bağımsızlığının Osmanlı Devleti'ndeki diğer topluluklar üzerindeki olası etkisini yazınız.", 6, "Diğer toplulukları da bağımsızlık için ayaklanmaya özendirmesi, milliyetçi hareketlerin yaygınlaşması doğrultusundaki yanıtlar doğru kabul edilir.")],
 "Yunan isyanı milliyetçiliğin ve Avrupa müdahalesinin Osmanlı'yı nasıl böldüğünü gösterir.", "a) Milliyetçilik b) İsyancıları desteklediler c) Diğer topluluklara örnek oldu"))

# 11 Kırım-Paris · orta
Y.append(M(11, "orta", "metin",
 "1853'te Osmanlı Devleti ile Rusya arasında Kırım Savaşı başladı. Rusya'nın güçlenip Akdeniz'e inmesinden çekinen İngiltere ve Fransa, Osmanlı Devleti'nin yanında savaşa katıldı. Savaşın masraflarını karşılamakta zorlanan Osmanlı Devleti 1854'te ilk kez dış borç aldı. 1856'da imzalanan Paris Antlaşması ile Osmanlı Devleti bir Avrupa devleti olarak kabul edildi ve Avrupa devletleri Osmanlı'nın toprak bütünlüğünü korumayı üstlendi.\n\nMetne göre aşağıdaki soruları yanıtlayınız.",
 [("a", "İngiltere ve Fransa'nın Osmanlı Devleti'nin yanında savaşa girme nedenini metinden hareketle yazınız.", 5, "Rusya'nın güçlenmesini ve Akdeniz'e inmesini engellemek; kendi çıkarlarını korumak doğrultusundaki yanıtlar doğru kabul edilir."),
  ("b", "Bu savaşın Osmanlı ekonomisi açısından uzun vadeli bir sonucunu yazınız.", 5, "Dış borçlanmanın başlaması ve borçların zamanla artarak Düyun-ı Umumiye'ye kadar varması doğrultusundaki yanıtlar doğru kabul edilir."),
  ("c", "İngiltere ve Fransa'nın Osmanlı'yı desteklemesinin Osmanlı'nın uyguladığı hangi dış politikaya örnek olduğunu yazınız ve kısaca açıklayınız.", 8, "Denge politikası (3 puan). Büyük devletler arasındaki çıkar çatışmasından yararlanarak bir devleti diğerine karşı kullanma, varlığını bu yolla koruma (5 puan).")],
 "Kırım Savaşı denge politikasının ve dış borçlanmanın başlangıcıdır.", "a) Rusya'yı durdurmak b) Dış borçlanma c) Denge politikası"))

# 12 1908 gelişmeleri · zor
Y.append(M(12, "zor", "metin",
 "Temmuz 1908'de II. Meşrutiyet ilan edildi. Aynı yılın ekim ayında Bulgaristan bağımsızlığını ilan etti, Avusturya-Macaristan Bosna-Hersek'i topraklarına kattı, Girit de Yunanistan'a bağlandığını açıkladı. Bu gelişmelere tepki gösteren İstanbul halkı, Avusturya mallarını satın almama kararı aldı; dükkânlar Avusturya mallarını satmadı, hamallar bu malları taşımadı.\n\nMetne göre aşağıdaki soruları yanıtlayınız.",
 [("a", "Metindeki üç toprak kaybının ortak nedenini açıklayınız.", 6, "Meşrutiyetin ilanından sonra yaşanan belirsizlikten, iç karışıklıktan ve devletin zayıflığından yararlanılması doğrultusundaki yanıtlar doğru kabul edilir."),
  ("b", "İstanbul halkının Avusturya'ya karşı uyguladığı yöntemin adını yazınız ve bu yöntemin askerî bir tepkiden farkını açıklayınız.", 8, "Boykot (3 puan). Silah kullanmadan, ekonomik yolla tepki gösterme; halkın kendi isteğiyle katılması gibi farklardan biri (5 puan)."),
  ("c", "Bu tepkinin Osmanlı toplumunda yeni gelişen bir anlayışı yansıttığı düşünülürse bu anlayışın ne olabileceğini yorumlayınız.", 8, "Halkın kamuoyu oluşturarak siyasete katılması, ekonomik/millî bilincin gelişmesi, yerli malı kullanma düşüncesinin doğması doğrultusundaki yanıtlar doğru kabul edilir.")],
 "1908 kayıpları iç karışıklıktan doğmuş; boykot kamuoyu bilincinin göstergesidir.", "a) İç karışıklıktan yararlanma b) Boykot; ekonomik, barışçıl c) Kamuoyu, millî ekonomi bilinci"))

# 13 demiryolları · zor
Y.append(M(13, "zor", "metin",
 "19. yüzyılın ikinci yarısında Osmanlı topraklarındaki ilk demiryolları çoğunlukla İngiliz, Fransız ve Alman şirketlerine verilen imtiyazlarla yapıldı. Örneğin İzmir-Aydın hattı bir İngiliz şirketi tarafından kuruldu. Hatlar genellikle tarım ürünlerinin bol olduğu bölgeleri limanlara bağlıyordu. Şirketlere, hattın her iki yanındaki madenleri işletme hakkı da tanındı.\n\nMetne göre aşağıdaki soruları yanıtlayınız.",
 [("a", "Hatların tarım bölgelerini limanlara bağlamasından hareketle Avrupalı şirketlerin amacını açıklayınız.", 6, "Ham maddeleri ucuza ve hızlıca limanlara, oradan Avrupa'ya taşımak; Avrupa mallarını iç bölgelere ulaştırmak doğrultusundaki yanıtlar doğru kabul edilir."),
  ("b", "Demiryollarının Osmanlı Devleti'ne sağladığı bir yararı yazınız.", 5, "Ulaşımın hızlanması, asker ve yük taşımanın kolaylaşması, bölgeler arası ticaretin artması gibi yanıtlardan biri."),
  ("c", "Madenlerin işletme hakkının yabancı şirketlere verilmesinin Osmanlı ekonomisine olası zararını değerlendiriniz.", 8, "Yer altı kaynaklarının kazancının yabancılara gitmesi, ekonomik bağımsızlığın zayıflaması, yabancıların ülke içinde nüfuz kazanması doğrultusundaki yanıtlar doğru kabul edilir.")],
 "Yabancı sermayeyle yapılan demiryolları Avrupa'nın ekonomik çıkarlarına hizmet etmiştir.", "a) Ham madde taşıma b) Ulaşım hızlandı c) Kaynaklar yabancılara, bağımsızlık zayıfladı"))

oyss_yaz(KL, "İTA.8.1.1", "Avrupa'daki Gelişmeler ve Osmanlı", "B", Y)
