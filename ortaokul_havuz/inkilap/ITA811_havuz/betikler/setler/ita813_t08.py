import sys, os; sys.path.insert(0, "/home/claude/fw/standart/araclar"); sys.path.insert(0, "/mnt/project-files/gorseller/inkilap/8")
from hv import *
import gkit as G
import ink_ortak as I
import importlib.util
spec = importlib.util.spec_from_file_location("v813", "/mnt/project-files/gorseller/inkilap/8/ITA.8.1.3/sahneler.py"); V = importlib.util.module_from_spec(spec); spec.loader.exec_module(V)
KL = "ITA813/T08"; g = KOK / KL / "gorseller"; g.mkdir(parents=True, exist_ok=True)
os.environ["VK_SVG"] = "0"
def kay(s, n): s.kaydet(str(g / str(n)), png_genislik=1600); return f"gorseller/{n}.png"
S = []
KZ = ("İTA.8.1.3", "Mustafa Kemal'in Fikir Hayatını Etkileyen Kişiler ve Olaylar")


# 1 K3 harita Londra–Selanik · zor
h = I.Harita((-8.0, 35.0, 32.0, 56.0), 1600).kara()
for (lo, la), r in (((-0.13, 51.51), "1"), ((2.35, 48.86), "2"), ((22.94, 40.64), "3"), ((28.97, 41.01), "4")): x, y = h.xy(lo, la); h.ham(I.halka_yazi(x, y, r, r=50, fs=48))
s = h.sahne(0)
S.append(Q(1, "görselli", "zor", "resim",
 "Yeni Osmanlılardan Namık Kemal ve Ziya Paşa, İstanbul'daki baskılardan kaçarak önce Fransa'nın başkentine, ardından İngiltere'nin başkentine gitti ve 1868'de burada Hürriyet gazetesini çıkardı. "
 "Mustafa Kemal ise 1907'de doğduğu şehirde İttihat ve Terakki Cemiyeti'ne katıldı.\n\n"
 "<b>Hürriyet gazetesinin çıkarıldığı şehir ile Mustafa Kemal'in İttihat ve Terakki Cemiyeti'ne katıldığı şehir haritada numaralarla gösterilen yerlerden hangileridir?</b>",
 ["1 ve 3", "2 ve 3", "1 ve 4", "2 ve 4"],
 "A", "Hürriyet gazetesi Londra'da çıkarılmıştır; Mustafa Kemal Selanik'te doğmuştur.", "İngiltere'nin başkenti → 1; Selanik → 3.", "Cevap 1 ve 3.",
 {"B": "2 Paris'tir; gazete İngiltere'de çıkmıştır.", "C": "4 İstanbul'dur; Mustafa Kemal Selanik'te doğmuştur.", "D": "İki şehir de yanlış."},
 beceri="harita okuma", mantik="K3", gorsel=kay(s, 1), cizim=ciz("harita", "Batı ve Güneydoğu Avrupa kara haritası; dört numaralı halka (yer adı yazılı değil).", "Claude (vektorkit harita)")))

# 2 K2 belge: İnsan ve Yurttaş Hakları Bildirgesi · kolay
s = I.belge(tur="eski")
I.doldur(s, ["İnsan ve Yurttaş Hakları Bildirgesi'nden (1789)\n\nMadde 1: İnsanlar, haklar bakımından özgür ve eşit doğarlar ve öyle yaşarlar.\n\nMadde 3: Egemenliğin temeli esas olarak ulusa dayanır."], fs=54)
S.append(Q(2, "görselli", "kolay", "resim",
 "Yukarıdaki belgede Fransız İhtilali sırasında yayımlanan İnsan ve Yurttaş Hakları Bildirgesi'nden bazı maddeler verilmiştir. Mustafa Kemal, gençlik yıllarında bu ihtilalin yaydığı fikirleri okuyarak öğrenmiştir.\n\n"
 "<b>Belgedeki maddelerde yer alan düşüncelerden biri aşağıdakilerden hangisidir?</b>",
 ["Yönetme yetkisinin kaynağının millet olması", "Yönetme yetkisinin babadan oğula hanedan üyelerine geçmesi",
  "İnsanların doğuştan farklı haklara sahip olması", "Halkın yönetimle ilgili kararlara hiç katılmaması"],
 "A", "“Egemenliğin temeli ulusa dayanır” ifadesi millî egemenliktir.", "Madde 3 → egemenlik ulusun.", "Cevap: yönetme yetkisinin kaynağı millet.",
 {"B": "Belge egemenliği ulusa bağlar.", "C": "Madde 1'in tersi.", "D": "Belgenin anlayışına aykırı."},
 beceri="belge yorumlama", mantik="K2", gorsel=kay(s, 2), cizim=ciz("belge", "Eski kâğıt üzerinde bildirgeden iki madde.", "Claude (vektorkit)")))

