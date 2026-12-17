import sys, os; sys.path.insert(0, "/home/claude/fw/standart/araclar"); sys.path.insert(0, "/mnt/project-files/gorseller/inkilap/8")
from hv import *
import gkit as G
import ink_ortak as I
import importlib.util
spec = importlib.util.spec_from_file_location("v814", "/mnt/project-files/gorseller/inkilap/8/ITA.8.1.4/sahneler.py"); V = importlib.util.module_from_spec(spec); spec.loader.exec_module(V)
KL = "ITA814/T01"; g = KOK / KL / "gorseller"; g.mkdir(parents=True, exist_ok=True)
os.environ["VK_SVG"] = "0"
def kay(s, n): s.kaydet(str(g / str(n)), png_genislik=1600); return f"gorseller/{n}.png"
S = []
KZ = ("İTA.8.1.4", "Mustafa Kemal'in Askerlik Hayatı ve Kişilik Özellikleri")
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt

# 1 K3 Trablusgarp yolu V01 · orta
s = V.V01()
S.append(Q(1, "görselli", "orta", "resim",
 "1911'de İtalya Trablusgarp'a saldırdığında Osmanlı Devleti bölgeye deniz yoluyla asker gönderemiyordu, çünkü Akdeniz'de İtalyan donanması üstündü. İngiltere'nin yönetimindeki Mısır'dan da Osmanlı askerlerinin geçişine izin verilmiyordu. "
 "Yukarıdaki haritada Mustafa Kemal'in bu koşullarda Trablusgarp'a ulaşmak için izlediği yol gösterilmiştir. Mustafa Kemal bu yolculuğu gazeteci kimliğiyle gizlice yapmıştır.\n\n"
 "<b>Haritaya ve metne göre Mustafa Kemal'in izlediği yol ile bu durumun gösterdiği kişilik özelliği aşağıdakilerin hangisinde birlikte doğru verilmiştir?</b>",
 ["Mısır üzerinden ulaşması — zorluklar karşısında yılmayan kararlı bir kişiliğe sahip olması",
  "İstanbul'dan doğrudan deniz yoluyla gitmesi — zorluklar karşısında yılmayan kararlı bir kişiliğe sahip olması",
  "Mısır üzerinden ulaşması — görevlerinden kaçınan bir kişiliğe sahip olması",
  "Balkanlar üzerinden kara yoluyla gitmesi — yalnızca kolay görevleri tercih etmesi"],
 "A", "Ok Mısır'dan geçerek bölgeye ulaşır; yasaklara rağmen gizlice gitmesi kararlılık ve fedakârlıktır.", "Mısır üzerinden + gizli yolculuk → kararlılık.", "Cevap: Mısır üzerinden — kararlılık.",
 {"B": "Deniz yolu kapalıydı; ok Mısır'dan geçer.", "C": "Zorluğa rağmen gitmiştir.", "D": "Ok Balkanlardan geçmez."},
 beceri="harita okuma ve ilişkilendirme", mantik="K3", gorsel=kay(s, 1), cizim=ciz("harita", "Doğu Akdeniz ve Kuzey Afrika; İstanbul'dan Mısır üzerinden Trablusgarp'a ok, beş halka (yer adı yok).", "Claude (vektorkit harita)")))

