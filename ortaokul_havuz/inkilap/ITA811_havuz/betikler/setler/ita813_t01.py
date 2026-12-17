import sys, os; sys.path.insert(0, "/home/claude/fw/standart/araclar"); sys.path.insert(0, "/mnt/project-files/gorseller/inkilap/8")
from hv import *
import gkit as G
import ink_ortak as I
import importlib.util
spec = importlib.util.spec_from_file_location("v813", "/mnt/project-files/gorseller/inkilap/8/ITA.8.1.3/sahneler.py"); V = importlib.util.module_from_spec(spec); spec.loader.exec_module(V)
KL = "ITA813/T01"; g = KOK / KL / "gorseller"; g.mkdir(parents=True, exist_ok=True)
os.environ["VK_SVG"] = "0"
def kay(s, n): s.kaydet(str(g / str(n)), png_genislik=1600); return f"gorseller/{n}.png"
S = []
KZ = ("İTA.8.1.3", "Mustafa Kemal'in Fikir Hayatını Etkileyen Kişiler ve Olaylar")

# 1 K2 gizli toplantı · kolay
s = V.V01()
S.append(Q(1, "görselli", "kolay", "resim",
 "Yukarıdaki görselde gece, perdeleri kapalı bir odada gizlice toplanan iki kişi canlandırılmıştır. Mustafa Kemal de 1906 yılında görevli olarak bulunduğu Şam'da arkadaşlarıyla bu şekilde gizli toplantılar yapmış "
 "ve ülkeyi baskıcı yönetimden kurtarmak amacıyla bir cemiyet kurmuştur.\n\n<b>Mustafa Kemal'in Şam'da kurduğu bu cemiyet aşağıdakilerden hangisidir?</b>",
 ["Vatan ve Hürriyet Cemiyeti", "Hilal-i Ahmer Cemiyeti", "Teali İslam Cemiyeti", "Müdafaa-i Hukuk Cemiyeti"],
 "A", "Mustafa Kemal 1906'da Şam'da arkadaşlarıyla Vatan ve Hürriyet Cemiyeti'ni kurmuştur.", "Şam + 1906 + gizli cemiyet → Vatan ve Hürriyet.", "Cevap A.",
 {"B": "Yardım kuruluşudur (Kızılay).", "C": "Millî Mücadele'ye karşı bir cemiyettir.", "D": "Millî Mücadele yıllarında kurulmuştur."},
 beceri="bilgi", mantik="K2", gorsel=kay(s, 1), cizim=ciz("sahne", "Gece, perdesi kapalı odada masa başında iki kişi, lamba, gazete ve kitap.", "Claude (vektorkit karma)")))

# 2 K6 kitap kapakları · orta
s = V.V04(); I.doldur(s, ["I\nNamık Kemal", "II\nTevfik Fikret", "III\nZiya Gökalp"], fs=40, kalin=True)
S.append(Q(2, "görselli", "orta", "resim",
 "Yukarıdaki kitap kapaklarında Mustafa Kemal'in gençlik yıllarında eserlerini okuduğu üç yazarın adı verilmiştir. Bu yazarların eserlerinde öne çıkan düşünceler şunlardır:\n"
 "a) Bilime, akla ve özgür düşünceye önem verilmesi\nb) Vatan sevgisi ve hürriyet\nc) Türk milletinin dil ve kültür birliği\n\n"
 "<b>Yazarlar ile düşünceler doğru eşleştirildiğinde aşağıdakilerden hangisi elde edilir?</b>",
 ["I-b, II-a, III-c", "I-a, II-b, III-c", "I-c, II-a, III-b", "I-b, II-c, III-a"],
 "A", "Namık Kemal vatan ve hürriyet şairi, Tevfik Fikret akıl ve özgürlüğü savunan şair, Ziya Gökalp Türkçülüğün fikir öncüsüdür.", "Namık Kemal → vatan; Fikret → akıl, bilim; Gökalp → Türk kültürü.", "Cevap A.",
 {"B": "Namık Kemal ile Tevfik Fikret ters.", "C": "Namık Kemal ile Ziya Gökalp ters.", "D": "Tevfik Fikret ile Ziya Gökalp ters."},
 beceri="eşleştirme", mantik="K6", gorsel=kay(s, 2), cizim=ciz("kitap kapakları", "Üç renkli kitap kapağı, başlık alanında numara ve yazar adı.", "Claude (vektorkit)")))

