import sys, os; sys.path.insert(0, "/home/claude/fw/standart/araclar"); sys.path.insert(0, "/mnt/project-files/gorseller/inkilap/8")
from hv import *
import gkit as G
import ink_ortak as I
import importlib.util
spec = importlib.util.spec_from_file_location("v813", "/mnt/project-files/gorseller/inkilap/8/ITA.8.1.3/sahneler.py"); V = importlib.util.module_from_spec(spec); spec.loader.exec_module(V)
KL = "ITA813/T06"; g = KOK / KL / "gorseller"; g.mkdir(parents=True, exist_ok=True)
os.environ["VK_SVG"] = "0"
def kay(s, n): s.kaydet(str(g / str(n)), png_genislik=1600); return f"gorseller/{n}.png"
S = []
KZ = ("İTA.8.1.3", "Mustafa Kemal'in Fikir Hayatını Etkileyen Kişiler ve Olaylar")


# 1 K6 fikir akımları eşleştirme · orta
b, hh = G.eslestir([("I", "Osmanlıcılık"), ("II", "İslamcılık"), ("III", "Batıcılık"), ("IV", "Türkçülük")],
                   [("a", "Müslüman toplulukları din birliği etrafında toplamak"), ("b", "Bilimde ve teknikte ilerleyen Avrupa'yı örnek almak"),
                    ("c", "Farklı milletleri ortak vatandaşlık bağıyla bir arada tutmak"), ("d", "Türklerin dilini, tarihini ve kültürünü öne çıkarmak")], "Fikir akımı", "Amacı")
G.save(g / "1.svg", b, hh)
S.append(Q(1, "görselli", "orta", "şema",
 "Mustafa Kemal'in gençlik yıllarında Osmanlı aydınları, devleti yıkılmaktan kurtarmak için farklı fikir akımları ortaya koymuş; Mustafa Kemal de bu tartışmaları yakından izlemiştir. Yukarıda bu fikir akımları ile amaçları karışık olarak verilmiştir.\n\n"
 "<b>Fikir akımları ile amaçları doğru eşleştirildiğinde aşağıdakilerden hangisi elde edilir?</b>",
 ["I-c, II-a, III-b, IV-d", "I-a, II-c, III-b, IV-d", "I-c, II-a, III-d, IV-b", "I-b, II-a, III-c, IV-d"],
 "A", "Osmanlıcılık ortak vatandaşlık, İslamcılık din birliği, Batıcılık Avrupa'yı örnek alma, Türkçülük Türk kültürünü öne çıkarma amacı taşır.", "I-c, II-a, III-b, IV-d.", "Cevap I-c, II-a, III-b, IV-d.",
 {"B": "Osmanlıcılık ile İslamcılık karıştırılmış.", "C": "Batıcılık ile Türkçülük karıştırılmış.", "D": "Osmanlıcılık ile Batıcılık karıştırılmış."},
 beceri="eşleştirme", mantik="K6", gorsel="gorseller/1.svg", cizim=ciz("eşleştirme tablosu", "Dört fikir akımı, dört amaç.")))

# 2 K2 Meşrutiyet kutlaması V06 · orta
s = V.V06(); I.doldur(s, ["YAŞASIN MEŞRUTİYET"], fs=40, kalin=True)
S.append(Q(2, "görselli", "orta", "resim",
 "Yukarıdaki görselde 1908'de II. Meşrutiyet'in ilanı üzerine yapılan kutlamalar canlandırılmıştır. Meşrutiyetin ilanıyla basın üzerindeki sansür kaldırılmış, kısa sürede çok sayıda yeni gazete ve dergi yayımlanmaya başlamıştır. "
 "Bu yayınlarda devletin geleceğiyle ilgili farklı görüşler açıkça tartışılmış, Mustafa Kemal de bu tartışmaları yakından izlemiştir.\n\n"
 "<b>Bu gelişmenin Mustafa Kemal'in fikir hayatına katkısı aşağıdakilerden hangisidir?</b>",
 ["Farklı fikir akımlarının serbestçe tartışıldığı bir ortamda düşüncelerini geliştirme imkânı bulması", "Askerlik mesleğini bırakarak gazeteciliğe başlaması",
  "Yalnızca tek bir fikir akımını tanıyıp diğerlerinden habersiz kalması", "Yabancı dil öğrenmeye ilk kez bu dönemde başlaması"],
 "A", "Sansürün kalkması fikirlerin serbestçe tartışılmasını sağlamış, bu ortam Mustafa Kemal'in düşüncelerini besleyip geliştirmiştir.", "Sansür kalktı + farklı görüşler tartışıldı + Mustafa Kemal izledi.", "Cevap: düşüncelerini geliştirme imkânı.",
 {"B": "Mustafa Kemal askerliği bırakmamıştır.", "C": "Metin farklı görüşlerin tartışıldığını söyler.", "D": "Fransızcayı Manastır'da öğrenmeye başlamıştır."},
 beceri="neden-sonuç", mantik="K2", gorsel=kay(s, 2), cizim=ciz("sahne", "Hükümet binası önünde bayraklar ve kalabalık; pankartta 'YAŞASIN MEŞRUTİYET'.", "Claude (vektorkit)")))