# 3 K8 kavram Osmanlı aydınları · kolay
b, hh = G.kavram("Mustafa Kemal'i etkileyen Osmanlı aydınları", ["Namık Kemal", "Tevfik Fikret", "Ziya Gökalp", "?"])
G.save(g / "3.svg", b, hh)
S.append(Q(3, "görselli", "kolay", "şema",
 "Yukarıdaki kavram haritasında Mustafa Kemal'in gençlik yıllarında eserlerini okuyarak etkilendiği bazı Osmanlı aydınları verilmiş, bir dal “?” ile boş bırakılmıştır.\n\n"
 "<b>“?” yerine aşağıdakilerden hangisi yazılmalıdır?</b>",
 ["Mehmet Emin Yurdakul", "Montesquieu", "Voltaire", "Rousseau"],
 "A", "Mehmet Emin Yurdakul Osmanlı aydınıdır; diğerleri Fransız düşünürlerdir.", "Osmanlı aydını → Mehmet Emin Yurdakul.", "Cevap Mehmet Emin Yurdakul.",
 {"B": "Fransız düşünürdür.", "C": "Fransız düşünürdür.", "D": "Fransız düşünürdür."},
 beceri="sınıflama", mantik="K8", gorsel="gorseller/3.svg", cizim=ciz("kavram haritası", "Merkez ve dört dal; biri '?'.")))

# 4 K1 öncüllü Islahat Fermanı · orta
S.append(Q(4, "öncüllü", "orta", "metin",
 "1856'da ilan edilen Islahat Fermanı ile Osmanlı Devleti'ndeki gayrimüslimlere Müslümanlarla eşit haklar tanındı. Osmanlı yöneticileri bu yolla farklı milletleri devlete bağlamayı umuyordu. "
 "Ferman, Avrupa devletlerinin baskısıyla ilan edilmişti. Ancak ilerleyen yıllarda Balkanlardaki ayrılıkçı hareketler devam etti. Mustafa Kemal, gençlik yıllarında bu gelişmelerin sonuçlarını yakından gözlemledi.\n\n"
 "Bu metne göre\nI. Osmanlı Devleti, farklı milletlerin devletten ayrılmasını önlemeye çalışmıştır.\nII. Islahat Fermanı'nın ilanında dış baskılar etkili olmuştur.\nIII. Islahat Fermanı'ndan sonra Balkanlardaki ayrılıkçı hareketler tamamen sona ermiştir.\n\n<b>yargılarından hangilerine ulaşılabilir?</b>",
 ["Yalnız I", "Yalnız III", "I ve II", "I, II ve III"],
 "C", "Eşit haklar milletleri bağlamak içindir; Avrupa baskısı dış etkendir; ayrılıkçı hareketler sürmüştür.", "I ✓, II ✓, III ✗.", "Cevap I ve II.",
 {"A": "II de metinde vardır.", "B": "Metnin tersidir.", "D": "III yanlıştır."},
 beceri="çıkarım", mantik="K1", kok_tipi="öncüllü"))