# 3 K3 harita · zor
h = I.Harita((19.0, 31.0, 41.0, 44.0), 1600).kara()
MAN, SEL, IST, SAM = (21.33, 41.03), (22.94, 40.64), (28.97, 41.01), (36.29, 33.51)
for (lo, la), r in ((MAN, "I"), (SEL, "II"), (IST, "III"), (SAM, "IV")): x, y = h.xy(lo, la); h.ham(I.halka_yazi(x, y, r))
S.append(Q(3, "görselli", "zor", "resim",
 "Mustafa Kemal, 1905 yılında Harp Akademisini bitirdikten sonra atandığı şehirde arkadaşlarıyla gizli bir cemiyet kurdu. 1907'de tayini çıkınca cemiyetin çalışmalarını doğduğu şehirde sürdürdü.\n\n"
 "<b>Mustafa Kemal'in cemiyeti kurduğu şehir ile çalışmalarını sürdürdüğü şehir, haritada numaralarla gösterilen yerlerden hangileridir?</b>",
 ["Kurduğu şehir: IV — Sürdürdüğü şehir: II", "Kurduğu şehir: III — Sürdürdüğü şehir: I", "Kurduğu şehir: I — Sürdürdüğü şehir: II", "Kurduğu şehir: IV — Sürdürdüğü şehir: III"],
 "A", "Vatan ve Hürriyet Cemiyeti Şam'da kurulmuş, çalışmalar Selanik'te sürdürülmüştür.", "IV Şam (güneydoğu), II Selanik (körfez kıyısı).", "Cevap A.",
 {"B": "III İstanbul, I Manastır.", "C": "I Manastır.", "D": "III İstanbul; doğduğu şehir değildir."},
 beceri="harita okuma", mantik="K3", gorsel=kay(h.sahne(0), 3), cizim=ciz("harita", "Balkanlar ve Doğu Akdeniz kara haritası; I–IV dört halka (yer adı yazılı değil).", "Claude (vektorkit harita)")))

# 4 S1 yaşam süreleri · zor
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
fig, ax = plt.subplots(figsize=(7.2, 3.2), dpi=250)
kisi = [("Namık Kemal", 1840, 1888), ("Tevfik Fikret", 1867, 1915), ("Ziya Gökalp", 1876, 1924), ("Mustafa Kemal", 1881, 1938)]
for i, (ad, a, b_) in enumerate(kisi): ax.barh(len(kisi) - 1 - i, b_ - a, left=a, color=["#f2d0d8", "#c9dcef", "#d7ebcf", "#f8e3c4"][i], edgecolor="#333", height=0.55)
ax.set_yticks(range(len(kisi))); ax.set_yticklabels([k[0] for k in kisi][::-1]); ax.set_xticks(range(1840, 1941, 10)); ax.tick_params(axis="x", labelsize=8)
ax.set_xlabel("Yıl"); ax.grid(axis="x", color="#ddd"); ax.set_axisbelow(True); [ax.spines[k].set_visible(False) for k in ("top", "right")]
fig.savefig(g / "4.png", bbox_inches="tight"); plt.close(fig)
S.append(Q(4, "grafikli", "zor", "grafik",
 "Yukarıdaki grafikte Mustafa Kemal ile gençlik yıllarında eserlerini okuduğu bazı yazarların yaşadıkları yıllar gösterilmiştir.\n\n"
 "<b>Grafiğe göre Mustafa Kemal'in eserlerinden etkilendiği hâlde gençlik yıllarında yüz yüze tanışma imkânı bulamadığı yazar aşağıdakilerden hangisidir?</b>",
 ["Namık Kemal", "Tevfik Fikret", "Ziya Gökalp", "Hiçbiri"],
 "A", "Namık Kemal 1888'de öldüğünde Mustafa Kemal yedi yaşındaydı; onun fikirleriyle yalnızca eserleri aracılığıyla tanışmıştır.", "Namık Kemal'in çubuğu 1888'de biter; Mustafa Kemal'in gençlik yılları 1890'ların sonundadır.", "Cevap A.",
 {"B": "Mustafa Kemal'in gençliğinde yaşıyordu.", "C": "Mustafa Kemal'in gençliğinde yaşıyordu.", "D": "Namık Kemal çok önce ölmüştür."},
 beceri="grafik okuma", mantik="S1", gorsel="gorseller/4.png", cizim=ciz("yatay çubuk (zaman) grafiği", "Dört kişinin doğum-ölüm yılları.", "matplotlib")))