# 3 K8 zaman şeridi ? · kolay
b, hh = G.zaman([("1889", "İttihat ve Terakki Cemiyeti kuruldu."), ("1906", "?"), ("1907", "Mustafa Kemal, Selanik'te İttihat ve Terakki Cemiyeti'ne katıldı."),
                 ("1908", "II. Meşrutiyet ilan edildi."), ("1909", "31 Mart Olayı çıktı.")])
G.save(g / "3.svg", b, hh)
S.append(Q(3, "görselli", "kolay", "şema",
 "Yukarıdaki zaman şeridinde Mustafa Kemal'in gençlik yıllarında fikir hayatını etkileyen bazı gelişmeler verilmiş, 1906 yılındaki gelişme “?” ile boş bırakılmıştır.\n\n"
 "<b>“?” yerine aşağıdakilerden hangisi yazılmalıdır?</b>",
 ["Mustafa Kemal, Şam'da arkadaşlarıyla Vatan ve Hürriyet Cemiyeti'ni kurdu.", "I. Meşrutiyet ilan edildi ve Kanun-i Esasi yürürlüğe girdi.",
  "Fransız İhtilali başladı.", "Meclis-i Mebusan kapatıldı."],
 "A", "Vatan ve Hürriyet Cemiyeti 1906'da Şam'da kurulmuştur.", "1906 → Vatan ve Hürriyet.", "Cevap: Vatan ve Hürriyet Cemiyeti.",
 {"B": "1876.", "C": "1789.", "D": "1878."},
 beceri="kronoloji", mantik="K8", gorsel="gorseller/3.svg", cizim=ciz("zaman şeridi", "Beş yıl, biri '?'.")))

# 4 K1 öncüllü Yeni Osmanlılar · orta
S.append(Q(4, "öncüllü", "orta", "metin",
 "Namık Kemal ve Ziya Paşa gibi aydınların yer aldığı Yeni Osmanlılar, padişahın yetkilerinin bir anayasa ve halkın seçtiği bir meclisle sınırlandırılmasını savundu. "
 "Görüşlerini gazetelerde yazdıkları makalelerle halka duyurmaya çalıştılar. Bu aydınların çabaları 1876'da I. Meşrutiyet'in ilanında etkili oldu. Mustafa Kemal de gençlik yıllarında bu aydınların eserlerini okudu.\n\n"
 "Bu metne göre Yeni Osmanlılarla ilgili\nI. Yönetimde halkın söz sahibi olmasını istemişlerdir.\nII. Fikirlerini yaymak için basından yararlanmışlardır.\nIII. Padişahlığın kaldırılmasını amaçlamışlardır.\n\n<b>yargılarından hangilerine ulaşılabilir?</b>",
 ["Yalnız I", "Yalnız III", "I ve II", "II ve III"],
 "C", "Anayasa ve seçilmiş meclis isteği halkın yönetime katılmasıdır; gazete kullanımı basından yararlanmadır.", "I (meclis) ✓, II (gazete) ✓, III (padişahı sınırlama, kaldırma değil) ✗.", "Cevap I ve II.",
 {"A": "II de metinde vardır.", "B": "Yetkiyi sınırlamak istemişler, padişahlığı kaldırmayı değil.", "D": "III yanlış."},
 beceri="çıkarım", mantik="K1", kok_tipi="öncüllü"))

# 5 S1 meclis açık/kapalı grafiği · orta
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
fig, ax = plt.subplots(figsize=(6.8, 2.4), dpi=250)
for (a, e, r, t, tx) in ((1877, 1878, "#2e7d32", "Açık\n(1877-1878)", 1876.5), (1878, 1908, "#9e9e9e", "Kapalı", 1893), (1908, 1912, "#2e7d32", "Açık", 1910)):
    ax.broken_barh([(a, e - a)], (0.3, 0.6), color=r); ax.text(tx, 1.0, t, ha="center", va="bottom", fontsize=9, fontweight="bold")