# 5 S1 bağımsız Balkan devletleri grafiği · zor
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
fig, ax = plt.subplots(figsize=(5.6, 3.2), dpi=280)
yl = ["1829", "1877", "1878", "1907", "1908"]; sy = [0, 1, 4, 4, 5]
ax.bar(yl, sy, color="#5b7db1", width=0.55)
for i, v in enumerate(sy): ax.text(i, v + 0.1, str(v), ha="center", fontsize=10, fontweight="bold")
ax.set_ylabel("Devlet sayısı", fontsize=10); ax.set_xlabel("Yıl", fontsize=10); ax.set_ylim(0, 6); ax.set_yticks(range(0, 7))
ax.set_title("Osmanlı Devleti'nden ayrılarak bağımsız olan Balkan devletlerinin sayısı", fontsize=10); [ax.spines[k].set_visible(False) for k in ("top", "right")]
fig.savefig(g / "5.png", bbox_inches="tight"); plt.close(fig)
S.append(Q(5, "grafikli", "zor", "grafik",
 "Yukarıdaki grafikte bazı yıllarda Osmanlı Devleti'nden ayrılarak bağımsızlığını kazanmış Balkan devletlerinin toplam sayısı gösterilmiştir. Mustafa Kemal 1881'de Selanik'te doğmuş, gençlik yıllarını Balkanlarda geçirmiştir.\n\n"
 "<b>Grafik ve bilgilerinize göre aşağıdakilerden hangisi söylenebilir?</b>",
 ["Mustafa Kemal, Fransız İhtilali'nin yaydığı milliyetçilik fikrinin Osmanlı Devleti'ni parçaladığı bir ortamda yetişmiştir.",
  "Mustafa Kemal doğduğunda Balkanlarda Osmanlı'dan ayrılmış hiçbir devlet yoktu.", "Balkan devletleri Osmanlı'dan aynı yıl içinde ayrılmıştır.",
  "1878'den sonra Osmanlı'dan hiçbir Balkan devleti ayrılmamıştır."],
 "A", "Milliyetçilik akımıyla Balkan milletleri birer birer bağımsızlığını kazanmış; Mustafa Kemal bu ortamda yetişmiştir.", "Sayı sürekli artıyor → parçalanma; 1881'de zaten 4 devlet var.", "Cevap: milliyetçiliğin devleti parçaladığı ortam.",
 {"B": "1878'de dört devlet bağımsızdı.", "C": "Farklı yıllarda ayrılmışlardır.", "D": "1908'de sayı 5'e çıkmıştır."},
 beceri="grafik yorumlama", mantik="S1", gorsel="gorseller/5.png", cizim=ciz("sütun grafiği", "1829:0, 1877:1, 1878:4, 1907:4, 1908:5 (Yunanistan 1830; Sırbistan, Karadağ, Romanya 1878; Bulgaristan 1908).", "matplotlib")))

# 6 K13 öğrenci kartları (hepsi doğru) · orta
b, hh = G.kartlar([("Elif", "Selanik'teki matbaalar ve gazeteler, yeni fikirlerin şehirde kolayca yayılmasını sağlamıştır.", 1),
                   ("Can", "Manastır'da Fransızcasını geliştirmesi, Mustafa Kemal'in Avrupalı düşünürleri okumasını kolaylaştırmıştır.", 0),
                   ("Defne", "Harbiye'de yasak yayınları gizlice okuması, Mustafa Kemal'in baskıcı yönetime karşı düşüncelerini güçlendirmiştir.", 3)])
G.save(g / "6.svg", b, hh)
S.append(Q(6, "görselli", "orta", "şema",
 "Öğrenciler, Mustafa Kemal'in gençlik yıllarında fikir hayatının gelişmesine katkı sağlayan etkenlerle ilgili yukarıdaki yorumları yapmıştır.\n\n<b>Hangi öğrencilerin yorumu doğrudur?</b>",
 ["Yalnız Can", "Elif ve Can", "Can ve Defne", "Elif, Can ve Defne"],
 "D", "Selanik'in yayın ortamı, Fransızca bilgisi ve gizli okumalar Mustafa Kemal'in fikir hayatını beslemiştir.", "Üç yorum da doğru.", "Cevap Elif, Can ve Defne.",
 {"A": "Elif ve Defne de doğrudur.", "B": "Defne de doğrudur.", "C": "Elif de doğrudur."},
 beceri="görüş değerlendirme", mantik="K13", gorsel="gorseller/6.svg", cizim=ciz("öğrenci kartları", "Üç öğrenci yorumu.")))