# 5 K2 Meşrutiyet kutlaması · kolay
s = V.V06()
S.append(Q(5, "görselli", "kolay", "resim",
 "Yukarıdaki görselde 1908 yılında bir Osmanlı şehrinde hükümet binası önünde yapılan kutlamalar canlandırılmıştır. Bu gelişmeyle Kanun-i Esasi yeniden yürürlüğe girmiş ve kapalı olan meclis yeniden açılmıştır.\n\n"
 "<b>Görselde canlandırılan kutlamaların nedeni olan gelişme aşağıdakilerden hangisidir?</b>",
 ["II. Meşrutiyet'in ilan edilmesi", "Tanzimat Fermanı'nın ilan edilmesi", "Cumhuriyet'in ilan edilmesi", "Islahat Fermanı'nın ilan edilmesi"],
 "A", "1908'de II. Meşrutiyet ilan edilmiş, Kanun-i Esasi yeniden yürürlüğe girmiş ve meclis açılmıştır.", "1908 + Kanun-i Esasi + meclis → II. Meşrutiyet.", "Cevap A.",
 {"B": "1839.", "C": "1923.", "D": "1856."},
 beceri="bilgi", mantik="K2", gorsel=kay(s, 5), cizim=ciz("sahne", "Hükümet binası önünde kırmızı-beyaz flamalar ve kalabalık.", "Claude (vektorkit karma)")))

# 6 K1 öncüllü Avrupa haritası · orta
s = V.V07()
S.append(Q(6, "öncüllü", "orta", "resim",
 "Yukarıdaki haritada 1789'da Paris'te başlayan bir ihtilalin ardından yayılan fikirlerin Osmanlı topraklarına ulaşması oklarla gösterilmiştir. Mustafa Kemal de gençlik yıllarında bu fikirlerden etkilenmiştir.\n\n"
 "Bu ihtilalle yayılan fikirler arasında,\nI. Milliyetçilik,\nII. Özgürlük ve eşitlik,\nIII. Padişahın sınırsız yetkiye sahip olması\n\n<b>düşüncelerinden hangileri yer alır?</b>",
 ["Yalnız I", "Yalnız III", "I ve II", "II ve III"],
 "C", "Fransız İhtilali milliyetçilik, özgürlük, eşitlik ve millî egemenlik fikirlerini yaymıştır.", "III, ihtilalin karşı çıktığı mutlakiyettir.", "Cevap C.",
 {"A": "II de ihtilalle yayılmıştır.", "B": "III ihtilalin karşı çıktığı düşüncedir.", "D": "III yanlıştır."},
 beceri="çıkarım", mantik="K1", kok_tipi="öncüllü", gorsel=kay(s, 6), cizim=ciz("harita", "Avrupa kara haritası; batıdaki halkadan güneydoğudaki iki halkaya oklar (yer adı yazılı değil).", "Claude (vektorkit harita)")))

