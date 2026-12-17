import sys, os; sys.path.insert(0, "/home/claude/fw/standart/araclar"); sys.path.insert(0, "/mnt/project-files/gorseller/inkilap/8")
from hv import *
import gkit as G
import ink_ortak as I
import importlib.util
spec = importlib.util.spec_from_file_location("v813", "/mnt/project-files/gorseller/inkilap/8/ITA.8.1.3/sahneler.py"); V = importlib.util.module_from_spec(spec); spec.loader.exec_module(V)
KL = "ITA813/T04"; g = KOK / KL / "gorseller"; g.mkdir(parents=True, exist_ok=True)
os.environ["VK_SVG"] = "0"
def kay(s, n): s.kaydet(str(g / str(n)), png_genislik=1600); return f"gorseller/{n}.png"
S = []
KZ = ("İTA.8.1.3", "Mustafa Kemal'in Fikir Hayatını Etkileyen Kişiler ve Olaylar")

# 1 Tip3k Rousseau · orta
s = V.V08(); s.ekle(I.yazi(330, 180, 740, 100, "Du contrat social", 56, renk="#FFFFFF", kalin=True), I.yazi(330, 340, 480, 100, "J.-J. Rousseau", 48, renk="#FFFFFF", kalin=True))
S.append(Q(1, "görselli", "orta", "resim",
 "Yukarıdaki görselde tahtada Fransız düşünür Rousseau'nun Toplum Sözleşmesi adlı eserinin özgün adı yazılıdır. Rousseau bu eserinde egemenliğin tek bir kişiye değil, halka ait olması gerektiğini savunmuştur. "
 "Mustafa Kemal de gençlik yıllarında bu eseri okumuştur.\n\n<b>Bu düşüncenin Mustafa Kemal'in sonraki uygulamalarına yansıması aşağıdakilerden hangisidir?</b>",
 ["“Egemenlik kayıtsız şartsız milletindir.” ilkesiyle Türkiye Büyük Millet Meclisinin açılması", "Ölçü birimlerinde metre ve kilogramın kabul edilmesi",
  "Demir yolu yapımına önem verilmesi", "Şapka Kanunu'nun çıkarılması"],
 "A", "Halk egemenliği düşüncesi TBMM'nin açılması ve millî egemenlik ilkesinde somutlaşmıştır.", "Egemenlik halka ait → millî egemenlik, TBMM.", "Cevap A.",
 {"B": "Ölçü birliği; egemenlikle ilgisiz.", "C": "Ekonomi-ulaşım.", "D": "Toplumsal alanda bir düzenleme."},
 beceri="ilişkilendirme", mantik="Tip3k", gorsel=kay(s, 1), cizim=ciz("sahne", "Sınıfta tahtada Fransızca eser adı ve yazar adı, öğretmen, sıralar.", "Claude (vektorkit karma)")))

# 2 K12 ağaç · kolay
b, hh = G.agac(["Namık Kemal, Hürriyet adlı bir gazete çıkarmıştır.", "Tevfik Fikret, Haluk'un Defteri'nde gençlere bilimi ve çalışmayı öğütlemiştir.",
                "Mehmet Emin Yurdakul, şiirlerinde ağır Arapça ve Farsça sözcükler kullanmıştır."])
G.save(g / "2.svg", b, hh)
S.append(Q(2, "görselli", "kolay", "şema",
 "Yukarıdaki etkinlikte her ifade doğru (D) ya da yanlış (Y) olarak değerlendirilip oklar izlenerek bir çıkışa ulaşılmaktadır.\n\n<b>Bütün ifadeleri doğru değerlendiren bir öğrenci hangi çıkışa ulaşır?</b>",
 ["1", "2", "3", "4"], "B", "Namık Kemal Hürriyet gazetesini çıkarmıştır; Haluk'un Defteri gençliğe bilimi öğütler; Mehmet Emin sade Türkçe kullanmıştır.", "D → D → Y.", "Cevap B (2. çıkış).",
 {"A": "Y3 doğru sanılmış.", "C": "Y2 yanlış, Y3 doğru sanılmış.", "D": "Y2 yanlış sanılmış."},
 beceri="bilgi değerlendirme", mantik="K12", gorsel="gorseller/2.svg", cizim=ciz("D/Y ağacı", "Üç yargı, sekiz çıkış.")))