ax.set_xticks([1878, 1890, 1900, 1908, 1912]); ax.set_xlim(1873, 1913); ax.set_ylim(0, 1.6); ax.set_yticks([])
ax.set_xlabel("Yıl"); ax.set_title("Meclis-i Mebusanın durumu", fontsize=10); [ax.spines[k].set_visible(False) for k in ("top", "right", "left")]
fig.savefig(g / "5.png", bbox_inches="tight"); plt.close(fig)
S.append(Q(5, "grafikli", "orta", "grafik",
 "Yukarıdaki grafikte 1877-1912 yılları arasında Osmanlı Devleti'nde Meclis-i Mebusanın açık ve kapalı olduğu dönemler gösterilmiştir. Mustafa Kemal 1881'de doğmuştur.\n\n"
 "<b>Grafik ve bu bilgiye göre aşağıdakilerden hangisi söylenebilir?</b>",
 ["Mustafa Kemal'in çocukluk ve ilk gençlik yılları, meclisin kapalı olduğu ve padişahın ülkeyi tek başına yönettiği bir döneme denk gelmiştir.",
  "Mustafa Kemal doğduğunda Meclis-i Mebusan çalışmalarını sürdürmekteydi.", "Meclis-i Mebusan kapatıldıktan sonra bir daha hiç açılmamıştır.",
  "Meclisin kapalı kaldığı süre on yıldan azdır."],
 "A", "1878-1908 arası meclis kapalıdır; 1881 doğumlu Mustafa Kemal 27 yaşına kadar bu dönemde yaşamıştır.", "1881 kapalı döneme düşer.", "Cevap: çocukluk ve gençliği meclisin kapalı olduğu döneme denk gelmiştir.",
 {"B": "1881'de meclis kapalıdır.", "C": "1908'de yeniden açılmıştır.", "D": "Yaklaşık 30 yıl kapalı kalmıştır."},
 beceri="grafik yorumlama", mantik="S1", gorsel="gorseller/5.png", cizim=ciz("zaman çubuğu grafiği", "1877-78 açık, 1878-1908 kapalı, 1908-12 açık.", "matplotlib")))

# 6 K13 öğrenci yorumları · zor
b, hh = G.kartlar([("Elif", "Türkçülük akımı, Mustafa Kemal'in millî bir devlet kurma düşüncesini besleyen akımlardan biridir.", 1),
                   ("Can", "Batıcılık akımı, Avrupa'nın bilim ve teknikteki ilerlemelerinin örnek alınmasını savunmuştur.", 0),
                   ("Defne", "Osmanlıcılık akımı, Balkan Savaşları'ndan sonra en güçlü dönemine ulaşmıştır.", 3)])
G.save(g / "6.svg", b, hh)
S.append(Q(6, "görselli", "zor", "şema",
 "Öğrenciler, Mustafa Kemal'in gençlik yıllarında tartışılan fikir akımlarıyla ilgili yukarıdaki yorumları yapmıştır.\n\n<b>Hangi öğrencilerin yorumu doğrudur?</b>",
 ["Yalnız Elif", "Elif ve Can", "Can ve Defne", "Elif, Can ve Defne"],
 "B", "Türkçülük millî devlet düşüncesini beslemiş, Batıcılık Avrupa'yı örnek almıştır; Balkan Savaşları'nda Balkan milletlerinin ayrılmasıyla Osmanlıcılık gücünü yitirmiştir.", "Elif ✓, Can ✓, Defne ✗.", "Cevap Elif ve Can.",
 {"A": "Can'ın yorumu da doğrudur.", "C": "Defne'nin yorumu yanlıştır.", "D": "Defne'nin yorumu yanlıştır."},
 beceri="görüş değerlendirme", mantik="K13", gorsel="gorseller/6.svg", cizim=ciz("öğrenci kartları", "Üç öğrenci yorumu.")))

