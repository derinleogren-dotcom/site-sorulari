import sys, os; sys.path.insert(0, "/home/claude/fw/standart/araclar"); sys.path.insert(0, "/mnt/project-files/gorseller/inkilap/8")
from hv import *
import gkit as G
import ink_ortak as I
import importlib.util
spec = importlib.util.spec_from_file_location("v813", "/mnt/project-files/gorseller/inkilap/8/ITA.8.1.3/sahneler.py"); V = importlib.util.module_from_spec(spec); spec.loader.exec_module(V)
KL = "ITA813/T05"; g = KOK / KL / "gorseller"; g.mkdir(parents=True, exist_ok=True)
os.environ["VK_SVG"] = "0"
def kay(s, n): s.kaydet(str(g / str(n)), png_genislik=1600); return f"gorseller/{n}.png"
S = []
KZ = ("İTA.8.1.3", "Mustafa Kemal'in Fikir Hayatını Etkileyen Kişiler ve Olaylar")

# 1 K5 yönetim biçimleri tablosu · orta
b, hh = G.tablo_svg(["Yönetim biçimi", "Özelliği"], [["I", "Padişah ülkeyi tek başına yönetir; halkın seçtiği bir meclis yoktur."],
                    ["II", "Padişah yönetimin başında kalır; halk seçtiği temsilcilerle meclis aracılığıyla yönetime katılır."],
                    ["III", "Devlet başkanı ve yöneticiler belirli süreler için seçimle iş başına gelir; egemenlik milletindir."]], colw=[110, 278])
G.save(g / "1.svg", b, hh)
S.append(Q(1, "görselli", "orta", "tablo",
 "Mustafa Kemal'in gençlik yıllarında aydınlar arasında farklı yönetim biçimleri tartışılıyordu. Yukarıdaki tabloda üç yönetim biçiminin özellikleri verilmiş, adları I, II ve III ile gösterilmiştir.\n\n"
 "<b>I, II ve III ile gösterilen yönetim biçimleri aşağıdakilerin hangisinde doğru verilmiştir?</b>",
 ["I: Mutlakiyet — II: Meşrutiyet — III: Cumhuriyet", "I: Meşrutiyet — II: Mutlakiyet — III: Cumhuriyet", "I: Mutlakiyet — II: Cumhuriyet — III: Meşrutiyet", "I: Cumhuriyet — II: Meşrutiyet — III: Mutlakiyet"],
 "A", "Mutlakiyette padişah tek başına; meşrutiyette padişah + meclis; cumhuriyette seçimle gelen yöneticiler ve millî egemenlik.", "I mutlakiyet, II meşrutiyet, III cumhuriyet.", "Cevap A.",
 {"B": "I ve II ters.", "C": "II ve III ters.", "D": "I ve III ters."},
 beceri="kavram ayırt etme", mantik="K5", gorsel="gorseller/1.svg", cizim=ciz("tablo", "Üç yönetim biçimi ve özellikleri.")))

# 2 K2 Hürriyet Kasidesi V18 (2. kullanım) · kolay
s = V.V18(); I.doldur(s, ["Hürriyet Kasidesi'nden\n\n“Ne efsunkâr imişsin âh ey dîdâr-ı hürriyet\nEsîr-i aşkın olduk gerçi kurtulduk esâretten”\n\n(Namık Kemal)"], fs=40)
S.append(Q(2, "görselli", "kolay", "belge",
 "Yukarıdaki belgede Namık Kemal'in Hürriyet Kasidesi'nden iki dize verilmiştir. (Günümüz Türkçesiyle: Ey özgürlüğün güzel yüzü, ne büyüleyiciymişsin! Esaretten kurtulduk ama bu kez senin aşkının esiri olduk.) "
 "Mustafa Kemal gençlik yıllarında bu şiiri okumuş ve ezberlemiştir.\n\n<b>Bu dizelerin Mustafa Kemal'in fikir hayatında güçlendirdiği düşünce aşağıdakilerden hangisidir?</b>",
 ["Özgürlüğün bir milletin en değerli varlıklarından biri olduğu", "Ticaretin devletin temeli olduğu", "Yabancı dil öğrenmenin gereksiz olduğu", "Padişahın yetkilerinin artırılması gerektiği"],
 "A", "Namık Kemal'in hürriyet şiirleri Mustafa Kemal'de özgürlük düşüncesini güçlendirmiştir.", "Dizelerde övülen kavram hürriyettir.", "Cevap A.",
 {"B": "İlgisiz.", "C": "İlgisiz.", "D": "Hürriyet düşüncesiyle çelişir."},
 beceri="belge yorumlama", mantik="K2", gorsel=kay(s, 2), cizim=ciz("belge", "Zarf ve açık mektup kâğıdı üzerinde şiir dizeleri.", "Claude (vektorkit karma)")))

