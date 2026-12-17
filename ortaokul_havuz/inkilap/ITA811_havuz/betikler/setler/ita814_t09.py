import sys, os; sys.path.insert(0, "/home/claude/fw/standart/araclar"); sys.path.insert(0, "/mnt/project-files/gorseller/inkilap/8")
from hv import *
import gkit as G
import ink_ortak as I
import importlib.util
spec = importlib.util.spec_from_file_location("v814", "/mnt/project-files/gorseller/inkilap/8/ITA.8.1.4/sahneler.py"); V = importlib.util.module_from_spec(spec); spec.loader.exec_module(V)
KL = "ITA814/T09"; g = KOK / KL / "gorseller"; g.mkdir(parents=True, exist_ok=True)
os.environ["VK_SVG"] = "0"
def kay(s, n): s.kaydet(str(g / str(n)), png_genislik=1600); return f"gorseller/{n}.png"
S = []
KZ = ("İTA.8.1.4", "Mustafa Kemal'in Askerlik Hayatı ve Kişilik Özellikleri")
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt


# 1 K3 genel harita I. Dünya Savaşı · orta
h = I.Harita((19.0, 29.5, 44.5, 44.0), 1600).kara()
for (lo, la), r in (((23.32, 42.70), "1"), ((26.56, 41.68), "2"), ((26.67, 40.41), "3"), ((23.96, 32.08), "4"), ((22.94, 40.64), "5"), ((37.16, 36.20), "6"), ((41.49, 38.74), "7")):
    x, y = h.xy(lo, la); dx, dy = {"2": (40, -120), "3": (110, 20)}.get(r, (0, 0))
    if dx or dy: h.ham(f'<line x1="{x:.1f}" y1="{y:.1f}" x2="{x+dx:.1f}" y2="{y+dy:.1f}" stroke="#7a1f3d" stroke-width="5"/><circle cx="{x:.1f}" cy="{y:.1f}" r="10" fill="#7a1f3d"/>')
    h.ham(I.halka_yazi(x + dx, y + dy, r, r=54, fs=50))
s = h.sahne(0)
S.append(Q(1, "görselli", "orta", "resim",
 "Yukarıdaki haritada bazı yerler numaralarla gösterilmiştir.\n\n<b>Mustafa Kemal'in I. Dünya Savaşı sırasında düşman kuvvetlerine karşı savaştığı yerler haritada hangi numaralarla gösterilmiştir?</b>",
 ["3, 6 ve 7", "1, 2 ve 4", "2, 3 ve 5", "4, 5 ve 7"],
 "A", "Gelibolu (Çanakkale, 1915), Halep (1918) ve Muş (1916) I. Dünya Savaşı'nda savaştığı yerlerdir; Tobruk 1911, Sofya ataşelik, Selanik'te I. Dünya Savaşı'nda savaş yapılmamıştır.", "3 Gelibolu, 6 Halep, 7 Muş.", "Cevap 3, 6 ve 7.",
 {"B": "Sofya ataşelik, Tobruk Trablusgarp Savaşı'dır.", "C": "Selanik'te I. Dünya Savaşı'nda savaşmamıştır.", "D": "Tobruk 1911'dedir; Selanik'te savaşmamıştır."},
 beceri="harita okuma", mantik="K3", gorsel=kay(s, 1), cizim=ciz("harita", "Balkanlar–Orta Doğu kara haritası; yedi numaralı halka.", "Claude (vektorkit harita)")))

