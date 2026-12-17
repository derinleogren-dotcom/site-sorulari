import sys, os; sys.path.insert(0, "/home/claude/fw/standart/araclar"); sys.path.insert(0, "/mnt/project-files/gorseller/inkilap/8")
from hv import *
import gkit as G
import ink_ortak as I
import importlib.util
spec = importlib.util.spec_from_file_location("v814", "/mnt/project-files/gorseller/inkilap/8/ITA.8.1.4/sahneler.py"); V = importlib.util.module_from_spec(spec); spec.loader.exec_module(V)
KL = "ITA814/T03"; g = KOK / KL / "gorseller"; g.mkdir(parents=True, exist_ok=True)
os.environ["VK_SVG"] = "0"
def kay(s, n): s.kaydet(str(g / str(n)), png_genislik=1600); return f"gorseller/{n}.png"
S = []
KZ = ("İTA.8.1.4", "Mustafa Kemal'in Askerlik Hayatı ve Kişilik Özellikleri")
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt


# 1 K3 Balkan haritası · zor
h = I.Harita((20.5, 39.0, 30.5, 44.5), 1600).kara()
for (lo, la), r in (((26.75, 40.52), "1"), ((26.56, 41.68), "2"), ((23.32, 42.70), "3"), ((22.94, 40.64), "4")): x, y = h.xy(lo, la); h.ham(I.halka_yazi(x, y, r, r=46, fs=44))
s = h.sahne(0)
S.append(Q(1, "görselli", "zor", "resim",
 "Balkan Savaşları'nda Bulgarlar tarafından ele geçirilen Edirne, II. Balkan Savaşı sırasında geri alındı. Savaşların ardından Mustafa Kemal, Bulgaristan'ın başkentine askerî ataşe olarak atandı.\n\n"
 "<b>Mustafa Kemal'in askerî ataşe olarak atandığı şehir ile II. Balkan Savaşı'nda geri alınan şehir haritada sırasıyla hangi numaralarla gösterilmiştir?</b>",
 ["3 – 2", "1 – 2", "3 – 4", "2 – 1"],
 "A", "Bulgaristan'ın başkenti Sofya kuzeybatıdadır (3); Edirne Trakya'dadır (2).", "Sofya → 3; Edirne → 2.", "Cevap 3 – 2.",
 {"B": "1 Gelibolu Yarımadası'ndaki Bolayır'dır.", "C": "4 Selanik'tir.", "D": "Sıra ve şehirler yanlış."},
 beceri="harita okuma", mantik="K3", gorsel=kay(s, 1), cizim=ciz("harita", "Balkanlar kara haritası; dört numaralı halka (yer adı yok).", "Claude (vektorkit harita)")))

# 2 K2 karargâh V06 · kolay
s = V.V06()
S.append(Q(2, "görselli", "kolay", "resim",
 "Yukarıdaki görselde bir cephe karargâhı canlandırılmıştır. Mustafa Kemal, görev yaptığı cephelerde bir harekâttan önce araziyi bizzat dolaşarak incelerdi. Ardından karargâhında haritalar üzerinde ayrıntılı planlar hazırlar, her ihtimale karşı önlemler belirlerdi.\n\n"
 "<b>Bu bilgiler Mustafa Kemal'in hangi kişilik özelliğini ön plana çıkarır?</b>",
 ["Planlı ve programlı çalışması", "Kararlarını yalnızca şansa bırakması", "Araziyi tanımadan harekete geçmesi", "Önlem almayı gereksiz görmesi"],
 "A", "Araziyi inceleyip ayrıntılı plan hazırlamak planlı çalışmadır.", "İnceleme + plan + önlem → planlılık.", "Cevap: planlı ve programlı.",
 {"B": "Plan yapmıştır.", "C": "Araziyi bizzat incelemiştir.", "D": "Önlemler belirlemiştir."},
 beceri="ilişkilendirme", mantik="K2", gorsel=kay(s, 2), cizim=ciz("sahne", "Çadır, harita ve telgraf bulunan masa, subay figürü.", "Claude (vektorkit)")))