# 3 K7 olay kartları · zor
b, hh = G.olay_kartlari(["İttihat ve Terakki Cemiyeti, Askerî Tıbbiye öğrencileri tarafından kuruldu.", "Fransız İhtilali başladı.", "Vatan ve Hürriyet Cemiyeti kuruldu.", "I. Meşrutiyet ilan edildi."])
G.save(g / "3.svg", b, hh)
S.append(Q(3, "görselli", "zor", "şema",
 "Yukarıdaki kartlarda Mustafa Kemal'in fikir hayatını etkileyen bazı gelişmeler karışık olarak verilmiştir.\n\n<b>Bu gelişmelerin oluş sırası aşağıdakilerden hangisidir?</b>",
 ["II - IV - I - III", "IV - II - I - III", "II - I - IV - III", "II - IV - III - I"],
 "A", "Fransız İhtilali (1789) → I. Meşrutiyet (1876) → İttihat ve Terakki (1889) → Vatan ve Hürriyet (1906).", "II-IV-I-III.", "Cevap A.",
 {"B": "Fransız İhtilali en eskisidir.", "C": "I. Meşrutiyet, İttihat ve Terakki'den öncedir.", "D": "İttihat ve Terakki, Vatan ve Hürriyet'ten öncedir."},
 beceri="kronoloji", mantik="K7", gorsel="gorseller/3.svg", cizim=ciz("olay kartları", "I–IV dört olay kartı.")))

# 4 K1 öncüllü V09 (2. kullanım) · orta
s = V.V09()
S.append(Q(4, "öncüllü", "orta", "resim",
 "Mustafa Kemal'in gençlik yıllarında okuduğu kitapların bazıları dönemin yönetimi tarafından yasaklanmıştı. Mustafa Kemal ve arkadaşları bu kitapları gizlice bulup okudular. Yukarıdaki görselde bir okuma ortamı canlandırılmıştır.\n\n"
 "Bu bilgilere göre,\nI. Mustafa Kemal'in öğrenme isteği yasaklara rağmen sürmüştür.\nII. Dönemin yönetimi düşünce özgürlüğünü kısıtlamıştır.\nIII. Yasaklanan kitaplar herkes tarafından kolayca bulunabiliyordu.\n\n<b>yargılarından hangilerine ulaşılabilir?</b>",
 ["Yalnız I", "Yalnız III", "I ve II", "II ve III"],
 "C", "Yasaklı kitapları gizlice okumak hem öğrenme isteğini hem de dönemin baskıcı tutumunu gösterir.", "I ✓, II ✓, III ✗ (gizlice).", "Cevap C.",
 {"A": "II de ulaşılabilir.", "B": "III metinle çelişir.", "D": "III metinle çelişir."},
 beceri="çıkarım", mantik="K1", kok_tipi="öncüllü", gorsel=kay(s, 4), cizim=ciz("sahne", "Kütüphanede masada okuyan yetişkin, kitaplıklar.", "Claude (vektorkit karma)")))