# 3 K13 V11 (2. kullanım) · orta
s = V.V11(); I.doldur(s, ["Meşrutiyet ile halk, seçtiği temsilciler aracılığıyla yönetime katılmaya başladı.", "Meşrutiyet ile padişahlık kaldırıldı ve cumhuriyet kuruldu."], fs=40)
S.append(Q(3, "görselli", "orta", "resim",
 "Emre ve Elif (soldan sağa), Mustafa Kemal'in fikir hayatını etkileyen meşrutiyet yönetimiyle ilgili yukarıdaki görüşleri dile getirmiştir.\n\n<b>Öğrencilerin görüşleriyle ilgili aşağıdakilerden hangisi doğrudur?</b>",
 ["Yalnız Emre'nin görüşü doğrudur.", "Yalnız Elif'in görüşü doğrudur.", "İki öğrencinin görüşü de doğrudur.", "İki öğrencinin görüşü de yanlıştır."],
 "A", "Meşrutiyette padişah yönetimin başında kalır; halk seçtiği meclisle yönetime katılır. Cumhuriyet 1923'te ilan edilmiştir.", "Emre ✓, Elif ✗.", "Cevap A.",
 {"B": "Meşrutiyette padişahlık sürer.", "C": "Elif yanlıştır.", "D": "Emre doğrudur."},
 beceri="görüş değerlendirme", mantik="K13", gorsel=kay(s, 3), cizim=ciz("öğrenciler ve balonlar", "İki öğrenci, balonlarda görüşler.", "Claude (vektorkit karma)")))

# 4 S1 meclis · orta
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
fig, ax = plt.subplots(figsize=(6.6, 3.4), dpi=250)
gr = ["Türk", "Arap", "Arnavut", "Rum", "Ermeni", "Diğer"]; val = [142, 60, 25, 23, 12, 13]
ax.bar(gr, val, color="#c9dcef", edgecolor="#333", width=0.55)
for x, v in enumerate(val): ax.text(x, v + 3, str(v), ha="center", fontsize=8)
ax.set_ylabel("Milletvekili sayısı (yaklaşık)"); ax.set_ylim(0, 165); ax.grid(axis="y", color="#ddd"); ax.set_axisbelow(True); [ax.spines[k].set_visible(False) for k in ("top", "right")]
fig.savefig(g / "4.png", bbox_inches="tight"); plt.close(fig)
S.append(Q(4, "grafikli", "orta", "grafik",
 "Yukarıdaki grafikte II. Meşrutiyet'in ilanından sonra 1908'de açılan Meclis-i Mebusandaki milletvekillerinin topluluklara göre yaklaşık dağılımı gösterilmiştir.\n\n<b>Grafiğe göre aşağıdakilerden hangisi söylenebilir?</b>",
 ["Mecliste farklı milletlerden temsilciler bulunmaktadır.", "Meclisteki milletvekillerinin tamamı Türk'tür.", "Rum milletvekillerinin sayısı Arap milletvekillerinden fazladır.", "Mecliste hiç Ermeni milletvekili yoktur."],
 "A", "Osmanlı meclisi devletin çok uluslu yapısını yansıtıyordu.", "Altı farklı grup → farklı milletler.", "Cevap A.",
 {"B": "Grafikle çelişir.", "C": "Rum 23 < Arap 60.", "D": "Ermeni 12."},
 beceri="grafik okuma", mantik="S1", gorsel="gorseller/4.png", cizim=ciz("sütun grafiği", "Topluluklara göre milletvekili sayıları (yaklaşık).", "matplotlib")))

# 5 K1 dört kapak · kolay
b, hh = G.olay_kartlari(["Namık Kemal", "Tevfik Fikret", "Ziya Gökalp", "Mehmet Emin Yurdakul"])
G.save(g / "5.svg", b, hh)
S.append(Q(5, "öncüllü", "kolay", "şema",
 "Yukarıdaki kartlarda Mustafa Kemal'in fikir hayatını etkileyen dört yazarın adı verilmiştir.\n\n"
 "<b>Bu yazarlardan hangileri eserlerinde özellikle Türk milletinin kimliğini, dilini ve kültürünü öne çıkarmıştır?</b>",
 ["I ve II", "II ve III", "III ve IV", "I ve IV"],
 "C", "Ziya Gökalp Türkçülüğün fikir öncüsü, Mehmet Emin Yurdakul millî ve sade Türkçe şiirin öncüsüdür.", "III ve IV.", "Cevap C.",
 {"A": "Namık Kemal vatan-hürriyet, Tevfik Fikret akıl-bilim temasıyla öne çıkar.", "B": "Tevfik Fikret Türkçülükle öne çıkmaz.", "D": "Namık Kemal Osmanlı vatanı ve hürriyet temasıyla öne çıkar."},
 beceri="ilişkilendirme", mantik="K1", kok_tipi="öncüllü", gorsel="gorseller/5.svg", cizim=ciz("numaralı kartlar", "I–IV dört yazar adı.")))