# 7 Tip3c Manastır ve milliyetçilik · orta
S.append(Q(7, "bağlam", "orta", "metin",
 "Mustafa Kemal, Manastır Askerî İdadisinde okuduğu yıllarda Makedonya'da Bulgar, Sırp ve Rum çetelerinin bağımsızlık amacıyla faaliyet gösterdiği bir ortamda bulundu. "
 "Bu durum, Fransız İhtilali'yle yayılan milliyetçilik fikrinin Balkanlardaki sonuçlarını yakından görmesini sağladı.\n\n"
 "<b>Bu tanıklığın Mustafa Kemal'in düşüncelerine etkisi aşağıdakilerden hangisi olmuştur?</b>",
 ["Milliyetçilik fikrinin çok uluslu Osmanlı Devleti'ni parçalanma tehlikesiyle karşı karşıya bıraktığını fark etmesi", "Balkan milletlerinin Osmanlı Devleti'ne bağlılığının arttığını düşünmesi",
  "Askerlik mesleğinden vazgeçmeye karar vermesi", "Fransız İhtilali'nin Balkanlarda hiçbir etkisi olmadığını anlaması"],
 "A", "Milliyetçilik, çok uluslu devletlerde bağımsızlık hareketlerine yol açmıştır.", "Çeteler + bağımsızlık amacı → parçalanma tehlikesi.", "Cevap: parçalanma tehlikesini fark etmesi.",
 {"B": "Bağımsızlık istemek bağlılığın azaldığını gösterir.", "C": "Askerliğe devam etmiştir.", "D": "Metin etkisini anlatır."},
 beceri="neden-sonuç", mantik="Tip3c", baglam=True))

# 8 K12 ağaç D-D-Y · kolay
b, hh = G.agac(["Namık Kemal, Vatan yahut Silistre adlı eserinde vatan sevgisini işlemiştir.", "Ziya Gökalp, Türkçülük akımının önemli temsilcilerindendir.",
                "Tevfik Fikret, eserlerinde padişahın baskıcı yönetimini övmüştür."])
G.save(g / "8.svg", b, hh)
S.append(Q(8, "görselli", "kolay", "şema",
 "Yukarıdaki etkinlikte her ifade doğru (D) ya da yanlış (Y) olarak değerlendirilip oklar izlenerek bir çıkışa ulaşılmaktadır.\n\n<b>Bütün ifadeleri doğru değerlendiren bir öğrenci hangi çıkışa ulaşır?</b>",
 ["1", "2", "4", "6"], "B", "Namık Kemal vatan sevgisini işlemiş, Gökalp Türkçülüğün temsilcisidir; Tevfik Fikret baskıcı yönetimi eleştirmiştir.", "D → D → Y.", "Cevap 2. çıkış.",
 {"A": "Y3 doğru sanılmış.", "C": "Y2 yanlış sanılmış.", "D": "Y1 yanlış, Y2 doğru, Y3 yanlış okunmuş."},
 beceri="bilgi değerlendirme", mantik="K12", gorsel="gorseller/8.svg", cizim=ciz("D/Y ağacı", "Üç yargı, sekiz çıkış.")))

# 9 K9 D/Y dizisi numaralı · kolay
b, hh = G.numarali("Zeynep'in notları: Mustafa Kemal'in gençlik yılları", ["Selanik, liman şehri olduğu için Avrupa'daki gelişmelerin kolayca ulaştığı bir şehirdi.",
                   "Mustafa Kemal, Fransızca öğrenince Fransız düşünürlerin eserlerini okuma imkânı buldu.",
                   "Namık Kemal'in eserleri, II. Abdülhamit döneminde serbestçe okunabiliyordu.",
                   "II. Meşrutiyet'in ilanıyla Kanun-i Esasi yeniden yürürlüğe girdi."])
G.save(g / "9.svg", b, hh)
S.append(Q(9, "görselli", "kolay", "şema",
 "Zeynep, Mustafa Kemal'in gençlik yıllarıyla ilgili yukarıdaki notları almıştır.\n\n<b>Notları sırasıyla doğru (D) ya da yanlış (Y) olarak değerlendiren bir öğrenci aşağıdakilerden hangisine ulaşır?</b>",
 ["D, D, Y, D", "D, Y, D, D", "Y, D, Y, D", "D, D, D, Y"],
 "A", "II. Abdülhamit döneminde Namık Kemal'in eserleri yasaklanmış, gizlice okunmuştur; diğer notlar doğrudur.", "1 D, 2 D, 3 Y, 4 D.", "Cevap D, D, Y, D.",
 {"B": "2 ve 3 ters değerlendirilmiş.", "C": "1 yanlış sanılmış.", "D": "3 ve 4 ters değerlendirilmiş."},
 beceri="bilgi değerlendirme", mantik="K9", gorsel="gorseller/9.svg", cizim=ciz("numaralı not kartı", "1–4 not.")))