# 5 S1 yaş grafiği · kolay
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
fig, ax = plt.subplots(figsize=(6.6, 3.4), dpi=250)
yil = [1897, 1902, 1905, 1906, 1908, 1909]; yas = [y - 1881 for y in yil]
ax.plot(yil, yas, color="#9b1d3a", lw=2.5, marker="o")
for x, y in zip(yil, yas): ax.annotate(str(y), (x, y), textcoords="offset points", xytext=(-4, 7), fontsize=8)
ax.set_xticks(yil); ax.set_xlabel("Yıl"); ax.set_ylabel("Mustafa Kemal'in yaşı"); ax.set_ylim(12, 31); ax.grid(color="#ddd"); [ax.spines[k].set_visible(False) for k in ("top", "right")]
fig.savefig(g / "5.png", bbox_inches="tight"); plt.close(fig)
S.append(Q(5, "grafikli", "kolay", "grafik",
 "Yukarıdaki grafikte bazı yıllarda Mustafa Kemal'in kaç yaşında olduğu gösterilmiştir.\n\n<b>Grafiğe göre Mustafa Kemal, 1906 yılında Şam'da arkadaşlarıyla Vatan ve Hürriyet Cemiyeti'ni kurduğunda kaç yaşındaydı?</b>",
 ["21", "24", "25", "27"],
 "C", "Vatan ve Hürriyet Cemiyeti 1906'da kurulmuştur; Mustafa Kemal o yıl 25 yaşındaydı.", "1906 → 25.", "Cevap C.",
 {"A": "1902 (teğmenlik) yılı okunmuş.", "B": "1905 (Şam'a atanma) yılı okunmuş.", "D": "1908 (II. Meşrutiyet) yılı okunmuş."},
 beceri="grafik okuma ve bilgi", mantik="S1", gorsel="gorseller/5.png", cizim=ciz("çizgi grafiği", "Yıllara göre yaş.", "matplotlib")))

# 6 K13 kartlar · orta
b, hh = G.kartlar([("Elif", "Milliyetçilik fikri, Osmanlı'daki farklı milletlerin bağımsızlık istemesine yol açtı.", 1),
                   ("Can", "Özgürlük ve eşitlik fikirleri, Osmanlı'daki meşrutiyet hareketlerini etkiledi.", 0),
                   ("Defne", "İhtilal fikirleri, Osmanlı Devleti'nin çok uluslu yapısını güçlendirdi.", 3)])
G.save(g / "6.svg", b, hh)
S.append(Q(6, "görselli", "orta", "şema",
 "Elif, Can ve Defne, Fransız İhtilali'yle yayılan fikirlerin Osmanlı Devleti'ne etkileriyle ilgili yukarıdaki yorumları yapmıştır.\n\n<b>Hangi öğrencilerin yorumu doğrudur?</b>",
 ["Yalnız Elif", "Elif ve Can", "Can ve Defne", "Elif, Can ve Defne"],
 "B", "Milliyetçilik çok uluslu Osmanlı'yı zayıflatmış; özgürlük ve eşitlik meşrutiyet hareketlerini beslemiştir.", "Defne yanlış: çok uluslu yapı zayıflamıştır.", "Cevap B.",
 {"A": "Can'ın yorumu da doğrudur.", "C": "Defne'nin yorumu yanlıştır.", "D": "Defne'nin yorumu yanlıştır."},
 beceri="görüş değerlendirme", mantik="K13", gorsel="gorseller/6.svg", cizim=ciz("öğrenci kartları", "Üç öğrenci yorumu.")))