# 7 Tip3c İttihat ve Terakki'ye katılma · orta
S.append(Q(7, "bağlam", "orta", "metin",
 "Mustafa Kemal, 1907'de Selanik'e atanınca Şam'da kurduğu Vatan ve Hürriyet Cemiyeti'nin çalışmalarını burada sürdürmek istedi. Ancak Selanik'te meşrutiyeti yeniden ilan ettirmeyi amaçlayan güçlü bir örgüt olan İttihat ve Terakki Cemiyeti zaten yaygın biçimde çalışıyordu. "
 "Bunun üzerine Mustafa Kemal de İttihat ve Terakki Cemiyeti'ne katıldı.\n\n<b>Mustafa Kemal'in bu kararı vermesinin temel nedeni aşağıdakilerden hangisi olabilir?</b>",
 ["Ortak amaçlarına, güçlü bir örgüt içinde birlikte çalışarak daha kolay ulaşılabileceğini düşünmesi", "Meşrutiyet düşüncesinden vazgeçmiş olması",
  "Padişahın yetkilerini artırmak istemesi", "Askerlik mesleğinden ayrılmak istemesi"],
 "A", "Aynı amaca sahip güçlü bir örgütte güç birliği yapmak amaca ulaşmayı kolaylaştırır.", "Ortak amaç (meşrutiyet) + güçlü örgüt → katılım.", "Cevap: güç birliği.",
 {"B": "Cemiyetin amacı meşrutiyettir.", "C": "Meşrutiyet padişahın yetkilerini sınırlar.", "D": "Askerliğe devam etmiştir."},
 beceri="neden-sonuç", mantik="Tip3c", baglam=True))

# 8 K12 ağaç D-Y-D · orta
b, hh = G.agac(["Tevfik Fikret, Sis adlı şiirinde dönemin baskıcı ortamını eleştirmiştir.", "Ziya Gökalp, Osmanlıcılık akımının en önemli temsilcisidir.",
                "Namık Kemal'e eserlerindeki temalar nedeniyle “Vatan Şairi” denmiştir."])
G.save(g / "8.svg", b, hh)
S.append(Q(8, "görselli", "orta", "şema",
 "Yukarıdaki etkinlikte her ifade doğru (D) ya da yanlış (Y) olarak değerlendirilip oklar izlenerek bir çıkışa ulaşılmaktadır.\n\n<b>Bütün ifadeleri doğru değerlendiren bir öğrenci hangi çıkışa ulaşır?</b>",
 ["1", "3", "5", "7"], "B", "Fikret Sis'te baskıcı ortamı eleştirmiştir; Gökalp Türkçülüğün temsilcisidir; Namık Kemal Vatan Şairi'dir.", "D → Y → D.", "Cevap 3. çıkış.",
 {"A": "Y2 doğru sanılmış.", "C": "Y1 yanlış, Y2 doğru sanılmış.", "D": "Y1 yanlış sanılmış."},
 beceri="bilgi değerlendirme", mantik="K12", gorsel="gorseller/8.svg", cizim=ciz("D/Y ağacı", "Üç yargı, sekiz çıkış.")))

# 9 K9 D/Y dizisi · kolay
b, hh = G.numarali("Ali'nin notları: Kanun-i Esasi ve meclis", ["Kanun-i Esasi 1876'da ilan edildi.", "Meclis-i Mebusan 1878'de II. Abdülhamit tarafından kapatıldı.",
                   "Meclis, II. Meşrutiyet ilan edilene kadar kapalı kaldı.", "Kanun-i Esasi ile padişahlık kaldırıldı."])
G.save(g / "9.svg", b, hh)
S.append(Q(9, "görselli", "kolay", "şema",
 "Ali, Mustafa Kemal'in doğumundan önce başlayan ve gençlik yıllarını etkileyen gelişmelerle ilgili yukarıdaki notları almıştır.\n\n<b>Notları sırasıyla doğru (D) ya da yanlış (Y) olarak değerlendiren bir öğrenci aşağıdakilerden hangisine ulaşır?</b>",
 ["D, D, D, Y", "D, Y, D, Y", "D, D, Y, D", "Y, D, D, Y"],
 "A", "Kanun-i Esasi padişahlığı kaldırmamış, padişahın yanında meclisi kurmuştur; diğer notlar doğrudur.", "1 D, 2 D, 3 D, 4 Y.", "Cevap D, D, D, Y.",
 {"B": "2 yanlış sanılmış.", "C": "3 ve 4 ters değerlendirilmiş.", "D": "1 yanlış sanılmış."},
 beceri="bilgi değerlendirme", mantik="K9", gorsel="gorseller/9.svg", cizim=ciz("numaralı not kartı", "1–4 not.")))