# 6 K8 zaman · orta
b, hh = G.zaman([("1789", "Fransız İhtilali başladı."), ("1876", "I. Meşrutiyet ilan edildi, Kanun-i Esasi kabul edildi."), ("1878", "?"),
                 ("1908", "II. Meşrutiyet ilan edildi."), ("1909", "31 Mart Olayı yaşandı.")])
G.save(g / "6.svg", b, hh)
S.append(Q(6, "görselli", "orta", "şema",
 "Yukarıdaki zaman şeridinde Mustafa Kemal'in fikir hayatını etkileyen bazı gelişmeler verilmiş, 1878 yılındaki gelişme “?” ile boş bırakılmıştır.\n\n<b>“?” yerine aşağıdakilerden hangisi yazılmalıdır?</b>",
 ["II. Abdülhamit'in Meclis-i Mebusanı kapatması", "Vatan ve Hürriyet Cemiyeti'nin kurulması", "Türkiye Büyük Millet Meclisinin açılması", "Balkan Savaşları'nın başlaması"],
 "A", "II. Abdülhamit 1878'de Osmanlı-Rus Savaşı'nı gerekçe göstererek meclisi kapatmış, Kanun-i Esasi'yi askıya almıştır.", "1876 meclis açıldı → 1878 kapatıldı → 1908 yeniden açıldı.", "Cevap A.",
 {"B": "1906.", "C": "1920.", "D": "1912."},
 beceri="kronoloji", mantik="K8", gorsel="gorseller/6.svg", cizim=ciz("zaman şeridi", "Beş satır, 1878 '?'.")))

# 7 Tip3c · orta
S.append(Q(7, "bağlam", "orta", "metin",
 "II. Abdülhamit 1878'de meclisi kapattıktan sonra ülkeyi uzun yıllar meclissiz yönetti. Bu dönemde gazeteler sıkı denetlendi, yönetimi eleştirenler sürgüne gönderildi. "
 "Bunun üzerine meşrutiyeti yeniden kurmak isteyen aydınlar ve genç subaylar gizli cemiyetler kurmaya başladı.\n\n<b>Metne göre gizli cemiyetlerin kurulmasının temel nedeni aşağıdakilerden hangisidir?</b>",
 ["Yönetimin baskıcı tutumu nedeniyle düşüncelerin açıkça ifade edilememesi", "Meclisin çok sık toplanması", "Gazetelerin sayısının çok artması", "Padişahın yetkilerinin azaltılmış olması"],
 "A", "Baskı ve sansür, muhalefeti gizli örgütlenmeye yöneltmiştir.", "Meclissiz yönetim + sansür + sürgün → gizli cemiyet.", "Cevap A.",
 {"B": "Meclis kapalıydı.", "C": "Gazeteler denetleniyordu.", "D": "Yetkiler fazlaydı."},
 beceri="neden-sonuç", mantik="Tip3c", baglam=True))

# 8 K2 Namık Kemal · kolay
S.append(Q(8, "bağlam", "kolay", "metin",
 "Namık Kemal, şiirlerinde ve tiyatro eserlerinde “vatan” kavramını sık sık işlemiş, vatan sevgisini ve vatan için fedakârlığı halka sevdirmeye çalışmıştır. Vatan yahut Silistre adlı oyunu sahnelendiğinde seyirciler büyük bir coşku yaşamıştır.\n\n"
 "<b>Namık Kemal'in eserlerinin Mustafa Kemal'e en önemli etkisi aşağıdakilerden hangisi olmuştur?</b>",
 ["Vatanseverlik duygusunun güçlenmesi", "Ticarete ilgi duyması", "Yabancı dil öğrenmekten vazgeçmesi", "Tiyatro oyuncusu olmaya karar vermesi"],
 "A", "Namık Kemal'in vatan temalı eserleri Mustafa Kemal'in vatanseverliğini beslemiştir.", "Vatan sevgisi → vatanseverlik.", "Cevap A.",
 {"B": "İlgisiz.", "C": "İlgisiz.", "D": "Asker olmuştur."},
 beceri="çıkarım", mantik="K2", baglam=True))