# 2 Tip3d ileri görüşlülük V09 · orta
s = V.V09()
S.append(Q(2, "görselli", "orta", "resim",
 "İleri görüşlülük; olayların gidişini önceden kestirebilmek ve buna göre davranabilmektir. Mustafa Kemal görev yaptığı yerlerden ülkesindeki yöneticilere ve arkadaşlarına telgraf ve mektuplarla görüşlerini iletirdi.\n\n"
 "<b>Aşağıdakilerden hangisi Mustafa Kemal'in ileri görüşlülüğüne örnek gösterilebilir?</b>",
 ["Sofya'dayken yazdığı mektuplarda, Osmanlı Devleti'nin Almanya'nın yanında savaşa girmesinin ülke için ağır sonuçlar doğurabileceğini belirtmesi",
  "Tobruk'ta sayıca üstün İtalyan kuvvetlerine karşı yerel gönüllülerle birlikte saldırıya geçerek başarı kazanması",
  "Tekirdağ'da farklı yerlerden gelen birlikleri bir araya getirerek 19. Tümen'i kısa sürede savaşa hazır hâle getirmesi",
  "Askerî konulardaki Almanca bir eseri Türkçeye çevirerek genç subayların yararlanmasını sağlaması"],
 "A", "Savaşın sonuçlarını önceden kestirip uyarmak ileri görüşlülüktür.", "Sofya mektupları → öngörü.", "Cevap: Almanya ile savaşa girmenin sonuçlarını öngörmesi.",
 {"B": "Cesaret ve kararlılıktır.", "C": "Teşkilatçılıktır.", "D": "Bilgi paylaşımı / kendini geliştirmedir."},
 beceri="kavram-olay ilişkisi", mantik="Tip3d", gorsel=kay(s, 2), cizim=ciz("sahne", "Telgraf masası (V09).", "Claude (sahneler V09)")))

# 3 K8 kavram vatanseverlik · kolay
b, hh = G.kavram("Mustafa Kemal'in vatanseverliği", ["Trablusgarp'a gönüllü olarak gitmesi", "Mondros'tan sonra İskenderun'un teslimine karşı çıkması", "?"])
G.save(g / "3.svg", b, hh)
S.append(Q(3, "görselli", "kolay", "şema",
 "Yukarıdaki kavram haritasında Mustafa Kemal'in vatanseverliğini gösteren bazı davranışlar verilmiş, biri “?” ile boş bırakılmıştır.\n\n<b>“?” yerine aşağıdakilerden hangisi yazılabilir?</b>",
 ["Ülkenin geleceği için Şam'da arkadaşlarıyla Vatan ve Hürriyet Cemiyeti'ni kurması", "Selanik'te Fransızca öğrenmesi",
  "Tedavi için Karlsbad'a gitmesi", "Fransa'daki askerî manevraları izlemesi"],
 "A", "Vatanın kurtuluşu ve geleceği için örgüt kurmak vatanseverliktir.", "Vatan ve Hürriyet → vatanseverlik.", "Cevap: Vatan ve Hürriyet Cemiyeti.",
 {"B": "Kendini geliştirmedir.", "C": "Sağlıkla ilgilidir.", "D": "Kendini geliştirmedir."},
 beceri="kavram-olay ilişkisi", mantik="K8", gorsel="gorseller/3.svg", cizim=ciz("kavram haritası", "Merkez ve üç dal; biri '?'.")))

# 4 K1 öncüllü Derne · zor
S.append(Q(4, "öncüllü", "zor", "metin",
 "Mustafa Kemal Trablusgarp'ta Derne bölgesinde görev yaptığı sırada elinde yeterli asker ve silah yoktu. Bölgedeki yerel halkı ve aşiretleri örgütleyerek savunmaya kattı. "
 "Onların güvenini kazanmak için gelenek ve göreneklerine saygı gösterdi, bölgenin coğrafyasını iyi bilen gönüllülerden yararlanarak İtalyanlara karşı başarılı saldırılar düzenledi.\n\n"
 "<b>Bu bilgilere göre Mustafa Kemal ile ilgili aşağıdaki yargılardan hangilerine ulaşılabilir?</b>\n\n"
 "I. İnsanlarla iletişim kurmada ve onların güvenini kazanmada başarılıdır.\n"
 "II. Bulunduğu bölgenin koşullarını dikkate alarak hareket etmiştir.\n"
 "III. Kısıtlı imkânları en iyi şekilde değerlendirmiştir.",
 ["Yalnız I", "I ve II", "II ve III", "I, II ve III"],
 "D", "Güven kazanma (I), coğrafya ve geleneklerin dikkate alınması (II), yetersiz asker-silaha rağmen halkı örgütleme (III) metinde vardır.", "I ✓, II ✓, III ✓.", "Cevap I, II ve III.",
 {"A": "II ve III de metinde vardır.", "B": "III de metinde vardır.", "C": "I de metinde vardır."},
 beceri="çıkarım", mantik="K1", kok_tipi="öncüllü"))