# 7 K5 dil dersi · kolay
s = V.V08(); s.ekle(I.yazi(330, 180, 740, 100, "Liberté · Égalité", 56, renk="#FFFFFF", kalin=True), I.yazi(330, 340, 480, 100, "Leçon 1", 52, renk="#FFFFFF", kalin=True))
S.append(Q(7, "görselli", "kolay", "resim",
 "Yukarıdaki görselde bir Fransızca dersi canlandırılmıştır. Mustafa Kemal, Manastır'da okurken Fransızca öğrenmeye başlamış ve ilerleyen yıllarda Avrupalı düşünürlerin eserlerini okumuştur.\n\n"
 "<b>Mustafa Kemal'in Fransızca bilgisi sayesinde fikirlerini tanıdığı düşünürler aşağıdakilerin hangisinde birlikte verilmiştir?</b>",
 ["Rousseau, Voltaire, Montesquieu", "Namık Kemal, Tevfik Fikret, Ziya Gökalp", "Goethe, Schiller, Kant", "Shakespeare, Dickens, Byron"],
 "A", "Mustafa Kemal Fransız aydınlanma düşünürlerinin (Rousseau, Voltaire, Montesquieu) eserlerini okumuştur.", "Fransızca → Fransız düşünürleri.", "Cevap A.",
 {"B": "Türk yazarlardır; Fransızca gerekmez.", "C": "Alman yazar ve düşünürlerdir.", "D": "İngiliz yazarlardır."},
 beceri="bilgi", mantik="K5", gorsel=kay(s, 7), cizim=ciz("sahne", "Sınıfta tahtada Fransızca yazılar, tahtayı gösteren öğretmen, sıralar.", "Claude (vektorkit karma)")))

# 8 K13 V10 · kolay
s = V.V10(); I.doldur(s, ["Namık Kemal'in şiirleri ona vatan ve hürriyet sevgisi aşıladı.", "Tevfik Fikret'in eserleri onun akla ve bilime önem vermesinde etkili oldu.",
                          "Ziya Gökalp'in fikirleri onun Osmanlıcılığı benimsemesini sağladı."], fs=40)
S.append(Q(8, "görselli", "kolay", "resim",
 "Zeynep, Can ve Defne (soldan sağa), Mustafa Kemal'in fikir hayatını etkileyen yazarlarla ilgili yukarıdaki yorumları yapmıştır.\n\n<b>Hangi öğrencilerin yorumu doğrudur?</b>",
 ["Yalnız Zeynep", "Zeynep ve Can", "Can ve Defne", "Zeynep, Can ve Defne"],
 "B", "Ziya Gökalp Türkçülük akımının öncüsüdür; Osmanlıcılığı savunmamıştır.", "Defne yanlış.", "Cevap B.",
 {"A": "Can'ın yorumu da doğrudur.", "C": "Defne'nin yorumu yanlıştır.", "D": "Defne'nin yorumu yanlıştır."},
 beceri="görüş değerlendirme", mantik="K13", gorsel=kay(s, 8), cizim=ciz("öğrenciler ve balonlar", "Üç öğrenci, balonlarda yorumlar.", "Claude (vektorkit karma)")))

# 9 K7 olay kartları · orta
b, hh = G.olay_kartlari(["Mustafa Kemal, Şam'da Vatan ve Hürriyet Cemiyeti'ni kurdu.", "Harbiye'de arkadaşlarıyla el yazısı bir gazete hazırladı.",
                         "31 Mart Olayı'nı bastıran Hareket Ordusu'nda görev aldı.", "II. Meşrutiyet ilan edildi."])
G.save(g / "9.svg", b, hh)
S.append(Q(9, "görselli", "orta", "şema",
 "Yukarıdaki kartlarda Mustafa Kemal'in fikir hayatını etkileyen bazı olaylar karışık olarak verilmiştir.\n\n<b>Bu olayların oluş sırası aşağıdakilerden hangisidir?</b>",
 ["II - I - IV - III", "I - II - IV - III", "II - IV - I - III", "II - I - III - IV"],
 "A", "Harbiye (1899-1902) → Vatan ve Hürriyet (1906) → II. Meşrutiyet (1908) → 31 Mart (1909).", "Öğrencilik → cemiyet → Meşrutiyet → 31 Mart.", "Cevap A.",
 {"B": "Harbiye yılları cemiyetten öncedir.", "C": "Cemiyet Meşrutiyet'ten öncedir.", "D": "31 Mart, Meşrutiyet'ten sonradır."},
 beceri="kronoloji", mantik="K7", gorsel="gorseller/9.svg", cizim=ciz("olay kartları", "I–IV dört olay kartı.")))