# 7 Tip3c İttihat ve Terakki · orta
S.append(Q(7, "bağlam", "orta", "metin",
 "İttihat ve Terakki Cemiyeti 1889'da İstanbul'da, Batı tarzında eğitim veren Askerî Tıbbiye'nin öğrencileri tarafından gizlice kuruldu. Cemiyetin temel amacı meşrutiyeti yeniden ilan ettirmekti. "
 "Mustafa Kemal de 1907'de Selanik'te bu cemiyete katıldı.\n\n<b>Cemiyetin Batı tarzı bir okulun öğrencileri tarafından kurulması aşağıdakilerden hangisini gösterir?</b>",
 ["Batı tarzı okullarda yetişen gençlerin özgürlük ve meşrutiyet gibi yeni fikirleri benimsediğini", "Batı tarzı okulların yalnızca sağlık eğitimi verdiğini",
  "Gençlerin siyasetle hiç ilgilenmediğini", "Cemiyetin padişahın yetkilerini artırmak için kurulduğunu"],
 "A", "Batı tarzı okullar yeni fikirlerin yayıldığı yerler olmuştur.", "Batı tarzı okul + meşrutiyet amacı → yeni fikirler.", "Cevap A.",
 {"B": "Metinden bu sonuç çıkmaz.", "C": "Tersi.", "D": "Amacı meşrutiyetti."},
 beceri="neden-sonuç", mantik="Tip3c", baglam=True))

# 8 K12 ağaç · kolay
b, hh = G.agac(["İttihat ve Terakki Cemiyeti meşrutiyet yönetimini savunmuştur.", "Namık Kemal, II. Meşrutiyet'in ilanını görmüştür.", "Tevfik Fikret, eserlerinde akla ve bilime önem vermiştir."])
G.save(g / "8.svg", b, hh)
S.append(Q(8, "görselli", "kolay", "şema",
 "Yukarıdaki etkinlikte her ifade doğru (D) ya da yanlış (Y) olarak değerlendirilip oklar izlenerek bir çıkışa ulaşılmaktadır.\n\n<b>Bütün ifadeleri doğru değerlendiren bir öğrenci hangi çıkışa ulaşır?</b>",
 ["1", "2", "3", "4"], "C", "Cemiyet meşrutiyetçidir; Namık Kemal 1888'de ölmüştür; Tevfik Fikret akıl ve bilimi savunmuştur.", "D → Y → D.", "Cevap C (3. çıkış).",
 {"A": "Y2 doğru sanılmış.", "B": "Y2 doğru, Y3 yanlış sanılmış.", "D": "Y3 yanlış sanılmış."},
 beceri="bilgi değerlendirme", mantik="K12", gorsel="gorseller/8.svg", cizim=ciz("D/Y ağacı", "Üç yargı, sekiz çıkış.")))

# 9 K6 şehir-olay eşleştirme · zor
b, hh = G.eslestir([("I", "Şam"), ("II", "Selanik"), ("III", "İstanbul")],
                   [("a", "31 Mart Olayı'nın çıktığı şehir"), ("b", "Vatan ve Hürriyet Cemiyeti'nin kurulduğu şehir"), ("c", "Hareket Ordusu'nun yola çıktığı şehir")], "Şehir", "Olay")
G.save(g / "9.svg", b, hh)
S.append(Q(9, "görselli", "zor", "şema",
 "Yukarıdaki tabloda Mustafa Kemal'in gençlik yıllarında fikir hayatını etkileyen olayların yaşandığı bazı şehirler ile olaylar karışık olarak verilmiştir.\n\n<b>Şehirler ile olaylar doğru eşleştirildiğinde aşağıdakilerden hangisi elde edilir?</b>",
 ["I-b, II-c, III-a", "I-c, II-b, III-a", "I-b, II-a, III-c", "I-a, II-c, III-b"],
 "A", "Vatan ve Hürriyet Şam'da kuruldu; Hareket Ordusu Selanik'ten yola çıktı; 31 Mart Olayı İstanbul'da çıktı.", "I-b, II-c, III-a.", "Cevap A.",
 {"B": "Şam ile Selanik ters.", "C": "Selanik ile İstanbul ters.", "D": "Şam ile İstanbul ters."},
 beceri="eşleştirme", mantik="K6", gorsel="gorseller/9.svg", cizim=ciz("eşleştirme tablosu", "Üç şehir, üç olay.")))

