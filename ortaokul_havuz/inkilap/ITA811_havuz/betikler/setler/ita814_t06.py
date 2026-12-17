import sys, os; sys.path.insert(0, "/home/claude/fw/standart/araclar"); sys.path.insert(0, "/mnt/project-files/gorseller/inkilap/8")
from hv import *
import gkit as G
import ink_ortak as I
import importlib.util
spec = importlib.util.spec_from_file_location("v814", "/mnt/project-files/gorseller/inkilap/8/ITA.8.1.4/sahneler.py"); V = importlib.util.module_from_spec(spec); spec.loader.exec_module(V)
KL = "ITA814/T06"; g = KOK / KL / "gorseller"; g.mkdir(parents=True, exist_ok=True)
os.environ["VK_SVG"] = "0"
def kay(s, n): s.kaydet(str(g / str(n)), png_genislik=1600); return f"gorseller/{n}.png"
S = []
KZ = ("İTA.8.1.4", "Mustafa Kemal'in Askerlik Hayatı ve Kişilik Özellikleri")
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt


# 1 Tip3d belge V18 Sofya başvurusu · orta
s = V.V18(); r0, r1 = s.etiket_alanlari[0], s.etiket_alanlari[1]
s.ekle(I.yazi(*r0, "Sofya Askerî Ataşeliğinden Harbiye Nezaretine (1914)", 34, kalin=True))
s.ekle(I.yazi(*r1, "Ülkem savaşa girmişken burada kalmak istemiyorum. Bir cephede, birliklerin başında görev verilmesini rica ederim.\n\nYarbay Mustafa Kemal\n(Sadeleştirilmiş özet)", 52))
S.append(Q(1, "görselli", "orta", "resim",
 "Osmanlı Devleti 1914'te I. Dünya Savaşı'na girdiğinde Mustafa Kemal, Sofya'da askerî ataşe olarak görev yapıyordu. Yukarıda onun bu dönemde İstanbul'a yaptığı başvurunun sadeleştirilmiş bir özeti verilmiştir.\n\n"
 "<b>Bu belge, Mustafa Kemal ile ilgili aşağıdaki yargılardan hangisini destekleyen bir kanıttır?</b>",
 ["Vatanı tehlikedeyken zor ve tehlikeli görevleri üstlenmeye istekli olduğu", "Savaş yıllarında yurt dışında kalmayı tercih ettiği",
  "Ataşelik görevini cephe görevinden daha önemli bulduğu", "Askerlik mesleğini bırakmak istediği"],
 "A", "Güvenli bir görevi bırakıp cepheye gitmek istemek görev bilinci ve vatanseverliktir.", "Burada kalmak istemiyorum + cephede görev → istek.", "Cevap: tehlikeli görevi üstlenmeye istekli.",
 {"B": "Yurda dönmek istemiştir.", "C": "Cephe görevini istemiştir.", "D": "Askerlik görevini sürdürmek istemiştir."},
 beceri="kanıt değerlendirme", mantik="Tip3d", gorsel=kay(s, 1), cizim=ciz("belge", "Resmî yazı kâğıdı; başlık ve sadeleştirilmiş metin.", "Claude (vektorkit)")))