# 2 K2 siper V05 · kolay
s = V.V05()
S.append(Q(2, "görselli", "kolay", "resim",
 "Yukarıdaki görselde Çanakkale Cephesi'ndeki siperler canlandırılmıştır. 25 Nisan 1915'te Arıburnu'na çıkan düşman kuvvetleri hızla ilerlerken 19. Tümen Komutanı Mustafa Kemal askerlerine şu emri verdi: "
 "“Ben size taarruzu emretmiyorum, ölmeyi emrediyorum. Biz ölünceye kadar geçecek zaman zarfında yerimize başka kuvvetler ve komutanlar gelebilir.”\n\n"
 "<b>Bu emir Mustafa Kemal'in hangi kişilik özelliğini en açık biçimde yansıtır?</b>",
 ["Vatanın savunması için gerektiğinde her şeyi göze alan kararlı ve fedakâr bir komutan olması", "Askerlerinin görüşlerini almadan hiçbir karar vermemesi",
  "Savaşı kaybetmeyi baştan kabullenmesi", "Yalnızca kendi güvenliğini düşünmesi"],
 "A", "Zamanı kazanmak için canını ortaya koymayı istemek kararlılık ve fedakârlıktır.", "Ölmeyi emretmek → fedakârlık, kararlılık.", "Cevap: kararlı ve fedakâr.",
 {"B": "Emir kesin ve tek başına verilmiştir.", "C": "Amaç yardım gelene kadar savunmayı sürdürmektir.", "D": "Emir fedakârlık ister."},
 beceri="ilişkilendirme", mantik="K2", gorsel=kay(s, 2), cizim=ciz("sahne", "Kum torbalı siper, nöbet tutan iki asker.", "Claude (vektorkit)")))

# 3 K7 olay kartları · orta
b, hh = G.olay_kartlari(["Çanakkale Cephesi'nde 19. Tümen komutanı oldu.", "Trablusgarp'a giderek İtalyanlara karşı savaştı.", "Balkan Savaşları başladı ve Gelibolu'da görev aldı.",
                         "Kafkas Cephesi'nde Muş ve Bitlis'i geri aldı.", "Hareket Ordusu'nun kurmay başkanı oldu."])
G.save(g / "3.svg", b, hh)
S.append(Q(3, "görselli", "orta", "şema",
 "Yukarıdaki kartlarda Mustafa Kemal'in askerlik hayatına ait bazı gelişmeler karışık olarak verilmiştir.\n\n<b>Bu gelişmelerin oluş sırası aşağıdakilerden hangisidir?</b>",
 ["V - II - III - I - IV", "II - V - III - I - IV", "V - III - II - I - IV", "V - II - III - IV - I"],
 "A", "Hareket Ordusu 1909, Trablusgarp 1911, Balkan 1912, Çanakkale 1915, Kafkas 1916.", "V → II → III → I → IV.", "Cevap V - II - III - I - IV.",
 {"B": "Hareket Ordusu (1909) Trablusgarp'tan öncedir.", "C": "Trablusgarp (1911) Balkan'dan öncedir.", "D": "Çanakkale (1915) Kafkas'tan öncedir."},
 beceri="kronoloji", mantik="K7", gorsel="gorseller/3.svg", cizim=ciz("olay kartları", "Beş olay kartı (I–V).")))

# 4 K1 öncüllü Sofya · orta
S.append(Q(4, "öncüllü", "orta", "metin",
 "Mustafa Kemal, 1913-1914 yıllarında Sofya'da askerî ataşe olarak görev yaptı. Bu dönemde Bulgar ordusunun durumunu inceleyerek raporlar hazırladı. "
 "Bulgar meclisinin çalışmalarını izledi, ülkenin toplumsal ve kültürel hayatını yakından gözlemledi.\n\n"
 "Bu metne göre\nI. Mustafa Kemal'in gözlem gücü yüksektir.\nII. Mustafa Kemal görevini yalnızca askerî konularla sınırlamamıştır.\nIII. Mustafa Kemal Bulgaristan'a savaş açılmasını önermiştir.\n\n<b>yargılarından hangilerine ulaşılabilir?</b>",
 ["Yalnız I", "Yalnız III", "I ve II", "I, II ve III"],
 "C", "Ordu, meclis ve toplumu incelemesi gözlem gücünü ve geniş ilgi alanını gösterir.", "I ✓, II ✓ (meclis, toplum), III metinde yok.", "Cevap I ve II.",
 {"A": "II de metinde vardır.", "B": "Metinde yoktur.", "D": "III metinde yoktur."},
 beceri="çıkarım", mantik="K1", kok_tipi="öncüllü"))