# 9 K2 V02 (2. kullanım) · zor
s = V.V02(); I.doldur(s, ["Harbiye, öğrenci gazetesi"], fs=44, kalin=True)
S.append(Q(9, "görselli", "zor", "resim",
 "Mustafa Kemal, Harbiye'de okurken arkadaşlarıyla yukarıdaki görseldekine benzer el yazısı bir gazete hazırlamış; düşüncelerini yazıyla paylaşmanın etkisini erken yaşta görmüştür.\n\n"
 "<b>Mustafa Kemal'in gençlik yıllarındaki bu deneyiminin Millî Mücadele yıllarına yansıması aşağıdakilerden hangisidir?</b>",
 ["Millî Mücadele'yi halka duyurmak için Ankara'da Hâkimiyet-i Milliye gazetesini çıkarması", "Sakarya Meydan Muharebesi'nde başkomutan olması",
  "Misak-ı Millî'nin son Osmanlı Mebusan Meclisinde kabul edilmesi", "Mudanya Ateşkes Antlaşması'nın imzalanması"],
 "A", "Mustafa Kemal Millî Mücadele'de basını halkı bilgilendirmek ve birleştirmek için kullanmıştır.", "Gazete deneyimi → Hâkimiyet-i Milliye.", "Cevap A.",
 {"B": "Askerî bir görevdir; yayınla ilgisi yok.", "C": "Meclis kararıdır.", "D": "Diplomatik bir gelişmedir."},
 beceri="ilişkilendirme", mantik="K2", gorsel=kay(s, 9), cizim=ciz("sahne", "Masa üstünde el yazılı üç kâğıt, divit ve lamba; altta etiket kutusu.", "Claude (vektorkit karma)")))

# 10 K4 olumsuz uzun şıklı · zor
S.append(Q(10, "uzun şıklı", "zor", "metin",
 "1908'de II. Meşrutiyet'in ilan edilmesiyle Osmanlı Devleti'nde siyasi ve toplumsal hayatta önemli değişiklikler yaşandı. Mustafa Kemal de bu dönemin gelişmelerini yakından izledi.\n\n"
 "<b>Aşağıdakilerden hangisi II. Meşrutiyet döneminde yaşanan gelişmelerden biri değildir?</b>",
 ["Kapalı olan Meclis-i Mebusanın yeniden açılarak milletvekillerinin seçimle belirlenmesi",
  "Basın üzerindeki sansürün kalkmasıyla çok sayıda yeni gazete ve derginin yayımlanmaya başlaması",
  "Farklı görüşleri savunan siyasi partilerin ve cemiyetlerin kurularak açıkça faaliyet göstermesi",
  "Saltanatın kaldırılarak devletin yönetim biçiminin cumhuriyet olarak ilan edilmesi"],
 "D", "Saltanat 1922'de kaldırılmış, Cumhuriyet 1923'te ilan edilmiştir.", "D, Meşrutiyet döneminden sonradır.", "Cevap D.",
 {"A": "1908 gelişmesi.", "B": "1908 gelişmesi.", "C": "Meşrutiyet dönemi gelişmesi."},
 beceri="bilgi değerlendirme", mantik="K4", kok_tipi="olumsuz"))

# 11 H1 numaralı · kolay
b, hh = G.numarali("Can'ın Tevfik Fikret notları", ["Tevfik Fikret, Haluk'un Defteri adlı eseri yazmıştır.", "Tevfik Fikret, Türk edebiyatının gelmiş geçmiş en büyük şairidir.",
                   "Tevfik Fikret, Han-ı Yağma şiirinde haksız kazancı eleştirmiştir.", "Tevfik Fikret, 1915 yılında ölmüştür."])
G.save(g / "11.svg", b, hh)
S.append(Q(11, "görselli", "kolay", "şema",
 "Can, Tevfik Fikret hakkında yukarıdaki notları almıştır.\n\n<b>Can'ın notlarından hangisi kişisel yorum içermektedir?</b>",
 ["1", "2", "3", "4"], "B", "“Gelmiş geçmiş en büyük” ifadesi kişisel bir değerlendirmedir.", "2 → yorum.", "Cevap B.",
 {"A": "Kanıtlanabilir bilgi.", "C": "Kanıtlanabilir bilgi.", "D": "Kanıtlanabilir bilgi."},
 beceri="bilgi-yorum ayırt etme", mantik="H1", gorsel="gorseller/11.svg", cizim=ciz("numaralı not kartı", "1–4 not.")))