# 3 K7 olay kartları · orta
b, hh = G.olay_kartlari(["Fransa'daki Pikardi manevralarını izledi.", "Hareket Ordusu'nun kurmay başkanı oldu.", "Sofya'ya askerî ataşe olarak atandı.",
                         "Yıldırım Orduları Grubu Komutanı oldu.", "Muş ve Bitlis'i Ruslardan geri aldı."])
G.save(g / "3.svg", b, hh)
S.append(Q(3, "görselli", "orta", "şema",
 "Yukarıdaki kartlarda Mustafa Kemal'in askerlik hayatına ait bazı gelişmeler karışık olarak verilmiştir.\n\n<b>Bu gelişmelerin oluş sırası aşağıdakilerden hangisidir?</b>",
 ["II - I - III - V - IV", "I - II - III - V - IV", "II - I - V - III - IV", "II - III - I - V - IV"],
 "A", "Hareket Ordusu 1909, Pikardi 1910, Sofya 1913, Muş-Bitlis 1916, Yıldırım Orduları 1918.", "II → I → III → V → IV.", "Cevap II - I - III - V - IV.",
 {"B": "Hareket Ordusu (1909) Pikardi'den (1910) öncedir.", "C": "Sofya (1913) Muş-Bitlis'ten (1916) öncedir.", "D": "Pikardi (1910) Sofya'dan (1913) öncedir."},
 beceri="kronoloji", mantik="K7", gorsel="gorseller/3.svg", cizim=ciz("olay kartları", "Beş olay kartı (I–V).")))

# 4 K1 öncüllü Zabit ve Kumandan ile Hasbıhal · orta
S.append(Q(4, "öncüllü", "orta", "metin",
 "Mustafa Kemal, Sofya'da askerî ataşe olarak görev yaparken subay ve komutanların nasıl olması gerektiğini anlatan Zabit ve Kumandan ile Hasbıhal adlı eserini yazdı. "
 "Eserde komutanların askerlerini iyi tanıması, onlara örnek olması ve kendilerini sürekli yetiştirmesi gerektiğini vurguladı.\n\n"
 "Bu metne göre Mustafa Kemal ile ilgili\nI. Askerî liderliğe önem vermiştir.\nII. Bilgi ve tecrübelerini yazıya dökmüştür.\nIII. Komutanların askerleriyle ilgilenmemesi gerektiğini savunmuştur.\n\n<b>yargılarından hangilerine ulaşılabilir?</b>",
 ["Yalnız I", "Yalnız II", "I ve II", "II ve III"],
 "C", "Komutanlık üzerine eser yazmak liderliğe önem vermek ve tecrübeyi yazıya dökmektir; III metnin tersidir.", "I ✓, II ✓, III ✗.", "Cevap I ve II.",
 {"A": "II de metinde vardır.", "B": "I de metinde vardır.", "D": "III metnin tersidir."},
 beceri="çıkarım", mantik="K1", kok_tipi="öncüllü"))