# 5 S1 rütbe basamak grafiği · zor
fig, ax = plt.subplots(figsize=(5.8, 3.3), dpi=280)
yl = [1902, 1905, 1911, 1914, 1915, 1916]; rt = ["Teğmen", "Yüzbaşı", "Binbaşı", "Yarbay", "Albay", "General (Paşa)"]
ax.step(yl + [1917], list(range(6)) + [5], where="post", color="#9b1d3a", lw=2.5); ax.plot(yl, range(6), "o", color="#9b1d3a")
ax.set_yticks(range(6)); ax.set_yticklabels(rt, fontsize=9.5); ax.set_xticks(yl); ax.tick_params(axis="x", labelsize=9, rotation=45); ax.set_xlim(1901, 1917.5)
ax.set_xlabel("Yıl", fontsize=10); ax.set_title("Mustafa Kemal'in rütbeleri", fontsize=11); ax.grid(color="#ddd"); [ax.spines[k].set_visible(False) for k in ("top", "right")]
fig.savefig(g / "5.png", bbox_inches="tight"); plt.close(fig)
S.append(Q(5, "grafikli", "zor", "grafik",
 "Yukarıdaki grafikte Mustafa Kemal'in 1902-1916 yılları arasında yükseldiği bazı rütbeler gösterilmiştir. Mustafa Kemal'in rütbe yükselişlerinde cephelerde gösterdiği başarılar etkili olmuştur.\n\n"
 "<b>Grafiğe göre Mustafa Kemal'in albaylığa yükseldiği yıl ile bu yükselişte etkili olan başarıların kazanıldığı cephe aşağıdakilerin hangisinde birlikte doğru verilmiştir?</b>",
 ["1915 – Çanakkale", "1914 – Çanakkale", "1915 – Kafkas", "1911 – Trablusgarp"],
 "A", "Grafikte albaylık 1915'tir; Mustafa Kemal bu rütbeye Çanakkale'deki (Arıburnu) başarıları sonrasında yükselmiştir.", "Albay → 1915 → Çanakkale.", "Cevap 1915 – Çanakkale.",
 {"B": "1914 yarbaylık yılıdır.", "C": "Kafkas Cephesi'ne 1916'da gitmiştir.", "D": "1911 binbaşılık yılıdır."},
 beceri="grafik yorumlama", mantik="S1", gorsel="gorseller/5.png", cizim=ciz("basamak grafiği", "1902 teğmen, 1905 yüzbaşı, 1911 binbaşı, 1914 yarbay, 1915 albay, 1916 general.", "matplotlib")))

# 6 K13 öğrenci kartları · orta
b, hh = G.kartlar([("Elif", "Trablusgarp Savaşı, Osmanlı Devleti ile İtalya arasında yapılmıştır.", 1),
                   ("Can", "Mustafa Kemal, Trablusgarp'ta Derne'de görev yapmıştır.", 0),
                   ("Defne", "Trablusgarp Savaşı sonunda Osmanlı Devleti Afrika'daki topraklarını genişletmiştir.", 3)])
G.save(g / "6.svg", b, hh)
S.append(Q(6, "görselli", "orta", "şema",
 "Öğrenciler, Mustafa Kemal'in görev aldığı Trablusgarp Savaşı ile ilgili yukarıdaki yorumları yapmıştır.\n\n<b>Hangi öğrencilerin yorumu doğrudur?</b>",
 ["Yalnız Elif", "Elif ve Can", "Can ve Defne", "Elif, Can ve Defne"],
 "B", "Savaş İtalya ile yapılmış, Mustafa Kemal Derne'de görev almıştır; savaş sonunda Trablusgarp kaybedilmiştir.", "Elif ✓, Can ✓, Defne ✗.", "Cevap Elif ve Can.",
 {"A": "Can da doğrudur.", "C": "Defne yanlıştır.", "D": "Defne yanlıştır."},
 beceri="görüş değerlendirme", mantik="K13", gorsel="gorseller/6.svg", cizim=ciz("öğrenci kartları", "Üç öğrenci yorumu.")))