# 5 S1 sınıf anketi · orta
fig, ax = plt.subplots(figsize=(6.4, 3.4), dpi=280)
oz = ["Vatanseverlik", "Kararlılık", "İleri görüşlülük", "Teşkilatçılık"]; oy = [14, 11, 8, 4]
bars = ax.bar(oz, oy, color=["#5b7db1", "#c0504d", "#9bbb59", "#e3a33b"], width=0.6)
for bb, v in zip(bars, oy): ax.text(bb.get_x() + bb.get_width() / 2, v + 0.3, str(v), ha="center", fontsize=12)
ax.set_ylabel("Öğrenci sayısı", fontsize=11); ax.set_ylim(0, 16); ax.tick_params(axis="x", labelsize=11.5); [ax.spines[k].set_visible(False) for k in ("top", "right")]
ax.set_title("“Mustafa Kemal'in en belirgin özelliği hangisidir?” anketi", fontsize=12)
fig.savefig(g / "5.png", bbox_inches="tight"); plt.close(fig)
S.append(Q(5, "grafikli", "orta", "grafik",
 "Elif, sınıfında yaptığı anketin sonuçlarını yukarıdaki grafikte göstermiştir. Elif, sunumunda en az oy alan özelliği tanıtan bir örnek olay anlatmak istemektedir.\n\n"
 "<b>Elif'in bu amaçla anlatacağı örnek olay aşağıdakilerden hangisi olmalıdır?</b>",
 ["Trablusgarp'ta dağınık hâldeki yerel halkı ve gönüllüleri örgütleyerek düzenli bir savunma kurması", "Arıburnu'nda askerlerine geri çekilmeden mevzilerini korumalarını emretmesi",
  "Almanya'nın savaşı kaybedebileceğini önceden kestirmesi", "Trablusgarp'a gönüllü olarak gitmesi"],
 "A", "En az oy teşkilatçılıktadır; dağınık unsurları örgütlemek teşkilatçılıktır.", "En kısa çubuk: Teşkilatçılık (4).", "Cevap: Trablusgarp'ta halkı örgütlemesi.",
 {"B": "Kararlılık örneğidir.", "C": "İleri görüşlülük örneğidir.", "D": "Vatanseverlik örneğidir; en çok oy alandır."},
 beceri="grafik yorumlama", mantik="S1", gorsel="gorseller/5.png", cizim=ciz("sütun grafik", "Dört özellik, öğrenci sayıları.", "matplotlib")))

# 6 K13 kartlar Çanakkale · kolay
b, hh = G.kartlar([("Elif", "Arıburnu çıkarması sırasında Mustafa Kemal 16. Kolordu Komutanıydı.", 1),
                   ("Can", "Anafartalar Grubu Komutanı olarak önemli başarılar kazanmıştır.", 0),
                   ("Defne", "Çanakkale'deki başarılarından sonra “Anafartalar Kahramanı” olarak tanınmıştır.", 3)])
G.save(g / "6.svg", b, hh)
S.append(Q(6, "görselli", "kolay", "şema",
 "Öğrenciler, Mustafa Kemal'in Çanakkale Cephesi'ndeki görevleriyle ilgili yukarıdaki bilgileri paylaşmıştır.\n\n<b>Hangi öğrencilerin paylaştığı bilgi doğrudur?</b>",
 ["Yalnız Elif", "Elif ve Can", "Can ve Defne", "Elif, Can ve Defne"],
 "C", "Arıburnu çıkarmasında 19. Tümen Komutanıydı; Anafartalar Grubu Komutanlığı ve “Anafartalar Kahramanı” doğrudur.", "Elif ✗, Can ✓, Defne ✓.", "Cevap Can ve Defne.",
 {"A": "Elif yanlıştır.", "B": "Elif yanlıştır.", "D": "Elif yanlıştır."},
 beceri="görüş değerlendirme", mantik="K13", gorsel="gorseller/6.svg", cizim=ciz("öğrenci kartları", "Üç öğrenci bilgisi.")))