# 5 S1 yaş grafiği · kolay
fig, ax = plt.subplots(figsize=(5.8, 3.2), dpi=280)
ol = ["Trablusgarp\n(1911)", "Çanakkale\n(1915)", "Generallik\n(1916)", "Yıldırım\nOrduları (1918)"]; ya = [30, 34, 35, 37]
ax.bar(ol, ya, color="#5b7db1", width=0.55)
for i, v in enumerate(ya): ax.text(i, v + 0.6, str(v), ha="center", fontsize=10, fontweight="bold")
ax.set_ylabel("Mustafa Kemal'in yaşı", fontsize=10); ax.set_ylim(0, 42); ax.tick_params(axis="x", labelsize=9)
ax.set_title("Bazı gelişmelerde Mustafa Kemal'in yaşı", fontsize=11); [ax.spines[k].set_visible(False) for k in ("top", "right")]
fig.savefig(g / "5.png", bbox_inches="tight"); plt.close(fig)
S.append(Q(5, "grafikli", "kolay", "grafik",
 "Yukarıdaki grafikte Mustafa Kemal'in askerlik hayatındaki bazı gelişmeler sırasında kaç yaşında olduğu gösterilmiştir.\n\n<b>Grafiğe göre aşağıdakilerden hangisi söylenebilir?</b>",
 ["Mustafa Kemal, 35 yaşında general rütbesine yükselmiştir.", "Mustafa Kemal, Çanakkale Savaşları sırasında 40 yaşını geçmişti.",
  "Mustafa Kemal, Trablusgarp'a gittiğinde 25 yaşındaydı.", "Mustafa Kemal, Yıldırım Orduları Grubu Komutanı olduğunda 30 yaşındaydı."],
 "A", "Grafikte generallik 1916, yaş 35'tir.", "Generallik → 35.", "Cevap: 35 yaşında general.",
 {"B": "Çanakkale'de 34 yaşındadır.", "C": "Trablusgarp'ta 30 yaşındadır.", "D": "Yıldırım Orduları'nda 37 yaşındadır."},
 beceri="grafik okuma", mantik="S1", gorsel="gorseller/5.png", cizim=ciz("sütun grafiği", "Trablusgarp 30, Çanakkale 34, generallik 35, Yıldırım Orduları 37.", "matplotlib")))

# 6 K13 öğrenci kartları Sofya · orta
b, hh = G.kartlar([("Elif", "Mustafa Kemal, Sofya'da Bulgar meclisinin çalışmalarını izlemiştir.", 1),
                   ("Can", "Mustafa Kemal, Çanakkale Savaşları'nı Sofya'dan yönetmiştir.", 0),
                   ("Defne", "Mustafa Kemal, Sofya'da Bulgar ordusunun hazırlıklarını inceleyip raporlar yazmıştır.", 3)])
G.save(g / "6.svg", b, hh)
S.append(Q(6, "görselli", "orta", "şema",
 "Öğrenciler, Mustafa Kemal'in Sofya'daki askerî ataşelik görevi ile ilgili yukarıdaki yorumları yapmıştır.\n\n<b>Hangi öğrencilerin yorumu doğrudur?</b>",
 ["Yalnız Elif", "Elif ve Can", "Elif ve Defne", "Elif, Can ve Defne"],
 "C", "Sofya'da meclisi izlemiş ve raporlar yazmıştır; Çanakkale'ye cepheye gitmiştir.", "Elif ✓, Can ✗, Defne ✓.", "Cevap Elif ve Defne.",
 {"A": "Defne de doğrudur.", "B": "Can yanlıştır.", "D": "Can yanlıştır."},
 beceri="görüş değerlendirme", mantik="K13", gorsel="gorseller/6.svg", cizim=ciz("öğrenci kartları", "Üç öğrenci yorumu.")))

# 7 Tip3c Pikardi · orta
S.append(Q(7, "bağlam", "orta", "metin",
 "Mustafa Kemal, 1910'da Fransa'da yapılan Pikardi manevralarını izlemek üzere gönderilen Osmanlı heyetinde yer aldı. Burada Avrupa ordularının eğitim yöntemlerini ve teknik imkânlarını yakından gözlemledi. "
 "Yurda döndüğünde Osmanlı ordusunun eğitiminin geliştirilmesine yönelik önerilerde bulundu.\n\n<b>Mustafa Kemal'in bu önerilerde bulunmasının temel nedeni aşağıdakilerden hangisidir?</b>",
 ["Gözlemlerini kendi ordusunun gelişmesi için kullanmak istemesi", "Fransız ordusuna katılmak istemesi",
  "Osmanlı ordusunun hiçbir eksiği olmadığını düşünmesi", "Askerî eğitimi gereksiz görmesi"],
 "A", "Gözlem → öneri: edindiği bilgiyi ülkesinin yararına kullanmak.", "Gözlemledi + önerdi → orduyu geliştirme.", "Cevap: gözlemlerini ordunun gelişmesi için kullanma.",
 {"B": "Önerileri Osmanlı ordusu içindir.", "C": "Eksikleri gördüğü için öneride bulunmuştur.", "D": "Eğitimin geliştirilmesini istemiştir."},
 beceri="neden-sonuç", mantik="Tip3c", baglam=True))