# 7 Tip3c Almanya gezisi · zor
S.append(Q(7, "bağlam", "zor", "metin",
 "Mustafa Kemal, 1917 yılının sonunda Veliaht Vahdettin ile birlikte Almanya'ya gitti. Burada Alman cephesini yerinde inceledi, Alman komutanlarla görüştü ve ordunun durumunu değerlendirdi. "
 "Gözlemleri sonucunda Almanya'nın savaşı kazanamayacağını açıkça dile getirdi. Bir yıl sonra Almanya savaşı kaybetti.\n\n"
 "<b>Mustafa Kemal'in bu öngörüde bulunabilmesinin temel nedeni aşağıdakilerden hangisidir?</b>",
 ["Cepheyi yerinde inceleyip gözlemlerine dayanarak gerçekçi değerlendirmeler yapması", "Almanya'nın müttefik olmasını hiçbir zaman istememesi",
  "Alman komutanlarla görüşmekten kaçınması", "Savaşın sonucunu tahmin ederken yalnızca şansa güvenmesi"],
 "A", "Yerinde gözlem ve gerçekçi değerlendirme ileri görüşlülüğün temelidir.", "İnceledi + görüştü + değerlendirdi → öngörü.", "Cevap: gözleme dayalı gerçekçi değerlendirme.",
 {"B": "Metinde böyle bir bilgi yoktur.", "C": "Komutanlarla görüşmüştür.", "D": "Gözleme dayanmıştır."},
 beceri="neden-sonuç", mantik="Tip3c", baglam=True))

# 8 K12 ağaç D-D-Y · kolay
b, hh = G.agac(["Mustafa Kemal, Çanakkale Cephesi'ne gittiğinde 19. Tümen komutanıydı.", "Mustafa Kemal, Sofya'da askerî ataşe olarak görev yapmıştır.",
                "Mustafa Kemal'e Çanakkale'deki başarıları nedeniyle mareşal rütbesi verilmiştir."])
G.save(g / "8.svg", b, hh)
S.append(Q(8, "görselli", "kolay", "şema",
 "Yukarıdaki etkinlikte her ifade doğru (D) ya da yanlış (Y) olarak değerlendirilip oklar izlenerek bir çıkışa ulaşılmaktadır.\n\n<b>Bütün ifadeleri doğru değerlendiren bir öğrenci hangi çıkışa ulaşır?</b>",
 ["2", "4", "6", "8"], "A", "19. Tümen ve Sofya ataşeliği doğrudur; Çanakkale'den sonra albaylığa yükselmiştir, mareşallik 1921'de Sakarya'dan sonradır.", "D → D → Y.", "Cevap 2. çıkış.",
 {"B": "Y2 yanlış sanılmış.", "C": "Y1 yanlış sanılmış.", "D": "Y1 ve Y2 yanlış sanılmış."},
 beceri="bilgi değerlendirme", mantik="K12", gorsel="gorseller/8.svg", cizim=ciz("D/Y ağacı", "Üç yargı, sekiz çıkış.")))

# 9 K10 hata bulma Balkan · kolay
b, hh = G.numarali("Can'ın notları: Balkan Savaşları ve Mustafa Kemal", ["Mustafa Kemal, Gelibolu Yarımadası'nın savunmasında görev aldı.",
                   "Osmanlı Devleti bu savaşlar sonunda Balkanlardaki topraklarını genişletti.", "II. Balkan Savaşı sırasında Edirne geri alındı.",
                   "Mustafa Kemal'in doğduğu şehir Selanik bu savaşlarda kaybedildi."])
G.save(g / "9.svg", b, hh)
S.append(Q(9, "görselli", "kolay", "şema",
 "Can, Balkan Savaşları ve Mustafa Kemal ile ilgili yukarıdaki notları almıştır.\n\n<b>Can'ın notlarındaki bilgi hatası hangi numaralı cümlededir?</b>",
 ["1", "2", "3", "4"], "B", "Balkan Savaşları'nda Osmanlı Devleti Balkanlardaki topraklarının büyük bölümünü kaybetmiştir.", "2 yanlış.", "Cevap 2.",
 {"A": "Doğru bilgi.", "C": "Doğru bilgi.", "D": "Doğru bilgi."},
 beceri="hata bulma", mantik="K10", gorsel="gorseller/9.svg", cizim=ciz("numaralı not kartı", "1–4 not.")))