# 10 K4 olumsuz uzun şıklı · kolay
S.append(Q(10, "uzun şıklı", "kolay", "metin",
 "Mustafa Kemal, gençlik yıllarında farklı etkenler sayesinde dönemin yeni fikirleriyle tanışmıştır.\n\n"
 "<b>Aşağıdakilerden hangisi Mustafa Kemal'in gençlik yıllarında yeni fikirlerle tanışmasını sağlayan etkenler arasında gösterilemez?</b>",
 ["Fransızca öğrenerek Avrupalı düşünürlerin eserlerini kendi dillerinden okuyabilmesi",
  "Avrupa ile sıkı bağları olan Selanik gibi bir liman şehrinde doğup büyümesi",
  "Askerî okullarda arkadaşlarıyla birlikte yasak yayınları okuyup tartışması",
  "Gençlik yıllarının tamamını dış dünyayla hiçbir bağlantısı olmayan küçük bir köyde geçirmesi"],
 "D", "Mustafa Kemal Selanik, Manastır, İstanbul gibi büyük şehirlerde yetişmiştir.", "Kapalı köy yaşamı onun hayatına uymaz.", "Cevap: küçük köy.",
 {"A": "Fransızca bilgisi etkendir.", "B": "Selanik ortamı etkendir.", "C": "Gizli okumalar etkendir."},
 beceri="bilgi değerlendirme", mantik="K4", kok_tipi="olumsuz"))

# 11 H1 olgu · kolay
S.append(Q(11, "bağlam", "kolay", "metin",
 "Zeynep, Mustafa Kemal'in gençlik yıllarında şiirlerini okuduğu Tevfik Fikret hakkında bir pano hazırlamaktadır. Panoya yalnızca kişisel yorum içermeyen, kanıtlanabilir bilgileri yazmak istemektedir.\n\n"
 "<b>Zeynep, aşağıdaki ifadelerden hangisini panoya yazmalıdır?</b>",
 ["Tevfik Fikret, Sis adlı şiirini 1902 yılında yazmıştır.", "Tevfik Fikret, Türk edebiyatının gelmiş geçmiş en büyük şairidir.",
  "Sis, okunması gereken en etkileyici şiirdir.", "Tevfik Fikret'in şiirleri, Namık Kemal'in şiirlerinden daha güzeldir."],
 "A", "Eserin adı ve yazılış yılı belgelerle doğrulanabilir.", "A olgu; diğerleri değerlendirme.", "Cevap: Sis 1902.",
 {"B": "“En büyük” yorumdur.", "C": "“En etkileyici” yorumdur.", "D": "“Daha güzel” yorumdur."},
 beceri="bilgi-yorum ayırt etme", mantik="H1", baglam=True))

# 12 Tip3k analoji · zor
S.append(Q(12, "uzun şıklı", "zor", "metin",
 "Mustafa Kemal, Avrupalı düşünürlerin eserlerini çevirilerini beklemeden okuyabilmek için gençlik yıllarında Fransızca öğrenmeye büyük önem verdi. Böylece bu fikirleri aracısız olarak, doğrudan kaynağından öğrenme imkânı buldu.\n\n"
 "<b>Aşağıdakilerden hangisi Mustafa Kemal'in bu tutumuna en çok benzemektedir?</b>",
 ["Bir öğrencinin, ilgilendiği bilim alanındaki yeni makaleleri çevrilmesini beklemeden okuyabilmek için İngilizce öğrenmesi",
  "Bir öğrencinin, yabancı bir filmi yalnızca arkadaşlarının anlattıklarından dinleyerek öğrenmeye çalışması",
  "Bir öğrencinin, okuması gereken kitabın yalnızca arka kapak yazısını okuyarak ödevini hazırlaması",
  "Bir öğrencinin, merak ettiği konuyu araştırmak yerine başkalarının yorumlarını olduğu gibi kabul etmesi"],
 "A", "Bilgiye aracısız, doğrudan kaynağından ulaşmak için dil öğrenmek.", "Fransızca → İngilizce; çeviri beklememe.", "Cevap: İngilizce öğrenen öğrenci.",
 {"B": "Bilgiyi aracıdan alıyor.", "C": "Kaynağı okumuyor.", "D": "Araştırmıyor."},
 beceri="benzerlik kurma", mantik="Tip3k"))