# 10 K12 ağaç · kolay
b, hh = G.agac(["Namık Kemal, vatan ve hürriyet şairi olarak bilinir.", "Vatan ve Hürriyet Cemiyeti İstanbul'da kurulmuştur.",
                "Mustafa Kemal, 31 Mart Olayı'nı bastıran Hareket Ordusu'nda görev almıştır."])
G.save(g / "10.svg", b, hh)
S.append(Q(10, "görselli", "kolay", "şema",
 "Yukarıdaki etkinlikte her ifade doğru (D) ya da yanlış (Y) olarak değerlendirilip oklar izlenerek bir çıkışa ulaşılmaktadır.\n\n<b>Bütün ifadeleri doğru değerlendiren bir öğrenci hangi çıkışa ulaşır?</b>",
 ["1", "2", "3", "4"], "C", "Namık Kemal vatan şairidir; cemiyet Şam'da kurulmuştur; Mustafa Kemal Hareket Ordusu'nda kurmay başkanıydı.", "D → Y → D.", "Cevap C (3. çıkış).",
 {"A": "Y2 doğru sanılmış.", "B": "Y2 doğru, Y3 yanlış sanılmış.", "D": "Y3 yanlış sanılmış."},
 beceri="bilgi değerlendirme", mantik="K12", gorsel="gorseller/10.svg", cizim=ciz("D/Y ağacı", "Üç yargı, sekiz çıkış.")))

# 11 Tip3c · orta
S.append(Q(11, "bağlam", "orta", "metin",
 "Mustafa Kemal, 1905'te Harp Akademisini bitirdikten kısa süre sonra İstanbul'da arkadaşlarıyla ülkenin yönetimini eleştirdikleri toplantılar yaptığı gerekçesiyle tutuklandı. "
 "Bir süre sonra serbest bırakıldı ve İstanbul'dan uzak bir bölgedeki Şam'a atandı.\n\n<b>Mustafa Kemal'in Şam'a atanmasının temel nedeni aşağıdakilerden hangisidir?</b>",
 ["Siyasi düşünceleri nedeniyle başkentten uzaklaştırılmak istenmesi", "Şam'da okuyacağı bir okulun bulunması", "Ailesinin Şam'a taşınmış olması", "Fransızca öğrenmek istemesi"],
 "A", "Yönetimi eleştiren genç subaylar, etkili olamayacakları uzak bölgelere gönderilmiştir.", "Tutuklanma → serbest bırakılma → uzak bir yere atanma.", "Cevap A.",
 {"B": "Öğrenimini bitirmişti.", "C": "Ailesi Selanik'teydi.", "D": "Fransızcayı Manastır'da öğrenmeye başlamıştı."},
 beceri="neden-sonuç", mantik="Tip3c", baglam=True))

# 12 H1 belge V18 · orta
s = V.V18(); I.doldur(s, ["Vatan Mersiyesi'nden\n\n“Vatanın bağrına düşman dayadı hançerini\nYoğimiş kurtaracak bahtı kara mâderini”\n\n(Namık Kemal)"], fs=40)
S.append(Q(12, "görselli", "orta", "belge",
 "Yukarıdaki belgede Namık Kemal'in Vatan Mersiyesi adlı şiirinden iki dize verilmiştir. (mâder: ana) Mustafa Kemal gençlik yıllarında Namık Kemal'in şiirlerini gizlice okuyup ezberlemiştir.\n\n"
 "<b>Bu dizelerin Mustafa Kemal'in fikir hayatına etkisi aşağıdakilerden hangisidir?</b>",
 ["Vatanın düşmanlardan kurtarılması gerektiği düşüncesini güçlendirmesi", "Ticaretle uğraşmaya yönelmesi", "Yabancı dil öğrenmekten vazgeçmesi", "Padişahın yetkilerinin artırılmasını savunması"],
 "A", "Namık Kemal'in vatan ve hürriyet temalı şiirleri Mustafa Kemal'in vatanseverliğini beslemiştir.", "Düşman hançeri, vatanı kurtaracak kimse yok mu → vatanı kurtarma düşüncesi.", "Cevap A.",
 {"B": "İlgisiz.", "C": "İlgisiz.", "D": "Namık Kemal meşrutiyetçidir; tersi."},
 beceri="belge yorumlama", mantik="H1", gorsel=kay(s, 12), cizim=ciz("belge", "Zarf ve açık mektup kâğıdı üzerinde şiir dizeleri.", "Claude (vektorkit karma)")))