# 10 K4 olumsuz uzun şıklı · kolay
S.append(Q(10, "uzun şıklı", "kolay", "metin",
 "Mustafa Kemal, 1915'te Çanakkale Cephesi'nde gösterdiği başarılarla adını geniş kitlelere duyurmuştur.\n\n"
 "<b>Aşağıdakilerden hangisi Mustafa Kemal'in Çanakkale Cephesi'nde gerçekleştirdiği faaliyetler arasında gösterilemez?</b>",
 ["31 Mart Olayı'nı bastırmak için kurulan Hareket Ordusu'nda kurmay başkanı olarak görev alması",
  "Arıburnu'nda karaya çıkan düşman kuvvetlerinin ilerlemesini durdurarak bölgenin savunmasını sağlaması",
  "Anafartalar Grubu Komutanı olarak Anafartalar'da düşmanın ilerleyişini durdurarak başarı kazanması",
  "Conkbayırı'nda düşmana karşı yapılan saldırıyı bizzat yöneterek bölgenin elden çıkmasını önlemesi"],
 "A", "Hareket Ordusu 1909'da İstanbul'daki 31 Mart Olayı için kurulmuştur.", "1909 olayı Çanakkale'ye ait değildir.", "Cevap: Hareket Ordusu.",
 {"B": "Çanakkale'de, 25 Nisan 1915.", "C": "Çanakkale'de, Ağustos 1915.", "D": "Çanakkale'de, 10 Ağustos 1915."},
 beceri="bilgi değerlendirme", mantik="K4", kok_tipi="olumsuz"))

# 11 H1 olgu · kolay
S.append(Q(11, "bağlam", "kolay", "metin",
 "Emre, Mustafa Kemal'in Çanakkale Cephesi'ndeki görevleriyle ilgili bir pano hazırlamaktadır. Panoya yalnızca kişisel yorum içermeyen, kanıtlanabilir bilgileri yazmak istemektedir.\n\n"
 "<b>Emre, aşağıdaki ifadelerden hangisini panoya yazmalıdır?</b>",
 ["Conkbayırı'nda Mustafa Kemal'in göğsündeki saate bir şarapnel parçası isabet etmiştir.", "Mustafa Kemal, dünya tarihinin gördüğü en büyük komutandır.",
  "Çanakkale Savaşları, okunması gereken en etkileyici tarih konusudur.", "Arıburnu'nda verilen emir, söylenmiş en güzel sözdür."],
 "A", "Yer ve olay bildiren ifade kaynaklarla doğrulanabilir.", "A olgu; diğerleri “en” içeren değerlendirmeler.", "Cevap: saat olayı.",
 {"B": "“En büyük” yorumdur.", "C": "“En etkileyici” yorumdur.", "D": "“En güzel” yorumdur."},
 beceri="bilgi-yorum ayırt etme", mantik="H1", baglam=True))

# 12 Tip3k analoji · zor
S.append(Q(12, "uzun şıklı", "zor", "metin",
 "Mustafa Kemal, Trablusgarp'ta az sayıda Osmanlı subayıyla birlikte bölgedeki yerel halkı örgütledi. Gönüllülerden oluşan birlikleri eğiterek kısıtlı imkânlara rağmen İtalyanlara karşı başarılar kazandı.\n\n"
 "<b>Aşağıdakilerden hangisi Mustafa Kemal'in bu tutumuna en çok benzemektedir?</b>",
 ["Bir takım kaptanının, kısıtlı imkânlara rağmen arkadaşlarının güçlü yönlerini belirleyip görev dağılımı yaparak takımını başarıya taşıması",
  "Bir öğrencinin, grup ödevindeki bütün işleri tek başına yapıp arkadaşlarını sürece hiç katmaması",
  "Bir kulüp başkanının, üyeler arasında anlaşmazlık çıkınca kulübün bütün etkinliklerini iptal etmesi",
  "Bir öğrencinin, proje için yeterli malzemesi olmadığını düşünerek projeye hiç başlamaması"],
 "A", "Kısıtlı imkânlarla insanları örgütleyip başarıya ulaşmak liderlik ve teşkilatçılıktır.", "Örgütleme + başarı = görev dağılımı yapan kaptan.", "Cevap: takım kaptanı.",
 {"B": "Örgütleme yok.", "C": "Sorun karşısında vazgeçme.", "D": "Hiç girişimde bulunmama."},
 beceri="benzerlik kurma", mantik="Tip3k"))