# 10 K4 olumsuz uzun şıklı · zor
S.append(Q(10, "uzun şıklı", "zor", "metin",
 "Mustafa Kemal'in fikir hayatı, gençlik döneminde eserlerini okuduğu yazar ve düşünürlerle şekillenmiştir.\n\n"
 "<b>Aşağıdakilerden hangisi Mustafa Kemal'in gençlik döneminde fikir hayatını etkileyen kişilerden biri olarak gösterilemez?</b>",
 ["Vatan ve hürriyet temalı şiirleriyle genç kuşakları etkileyen Namık Kemal",
  "Akla, bilime ve özgür düşünceye önem veren eserleriyle tanınan Tevfik Fikret",
  "Devlette güçler ayrılığı ilkesini savunan Fransız düşünür Montesquieu",
  "Cumhuriyet'in ilanından yıllar sonra doğup Türk Tarih Kurumu'nda çalışan genç bir tarihçi"],
 "D", "Cumhuriyet'ten sonra doğan biri Mustafa Kemal'in gençlik dönemini etkilemiş olamaz.", "Zaman uyuşmazlığı → D.", "Cevap D.",
 {"A": "Gençlik döneminde okudu.", "B": "Gençlik döneminde okudu.", "C": "Fransızca bilgisiyle okudu."},
 beceri="kronolojik akıl yürütme", mantik="K4", kok_tipi="olumsuz"))

# 11 H1 olgu · kolay (öğrenci kartları)
b, hh = G.kartlar([("Elif", "Mustafa Kemal, 1906'da Şam'da Vatan ve Hürriyet Cemiyeti'ni kurmuştur.", 1),
                   ("Can", "Namık Kemal, Mustafa Kemal'i en çok etkileyen kişidir.", 0),
                   ("Defne", "Mustafa Kemal'in fikir hayatındaki en önemli dönem Manastır yıllarıdır.", 3),
                   ("Ali", "Fransız İhtilali, dünya tarihinin en önemli olayıdır.", 2)])
G.save(g / "11.svg", b, hh)
S.append(Q(11, "görselli", "kolay", "şema",
 "Mustafa Kemal'in fikir hayatıyla ilgili bir sunum hazırlayan öğrenciler, kanıtlanabilir bilgilerle kişisel yorumları birbirinden ayırmak istemektedir. Yukarıda dört öğrencinin ifadesi verilmiştir.\n\n"
 "<b>Hangi öğrencinin ifadesi kişisel yorum içermeyen, kanıtlanabilir bir bilgidir?</b>",
 ["Elif", "Can", "Defne", "Ali"],
 "A", "Yer, tarih ve olay bildiren ifade belgelerle doğrulanabilir.", "Elif'in ifadesi olgu; diğerleri 'en' içeren değerlendirmeler.", "Cevap A.",
 {"B": "“En çok etkileyen” yorumdur.", "C": "“En önemli dönem” yorumdur.", "D": "“En önemli olay” yorumdur."},
 beceri="bilgi-yorum ayırt etme", mantik="H1", gorsel="gorseller/11.svg", cizim=ciz("öğrenci kartları", "Dört öğrencinin ifadesi.")))