# 2 K3 Suriye haritası · orta
h = I.Harita((32.5, 30.3, 46.0, 38.2), 1600).kara()
P_ = {"Kudüs": (35.21, 31.77), "Şam": (36.29, 33.51), "Halep": (37.16, 36.20), "Bağdat": (44.36, 33.31)}
h.ok([P_["Kudüs"], (35.9, 32.7), P_["Şam"], (36.8, 34.9), P_["Halep"]])
for k, r in (("Kudüs", "1"), ("Şam", "2"), ("Halep", "3"), ("Bağdat", "4")): x, y = h.xy(*P_[k]); h.ham(I.halka_yazi(x, y, r, r=46, fs=44))
s = h.sahne(0)
S.append(Q(2, "görselli", "orta", "resim",
 "Yukarıdaki haritada ok, 1918'de Suriye-Filistin Cephesi'nde Osmanlı kuvvetlerinin İngilizler karşısında geri çekilişini göstermektedir. "
 "Mustafa Kemal, geri çekilen ve dağılma tehlikesi yaşayan kuvvetleri toplayarak okun ulaştığı şehrin kuzeyinde bir savunma hattı kurdu ve düşmanın ilerleyişini durdurdu.\n\n"
 "<b>Okun ulaştığı şehir ile bu durumun gösterdiği kişilik özelliği aşağıdakilerin hangisinde birlikte doğru verilmiştir?</b>",
 ["3 – Zor koşullarda soğukkanlılığını koruyarak ordunun dağılmasını önlemesi", "1 – Zor koşullarda soğukkanlılığını koruyarak ordunun dağılmasını önlemesi",
  "4 – Yeni topraklar kazanmak için saldırıya geçmesi", "3 – Düşmana karşı direnmekten vazgeçmesi"],
 "A", "Ok 3 numaralı şehirde (Halep) biter; dağılan orduyu toplayıp savunma kurmak soğukkanlılık ve liderliktir.", "Okun sonu → 3; savunma hattı → soğukkanlılık.", "Cevap: 3 – soğukkanlılık.",
 {"B": "1 okun başladığı yerdir.", "C": "Ok 4'e gitmez; savunma yapılmıştır.", "D": "Direnmiş ve düşmanı durdurmuştur."},
 beceri="harita okuma ve ilişkilendirme", mantik="K3", gorsel=kay(s, 2), cizim=ciz("harita", "Suriye ve Irak kara haritası; 1'den 3'e ok, dört numaralı halka.", "Claude (vektorkit harita)")))

# 3 K7 olay kartları Çanakkale 1915 · zor
b, hh = G.olay_kartlari(["Conkbayırı'nda saatine şarapnel parçası isabet etti.", "Tekirdağ'da 19. Tümen'i kurdu.", "Arıburnu'nda “Ben size ölmeyi emrediyorum.” dedi.",
                         "Anafartalar Grubu Komutanı oldu.", "Arıburnu'ndaki başarıları üzerine albaylığa yükseldi."])
G.save(g / "3.svg", b, hh)
S.append(Q(3, "görselli", "zor", "şema",
 "Yukarıdaki kartlarda Mustafa Kemal'in 1915 yılında yaşadığı bazı gelişmeler karışık olarak verilmiştir.\n\n<b>Bu gelişmelerin oluş sırası aşağıdakilerden hangisidir?</b>",
 ["II - III - V - IV - I", "III - II - V - IV - I", "II - III - IV - V - I", "II - III - V - I - IV"],
 "A", "19. Tümen Ocak-Şubat, Arıburnu 25 Nisan, albaylık 1 Haziran, Anafartalar Grubu 8 Ağustos, Conkbayırı 10 Ağustos 1915.", "II → III → V → IV → I.", "Cevap II - III - V - IV - I.",
 {"B": "Tümen önce kurulmuştur.", "C": "Albaylık (Haziran) Ağustos'tan öncedir.", "D": "Grup komutanlığı (8 Ağustos) Conkbayırı'ndan (10 Ağustos) öncedir."},
 beceri="kronoloji", mantik="K7", gorsel="gorseller/3.svg", cizim=ciz("olay kartları", "Beş olay kartı (I–V).")))

# 4 K1 öncüllü 19. Tümen · kolay
S.append(Q(4, "öncüllü", "kolay", "metin",
 "Mustafa Kemal, 1915 yılının başında Tekirdağ'da yeni kurulacak 19. Tümen'in komutanlığına getirildi. Kısa sürede farklı yerlerden gelen birlikleri bir araya getirdi, askerlerini yoğun bir eğitimden geçirdi ve tümenini Gelibolu Yarımadası'na yerleştirdi.\n\n"
 "Bu metne göre Mustafa Kemal ile ilgili\nI. Teşkilatçı bir kişiliğe sahiptir.\nII. Askerlerin eğitimine önem vermiştir.\nIII. 19. Tümen'i Sofya'da kurmuştur.\n\n<b>yargılarından hangilerine ulaşılabilir?</b>",
 ["Yalnız I", "Yalnız III", "I ve II", "I, II ve III"],
 "C", "Birlikleri bir araya getirmek teşkilatçılık, yoğun eğitim askerlerin eğitimine önem vermektir; tümen Tekirdağ'da kurulmuştur.", "I ✓, II ✓, III ✗.", "Cevap I ve II.",
 {"A": "II de metinde vardır.", "B": "Metne aykırıdır.", "D": "III yanlıştır."},
 beceri="çıkarım", mantik="K1", kok_tipi="öncüllü"))