# 13 K4 olumsuz uzun şıklı · zor
S.append(Q(13, "uzun şıklı", "zor", "metin",
 "Mustafa Kemal'in fikir hayatı; gençlik yıllarında okuduğu eserler, tanıştığı kişiler ve tanık olduğu olaylarla şekillenmiştir.\n\n"
 "<b>Aşağıdakilerden hangisi Mustafa Kemal'in gençlik döneminde fikir hayatını etkileyen olaylardan biri değildir?</b>",
 ["Fransız İhtilali'yle yayılan özgürlük, eşitlik ve milliyetçilik fikirlerinin Osmanlı aydınları arasında tartışılması",
  "1908'de II. Meşrutiyet'in ilan edilmesiyle meclisin yeniden açılması ve basının daha özgür hâle gelmesi",
  "Harp Akademisinden sonra Şam'da arkadaşlarıyla gizli bir cemiyet kurarak yönetimi değiştirme yollarını araması",
  "1923 yılında Ankara'da Cumhuriyet'in ilan edilmesiyle yeni Türk devletinin yönetim biçiminin belirlenmesi"],
 "D", "Cumhuriyet'in ilanı Mustafa Kemal'in gençlik döneminden çok sonra, onun öncülüğünde gerçekleşmiştir.", "1923, gençlik dönemi değildir; fikirlerin sonucudur.", "Cevap D.",
 {"A": "Gençlik döneminde etkili oldu.", "B": "1908, gençlik dönemi.", "C": "1906, gençlik dönemi."},
 beceri="bilgi değerlendirme", mantik="K4", kok_tipi="olumsuz"))

# 14 Tip3k · zor
S.append(Q(14, "uzun şıklı", "zor", "metin",
 "Ziya Gökalp, Türk milletinin dilini, tarihini ve kültürünü araştırmanın ve korumanın önemini savunmuştur. Mustafa Kemal de gençlik yıllarında bu düşüncelerden etkilenmiştir.\n\n"
 "<b>Aşağıdakilerden hangisi bu etkinin Cumhuriyet döneminde yansıdığını gösteren bir uygulamadır?</b>",
 ["Türk dilini ve tarihini araştırmak amacıyla Türk Dil Kurumu ile Türk Tarih Kurumu'nun kurulması",
  "Ölçü ve tartı birimlerinde uluslararası sistemle uyumlu olan metre ve kilogramın kabul edilmesi",
  "Ülke genelinde demir yolu ağının genişletilerek şehirler arası ulaşımın kolaylaştırılması",
  "Kadınlara seçme ve seçilme hakkının tanınarak siyasi hayata katılmalarının sağlanması"],
 "A", "Türk Dil ve Tarih Kurumları millî kültürün araştırılması düşüncesinin ürünüdür.", "Dil, tarih, kültür → TDK ve TTK.", "Cevap A.",
 {"B": "Ölçü birliği; millî kültür araştırması değil.", "C": "Ekonomi-ulaşım alanı.", "D": "Toplumsal-siyasi hak alanı."},
 beceri="ilişkilendirme", mantik="Tip3k"))

for n, hd in [(1, "B"), (3, "C"), (5, "D"), (7, "C"), (9, "B"), (12, "D"), (14, "B")]: tasi(S[n - 1], hd)
set_yaz(KL, KZ[0], KZ[1], 1, S, eski=True)