# 13 K5 Venn Trablusgarp – Çanakkale · orta
b, hh = G.venn("Trablusgarp", "Çanakkale", ["1911", "İtalya'ya karşı"], ["?"], ["1915", "İtilaf Devletleri'ne karşı"])
G.save(g / "13.svg", b, hh)
S.append(Q(13, "görselli", "orta", "şema",
 "Yukarıdaki şemada Osmanlı Devleti'nin yaptığı iki savaşa ait bazı bilgiler verilmiş, iki savaşın ortak özelliği “?” ile boş bırakılmıştır.\n\n<b>“?” yerine aşağıdakilerden hangisi yazılabilir?</b>",
 ["Mustafa Kemal'in görev alarak düşmana karşı başarı kazandığı savaşlar olması", "Osmanlı Devleti'nin müttefiksiz, tek başına savaştığı savaşlar olması",
  "Anadolu toprakları üzerinde yapılan savaşlar olması", "Savaş sonunda Osmanlı Devleti'nin toprak kazandığı savaşlar olması"],
 "A", "Mustafa Kemal Trablusgarp'ta Tobruk ve Derne'de, Çanakkale'de Arıburnu ve Anafartalar'da başarı kazanmıştır.", "Ortak: Mustafa Kemal'in başarıları.", "Cevap: Mustafa Kemal'in başarı kazandığı savaşlar.",
 {"B": "Çanakkale'de Osmanlı'nın müttefikleri vardı.", "C": "Trablusgarp Afrika'dadır.", "D": "Trablusgarp kaybedilmiştir."},
 beceri="karşılaştırma", mantik="K5", gorsel="gorseller/13.svg", cizim=ciz("Venn şeması", "İki küme, ortak alan '?'.")))

# 14 K6 cephe-görev eşleştirme · zor
b, hh = G.eslestir([("I", "Trablusgarp"), ("II", "Çanakkale"), ("III", "Kafkas"), ("IV", "Suriye-Filistin")],
                   [("a", "Muş ve Bitlis'i Ruslardan geri aldı."), ("b", "Anafartalar Grubu Komutanı olarak düşmanı durdurdu."),
                    ("c", "Tobruk'ta İtalyanlara karşı başarı kazandı."), ("d", "7. Ordu komutanı olarak Halep'in kuzeyinde savunma hattı kurdu.")], "Cephe", "Mustafa Kemal'in görevi")
G.save(g / "14.svg", b, hh)
S.append(Q(14, "görselli", "zor", "şema",
 "Yukarıda Mustafa Kemal'in görev yaptığı bazı cepheler ile bu cephelerdeki görev ve başarıları karışık olarak verilmiştir.\n\n<b>Cepheler ile görevler doğru eşleştirildiğinde aşağıdakilerden hangisi elde edilir?</b>",
 ["I-c, II-b, III-a, IV-d", "I-b, II-c, III-a, IV-d", "I-c, II-b, III-d, IV-a", "I-c, II-a, III-b, IV-d"],
 "A", "Tobruk Trablusgarp'ta, Anafartalar Çanakkale'de, Muş-Bitlis Kafkas'ta, Halep Suriye-Filistin'dedir.", "I-c, II-b, III-a, IV-d.", "Cevap I-c, II-b, III-a, IV-d.",
 {"B": "Trablusgarp ile Çanakkale karıştırılmış.", "C": "Kafkas ile Suriye karıştırılmış.", "D": "Çanakkale ile Kafkas karıştırılmış."},
 beceri="eşleştirme", mantik="K6", gorsel="gorseller/14.svg", cizim=ciz("eşleştirme tablosu", "Dört cephe, dört görev.")))

for n, hd in [(3, "B"), (10, "B"), (1, "C"), (12, "C"), (5, "D"), (14, "D"), (7, "D")]: tasi(S[n - 1], hd)
set_yaz(KL, KZ[0], KZ[1], 1, S, eski=True)