# 8 K12 ağaç Y-Y-D · kolay
b, hh = G.agac(["Trablusgarp Savaşı, I. Dünya Savaşı içinde yapılmıştır.", "Mustafa Kemal, Kafkas Cephesi'nde İngilizlere karşı savaşmıştır.",
                "Edirne, II. Balkan Savaşı sırasında geri alınmıştır."])
G.save(g / "8.svg", b, hh)
S.append(Q(8, "görselli", "kolay", "şema",
 "Yukarıdaki etkinlikte her ifade doğru (D) ya da yanlış (Y) olarak değerlendirilip oklar izlenerek bir çıkışa ulaşılmaktadır.\n\n<b>Bütün ifadeleri doğru değerlendiren bir öğrenci hangi çıkışa ulaşır?</b>",
 ["1", "3", "5", "7"], "D", "Trablusgarp 1911'dedir (I. Dünya Savaşı'ndan önce); Kafkas'ta Ruslara karşı savaşılmıştır; Edirne II. Balkan Savaşı'nda geri alınmıştır.", "Y → Y → D.", "Cevap 7. çıkış.",
 {"A": "Y1 ve Y2 doğru sanılmış.", "B": "Y1 doğru sanılmış.", "C": "Y2 doğru sanılmış."},
 beceri="bilgi değerlendirme", mantik="K12", gorsel="gorseller/8.svg", cizim=ciz("D/Y ağacı", "Üç yargı, sekiz çıkış.")))

# 9 K10 hata bulma Çanakkale · kolay
b, hh = G.numarali("Defne'nin notları: Çanakkale'de Mustafa Kemal", ["19. Tümen komutanı olarak Arıburnu'nda görev yaptı.", "Ağustos 1915'te Anafartalar Grubu Komutanı oldu.",
                   "Conkbayırı'nda kolundan yaralanınca savaşı bırakıp İstanbul'a döndü.", "Çanakkale'deki başarıları üzerine albaylığa yükseldi."])
G.save(g / "9.svg", b, hh)
S.append(Q(9, "görselli", "kolay", "şema",
 "Defne, Mustafa Kemal'in Çanakkale Cephesi'ndeki görevleriyle ilgili yukarıdaki notları almıştır.\n\n<b>Defne'nin notlarındaki bilgi hatası hangi numaralı cümlededir?</b>",
 ["1", "2", "3", "4"], "C", "Conkbayırı'nda şarapnel parçası göğsündeki saate isabet etmiş, Mustafa Kemal savaşı yönetmeye devam etmiştir.", "3 yanlış.", "Cevap 3.",
 {"A": "Doğru bilgi.", "B": "Doğru bilgi.", "D": "Doğru bilgi."},
 beceri="hata bulma", mantik="K10", gorsel="gorseller/9.svg", cizim=ciz("numaralı not kartı", "1–4 not.")))