# 12 K10 hata bulma · kolay
b, hh = G.numarali("Defne'nin Ziya Gökalp notları", ["Türkçülük akımının fikir öncüsüdür.", "“Türkleşmek, İslamlaşmak, Muasırlaşmak” adlı bir eser yazmıştır.",
                   "Kültür (hars) ile medeniyet arasında ayrım yapmıştır.", "Fransız İhtilali'ni başlatan düşünürlerdendir."])
G.save(g / "12.svg", b, hh)
S.append(Q(12, "görselli", "kolay", "şema",
 "Defne, Ziya Gökalp ile ilgili yukarıdaki notları almıştır.\n\n<b>Defne'nin notlarındaki bilgi hatası hangi numaralı cümlededir?</b>",
 ["1", "2", "3", "4"], "D", "Fransız İhtilali 1789'dadır; Ziya Gökalp 1876'da doğmuştur.", "4 yanlış.", "Cevap D.",
 {"A": "Doğru bilgi.", "B": "Doğru bilgi.", "C": "Doğru bilgi."},
 beceri="hata bulma", mantik="K10", gorsel="gorseller/12.svg", cizim=ciz("numaralı not kartı", "1–4 not.")))

# 13 K9 D/Y tablosu · zor
b, hh = G.tablo_svg(["No", "İfade", "D / Y"], [["1", "Fransız İhtilali 1789'da başlamıştır.", "……"], ["2", "I. Meşrutiyet 1876'da ilan edilmiştir.", "……"],
                    ["3", "31 Mart Olayı meşrutiyeti desteklemek için çıkarılmıştır.", "……"], ["4", "Vatan ve Hürriyet Cemiyeti İstanbul'da kurulmuştur.", "……"]], colw=[40, 290, 58])
G.save(g / "13.svg", b, hh)
S.append(Q(13, "görselli", "zor", "tablo",
 "Yukarıdaki tabloda verilen ifadeler doğru (D) ya da yanlış (Y) olarak değerlendirilecektir.\n\n<b>Bütün ifadeleri doğru değerlendiren bir öğrenci, 1'den 4'e kadar hangi sırayla işaretleme yapar?</b>",
 ["D, D, Y, Y", "D, Y, D, Y", "Y, D, Y, D", "D, D, D, Y"],
 "A", "1 ve 2 doğrudur; 31 Mart meşrutiyete karşıdır; cemiyet Şam'da kurulmuştur.", "D, D, Y, Y.", "Cevap A.",
 {"B": "2 ve 3 ters.", "C": "1 ve 4 ters.", "D": "3 yanlış değerlendirilmiş."},
 beceri="bilgi değerlendirme", mantik="K9", gorsel="gorseller/13.svg", cizim=ciz("tablo", "Dört ifade, boş D/Y sütunu.")))

# 14 Tip3k uzun şıklı · zor
S.append(Q(14, "uzun şıklı", "zor", "metin",
 "Mehmet Emin Yurdakul, şiirlerini halkın konuştuğu sade Türkçeyle ve hece ölçüsüyle yazmış; edebiyatın yalnızca aydınlara değil, bütün halka seslenmesi gerektiğini savunmuştur.\n\n"
 "<b>Bu anlayışın Cumhuriyet dönemindeki yansımalarından biri aşağıdakilerden hangisidir?</b>",
 ["Türkçenin sadeleştirilmesi ve halkın okuryazar olması için dil çalışmalarının yapılması",
  "Yabancı devletlere tanınan ekonomik ayrıcalıkların kaldırılarak gümrük bağımsızlığının sağlanması",
  "Ülkenin dört bir yanına demir yolu yapılarak şehirler arasındaki ulaşımın hızlandırılması",
  "Ölçü ve tartı birimlerinde uluslararası sisteme uyum sağlanarak metre ve kilogramın kabul edilmesi"],
 "A", "Halkın anlayacağı sade dil anlayışı Cumhuriyet'in dil çalışmalarına yansımıştır.", "Sade Türkçe → dil çalışmaları.", "Cevap A.",
 {"B": "Ekonomi alanı.", "C": "Ulaşım alanı.", "D": "Ölçü birliği."},
 beceri="ilişkilendirme", mantik="Tip3k"))

for n, hd in [(3, "C"), (4, "D"), (6, "B"), (7, "C"), (8, "D"), (14, "B")]: tasi(S[n - 1], hd)
set_yaz(KL, KZ[0], KZ[1], 4, S, eski=True)