# 12 Tip3k analoji · zor
S.append(Q(12, "uzun şıklı", "zor", "metin",
 "Namık Kemal'in Vatan yahut Silistre adlı oyunu 1873'te sahnelendiğinde seyirciler büyük bir coşku yaşamış, vatan sevgisi geniş halk kesimlerine yayılmıştır. Namık Kemal, sanatı toplumu bilinçlendirmenin bir aracı olarak kullanmıştır.\n\n"
 "<b>Aşağıdakilerden hangisi Namık Kemal'in bu yaklaşımına en çok benzemektedir?</b>",
 ["Okul tiyatro kulübünün, su tasarrufunu konu alan bir oyun hazırlayarak izleyicilerde çevre bilinci oluşturmaya çalışması",
  "Bir öğrencinin, sevdiği şarkıları yalnızca kendi odasında dinleyerek boş zamanını değerlendirmesi",
  "Bir ressamın, yaptığı tabloları kimseye göstermeden evinin bodrumunda saklaması",
  "Bir yazarın, kitabının satışından elde ettiği gelirle kendine yeni bir ev satın alması"],
 "A", "Sanat eseri aracılığıyla topluma bir değeri ve bilinci aşılamak.", "Tiyatro → toplumsal bilinç = okul tiyatrosu ve çevre bilinci.", "Cevap A.",
 {"B": "Toplumu bilinçlendirme amacı yok.", "C": "Eser toplumla paylaşılmıyor.", "D": "Kişisel kazanç amacı."},
 beceri="benzerlik kurma", mantik="Tip3k"))

# 13 K10 hata bulma numaralı · orta
b, hh = G.numarali("Ali'nin notları: 31 Mart Olayı", ["1909 yılında İstanbul'da çıktı.", "Meşrutiyet yönetimine karşı bir ayaklanmaydı.",
                   "Selanik'ten gelen Hareket Ordusu tarafından bastırıldı.", "Ayaklanmanın sonunda II. Abdülhamit'in yetkileri artırıldı."])
G.save(g / "13.svg", b, hh)
S.append(Q(13, "görselli", "orta", "şema",
 "Ali, 31 Mart Olayı ile ilgili yukarıdaki notları almıştır.\n\n<b>Ali'nin notlarındaki bilgi hatası hangi numaralı cümlededir?</b>",
 ["1", "2", "3", "4"], "D", "Ayaklanma bastırıldıktan sonra II. Abdülhamit tahttan indirilmiş, padişahın yetkileri azaltılmıştır.", "4 yanlış.", "Cevap D.",
 {"A": "Doğru bilgi.", "B": "Doğru bilgi.", "C": "Doğru bilgi."},
 beceri="hata bulma", mantik="K10", gorsel="gorseller/13.svg", cizim=ciz("numaralı not kartı", "1–4 not.")))

# 14 K8 kavram · kolay
b, hh = G.kavram("Hürriyet düşüncesi", ["Namık Kemal'in Hürriyet Kasidesi", "Fransız İhtilali'nin yaydığı fikirler", "Vatan ve Hürriyet Cemiyeti", "?"])
G.save(g / "14.svg", b, hh)
S.append(Q(14, "görselli", "kolay", "şema",
 "Yukarıdaki kavram haritasında Mustafa Kemal'in gençlik yıllarında hürriyet düşüncesini doğrudan destekleyen ve yayan bazı unsurlar verilmiş, bir dal “?” ile boş bırakılmıştır.\n\n<b>Haritadaki diğer dallarla aynı özelliği taşıdığına göre “?” yerine aşağıdakilerden hangisi yazılabilir?</b>",
 ["1908'de II. Meşrutiyet'in ilan edilmesi", "1878'de meclisin kapatılması", "Gazetelere sansür uygulanması", "Yönetimi eleştirenlerin sürgüne gönderilmesi"],
 "A", "II. Meşrutiyet'in ilanı hürriyet düşüncesini güçlendiren bir gelişmedir; diğerleri hürriyeti kısıtlayan uygulamalardır.", "Hürriyeti besleyen gelişme → Meşrutiyet.", "Cevap A.",
 {"B": "Hürriyeti kısıtlamıştır.", "C": "Hürriyeti kısıtlamıştır.", "D": "Hürriyeti kısıtlamıştır."},
 beceri="kavram ilişkilendirme", mantik="K8", gorsel="gorseller/14.svg", cizim=ciz("kavram haritası", "Merkez ve dört dal; biri '?'.")))

for n, hd in [(1, "B"), (3, "D"), (6, "C"), (7, "B"), (11, "D"), (14, "B")]: tasi(S[n - 1], hd)
set_yaz(KL, KZ[0], KZ[1], 5, S, eski=True)