# 5 S1 komuta edilen birlik büyüklüğü (temsilî) · orta
fig, ax = plt.subplots(figsize=(5.8, 3.3), dpi=280)
br = ["Tümen\n(Nisan 1915)", "Grup\n(Ağustos 1915)", "Kolordu\n(1916)", "Ordu\n(1917)", "Ordular Grubu\n(1918)"]; dz = [1, 2, 3, 4, 5]
ax.bar(br, dz, color=["#c9d8ec", "#9fbbdd", "#7099cc", "#4a77b4", "#2f5a94"], width=0.6)
ax.set_yticks([]); ax.set_ylabel("Birliğin büyüklüğü (temsilî)", fontsize=9.5); ax.tick_params(axis="x", labelsize=8.5)
ax.set_title("Mustafa Kemal'in komuta ettiği birlikler", fontsize=11); [ax.spines[k].set_visible(False) for k in ("top", "right")]
fig.savefig(g / "5.png", bbox_inches="tight"); plt.close(fig)
S.append(Q(5, "grafikli", "orta", "grafik",
 "Yukarıdaki grafikte Mustafa Kemal'in 1915-1918 yılları arasında komuta ettiği birliklerin büyüklüğü temsilî olarak gösterilmiştir.\n\n<b>Grafikteki değişim Mustafa Kemal ile ilgili aşağıdakilerden hangisini gösterir?</b>",
 ["Gösterdiği başarılar sayesinde giderek daha büyük birliklerin komutasına getirildiğini", "Savaş boyunca hep aynı büyüklükteki birliği yönettiğini",
  "Komuta ettiği birliklerin yıllar içinde küçüldüğünü", "1918'de askerlik görevinden ayrıldığını"],
 "A", "Tümenden ordular grubuna sürekli büyüyen sorumluluk, başarı ve güvenin göstergesidir.", "Sütunlar sürekli yükseliyor → artan sorumluluk.", "Cevap: giderek büyüyen birlikler.",
 {"B": "Birlikler değişmiştir.", "C": "Birlikler büyümüştür.", "D": "1918'de ordular grubu komutanıdır."},
 beceri="grafik yorumlama", mantik="S1", gorsel="gorseller/5.png", cizim=ciz("sütun grafiği", "Tümen, grup, kolordu, ordu, ordular grubu (temsilî büyüklük).", "matplotlib")))

# 6 K13 öğrenci kartları Trablusgarp · kolay
b, hh = G.kartlar([("Elif", "Mustafa Kemal, Trablusgarp'ta gözünden yaralanmasına rağmen tedaviden sonra görevine dönmüştür.", 1),
                   ("Can", "Mustafa Kemal, Trablusgarp'ta Rus ordusuna karşı savaşmıştır.", 0),
                   ("Defne", "Mustafa Kemal, Trablusgarp'ta Derne'de görev yapmıştır.", 3)])
G.save(g / "6.svg", b, hh)
S.append(Q(6, "görselli", "kolay", "şema",
 "Öğrenciler, Mustafa Kemal'in Trablusgarp'taki görevi ile ilgili yukarıdaki yorumları yapmıştır.\n\n<b>Hangi öğrencilerin yorumu doğrudur?</b>",
 ["Yalnız Elif", "Elif ve Can", "Elif ve Defne", "Elif, Can ve Defne"],
 "C", "Göz yaralanmasından sonra görevine dönmüş, Derne'de görev yapmıştır; Trablusgarp'ta İtalyanlara karşı savaşılmıştır.", "Elif ✓, Can ✗, Defne ✓.", "Cevap Elif ve Defne.",
 {"A": "Defne de doğrudur.", "B": "Can yanlıştır.", "D": "Can yanlıştır."},
 beceri="görüş değerlendirme", mantik="K13", gorsel="gorseller/6.svg", cizim=ciz("öğrenci kartları", "Üç öğrenci yorumu.")))