# 13 K5 Venn iki cemiyet · orta
b, hh = G.venn("Vatan ve Hürriyet", "İttihat ve Terakki", ["1906, Şam", "Mustafa Kemal kurdu"], ["?"], ["1889, İstanbul", "Askerî Tıbbiye öğrencileri kurdu"])
G.save(g / "13.svg", b, hh)
S.append(Q(13, "görselli", "orta", "şema",
 "Yukarıdaki şemada Mustafa Kemal'in gençlik yıllarında üyesi olduğu iki cemiyete ait bazı bilgiler verilmiş, iki cemiyetin ortak özelliği “?” ile boş bırakılmıştır.\n\n<b>“?” yerine aşağıdakilerden hangisi yazılabilir?</b>",
 ["Padişahın baskıcı yönetimine karşı gizli olarak kurulması", "Askerî Tıbbiye öğrencileri tarafından kurulması",
  "Mustafa Kemal tarafından kurulması", "Cumhuriyet'in ilanından sonra kurulması"],
 "A", "İki cemiyet de II. Abdülhamit döneminin baskıcı ortamında gizlice kurulmuştur.", "Ortak: gizli, baskıya karşı.", "Cevap: gizli kuruluş.",
 {"B": "Yalnızca İttihat ve Terakki'ye aittir.", "C": "Yalnızca Vatan ve Hürriyet'e aittir.", "D": "İkisi de Cumhuriyet'ten önce kurulmuştur."},
 beceri="karşılaştırma", mantik="K5", gorsel="gorseller/13.svg", cizim=ciz("Venn şeması", "İki küme, ortak alan '?'.")))

# 14 K6 eser-özellik eşleştirme · zor
b, hh = G.eslestir([("I", "Tercüman-ı Ahval"), ("II", "Takvim-i Vekayi"), ("III", "Vatan yahut Silistre"), ("IV", "Han-ı Yağma")],
                   [("a", "Namık Kemal'in vatan sevgisini işleyen tiyatro eseri"), ("b", "Osmanlı Devleti'nin ilk resmî gazetesi"),
                    ("c", "Tevfik Fikret'in haksız kazancı eleştiren şiiri"), ("d", "Şinasi'nin çıkardığı ilk özel Türkçe gazete")], "Eser / Yayın", "Özelliği")
G.save(g / "14.svg", b, hh)
S.append(Q(14, "görselli", "zor", "şema",
 "Mustafa Kemal'in gençlik yıllarında fikir hayatını besleyen bazı yayın ve eserler ile özellikleri yukarıda karışık olarak verilmiştir.\n\n<b>Yayın ve eserler ile özellikleri doğru eşleştirildiğinde aşağıdakilerden hangisi elde edilir?</b>",
 ["I-d, II-b, III-a, IV-c", "I-b, II-d, III-a, IV-c", "I-d, II-b, III-c, IV-a", "I-d, II-a, III-b, IV-c"],
 "A", "Tercüman-ı Ahval Şinasi'nin özel gazetesi, Takvim-i Vekayi ilk resmî gazete, Vatan yahut Silistre Namık Kemal'in oyunu, Han-ı Yağma Fikret'in şiiridir.", "I-d, II-b, III-a, IV-c.", "Cevap I-d, II-b, III-a, IV-c.",
 {"B": "İki gazete karıştırılmış.", "C": "Namık Kemal ile Fikret'in eserleri karıştırılmış.", "D": "Resmî gazete ile tiyatro eseri karıştırılmış."},
 beceri="eşleştirme", mantik="K6", gorsel="gorseller/14.svg", cizim=ciz("eşleştirme tablosu", "Dört yayın/eser, dört özellik.")))

for n, hd in [(1, "C"), (5, "B"), (7, "D"), (11, "C"), (12, "B"), (14, "D")]: tasi(S[n - 1], hd)
set_yaz(KL, KZ[0], KZ[1], 8, S, eski=True)