# 10 K4 olumsuz uzun şıklı · zor
S.append(Q(10, "uzun şıklı", "zor", "metin",
 "Mustafa Kemal'in gençlik yıllarında okuduğu yazar ve düşünürlerden edindiği fikirler, ileride kurduğu devletin temel ilkelerine yansımıştır.\n\n"
 "<b>Aşağıdakilerden hangisinde fikir ile Cumhuriyet dönemindeki yansıması arasında kurulan ilişki yanlıştır?</b>",
 ["Montesquieu'nün hukuk devleti anlayışı — yasaların bütün vatandaşlara eşit biçimde uygulandığı bir devlet düzeninin benimsenmesi",
  "Rousseau'nun egemenliğin halka ait olduğu düşüncesi — egemenliğin kayıtsız şartsız millete ait olduğu ilkesinin benimsenmesi",
  "Namık Kemal'in vatan ve hürriyet anlayışı — vatanın bağımsızlığına ve milletin özgürlüğüne her şeyden çok önem verilmesi",
  "Tevfik Fikret'in akla ve bilime verdiği önem — eğitim ve öğretimin akıl ve bilim yerine geleneklere göre düzenlenmesi"],
 "D", "Akıl ve bilime önem, eğitimin akla ve bilime dayandırılmasıyla yansımıştır; geleneklere göre düzenleme bu fikirle çelişir.", "D'de fikir ile yansıma çelişiyor.", "Cevap: Tevfik Fikret seçeneği.",
 {"A": "Hukuk devleti ve eşitlik doğru ilişki.", "B": "Millî egemenlik doğru ilişki.", "C": "Tam bağımsızlık ve hürriyet doğru ilişki."},
 beceri="ilişkilendirme", mantik="K4", kok_tipi="olumsuz"))

# 11 H1 kaynak · kolay
S.append(Q(11, "bağlam", "kolay", "metin",
 "Emre, Mustafa Kemal'in gençlik yıllarında hangi kitapları okuduğunu ve hangi düşüncelerden etkilendiğini araştıran bir ödev hazırlamaktadır. Öğretmeni, Emre'den en güvenilir bilgiye ulaşmak için o döneme ait ve olayı yaşayan kişiye dayanan bir kaynak kullanmasını istemiştir.\n\n"
 "<b>Emre'nin öğretmeninin önerisine en uygun kaynak aşağıdakilerden hangisidir?</b>",
 ["Mustafa Kemal'in gençlik yıllarında okuduğu kitaplar hakkında kendi el yazısıyla tuttuğu notlar", "Bir öğrencinin birkaç yıl önce bu konuda hazırladığı sunum",
  "Mustafa Kemal'in hayatını konu alan, günümüzde çekilmiş bir dizi", "Bir sosyal medya hesabında bu konuyla ilgili paylaşılan kısa bir yorum"],
 "A", "Olayı yaşayan kişinin o dönemde ürettiği kaynak birinci elden kaynaktır.", "El yazısı notlar → döneme ait, kişiye dayalı.", "Cevap: Mustafa Kemal'in kendi notları.",
 {"B": "Sonradan hazırlanmış ikinci elden kaynak.", "C": "Günümüzde üretilmiş, kurgu içerebilir.", "D": "Güvenilirliği belirsiz yorum."},
 beceri="kaynak değerlendirme", mantik="H1", baglam=True))

# 12 Tip3k analoji · zor
S.append(Q(12, "uzun şıklı", "zor", "metin",
 "Mustafa Kemal gençlik yıllarında Osmanlıcılık, İslamcılık, Batıcılık ve Türkçülük gibi farklı fikir akımlarını incelemiştir. Bu akımlardan birini körü körüne benimsemek yerine hepsini karşılaştırmış, ülkesinin gerçeklerine uygun olan yönleri değerlendirmiştir.\n\n"
 "<b>Aşağıdakilerden hangisi Mustafa Kemal'in bu tutumuna en çok benzemektedir?</b>",
 ["Bir öğrencinin proje ödevi için farklı kaynakları karşılaştırması ve konusuna en uygun bilgileri seçerek özgün bir çalışma hazırlaması",
  "Bir öğrencinin tek bir internet sitesindeki bilgileri hiç değiştirmeden ve başka kaynağa bakmadan ödevine aktarması",
  "Bir öğrencinin arkadaşının hazırladığı ödevi okumadan kendi adıyla öğretmenine teslim etmesi",
  "Bir öğrencinin ödev konusuyla ilgili hiçbir kaynağa bakmadan yalnızca kendi tahminlerine dayanarak yazması"],
 "A", "Farklı görüşleri karşılaştırıp uygun olanı seçmek eleştirel ve seçici düşünmedir.", "Karşılaştır + seç = farklı kaynakları karşılaştıran öğrenci.", "Cevap: kaynakları karşılaştıran öğrenci.",
 {"B": "Tek kaynağı sorgusuz benimseme.", "C": "İnceleme ve karşılaştırma yok.", "D": "Hiç inceleme yok."},
 beceri="benzerlik kurma", mantik="Tip3k"))