# 10 K4 olumsuz uzun şıklı · zor
S.append(Q(10, "uzun şıklı", "zor", "metin",
 "Mustafa Kemal, I. Dünya Savaşı (1914-1918) sırasında Osmanlı Devleti'nin farklı cephelerinde görev almıştır.\n\n"
 "<b>Aşağıdakilerden hangisi Mustafa Kemal'in I. Dünya Savaşı sırasında yürüttüğü görevler arasında gösterilemez?</b>",
 ["Çanakkale Cephesi'nde Arıburnu ve Anafartalar'da düşmanın ilerleyişini durdurarak boğazların savunmasına katkı sağlaması",
  "Kafkas Cephesi'nde Ruslara karşı savaşarak Muş ve Bitlis'in yeniden Osmanlı yönetimine geçmesini sağlaması",
  "Suriye-Filistin Cephesi'nde 7. Ordu komutanı olarak İngiliz kuvvetlerine karşı savunma hattı oluşturması",
  "Trablusgarp'ta yerel halkı örgütleyerek İtalyan kuvvetlerine karşı Derne ve Tobruk çevresinde direniş göstermesi"],
 "D", "Trablusgarp Savaşı 1911-1912'de, I. Dünya Savaşı'ndan önce yapılmıştır.", "Trablusgarp → 1911.", "Cevap: Trablusgarp.",
 {"A": "Çanakkale 1915.", "B": "Kafkas 1916.", "C": "Suriye-Filistin 1917-1918."},
 beceri="kronolojik akıl yürütme", mantik="K4", kok_tipi="olumsuz"))

# 11 H1 ikinci elden kaynak · kolay
S.append(Q(11, "bağlam", "kolay", "metin",
 "Elif, Mustafa Kemal'in Çanakkale Cephesi'ndeki görevlerini araştırırken birinci elden ve ikinci elden kaynakları ayırmaya çalışmaktadır. Öğretmeni, olayın yaşandığı dönemde ortaya çıkan kaynakların birinci elden, sonradan bu kaynaklara dayanılarak hazırlananların ise ikinci elden kaynak olduğunu söylemiştir.\n\n"
 "<b>Buna göre aşağıdakilerden hangisi ikinci elden kaynaktır?</b>",
 ["Bir tarihçinin 2010 yılında yazdığı Çanakkale Savaşları kitabı", "Mustafa Kemal'in 1915'te cepheden üst komutanlığa gönderdiği rapor",
  "Cepheden 1915'te gönderilen bir telgraf", "Bir askerin 1915'te cepheden ailesine yazdığı mektup"],
 "A", "Olaydan sonra başka kaynaklara dayanarak yazılan eser ikinci elden kaynaktır.", "2010 kitabı → ikinci el.", "Cevap: tarihçinin kitabı.",
 {"B": "Olay sırasında üretilmiştir.", "C": "Olay sırasında üretilmiştir.", "D": "Olay sırasında üretilmiştir."},
 beceri="kaynak değerlendirme", mantik="H1", baglam=True))

# 12 Tip3k analoji Halep hattı · zor
S.append(Q(12, "uzun şıklı", "zor", "metin",
 "1918'de Suriye Cephesi'nde Osmanlı kuvvetleri ağır kayıplar vererek geri çekilirken Mustafa Kemal, ordunun dağılmasını önledi. Birlikleri düzen içinde geri çekerek Halep'in kuzeyinde sağlam bir savunma hattı kurdu ve düşmanın daha fazla ilerlemesine engel oldu.\n\n"
 "<b>Aşağıdakilerden hangisi Mustafa Kemal'in bu tutumuna en çok benzemektedir?</b>",
 ["Bir kaptanın, fırtınaya yakalanan gemisini ve mürettebatını paniğe kapılmadan güvenli bir limana ulaştırması",
  "Bir yolcunun, fırtına başlayınca gemiden ilk inen kişi olmak için diğer yolculara aldırmadan koşması",
  "Bir kaptanın, hava kötüleşince gemiyi ve mürettebatı kendi hâline bırakıp karaya çıkması",
  "Bir denizcinin, fırtına geçene kadar hiçbir görev yapmadan kamarasında beklemesi"],
 "A", "Zor koşullarda soğukkanlı kalıp düzeni koruyarak birliği güvenli bir noktaya ulaştırmak.", "Düzenli geri çekilme + savunma hattı = gemiyi limana ulaştıran kaptan.", "Cevap: kaptan örneği.",
 {"B": "Bencillik ve panik.", "C": "Sorumluluktan kaçma.", "D": "Görevden kaçma."},
 beceri="benzerlik kurma", mantik="Tip3k"))