# 7 Tip3c Kafkas'a gönderilme · zor
S.append(Q(7, "bağlam", "zor", "metin",
 "İtilaf kuvvetleri, Ocak 1916'da Gelibolu Yarımadası'ndan tamamen çekildi. Aynı dönemde Doğu Anadolu'da Rus kuvvetleri ilerlemeye devam ediyordu. "
 "Osmanlı Devleti, Çanakkale'de savaşan bazı birlikleri ve komutanları Doğu Anadolu'ya gönderdi. Mustafa Kemal de 1916'da Kafkas Cephesi'nde görevlendirildi.\n\n"
 "<b>Mustafa Kemal'in Kafkas Cephesi'ne gönderilebilmesini mümkün kılan gelişme aşağıdakilerden hangisidir?</b>",
 ["Çanakkale Cephesi'nde savaşın sona ermesi", "Mondros Ateşkes Antlaşması'nın imzalanması", "Trablusgarp'ın İtalya'ya bırakılması", "Rusya'nın savaştan çekilmesi"],
 "A", "Çanakkale'de savaş bitince buradaki birlik ve komutanlar başka cephelere kaydırılabilmiştir.", "Çekilme → birlikler serbest → Kafkas.", "Cevap: Çanakkale'de savaşın sona ermesi.",
 {"B": "Mondros 1918'dedir.", "C": "1912'dedir ve ilgisizdir.", "D": "Rusya 1917–1918'de çekilmiştir; 1916'da Ruslar ilerliyordu."},
 beceri="neden-sonuç", mantik="Tip3c", baglam=True))

# 8 K12 ağaç Y-Y-Y · orta
b, hh = G.agac(["Mustafa Kemal, Trablusgarp'a Osmanlı donanmasıyla deniz yoluyla gitmiştir.", "Hareket Ordusu, İstanbul'dan Selanik'e yürümüştür.",
                "Mustafa Kemal, 1916'da Erzurum'u Ruslardan geri almıştır."])
G.save(g / "8.svg", b, hh)
S.append(Q(8, "görselli", "orta", "şema",
 "Yukarıdaki etkinlikte her ifade doğru (D) ya da yanlış (Y) olarak değerlendirilip oklar izlenerek bir çıkışa ulaşılmaktadır.\n\n<b>Bütün ifadeleri doğru değerlendiren bir öğrenci hangi çıkışa ulaşır?</b>",
 ["2", "4", "6", "8"], "D", "Trablusgarp'a Mısır üzerinden karadan gitmiş; Hareket Ordusu Selanik'ten İstanbul'a gelmiş; 1916'da Muş ve Bitlis'i almıştır, Erzurum'u değil.", "Y → Y → Y.", "Cevap 8. çıkış.",
 {"A": "Y1 ve Y2 doğru sanılmış.", "B": "Y1 doğru sanılmış.", "C": "Y2 doğru sanılmış."},
 beceri="bilgi değerlendirme", mantik="K12", gorsel="gorseller/8.svg", cizim=ciz("D/Y ağacı", "Üç yargı, sekiz çıkış.")))

# 9 K10 hata bulma Suriye-Filistin · kolay
b, hh = G.numarali("Can'ın notları: Suriye-Filistin Cephesi", ["1917'de 7. Ordu Komutanı oldu.", "Kudüs'ü İngilizlere karşı başarıyla savundu; şehir Osmanlı'da kaldı.",
                   "Alman komutanın planlarını eleştiren bir rapor yazdı.", "1918'de Halep'in kuzeyinde bir savunma hattı kurdu."])
G.save(g / "9.svg", b, hh)
S.append(Q(9, "görselli", "kolay", "şema",
 "Can, Mustafa Kemal'in Suriye-Filistin Cephesi'ndeki görevleriyle ilgili yukarıdaki notları almıştır.\n\n<b>Can'ın notlarındaki bilgi hatası hangi numaralı cümlededir?</b>",
 ["1", "2", "3", "4"], "B", "Kudüs Aralık 1917'de İngilizlerin eline geçmiştir; Mustafa Kemal Kudüs'ü savunmamıştır.", "2 yanlış.", "Cevap 2.",
 {"A": "Doğru bilgi.", "C": "Doğru bilgi.", "D": "Doğru bilgi."},
 beceri="hata bulma", mantik="K10", gorsel="gorseller/9.svg", cizim=ciz("numaralı not kartı", "1–4 not.")))