# 13 K5 Venn Namık Kemal – Tevfik Fikret · kolay
b, hh = G.venn("Namık Kemal", "Tevfik Fikret", ["Vatan yahut Silistre"], ["?"], ["Han-ı Yağma"])
G.save(g / "13.svg", b, hh)
S.append(Q(13, "görselli", "kolay", "şema",
 "Yukarıdaki şemada Mustafa Kemal'in gençlik yıllarında eserlerini okuduğu iki şairin birer eseri verilmiş, iki şairin ortak özelliği “?” ile boş bırakılmıştır.\n\n<b>“?” yerine aşağıdakilerden hangisi yazılabilir?</b>",
 ["Eserlerinde hürriyet düşüncesini işleyerek Mustafa Kemal'i etkilemiştir.", "Türkçülük akımının kurucusu kabul edilir.",
  "Fransız İhtilali'ni başlatan düşünürlerdendir.", "Cumhuriyet döneminde milletvekili olarak mecliste görev yapmıştır."],
 "A", "Namık Kemal ve Tevfik Fikret eserlerinde hürriyeti savunmuş, Mustafa Kemal'i etkilemiştir.", "Ortak: hürriyet ve Mustafa Kemal'e etki.", "Cevap: hürriyet düşüncesi.",
 {"B": "Türkçülüğün öncüsü Ziya Gökalp'tir.", "C": "Fransız İhtilali 1789'dadır.", "D": "İkisi de Cumhuriyet'ten önce ölmüştür."},
 beceri="karşılaştırma", mantik="K5", gorsel="gorseller/13.svg", cizim=ciz("Venn şeması", "İki küme, ortak alan '?'.")))

# 14 K3 harita Paris–Selanik · zor
h = I.Harita((-6.0, 30.0, 42.0, 54.0), 1600).kara()
for (lo, la), r in (((2.35, 48.86), "1"), ((22.94, 40.64), "2"), ((28.97, 41.01), "3"), ((36.29, 33.51), "4")): x, y = h.xy(lo, la); h.ham(I.halka_yazi(x, y, r, r=50, fs=48))
s = h.sahne(0)
S.append(Q(14, "görselli", "zor", "resim",
 "1878'de Meclis-i Mebusanın kapatılmasından sonra baskılardan kaçan bazı Osmanlı aydınları, Osmanlı topraklarının dışındaki bir Avrupa şehrinde gazete çıkararak meşrutiyet fikrini yaymaya çalıştı. "
 "II. Meşrutiyet'in ilanında etkili olan İttihat ve Terakki Cemiyeti'nin yurt içindeki çalışmaları ise Mustafa Kemal'in doğduğu şehirde yoğunlaştı.\n\n"
 "<b>Metinde sözü edilen iki şehir haritada numaralarla gösterilen yerlerden hangileridir?</b>",
 ["1 ve 2", "1 ve 3", "2 ve 3", "3 ve 4"],
 "A", "Osmanlı dışındaki Avrupa şehri Paris'tir (1); Mustafa Kemal'in doğduğu şehir Selanik'tir (2).", "Osmanlı dışı Avrupa → 1; doğduğu şehir Selanik → 2.", "Cevap 1 ve 2.",
 {"B": "3 İstanbul'dur; Mustafa Kemal Selanik'te doğmuştur.", "C": "2 Osmanlı toprağıdır, Avrupa'daki dış şehir değildir.", "D": "İstanbul ve Şam metindeki şehirler değildir."},
 beceri="harita okuma", mantik="K3", gorsel=kay(s, 14), cizim=ciz("harita", "Avrupa ve Doğu Akdeniz kara haritası; dört numaralı halka (yer adı yazılı değil).", "Claude (vektorkit harita)")))

for n, hd in [(1, "D"), (2, "C"), (3, "B"), (5, "D"), (7, "C"), (11, "C"), (13, "B")]: tasi(S[n - 1], hd)
set_yaz(KL, KZ[0], KZ[1], 6, S, eski=True)