# 13 K5 Venn Trablusgarp – Balkan · orta
b, hh = G.venn("Trablusgarp", "Balkan Savaşları", ["1911-1912", "İtalya'ya karşı"], ["?"], ["1912-1913", "Balkan devletlerine karşı"])
G.save(g / "13.svg", b, hh)
S.append(Q(13, "görselli", "orta", "şema",
 "Yukarıdaki şemada Mustafa Kemal'in görev aldığı iki savaşa ait bazı bilgiler verilmiş, iki savaşın ortak özelliği “?” ile boş bırakılmıştır.\n\n<b>“?” yerine aşağıdakilerden hangisi yazılabilir?</b>",
 ["Osmanlı Devleti'nin toprak kaybettiği savaşlar olması", "Mustafa Kemal'in general rütbesiyle katıldığı savaşlar olması",
  "I. Dünya Savaşı içinde yapılan savaşlar olması", "Osmanlı Devleti'nin galip geldiği savaşlar olması"],
 "A", "Trablusgarp'ta Kuzey Afrika, Balkan Savaşları'nda Rumeli'nin büyük kısmı kaybedilmiştir.", "Ortak: toprak kaybı.", "Cevap: toprak kaybı.",
 {"B": "Generallik 1916'dadır.", "C": "İkisi de 1914'ten öncedir.", "D": "İkisinde de toprak kaybedilmiştir."},
 beceri="karşılaştırma", mantik="K5", gorsel="gorseller/13.svg", cizim=ciz("Venn şeması", "İki küme, ortak alan '?'.")))

# 14 K6 askerî kavram eşleştirme · zor
b, hh = G.eslestir([("I", "Askerî ataşe"), ("II", "Kurmay subay"), ("III", "Cephe"), ("IV", "Manevra")],
                   [("a", "Savaşın sürdüğü bölge"), ("b", "Barış zamanında savaş koşullarını canlandıran tatbikat"),
                    ("c", "Elçilikte askerî konularla ilgilenen subay"), ("d", "Savaş planlarını hazırlayan, özel eğitimli subay")], "Kavram", "Açıklama")
G.save(g / "14.svg", b, hh)
S.append(Q(14, "görselli", "zor", "şema",
 "Mustafa Kemal'in askerlik hayatını anlatan metinlerde sıkça geçen bazı kavramlar ve açıklamaları yukarıda karışık olarak verilmiştir.\n\n<b>Kavramlar ile açıklamalar doğru eşleştirildiğinde aşağıdakilerden hangisi elde edilir?</b>",
 ["I-c, II-d, III-a, IV-b", "I-d, II-c, III-a, IV-b", "I-c, II-d, III-b, IV-a", "I-c, II-a, III-d, IV-b"],
 "A", "Ataşe elçilikte görevli subay, kurmay plan hazırlayan subay, cephe savaş bölgesi, manevra tatbikattır.", "I-c, II-d, III-a, IV-b.", "Cevap I-c, II-d, III-a, IV-b.",
 {"B": "Ataşe ile kurmay karıştırılmış.", "C": "Cephe ile manevra karıştırılmış.", "D": "Kurmay ile cephe karıştırılmış."},
 beceri="kavram bilgisi", mantik="K6", gorsel="gorseller/14.svg", cizim=ciz("eşleştirme tablosu", "Dört kavram, dört açıklama.")))

for n, hd in [(1, "B"), (3, "B"), (7, "B"), (12, "B"), (10, "D"), (14, "D")]: tasi(S[n - 1], hd)
set_yaz(KL, KZ[0], KZ[1], 3, S, eski=True)