# 10 K4 olumsuz uzun şıklı cephe-düşman · zor
S.append(Q(10, "uzun şıklı", "zor", "metin",
 "Mustafa Kemal, askerlik hayatı boyunca farklı cephelerde farklı devletlerin kuvvetlerine karşı savaşmıştır.\n\n"
 "<b>Aşağıdakilerden hangisi Mustafa Kemal'in savaştığı cephe ile karşı karşıya geldiği düşman bakımından yanlış bir bilgidir?</b>",
 ["Suriye-Filistin Cephesi'nde Halep çevresinde Fransız ve İtalyan kuvvetlerine karşı geri çekilen birlikleri toplayarak savaşmıştır.",
  "Trablusgarp Savaşı'nda Derne ve Tobruk çevresinde İtalyan kuvvetlerine karşı yerel gönüllülerle birlikte savaşmıştır.",
  "Çanakkale Cephesi'nde Arıburnu ve Anafartalar'da İngiliz ve Fransız ağırlıklı İtilaf kuvvetlerine karşı savaşmıştır.",
  "Kafkas Cephesi'nde Muş ve Bitlis çevresinde Doğu Anadolu'yu işgal eden Rus kuvvetlerine karşı savaşmıştır."],
 "A", "Suriye-Filistin Cephesi'nde Osmanlı kuvvetleri İngilizlere karşı savaşmıştır.", "A'da düşman yanlış.", "Cevap: Suriye-Filistin – Fransız ve İtalyan.",
 {"B": "Doğrudur.", "C": "Doğrudur.", "D": "Doğrudur."},
 beceri="bilgi değerlendirme", mantik="K4", kok_tipi="olumsuz"))

# 11 H1 hatalı genelleme · orta
S.append(Q(11, "bağlam", "orta", "metin",
 "Zeynep, ödevinde şu çıkarımı yapmıştır:\n“Mustafa Kemal, Trablusgarp Savaşı sırasında Tobruk'ta İtalyanlara karşı başarı kazanmıştır. O hâlde Trablusgarp Savaşı'nı Osmanlı Devleti kazanmıştır.”\n\n"
 "<b>Zeynep'in çıkarımındaki hata aşağıdakilerden hangisidir?</b>",
 ["Tek bir muharebedeki başarıdan savaşın tamamı hakkında genelleme yapılması", "Tobruk başarısının yılının yanlış verilmesi",
  "Mustafa Kemal'in Trablusgarp'ta bulunmadığının gözden kaçırılması", "Savaşın taraflarının yanlış belirtilmesi"],
 "A", "Bir muharebenin başarısı savaşın sonucunu göstermez; Trablusgarp 1912'de İtalya'ya bırakılmıştır.", "Parça → bütün genellemesi.", "Cevap: tek muharebeden genelleme.",
 {"B": "Çıkarımda yıl verilmemiştir.", "C": "Mustafa Kemal Trablusgarp'ta bulunmuştur.", "D": "Taraflar doğrudur."},
 beceri="akıl yürütme hatası bulma", mantik="H1", baglam=True))

# 12 Tip3k analoji Hasbıhal öğütleri · zor
S.append(Q(12, "uzun şıklı", "zor", "metin",
 "Mustafa Kemal, Zabit ve Kumandan ile Hasbıhal adlı eserinde genç subaylara yalnızca emir beklememelerini, düşüncelerini çekinmeden söylemelerini ve gerektiğinde sorumluluk alarak kendi kararlarını verebilmelerini öğütlemiştir.\n\n"
 "<b>Aşağıdakilerden hangisi Mustafa Kemal'in bu öğütlerine en çok benzemektedir?</b>",
 ["Bir öğretmenin, öğrencilerini derste sorgulamaya, fikirlerini çekinmeden söylemeye ve proje çalışmalarında sorumluluk almaya teşvik etmesi",
  "Bir öğretmenin, öğrencilerinden derste yalnızca kendisinin anlattıklarını not almalarını ve soru sormamalarını istemesi",
  "Bir öğrencinin, grup çalışmasında bütün kararları arkadaşlarına bırakıp yalnızca verilen görevi yapması",
  "Bir okul müdürünün, okuldaki bütün etkinlik kararlarını öğretmenlere danışmadan tek başına alması"],
 "A", "Düşünceyi özgürce ifade etme ve sorumluluk alma teşviki.", "Hasbıhal öğütleri ↔ sorgulayan, sorumluluk alan öğrenci.", "Cevap: öğretmenin teşviki.",
 {"B": "Öğüdün tersidir.", "C": "Sorumluluk alınmamaktadır.", "D": "Görüş alınmamaktadır."},
 beceri="benzerlik kurma", mantik="Tip3k"))