# 7 Tip3c çıkarma yerini öngörme · orta
S.append(Q(7, "bağlam", "orta", "metin",
 "Çanakkale'de 5. Ordu komutanı Liman von Sanders, düşmanın asıl çıkarmayı Saros Körfezi'ne yapacağını düşünüyordu. Mustafa Kemal ise araziyi inceleyerek düşmanın Arıburnu-Kabatepe ve Seddülbahir çevresine çıkacağını öngörmüş, tümenini bu bölgeye hızla ulaşabilecek şekilde hazır tutmuştu. "
 "25 Nisan 1915'te düşman Arıburnu'na çıktığında Mustafa Kemal'in birlikleri kısa sürede bölgeye ulaştı.\n\n"
 "<b>Arıburnu'nda düşmanın durdurulabilmesinde etkili olan durum aşağıdakilerden hangisidir?</b>",
 ["Mustafa Kemal'in çıkarma yerini önceden doğru tahmin edip birliklerini hazırlıklı tutması", "Liman von Sanders'in bütün kuvvetleri Arıburnu'na yığması",
  "Düşmanın çıkarma yapmaktan vazgeçmesi", "Mustafa Kemal'in birliklerini Saros Körfezi'ne göndermesi"],
 "A", "Doğru öngörü ve hazırlık hızlı müdahaleyi sağlamıştır.", "Öngördü + hazır tuttu → hızlı ulaştı.", "Cevap: çıkarma yerini doğru tahmin.",
 {"B": "Liman von Sanders Saros'u bekliyordu.", "C": "Düşman çıkarma yapmıştır.", "D": "Birlikleri Arıburnu'na yetişmiştir."},
 beceri="neden-sonuç", mantik="Tip3c", baglam=True))

# 8 K12 ağaç Y-D-D · zor
b, hh = G.agac(["Yıldırım Orduları Grubu'nun ilk komutanı Mustafa Kemal'dir.", "Mustafa Kemal, 1917'de 2. Ordu komutan vekilliği yapmıştır.",
                "Mustafa Kemal, Mondros Ateşkesi'nden sonra Yıldırım Orduları Grubu Komutanı olmuştur."])
G.save(g / "8.svg", b, hh)
S.append(Q(8, "görselli", "zor", "şema",
 "Yukarıdaki etkinlikte her ifade doğru (D) ya da yanlış (Y) olarak değerlendirilip oklar izlenerek bir çıkışa ulaşılmaktadır.\n\n<b>Bütün ifadeleri doğru değerlendiren bir öğrenci hangi çıkışa ulaşır?</b>",
 ["3", "5", "6", "8"], "B", "Yıldırım Orduları Grubu'nun ilk komutanı Alman Falkenhayn'dır; Mustafa Kemal 1917'de 2. Ordu komutan vekili olmuş, 1918'de Mondros'tan sonra Yıldırım Orduları Grubu Komutanı olmuştur.", "Y → D → D.", "Cevap 5. çıkış.",
 {"A": "Y1 doğru, Y2 yanlış sanılmış.", "C": "Y3 yanlış sanılmış.", "D": "Y2 ve Y3 yanlış sanılmış."},
 beceri="bilgi değerlendirme", mantik="K12", gorsel="gorseller/8.svg", cizim=ciz("D/Y ağacı", "Üç yargı, sekiz çıkış.")))

# 9 K9 D/Y dizisi · kolay
b, hh = G.numarali("Can'ın notları: Kafkas ve Suriye", ["Mustafa Kemal, Kafkas Cephesi'nde 16. Kolordu komutanı olarak görev yaptı.", "Muş ve Bitlis'i İngilizlerden geri aldı.",
                   "Suriye'de 7. Ordu komutanı oldu.", "Alman komutan Falkenhayn'ın planlarını tümüyle destekledi."])
G.save(g / "9.svg", b, hh)
S.append(Q(9, "görselli", "kolay", "şema",
 "Can, Mustafa Kemal'in Kafkas ve Suriye cephelerindeki görevleriyle ilgili yukarıdaki notları almıştır.\n\n<b>Notları sırasıyla doğru (D) ya da yanlış (Y) olarak değerlendiren bir öğrenci aşağıdakilerden hangisine ulaşır?</b>",
 ["D, Y, D, Y", "D, D, D, Y", "Y, Y, D, D", "D, Y, Y, D"],
 "A", "Muş ve Bitlis Ruslardan alınmış; Mustafa Kemal Falkenhayn'ın planlarına karşı çıkmıştır.", "1 D, 2 Y, 3 D, 4 Y.", "Cevap D, Y, D, Y.",
 {"B": "2 doğru sanılmış.", "C": "1 yanlış, 4 doğru sanılmış.", "D": "3 ve 4 ters değerlendirilmiş."},
 beceri="bilgi değerlendirme", mantik="K9", gorsel="gorseller/9.svg", cizim=ciz("numaralı not kartı", "1–4 not.")))

# 10 K4 olumsuz uzun şıklı teşkilatçılık · zor
S.append(Q(10, "uzun şıklı", "zor", "metin",
 "Teşkilatçılık; insanları ve imkânları belirli bir amaç doğrultusunda örgütleyip düzenleme becerisidir. Mustafa Kemal, askerlik hayatında bu özelliğini birçok kez göstermiştir.\n\n"
 "<b>Aşağıdakilerden hangisi Mustafa Kemal'in teşkilatçı kişiliğini gösteren olaylar arasında gösterilemez?</b>",
 ["Trablusgarp'ta bölgedeki yerel halkı örgütleyerek İtalyanlara karşı direniş birlikleri oluşturması",
  "1915'te farklı yerlerden gelen birliklerle 19. Tümen'i kısa sürede kurup savaşa hazırlaması",
  "1918'de dağılma tehlikesi yaşayan kuvvetleri toplayarak Halep'in kuzeyinde savunma hattı oluşturması",
  "Sofya'da Bulgar meclisinin çalışmalarını izleyerek ülkenin siyasi hayatı hakkında gözlemlerde bulunması"],
 "D", "Meclisi izleyip gözlem yapmak gözlem gücünü gösterir; örgütleme içermez.", "D gözlem, diğerleri örgütleme.", "Cevap: Sofya gözlemleri.",
 {"A": "Halkı örgütleme.", "B": "Tümen kurma.", "C": "Kuvvetleri toplama."},
 beceri="kavram-olay ilişkisi", mantik="K4", kok_tipi="olumsuz"))

# 11 H1 kaynak · kolay
S.append(Q(11, "bağlam", "kolay", "metin",
 "Zeynep, Mustafa Kemal'in komutanlık hakkındaki düşüncelerini doğrudan onun kendi kaleminden öğrenmek istemektedir.\n\n<b>Zeynep'in bu amaçla başvurması gereken kaynak aşağıdakilerden hangisidir?</b>",
 ["Mustafa Kemal'in yazdığı Zabit ve Kumandan ile Hasbıhal adlı eser", "Bir gazetecinin 1990'da yazdığı Mustafa Kemal biyografisi",
  "Mustafa Kemal'in hayatını anlatan bir sinema filmi", "Bir öğrencinin Mustafa Kemal hakkında hazırladığı ödev"],
 "A", "Kişinin kendi yazdığı eser, düşüncelerine ulaşmak için birinci elden kaynaktır.", "Kendi kalemi → kendi eseri.", "Cevap: Zabit ve Kumandan ile Hasbıhal.",
 {"B": "Başkası tarafından sonradan yazılmıştır.", "C": "Kurgu içerebilir; sonradan üretilmiştir.", "D": "İkinci elden bir çalışmadır."},
 beceri="kaynak değerlendirme", mantik="H1", baglam=True))

# 12 Tip3k analoji Bağdat yerine savunma · zor
S.append(Q(12, "uzun şıklı", "zor", "metin",
 "1917'de Osmanlı yönetimi, Yıldırım Orduları ile İngilizlerin eline geçen Bağdat'ı geri almayı planlıyordu. Mustafa Kemal ise elde kalan sınırlı kuvvetlerle bu hedefin gerçekçi olmadığını, öncelikle Suriye ve Anadolu'nun savunulması gerektiğini raporlarla bildirdi.\n\n"
 "<b>Aşağıdakilerden hangisi Mustafa Kemal'in bu tutumuna en çok benzemektedir?</b>",
 ["Sınava az zaman kalan bir öğrencinin, bütün konuları baştan çalışmaya çalışmak yerine eksik olduğu temel konulara öncelik vermesi",
  "Bir öğrencinin, sınava bir gün kala bütün kitabı bitirmeyi hedefleyip hiçbir konuyu tamamlayamaması",
  "Bir takımın, oyuncularının çoğu sakatken en güçlü rakibine karşı yalnızca hücum etmeye karar vermesi",
  "Bir öğrencinin, bütçesini düşünmeden harçlığının tamamını ilk gün harcaması"],
 "A", "Eldeki imkânları gerçekçi değerlendirip önceliği en önemli hedefe vermek.", "Sınırlı kuvvet → öncelikli savunma = sınırlı zaman → temel konular.", "Cevap: öncelik veren öğrenci.",
 {"B": "Gerçekçi olmayan hedef.", "C": "İmkânları dikkate almayan karar.", "D": "Plansızlık."},
 beceri="benzerlik kurma", mantik="Tip3k"))