# 13 K5 Venn Trablusgarp – Suriye-Filistin · kolay
b, hh = G.venn("Trablusgarp", "Suriye-Filistin", ["1911–1912", "İtalyanlara karşı"], ["?"], ["1917–1918", "İngilizlere karşı"])
G.save(g / "13.svg", b, hh)
S.append(Q(13, "görselli", "kolay", "şema",
 "Yukarıdaki şemada Mustafa Kemal'in görev yaptığı iki bölgedeki savaşlara ait bazı bilgiler verilmiş, ortak özellik “?” ile boş bırakılmıştır.\n\n<b>“?” yerine aşağıdakilerden hangisi yazılabilir?</b>",
 ["Savaşların sonunda bölgenin Osmanlı Devleti'nin elinden çıkması", "İngilizlere karşı savaşılması",
  "Mustafa Kemal'in general rütbesiyle görev yapması", "I. Dünya Savaşı sırasında yapılması"],
 "A", "Trablusgarp 1912'de İtalya'ya bırakılmış, Suriye-Filistin 1918'de kaybedilmiştir.", "Ortak: bölgenin kaybedilmesi.", "Cevap: bölgenin elden çıkması.",
 {"B": "Trablusgarp'ta İtalyanlara karşı savaşılmıştır.", "C": "1911'de general değildir.", "D": "Trablusgarp 1911–1912'dedir."},
 beceri="karşılaştırma", mantik="K5", gorsel="gorseller/13.svg", cizim=ciz("Venn şeması", "İki küme, ortak alan '?'.")))

# 14 K6 özellik-olay eşleştirme · kolay
b, hh = G.eslestir([("I", "Teşkilatçılık"), ("II", "İleri görüşlülük"), ("III", "Fedakârlık"), ("IV", "Kendini geliştirme")],
                   [("a", "Arıburnu'nda askerlerine “ölmeyi emrediyorum” demesi"), ("b", "Fransa'daki askerî manevraları izlemesi"),
                    ("c", "Tekirdağ'da 19. Tümen'i kısa sürede kurması"), ("d", "Almanya'nın savaşı kaybedeceğini önceden görmesi")], "Özellik", "Olay")
G.save(g / "14.svg", b, hh)
S.append(Q(14, "görselli", "kolay", "şema",
 "Yukarıda Mustafa Kemal'in bazı kişilik özellikleri ile bu özellikleri yansıtan olaylar karışık olarak verilmiştir.\n\n<b>Özellikler ile olaylar doğru eşleştirildiğinde aşağıdakilerden hangisi elde edilir?</b>",
 ["I-c, II-d, III-a, IV-b", "I-a, II-d, III-c, IV-b", "I-c, II-b, III-a, IV-d", "I-d, II-c, III-a, IV-b"],
 "A", "19. Tümen teşkilatçılık, Almanya öngörüsü ileri görüşlülük, “ölmeyi emrediyorum” fedakârlık, manevraları izleme kendini geliştirmedir.", "I-c, II-d, III-a, IV-b.", "Cevap I-c, II-d, III-a, IV-b.",
 {"B": "Teşkilatçılık ile fedakârlık karıştırılmış.", "C": "İleri görüşlülük ile kendini geliştirme karıştırılmış.", "D": "Teşkilatçılık ile ileri görüşlülük karıştırılmış."},
 beceri="eşleştirme", mantik="K6", gorsel="gorseller/14.svg", cizim=ciz("eşleştirme tablosu", "Dört özellik, dört olay.")))

for n, hd in [(1, "B"), (5, "B"), (12, "B"), (2, "C"), (14, "C"), (10, "D")]: tasi(S[n - 1], hd)
set_yaz(KL, KZ[0], KZ[1], 9, S, eski=True)