# 13 K5 Venn Uşi – Mondros · kolay
b, hh = G.venn("Uşi Antlaşması", "Mondros Ateşkesi", ["1912", "İtalya ile"], ["?"], ["1918", "İtilaf Devletleri ile"])
G.save(g / "13.svg", b, hh)
S.append(Q(13, "görselli", "kolay", "şema",
 "Yukarıdaki şemada Osmanlı Devleti'nin imzaladığı iki antlaşmaya ait bazı bilgiler verilmiş, iki antlaşmanın ortak özelliği “?” ile boş bırakılmıştır.\n\n<b>“?” yerine aşağıdakilerden hangisi yazılabilir?</b>",
 ["Mustafa Kemal'in görev yaptığı savaşların sonunda imzalanmış olması", "Osmanlı Devleti'nin toprak kazanmasını sağlaması",
  "Mustafa Kemal tarafından imzalanmış olması", "Balkan devletleriyle imzalanmış olması"],
 "A", "Uşi, Trablusgarp Savaşı'nın; Mondros, I. Dünya Savaşı'nın sonunda imzalanmıştır; Mustafa Kemal iki savaşta da görev yapmıştır.", "Ortak: Mustafa Kemal'in savaştığı savaşların sonu.", "Cevap: savaşların sonunda imzalanması.",
 {"B": "İkisinde de toprak kaybı vardır.", "C": "Mustafa Kemal imzalamamıştır.", "D": "İtalya ve İtilaf Devletleri ile imzalanmıştır."},
 beceri="karşılaştırma", mantik="K5", gorsel="gorseller/13.svg", cizim=ciz("Venn şeması", "İki küme, ortak alan '?'.")))

# 14 K6 kişilik-olay eşleştirme · orta
b, hh = G.eslestir([("I", "Soğukkanlılık"), ("II", "İnisiyatif alma"), ("III", "Gözlem gücü"), ("IV", "Vatanseverlik")],
                   [("a", "Pikardi manevralarında Avrupa ordularını incelemesi"), ("b", "Saatine şarapnel isabet etse de savaşı yönetmesi"),
                    ("c", "İskenderun'un teslimine karşı çıkması"), ("d", "Arıburnu'na emir beklemeden gitmesi")], "Kişilik özelliği", "Olay")
G.save(g / "14.svg", b, hh)
S.append(Q(14, "görselli", "orta", "şema",
 "Yukarıda Mustafa Kemal'in bazı kişilik özellikleri ile askerlik hayatından bazı olaylar karışık olarak verilmiştir.\n\n<b>Kişilik özellikleri ile olaylar doğru eşleştirildiğinde aşağıdakilerden hangisi elde edilir?</b>",
 ["I-b, II-d, III-a, IV-c", "I-d, II-b, III-a, IV-c", "I-b, II-d, III-c, IV-a", "I-b, II-a, III-d, IV-c"],
 "A", "Saat olayı soğukkanlılık, emir beklemeden harekete geçmek inisiyatif, Pikardi gözlem, İskenderun vatanseverliktir.", "I-b, II-d, III-a, IV-c.", "Cevap I-b, II-d, III-a, IV-c.",
 {"B": "Soğukkanlılık ile inisiyatif karıştırılmış.", "C": "Gözlem ile vatanseverlik karıştırılmış.", "D": "İnisiyatif ile gözlem karıştırılmış."},
 beceri="ilişkilendirme", mantik="K6", gorsel="gorseller/14.svg", cizim=ciz("eşleştirme tablosu", "Dört kişilik özelliği, dört olay.")))

for n, hd in [(2, "B"), (3, "B"), (7, "B"), (9, "C"), (12, "D"), (14, "D")]: tasi(S[n - 1], hd)
set_yaz(KL, KZ[0], KZ[1], 6, S, eski=True)
